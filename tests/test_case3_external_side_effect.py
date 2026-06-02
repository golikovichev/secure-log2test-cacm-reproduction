"""Auto-generated regression suite. Do not edit by hand.

Sensitive header values were replaced with the marker '***REDACTED***'
during generation. Before running these tests against a real environment,
provide real credentials via environment variables or a fixture and
override the redacted entries in `headers={...}` below.
"""

import requests

import os
import pytest as _pytest
import responses

VENDOR_BASE_URL = os.environ.get("VENDOR_BASE_URL", "https://api.example-payments.test")


@_pytest.fixture(autouse=True)
def _mock_vendor():
    with responses.RequestsMock() as mock:
        mock.post(
            f"{VENDOR_BASE_URL}/charges",
            json={"id": "ch_mock", "amount": 1000, "currency": "USD"},
            status=200,
        )
        yield mock


BASE_URL = ""


def test_post_https_api_example_payments_test_charges_1():
    response = requests.request(
        method="POST",
        url=BASE_URL + "https://api.example-payments.test/charges",
        headers={"Authorization": "***REDACTED***", "Content-Type": "application/json"},
        data='{"amount": 1000, "currency": "USD"}',
        timeout=10,
    )
    assert response.status_code == 200
