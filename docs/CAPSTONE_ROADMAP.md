# Engineering Intelligence: Building an Enterprise Agentic Intelligence Platform
Version 2.0 | 1 January 2027 | Target architecture and milestones, not completed features.

## Mission
What changes when the systems we build begin making probabilistic decisions? Design, implement, measure and defend an enterprise reference system that uses models for interpretation and recommendations, while deterministic application code enforces business rules and allowed operations.

## Demonstration scenario
An operations analyst asks: "Which pumps need attention, what does the operating manual recommend, and what should we do next?" Synthetic telemetry is retrieved by an authorised read-only tool; a model interprets the request; retrieved documents support the response; a bounded workflow can propose a maintenance ticket for human approval. No real devices, live payments or production customer data are involved. A second synthetic enterprise domain may be added only after the core system works.

## Target architecture
The [capstone.svg](capstone.svg) is a concept diagram. Start with a modular monolith and a simple orchestrator; add distinct agents only where measurement supports the additional complexity. Research, engineering and operations responsibilities are candidates, sales is optional/stretch. Security, observability and evaluation are cross-cutting controls, not merely a final layer. FastAPI, validated tools and model adapters; persistence/retrieval when justified; CI and reproducibility; optional AWS deployment if budget is approved. All technologies in the diagram are candidates, not commitments.

## Incremental milestones
| Episode | Contribution to the platform |
|---|---|
| 01 | Deterministic read-only tool registry, validation and tests; establish architecture. No model yet. |
| 02 | Regression from scratch, error/loss measurement and gradient descent; learn how model parameters are fitted. |
| 03 | Train classical baseline, validation, generalisation and feature selection; establish offline evaluation. |
| 04 | Fraud detection as a separate synthetic experiment: class imbalance, false-positive costs, threshold decisions. Transfer method to alert evaluation. |
| 05 | Neural networks and backpropagation; compare against baselines. |
| 06 | Vision defect-detection experiment with held-out examples; optional visual evidence subsystem. |
| 07 | Tokenisation, attention and transformer internals; tiny experiment, not a replica of proprietary LLMs. |
| 08 | Introduce an actual model adapter, structured responses, validation and failure handling. |
| 09 | Knowledge ingestion, embeddings and retrieval; answer operating questions with citations. |
| 10 | Compare prompting/retrieval versus small adaptation where justified; use evaluation, not fine-tuning by default. |
| 11 | Build bounded agent loop from first principles; model proposes allowed tool calls, observe outcomes. |
| 12 | Explicit workflows, durable state, approval gates for simulated side effects and retries. |
| 13 | MCP tool interoperability and compare single-agent vs supervisor/specialist orchestration. |
| 14 | Test prompt injection, unauthorised calls, hallucinations, latency/cost, evaluation regression and tracing. |
| 15 | Containerised reference deployment, authentication, observability, CI and runbook; optional AWS deployment with cost limits. |
| 16 | Electronic engineering integration using synthetic sensor data or approved hardware read-only; complete capstone demonstration, architecture defence and documented limitations. |

Foundational experiments need not become runtime services. Every episode produces one reusable subsystem, validated experiment or architecture decision that informs the integrated platform.

## Definition of done
- A reproducible reference implementation with a working end-to-end demonstration: question -> model -> tool/retrieval -> evaluated response -> optional simulated approval workflow.
- Documented request/response boundaries, data ownership, allowed tools and failure modes. 
- At least one baseline and measured model/agent evaluation (task success, groundedness, error cases, cost and latency).
- Security tests cover unauthorised operations and invalid model outputs; no real physical control.
- Versioned code, setup, automated tests, architecture decisions, demo and operating runbook.
- Honest comparison of implemented features versus planned architecture; cloud and multi-agent extensions are conditional, not required to mislabel the system as production-ready.

## Episode 01 completion gate
Run the ten tests and demonstration locally. Show the tool request and both success and rejection paths. Explain the distinction between deterministic code and model-proposed action. Label the diagram TARGET ARCHITECTURE and publish only after reviewing all claims. No new code or hardware is needed for today's recording.
