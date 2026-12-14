"""Synthetic, dependency-free defensive event normalization sample."""

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import re
from typing import Any, Mapping

ALLOWED_KINDS = frozenset({"notice", "status", "alert"})
SECRET = re.compile(r"(?i)\b(api[_-]?key|token|password)\s*[:=]\s*([^\s,;]+)")

class InvalidEvent(ValueError):
    """Input is outside the documented boundary."""

@dataclass(frozen=True, slots=True)
class NormalizedEvent:
    kind: str
    title: str
    body: str
    occurred_at: str
    fingerprint: str

def _text(raw: Mapping[str, Any], field: str, limit: int) -> str:
    value = raw.get(field)
    if not isinstance(value, str):
        raise InvalidEvent(f"{field} must be a string")
    value = " ".join(value.split())
    if not value or len(value) > limit:
        raise InvalidEvent(f"{field} must contain 1..{limit} characters")
    return SECRET.sub(lambda m: f"{m.group(1)}=[REDACTED]", value)

def normalize_event(raw: Mapping[str, Any]) -> NormalizedEvent:
    if not isinstance(raw, Mapping):
        raise InvalidEvent("event must be a mapping")
    kind = raw.get("kind")
    if kind not in ALLOWED_KINDS:
        raise InvalidEvent("unexpected event kind")
    title, body = _text(raw, "title", 160), _text(raw, "body", 2000)
    try:
        parsed = datetime.fromisoformat(str(raw.get("occurred_at")).replace("Z", "+00:00"))
    except ValueError as exc:
        raise InvalidEvent("invalid timestamp") from exc
    if parsed.tzinfo is None:
        raise InvalidEvent("timestamp must include timezone")
    occurred_at = parsed.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    canonical = json.dumps({"kind": kind, "title": title, "body": body, "occurred_at": occurred_at}, sort_keys=True, separators=(",", ":")).encode()
    return NormalizedEvent(kind, title, body, occurred_at, hashlib.sha256(canonical).hexdigest())
