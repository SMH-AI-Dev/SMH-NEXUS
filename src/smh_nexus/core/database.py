"""Local SQLite persistence for NEXUS Stage 1."""

from __future__ import annotations

from pathlib import Path
import sqlite3
from typing import Iterable

from .models import NexusEvent

SCHEMA_VERSION = 1


class NexusDatabase:
    """Small SQLite repository. No network connections are created."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path).expanduser().resolve()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS schema_metadata (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
                """
            )
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS events (
                    event_id TEXT PRIMARY KEY,
                    schema_version INTEGER NOT NULL,
                    occurred_at TEXT NOT NULL,
                    received_at TEXT NOT NULL,
                    source_id TEXT NOT NULL,
                    source_type TEXT NOT NULL,
                    event_type TEXT NOT NULL,
                    project_id TEXT,
                    task_id TEXT,
                    permission_scope TEXT NOT NULL,
                    content_classification TEXT NOT NULL,
                    redaction_status TEXT NOT NULL,
                    confidence REAL,
                    adapter_name TEXT NOT NULL,
                    adapter_version TEXT NOT NULL,
                    payload_json TEXT NOT NULL
                )
                """
            )
            connection.execute(
                "CREATE INDEX IF NOT EXISTS idx_events_occurred_at ON events(occurred_at)"
            )
            connection.execute(
                "CREATE INDEX IF NOT EXISTS idx_events_source ON events(source_id, event_type)"
            )
            connection.execute(
                """
                INSERT INTO schema_metadata(key, value)
                VALUES('schema_version', ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value
                """,
                (str(SCHEMA_VERSION),),
            )

    def add_event(self, event: NexusEvent) -> None:
        """Persist one event; duplicate event IDs are rejected by SQLite."""
        data = event.to_dict()
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO events (
                    event_id, schema_version, occurred_at, received_at,
                    source_id, source_type, event_type, project_id, task_id,
                    permission_scope, content_classification, redaction_status,
                    confidence, adapter_name, adapter_version, payload_json
                ) VALUES (
                    :event_id, :schema_version, :occurred_at, :received_at,
                    :source_id, :source_type, :event_type, :project_id, :task_id,
                    :permission_scope, :content_classification, :redaction_status,
                    :confidence, :adapter_name, :adapter_version, :payload_json
                )
                """,
                {
                    **data,
                    "occurred_at": data["occurred_at"],
                    "received_at": data["received_at"],
                    "payload_json": __import__("json").dumps(
                        data["payload"], ensure_ascii=False, sort_keys=True
                    ),
                },
            )

    def list_events(self, limit: int = 100) -> list[NexusEvent]:
        """Return newest events first."""
        if limit < 1:
            raise ValueError("limit must be greater than zero")
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM events ORDER BY occurred_at DESC LIMIT ?", (limit,)
            ).fetchall()
        events: list[NexusEvent] = []
        for row in rows:
            record = dict(row)
            record["payload"] = __import__("json").loads(record.pop("payload_json"))
            events.append(
                NexusEvent(
                    event_id=record["event_id"],
                    schema_version=record["schema_version"],
                    occurred_at=__import__("datetime").datetime.fromisoformat(record["occurred_at"]),
                    received_at=__import__("datetime").datetime.fromisoformat(record["received_at"]),
                    source_id=record["source_id"],
                    source_type=record["source_type"],
                    event_type=record["event_type"],
                    project_id=record["project_id"],
                    task_id=record["task_id"],
                    permission_scope=record["permission_scope"],
                    content_classification=record["content_classification"],
                    redaction_status=record["redaction_status"],
                    confidence=record["confidence"],
                    adapter_name=record["adapter_name"],
                    adapter_version=record["adapter_version"],
                    payload=record["payload"],
                )
            )
        return events

    def count_events(self) -> int:
        with self._connect() as connection:
            row = connection.execute("SELECT COUNT(*) AS total FROM events").fetchone()
        return int(row["total"])

    def close(self) -> None:
        """Compatibility method; connections are scoped per operation."""
        return None
