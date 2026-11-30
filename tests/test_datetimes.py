import datetime
import os
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from yapper.main import Embed, _iso  # noqa: E402

UTC = datetime.timezone.utc


class IsoTests(unittest.TestCase):
    def test_every_form_comes_out_as_utc(self):
        self.assertEqual(_iso(0), "1970-01-01T00:00:00Z")
        self.assertEqual(_iso(datetime.datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC)), "2026-01-02T03:04:05Z")
        east = datetime.timezone(datetime.timedelta(hours=5))
        self.assertEqual(_iso(datetime.datetime(2026, 1, 2, 8, 0, tzinfo=east)), "2026-01-02T03:00:00Z")
        self.assertEqual(_iso("2026-01-02T03:00:00Z"), "2026-01-02T03:00:00Z")

    def test_naive_datetime_is_local_time(self):
        os.environ["TZ"] = "America/New_York"
        time.tzset()
        self.assertEqual(_iso(datetime.datetime(2026, 1, 2, 8, 0)), "2026-01-02T13:00:00Z")

    def test_plain_date_is_midnight(self):
        os.environ["TZ"] = "UTC"
        time.tzset()
        self.assertEqual(_iso(datetime.date(2026, 1, 2)), "2026-01-02T00:00:00Z")

    def test_embed_timestamp_uses_it(self):
        self.assertEqual(Embed().timestamp(0).data["timestamp"], "1970-01-01T00:00:00Z")
        self.assertTrue(Embed().timestamp().data["timestamp"].endswith("Z"))
        self.assertEqual(Embed().timestamp(datetime.datetime(2026, 1, 2, tzinfo=UTC)).data["timestamp"], "2026-01-02T00:00:00Z")


if __name__ == "__main__":
    unittest.main()
