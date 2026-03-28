"""
Example: OpenAI Agent using the MCP Template Search server.

Requirements:
    pip install openai-agents

Run the MCP server first (locally or on AWS):
    MCP_TRANSPORT=sse python server.py   ->  http://localhost:8000/sse
"""

import asyncio
import os

from agents import Agent, Runner
from agents.mcp import MCPServerSse

MCP_SERVER_URL = os.environ.get("MCP_SERVER_URL", "http://localhost:8000/sse")


async def main():
    async with MCPServerSse(url=MCP_SERVER_URL) as mcp_server:
        agent = Agent(
            name="Template Assistant",
            instructions=(
                "You help users find and use project templates. "
                "Use search_templates to find relevant templates and "
                "get_template to read their contents."
            ),
            mcp_servers=[mcp_server],
        )

        result = await Runner.run(
            agent,
            input="Find me a Docker Compose template and show me its contents.",
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
