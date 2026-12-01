# Harness Architecture, Unlearning Flaws, and Benchmark Reality Checks

*2026-11-30 · 8 stories*

![Top AI stories for 2026-11-30](https://coronring.github.io/NewsRing/today.png)

Today's digest examines how agent harnesses shape performance as much as model weights, why standard unlearning evaluations are easily fooled, and how new benchmarks test multimodal perception and dynamic tool search.

## Across AI today

- **Anthropic Research Confirms Post-Quantum Cryptography Safety** Anthropic published new math showing lattice-based post-quantum cryptography standards remain secure against known quantum algorithms. ([blog.cloudflare.com](https://blog.cloudflare.com/pq-is-still-safe/))
- **Mistral Releases Clipstral Multimodal Embedding Model** Clipstral is an open-weight 1.2B model that unifies text, image, and video embeddings into a single representation space. ([mistral.ai](https://mistral.ai/news/mistral-multimodal-embed))
- **Microsoft Study Finds Standard AI Unlearning Tests Fail** A Microsoft Research study shows that AI models passing standard unlearning tests still retain forgotten data under strategic prompting. ([microsoft.com](https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/))

## 1. Why your agent's harness matters as much as the weights

A deep dive into agent harness architectures compares frameworks like Pi, OpenCode, Hermes, and OpenClaw against a 600-line educational Python baseline called TinyAgent. Placing the exact same LLM into different harnesses produces completely distinct agents: Pi stays minimalistic, OpenCode uses a shared server, Hermes loops skills back into memory, and OpenClaw incorporates over 30 chat channels. Despite these surface variations, every harness still relies on the fundamental ReAct loop—reason, act, observe—to drive execution under the hood.

**Why it matters:** Illustrates how harness architecture, state management, and execution loops dictate agent capabilities beyond raw LLM weights.

[newsletter.maartengrootendorst.com](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) · [discussion](https://news.ycombinator.com/item?id=50702171) · via Hacker News front page

## 2. Dynamic skill search as an agent meta-skill

Skill-Venus introduces an open-source framework that allows LLM agents to search for and load external skills mid-task rather than relying on massive initial prompts. The authors trained a 0.6B retriever on 156K query-skill pairs extracted from synthesized execution trajectories using a masked contrastive objective. Evaluated across three agent models, dynamic skill acquisition improved end-to-end task scores by 6.3% while reducing total skill search calls by 26.4%.

**Why it matters:** Provides a practical approach for scaling agent tool libraries dynamically without overloading system prompt context windows.

[huggingface.co](https://huggingface.co/papers/2611.38132) · via HF Daily Papers

## 3. Fine-tuning browser agents with verifiable rewards

NVIDIA outlined a practical post-training workflow for computer-use agents using Nemotron 3.5 Super VL, NeMo Gym, and NeMo RL. The pipeline evaluates multi-step browser interactions in a test environment, using verifiable outcome rewards and GRPO to update model parameters. The guide highlights critical harness edge cases, noting that unmapped coordinate shifts when resizing browser screenshots can cause visual action failures that mimic model logic errors.

**Why it matters:** Offers a clear blueprint for RL-based fine-tuning of vision-language agents on specialized GUI workflows.

[developer.nvidia.com](https://developer.nvidia.com/blog/post-train-nvidia-nemotron-3-5-super-vl-for-specialized-computer-use-agents/) · via NVIDIA Developer

## 4. Machine unlearning is often just prompt suppression

Research from Microsoft and UMass Amherst reveals that current evaluation methods for LLM unlearning give a false sense of security. Fine-tuning unlearning algorithms like SimNPO scored near-perfect Forget Quality (0.919 to 0.999) on clean benchmark questions, but adversarial prompts recovered the targeted facts in 72.8% to 84.3% of attempts—barely below the 87.5% recovery rate of an unmodified base model. Adversarial framing like authority claims easily bypassed the unlearning boundaries, whereas prompt translations into non-English languages leaked facts far less often.

**Why it matters:** Exposes critical vulnerabilities in unlearning evaluation methodologies, demonstrating that unlearned facts frequently remain accessible in weights.

[microsoft.com](https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/) · via Microsoft Research

## 5. Mistral drops Clipstral, a 1.2B open multimodal embedding model

Mistral released Clipstral (Mistral Multimodal Embed), an Apache 2.0 open-weight model that projects images, video, and text into a unified embedding space. The 1.2B architecture pairs a 409M native-resolution ViT, a 50M spatio-temporal video encoder, and a 783M unconstrained text encoder. Benchmark results place Clipstral at the Pareto frontier for retrieval accuracy versus latency among sub-4B models, achieving a 59.7 recall@1 score across 36 languages on the XM3600 benchmark.

**Why it matters:** Delivers an efficient open-weight foundation for building multimodal RAG and visual retrieval systems.

[mistral.ai](https://mistral.ai/news/mistral-multimodal-embed) · via Mistral AI

## 6. MarrBench isolates raw multimodal perception from tools

MarrBench introduces a suite of 54 computer vision tasks to evaluate whether generalist multimodal agents can solve vision problems purely through internal perception. Input images are fed exclusively to the model's vision encoder, and the agent must write code to draw an output result map that is evaluated headlessly against hidden ground truth. Gemini 4 Argon led all tested frontier models with a score of 65.2/100, but every model scored 14 to 36 points higher on coarse recognition than on precise pixel-level delineation.

**Why it matters:** Establishes a baseline for testing native visual perception in VLMs without relying on external image-processing tool calls.

[huggingface.co](https://huggingface.co/papers/2611.38006) · via HF Daily Papers

## 7. Video generation benchmark exposes coding agents' spatial-temporal gaps

FrontierVideo benchmarks coding agents on 100 long-horizon video creation and editing tasks requiring fine-grained programmatic control over layout, timing, and motion. Given six hours per task, the highest-performing agent system scored 60.9/100 overall, but no system exceeded 26.4/100 on the Motion Fusion category. Evaluation relies on object-level contracts for reconstruction tasks and VLM judges for script realization.

**Why it matters:** Highlights severe performance drops in coding agents when handling precise multi-frame spatial and temporal reasoning.

[huggingface.co](https://huggingface.co/papers/2611.39988) · via HF Daily Papers

## 8. IBM releases Granite Docling V2 for single-pass document parsing

IBM released Granite Docling V2, featuring Apache 2.0 open-weight 2B and 500M vision-language models optimized for end-to-end document layout conversion. The models convert complex pages—including tables, formulas, and structural reading order—directly into DocLang, which exports easily to Markdown or JSON. The 500M variant processes 18.49 pages per second on a single GPU while remaining competitive with larger models on accuracy.

**Why it matters:** Provides high-speed open VLM options for ingesting complex documents into downstream RAG and agent pipelines.

[huggingface.co](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models) · [huggingface.co](https://huggingface.co/ibm-granite/granite-docling-v2-2b) · via Hugging Face Blog

## Quick hits

- llama.cpp release b12891 adds support for reusing sliding-window attention cells in the KV cache across multiple masked sequences. ([github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b12891))
- EmbodiedBrain introduces a 3D visual harness connecting VLM memory banks with flexible joint action spaces for physical agents. ([huggingface.co](https://huggingface.co/papers/2611.39655))
- DoorDash shared an architectural update demonstrating a 98% reduction in LLM search costs without dropping retrieval accuracy. ([careersatdoordash.com](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/))
- The LoopTitan paper analyzes parameter revisiting across depths in Looped Mixture-of-Experts models to evaluate parameter efficiency. ([huggingface.co](https://huggingface.co/papers/2611.34821))
- Anthropic published analysis confirming that post-quantum lattice cryptography remains secure against known mathematical attack vectors. ([blog.cloudflare.com](https://blog.cloudflare.com/pq-is-still-safe/))
- Simon Willison observes a growing trend of frontier LLMs excelling at code-driven visual design generation over dedicated image models. ([simonwillison.net](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/))

Until tomorrow, double-check your coordinate transforms before blaming the model.

---

Written by [NewsRing](https://github.com/CoronRing/NewsRing). Get your own feed, in your own tone.

<sub>35 of 35 sources read. 106 candidates, 106 reviewed, gemini/gemini-3.8-flash, 208s, 3 model calls, $0.1273.</sub>
