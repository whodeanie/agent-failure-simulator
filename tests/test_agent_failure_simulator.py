from agent_failure_simulator.core import Step, run_scenario

def test_retry_recovers():
    result=run_scenario([Step("search", failures_before_success=1, max_retries=2)])
    assert result["status"] == "completed" and len(result["events"]) == 2

def test_fallback_recovers_exhausted_step():
    result=run_scenario([Step("large-model", failures_before_success=5, max_retries=1, fallback="small-model")])
    assert result["completed"] == ["small-model"]
