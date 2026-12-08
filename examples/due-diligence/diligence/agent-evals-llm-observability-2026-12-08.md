DILIGENCE  Agent evals / LLM observability  2026-12-08

**QUESTION:** How crowded is the market for testing, evaluating and monitoring AI agents and LLM apps, who are the main players, and where is it heading?

**VERDICT (one line):** Very crowded and already consolidating: basic tracing is becoming a bundled feature, and the less settled ground is judging whether agents did the right thing.  **Confidence:** medium on crowding and consolidation, low on market size and on who is winning on revenue.

Research, not financial advice. Sources are public web pages only. "(secondary)" means I found no primary confirmation.

## FACTS

### Consolidation (2026)
| Target | Buyer | When | Price | Source |
|---|---|---|---|---|
| Langfuse | ClickHouse | Jan 2026 (secondary for date) | not disclosed | [ClickHouse](https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability), [Orrick](https://www.orrick.com/en/News/2026/01/Open-source-LLM-Observability-Langfuse-Acquired-by-ClickHouse-Inc) |
| Helicone | Mintlify | Mar 2026; product reported in maintenance mode (secondary) | not disclosed | [Stratiflux](https://www.stratiflux.com/ai/tools/helicone) |
| Promptfoo | OpenAI | announced 9 Mar 2026 | not disclosed | [OpenAI](https://openai.com/index/openai-to-acquire-promptfoo/) |
| Quotient AI | Databricks | 11 Mar 2026 (secondary) | not found | [Startups Acquired](https://www.startupsacquired.com/deals/databricks-acquires-quotient-ai) |
| Galileo | Cisco (Splunk) | announced 9 Apr, completed by 22 May 2026 | not stated in the post | [Cisco](https://blogs.cisco.com/news/cisco-announces-the-intent-to-acquire-galileo) |
| Arize (Phoenix) | Dynatrace | announced 13 Aug; closed 1 Oct 2026 (secondary for close) | $915M, about $815M of it cash | [Dynatrace](https://ir.dynatrace.com/news-events/press-releases/detail/435/dynatrace-to-acquire-ai-observability-leader-arize), [close](https://www.developer-tech.com/news/dynatrace-completes-arize-acquisition-for-ai-observability/) |

### Funding (still flowing to independents)
- LangChain (LangSmith): $300M Series C at $3B, led by CapitalG, 13 Nov 2026. It says 7,000+ organizations use LangSmith. No revenue disclosed. [LangChain](https://www.langchain.com/blog/series-c)
- Braintrust: $80M Series B led by ICONIQ, 17 Feb 2026. [Braintrust](https://www.braintrust.dev/blog/announcing-series-b) The $800M valuation is not in the company post (secondary). [TrueUp](https://www.trueup.io/co/braintrust-dev)
- Patronus AI: $50M Series B, $70M total, 25 Jun 2026; now focused on simulated environments for stress-testing agents. [SiliconANGLE](https://siliconangle.com/2026/06/25/patronus-ai-grabs-50m-funding-stress-test-ai-agents-simulated-environments/)
- Raindrop: CRV-led Series A, 17 Sep 2026, $50M total raised. Reports of the round size conflict ($22.6M vs $35M). [The Next Web](https://thenextweb.com/news/raindrop-series-a-50m-crv-agent-failures-simulations)
- Judgment Labs: $32M seed plus Series A led by Lightspeed, May 2026 (secondary). [Talkshi](https://talkshi.com/blog/judgment-labs-32m-agent-evals)
- Coval (voice-agent testing): $28M Series A, Jun 2026. [The Next Web](https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing)
- Laminar: $3M seed, Mar 2026. [Tech.eu](https://tech.eu/2026/03/17/agent-debugging-startup-laminar-raises-3m-seed-to-tackle-the-observability-gap-in-ai-agents)

### Platforms bundling it
- Datadog: spans sent to its agent observability product are up 9x in 2026 (usage, not revenue). One customer is replacing a standalone commercial tool with it. Q3 call, 4 Nov 2026. [Transcript](https://www.fool.com/earnings/call-transcripts/2026/11/04/datadog-ddog-q3-2026-earnings-call-transcript/)
- AWS: AgentCore Evaluations generally available 31 Mar 2026, with 13 built-in evaluators, live-traffic scoring and CI testing. [AWS](https://aws.amazon.com/about-aws/whats-new/2026/03/agentcore-evaluations-generally-available)
- Microsoft: Foundry evaluations reported generally available Mar 2026, some features in preview (secondary). [Comparison](https://rickhigh.substack.com/p/ai-agent-hyperscalers-microsoft-foundry)
- OpenAI: scheduled its hosted Evals API and dashboard to shut down on 30 Nov 2026, pointing users to Promptfoo. [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)

### Demand
LangChain's survey of 1,340 people, run 18 Nov to 2 Dec 2025. It is vendor-run, 63% tech-industry, and a year old. [Report](https://www.langchain.com/state-of-agent-engineering)
- 89% have some agent observability; 62% have detailed tracing.
- 52% run offline evals; 37% run online evals.
- Quality is the top barrier to production (32%), then latency (20%).

### Market size (weak evidence)
- $2.69B in 2026, $9.26B by 2030 (36.2% CAGR) for "LLM observability platforms": The Business Research Company. [Report page](https://www.thebusinessresearchcompany.com/report/large-language-model-llm-observability-platform-global-market-report)
- $3.2B already in 2025, $24.8B by 2034: Dataintelo. [Report page](https://dataintelo.com/report/llm-observability-platform-market)
- I did not see either firm's method. The two disagree on the base, and I would not rely on either.
- Gartner (30 Mar 2026) predicts LLM observability investment in 50% of GenAI deployments by 2028, up from 15%. This is an adoption forecast, not a dollar size. I saw it only in search results; the page refused a direct fetch. [Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-03-30-gartner-predicts-by-2028-explainable-ai-will-drive-llm-observability-investments-to-50-percent-for-secure-genai-deployment)

### Business model and list prices (checked 8 Dec 2026)
Free tier, then subscription plus usage, with custom enterprise plans.
- LangSmith: Plus $39 per seat per month, plus usage. [Pricing](https://www.langchain.com/pricing)
- Langfuse: $29 / $199 / $2,499 per month; overage from $8 per 100k units; core features MIT-licensed. [Pricing](https://langfuse.com/pricing)
- Braintrust: Pro $249 per month, then per GB, score and credit. [Pricing](https://www.braintrust.dev/pricing)

## COMPETITORS
| name | how they differ | funding / owner |
|---|---|---|
| LangSmith | Tied to the most prominent agent framework company; broad agent platform | $300M C at $3B (Nov 2026) |
| Braintrust | Evals-first, extended into production observability | $80M B (Feb 2026) |
| Langfuse | Open source, self-hostable, low list price | owned by ClickHouse |
| Arize / Phoenix | Evals and observability, enterprise plus open source | owned by Dynatrace |
| Datadog | Sells it to existing monitoring customers | public company |
| Splunk (Galileo) | Observability combined with security | owned by Cisco |
| AWS / Microsoft | Built into the agent runtime | cloud platforms |
| Raindrop, Judgment Labs | Find failures in production agent behaviour | $50M and $32M raised |
| Patronus, Coval | Simulation before release (Coval: voice) | $50M B, $28M A |

This is not a full census.

## WHERE IT IS HEADING (my inference from the facts above)
1. **More bundling.** Observability vendors, a database company, a cloud and model labs have bought or built this. A standalone tracing product is the most exposed position.
2. **From "what happened" to "was it right".** The gap between 89% observability and 37% online evals is where there is room to grow. It could also mean many teams do not value evals enough to pay.
3. **Testing before release.** Simulation and replaying production traffic (Raindrop, Patronus, Coval) is where several 2026 raises went.
4. **Lower lock-in, eventually.** OpenTelemetry's GenAI conventions are still not stable (secondary, Nov 2026). A stable standard would make switching easier. [Summary](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke)
5. **For a new entrant:** generic tracing looks closed. A narrow domain (voice, regulated industries) or outcome verification looks more open. I did not test this with buyers.

## RISKS
- **Bundling:** platforms can include this at little extra cost.
- **Platform dependence:** a lab or cloud can change or drop tooling, as OpenAI did with hosted Evals.
- **Buyer continuity:** acquired tools may be wound down or repriced; Helicone is the reported example.
- **Neutrality:** a tool owned by a model lab or cloud may be a weaker judge of rivals' models.
- **Revenue unproven:** none of the funding or deal announcements I read gave revenue or ARR.

## OPEN QUESTIONS (what would change the verdict)
- What are LangSmith's and Braintrust's revenue and retention? Strong numbers would show an independent company can still grow large here.
- How much of Datadog's 9x span growth is paid, and how often does it displace specialists? One example is not a trend.
- Do enterprises buy evals separately or accept the cloud's built-in ones?
- Does online-eval adoption rise well above 37% in the next survey?
- Which segment do you care about, and why (join, build, partner, invest)? The answer differs for each.

## NOT COVERED
- No paid databases, filings analysis, expert calls or customer interviews. No hiring or web-traffic signals, and no founder backgrounds beyond what sources mentioned.
- Not researched in depth: Weights & Biases Weave, MLflow, Comet Opik, Confident AI, Google, security and red-teaming vendors.
