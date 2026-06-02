"""Inject `responses` library mock for case 3 generated test.

secure-log2test refuses to translate externally-observable side-effect
requests without explicit operator marking. The generator emits a comment
naming the required scaffolding. This script appends the mock annotation
so the test belongs in CI without touching the real vendor.
"""

from __future__ import annotations

from pathlib import Path


MOCK_FIXTURE = """
import os
import pytest as _pytest
import responses

VENDOR_BASE_URL = os.environ.get(
    "VENDOR_BASE_URL", "https://api.example-payments.test"
)


@_pytest.fixture(autouse=True)
def _mock_vendor():
    with responses.RequestsMock() as mock:
        mock.post(
            f"{VENDOR_BASE_URL}/charges",
            json={"id": "ch_mock", "amount": 1000, "currency": "USD"},
            status=200,
        )
        yield mock
"""


def inject(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    if "_mock_vendor" in text:
        return
    lines = text.splitlines()
    last_import = 0
    for i, line in enumerate(lines):
        if line.startswith(("def ", "class ")):
            break
        if line.startswith(("import ", "from ")):
            last_import = i
    head = "\n".join(lines[: last_import + 1])
    tail = "\n".join(lines[last_import + 1 :])
    path.write_text(head + "\n" + MOCK_FIXTURE + "\n" + tail, encoding="utf-8")


if __name__ == "__main__":
    inject(Path("tests/test_case3_external_side_effect.py"))
