"""
HTTP Client — requests (sync)
Template placeholder reference:
  {{BASE_URL}}       — Base URL of the API, e.g. https://api.example.com/v1
  {{AUTH_TOKEN}}     — Bearer token, or empty string for public APIs
  {{RESOURCE_PATH}}  — Endpoint path, e.g. /users
  {{TIMEOUT}}        — Request timeout in seconds (default: 10)
"""

import requests


BASE_URL = "{{BASE_URL}}"
AUTH_TOKEN = "{{AUTH_TOKEN}}"
RESOURCE_PATH = "{{RESOURCE_PATH}}"
TIMEOUT = {{TIMEOUT}}


def build_headers() -> dict:
    headers = {"Content-Type": "application/json"}
    if AUTH_TOKEN:
        headers["Authorization"] = f"Bearer {AUTH_TOKEN}"
    return headers


def get(path: str = RESOURCE_PATH, params: dict | None = None) -> dict:
    """Send a GET request and return the parsed JSON response."""
    response = requests.get(
        url=f"{BASE_URL}{path}",
        headers=build_headers(),
        params=params,
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    return response.json()


def post(path: str = RESOURCE_PATH, payload: dict | None = None) -> dict:
    """Send a POST request and return the parsed JSON response."""
    response = requests.post(
        url=f"{BASE_URL}{path}",
        headers=build_headers(),
        json=payload,
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    result = get()
    print(result)
