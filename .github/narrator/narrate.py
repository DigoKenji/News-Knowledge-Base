#!/usr/bin/env python3
"""okf-narrator: turn the daily run's spoken scripts into MP3 files for Hermes to deliver (ADR-0014).

Reads `audio/**/*.md` (English) and `pt-br/audio/**/*.md` (Portuguese) from a local clone of the OKF repo and makes one
MP3 per script with the configured text-to-speech provider, in an outbox folder. It never talks to Telegram and never
needs the bot token: it prints, for each new episode, a caption line that starts with the language label (🇧🇷 PT or
🇺🇸 EN) and a `MEDIA:<path>` line. Hermes delivers that output to Kenji's chat, and its gateway sends each `MEDIA:` file
as an audio attachment. With nothing new it prints `{"wakeAgent": false}`, which Hermes treats as a silent tick.
A local JSON ledger keeps what was made, so a re-run never delivers twice.

Usage:
    python3 narrate.py --okf ~/News-Knowledge-Base            # send what is new from the last 3 days
    python3 narrate.py --okf … --dry-run                        # list what would be sent, call nothing
    python3 narrate.py --okf … --only audio/ai-ml/2026-12-12-x.md --test   # one file, not recorded in the ledger
    python3 narrate.py --okf . --publish-release [--date YYYY-MM-DD] [--force]  # OKF repo workflow only (below)

Configuration comes from environment variables in the Hermes `.env`, passed to cron scripts through
`terminal: env_passthrough:` in `config.yaml` (Hermes gives cron scripts a clean environment). Every secret is read as
`NARRATOR_<NAME>` first, then `<NAME>`, so the narrator can have its own copies of keys Hermes manages for itself.
Never put keys in the repo.

    NARRATOR_PROVIDER         edge | release | gemini | elevenlabs | openai (default: release for PT, edge for EN)
    NARRATOR_PROVIDER_PT/EN   optional per-language override of NARRATOR_PROVIDER
    NARRATOR_RELEASE_REPO     where the release MP3s are (default DigoKenji/News-Knowledge-Base)
    NARRATOR_RELEASE_DEADLINE local time on the script's day after which a missing release MP3 is made here with edge
                              (default 12:00)
    NARRATOR_ALLOW_KEYED_PROVIDERS   must be "yes" before any provider other than edge is used (see "Cost" below)
    NARRATOR_VOICE_PT/EN      optional voice per language for edge, elevenlabs and openai (defaults below)
    NARRATOR_VOICES_PT/EN     two voices "host A,host B" for `style: dialogue` scripts (same providers)
    NARRATOR_EDGE_RATE        edge speaking rate, e.g. +5% (default +0%)
    GEMINI_API_KEY, GEMINI_TTS_MODEL (default gemini-3.8-flash-tts)
    NARRATOR_GEMINI_VOICES    two Gemini voices "host A,host B" (default Veda,Rami); NARRATOR_GEMINI_VOICE for monologue
    NARRATOR_GEMINI_MODE      multi-speaker mode (default CONVERSATIONAL; "none" leaves it out)
    NARRATOR_GEMINI_TEMPERATURE  default 1
    NARRATOR_GEMINI_STYLE     style for a line that has no {direction} of its own (default: none)
    NARRATOR_GEMINI_BATCH     yes (default) sends Gemini episodes through the Batch API, at half the price
    NARRATOR_BATCH_WAIT_MINUTES  how long one run waits for a batch it is following (default 8)
    NARRATOR_BATCH_GIVE_UP_HOURS after this, an unfinished batch is cancelled and the episode is made with edge (default 6)
    NARRATOR_BATCH_FALLBACK   edge (default) | interactive: after a failed or cancelled batch, try one immediate request first
    ELEVENLABS_API_KEY, ELEVENLABS_MODEL (default eleven_flash_v2_5)
    VOICE_TOOLS_OPENAI_KEY, OPENAI_TTS_MODEL (default tts-1)
    NARRATOR_OUTBOX           where the MP3 files go (default ~/.hermes/narrator/outbox; files older than 7 days are removed)
    NARRATOR_STATE            ledger path (default ~/.hermes/narrator/sent.json)
    NARRATOR_DAYS             look-back window in days (default 3)

Cost: edge needs no account and no key. Every other provider is off until NARRATOR_ALLOW_KEYED_PROVIDERS=yes and
its key are set. ElevenLabs and OpenAI bill per character and never fall back: a provider that fails keeps the script
for the next round. Gemini is the one exception, in one direction only: when a Gemini episode fails (no key, an
error from the API, an empty prepaid balance, a batch that failed or took too long), that episode is made with the
free edge voice, its caption says so, and the delivery text names the reason. Nothing ever falls back to a paid
provider. Use a key from a prepaid project with automatic top-up off, so an empty balance stops requests instead of
charging a card (https://ai.google.dev/gemini-api/docs/billing). Prices: https://ai.google.dev/gemini-api/docs/pricing

Portuguese from GitHub (Kenji's choice, Dec 2026): Hermes does not pass provider keys to scripts, so the Gemini key
lives only as the GEMINI_API_KEY Actions secret of the OKF repo. Its workflow (.github/workflows/pt-audio.yml) runs a
copy of this file with --publish-release when new Portuguese scripts land: it makes them with Gemini (batch, then
one immediate request, then edge) and attaches each MP3 to the monthly pre-release `audio-YYYY-MM`, labelled
`gemini` or `edge`. On Hermes the default Portuguese provider `release` only downloads those files (public repo, no
token). An MP3 still missing at NARRATOR_RELEASE_DEADLINE is made on Hermes with the free edge voice.
The copy in the OKF repo (.github/narrator/narrate.py) must stay identical to this file.

Dialogue (the default script style, podcast-like): a script whose frontmatter says `style: dialogue` has turns
written as `A: …` / `B: …`. A turn may start with a delivery direction in braces, `A: {Warm, curious} Texto…`, and
the text may carry inline tags such as `<short pause>`, `<long pause>`, `<chuckles>` and listener backchannels between
pipes such as `|Uhum.|`. Gemini speaks the turns in one multi-speaker request per episode (CONVERSATIONAL mode), with
each direction as that line's style. Every other provider speaks one turn at a time with that host's voice, drops the
directions, tags and backchannels, turns the pause tags into real silence (edge), puts a short, varied silence between
turns (edge), and the parts are joined into one MP3.
"""
import argparse
import asyncio
import base64
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

LANGS = {"en": "audio", "pt": "pt-br/audio"}
DEFAULT_VOICES = {
    "edge": {"pt": "pt-BR-ThalitaMultilingualNeural", "en": "en-US-AvaMultilingualNeural"},
    "elevenlabs": {"pt": "pNInz6obpgDQGcFmaJgB", "en": "pNInz6obpgDQGcFmaJgB"},  # Hermes default (Adam)
    "gemini": {"pt": "Veda", "en": "Veda"},  # Gemini voices speak every supported language
    "openai": {"pt": "alloy", "en": "alloy"},
}
# Two voices per language for dialogue scripts: host A (guide, asks) and host B (explains).
DIALOGUE_VOICES = {
    "edge": {"pt": ("pt-BR-ThalitaMultilingualNeural", "pt-BR-AntonioNeural"),
             "en": ("en-US-AvaMultilingualNeural", "en-US-AndrewMultilingualNeural")},
    "gemini": {"pt": ("Veda", "Rami"), "en": ("Veda", "Rami")},
    "elevenlabs": {"pt": ("21m00Tcm4TlvDq8ikWAM", "pNInz6obpgDQGcFmaJgB"),  # Rachel, Adam (multilingual)
                   "en": ("21m00Tcm4TlvDq8ikWAM", "pNInz6obpgDQGcFmaJgB")},
    "openai": {"pt": ("nova", "onyx"), "en": ("nova", "onyx")},
}
# Characters per request: below each provider's cap, so a chunk never gets cut.
# Gemini: one request per episode where it fits (8,192 input and 16,384 output tokens per request, about 10 minutes
# of speech), so the daily limit of requests is not spent on pieces.
CHUNK_LIMIT = {"edge": 4500, "elevenlabs": 4500, "gemini": 8000, "openai": 4000}
# Bitrate of the MP3 each provider returns, used to estimate the duration when ffprobe is missing.
BITRATE = {"edge": 48000, "elevenlabs": 64000, "gemini": 64000, "openai": 64000}
# Providers that need an account and a key. None of them is used unless NARRATOR_ALLOW_KEYED_PROVIDERS=yes.
KEYED = {"gemini", "elevenlabs", "openai"}
DIALOGUE_TURN = re.compile(r"^(A|B):\s*(.+)$")
RETRY_WAITS = [5, 30, 120]
DIRECTION = re.compile(r"^\{([^{}\n]{1,300})\}\s*")   # `{Warm, curious}` at the start of a turn
INLINE_TAG = re.compile(r"<([^<>\n]{1,40})>")             # `<short pause>`, `<chuckles>`
BACKCHANNEL = re.compile(r"\|[^|\n]{1,80}\|")            # `|Uhum.|`
PAUSE_TAGS = {"short pause": 0.35, "long pause": 0.8}
MAX_ATTEMPTS = 3  # scheduled rounds per script before Kenji gets a one-line notice


class ConfigError(Exception):
    pass


def secret(cfg, name, default=None):
    """NARRATOR_<name> first (cron passthrough), then <name>."""
    return cfg.get(f"NARRATOR_{name}") or cfg.get(name) or default


# ---------------------------------------------------------------- scripts

def parse_frontmatter(text):
    """Return (fields, body). Flat `key: value` frontmatter only, which is all a Narration file has."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    fields = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
                v = v[1:-1]
            fields[m.group(1)] = v
    return fields, text[end + 4:].lstrip("\n")


def script_date(path):
    m = re.search(r"(\d{4}-\d{2}-\d{2})-", os.path.basename(path))
    return dt.date.fromisoformat(m.group(1)) if m else None


def find_scripts(okf, days, today=None, only=None):
    """Scripts to narrate, oldest day first, then digest order, English before Portuguese of the same day."""
    today = today or dt.date.today()
    found = []
    for lang, base in LANGS.items():
        root = os.path.join(okf, base)
        for dirpath, _, files in os.walk(root):
            for f in files:
                if not f.endswith(".md") or f == "index.md":
                    continue
                rel = os.path.relpath(os.path.join(dirpath, f), okf).replace(os.sep, "/")
                if only and rel != only:
                    continue
                d = script_date(rel)
                if not only and (d is None or (today - d).days > days or d > today):
                    continue
                text = open(os.path.join(okf, rel), encoding="utf-8").read()
                fields, body = parse_frontmatter(text)
                if fields.get("type") != "Narration" or not body.strip():
                    continue
                try:
                    order = int(fields.get("order", 99))
                except ValueError:
                    order = 99
                found.append({"path": rel, "lang": lang, "date": d, "order": order, "fields": fields, "body": body})
    found.sort(key=lambda s: (s["date"] or dt.date.min, s["lang"] != "pt", s["order"], s["path"]))
    return found


def chunk_text(text, limit):
    """Split at paragraph, then sentence, then word boundaries so every chunk is at most `limit` characters."""
    pieces = []
    for para in re.split(r"\n\s*\n", text.strip()):
        para = " ".join(para.split())
        if not para:
            continue
        if len(para) <= limit:
            pieces.append(para)
            continue
        for sent in re.split(r"(?<=[.!?])\s+", para):
            while len(sent) > limit:
                cut = sent.rfind(" ", 0, limit)
                cut = cut if cut > 0 else limit
                pieces.append(sent[:cut].strip())
                sent = sent[cut:].strip()
            if sent:
                pieces.append(sent)
    chunks, cur = [], ""
    for p in pieces:
        sep = "\n\n" if cur else ""
        if len(cur) + len(sep) + len(p) <= limit:
            cur += sep + p
        else:
            chunks.append(cur)
            cur = p
    if cur:
        chunks.append(cur)
    return chunks


# ---------------------------------------------------------------- providers

def _post_json(url, payload, headers, timeout=180):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def tts_edge(text, voice, cfg):
    try:
        import edge_tts  # same engine Hermes uses for its default voice
    except ImportError as e:
        raise ConfigError("edge-tts is not installed in this environment (pip install edge-tts)") from e

    async def run():
        out = b""
        async for part in edge_tts.Communicate(text, voice, rate=cfg.get("NARRATOR_EDGE_RATE") or "+0%").stream():
            if part["type"] == "audio":
                out += part["data"]
        return out
    return asyncio.run(run())


def tts_elevenlabs(text, voice, cfg):
    key = secret(cfg, "ELEVENLABS_API_KEY")
    if not key:
        raise ConfigError("ELEVENLABS_API_KEY is not set")
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_64"
    return _post_json(url, {"text": text, "model_id": cfg.get("ELEVENLABS_MODEL", "eleven_flash_v2_5")},
                      {"xi-api-key": key, "Accept": "audio/mpeg"})


def tts_openai(text, voice, cfg):
    key = secret(cfg, "VOICE_TOOLS_OPENAI_KEY")
    if not key:
        raise ConfigError("VOICE_TOOLS_OPENAI_KEY is not set")
    return _post_json("https://api.openai.com/v1/audio/speech",
                      {"model": cfg.get("OPENAI_TTS_MODEL", "tts-1"), "voice": voice, "input": text,
                       "response_format": "mp3"},
                      {"Authorization": f"Bearer {key}"})


def tts_gemini(text, voice, cfg, turns=None, voices=("Veda", "Rami")):
    """Gemini TTS. One voice for `text`, or two voices when `turns` [(speaker, line), …] is given.

    A unary call answers 24 kHz 16-bit mono audio as WAV (older models answered raw PCM); ffmpeg makes the MP3.
    """
    key = secret(cfg, "GEMINI_API_KEY")
    if not key:
        raise ConfigError("GEMINI_API_KEY is not set")
    if not shutil.which("ffmpeg"):
        raise ConfigError("the gemini provider needs ffmpeg to make MP3")
    model = cfg.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = gemini_payload(text, voice, cfg, turns, voices)
    data = json.loads(_post_json(url, payload, {"x-goog-api-key": key}))
    audio = base64.b64decode(data["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    return audio_to_mp3(audio)


def dialogue_voices(name, lang, cfg):
    key = "NARRATOR_GEMINI_VOICES" if name == "gemini" else f"NARRATOR_VOICES_{lang.upper()}"
    raw = cfg.get(key)
    if not raw:
        return DIALOGUE_VOICES[name][lang]
    names = [v.strip() for v in raw.split(",") if v.strip()]
    if len(names) != 2:
        raise ConfigError(f"{key} needs exactly two voices, e.g. host A,host B")
    return tuple(names)


def split_direction(line):
    """(`direction` or None, text) from `{Warm, curious} Texto…`."""
    m = DIRECTION.match(line)
    return (m.group(1).strip(), line[m.end():]) if m else (None, line)


def gemini_style(direction, cfg):
    d = direction or (cfg.get("NARRATOR_GEMINI_STYLE") or "").strip()
    if not d:
        return None
    d = d if d.lower().startswith("style:") else f"Style: {d}"
    return d if d.endswith(".") else d + "."


def edge_segments(text):
    """What a plain voice can say: [("say", text) | ("pause", seconds)], without directions, tags or backchannels."""
    _, text = split_direction(text.strip())
    text = BACKCHANNEL.sub(" ", text)
    out, pos = [], 0
    for m in INLINE_TAG.finditer(text):
        before = " ".join(text[pos:m.start()].split())
        if before:
            out.append(("say", before))
        secs = PAUSE_TAGS.get(m.group(1).strip().lower())
        if secs:
            out.append(("pause", secs))
        pos = m.end()
    rest = " ".join(text[pos:].split())
    if rest:
        out.append(("say", rest))
    return out


def gap_after(line):
    """Silence after a turn: short after a quick reaction, a bit longer after a question, a little varied."""
    words = len(line.split())
    base = 0.25 if words <= 3 else 0.35 if line.rstrip().endswith("?") else 0.5
    return round(base + 0.05 * (len(line) % 3), 2)


_SILENCE = {}


def silence_mp3(seconds):
    """Silent MP3 in edge's format (24 kHz mono 48 kbit/s), so ffmpeg can join it frame by frame. None without ffmpeg."""
    if not shutil.which("ffmpeg"):
        return None
    if seconds not in _SILENCE:
        try:
            _SILENCE[seconds] = subprocess.run(
                ["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(seconds),
                 "-c:a", "libmp3lame", "-b:a", "48k", "-f", "mp3", "pipe:1"],
                capture_output=True, check=True, timeout=60).stdout
        except Exception:
            _SILENCE[seconds] = None
    return _SILENCE[seconds]


def gemini_payload(text, voice, cfg, turns=None, voices=("Veda", "Rami")):
    """generateContent body. Dialogue: one part per line, each with its speaker and, if any, its style direction."""
    temperature = float(cfg.get("NARRATOR_GEMINI_TEMPERATURE") or 1)
    if not turns:
        plain = " ".join(split_direction(p)[1] for p in text.split("\n") if p.strip())
        return {"contents": [{"role": "user", "parts": [{"text": plain}]}],
                "generationConfig": {"temperature": temperature, "responseModalities": ["AUDIO"],
                                     "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    a, b = voices
    parts = []
    for who, line in turns:
        direction, said = split_direction(line)
        meta = {"speaker": who}
        style = gemini_style(direction, cfg)
        if style:
            meta["style"] = style
        parts.append({"text": said, "speech_metadata": meta})
    multi = {"speakerVoiceConfigs": [
        {"speaker": "A", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": a}}},
        {"speaker": "B", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": b}}}]}
    mode = (cfg.get("NARRATOR_GEMINI_MODE") or "CONVERSATIONAL").strip()
    if mode.lower() != "none":
        multi = {"mode": mode.upper(), **multi}
    return {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"temperature": temperature, "responseModalities": ["AUDIO"],
                                 "speechConfig": {"multiSpeakerVoiceConfig": multi}}}


def audio_to_mp3(audio, rate=24000):
    if audio[:4] == b"RIFF":  # WAV: ffmpeg reads the header
        args = ["-i", "pipe:0"]
    else:  # raw signed 16-bit little-endian PCM
        args = ["-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "pipe:0"]
    proc = subprocess.run(["ffmpeg", "-loglevel", "error", *args, "-b:a", "64k", "-f", "mp3", "pipe:1"],
                          input=audio, capture_output=True, check=True)
    return proc.stdout


PROVIDERS = {"edge": tts_edge, "elevenlabs": tts_elevenlabs, "gemini": tts_gemini, "openai": tts_openai}


def provider_for(lang, cfg):
    default = "release" if lang == "pt" else "edge"
    name = (cfg.get(f"NARRATOR_PROVIDER_{lang.upper()}") or cfg.get("NARRATOR_PROVIDER") or default).lower()
    if name == "release":  # made on GitHub, where the Gemini key lives; Hermes only downloads it
        return name, ""
    if name not in PROVIDERS:
        raise ConfigError(f"unknown NARRATOR_PROVIDER '{name}' (use one of release, {', '.join(PROVIDERS)})")
    if name in KEYED and (cfg.get("NARRATOR_ALLOW_KEYED_PROVIDERS") or "").strip().lower() != "yes":
        raise ConfigError(f"'{name}' needs an account and a key; set NARRATOR_ALLOW_KEYED_PROVIDERS=yes to use it "
                          "(edge is the free default)")
    key = "NARRATOR_GEMINI_VOICE" if name == "gemini" else f"NARRATOR_VOICE_{lang.upper()}"
    voice = cfg.get(key) or DEFAULT_VOICES[name][lang]
    return name, voice


def dialogue_turns(text):
    """[(speaker, line), …] from `A: …` / `B: …` paragraphs; lines without a label continue the last turn."""
    turns = []
    for para in [p.strip() for p in text.split("\n") if p.strip()]:
        m = DIALOGUE_TURN.match(para)
        if m:
            turns.append((m.group(1), m.group(2).strip()))
        elif turns:
            turns[-1] = (turns[-1][0], turns[-1][1] + " " + para)
        else:
            turns.append(("A", para))
    return turns


def group_turns(turns, limit):
    """Consecutive turns in groups of at most `limit` characters (a single long turn is split by chunk_text)."""
    groups, cur, size = [], [], 0
    for who, line in turns:
        for piece in chunk_text(line, limit):
            if cur and size + len(piece) > limit:
                groups.append(cur)
                cur, size = [], 0
            cur.append((who, piece))
            size += len(piece)
    if cur:
        groups.append(cur)
    return groups


def _with_retries(call, sleep):
    for wait in RETRY_WAITS + [None]:
        try:
            return call()
        except ConfigError:
            raise
        except Exception:
            if wait is None:
                raise
            sleep(wait)


def join_mp3(parts):
    """One MP3 from several. ffmpeg's concat copies the frames and drops each part's header; plain bytes otherwise."""
    if len(parts) < 2 or not shutil.which("ffmpeg"):
        return b"".join(parts)
    with tempfile.TemporaryDirectory() as tmp:
        names = []
        for i, part in enumerate(parts):
            names.append(os.path.join(tmp, f"{i:04d}.mp3"))
            with open(names[-1], "wb") as fh:
                fh.write(part)
        listing = os.path.join(tmp, "list.txt")
        with open(listing, "w") as fh:
            fh.writelines(f"file '{n}'\n" for n in names)
        out = os.path.join(tmp, "out.mp3")
        try:
            subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", listing, "-c", "copy",
                            out], capture_output=True, check=True)
            with open(out, "rb") as fh:
                return fh.read()
        except Exception:
            return b"".join(parts)


def synthesize(text, lang, cfg, tts=None, sleep=time.sleep, style="monologue", join=join_mp3, pause=None):
    """MP3 bytes for the whole script: each request with up to 4 tries on the same provider, then the parts joined.

    No fallback happens here: if this provider keeps failing, the error goes up (run() decides; see "Cost").
    `pause(seconds)` gives silent audio to put between parts; by default real silence for edge, nothing otherwise.
    """
    name, voice = provider_for(lang, cfg)
    if name == "release":
        raise ConfigError("the release provider downloads the MP3 made on GitHub; it does not synthesize")
    if pause is None:
        pause = silence_mp3 if (name == "edge" and tts is None) else (lambda _s: None)
    tts = tts or PROVIDERS[name]
    parts = []

    def speak(line, v):
        for kind, value in edge_segments(line):
            if kind == "pause":
                gap = pause(value)
                if gap:
                    parts.append(gap)
                continue
            for chunk in chunk_text(value, CHUNK_LIMIT[name]):
                parts.append(_with_retries(lambda c=chunk, v=v: tts(c, v, cfg), sleep))
    if style == "dialogue":
        a, b = dialogue_voices(name, lang, cfg)
        turns = dialogue_turns(text)
        if name == "gemini":  # one multi-speaker request per group of turns
            for group in group_turns(turns, CHUNK_LIMIT[name]):
                parts.append(_with_retries(
                    lambda g=group: tts(" ".join(l for _, l in g), voice, cfg, turns=g, voices=(a, b)), sleep))
        else:  # one request per turn, in that host's voice, with a short varied silence between turns
            for i, (who, line) in enumerate(turns):
                speak(line, a if who == "A" else b)
                if i < len(turns) - 1:
                    gap = pause(gap_after(" ".join(t for k, t in edge_segments(line) if k == "say")))
                    if gap:
                        parts.append(gap)
        return join(parts), name
    if name == "gemini":
        for chunk in chunk_text(text, CHUNK_LIMIT[name]):
            parts.append(_with_retries(lambda c=chunk: tts(c, voice, cfg), sleep))
        return join(parts), name
    for para in [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]:
        speak(para, voice)
    return join(parts), name


def duration_seconds(path, provider):
    if shutil.which("ffprobe"):
        try:
            out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                 capture_output=True, text=True, check=True).stdout.strip()
            return int(float(out))
        except Exception:
            pass
    return int(os.path.getsize(path) * 8 / BITRATE[provider])


# ---------------------------------------------------------------- gemini batch (half price, ready within hours)

GEMINI_BASE = "https://generativelanguage.googleapis.com/v1beta"
BATCH_DONE_BAD = {"FAILED", "CANCELLED", "EXPIRED"}


class GeminiUnavailable(Exception):
    """Gemini said no (no key, an HTTP error, a failed batch). The episode is made with edge instead."""


def gemini_api(method, path, cfg, payload=None, timeout=180):
    """One call to the Gemini API. The key goes in a header and never into a message, a log or the ledger."""
    key = secret(cfg, "GEMINI_API_KEY")
    if not key:
        raise GeminiUnavailable("GEMINI_API_KEY não está definida")
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(f"{GEMINI_BASE}/{path}", data=data, method=method,
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
    except urllib.error.HTTPError as e:
        if e.code >= 500:
            raise  # Google's side: try again on the next round
        raise GeminiUnavailable(f"HTTP {e.code}") from None
    return json.loads(body) if body.strip()[:1] in (b"{", b"[") else body


def gemini_requests(script, cfg):
    """The generateContent bodies for one episode: one, unless it is longer than about ten minutes of speech."""
    name, voice = "gemini", cfg.get("NARRATOR_GEMINI_VOICE") or DEFAULT_VOICES["gemini"][script["lang"]]
    if style_of(script) == "dialogue":
        voices = dialogue_voices(name, script["lang"], cfg)
        return [gemini_payload("", voice, cfg, group, voices)
                for group in group_turns(dialogue_turns(script["body"]), CHUNK_LIMIT[name])]
    return [gemini_payload(chunk, voice, cfg) for chunk in chunk_text(script["body"], CHUNK_LIMIT[name])]


def submit_batch(script, cfg, api=gemini_api):
    model = cfg.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
    reqs = gemini_requests(script, cfg)
    body = {"batch": {"display_name": f"okf-{episode_name(script)[:-4]}",
                      "input_config": {"requests": {"requests": [
                          {"request": r, "metadata": {"key": str(i)}} for i, r in enumerate(reqs)]}}}}
    data = api("POST", f"models/{model}:batchGenerateContent", cfg, body)
    name = data.get("name") or (data.get("metadata") or {}).get("name")
    if not name:
        raise GeminiUnavailable("o lote não voltou com um nome")
    return name, len(reqs)


def batch_state(data):
    state = (data.get("metadata") or {}).get("state") or data.get("state") or ""
    return state.split("_STATE_")[-1].upper()


def _audio_of(response):
    return base64.b64decode(response["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])


def batch_audio(data, cfg, api=gemini_api):
    """Audio of each request, in request order, from a finished batch (inline answers or a results file)."""
    out = data.get("response") or data.get("dest") or {}
    items = out.get("inlinedResponses")
    if isinstance(items, dict):
        items = items.get("inlinedResponses")
    if items is None and (out.get("responsesFile") or out.get("fileName")):
        fname = out.get("responsesFile") or out.get("fileName")
        raw = gemini_download(fname, cfg)
        items = [json.loads(line) for line in raw.decode().splitlines() if line.strip()]
    if not items:
        raise GeminiUnavailable("o lote terminou sem áudio")
    def key(i_item):
        i, item = i_item
        meta = item.get("metadata") or {}
        k = meta.get("key", item.get("key", i))
        return int(k) if str(k).isdigit() else i
    audios = []
    for _, item in sorted(enumerate(items), key=key):
        if item.get("error") or "response" not in item:
            raise GeminiUnavailable("uma parte do lote falhou")
        audios.append(_audio_of(item["response"]))
    return audios


def gemini_download(fname, cfg):
    key = secret(cfg, "GEMINI_API_KEY")
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/download/v1beta/{fname}:download?alt=media",
                                 headers={"x-goog-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise GeminiUnavailable(f"HTTP {e.code} ao baixar o resultado") from None


def batch_on(cfg):
    return (cfg.get("NARRATOR_GEMINI_BATCH") or "yes").strip().lower() != "no"


# ---------------------------------------------------------------- GitHub releases (Portuguese made where the key is)
# Hermes keeps provider keys away from scripts, so the Gemini key lives as a GitHub Actions secret in the OKF repo.
# The workflow there runs this same file with --publish-release and attaches each Portuguese MP3 to a monthly
# pre-release (tag audio-YYYY-MM). On Hermes the provider "release" downloads it; nothing needs a key.

GITHUB_API = "https://api.github.com"
GITHUB_UPLOADS = "https://uploads.github.com"


def release_repo(cfg):
    return cfg.get("NARRATOR_RELEASE_REPO") or cfg.get("GITHUB_REPOSITORY") or "DigoKenji/News-Knowledge-Base"


def release_tag(script):
    d = script.get("date")
    return f"audio-{d:%Y-%m}" if d else "audio-undated"


def release_asset_name(path):
    """`pt-br/audio/security/2026-12-12-x.md` -> `PT-security-2026-12-12-x.mp3` (one name, both sides)."""
    parts = path.replace(os.sep, "/").split("/")
    lang = "PT" if parts[0] == "pt-br" else "EN"
    rest = parts[2:] if parts[0] == "pt-br" else parts[1:]
    name = "-".join(rest)
    name = name[:-3] if name.endswith(".md") else name
    return re.sub(r"[^\w.-]+", "-", f"{lang}-{name}") + ".mp3"


def release_deadline_passed(script, now, deadline="12:00"):
    try:
        hh, mm = (int(x) for x in deadline.split(":"))
    except ValueError:
        hh, mm = 12, 0
    d = script.get("date")
    if d is None or d < now.date():
        return True
    return d == now.date() and (now.hour, now.minute) >= (hh, mm)


def http_get(url, headers=None, timeout=300):
    req = urllib.request.Request(url, headers={"User-Agent": "okf-narrator", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def release_assets(tag, cfg, get=http_get):
    """{asset name: {"url", "label", "id"}} of the release `tag`, or {} when it does not exist yet. No token needed:
    the OKF repo is public."""
    try:
        raw = get(f"{GITHUB_API}/repos/{release_repo(cfg)}/releases/tags/{tag}",
                  {"Accept": "application/vnd.github+json"})
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {}
        raise
    data = json.loads(raw)
    return {a["name"]: {"url": a["browser_download_url"], "label": a.get("label") or "", "id": a["id"]}
            for a in data.get("assets", [])}


def github_api(method, url, cfg, payload=None, data=None, ctype="application/json"):
    """One authenticated GitHub call from the workflow (GITHUB_TOKEN, never printed). Returns parsed JSON, or None for
    404 and empty answers."""
    token = cfg.get("GITHUB_TOKEN")
    if not token:
        raise ConfigError("GITHUB_TOKEN is not set (the workflow passes github.token)")
    body = json.dumps(payload).encode() if payload is not None else data
    req = urllib.request.Request(url, data=body, method=method, headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "User-Agent": "okf-narrator",
        "X-GitHub-Api-Version": "2022-11-28", **({"Content-Type": ctype} if body is not None else {})})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            raw = r.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    return json.loads(raw) if raw.strip() else None


def publish_release(okf, cfg, *, date=None, force=False, gh=github_api, run_fn=None,
                    log=lambda *a: print(*a, file=sys.stderr)):
    """In the OKF repo's workflow: make the Portuguese episodes that have no MP3 in their release yet, with Gemini,
    and attach them. A Gemini failure still gives an MP3 (immediate request, then the free edge voice), labelled so
    Hermes adds "· voz Edge" to the caption."""
    if not secret(cfg, "GEMINI_API_KEY"):
        raise ConfigError("the GEMINI_API_KEY secret is not set in this repository (Settings > Secrets and variables > "
                          "Actions); nothing was made, and Hermes uses the edge voice at the deadline")
    repo = release_repo(cfg)
    today = date or dt.date.today()
    days = 0 if date else int(cfg.get("NARRATOR_DAYS") or 1)
    found = find_scripts(okf, days, today=today)
    releases = {}

    def release(tag, create=False):
        if tag not in releases or (create and releases[tag] is None):
            rel = gh("GET", f"{GITHUB_API}/repos/{repo}/releases/tags/{tag}", cfg)
            if rel is None and create:
                rel = gh("POST", f"{GITHUB_API}/repos/{repo}/releases", cfg, {
                    "tag_name": tag, "target_commitish": cfg.get("GITHUB_SHA") or "main",
                    "name": f"Áudios {tag[len('audio-'):]}", "prerelease": True, "make_latest": "false",
                    "body": "MP3 em português feitos pelo workflow pt-audio (Gemini). O Hermes baixa daqui."})
            releases[tag] = rel
        return releases[tag]

    def assets(tag):
        rel = release(tag)
        return {a["name"]: a for a in (rel or {}).get("assets", [])}

    todo = [s for s in found if s["lang"] == "pt" and (force or release_asset_name(s["path"]) not in assets(release_tag(s)))]
    if not todo:
        log("nothing to make: every Portuguese episode in the window already has its MP3")
        return {"made": [], "failed": [], "pending": [], "uploaded": []}
    work = tempfile.mkdtemp(prefix="okf-narrator-")
    todo_paths = {s["path"] for s in todo}
    save_ledger(os.path.join(work, "sent.json"), {"sent": {s["path"]: {"skip": True} for s in found
                                                           if s["path"] not in todo_paths}, "failed": {}})
    run_cfg = {**cfg, "NARRATOR_PROVIDER_PT": "gemini", "NARRATOR_ALLOW_KEYED_PROVIDERS": "yes",
               "NARRATOR_STATE": os.path.join(work, "sent.json"), "NARRATOR_OUTBOX": os.path.join(work, "out"),
               "NARRATOR_DAYS": str(days), "NARRATOR_BATCH_FALLBACK": "interactive"}
    run_cfg.setdefault("NARRATOR_BATCH_GIVE_UP_HOURS", "2.5")
    run_cfg.setdefault("NARRATOR_BATCH_WAIT_MINUTES", "160")
    result = (run_fn or run)(okf, run_cfg, today=today, log=log)
    by_path = {s["path"]: s for s in found}
    uploaded = []
    for ep in result["made"]:
        s = by_path[ep["path"]]
        tag, name = release_tag(s), release_asset_name(s["path"])
        rel = release(tag, create=True)
        old = assets(tag).get(name)
        if old:
            gh("DELETE", f"{GITHUB_API}/repos/{repo}/releases/assets/{old['id']}", cfg)
        label = "edge" if ep["caption"].endswith("· voz Edge") else "gemini"
        with open(ep["file"], "rb") as fh:
            up = gh("POST", f"{GITHUB_UPLOADS}/repos/{repo}/releases/{rel['id']}/assets?name={name}&label={label}",
                    cfg, data=fh.read(), ctype="audio/mpeg")
        rel.setdefault("assets", [])
        rel["assets"] = [a for a in rel["assets"] if a["name"] != name] + [up or {"name": name, "id": 0}]
        uploaded.append(f"{tag}/{name} ({label})")
        log(f"uploaded {tag}/{name} ({label})")
    result["uploaded"] = uploaded
    return result


# ---------------------------------------------------------------- episodes

LANG_LABELS = {"pt": "🇧🇷 PT", "en": "🇺🇸 EN"}
OUTBOX_DAYS = 7


def lang_label(script):
    return LANG_LABELS.get(script.get("lang"), (script.get("lang") or "").upper())


def episode_title(script):
    return f"{lang_label(script)} · {script['fields'].get('title', script['path'])}"


def caption_for(script, seconds=None):
    """The text line Hermes sends with the audio: language label first, then title and length."""
    line = episode_title(script)
    if seconds:
        line += f" ({max(1, round(seconds / 60))} min)"
    elif script["fields"].get("est_minutes"):
        line += f" (~{script['fields']['est_minutes']} min)"
    return line.replace("\n", " ")


def episode_name(script):
    """File name without spaces, so a MEDIA: line stays one token: PT-2026-12-12-<slug>.mp3."""
    base = re.sub(r"[^\w.-]+", "-", os.path.basename(script["path"]))[:-3]
    return f"{script['lang'].upper()}-{base}.mp3"


def tag_mp3(path, script):
    """Write the title (with the language label) into the MP3 so Telegram's player shows it. Needs ffmpeg."""
    if not shutil.which("ffmpeg"):
        return
    tmp = path + ".tag.mp3"
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-c", "copy",
                        "-metadata", f"title={episode_title(script)}", "-metadata", "artist=Project News",
                        "-id3v2_version", "3", tmp], check=True, capture_output=True, timeout=120)
        os.replace(tmp, path)
    except Exception:
        if os.path.exists(tmp):
            os.unlink(tmp)


def clean_outbox(outbox, now=None):
    now = now or time.time()
    for dirpath, _, files in os.walk(outbox):
        for f in files:
            full = os.path.join(dirpath, f)
            if now - os.path.getmtime(full) > OUTBOX_DAYS * 86400:
                os.unlink(full)


def save_episode(script, mp3, provider, cfg):
    outbox = os.path.expanduser(cfg.get("NARRATOR_OUTBOX") or "~/.hermes/narrator/outbox")
    folder = os.path.join(outbox, str(script["date"] or "undated"))
    os.makedirs(folder, exist_ok=True)
    path = os.path.abspath(os.path.join(folder, episode_name(script)))
    with open(path, "wb") as fh:
        fh.write(mp3)
    tag_mp3(path, script)
    return {"file": path, "caption": caption_for(script, duration_seconds(path, provider))}


# ---------------------------------------------------------------- ledger

def load_ledger(path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    data.setdefault("sent", {})
    data.setdefault("failed", {})
    return data


def save_ledger(path, data):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False, default=str)
    os.replace(tmp, path)


# ---------------------------------------------------------------- main

def style_of(script):
    return "dialogue" if (script["fields"].get("style") or "").strip().lower() == "dialogue" else "monologue"


def run(okf, cfg, *, dry_run=False, only=None, test=False, today=None, synth=synthesize, saver=save_episode,
        notify=None, log=lambda *a: print(*a, file=sys.stderr), api=gemini_api, sleep=time.sleep,
        clock=time.time, poll=30, get=http_get, now=None):
    ledger_path = os.path.expanduser(cfg.get("NARRATOR_STATE") or "~/.hermes/narrator/sent.json")
    ledger = load_ledger(ledger_path)
    days = int(cfg.get("NARRATOR_DAYS") or 3)
    scripts = find_scripts(okf, days, today=today, only=only)
    todo = [s for s in scripts if only or s["path"] not in ledger["sent"]]
    if dry_run:
        for s in todo:
            name, voice = provider_for(s["lang"], cfg)
            how = " batch" if name == "gemini" and batch_on(cfg) and not test else ""
            if name == "release":
                how, voice = f" from {release_repo(cfg)}", release_asset_name(s["path"])
            log(f"would make {s['path']} ({s['lang']}, {name}{how}, {voice}, {style_of(s)})")
        return {"made": [], "failed": [], "pending": [s["path"] for s in todo]}
    if not test:
        clean_outbox(os.path.expanduser(cfg.get("NARRATOR_OUTBOX") or "~/.hermes/narrator/outbox"))
    made, failed, notes = [], [], []
    jobs = ledger.setdefault("batches", {})

    def record(s, mp3, provider, edge_because=None):
        episode = saver(s, mp3, provider, cfg)
        if edge_because:
            episode["caption"] += " · voz Edge"
        if not test:  # a test file is not recorded, so the real round still delivers it
            ledger["sent"][s["path"]] = {"lang": s["lang"], "provider": provider, "file": episode["file"],
                                         "made_at": dt.datetime.now().isoformat(timespec="seconds")}
            ledger["failed"].pop(s["path"], None)
            jobs.pop(s["path"], None)
            save_ledger(ledger_path, ledger)
        made.append({"path": s["path"], **episode})
        log(f"made {s['path']} ({provider})")

    def fail(s, e):
        entry = ledger["failed"].setdefault(s["path"], {"attempts": 0, "notified": False})
        entry["attempts"] += 1
        entry["last_error"] = f"{type(e).__name__}: {e}"[:300]
        if entry["attempts"] >= MAX_ATTEMPTS and not entry["notified"] and notify:
            notify(f"Áudio {lang_label(s)} de \"{s['fields'].get('title', s['path'])}\" não saiu depois de "
                   f"{entry['attempts']} tentativas.")
            entry["notified"] = True
        save_ledger(ledger_path, ledger)
        failed.append(s["path"])
        log(f"failed {s['path']}: {entry['last_error']}")

    def make(s, use_cfg, edge_because=None):
        try:
            mp3, provider = synth(s["body"], s["lang"], use_cfg, style=style_of(s))
            record(s, mp3, provider, edge_because)
        except ConfigError:
            raise
        except Exception as e:  # one script failing never stops the others
            fail(s, e)

    def with_edge(s, reason):
        """Gemini said no for this episode: make it with the free edge voice and say why (never a paid provider)."""
        if not test:
            jobs[s["path"]] = {"edge": True, "reason": reason}
            save_ledger(ledger_path, ledger)
        title = s["fields"].get("title", s["path"])
        notes.append(f"🎧 O Gemini não fez \"{title}\" ({reason}); saiu com a voz Edge.")
        log(f"gemini unavailable for {s['path']}: {reason}; using edge")
        make(s, {**cfg, f"NARRATOR_PROVIDER_{s['lang'].upper()}": "edge"}, reason)

    def immediate_or_edge(s, reason):
        """A batch that failed or took too long: one immediate Gemini request first, if configured, then edge."""
        if (cfg.get("NARRATOR_BATCH_FALLBACK") or "edge").strip().lower() == "interactive":
            log(f"batch for {s['path']} gave up ({reason}); trying one immediate request")
            try:
                mp3, provider = synth(s["body"], s["lang"], {**cfg, "NARRATOR_GEMINI_BATCH": "no"}, style=style_of(s))
                record(s, mp3, provider)
                return
            except ConfigError:
                raise
            except Exception as e:
                reason = str(e)[:120] if isinstance(e, GeminiUnavailable) else type(e).__name__
        with_edge(s, reason)

    queue, from_release = [], []
    for s in todo:
        name = provider_for(s["lang"], cfg)[0]
        if name == "gemini" and jobs.get(s["path"], {}).get("edge") and not test:
            with_edge(s, jobs[s["path"]].get("reason", "falhou antes"))
        elif name == "release":
            from_release.append(s)
        elif name == "gemini" and batch_on(cfg) and not test:
            queue.append(s)
        elif name == "gemini":  # --test: one immediate request at the normal price, falls back the same way
            try:
                mp3, provider = synth(s["body"], s["lang"], cfg, style=style_of(s))
                record(s, mp3, provider)
            except ConfigError:
                raise
            except Exception as e:
                with_edge(s, str(e)[:120] if isinstance(e, GeminiUnavailable) else type(e).__name__)
        else:
            make(s, cfg)

    # Episodes made on GitHub (the Gemini key lives there, never on Hermes): download what is ready. Past the
    # deadline (NARRATOR_RELEASE_DEADLINE, default 12:00 on the script's day), make it here with the free edge voice.
    waiting_release = []
    assets_by_tag = {}
    deadline_text = cfg.get("NARRATOR_RELEASE_DEADLINE") or "12:00"
    for s in from_release:
        title = s["fields"].get("title", s["path"])
        tag = release_tag(s)
        if tag not in assets_by_tag:
            try:
                assets_by_tag[tag] = release_assets(tag, cfg, get)
            except Exception as e:  # GitHub not reachable now: treat as not ready
                log(f"release {tag} not readable now: {type(e).__name__}")
                assets_by_tag[tag] = None
        asset = (assets_by_tag[tag] or {}).get(release_asset_name(s["path"]))
        if asset:
            try:
                mp3 = get(asset["url"])
                edge_made = asset.get("label") == "edge"
                record(s, mp3, "edge" if edge_made else "gemini", "GitHub" if edge_made else None)
            except Exception as e:
                fail(s, e)
        elif only or test:
            notes.append(f"🎧 O áudio de \"{title}\" ainda não está no GitHub.")
            waiting_release.append(s)
        elif release_deadline_passed(s, now or dt.datetime.now(), deadline_text):
            notes.append(f"🎧 O áudio do Gemini de \"{title}\" não ficou pronto até {deadline_text}; saiu com a voz Edge.")
            log(f"no release asset for {s['path']} by {deadline_text}; using edge")
            make(s, {**cfg, f"NARRATOR_PROVIDER_{s['lang'].upper()}": "edge"}, "release")
        else:
            waiting_release.append(s)

    # Gemini batch: submit what is new (once: a submit is not idempotent), then follow every open batch for a while.
    for s in queue:
        if s["path"] in jobs:
            continue
        try:
            job, parts = submit_batch(s, cfg, api)
        except Exception as e:
            with_edge(s, str(e)[:120] if isinstance(e, GeminiUnavailable) else type(e).__name__)
            continue
        jobs[s["path"]] = {"job": job, "submitted_at": clock(), "parts": parts}
        save_ledger(ledger_path, ledger)
        log(f"submitted {s['path']} as {job}")
    open_ = [s for s in queue if jobs.get(s["path"], {}).get("job")]
    wait = float(cfg.get("NARRATOR_BATCH_WAIT_MINUTES") or 8) * 60
    give_up = float(cfg.get("NARRATOR_BATCH_GIVE_UP_HOURS") or 6) * 3600
    deadline = clock() + wait
    while open_:
        still = []
        for s in open_:
            entry = jobs[s["path"]]
            try:
                data = api("GET", entry["job"], cfg)
            except GeminiUnavailable as e:
                with_edge(s, str(e))
                continue
            except Exception as e:  # network or Google's side: keep following it
                log(f"batch {entry['job']} not readable now: {type(e).__name__}")
                data = {}
            state = batch_state(data) if data else ""
            if state == "SUCCEEDED":
                try:
                    audios = batch_audio(data, cfg, api)
                    record(s, join_mp3([audio_to_mp3(a) for a in audios]), "gemini")
                except Exception as e:
                    with_edge(s, str(e)[:120] if isinstance(e, GeminiUnavailable) else type(e).__name__)
            elif state in BATCH_DONE_BAD:
                immediate_or_edge(s, f"lote {state.lower()}")
            elif clock() - entry["submitted_at"] > give_up:
                try:
                    api("POST", f"{entry['job']}:cancel", cfg, {})
                except Exception:
                    pass
                immediate_or_edge(s, f"lote sem resposta em {give_up / 3600:g} h")
            else:
                still.append(s)
        open_ = still
        if not open_ or clock() >= deadline:
            break
        sleep(poll)
    for s in open_:
        log(f"waiting on batch for {s['path']}")
    for s in waiting_release:
        log(f"waiting on GitHub for {s['path']}")
    return {"made": made, "failed": failed, "pending": [s["path"] for s in open_ + waiting_release], "notes": notes}


def delivery_text(result, notes):
    """What Hermes delivers: one caption line and one MEDIA: line per episode, or the silent-tick marker."""
    lines = []
    if result["made"]:
        lines.append(f"🎧 {len(result['made'])} episódio(s) novo(s)")
    for ep in result["made"]:
        lines += ["", ep["caption"], f"MEDIA:{ep['file']}"]
    if result["failed"]:
        lines += ["", f"{len(result['failed'])} áudio(s) falharam e ficam para a próxima rodada."]
    extra = result.get("notes", []) + notes
    if extra:
        lines += [""] + extra
    return "\n".join(lines).strip() or '{"wakeAgent": false}'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--okf", required=True, help="local clone of News-Knowledge-Base")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", help="one script path, relative to the OKF root (makes it even if already made)")
    ap.add_argument("--test", action="store_true", help="do not record in the ledger (to try one file)")
    ap.add_argument("--publish-release", action="store_true",
                    help="OKF workflow only: make Portuguese MP3s with Gemini and attach them to the GitHub release")
    ap.add_argument("--date", help="with --publish-release: only scripts of this day (YYYY-MM-DD)")
    ap.add_argument("--force", action="store_true", help="with --publish-release: remake MP3s that already exist")
    args = ap.parse_args(argv)
    cfg = dict(os.environ)
    if args.publish_release:
        try:
            day = dt.date.fromisoformat(args.date) if args.date else None
        except ValueError:
            print(f"--date must be YYYY-MM-DD, got {args.date!r}")
            return 2
        try:
            result = publish_release(args.okf, cfg, date=day, force=args.force)
        except ConfigError as e:
            print(f"config error: {e}")
            return 2
        for line in result["uploaded"]:
            print(f"uploaded {line}")
        for path in result["failed"]:
            print(f"failed {path}")
        for path in result["pending"]:
            print(f"still waiting {path}")
        return 1 if result["failed"] or result["pending"] else 0
    notes = []
    try:
        result = run(args.okf, cfg, dry_run=args.dry_run, only=args.only, test=args.test, notify=notes.append)
    except ConfigError as e:
        # stdout reaches Kenji through Hermes, so a setup problem is never silent
        print(f"🎧 Áudio parado por configuração: {e}")
        print(f"config error: {e}", file=sys.stderr)
        return 2
    if args.dry_run:
        print(f"{len(result['pending'])} áudio(s) a fazer")
    else:
        print(delivery_text(result, notes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
