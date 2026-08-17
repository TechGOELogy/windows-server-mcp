import psutil
from fastmcp import FastMCP

from tools.common import tool_response


def register(mcp: FastMCP):

    @mcp.tool
    def cpu_info(interval_seconds: float = 1.0):
        """Return CPU core count, utilization, frequency, stats, and times."""

        interval_seconds = max(0.0, min(interval_seconds, 5.0))
        usage_percent = psutil.cpu_percent(interval=interval_seconds)
        per_core_usage = psutil.cpu_percent(interval=None, percpu=True)
        frequency = psutil.cpu_freq()

        return tool_response(
            {
                "physical_cores": psutil.cpu_count(logical=False),
                "logical_cores": psutil.cpu_count(logical=True),
                "usage_percent": usage_percent,
                "per_core_usage": per_core_usage,
                "frequency": frequency._asdict() if frequency else None,
                "load_avg": getattr(psutil, "getloadavg", lambda: None)(),
                "stats": psutil.cpu_stats()._asdict(),
                "times": psutil.cpu_times()._asdict(),
            },
            meta={
                "tool": "cpu_info",
                "sample_interval_seconds": interval_seconds,
            },
        )
