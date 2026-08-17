from fastmcp import FastMCP
from tools.hello_world import register
from tools.cpu import register as cpu_register
from tools.memory import register as memory_register
from tools.storage import register as storage_register
from tools.services import register as services_register

mcp = FastMCP("Windows Server MCP", version="1.0.0")

register(mcp)
cpu_register(mcp)
memory_register(mcp)
storage_register(mcp)
services_register(mcp)

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",   # or 127.0.0.1
        port=8080,
        path="/mcp"
    )
