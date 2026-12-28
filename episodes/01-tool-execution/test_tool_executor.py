import unittest

from device_tools import get_device_reading, list_temperature_alerts
from tool_executor import execute_tool


class ToolExecutorTests(unittest.TestCase):
    def test_reading(self):
        response = execute_tool({
            "tool": "get_device_reading",
            "arguments": {"device_id": "PUMP-02"},
        })
        self.assertEqual(response["status"], "success")
        self.assertEqual(response["result"]["temperature_c"], 81)
        self.assertEqual(response["result"]["device_id"], "PUMP-02")

    def test_alerts(self):
        response = execute_tool({"tool": "list_temperature_alerts", "arguments": {}})
        self.assertEqual(response["status"], "success")
        self.assertEqual([r["device_id"] for r in response["result"]], ["PUMP-02"])

    def test_unknown_tool(self):
        response = execute_tool({
            "tool": "restart_device", "arguments": {"device_id": "PUMP-02"},
        })
        self.assertEqual(response, {"status": "error", "error": "Unknown tool"})

    def test_wrong_type(self):
        response = execute_tool({"tool": "get_device_reading", "arguments": {"device_id": 2}})
        self.assertEqual(response["status"], "error")

    def test_missing_argument(self):
        self.assertEqual(execute_tool({"tool": "get_device_reading", "arguments": {}})["status"], "error")

    def test_extra_argument(self):
        response = execute_tool({"tool": "get_device_reading", "arguments": {"device_id": "PUMP-02", "write": True}})
        self.assertEqual(response["status"], "error")

    def test_unknown_device(self):
        response = execute_tool({"tool": "get_device_reading", "arguments": {"device_id": "PUMP-99"}})
        self.assertEqual(response["status"], "error")

    def test_malformed_request(self):
        for request in (None, [], {"tool": "get_device_reading"}, {"tool": [], "arguments": {}}, {"tool": "list_temperature_alerts", "arguments": []}):
            with self.subTest(request=request):
                self.assertEqual(execute_tool(request)["status"], "error")

    def test_reading_cannot_mutate_sample(self):
        reading = get_device_reading("PUMP-02")
        reading["temperature_c"] = 0
        self.assertEqual(get_device_reading("PUMP-02")["temperature_c"], 81)

    def test_alerts_are_repeatable(self):
        self.assertEqual(list_temperature_alerts(), list_temperature_alerts())


if __name__ == "__main__":
    unittest.main()
