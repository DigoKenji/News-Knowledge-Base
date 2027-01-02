# Concepts — AI/ML Engineering

Grouped by subdomain, following the taxonomy on the [domain page](/domains/ai-ml.md) (ACM Computing Classification System 2012 (Computing methodologies: Machine learning, Artificial intelligence)). **core** marks core vocabulary; ↗ marks a concept whose home is another theme.

## ML fundamentals

- [Artificial intelligence](/concepts/ai-ml/artificial-intelligence.md) — core
- [Machine learning](/concepts/ai-ml/machine-learning.md) — core
- [Overfitting and generalisation](/concepts/ai-ml/overfitting.md) — core
- [Reinforcement learning](/concepts/ai-ml/reinforcement-learning.md) — core
- [Supervised learning](/concepts/ai-ml/supervised-learning.md) — core
- [Training vs inference](/concepts/ai-ml/training-vs-inference.md) — core
- [Unsupervised and self-supervised learning](/concepts/ai-ml/unsupervised-learning.md) — core
- [Regularization and the bias-variance trade-off](/concepts/ai-ml/regularization.md) — **draft**
- [Credit assignment](/concepts/ai-ml/credit-assignment.md) — **draft**

## Classical ML

- [RBF network](/concepts/ai-ml/rbf-network.md)
- [Support vector machine](/concepts/ai-ml/svm.md)

## Deep learning

- [Embedding](/concepts/ai-ml/embedding.md) — core
- [Neural networks and deep learning](/concepts/ai-ml/deep-learning.md) — core
- [Transformer and attention](/concepts/ai-ml/transformer.md) — core
- [Generative models (VAE, GAN, diffusion, autoregressive)](/concepts/ai-ml/generative-models.md) — **draft**
- [Gradient descent and backpropagation](/concepts/ai-ml/gradient-descent-backpropagation.md) — **draft**
- [Joint-embedding predictive architecture (JEPA)](/concepts/ai-ml/jepa.md)
- [Logit](/concepts/ai-ml/logit.md) — **draft**
- [Mixture of experts](/concepts/ai-ml/mixture-of-experts.md)
- [Multi-head latent attention](/concepts/ai-ml/multi-head-latent-attention.md)
- [Rotary position embedding (RoPE)](/concepts/ai-ml/rope.md)
- [World models](/concepts/ai-ml/world-models.md) — **draft**
- [Linear attention](/concepts/ai-ml/linear-attention.md) — **draft**

## NLP

- [Tokenization](/concepts/ai-ml/tokenization.md) — **draft**

## LLM engineering

- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md) — core
- [AI gateway](/concepts/ai-ml/ai-gateway.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [Distillation](/concepts/ai-ml/distillation.md)
- [Fine-tuning](/concepts/ai-ml/fine-tuning.md) — **draft**
- [Goodput](/concepts/ai-ml/goodput.md)
- [In-context learning](/concepts/ai-ml/in-context-learning.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [KV cache](/concepts/ai-ml/kv-cache.md)
- [Low-rank adaptation (LoRA)](/concepts/ai-ml/lora.md)
- [Prefill-decode disaggregation](/concepts/ai-ml/prefill-decode-disaggregation.md)
- [Prompt engineering](/concepts/ai-ml/prompt-engineering.md) — **draft**
- [Quantization](/concepts/ai-ml/quantization.md) — **draft**
- [Speculative decoding](/concepts/ai-ml/speculative-decoding.md)
- [Structured decision model](/concepts/ai-ml/structured-decision-model.md)
- [Hallucination](/concepts/ai-ml/hallucination.md) — **draft**
- [Open-weight model](/concepts/ai-ml/open-weight-model.md) — **draft**
- [Local inference](/concepts/ai-ml/local-inference.md) — **draft**
- [KV-cache-aware routing](/concepts/ai-ml/kv-cache-aware-routing.md) — **draft**
- [Direct preference optimization (DPO)](/concepts/ai-ml/direct-preference-optimization.md) — **draft**

## Retrieval and RAG

- [GraphRAG](/concepts/ai-ml/graph-rag.md)
- [Parent-child chunking](/concepts/ai-ml/parent-child-chunking.md)
- [Retrieval-augmented generation](/concepts/ai-ml/rag.md)
- [Semantic search](/concepts/ai-ml/semantic-search.md)
- [Vectorless RAG](/concepts/ai-ml/vectorless-rag.md)
- ↗ [Knowledge graph](/concepts/data/knowledge-graph.md) — home: Data & Data Science
- ↗ [Ontology](/concepts/data/ontology.md) — home: Data & Data Science
- [Cross-encoder](/concepts/ai-ml/cross-encoder.md) — **draft**
- ↗ [Inverted index](/concepts/data/inverted-index.md) — home: Data & Data Science

## AI agents

- [Adversarial review](/concepts/ai-ml/adversarial-review.md) — **draft**
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Agent memory](/concepts/ai-ml/agent-memory.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- ↗ [AI security and adversarial machine learning](/concepts/security/ai-security.md) — home: Cybersecurity
- ↗ [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md) — home: Cybersecurity
- ↗ [Memory poisoning](/concepts/security/memory-poisoning.md) — home: Cybersecurity
- ↗ [Sandboxed Execution](/concepts/security/sandboxed-execution.md) — home: Cybersecurity
- [Turn detection](/concepts/ai-ml/turn-detection.md) — **draft**
- [LLM wiki](/concepts/ai-ml/llm-wiki.md) — **draft**
- ↗ [Agent identity](/concepts/security/agent-identity.md) — home: Cybersecurity
- ↗ [Tool-call guard](/concepts/security/tool-call-guard.md) — home: Cybersecurity
- [Ralph loop](/concepts/ai-ml/ralph-loop.md) — **draft**
- [Verification loop](/concepts/ai-ml/verification-loop.md) — **draft**
- [Agent skill](/concepts/ai-ml/agent-skill.md) — **draft**

## Evaluation

- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md) — core
- [Calibration](/concepts/ai-ml/calibration.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [Position bias](/concepts/ai-ml/position-bias.md)
- [Verifier](/concepts/ai-ml/verifier.md)
- [Answer coverage](/concepts/ai-ml/answer-coverage.md) — **draft**
- [Abstention](/concepts/ai-ml/abstention.md) — **draft**
- [Distributional guarantee](/concepts/ai-ml/distributional-guarantee.md) — **draft**
- [Decision threshold](/concepts/ai-ml/decision-threshold.md) — **draft**
- [pass@k and pass^k](/concepts/ai-ml/pass-k-reliability.md) — **draft**
- [Reward hacking](/concepts/ai-ml/reward-hacking.md) — **draft**
- ↗ [Inter-annotator agreement](/concepts/data/inter-annotator-agreement.md) — home: Data & Data Science

## MLOps

- [Feature store](/concepts/ai-ml/feature-store.md)
- [MLOps and LLMOps](/concepts/ai-ml/mlops-llmops.md) — **draft**
- [Model serving](/concepts/ai-ml/model-serving.md) — **draft**

## ML governance

- [Concept drift](/concepts/ai-ml/concept-drift.md)
- [Data drift](/concepts/ai-ml/data-drift.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md) — **draft**
- [Shadow AI](/concepts/ai-ml/shadow-ai.md) — **draft**
- [Model risk management](/concepts/ai-ml/model-risk-management.md) — **draft**
