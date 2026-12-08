import json
from pathlib import Path

import httpx2
from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import StaticTokenVerifier
from starlette.requests import Request
from starlette.responses import JSONResponse

from expl_mcp.config import config

auth = StaticTokenVerifier(
    tokens={
        config.MCP_API_KEY: {
            "client_id": "expl-mcp-client",
            "scopes": [],
        },
    },
)


aree_api_client = httpx2.AsyncClient(
    base_url=config.AREE_API_URL,
    auth=(config.AREE_API_USERNAME, config.AREE_API_PASSWORD),
)

spec_path = Path(__file__).with_name("openapi.json")
spec = json.loads(spec_path.read_text())

mcp = FastMCP.from_openapi(
    openapi_spec=spec,
    client=aree_api_client,
    name="EXPL",
    instructions="Provides an interface the EXPL unit's AREE API. Use subagents to interact with the tools. Use pagination whenever available to avoid large responses.",
    auth=auth,
)


@mcp.custom_route("/healthz", methods=["GET"])
async def healthz(request: Request) -> JSONResponse:
    return JSONResponse({"status": "OK"})


if __name__ == "__main__":
    mcp.run()


def main() -> None:
    mcp.run(transport="http", port=8000)
