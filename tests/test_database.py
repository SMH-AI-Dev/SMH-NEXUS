from datetime import datetime, timezone

from smh_nexus.core.database import NexusDatabase
from smh_nexus.core.models import NexusEvent


def test_database_initializes_and_counts_events(tmp_path):
    database = NexusDatabase(tmp_path / "nexus.sqlite3")
    assert database.count_events() == 0


def test_event_round_trip(tmp_path):
    database = NexusDatabase(tmp_path / "nexus.sqlite3")
    event = NexusEvent(
        source_id="manual-test",
        source_type="manual",
        event_type="note.created",
        payload={"text": "نمونه فارسی", "approved": False},
        occurred_at=datetime(2026, 12, 29, tzinfo=timezone.utc),
    )

    database.add_event(event)
    results = database.list_events()

    assert len(results) == 1
    assert results[0].event_id == event.event_id
    assert results[0].payload == {"text": "نمونه فارسی", "approved": False}
    assert results[0].source_id == "manual-test"


def test_list_events_rejects_non_positive_limit(tmp_path):
    database = NexusDatabase(tmp_path / "nexus.sqlite3")
    try:
        database.list_events(0)
    except ValueError as exc:
        assert "greater than zero" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
