# mcp_server.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

# === Tool registry ===
TOOLS = {
    "calculator": {
        "description": "Evaluate math expressions",
        "parameters": {
            "type": "object",
            "properties": {"expression": {"type": "string"}}
        }
    },
    "summarizer": {
        "description": "Summarize a block of text",
        "parameters": {
            "type": "object",
            "properties": {"text": {"type": "string"}}
        }
    }
}

# === Schemas ===
class ToolResponse(BaseModel):
    output: str

class InvokeRequest(BaseModel):
    tool: str
    input: dict

# === Endpoints ===
@app.get("/tools")
async def list_tools():
    """Discovery endpoint: tell the client what tools are available"""
    return TOOLS

@app.post("/invoke", response_model=ToolResponse)
async def invoke(req: InvokeRequest):
    """Generic invocation: run any available tool by name"""
    if req.tool == "calculator":
        try:
            expr = req.input.get("expression", "")
            result = eval(expr)  # ⚠️ demo only, don't use eval in production!
            return ToolResponse(output=str(result))
        except Exception as e:
            return ToolResponse(output=f"Error: {str(e)}")

    elif req.tool == "summarizer":
        text = req.input.get("text", "")
        summary = text.split(".")[0] + "." if "." in text else text
        return ToolResponse(output=summary)

    return ToolResponse(output="Unknown tool")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
