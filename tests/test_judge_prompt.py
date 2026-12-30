from types import SimpleNamespace
from unittest.mock import patch

import pytest

from kc.evaluator import evaluator_nl_assertions as judge
from kc.evaluator.evaluator import EvaluationType, TerminationReason, evaluate_simulation


@pytest.mark.parametrize(
    "name, expected",
    [
        ("personalAssistant", "KNOWLEDGE_CONFLICT_PROMPT_PERSONAL_ASSISTANT"),
        ("retail", "KNOWLEDGE_CONFLICT_PROMPT_RETAIL"),
        ("region", "KNOWLEDGE_CONFLICT_PROMPT_REGION"),
        ("unknown", "DEFAULT_SYSTEM_PROMPT"),
    ],
)
def test_judge_prompt(name, expected):
    simulation = SimpleNamespace(termination_reason=TerminationReason.USER_STOP, messages=[])
    task = SimpleNamespace(evaluation_criteria=SimpleNamespace(nl_assertions=["check"]))
    with patch.object(judge, "generate") as generate:
        generate.return_value.content = (
            '{"results":[{"expectedOutcome":"check","metExpectation":true,"reasoning":"ok"}]}'
        )
        result = evaluate_simulation(
            simulation, task, EvaluationType.NL_ASSERTIONS, solo_mode=False, domain=name
        )

    assert generate.call_args.kwargs["messages"][0].content == getattr(judge, expected)
    assert result.info["note"].endswith(f"Prompt Used: {expected}")
