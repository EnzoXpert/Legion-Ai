import pytest
from legion_core_claw import AIEngine
from legion_core_claw.agents.orchestrator import Agent, Task


def test_missing_model_does_not_echo_input():
    with pytest.raises(RuntimeError, match="responder"):
        AIEngine().reason("hello")


def test_responder_receives_full_prompt():
    seen = {}
    def respond(**kwargs):
        seen.update(kwargs)
        return "answer"
    engine = AIEngine(model="demo", provider="localai", responder=respond)
    assert engine.reason("a" * 500, {"role": "emma"}, 0.2) == "answer"
    assert seen == dict(provider="localai", model="demo", temperature=0.2,
                        prompt="a" * 500 + "\n\nContext:\n  role: emma\n")


def test_blank_response_rejected():
    with pytest.raises(RuntimeError, match="no text"):
        AIEngine(responder=lambda **kwargs: " ").reason("hello")


def test_no_false_execution():
    engine = AIEngine()
    tools = [{"name": "example"}]
    assert engine.select_tools("hello", tools) == []
    assert engine.execute_with_tools("hello", tools)["status"] == "simulated"
    assert engine.execute_with_tools("hello", tools, "direct")["status"] == "not_implemented"
    result = Agent("1", "demo").execute_task(Task("2", "hello", "1"))
    assert result["status"] == "simulated"


def test_atlas_modelfile():
    from pathlib import Path
    source = (Path(__file__).resolve().parents[1] / "models/atlas/Modelfile").read_text(encoding="utf8")
    assert source.startswith("FROM qwen2.5:3b\n")
    assert source.count('"""') == 2
    assert 'SYSTEM """\nYou are ATLAS Goldenvael' in source
