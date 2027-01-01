# Engineering Intelligence

Building an Enterprise Agentic Intelligence Platform.

An independent series by Maverik Punungwe, exploring the principles behind AI systems and how they fit into software architecture and, eventually, physical systems. The experiments are deliberately small and reproducible. Each episode builds a subsystem or validates an engineering decision toward a reference platform for synthetic enterprise operations. See the [capstone roadmap](docs/CAPSTONE_ROADMAP.md) and [target architecture](docs/capstone.svg).

| Episode | Topic | Status |
|---|---|---|
| 01 | Where AI Fits in a Software System: controlled tool execution | Reference demonstration |
| 02 | The mathematics behind machine learning | Planned |

## The capstone

**Enterprise Agentic Intelligence Platform (EAIP)** is the target, not the current implementation. An operations analyst will be able to ask which pumps need attention, consult approved operating documents, and receive a grounded recommendation. A bounded workflow may propose a simulated maintenance ticket for human approval. The model proposes; deterministic application code validates requests, enforces policy and executes only authorised operations.

The 16 episodes build towards this system through reusable components, measured experiments and architecture decisions. Start with a modular monolith; make model providers, retrieval, MCP and specialist agents incremental choices. See the roadmap for the acceptance criteria. All equipment and enterprise records are synthetic.

**Current milestone:** Episode 01 only. No model-driven requests, RAG, agent loop or live equipment connection yet.

## Episode 01

A model that proposes an operation should not automatically acquire the ability to execute arbitrary code. This exercise demonstrates the application boundary: a small, read-only tool registry for **synthetic industrial telemetry**.

There is no LLM, network connection, hardware, trained model or autonomous agent in this episode. Requests are written by hand to simulate a future model's structured tool request. The temperature threshold is fictional and must not be applied to real equipment.

Run with Python 3.12 (no dependencies):

```powershell
cd episodes/01-tool-execution
python demo.py
python -m unittest -v
```

Or, with uv already installed:

```powershell
cd episodes/01-tool-execution
uv run --no-project --python 3.12 python demo.py
uv run --no-project --python 3.12 python -m unittest -v
```

Read the [episode README](episodes/01-tool-execution/README.md) for the flow, limitations and next steps. This is an educational reference, not a production safety or security boundary. Source code must be reviewed and understood before publication. No code from an employer or client is included.
