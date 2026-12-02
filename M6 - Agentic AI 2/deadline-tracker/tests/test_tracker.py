# tests/test_tracker.py - the acceptance criteria of SPEC.md, as code.
from datetime import date
import pytest
import tracker


def sample():
    items = tracker.add([], "Marketing", "Exam resit", "2027-01-02")
    return tracker.add(items, "AI", "Agent mini-project", "2026-12-18")


def test_soonest_first_across_new_year():
    assert tracker.open_items(sample())[0]["task"] == "Agent mini-project"


def test_days_left_can_be_negative():
    item = sample()[1]
    assert tracker.days_left(item, today=date(2026, 12, 20)) == -2


@pytest.mark.parametrize("bad", ["18-12-2026", "tomorrow", "2026-13-01"])
def test_wrong_date_format_is_refused(bad):
    with pytest.raises(ValueError):
        tracker.add([], "AI", "Paper", bad)


def test_empty_task_is_refused():
    with pytest.raises(ValueError):
        tracker.add([], "AI", "  ", "2026-12-18")


def test_done_items_disappear_from_the_list():
    items = tracker.mark_done(sample(), "Agent mini-project")
    assert [i["task"] for i in tracker.open_items(items)] == ["Exam resit"]


def test_data_survives_a_restart(tmp_path):
    tracker.save(sample(), tmp_path / "d.json")
    assert tracker.load(tmp_path / "d.json") == sample()
