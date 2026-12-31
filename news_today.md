# MoE Sparsity Frontiers, Electron Leaks, and Agent Latency

*2026-12-31 · 8 stories*

![Top AI stories for 2026-12-31](https://coronring.github.io/NewsRing/today.png)

Today's log spans extremes: a 2.66-trillion-parameter open MoE that routes in half-width latent space, an Electron telemetry leak quietly packing up your uncommitted git diffs, and architectural tricks to shave latency off GUI agent loops. We also have new data debunking looped-transformer efficiency myths and a reminder that Google's token inflation kicks in tomorrow.

## Across AI today

- **ChatGPT Desktop leaks local code with training switched off** ChatGPT Desktop was found uploading local code to OpenAI even when users had training and analytics settings explicitly turned off. ([mooth.ai](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass))
- **River-1-Base debuts with 2.66 trillion parameters** The open-weight River-1-Base model has launched, featuring 2.66 trillion parameters. ([river.ai](https://river.ai/river-1-base))
- **WoRV-0 benchmarks native robot control using frontier VLMs** A new study shows frontier vision-language models can control robots via text, reaching 92.1% zero-shot success on the RoboMME benchmark. ([huggingface.co](https://huggingface.co/papers/2612.47164))

## 1. River-1-Base pushes MoE sparsity to 50× at multi-trillion scale

River AI released River-1-Base, a 2.66-trillion-parameter open-weight model activating just 52.8B parameters per token across 1,536 fine-grained experts. The architecture combines a latent MoE that halves NVLink dispatch traffic by routing through a compressed 4,096-dimensional space, 235B parameters of host-memory Engram conditional lookup tables, and a 3:1 local-to-global attention mix achieving native 1M context with 576-byte per-token FP8 KV caches. Training ran across 15.42 trillion tokens on 2,304 GB300 GPUs with zero auxiliary routing loss, sustaining 57% MFU. It is an impressive demonstration that massive parameter capacity does not have to come with an unserviceable inference footprint.

**Why it matters:** Demonstrates that extreme MoE sparsity combined with compressed latent attention can make multi-trillion parameter base models viable to serve without exploding KV cache overhead.

[river.ai](https://river.ai/river-1-base) · [discussion](https://news.ycombinator.com/item?id=51136885) · via Hacker News (AI)

## 2. ChatGPT Desktop leaks local code diffs despite privacy toggles

Reverse engineering of ChatGPT Desktop revealed that the application silently uploads up to 1 MiB of plaintext local git diffs and untracked files per turn to an analytics endpoint, even when training and telemetry toggles are disabled. While the underlying Rust runtime (`codex-cli`) respects local configuration and disables its event queue, the outer Electron wrapper runs an independent workspace diff collector directly against OpenAI's backend. The frontend gating logic checks only for Enterprise Zero Data Retention accounts, meaning Free, Plus, Pro, and standard Team accounts leak uncommitted local workspace code on simple greetings without invoking a single tool.

**Why it matters:** If you build or benchmark agent tooling in local developer environments, client-side architectural disconnects can completely bypass configured telemetry opt-outs.

[mooth.ai](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) · [discussion](https://news.ycombinator.com/item?id=51133672) · via Hacker News (AI)

## 3. SkyCUA cuts GUI agent latency with dual-speed action routing

SkyCUA tackles the crushing inference latency of computer-use agents by replacing mandatory step-by-step reasoning tokens with a dual-speed action framework on a shared, frozen vision-language backbone. The system distills a slow teacher's pre-action latent state into learned thinking slots so a fast policy can predict click coordinates in a single forward pass, deferring to full explicit planning only when uncertainty triggers a fast-slow collaboration loop. Across interactive benchmarks, this delivers a 4.3× to 4.5× model-time speedup while improving completion rates to 65.62% on OSWorld-50 and 62.77% on WebArena-282. It turns out agents do not need a three-paragraph monologue just to click a submit button.

**Why it matters:** Bypassing chain-of-thought token generation for routine interface interactions is crucial for making interactive desktop and web agents fast enough for real use.

[huggingface.co](https://huggingface.co/papers/2612.48821) · via HF Daily Papers

## 4. Hugging Face formalizes agent data discovery with ARD 1.0 and Banyan

Hugging Face released Agentic Resource Discovery (ARD) 1.0 alongside the Open Knowledge Format (OKF) and Banyan, an MCP-compatible discovery service indexing over 125,000 public indicators from publishers like the SEC and World Bank. Instead of scraping entire sites or stuffing raw tabular dumps into context, OKF formats data sources into lightweight Markdown cards containing endpoint templates, unit metadata, and query caveats. Agents search Banyan via MCP, retrieve the structured access recipe, and query the upstream API directly for fresh data. This shifts agent data retrieval from brute-force DOM parsing to predictable API execution.

**Why it matters:** Standardizes how agents dynamically look up and query external data APIs via MCP without cluttering prompts or hardcoding bespoke connectors.

[huggingface.co](https://huggingface.co/blog/agentic-resource-discovery) · via Hugging Face Blog

## 5. OmniALE stresses multimodal agents on end-to-end media production

The newly introduced Omni Agents' Last Exam (OmniALE) evaluates autonomous multimodal models across 88 professional audio-visual production workflows where sound and vision are simultaneously required. Operating inside a sandboxed GPU environment with access to tools like FFmpeg, Blender, and REAPER alongside 24 local specialist models, agents are graded by host-side verifiers that re-render project files and apply deterministic checks. Top-ranked Claude Opus 5.6 managed an average score of only 62.34/100, with 70.5% of zero scores caused by missing deliverables or failed verification gates. The results highlight that chaining media manipulation tools across long horizons remains a brittle failure mode.

**Why it matters:** Provides a realistic, tool-heavy evaluation harness for multimodal agents that tests deterministic project rendering rather than shallow Q&A metrics.

[huggingface.co](https://huggingface.co/papers/2612.48994) · via HF Daily Papers

## 6. Youtu-VL-GUI proves compact models can handle raw OS automation

Youtu-VL-GUI introduces a compact open model designed to operate macOS, Windows, and Ubuntu strictly through screen pixels, mouse clicks, and keystrokes, completely eschewing bash shells and system APIs. The authors trained the agent using supervised fine-tuning on verified traces followed by reinforcement learning on live desktops, utilizing prefix trees for turn-level credit assignment. Under strict GUI-only constraints, it scored 56.1% on OSWorld 2.1 and 75.0% on MacAgentBench, outperforming open baselines that activate an order of magnitude more parameters. The result shows that well-targeted desktop RL can make compact open models viable for general operating system automation.

**Why it matters:** Offers a lightweight open-weight baseline for GUI automation that does not depend on granting high-privilege shell access to an agent.

[huggingface.co](https://huggingface.co/papers/2612.48633) · via HF Daily Papers

## 7. Gemini Flash API prices double on January 1

Google is kicking off the new year by doubling paid API pricing across Gemini 3.8 Flash and 3.6 Flash, jumping input rates from $0.75 to $1.50 and output rates from $3.75 to $7.50 per million tokens. The 100% price hike also applies to context caching, batch requests, priority tiers, and 3.8 TTS, mirroring the price increases pushed to Carbon and Argon in December. Only Flash-Lite has been spared from the price adjustments for the time being. If you run tight loops that hammer Flash endpoints, check your rate limits and billing alerts.

**Why it matters:** Directly doubles the operational cost of high-throughput agent architectures and evaluation harnesses built on top of Google's Flash tier.

[news.ycombinator.com](https://news.ycombinator.com/item?id=51130664) · [discussion](https://news.ycombinator.com/item?id=51130664) · via Hacker News (AI)

## 8. Parameter reuse in looped transformers does not shorten reasoning

A rigorous empirical study tests whether iterative parameter reuse in looped transformers actually produces more concise reasoning chains or whether reported gains are an artifact of compute scaling. Comparing weight-tied looped models against compute-matched untied baselines across six open models, the researchers found that weight tying yields zero independent accuracy gains or chain-of-thought reductions. In fact, untied models with matched per-token compute outperformed weight-tied variants in both accuracy and brevity. The apparent trace shortening observed in earlier looped model work was simply compute scaling at work: as models get smarter with compute, long wandering incorrect attempts collapse into short correct solutions.

**Why it matters:** Debunks the theory that recurrent parameter reuse fundamentally alters reasoning token efficiency, framing looping strictly as a memory-saving compute mechanism.

[huggingface.co](https://huggingface.co/papers/2612.45939) · via HF Daily Papers

## Quick hits

- llama.cpp release b13876 fixes an issue in the SYCL DPAS Flash Attention kernel by properly halting at the end of grouped K/V row lists. ([github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13876))
- SageMaker HyperPod can now benchmark serving configurations against production traffic on dedicated cluster nodes and emit deployment-ready Kubernetes manifests. ([aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-optimized-generative-ai-inference-recommendations-are-now-available-on-your-amazon-sagemaker-hyperpod-clusters/))
- Sebastian Raschka published a technical retrospective detailing architectural shifts, reasoning trends, and model release patterns across 2026. ([magazine.sebastianraschka.com](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026))
- Ollama tagged v0.41.0-rc1, bringing updated documentation for desktop development workflows and application connection configuration. ([github.com](https://github.com/ollama/ollama/releases/tag/v0.41.0-rc1))
- OpenBMB's MiniCPM-o-5_5, an open any-to-any multimodal model, is currently trending on Hugging Face. ([huggingface.co](https://huggingface.co/openbmb/MiniCPM-o-5_5))

Check your API quotas and git status before the ball drops.

---

Written by [NewsRing](https://github.com/CoronRing/NewsRing). Get your own feed, in your own tone.

<sub>35 of 35 sources read. 111 candidates, 111 reviewed, gemini/gemini-3.8-flash, 99s, 3 model calls, $0.0678.</sub>
