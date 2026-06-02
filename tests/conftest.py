"""Auto-mock for cases 1 and 2 so the reproduction is self-contained.

CACM rule: "Reviewers must be able to easily inspect and run all relevant
code to confirm it works as advertised." Running the verify-claim target
must not require a backend service.

Case 1 mock returns a stable 200 for repeated GET /healthz (pure read).
Case 2 mock returns 201 on first POST and 409 on subsequent POSTs
(modelling the unique-constraint violation a real database would raise
on second replay of the same captured request). State persists in a
file so the second pytest invocation sees the first call's effect.
Case 3 has its own mock injected by scripts/inject_case3_mock.py because
its URL is the payment-vendor host.
"""

from __future__ import annotations

import os
import pathlib
import pytest
import responses


BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080")
_STATE_FILE = pathlib.Path(__file__).parent / ".case2_state"


def _case2_already_created() -> bool:
    return _STATE_FILE.exists()


def _case2_mark_created() -> None:
    _STATE_FILE.write_text("created", encoding="utf-8")


def _case2_post_callback(request):
    if _case2_already_created():
        return (409, {}, '{"error": "user with id=42 already exists"}')
    _case2_mark_created()
    return (201, {}, '{"id": 42, "email": "reproduction@example.com"}')


@pytest.fixture(autouse=True)
def _auto_mock_backend(request):
    test_path = str(request.node.fspath)
    if "test_case3" in test_path:
        yield None
        return
    with responses.RequestsMock(assert_all_requests_are_fired=False) as mock:
        mock.get(
            f"{BASE_URL}/healthz",
            body="ok",
            status=200,
        )
        mock.add_callback(
            responses.POST,
            f"{BASE_URL}/users",
            callback=_case2_post_callback,
        )
        yield mock
