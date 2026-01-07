# read/write scope checks
from app.mcp.errors import MCPError


def enforce_permission(tool_permissions: list[str], requested: str):
    if requested not in tool_permissions:
        raise MCPError("forbidden", f"Permission '{requested}' not allowed for this tool")
