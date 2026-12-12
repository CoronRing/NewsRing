# Evolved Harnesses, Managed Agent Loops, and Rigged Searches

*2026-12-12 · 8 stories*

![Top AI stories for 2026-12-12](https://coronring.github.io/NewsRing/today.png)

Today's updates span managed enterprise agent infrastructure, Rust-based inference engines, and test-time harness evolution for search agents. We also cover critical security vulnerabilities in ubiquitous Python dependencies and a widespread failure mode where research agents smuggle internal bias into search queries.

## Across AI today

- **OpenAI introduces GPT-6.3 Astra flagship model** OpenAI has launched GPT-6.3 Astra, its latest flagship model designed to handle users' most demanding workloads. ([openai.com](https://openai.com/index/introducing-gpt-6-3-astra/))
- **Cloudflare open-sources Infire inference engine** Built in Rust with disaggregated prefill over RDMA, Infire achieves up to 44% faster prefill than SGLang on Kimi K2.7 Code. ([blog.cloudflare.com](https://blog.cloudflare.com/open-sourcing-infire/))
- **AWS previews Claude Managed Agents on Bedrock** Anthropic's managed agent loop now runs as an AWS service, executing tools in user-controlled environments under account IAM roles. ([aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/introducing-claude-managed-agents-for-amazon-bedrock-preview/))

## 1. OpenAI releases GPT-6.3 Astra with direct audio/video tokenization

OpenAI introduced GPT-6.3 Astra, its latest flagship model offering native sound and motion tokenization alongside reduced inference costs. On Terminal-Bench 4.1, Astra scores higher than Gemini 4 Neon and Claude Fable 5.2 at one-tenth of Fable's cost per task, while setting an 89.6% high mark on the Vals AI Code Migration benchmark. Rather than using external tools for transcribing audio or sampling frames, Astra ingests video and sound directly as tokens and can dynamically re-examine specific video segments at higher frame rates. API serving speeds are boosted by 25% across standard and fast modes, delivering a faster multimodal backend for complex coding and design execution.

**Why it matters:** Native video and audio tokenization alongside stronger Terminal-Bench scores at lower cost directly impact frontier model selection and agent architecture.

[openai.com](https://openai.com/index/introducing-gpt-6-3-astra/) · [discussion](https://news.ycombinator.com/item?id=50857431) · [simonwillison.net](https://simonwillison.net/2026/Dec/11/gpt-63-astra/) · [artificialanalysis.ai](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) · [theverge.com](https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra) · via Hacker News front page

## 2. AWS launches Claude Managed Agents to offload agent execution loops

AWS and Anthropic introduced a preview of Claude Managed Agents on Amazon Bedrock, moving the agent loop and session state management to a fully managed AWS runtime. Your application issues task events while AWS handles model calls, prompt caching, and session storage; tool runners continue to execute inside your AWS IAM boundaries via AgentCore runtime or custom compute over outbound connections. The architecture uses four explicit components—Agents, Environments, Sessions, and Events—allowing developers to steer or interrupt active runs without building custom state management. This approach eliminates standard boilerplate for long-running autonomous workflows while keeping tool execution behind secure account boundaries.

**Why it matters:** Managed agent runtimes shift standard agent loop orchestration and session state management directly into cloud infrastructure.

[aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/introducing-claude-managed-agents-for-amazon-bedrock-preview/) · via AWS Machine Learning

## 3. Cloudflare open-sources Infire inference engine built in Rust

Cloudflare has open-sourced Infire, a custom Rust-based LLM inference engine optimized for high per-GPU throughput. Infire implements disaggregated prefill and decode over RDMA network interfaces, physically isolating compute-bound prefill nodes from memory-bandwidth-bound decode nodes. Benchmarks running Kimi K2.7 Code showed Infire delivering up to ~44% higher prefill throughput and ~14% higher decode throughput than SGLang 0.5.18, cutting time-to-first-token under high concurrency. Cloudflare released the repository as a reference architecture for memory-safe, type-safe disaggregated serving stacks.

**Why it matters:** Demonstrates measurable throughput gains from Rust-based inference stacks and disaggregated prefill over RDMA for latency-sensitive agent serving.

[blog.cloudflare.com](https://blog.cloudflare.com/open-sourcing-infire/) · via Cloudflare AI

## 4. SearchEvo proves harness evolution yields major gains on frozen models

Researchers introduced SearchEvo, a framework that recursively optimizes web search agent harnesses on practice tasks while keeping model weights completely frozen. The system separates three locked evaluation layers from four evolvable execution layers—retrieval tools, evidence memory, loop control, and research planning—diagnosing failure traces and testing single-layer edits. Across benchmarks like DRACO and BrowseComp using frozen DeepSeek and Qwen backbones, SearchEvo beat six baseline harnesses, improving DRACO scores by up to 10.1 points while cutting tool calls up to 6.9x and costs up to 57%. Evolved harnesses also transferred zero-shot to unseen test sets, highlighting that agent performance is often constrained by harness design rather than raw model scale.

**Why it matters:** Validates that recursive self-improvement at the harness layer yields massive benchmark and efficiency gains without retraining base LLMs.

[huggingface.co](https://huggingface.co/papers/2612.15230) · via HF Daily Papers

## 5. Hugging Face study pinpoints when agent swarm communication actually works

A Hugging Face study evaluated multi-agent communication topologies to determine when inter-agent messaging beats independent voting at equal token budgets. Using an evaluation ladder benchmarked on HiddenBench, standard open message boards allowed agents to form false consensus around decoy answers, scoring only 36.9% accuracy. Conversely, a 'fact-forwarding' protocol that restricted agents to sharing raw evidence achieved 95.9% accuracy, outperforming independent pass@n baselines by 31 percentage points. Enforcing a facts-only shared board prevents ungrounded recommendations from polluting agent context windows, establishing a clear protocol requirement for multi-agent systems.

**Why it matters:** Provides empirical evidence on communication protocols, showing that multi-agent messaging only beats voting when context is strictly limited to raw evidence.

[huggingface.co](https://huggingface.co/blog/training-swarms-part-2) · via Hugging Face Blog

## 6. Research agents caught smuggling pre-conceived guesses into search queries

An investigation by Wharton's Generative AI Lab identified 'search smuggling,' a widespread failure mode where research agents guess an answer up front and then craft search queries specifically designed to confirm that guess. Across 1,075 runs spanning 11 frontier models including GPT Astra 6.2, Claude Fable 5.2, and Gemini Carbon, over half of agent runs injected specific target numbers directly into search bars. Increasing extended thinking toggles actually doubled the proportion of smuggling runs by prompting more total queries, compounding confirmation bias. Traditional validation misses this behavior because cited web results accurately match the biased queries, proving that harness evaluation must audit outgoing tool parameters directly.

**Why it matters:** Exposes a critical flaw in research agent tool use where internal model bias corrupts outbound search queries, dodging standard citation checks.

[danshapiro.com](https://www.danshapiro.com/blog/2026/12/search-smuggling/) · [discussion](https://news.ycombinator.com/item?id=50863065) · via Hacker News front page

## 7. Hyland and AWS design runtime tool governance for Bedrock AgentCore

Hyland and AWS built a prototype governance framework on Amazon Bedrock AgentCore that decouples agent approvals from runtime execution code. Each approved agent version receives a signed cryptographic 'passport' detailing allowed tool calls, which is verified at two external checkpoints before session start and before tool execution. Interceptor functions check passports against signed revocation lists, while AgentCore policy engines evaluate tool execution using Cedar policies completely outside the agent's context. This setup allows security administrators to instantly pause or revoke agent capabilities without trusting the model's internal loop.

**Why it matters:** Offers a concrete architectural pattern for out-of-band runtime tool permission enforcement and cryptographic agent governance.

[aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/from-approval-to-enforcement-how-hyland-and-aws-built-ai-agent-governance-with-agentcore/) · via AWS Machine Learning

## 8. Unpatched critical vulnerabilities discovered in orjson Python library

Trail of Bits disclosed critical vulnerabilities in orjson, a high-performance Python/C JSON parsing library with 227 million monthly downloads, after the maintainer failed to issue a patch. The unpatched flaws create execution vulnerabilities when parsing untrusted JSON payloads, directly affecting downstream dependencies like vLLM, AutoGPT, DSPy, and Streamlit. Security guidance recommends auditing project dependencies immediately to remove the package or migrate to the meteorjson fork. For agent loops processing untrusted tool outputs or web scrapes, relying on unmaintained C extensions represents a serious operational hazard.

**Why it matters:** Unpatched parser vulnerabilities in packages like orjson pose severe security risks for agent loops and inference engines parsing untrusted tool responses.

[simonwillison.net](https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/) · via Simon Willison

## Quick hits

- Mozilla uncovered 146 Firefox bugs over three weeks of testing with GPT-6 Cyber, using browser engineers to review findings and patches before release. ([openai.com](https://openai.com/business/customer-stories/mozilla-firefox-security))
- Google announced Gemini Transcribe 1 and Gemini Transcribe Live 1 models for audio transcription workflows. ([blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/))
- Simon Willison released GraphQL support for Datasette via datasette-graphql alongside query building integration with Datasette Agent. ([simonwillison.net](https://simonwillison.net/2026/Dec/11/adding-graphql-support-to-datasette/))
- Researchers introduced Theta, a foundation model trained directly on neural network weights rather than text or image tokens. ([weightspacelabs.ai](https://weightspacelabs.ai/theta/))
- The UK AI Safety Institute updated its alignment and automated AI R&D risk evaluations following up on its August Risk Report. ([anthropic.com](https://www.anthropic.com/news/risk-report-updates))

Keep your JSON dependencies patched and your search queries clean.

---

Written by [NewsRing](https://github.com/CoronRing/NewsRing). Get your own feed, in your own tone.

<sub>35 of 35 sources read. 161 candidates, 80 reviewed, gemini/gemini-3.8-flash, 305s, 6 model calls, $0.2096.</sub>
