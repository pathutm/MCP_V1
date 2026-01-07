# GitHub REST wrapper
import httpx
from app.config import GITHUB_API_BASE
from app.github.auth import get_auth_headers

async def github_request(method: str, path: str, json=None):
    url = f"{GITHUB_API_BASE}{path}"
    headers = get_auth_headers()

    async with httpx.AsyncClient() as client:
        response = await client.request(method, url, headers=headers, json=json)

    if response.status_code >= 400:
        raise RuntimeError(response.text)

    return response.json()
