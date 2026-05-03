"""Pseudocode-style LangChain adapter without external imports.

Replace the placeholder callables with real LangChain / LangGraph nodes when wiring.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List


@dataclass
class DiagnosticState:
    locale: str
    recall_notes: List[str] = field(default_factory=list)
    unverified: List[str] = field(default_factory=list)
    events: List[Dict[str, Any]] = field(default_factory=list)


def listen_node(state: DiagnosticState, llm: Callable[[str], str]) -> DiagnosticState:
    prompt = f"[{state.locale}] conduct free recall; do not dump syllabus"
    state.events.append({"type": "free_recall", "prompt": prompt})
    state.recall_notes.append(llm(prompt))
    return state


def verify_gap_node(state: DiagnosticState) -> DiagnosticState:
    # TODO: merge with schemas/diagnosis-event.json in production
    state.unverified.append("pending_evidence")
    return state


def hint_node(state: DiagnosticState, llm: Callable[[str], str]) -> DiagnosticState:
    prompt = f"[{state.locale}] learner stuck -> apply H0-H3 before H5"
    state.events.append({"type": "hint_event", "hint": prompt})
    state.events.append({"ai_reply": llm(prompt)})
    return state


def build_stub_chain(llm: Callable[[str], str]):
    def run(locale: str) -> DiagnosticState:
        state = DiagnosticState(locale=locale)
        state = listen_node(state, llm)
        state = verify_gap_node(state)
        state = hint_node(state, llm)
        return state

    return run


if __name__ == "__main__":
    stub_llm = lambda text: f"echo:{text[:30]}"

    chain = build_stub_chain(stub_llm)
    final_state = chain("en-US")
    print(final_state)
