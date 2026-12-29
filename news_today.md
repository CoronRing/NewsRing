# Identity-Aware MCP, Managed Codex Loops, and Temporal Guardrails

*2026-12-28 · 8 stories*

![Top AI stories for 2026-12-28](https://coronring.github.io/NewsRing/today.png)

Today's queue is heavy on production agent plumbing: AWS is rolling out enterprise identity patterns for MCP alongside managed OpenAI Codex harnesses, while researchers are tackling lookahead policy enforcement to keep multi-step tool calls on the rails. On the infrastructure and ops side, Mistral deals with a sandbox breach and llama.cpp cleans up sliding window cache slot restoration.

## Across AI today

- **Mistral AI Discloses Breach and Urges Credential Rotation** Mistral AI disclosed a security breach and is advising users to rotate their credentials. ([bleepingcomputer.com](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/))
- **AWS Bedrock Previews Managed Agents for OpenAI Codex** The service runs OpenAI's Codex agent loop as a managed capability, keeping session state on Bedrock while tool execution stays on user compute. ([aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/))
- **Unified MLLM Merges Streaming Spatial Reasoning and Geometry** A native multimodal model combines real-time 3D geometry recovery with streaming spatial reasoning over video streams. ([huggingface.co](https://huggingface.co/papers/2612.41456))

## 1. WEX routes enterprise MCP tool traffic through identity-aware Bedrock gateways

Financial technology firm WEX published details on how it governs internal Model Context Protocol (MCP) access across roughly 6,500 employees and heterogeneous agents using Amazon Bedrock AgentCore. Rather than relying on shared service accounts or managing custom routing infrastructure, the gateway anchors trust to Okta via custom JWT authorization and evaluates tool calls against Cedar policies before routing to target MCP servers or REST APIs. Downstream requests execute on-behalf-of signed-in users using per-user token vaults or via dedicated agent identities, with Lambda interceptors managing identity mapping. The pattern moves authorization enforcement out of individual agent implementations into a centralized, auditable control point.

**Why it matters:** If you are exposing real internal APIs to agents via MCP, centralized on-behalf-of token exchange and externalized policy evaluation are far safer than scattering long-lived credentials across individual agent configs.

[aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/) · via AWS Machine Learning

## 2. AWS launches managed Codex agent harnesses with local execution for OpenAI models

Amazon Bedrock Managed Agents for OpenAI (BMA) introduces a managed runtime for stateful agent workflows using OpenAI models. While Bedrock manages inference, durable session state, context compaction, and subagent orchestration using OpenAI's Codex harness, tool execution runs on the customer's own compute via an outbound-only `codex exec-server` daemon or over remote MCP gateways. Interactions mirror the OpenAI Agents API, and access control is governed with standard AWS IAM roles and SigV4 signing rather than static API keys. The architecture keeps persistent execution state in Bedrock while sandboxing arbitrary command execution within customer-owned network boundaries.

**Why it matters:** It isolates the compute boundary cleanly: AWS operates the tedious context-trimming and multi-turn state loop, while your sensitive code and file execution remain strictly inside your own private environment.

[aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/) · via AWS Machine Learning

## 3. SteerGen uses temporal logic to stop agents from painted-into-a-corner tool calls

A common failure mode in multi-step agents is executing premature, irreversible actions that violate domain constraints later in the trajectory. SteerGen addresses this by introducing write-once temporal data logic (WO-TDL), an extension of linear temporal logic that tracks data dependencies and checks whether a proposed tool call still permits a policy-compliant path to completion. Because check algorithms are precomputed, online monitoring can reject invalid actions and synthesize corrective guidance—such as prerequisites or alternative arguments—before an agent commits. Evaluated on τ^2-bench and MANTRA, SteerGen's symbolic lookahead improved benchmark task-completion accuracy by up to 18.4 percentage points over top baselines.

**Why it matters:** Intercepting tool calls to verify temporal reachability beats relying on raw LLM planning or basic schema validation when steps are stateful and irreversible.

[huggingface.co](https://huggingface.co/papers/2612.39241) · via HF Daily Papers

## 4. Claude Desktop trojan controversy hits Hacker News

A thread alleging that an Anthropic engineer confirmed placing a trojan in Claude Desktop reached the Hacker News front page. Aside from related community posts debating how to verify local binaries and discuss alternatives, specific technical details, corroborating commit logs, or official post-mortems are sparse in the available submission material. Without deeper documentation, the exact nature and mechanism of the reported behavior remain unverified.

**Why it matters:** Desktop agent wrappers running native code with elevated local privileges require strict supply-chain scrutiny.

[twitter.com](https://twitter.com/addyosmani/status/2137276318526148657) · [discussion](https://news.ycombinator.com/item?id=51080837) · [github.com](https://github.com/LayoutXML/Umber-Finch-check) · [de-claude.net](https://de-claude.net/) · via Hacker News front page

## 5. Mistral prompts credential rotations following November Vibe sandbox breach

Mistral AI has notified customers to rotate credentials after discovering unauthorized third-party access to temporary Vibe sandboxes created on November 3 and 4, 2026. The compromise affected environments running Vibe Code and Vibe Work, potentially exposing uploaded source repositories, session logs, and any API secrets active during the incident window. Mistral confirmed the intrusion was contained within hours, the impacted instances were decommissioned, and services provisioned outside that specific two-day period were unaffected. This marks Mistral's second security disclosure this year following a supply-chain SDK tampering incident in May.

**Why it matters:** Any API keys or database tokens exposed in interactive LLM coding workspaces should be treated as compromised immediately.

[bleepingcomputer.com](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/) · [discussion](https://news.ycombinator.com/item?id=51091536) · via Hacker News (AI)

## 6. SHINE harness benchmarks spoken mid-trajectory intent shifts without resets

Handling in-flight user corrections is tricky because agents must adapt without resetting physical or contextual state back to zero. The Talk2Switch benchmark and SHINE harness evaluate this problem across continuous execution by combining role-specific wording, planning, verification, and recovery agents over a shared, time-indexed scene memory. Using a recursive self-improvement pipeline to collect failure-guided demonstrations, the authors fine-tuned a π_{0.5} executor model. The combined architecture increased the instruction success rate on the non-reset LIBERO-Goal-Switch benchmark by 63.83 absolute percentage points over baseline π_{0.5}.

**Why it matters:** Rigid agent state machines often choke when a user changes their mind halfway through an action sequence; testing dynamic recovery without state wipes is the right benchmark design.

[huggingface.co](https://huggingface.co/papers/2612.37610) · via HF Daily Papers

## 7. Obs2Act synthesizes reusable perception tools and strategy memory from execution errors

Rather than relying strictly on fixed tools or endless in-context trajectory summaries, the Obs2Act framework splits agent experience into strategic text memory and executable code primitives. Subtask goals, decisions, and verification results post to a shared Blackboard, keeping prompt history compact by replacing raw multi-image contexts with structured state handoffs. Retrospective post-episode evaluations then refine planning lessons while a tool-maker agent consolidates or repairs programmatic perception routines. In physical robotic experiments, three rounds of co-evolution improved manipulation task success by 40 percentage points while slashing context input tokens by over 80%.

**Why it matters:** Allowing an agent harness to generate, validate, and store its own programmatic inspection tools creates a cleaner path to self-improvement than merely stuffing raw execution traces into prompts.

[huggingface.co](https://huggingface.co/papers/2612.40783) · via HF Daily Papers

## 8. llama.cpp fixes sliding window cache recycling during slot save/restore

Release b13791 fixes an issue in llama.cpp where restoring diverged prompt slots failed when using sliding window attention with `--swa-full`. Although the cache allocation was full-sized under that flag, `find_slot` continued recycling cells outside the active window and `state_write` skipped them, forcing full re-processing of restored slots that diverged deeper than the window limit. The update introduces a `swa_keep_all` flag checked across both recycling paths in `find_slot` and serialization routines, ensuring preserved prefixes outside the window remain reusable without altering attention masking.

**Why it matters:** This patch prevents silent cache misses and expensive prompt reprocessing when managing branching agent sessions or speculative branches on SWA models.

[github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13791) · via llama.cpp releases

## Quick hits

- llama.cpp release b13792 fixes OpenCL Flash Attention crashes on Intel GPUs for context windows of 2048 tokens and above. ([github.com](https://github.com/ggml-org/llama.cpp/releases/tag/b13792))
- NumericBridge introduces tooling to trace and resolve numerical divergence and parameter update mismatches when migrating LLMs between GPU and NPU hardware stacks. ([huggingface.co](https://huggingface.co/papers/2612.41334))
- The OWASP Top 10 for LLMs v2.0 and NIST AI 600-1 compliance kits have released CLI tooling to assist with vendor procurement audits. ([github.com](https://github.com/Aligned-Institute/owasp-llm-procurement-checklist))
- A new interpretability paper demonstrates that behavioral traits like persona conditioning leave decodable semantic traces in model activations even when generated text never mentions the trait. ([huggingface.co](https://huggingface.co/papers/2612.40074))
- UniVA-Skill proposes a structured agent harness coordinating multi-step planning, craft consistency, and client brief adherence for commercial video production workflows. ([huggingface.co](https://huggingface.co/papers/2612.37753))
- NVIDIA's Nemotron-Labs-Dory2.0-4B has been published in GGUF format for llama.cpp inference. ([huggingface.co](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF))

May your tool calls stay deterministic and your cache slots never evict early.

---

Written by [NewsRing](https://github.com/CoronRing/NewsRing). Get your own feed, in your own tone.

<sub>35 of 35 sources read. 88 candidates, 88 reviewed, gemini/gemini-3.8-flash, 840s, 3 model calls, $0.0451.</sub>
