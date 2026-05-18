from __future__ import annotations

import importlib

from mobile_signing_lab.toy_signer import build_demo_headers


DEMO_URL = "https://example.invalid/api/demo?aid=123456&mode=test"
FIXED_TS = 1712345678


def test_fixed_timestamp_produces_deterministic_output() -> None:
    first = build_demo_headers(DEMO_URL, body='{"hello":"world"}', timestamp=FIXED_TS)
    second = build_demo_headers(DEMO_URL, body='{"hello":"world"}', timestamp=FIXED_TS)

    assert first == second


def test_all_expected_demo_headers_exist() -> None:
    headers = build_demo_headers(DEMO_URL, body="", timestamp=FIXED_TS)

    assert set(headers) == {
        "X-Demo-Argus",
        "X-Demo-Gorgon",
        "X-Demo-Khronos",
        "X-Demo-Ladon",
        "X-Demo-Stub",
    }


def test_changing_body_changes_stub() -> None:
    first = build_demo_headers(DEMO_URL, body='{"hello":"world"}', timestamp=FIXED_TS)
    second = build_demo_headers(DEMO_URL, body='{"hello":"lab"}', timestamp=FIXED_TS)

    assert first["X-Demo-Stub"] != second["X-Demo-Stub"]


def test_changing_timestamp_changes_khronos() -> None:
    first = build_demo_headers(DEMO_URL, timestamp=FIXED_TS)
    second = build_demo_headers(DEMO_URL, timestamp=FIXED_TS + 1)

    assert first["X-Demo-Khronos"] == str(FIXED_TS)
    assert second["X-Demo-Khronos"] == str(FIXED_TS + 1)


def test_cli_module_imports_cleanly() -> None:
    module = importlib.import_module("mobile_signing_lab.demo")

    assert hasattr(module, "main")
