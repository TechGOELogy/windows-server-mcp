import psutil
from fastmcp import FastMCP

from tools.common import tool_response


def register(mcp: FastMCP):

    @mcp.tool
    def services(
        status: str | None = None,
        start_type: str | None = None,
        name_contains: str | None = None,
        include_details: bool = False,
        limit: int | None = None,
    ):
        """Return Windows services with optional status, startup type, and name filters."""

        result = []
        errors = []
        normalized_status = status.lower() if status else None
        normalized_start_type = start_type.lower() if start_type else None
        normalized_name_contains = name_contains.lower() if name_contains else None
        max_items = max(0, limit) if limit is not None else None

        for svc in psutil.win_service_iter():
            try:
                info = svc.as_dict()

                if normalized_status and info["status"].lower() != normalized_status:
                    continue

                if normalized_start_type and info["start_type"].lower() != normalized_start_type:
                    continue

                service_name = info["name"]
                display_name = info["display_name"]
                if (
                    normalized_name_contains
                    and normalized_name_contains not in service_name.lower()
                    and normalized_name_contains not in display_name.lower()
                ):
                    continue

                service_info = {
                    "name": info["name"],
                    "display_name": info["display_name"],
                    "status": info["status"],          # running, stopped
                    "start_type": info["start_type"],  # automatic, manual
                }

                if include_details:
                    service_info.update({
                        "username": info["username"],
                        "binpath": info["binpath"],
                    })

                result.append(service_info)

                if max_items is not None and len(result) >= max_items:
                    break
            except (KeyError, psutil.Error, OSError) as exc:
                errors.append({
                    "service": getattr(svc, "name", lambda: "unknown")(),
                    "error": str(exc),
                })

        return tool_response(
            {
                "services": result,
                "count": len(result),
            },
            errors=errors,
            meta={
                "tool": "services",
                "filters": {
                    "status": status,
                    "start_type": start_type,
                    "name_contains": name_contains,
                    "include_details": include_details,
                    "limit": limit,
                },
            },
        )

    @mcp.tool
    def service(name: str):
        """Return detailed information for a specific Windows service by service name."""

        try:
            return tool_response(
                {
                    "found": True,
                    "service": psutil.win_service_get(name).as_dict(),
                },
                meta={"tool": "service"},
            )
        except psutil.NoSuchProcess:
            return tool_response(
                {
                    "found": False,
                    "service": None,
                },
                errors=[{"error": f"Service '{name}' not found"}],
                meta={"tool": "service"},
            )
        except (psutil.Error, OSError) as exc:
            return tool_response(
                {
                    "found": False,
                    "service": None,
                },
                errors=[{
                    "error": f"Unable to inspect service '{name}'",
                    "details": str(exc),
                }],
                meta={"tool": "service"},
            )
