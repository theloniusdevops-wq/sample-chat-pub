"""Guardrails applied before and after every model call."""
import re

MAX_INPUT_CHARS = 2000
ALLOWED_TOPICS = ("order", "shipping", "delivery", "return", "refund", "agent")

_PII_PATTERNS = [
    (re.compile(r"\b\d{13,19}\b"), "[card]"),
    (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "[ssn]"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "[email]"),
]


def check_input(text: str) -> str | None:
    """Return a refusal reason, or None when the message may go to the model."""
    if not text.strip():
        return "empty"
    if len(text) > MAX_INPUT_CHARS:
        return "too_long"
    return None


def redact(text: str) -> str:
    """Remove PII before anything is logged."""
    for pattern, label in _PII_PATTERNS:
        text = pattern.sub(label, text)
    return text


def wants_human(text: str) -> bool:
    return text.strip().lower() in {"agent", "human", "person"}
