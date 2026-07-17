"""Core cognitive loop for JULES / IAC.

This module intentionally starts small: it provides a deterministic,
testable loop that can later be connected to real memory stores,
providers, and tools.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class Observation:
    """Raw signal captured from the environment."""

    goal: str
    signals: dict[str, Any] = field(default_factory=dict)
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


@dataclass(frozen=True)
class Plan:
    """Ordered strategy produced by the cognitive loop."""

    goal: str
    steps: list[str]
    confidence: float


@dataclass(frozen=True)
class ActionResult:
    """Result returned after execution planning."""

    status: str
    plan: Plan
    memory_key: str


class MemoryStore:
    """Minimal in-memory associative store.

    The API is deliberately tiny so it can be replaced by SQLite, Chroma,
    LanceDB, Redis, or a vector database without changing the cognitive loop.
    """

    def __init__(self) -> None:
        self._items: dict[str, Any] = {}

    def remember(self, key: str, value: Any) -> None:
        self._items[key] = value

    def recall(self, key: str, default: Any | None = None) -> Any:
        return self._items.get(key, default)

    def snapshot(self) -> dict[str, Any]:
        return dict(self._items)


class IACEngine:
    """Observation -> Memory -> Context -> Plan -> Action -> Learning."""

    def __init__(self, memory: MemoryStore | None = None) -> None:
        self.memory = memory or MemoryStore()

    def observe(self, goal: str, **signals: Any) -> Observation:
        if not goal.strip():
            raise ValueError("goal must not be empty")
        return Observation(goal=goal.strip(), signals=signals)

    def synthesize_context(self, observation: Observation) -> dict[str, Any]:
        previous_runs = self.memory.recall("run_count", 0)
        return {
            "goal": observation.goal,
            "signals": observation.signals,
            "previous_runs": previous_runs,
            "created_at": observation.created_at,
        }

    def plan(self, context: dict[str, Any]) -> Plan:
        goal = str(context["goal"])
        steps = [
            "observe_environment",
            "retrieve_relevant_memory",
            "synthesize_current_context",
            f"decompose_goal:{goal}",
            "select_next_action",
            "record_learning_signal",
        ]
        return Plan(goal=goal, steps=steps, confidence=0.72)

    def execute(self, plan: Plan) -> ActionResult:
        run_count = int(self.memory.recall("run_count", 0)) + 1
        memory_key = f"run:{run_count}"
        self.memory.remember(memory_key, plan)
        self.memory.remember("run_count", run_count)
        return ActionResult(status="planned", plan=plan, memory_key=memory_key)

    def run(self, goal: str, **signals: Any) -> ActionResult:
        observation = self.observe(goal, **signals)
        context = self.synthesize_context(observation)
        plan = self.plan(context)
        return self.execute(plan)
