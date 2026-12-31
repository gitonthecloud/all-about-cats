"""Free, offline check of the logging wrapper. Uses a fake model and no API quota."""
from pydantic_ai.models.test import TestModel

from agent import agent
from qa import ask


def test_ask_records_answer():
    with agent.override(model=TestModel(call_tools=[])):
        record = ask("Where do Siamese cats come from?")
    assert record["answer"]
    assert record["tools"] == []