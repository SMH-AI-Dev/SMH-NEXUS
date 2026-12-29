"""Canonical, privacy-aware event models used by NEXUS."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import json
from typing import Any
from uuid import uuid4


def utc_now() -> datetime:
    """Return a timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


@dataclass(slots=True)
class NexusEvent:
    """A normalized event with explicit provenance.

    Collection adapters must not put credentials, tokens, passwords or private keys
    into payloads. Permission and redaction metadata are first-class fields.
    """

    source_id: str
    source_type: str
    event_type: str
    payload: dict[str, Any] = field(default_factory=dict)
    event_id: str = field(default_factory=lambda: str(uuid4()))
    occurred_at: datetime = field(default_factory=utc_now)
    received_at: datetime = field(default_factory=utc_now)
    schema_version: int = 1
    adapter_name: str = "manual"
    adapter_version: str = "0.1.0"
    project_id: str | None = None
    task_id: str | None = None
    permission_scope: str = "manual"
    content_classification: str = "unclassified"
    redaction_status: str = "not_processed"
    confidence: float | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-compatible representation."""
        data = asdict(self)
        data["occurred_at"] = self.occurred_at.astimezone(timezone.utc).isoformat()
        data["received_at"] = self.received_at.astimezone(timezone.utc).isoformat()
        return data

    def to_json(self) -> str:
        """Serialize the event as stable UTF-8-friendly JSON."""
        return json.dumps(self.to_dict(), ensure_ascii=False, sort_keys=True)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "NexusEvent":
        """Build an event from a decoded record."""
        values = dict(data)
        for key in ("occurred_at", "received_at"):
            value = values.get(key)
            if isinstance(value, str):
                values[key] = datetime.fromisoformat(value)
        return cls(**values)
