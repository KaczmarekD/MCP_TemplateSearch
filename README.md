# MCP Template Search

A [Model Context Protocol (MCP)](https://modelcontextprotocol.io) server for searching and listing templates, usable in any MCP-compatible client (Claude Desktop, Claude Code, etc.).

## Requirements

- Python 3.10+
- `mcp[cli]` package

## Installation

```bash
pip install -e .
```

## Usage

### Run the server

```bash
# stdio transport (default, for MCP clients)
python server.py

# interactive dev mode with MCP Inspector
mcp dev server.py
```

### Connect to Claude Code

Add to `.claude/settings.json`:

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

### Connect to Claude Desktop

```bash
mcp install server.py
```

Or manually add to `claude_desktop_config.json`:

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

## Configuration

| Environment Variable | Default | Description |
|---|---|---|
| `TEMPLATE_DIR` | `./templates/` | Root directory the server searches for template files |

Supported file extensions: `.md`, `.txt`, `.html`, `.jinja`, `.j2`, `.yaml`, `.yml`, `.json`, `.toml`

## Available Tools & Resources

| Name | Type | Description |
|------|------|-------------|
| `search_templates` | Tool | Search by filename or content (case-insensitive) |
| `get_template` | Tool | Read the full content of a template file |
| `templates://list` | Resource | List all template files under `TEMPLATE_DIR` |

## Project Structure

```
server.py          # MCP server — all tools and resources
templates/         # Place your template files here
pyproject.toml     # Project metadata and dependencies
```
