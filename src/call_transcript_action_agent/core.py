from __future__ import annotations

import re
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class ActionItem:
    owner: str
    task: str
    due: str | None
    source: str

    def to_dict(self) -> dict:
        return asdict(self)


SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")
PATTERNS = (
    re.compile(r"^(?P<owner>[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ'-]+)\s+will\s+(?P<task>.+?)(?:\s+by\s+(?P<due>[^.]+))?[.]?$", re.I),
    re.compile(r"^(?P<owner>[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ'-]+)\s+va a\s+(?P<task>.+?)(?:\s+para\s+(?P<due>[^.]+))?[.]?$", re.I),
    re.compile(r"^(?:action|acción|accion)\s*:\s*(?P<owner>[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ'-]+)\s+(?:to|debe)\s+(?P<task>.+?)(?:\s+by\s+|\s+para\s+)?(?P<due>\d{4}-\d{2}-\d{2}|tomorrow|next week|mañana|la próxima semana)?[.]?$", re.I),
)


def _sentences(text: str) -> list[str]:
    return [" ".join(s.split()) for s in SENTENCE_SPLIT.split(text.strip()) if s.strip()]


def analyze_transcript(text: str) -> dict:
    sentences = _sentences(text)
    actions: list[ActionItem] = []
    questions: list[str] = []
    risks: list[str] = []
    decisions: list[str] = []

    for sentence in sentences:
        lower = sentence.lower()
        for pattern in PATTERNS:
            match = pattern.match(sentence)
            if match:
                due = match.groupdict().get("due")
                task = match.group("task").strip(" .")
                if due and task.lower().endswith(due.lower()):
                    task = task[: -len(due)].rstrip(" ,")
                actions.append(ActionItem(match.group("owner").title(), task, due.strip(" .") if due else None, sentence))
                break
        if sentence.endswith("?"):
            questions.append(sentence)
        if lower.startswith(("risk:", "riesgo:")) or " risk is " in lower or " el riesgo es " in lower:
            risks.append(sentence)
        if lower.startswith(("decision:", "decisión:", "we agreed", "acordamos")):
            decisions.append(sentence)

    summary = " ".join(sentences[:2])
    return {
        "summary": summary,
        "actions": [item.to_dict() for item in actions],
        "questions": questions,
        "risks": risks,
        "decisions": decisions,
    }
