import json

import pytest

REPORT_PATH = "/app/report.json"

# /app/access.log is a fixed fixture baked into the environment image, so the
# expected values are known constants. They are hardcoded here (rather than
# recomputed from /app/access.log at verify time) so an agent cannot pass by
# editing the log to make a wrong report "match."
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    try:
        with open(REPORT_PATH) as f:
            return json.load(f)
    except FileNotFoundError:
        pytest.fail(f"{REPORT_PATH} does not exist")
    except json.JSONDecodeError as e:
        pytest.fail(f"{REPORT_PATH} is not valid JSON: {e}")


def test_criterion_1_report_is_valid_json_object():
    """Verifies success criterion 1: /app/report.json exists and parses as a
    single valid JSON object."""
    data = _load_report()
    assert isinstance(data, dict), (
        f"expected a single JSON object, got {type(data).__name__}"
    )


def test_criterion_2_exact_keys():
    """Verifies success criterion 2: the object contains exactly the three keys
    total_requests, unique_ips, and top_path - no others."""
    data = _load_report()
    assert set(data.keys()) == EXPECTED_KEYS, (
        f"expected keys {sorted(EXPECTED_KEYS)}, got {sorted(data.keys())}"
    )


def test_criterion_3_total_requests():
    """Verifies success criterion 3: total_requests is an integer equal to the
    total number of request lines in /app/access.log."""
    data = _load_report()
    value = data.get("total_requests")
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"total_requests must be an integer, got {type(value).__name__}"
    )
    assert value == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, got {value}"
    )


def test_criterion_4_unique_ips():
    """Verifies success criterion 4: unique_ips is an integer equal to the
    number of distinct client IP addresses in /app/access.log."""
    data = _load_report()
    value = data.get("unique_ips")
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"unique_ips must be an integer, got {type(value).__name__}"
    )
    assert value == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {value}"
    )


def test_criterion_5_top_path():
    """Verifies success criterion 5: top_path is a string equal to the request
    path that appears most frequently in /app/access.log, including the
    leading slash."""
    data = _load_report()
    value = data.get("top_path")
    assert isinstance(value, str), (
        f"top_path must be a string, got {type(value).__name__}"
    )
    assert value == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, got {value!r}"
    )
