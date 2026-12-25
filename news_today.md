# Recursive Harness Loops, 2KB Tokens, and Production MCP Schemas

*2026-12-25 · 7 stories*

![Top AI stories for 2026-12-25](https://coronring.github.io/NewsRing/today.png)

Today's digest covers vLLM's packed v0.36.0 release, a new benchmark dissecting recursive agent harness self-improvement, and Google's production MCP architecture for enterprise supply chains. We also look at extreme 2KB KV cache compression, multi-turn requirement drift in coding agents, and precise weight editing without refusal vectors.

## Across AI today

- **vLLM 0.36.0 adds Qwen4 MoE support across GPUs** The release brings Qwen4 MoE support across NVIDIA, AMD ROCm, and Intel XPU alongside RedHat NVFP4 quantization recipes. ([github.com](https://github.com/vllm-project/vllm/releases/tag/v0.36.0))
- **RSIBench tests if AI agents can improve their own harnesses** A new benchmark evaluates whether language model agents can recursively evolve their context engineering, prompt scaffolds, and tools. ([huggingface.co](https://huggingface.co/papers/2612.41450))
- **Anthropic formalizes quantum topology in Lean** Anthropic engineers worked with mathematicians to build a Lean library that formalizes the current state of quantum topology. ([anthropic.com](https://www.anthropic.com/research/tools-for-a-golden-library))

## 1. vLLM v0.36.0 adds Qwen4 MoE support, native FP8-KV, and Anthropic API endpoints

vLLM released version 0.36.0, packing 1,055 commits that introduce full Qwen4 MoE support across NVIDIA, AMD ROCm, and Intel XPU hardware alongside RedHat NVFP4 quantization. The engine updates feature native FP8-KV attention on Hopper via FlashAttention 4, a CAKE attention backend, and specialized decode routines yielding over 11% E2E throughput gains for GLM-5.3-Flash. On the API side, the Rust frontend adds disaggregated prefill/decode forwarding for Anthropic `/v1/messages` endpoints alongside client-side tool search and native gpt-oss Harmony rendering.

**Why it matters:** Brings native NVFP4/FP8 KV caching options, specialized MoE decode kernels, and Anthropic tool-calling protocol support directly into vLLM's serving stack.

[github.com](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) · via vLLM releases

## 2. RSIBench shows agents can revise harnesses, but generalization often overfits

Researchers introduced RSIBench to test whether LLM agents can recursively improve their own execution harnesses using open-source Pi modules over task trajectories. Evaluating seven frontier models across 100 containerized tasks revealed that while Claude Opus 5 achieved an 8.33 percentage point lift on held-out tasks, GPT-5.5 overfit to training tasks and dropped 8.33 percentage points on test sets. Out of 140 proposed harness revisions across all runs, only 32 passed the training evaluation gate, with progress quickly stalling after early rounds.

**Why it matters:** Provides hard empirical data on agent self-improvement harness loops, demonstrating how easily training-set gains overfit and break held-out generalization.

[huggingface.co](https://huggingface.co/papers/2612.41450) · [huggingface.co](https://huggingface.co/papers/2612.41368) · via HF Daily Papers

## 3. How Google uses ADK and MCP to govern internal data center supply chain agents

Google detailed its internal data center supply chain AI platform built on Gemini 4 Hydrogen, Agent Development Kit (ADK), and Model Context Protocol (MCP). To prevent models from hallucinating joins over wide enterprise schemas, the system routes queries through a concept-first semantic catalog before executing AST-validated SQL via sqlglot under strict two-tier IAM guardrails. The architecture exposes a unified Remote MCP layer that serves both interactive operations workflows and IDE coding agents, catching a major bulk chiller inventory shortfall ahead of a campus build.

**Why it matters:** Illustrates how to safely deploy enterprise MCP tools by wrapping LLM text generation in deterministic semantic routers and AST-checked SQL execution boundaries.

[developers.googleblog.com](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/) · [discussion](https://news.ycombinator.com/item?id=51051727) · via Hacker News front page

## 4. Cross-layer KV cache compression packs a token's keys and values into 2KB

A new paper presents a KV cache compression technique that encodes all layer key-value pairs of a token into a single shared 2KB int4 code, achieving a 64x to 72x reduction in memory footprint on Qwen3-4B and Llama-3.1-8B. Layer attention runs directly against these codes using a fused Triton kernel with depth-local cyclic slices, avoiding any back-conversion to bf16 during decoding. Without fine-tuning base LLM weights, the lightweight linear codec trains offline in a few hours and scales 24GB L4 GPUs up to 64 concurrent 32k sequences while retaining over 98.8% of exact accuracy on LongBench.

**Why it matters:** Dramatically cuts per-token KV memory traffic and footprint, making extreme batch sizes and long contexts feasible on single mid-range GPUs.

[huggingface.co](https://huggingface.co/papers/2612.40502) · via HF Daily Papers

## 5. 3DGameAgentBench exposes regression bugs in multi-turn coding agents

The new 3DGameAgentBench benchmark evaluates coding agents across 65 browser-based 3D games and 529 multi-turn user requests featuring shifting, conflicting, or retracted requirements. Across 1,525 evaluated builds, 25 of the 53 agent outputs that passed all final-turn tests actually broke earlier requirements that were still supposed to be in force. The top agent configurations swapped ranks once historical test suites were continuously re-executed alongside new feature checks.

**Why it matters:** Highlights a key flaw in standard agent evals by showing how final-step acceptance checks miss requirement regressions over long-horizon, multi-turn interactions.

[huggingface.co](https://huggingface.co/papers/2612.41291) · via HF Daily Papers

## 6. Rogue edits open-weight model refusals via Givens rotations of MLP neurons

Rogue is an open-source tool for editing refusal behavior in open-weight models like Qwen4 and Gemma 4 without training vectors or fine-tuning weights. The method identifies MLP neurons that fire during refusals and applies a 90° Givens rotation against unselected partner neurons, preserving matrix singular values while clearing refusal outputs. It tracks a maximum loss drift budget of 0.32 nats per token on harmless prompts to ensure general capabilities remain intact during iterative editing rounds.

**Why it matters:** Offers a deterministic linear algebra approach to modifying model safety boundaries without fine-tuning artifacts or refusal vector degradation.

[github.com](https://github.com/italianconcerto/roguelm) · [discussion](https://news.ycombinator.com/item?id=51051890) · via Hacker News front page

## 7. llama.cpp b13714 optimizes Qwen4 prefill for Adreno OpenCL

The latest llama.cpp release b13714 introduces OpenCL optimizations targeting narrow-batch matrix multiplications and Qwen4 prefill workloads. The performance improvements specifically target Snapdragon Adreno GPUs running under the OpenCL backend. The update builds on recent Adreno GPU and Hexagon NPU setup toolchain updates in the codebase.

**Why it matters:** Improves edge inference throughput for Qwen4 prefill on mobile Qualcomm hardware.

[github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13714) · [github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13713) · via llama.cpp releases

## Quick hits

- ReSink demonstrates that evicting KV history while retaining recurrent state in hybrid linear-attention models breaks attention sinks and triggers severe generation loops. ([huggingface.co](https://huggingface.co/papers/2612.32186))
- AWS published a CloudFormation template to deploy a self-correcting Text-to-SQL agent using the Strands Agents SDK and Bedrock semantic caching. ([aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/build-a-self-correcting-text-to-sql-agent-with-semantic-caching-on-amazon-bedrock/))
- A Hacker News discussion scrutinizes Anthropic's privacy terms regarding how opted-out user traces are separated from model training versus research environments. ([news.ycombinator.com](https://news.ycombinator.com/item?id=51050528))
- Qwen4-35B-A3B is trending on Hugging Face as a popular open multimodal vision-text checkpoint. ([huggingface.co](https://huggingface.co/Qwen/Qwen4-35B-A3B))

Until tomorrow, keep your harnesses tight and your KV caches compressed.

---

Written by [NewsRing](https://github.com/CoronRing/NewsRing). Get your own feed, in your own tone.

<sub>35 of 35 sources read. 115 candidates, 115 reviewed, gemini/gemini-3.8-flash, 408s, 3 model calls, $0.1352.</sub>
