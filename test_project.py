import os
import json
import pytest
from project import HabitTracker, DATA_FILE
from datetime import date

# Helper: remove data file before each test
@pytest.fixture(autouse=True)
def clean_data_file():
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
    yield
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)


def test_add_habit():
    tracker = HabitTracker()
    tracker.add_habit("exercise")
    assert "exercise" in tracker.habits
    assert tracker.habits["exercise"] == []


def test_add_existing_habit():
    tracker = HabitTracker()
    tracker.add_habit("reading")
    tracker.add_habit("reading")  # Should not duplicate
    assert list(tracker.habits.keys()).count("reading") == 1


def test_log_habit():
    tracker = HabitTracker()
    tracker.add_habit("water")
    tracker.log("water")
    today = str(date.today())
    assert today in tracker.habits["water"]


def test_log_nonexistent_habit():
    tracker = HabitTracker()
    tracker.log("not_real")
    assert "not_real" not in tracker.habits


def test_log_twice_same_day():
    tracker = HabitTracker()
    tracker.add_habit("study")
    tracker.log("study")
    tracker.log("study")  # Should not duplicate
    assert len(tracker.habits["study"]) == 1


def test_persistence():
    tracker = HabitTracker()
    tracker.add_habit("coding")
    tracker.log("coding")

    # Reload from file
    new_tracker = HabitTracker()
    assert "coding" in new_tracker.habits
    assert len(new_tracker.habits["coding"]) == 1
