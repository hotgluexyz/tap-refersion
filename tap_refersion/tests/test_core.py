"""Tests standard tap features using the built-in SDK tests library."""

import datetime

from hotglue_singer_sdk.testing import get_standard_tap_tests

from tap_refersion.tap import TapRefersion

SAMPLE_CONFIG = {
    "access_token": "test_access_token",
    "start_date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
}


def test_standard_tap_tests():
    """Run standard tap tests from the SDK."""
    tests = get_standard_tap_tests(TapRefersion, config=SAMPLE_CONFIG)
    for test in tests:
        test()
