import unittest

from fastmcp import Client

from main import mcp


class WindowsServerMCPSmokeTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.client_context = Client(mcp)
        self.client = await self.client_context.__aenter__()

    async def asyncTearDown(self):
        await self.client_context.__aexit__(None, None, None)

    async def test_expected_tools_are_registered(self):
        tools = await self.client.list_tools()
        tool_names = {tool.name for tool in tools}

        self.assertGreaterEqual(
            tool_names,
            {
                "hello_world",
                "health_check",
                "cpu_info",
                "memory_info",
                "storage_info",
                "services",
                "service",
            },
        )

    async def test_core_info_tools_return_expected_shapes(self):
        hello = await self.client.call_tool("hello_world", {})
        health = await self.client.call_tool("health_check", {})
        cpu = await self.client.call_tool("cpu_info", {})
        memory = await self.client.call_tool("memory_info", {})
        storage = await self.client.call_tool("storage_info", {})
        services = await self.client.call_tool("services", {"limit": 1})

        self.assertIn("Hello World", hello.data["data"]["message"])
        self.assertIn("timestamp", hello.data["meta"])
        self.assertIsInstance(cpu.data, dict)
        self.assertEqual(health.data["data"]["status"], "ok")
        self.assertIn("timestamp", health.data["meta"])
        self.assertIn("usage_percent", cpu.data["data"])
        self.assertIn("timestamp", cpu.data["meta"])
        self.assertIsInstance(memory.data, dict)
        self.assertIn("virtual_memory", memory.data["data"])
        self.assertIn("total_bytes", memory.data["data"]["virtual_memory"])
        self.assertIsInstance(storage.data, dict)
        self.assertIn("partitions", storage.data["data"])
        if storage.data["data"]["partitions"]:
            self.assertIn("total_bytes", storage.data["data"]["partitions"][0])
        self.assertIsInstance(services.data["data"]["services"], list)

    async def test_service_lookup_not_found_uses_consistent_error_shape(self):
        result = await self.client.call_tool(
            "service",
            {"name": "__windows_server_mcp_missing_service__"},
        )

        self.assertFalse(result.data["data"]["found"])
        self.assertGreaterEqual(len(result.data["errors"]), 1)


if __name__ == "__main__":
    unittest.main()
