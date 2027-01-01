# Episode 01: Where AI Fits in a Software System

**EAIP milestone 01:** a deterministic, read-only application tool boundary. See the [capstone roadmap](../../docs/CAPSTONE_ROADMAP.md).

A synthetic example: "Which equipment has a temperature alert, and what is its reading?"

## Layers

1. The application receives a structured request. In this example it is handwritten.
2. The executor checks whether the tool is registered and checks the argument names/types.
3. A read-only function returns synthetic equipment data.
4. The executor returns a predictable success/error response.

```text
Handwritten request (future: model)
           |
           v
 Tool registry + validation
           |
           v
 Read-only Python function
           |
           v
 Structured result
```

We can ask for a reading or list alerts. We cannot restart a device because no such tool is exposed. This is an allowlist, not complete authorisation. The example uses an invented temperature limit of 75 degrees Celsius, solely to teach the difference between programmed rules and learning from data.

## Walkthrough

- Open device_tools.py: fixed dictionary of fictional readings; one lookup and one rule.
- Open tool_executor.py: registry, input checks, call using **arguments and result envelope.
- Open demo.py: four handcrafted requests, two successes and two rejections.
- Run python demo.py and python -m unittest -v in this folder.

Example:
```json
{"tool": "get_device_reading", "arguments": {"device_id": "PUMP-02"}}
```
returns a successful result containing temperature_c = 81 and vibration_mm_s = 3.7. Listing temperature alerts returns PUMP-02. An unknown tool and invalid argument type are rejected.

## What this does NOT prove

No model selected the tools. No model was trained or evaluated. No actual machinery was monitored or controlled. The rule is not a predictive-maintenance model. A production implementation would require identity, authorisation, schemas, audit, timeouts, safe failure handling and (where applicable) human approval for writes. The following modules will add actual model training and evaluation, model adapters, retrieval and a bounded agent loop.

## Rehearsal checks

Explain each of the four example requests without reading a script. Change an example device ID, add a test for a missing argument, and change a fictional reading to observe how the explicit threshold behaves. Explain why a function call isn't an agent, and which logic should remain in application code.
