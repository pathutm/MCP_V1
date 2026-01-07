# GitHub REST wrapper
import httpx
from app.config import GITHUB_API_BASE
from app.github.auth import get_auth_headers
from app.mcp.errors import MCPError


def _map_status_to_error(status_code: int, body: str) -> MCPError:
    if status_code in (401, 403):
        return MCPError("unauthorized", "GitHub authorization failed or token lacks scope")
    if status_code == 404:
        return MCPError("not_found", "Requested GitHub resource not found")
    if status_code == 429:
        return MCPError("rate_limited", "GitHub rate limit exceeded")
    return MCPError("bad_request", f"GitHub API error ({status_code}): {body}")


async def github_request(method: str, path: str, json=None):
    url = f"{GITHUB_API_BASE}{path}"
    headers = get_auth_headers()

    async with httpx.AsyncClient() as client:
        response = await client.request(method, url, headers=headers, json=json)

    if response.status_code >= 400:
        raise _map_status_to_error(response.status_code, response.text)

    return response.json()
