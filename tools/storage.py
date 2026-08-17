import psutil
from fastmcp import FastMCP

from tools.common import tool_response


def register(mcp: FastMCP):

    @mcp.tool
    def storage_info(all_partitions: bool = False):
        """Return disk partitions, usage totals, and disk I/O counters."""

        partitions = []
        errors = []

        for p in psutil.disk_partitions(all=all_partitions):
            try:
                usage = psutil.disk_usage(p.mountpoint)

                partitions.append({
                    "device": p.device,
                    "mountpoint": p.mountpoint,
                    "filesystem": p.fstype,
                    "options": p.opts,
                    "total_bytes": usage.total,
                    "used_bytes": usage.used,
                    "free_bytes": usage.free,
                    "usage_percent": usage.percent,
                })
            except (PermissionError, OSError) as exc:
                errors.append({
                    "device": p.device,
                    "mountpoint": p.mountpoint,
                    "error": str(exc),
                })

        io = psutil.disk_io_counters()

        return tool_response(
            {
                "partitions": partitions,
                "io": io._asdict() if io else None,
            },
            errors=errors,
            meta={
                "tool": "storage_info",
                "unit": "bytes",
                "all_partitions": all_partitions,
            },
        )
