# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```bash
pip install -e .
```

## Running the server

```bash
# stdio transport (default, for MCP clients)
python server.py

# interactive dev mode with MCP Inspector
mcp dev server.py

# install into Claude Desktop
mcp install server.py
```

## Architecture

This is a single-file MCP server (`server.py`) built with `FastMCP` from the `mcp` package.

**Key concepts:**
- `@mcp.tool()` — exposes a Python function as a callable tool to MCP clients
- `@mcp.resource("uri://...")` — exposes read-only data to MCP clients via a URI
- `mcp.run()` — starts the server over stdio (the standard MCP transport)

The entry point is the `mcp` instance of `FastMCP("template-search")`. All tools and resources are registered on it via decorators.

## Adding tools and resources

```python
@mcp.tool()
def my_tool(param: str) -> str:
    """Docstring becomes the tool description shown to the client."""
    return "result"

@mcp.resource("templates://my-resource")
def my_resource() -> str:
    """Docstring becomes the resource description."""
    return "data"
```

## Keeping README.md up to date

After any change that affects the MCP interface — adding/removing/renaming a tool or resource, changing a parameter, modifying the `TEMPLATE_DIR` behaviour, or updating connection/configuration steps — update `README.md` accordingly. The README is the user-facing contract for this server and must stay in sync with the actual behaviour of `server.py`.

## Connecting to Claude Code

Add to your MCP config (e.g. `.claude/settings.json`):

```json
{
  "mcpServers": {
    "template-search": {
      "command": "python",
      "args": ["path/to/server.py"]
    }
  }
}
```
