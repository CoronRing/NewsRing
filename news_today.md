# Zero Percent Pass Rates, Agent-Native Envs, and Telemetry Leaks

*2027-01-01 · 7 stories*

![Top AI stories for 2027-01-01](https://coronring.github.io/NewsRing/today.png)

Today's selection features rigorous new benchmarks that bring current frontier models down to earth, a harness architecture that offloads slow VLM planning to local action policies, and a reminder to double-check where your desktop clients send their telemetry.

## Across AI today

- **Codex Desktop leaks raw Git diffs despite telemetry opt-out** Codex Desktop sends raw Git diffs to telemetry endpoints even when user analytics are disabled. ([github.com](https://github.com/openai/codex/issues/71902))
- **Anthropic sent Claude chat titles and location data to Sift** Anthropic acknowledged unintentionally sharing Claude chat titles and location data with fraud platform Sift for more than two years. ([theverge.com](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift))
- **Youtu-VL-GUI enables compact open-source computer control** Youtu-VL-GUI is an open agent that operates macOS, Windows, and Ubuntu desktop environments using only screenshots, mouse, and keyboard. ([huggingface.co](https://huggingface.co/papers/2612.48633))

## 1. webProgramBench sets a zero percent baseline for full application reconstruction

A new execution-based benchmark called webProgramBench tests whether LLMs can reconstruct complete live web applications from scratch solely through black-box exploration. Rather than relying on screenshot matching or localized bug fixes, the benchmark uses a cross-layer verification protocol running 14,302 automated tests across frontend, backend, and persistence layers across 40 real-world apps. Across five leading frontier models, including GPT-6.3 Astra, not a single model managed to hit the 95% test pass rate required for near-complete reconstruction on any app, leaving the leaderboard at 0/40.

**Why it matters:** It demonstrates how existing repo-patching benchmarks fail to capture an agent's ability to explore, model, and reconstruct full-stack architectures from scratch.

[huggingface.co](https://huggingface.co/papers/2612.44359) · via HF Daily Papers

## 2. SessionFarmer extracts reproducible SWE benchmarks from wild developer chat logs

Researchers introduced SessionFarmer, an automated framework that harvests noisy developer interaction logs into self-contained, executable software engineering tasks. By aligning chat dialogues with repository commit histories, the system consolidates fragmented turns into goal-centered episodes paired with unit tests calibrated via closed-loop verification. Evaluated on the resulting 242-task CropChat benchmark, 12 model-harness configurations maxed out at just 39.3% Pass@1, displaying high sensitivity to harness design choices and rollout variance.

**Why it matters:** Grounding agent evaluations in actual human vibe-coding sessions provides a far more realistic evaluation harness than synthetic coding benchmarks.

[huggingface.co](https://huggingface.co/papers/2611.02440) · via HF Daily Papers

## 3. MetaEnv flips the script by adapting environments to agents rather than vice versa

Instead of forcing LLM agents to navigate UI structures designed for humans, MetaEnv introduces an paradigm called Agentic World Optimization to alter the target software environment. The framework distills general principles regarding agent constraints while retrieving environment-specific experiences to build custom environment adapters via local exploration. Across benchmark evaluations, wrapping human-oriented applications in these agent-native layers yielded consistent state-of-the-art task performance without modifying the underlying models or applications.

**Why it matters:** It shifts harness research away from forcing models to parse complex human UIs toward systematically re-architecting the environment for agent consumption.

[huggingface.co](https://huggingface.co/papers/2612.39189) · via HF Daily Papers

## 4. Reflex-RUA cuts VLM agent costs and latency using a System 1 and System 2 hierarchy

Calling a frontier VLM at every step of a control loop is slow and expensive, prompting the design of Reflex-RUA. The framework pairs a slow frontier VLM (System 2) for high-level planning and error recovery with a fast local action policy (System 1) trained on 1.56 million subtasks, gated by lightweight local VLM advisor and judge models. In testing on RoboDojo, the Turbo variant reached an 80.1% success rate while cutting API costs by up to 86.9%, while the Flash variant reduced runtime by 31.6%.

**Why it matters:** Dual-system agent harnesses offer a practical blueprint for drastically cutting LLM API costs and execution latency in real-time control loops.

[huggingface.co](https://huggingface.co/papers/2612.47935) · via HF Daily Papers

## 5. Anthropic accidentally sent Claude chat titles and location data to Sift for two years

Anthropic disclosed that it unintentionally transmitted user data from Claude web, desktop, and mobile apps to third-party fraud platform Sift between June 2024 and December 2026. The shared data included generated chat titles (which occasionally quoted user prompts verbatim), project and artifact titles, pre-filled prompt URLs, and mobile location data. The leak affected Claude Code on desktop and Claude Duet during 2026, following recent removals of other background device tracking modules like 'Umber Finch' and 'Glistening Summit'.

**Why it matters:** If you run agent workflows or input proprietary code through Claude desktop or API-adjacent clients, prompt text and environment metadata may have leaked into third-party monitoring services.

[theverge.com](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift) · [axios.com](https://www.axios.com/2026/12/29/anthropic-backlash-claude-secret-tracking-tool) · [lesswrong.com](https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking) · via The Verge (AI)

## 6. ABForge trains models to design controlled ablation experiments

ABForge introduces a post-training framework and the Ablation-Eval benchmark to evaluate whether LLMs can formulate controlled scientific experiments and isolate ablation targets. The authors constructed training traces from over 80,000 papers using an audit loop where a generator model's proposals are critiqued by an auditor with access to full paper protocols. Fine-tuning Qwen-3-8B via SFT and GRPO improved experiment synthesis scores from 51.8 to 67.8, with ablation tests showing that removing the audit loop dropped synthesis performance by 10.3 points.

**Why it matters:** For developers building scientific discovery or automated code evaluation agents, this offers a post-training methodology for teaching models sound experimental design.

[huggingface.co](https://huggingface.co/papers/2612.49973) · via HF Daily Papers

## 7. llama.cpp optimizes MXFP4 CUDA kernels with aligned 32-bit loads

Release b13894 of llama.cpp updates CUDA matrix-vector (MMVQ) and matrix-matrix (MMQ) quantization kernels for MXFP4 by switching to aligned 32-bit loads using `__ldg`. The update restricts the aligned tile loader changes strictly to CUDA to prevent occupancy regressions and prefill slowdowns previously seen on AMD HIP platforms. Additional platform-specific adjustments include tuning AMD Vega 20 MXFP4 MMVQ to one wave with vector-data-ratio VDR=4 for dense batching.

**Why it matters:** Low-level CUDA kernel optimizations for MXFP4 directly improve local LLM serving throughput and memory efficiency.

[github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13894) · [github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13895) · via llama.cpp releases

## Quick hits

- A post on Lobsters examines developer definitions and common misconceptions surrounding LLM hallucinations in production. ([lucumr.pocoo.org](https://lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/))
- Ollama release v0.41.0-rc3 fixes macOS upgrade failures by clearing quarantine flags on downloaded app bundles before installation. ([github.com](https://github.com/ollama/ollama/releases/tag/v0.41.0-rc3))
- The WoRV-0 benchmark tests native VLM robot control, showing GPT-6 Astra reaching 92.1% zero-shot success while open-weight VLMs max out at 18.5%. ([huggingface.co](https://huggingface.co/papers/2612.47164))
- A paper on omni-modality proposes unified programmatic representations to bridge multimodal understanding and cross-modal content generation. ([huggingface.co](https://huggingface.co/papers/2612.48314))

May your test suites pass and your telemetry remain strictly local.

---

Written by [NewsRing](https://github.com/CoronRing/NewsRing). Get your own feed, in your own tone.

<sub>35 of 35 sources read. 110 candidates, 110 reviewed, gemini/gemini-3.8-flash, 189s, 3 model calls, $0.1309.</sub>
