import platform
import sys

from fastmcp import FastMCP

from tools.common import tool_response


def register(mcp: FastMCP):

    @mcp.tool
    def hello_world():
        """Return a normalized compatibility connectivity response."""

        return tool_response(
            {
                "message": "Hello World From Windows Server 2025",
            },
            meta={
                "tool": "hello_world",
                "source": "python",
            },
        )

    @mcp.tool
    def health_check():
        """Return server health, runtime, and platform information."""

        return tool_response(
            {
                "status": "ok",
                "server": "Windows Server MCP",
                "python_version": sys.version,
                "platform": platform.platform(),
                "system": platform.system(),
                "release": platform.release(),
                "machine": platform.machine(),
            },
            meta={
                "tool": "health_check",
                "source": "python",
            },
        )
