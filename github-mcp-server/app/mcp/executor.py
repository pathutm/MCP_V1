# call_tool dispatcher
import importlib
from app.mcp.registry import TOOLS
from app.mcp.permissions import enforce_permission
from app.audit.logger import log_execution

async def execute_tool(tool_name: str, input: dict):
    if tool_name not in TOOLS:
        raise ValueError("Unknown tool")

    tool = TOOLS[tool_name]

    model = tool["input_model"]
    validated = model(**input).dict()

    enforce_permission(tool["permissions"], tool["permissions"][0])

    module = importlib.import_module(tool["handler"])
    result = await module.run(validated)

    log_execution(tool_name, validated, "success")

    return result
