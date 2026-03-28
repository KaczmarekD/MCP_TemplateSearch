"""
HTTP Client — httpx (async)
Template placeholder reference:
  {{BASE_URL}}        — Base URL of the API, e.g. https://api.example.com/v1
  {{AUTH_TOKEN}}      — Bearer token, or empty string for public APIs
  {{RESOURCE_PATHS}}  — Comma-separated endpoint paths to fetch concurrently
  {{TIMEOUT}}         — Request timeout in seconds (default: 10)
"""

import asyncio

import httpx


BASE_URL = "{{BASE_URL}}"
AUTH_TOKEN = "{{AUTH_TOKEN}}"
RESOURCE_PATHS = [path.strip() for path in "{{RESOURCE_PATHS}}".split(",")]
TIMEOUT = {{TIMEOUT}}


def build_headers() -> dict:
    headers = {"Content-Type": "application/json"}
    if AUTH_TOKEN:
        headers["Authorization"] = f"Bearer {AUTH_TOKEN}"
    return headers


async def get(client: httpx.AsyncClient, path: str) -> dict:
    """Send a single async GET request and return the parsed JSON response."""
    response = await client.get(url=f"{BASE_URL}{path}")
    response.raise_for_status()
    return response.json()


async def get_all(paths: list[str] = RESOURCE_PATHS) -> list[dict]:
    """Fetch all paths concurrently and return results in order."""
    async with httpx.AsyncClient(headers=build_headers(), timeout=TIMEOUT) as client:
        results = await asyncio.gather(*[get(client, path) for path in paths])
    return list(results)


async def post(path: str, payload: dict | None = None) -> dict:
    """Send an async POST request and return the parsed JSON response."""
    async with httpx.AsyncClient(headers=build_headers(), timeout=TIMEOUT) as client:
        response = await client.post(url=f"{BASE_URL}{path}", json=payload)
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    results = asyncio.run(get_all())
    for path, result in zip(RESOURCE_PATHS, results):
        print(f"{path}: {result}")
