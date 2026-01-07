import json
from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from app.mcp.registry import TOOLS
from app.mcp.executor import execute_tool
from app.mcp.errors import MCPError

app = FastAPI(title="GitHub MCP Server")


def _tool_descriptors():
    return [
        {
            "name": name,
            "description": meta["description"],
            "input_schema": meta["input_model"].schema(),
            "permissions": meta["permissions"],
        }
        for name, meta in TOOLS.items()
    ]


@app.get("/mcp/tools")
def list_tools():
    return _tool_descriptors()


@app.post("/mcp/execute")
async def run_tool(payload: dict):
    try:
        return await execute_tool(payload["tool"], payload["input"], payload.get("permission"))
    except MCPError as exc:
        raise HTTPException(status_code=400, detail={"code": exc.code, "message": exc.message})
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc))


async def _ws_send_error(ws: WebSocket, msg_id: str | None, code: str, message: str):
    await ws.send_json({"type": "error", "id": msg_id, "code": code, "message": message})


@app.websocket("/mcp/ws")
async def mcp_ws(ws: WebSocket):
    await ws.accept()
    await ws.send_json({"type": "ready", "tools": _tool_descriptors()})

    while True:
        try:
            message = await ws.receive_json()
        except WebSocketDisconnect:
            break
        except Exception as exc:  # noqa: BLE001
            await _ws_send_error(ws, None, "bad_request", f"Invalid message: {exc}")
            continue

        msg_type = message.get("type")
        msg_id = message.get("id")

        if msg_type == "list_tools":
            await ws.send_json({"type": "tool_list", "id": msg_id, "tools": _tool_descriptors()})
            continue

        if msg_type == "call_tool":
            tool_name = message.get("tool")
            arguments = message.get("arguments", {})
            requested_permission = message.get("permission")

            if not tool_name:
                await _ws_send_error(ws, msg_id, "bad_request", "Missing tool name")
                continue

            try:
                result = await execute_tool(tool_name, arguments, requested_permission)
                await ws.send_json({"type": "tool_result", "id": msg_id, "result": result})
            except MCPError as exc:
                await _ws_send_error(ws, msg_id, exc.code, exc.message)
            except Exception as exc:  # noqa: BLE001
                await _ws_send_error(ws, msg_id, "internal_error", str(exc))
            continue

        await _ws_send_error(ws, msg_id, "bad_request", f"Unsupported message type '{msg_type}'")
