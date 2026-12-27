"""A single agent with explicit state and a hard limit on steps."""

from dataclasses import dataclass, field


@dataclass
class AgentState:
    question: str
    messages: list = field(default_factory=list)
    tool_calls: list = field(default_factory=list)  # keep for the report
    evidence_ids: set = field(default_factory=set)  # ids actually retrieved
    steps: int = 0


def call_model(messages, tools, model):
    """One chat request. Return either text or a requested tool call."""
    raise NotImplementedError("call_model")


def run_agent(question, model, max_steps=6):
    """Loop: ask the model -> run the tool -> append the result -> repeat.

    Stop on a final answer or at max_steps, and say which one happened.
    """
    raise NotImplementedError("run_agent")


def check_citations(report, state):
    """Return the cited sources that were never retrieved (should be empty)."""
    raise NotImplementedError("check_citations")
