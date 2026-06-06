# Agent Failure Simulator

Deterministic failure and recovery simulator for tool-using agents.

Makes retries, fallback behavior, and partial failure visible before production.

## Demo

```bash
PYTHONPATH=src python3 -m agent_failure_simulator
```

## Tests

```bash
python3 -m pytest
```

See [docs/PRD.md](docs/PRD.md) for the product boundary and architecture decision.
