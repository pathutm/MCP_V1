# call_tool dispatcher
import importlib
from app.mcp.registry import TOOLS
from app.mcp.permissions import enforce_permission
from app.audit.logger import log_execution
from app.mcp.errors import MCPError


async def execute_tool(tool_name: str, input: dict, requested_permission: str | None = None):
    """Validate payload, enforce permissions, dispatch to the tool handler."""
    if tool_name not in TOOLS:
        raise MCPError("not_found", f"Unknown tool '{tool_name}'")

    tool = TOOLS[tool_name]
    model = tool["input_model"]

    try:
        validated = model(**input).dict()
    except Exception as exc:  # noqa: BLE001 - return validation error to caller
        raise MCPError("bad_request", f"Invalid input: {exc}") from exc

    permission_to_check = requested_permission or tool["permissions"][0]
    enforce_permission(tool["permissions"], permission_to_check)

    module = importlib.import_module(tool["handler"])
    result = await module.run(validated)

    log_execution(tool_name, validated, "success")
    return result
