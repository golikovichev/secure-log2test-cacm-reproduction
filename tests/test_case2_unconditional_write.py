"""Auto-generated regression suite. Do not edit by hand.

Sensitive header values were replaced with the marker '***REDACTED***'
during generation. Before running these tests against a real environment,
provide real credentials via environment variables or a fixture and
override the redacted entries in `headers={...}` below.
"""

import requests


BASE_URL = ""


def test_post_http_localhost_8080_users_1():
    response = requests.request(
        method="POST",
        url=BASE_URL + "http://localhost:8080/users",
        headers={"Content-Type": "application/json"},
        data='{"id": 42, "email": "reproduction@example.com"}',
        timeout=10,
    )
    assert response.status_code == 201
