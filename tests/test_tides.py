import sys
from pathlib import Path

from click.testing import CliRunner

sys.path.insert(0, str(Path(__file__).parent.parent))

import tides  # noqa: E402


def test_each_day_is_fifty_minutes_later():
    times = tides.high_waters("2025-03-02 09:00", 3)
    assert [t.strftime("%H:%M") for t in times] == ["09:00", "09:50", "10:40"]


def test_the_command_prints_a_line_for_each_day():
    result = CliRunner().invoke(tides.main, ["2025-03-02 09:00", "--days", "2"])
    assert result.exit_code == 0
    assert result.output == "Sun 09:00\nMon 09:50\n"


def test_it_reads_the_first_high_water(monkeypatch):
    class Answer:
        def raise_for_status(self):
            pass

        def json(self):
            return {"high_water": "2025-03-02 09:00"}

    monkeypatch.setattr(tides.requests, "get", lambda url, timeout: Answer())
    assert tides.fetch_first("https://example.com") == "2025-03-02 09:00"
