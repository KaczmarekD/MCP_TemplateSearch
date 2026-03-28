import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("template-search")

# Root directory where templates are stored.
# Override with the TEMPLATE_DIR environment variable.
TEMPLATE_DIR = Path(os.environ.get("TEMPLATE_DIR", Path(__file__).parent / "templates"))

# File extensions considered as templates.
TEMPLATE_EXTENSIONS = {".md", ".txt", ".html", ".jinja", ".j2", ".yaml", ".yml", ".json", ".toml"}


def _iter_templates() -> list[Path]:
    """Return all template files under TEMPLATE_DIR."""
    if not TEMPLATE_DIR.exists():
        return []
    return [
        p for p in TEMPLATE_DIR.rglob("*")
        if p.is_file() and p.suffix.lower() in TEMPLATE_EXTENSIONS
    ]


@mcp.tool()
def search_templates(query: str) -> str:
    """Search for template files whose name or content contains the query string.

    Args:
        query: Case-insensitive search term.

    Returns:
        A newline-separated list of matching file paths relative to TEMPLATE_DIR,
        or a message if nothing was found.
    """
    query_lower = query.lower()
    matches: list[str] = []

    for path in _iter_templates():
        # Match on filename
        if query_lower in path.name.lower():
            matches.append(str(path.relative_to(TEMPLATE_DIR)))
            continue
        # Match on file content
        try:
            if query_lower in path.read_text(encoding="utf-8", errors="ignore").lower():
                matches.append(str(path.relative_to(TEMPLATE_DIR)))
        except OSError:
            pass

    if not matches:
        return f"No templates found matching '{query}'."

    return "\n".join(sorted(matches))


@mcp.tool()
def get_template(path: str) -> str:
    """Read and return the full content of a template file.

    Args:
        path: Path relative to TEMPLATE_DIR (as returned by search_templates).

    Returns:
        The file content as a string.
    """
    full_path = (TEMPLATE_DIR / path).resolve()

    # Prevent directory traversal outside TEMPLATE_DIR
    if not str(full_path).startswith(str(TEMPLATE_DIR.resolve())):
        return "Error: path is outside the template directory."

    if not full_path.exists():
        return f"Error: '{path}' not found."

    try:
        return full_path.read_text(encoding="utf-8")
    except OSError as e:
        return f"Error reading file: {e}"


@mcp.resource("templates://list")
def list_templates() -> str:
    """List all available template files relative to TEMPLATE_DIR."""
    paths = sorted(str(p.relative_to(TEMPLATE_DIR)) for p in _iter_templates())
    if not paths:
        return f"No templates found in {TEMPLATE_DIR}."
    return "\n".join(paths)


if __name__ == "__main__":
    transport = os.environ.get("MCP_TRANSPORT", "stdio")
    mcp.run(transport=transport)  # set MCP_TRANSPORT=sse for HTTP deployments
