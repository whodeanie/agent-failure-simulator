from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class Step:
    name: str
    failures_before_success: int = 0
    max_retries: int = 1
    fallback: str | None = None

def run_scenario(steps: list[Step]) -> dict:
    events, completed = [], []
    for step in steps:
        attempts = 0
        while attempts <= step.max_retries:
            attempts += 1
            if attempts > step.failures_before_success:
                events.append({"step": step.name, "status": "success", "attempt": attempts})
                completed.append(step.name)
                break
            events.append({"step": step.name, "status": "failure", "attempt": attempts})
        else:
            if step.fallback:
                events.append({"step": step.name, "status": "fallback", "target": step.fallback})
                completed.append(step.fallback)
            else:
                return {"status": "failed", "completed": completed, "events": events}
    return {"status": "completed", "completed": completed, "events": events}
