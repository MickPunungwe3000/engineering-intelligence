# Engineering Intelligence

Exploring AI from an engineer's perspective.

An independent series by Maverik Punungwe, exploring the principles behind AI systems and how they fit into software architecture and, eventually, physical systems. The experiments are deliberately small, reproducible and cumulative.

| Episode | Topic | Status |
|---|---|---|
| 01 | Exploring AI as a Software Engineer: controlled tool execution | Reference demonstration |
| 02 | The mathematics behind machine learning | Planned |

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

Read the episode README for the flow, limitations and next steps. This is an educational reference, not a production safety or security boundary. Source code must be reviewed and understood before publication. No code from an employer or client is included.
