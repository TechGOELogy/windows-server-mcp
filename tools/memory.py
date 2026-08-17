import psutil
from fastmcp import FastMCP

from tools.common import tool_response


def _memory_values(values: dict) -> dict:
    result = {}

    for key, value in values.items():
        if key in {"total", "available", "used", "free", "active", "inactive", "buffers", "cached", "shared", "slab", "wired", "sin", "sout"}:
            result[f"{key}_bytes"] = value
        else:
            result[key] = value

    return result


def register(mcp: FastMCP):

    @mcp.tool
    def memory_info():
        """Return virtual memory and swap usage details with raw byte values."""

        virtual_memory = _memory_values(psutil.virtual_memory()._asdict())
        swap_memory = _memory_values(psutil.swap_memory()._asdict())

        return tool_response(
            {
                "virtual_memory": virtual_memory,
                "swap_memory": swap_memory,
            },
            meta={
                "tool": "memory_info",
                "unit": "bytes",
            },
        )
