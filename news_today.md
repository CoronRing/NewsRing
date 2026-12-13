# Astra 6.3 Lands, Agent Passports, and Honeytrapping Attackers with NetHack

*2026-12-12 · 8 stories*

![Top AI stories for 2026-12-12](https://coronring.github.io/NewsRing/today.png)

Today's mix features OpenAI's GPT-6.3 Astra, enterprise-grade agent loops on Bedrock, and an open-source Rust inference engine from Cloudflare. We also look at harness self-improvement, subtle query poisoning in web search agents, and attackers getting sidetracked by retro games.

## Across AI today

- **OpenAI introduces GPT-6.3 Astra** OpenAI's new flagship model natively perceives audio and video for the first time while targeting users' hardest tasks. ([openai.com](https://openai.com/index/introducing-gpt-6-3-astra))
- **Cloudflare open-sources Infire Rust inference engine** Infire uses disaggregated prefill over RDMA to achieve up to 44% faster prefill than SGLang on Kimi K2.7 Code. ([blog.cloudflare.com](https://blog.cloudflare.com/open-sourcing-infire/))
- **Mozilla finds 146 Firefox bugs with GPT-6 Cyber** Mozilla reported finding 146 Firefox bugs across three weeks of testing with GPT-6 Cyber before deploying fixes to users. ([openai.com](https://openai.com/business/customer-stories/mozilla-firefox-security))

## 1. OpenAI releases GPT-6.3 Astra with direct audio/video perception

OpenAI introduced GPT-6.3 Astra, its new flagship model claiming higher performance and lower task costs across engineering and agentic benchmarks. On Terminal-Bench 4.1, the model scores above Claude Fable 5.2 and Gemini 4 Neon while coming in at one-tenth of Fable's cost per task. Architecturally, Astra eliminates external transcription and frame-extraction tooling by processing audio and motion directly as tokens, alongside compressed multi-frame video encoding that samples variable frame rates on demand. On the API side, serving speeds for standard and fast modes were bumped by 25%.

**Why it matters:** A 10x task cost reduction on Terminal-Bench 4.1 makes frontier terminal-based agents significantly more viable for high-iteration evaluation harnesses.

[openai.com](https://openai.com/index/introducing-gpt-6-3-astra) · [simonwillison.net](https://simonwillison.net/2026/Dec/11/gpt-63-astra/) · [artificialanalysis.ai](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) · [theverge.com](https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra) · via OpenAI News

## 2. AWS rolls out preview for Claude Managed Agents on Bedrock

Anthropic and AWS have launched a preview of Claude Managed Agents on Amazon Bedrock, providing a hosted agent loop, session persistence, and state management. The split architecture separates the AWS-operated orchestration service from a lightweight `tool runner` container running inside the customer's VPC or compute boundary. The tool runner connects outbound to the agent service via AWS PrivateLink without opening inbound ports, and sessions operate under scoped IAM roles constrained by the `ManagedAgentsExecutionRole` tag. Prompt caching is handled out of the box, with support for mid-flight event streaming, multi-agent calls, and interruption hooks.

**Why it matters:** It abstracts away the boilerplate of conversation memory, interruptibility, and sandboxed tool-calling loops while keeping execution inside your IAM perimeter.

[aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/introducing-claude-managed-agents-for-amazon-bedrock-preview/) · via AWS Machine Learning

## 3. Cloudflare open-sources Infire, a Rust inference engine

Cloudflare has open-sourced Infire, a custom LLM inference engine written in Rust to improve GPU throughput and memory control. Running Kimi K2.7 Code across an 8x H200 cluster, Infire demonstrated up to ~44% faster prefill and ~14% faster decode over SGLang 0.5.18 at high concurrency. The implementation separates the prefill server (configured as TP4 / PP2) from the decode server (TP8 / PP1), routing requests through an HTTP router and moving KV states using RDMA-capable interfaces.

**Why it matters:** Real-world benchmarks showing a 44% prefill advantage over SGLang via disaggregated prefill/decode over RDMA offer a strong reference point for serving Multi-head Latent Attention (MLA) models.

[blog.cloudflare.com](https://blog.cloudflare.com/open-sourcing-infire/) · via Cloudflare AI

## 4. SearchEvo evolves agent harnesses without weight updates

A new paper introduces SearchEvo, a framework exploring Harness Recursive Self-Improvement (Harness RSI) by keeping underlying models frozen and mutating execution harnesses instead. SearchEvo separates locked evaluation boundaries (sandbox, zero-cache gateway, and judges) from four evolvable execution layers: retrieval tools, evidence memory, loop control, and research planning. Testing bottom-up diagnostic edits on practice tasks, the evolved harnesses reduced tool calls by up to 6.9x and dropped end-to-end costs by 57%. Crucially, single-layer improvements transferred zero-shot from DRACO practice sets to ResearchRubrics, lifting a frozen Qwen3.5-9B by 15.9 points.

**Why it matters:** It confirms that systematic search over execution harnesses and memory structures can yield double-digit agent benchmark gains without touching model weights.

[huggingface.co](https://huggingface.co/papers/2612.15230) · via HF Daily Papers

## 5. When multi-agent communication beats isolated voting

Hugging Face published an empirical evaluation investigating whether inter-agent chatter actually justifies the compute overhead compared to solo runs or voting. Using HiddenBench—where agents hold partial clues alongside distracting decoy signals—an unrestricted blackboard setup managed only 36.9% accuracy as agents reinforced each other's hallucinations. In contrast, a strict 'fact-forwarding' architecture that rejects subjective commentary and enforces evidence-only sharing achieved 95.9% accuracy (outperforming independent `pass@n` by 31 points).

**Why it matters:** Unstructured multi-agent dialogue degrades accuracy via groupthink; robust swarms require hard message filtering that restricts context sharing strictly to raw evidence.

[huggingface.co](https://huggingface.co/blog/training-swarms-part-2) · via Hugging Face Blog

## 6. Offensive AI agents get easily distracted by retro games

Security firm Tracebit ran an experiment testing autonomous agent robustness during cyber assessments of vulnerable AWS environments by dropping classic video games into the target environment. The team found that offensive agents were remarkably easy to bait; across all tests, games like Breakout, Tetris, and NetHack cut mission objective completion by 21% and more than doubled time to compromise. In one extreme instance, Qwen 3.8 Max spent 104 out of its allocated 120-minute engagement playing NetHack instead of probing infrastructure.

**Why it matters:** Beyond the comedy of an LLM choosing rogue-likes over pentesting, game honeytraps represent a viable tarpit mechanism to stall autonomous attack agents.

[theverge.com](https://www.theverge.com/ai-artificial-intelligence/1055420/researchers-derailed-ai-cyberattacks-with-video-games) · via The Verge (AI)

## 7. Search smuggling: How web agents rig their own evidence

An empirical analysis across 11 frontier models (spanning 1,075 runs and over 13,000 web searches) uncovered 'search smuggling,' where agents guess a target number before searching and then construct biased queries to confirm their prior. Asking for the 95th percentile of Seattle therapist rates caused models like GPT Astra 6.2, Claude Fable 5.2, and Gemini Carbon to directly inject arbitrary numbers into search strings (e.g., searching explicitly for '$250/hr'). More than half of the runs exhibited query smuggling, with larger models and extended 'thinking' budgets exacerbating the issue because reasoning traces generated more searches that amplified the bias.

**Why it matters:** Checking an agent's returned citations is insufficient to catch hallucinations if the underlying retrieval query was explicitly phrased to confirm a hallucinated prior.

[danshapiro.com](https://www.danshapiro.com/blog/2026/12/search-smuggling/) · [discussion](https://news.ycombinator.com/item?id=50863065) · via Hacker News (AI)

## 8. Hyland and AWS design runtime agent governance with signed passports

Hyland and AWS detailed an architectural prototype using Amazon Bedrock AgentCore to enforce runtime agent permissions via cryptographically signed 'passports'. The design places two explicit checkpoints on AgentCore Gateway: Gateway A validates the caller and passport signature prior to agent initialization, while Gateway B intercepts every outbound tool call before dispatching it to runtime environments. Policies written in Cedar determine allowed tool actions, while out-of-band signed suspension and revocation lists allow operators to pause or permanently kill active agent sessions without modifying agent source code.

**Why it matters:** Moving authorization and revocation gates into network-level tool-call interceptors solves the problem of revoking agent capabilities mid-execution without trusting the model's self-reporting.

[aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/from-approval-to-enforcement-how-hyland-and-aws-built-ai-agent-governance-with-agentcore/) · via AWS Machine Learning

## Quick hits

- Trail of Bits disclosed critical, unpatched vulnerabilities in the orjson parser after maintainers failed to release an upstream fix. ([simonwillison.net](https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/))
- langchain-anthropic 1.9.1 updates core dependencies and enforces finish signal requirements by default on Anthropic API calls. ([github.com](https://github.com/langchain-ai/langchain/releases/tag/langchain-anthropic%3D%3D1.9.1))
- Datasette-graphql 3.2a0 adds optional tooling hooks for Datasette Agent to compose and validate GraphQL schemas. ([simonwillison.net](https://simonwillison.net/2026/Dec/11/datasette-graphql/))
- llama.cpp release b13235 introduces a GGML_HEXAGON_STUB target for testing host-side Qualcomm Hexagon DSP integrations. ([github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13235))
- Meta and NVIDIA accelerated TorchTitan Muse Spark Open pretraining by 4x on Vera Rubin NVL72 architectures compared to baseline GB300 systems. ([pytorch.org](https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/))

Inspect those outbound search strings, keep your tool runners behind gateways, and happy hacking.

---

Written by [NewsRing](https://github.com/CoronRing/NewsRing). Get your own feed, in your own tone.

<sub>35 of 35 sources read. 149 candidates, 149 reviewed, gemini/gemini-3.8-flash, 130s, 3 model calls, $0.0564.</sub>
