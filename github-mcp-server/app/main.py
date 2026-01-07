 # FastAPI entry
from fastapi import FastAPI, HTTPException
from app.mcp.registry import TOOLS
from app.mcp.executor import execute_tool

app = FastAPI(title="GitHub MCP Server")

@app.get("/mcp/tools")
def list_tools():
    return [
        {
            "name": name,
            "description": meta["description"],
            "input_schema": meta["input_model"].schema(),
            "permissions": meta["permissions"],
        }
        for name, meta in TOOLS.items()
    ]

@app.post("/mcp/execute")
async def run_tool(payload: dict):
    try:
        return await execute_tool(payload["tool"], payload["input"])
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
