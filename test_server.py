"""Asks the public server for its tools and a price. It never creates an order."""
import json
import re
import unittest
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADDRESS = "https://docs.tronergy.io/mcp"


def ask(method, params=None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode()
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "tron-energy-mcp-test"}
    with urllib.request.urlopen(urllib.request.Request(ADDRESS, body, headers), timeout=30) as response:
        text = response.read().decode()
    if not text.startswith("{"):
        text = "".join(line[5:] for line in text.splitlines() if line.startswith("data:"))
    return json.loads(text)["result"]


class PublicServer(unittest.TestCase):
    def test_every_page_list_exactly_the_tools_of_the_server(self):
        live = [tool["name"] for tool in ask("tools/list")["tools"]]
        for page in ("README.md", "README.zh-CN.md", "README.ru.md"):
            named = re.findall(r"^\| `(\w+)` \|", (HERE / page).read_text(encoding="utf-8"), re.M)
            self.assertEqual(sorted(named), sorted(live), page)

    def test_the_price_of_both_transfers(self):
        answer = ask("tools/call", {"name": "get_energy_price", "arguments": {}})["structuredContent"]
        prices = {price["energy"]: float(price["rentalTrx"]) for price in answer["prices"]}
        self.assertEqual(answer["currency"], "TRX")
        self.assertEqual(sorted(prices), [65000, 131000])
        self.assertGreater(prices[65000], 0)
        self.assertGreater(prices[131000], prices[65000])

    def test_the_registry_file_names_this_address_and_version(self):
        entry = json.loads((HERE / "server.json").read_text(encoding="utf-8"))
        client = {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "tron-energy-mcp-test", "version": "1"}}
        self.assertIn(ADDRESS, [remote["url"] for remote in entry["remotes"]])
        self.assertEqual(entry["version"], ask("initialize", client)["serverInfo"]["version"])


if __name__ == "__main__":
    unittest.main()
