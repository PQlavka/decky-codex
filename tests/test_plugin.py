"""Offline behavior checks. No Steam client, credentials or hardware required."""
import asyncio
import json
import os
import sys
import types
import unittest
from unittest.mock import AsyncMock, patch

sys.modules["decky"] = types.SimpleNamespace(DECKY_PLUGIN_DIR=".", emit=AsyncMock())
import main


class PluginTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.plugin = main.Plugin()
        self.plugin.state = {"step": "login", "deviceCode": "example"}
        self.proc = types.SimpleNamespace(stdout=asyncio.StreamReader())

    async def test_login_waits_for_stored_credentials(self):
        msg = {"method": "account/login/completed",
               "params": {"loginId": "test", "success": True}}
        self.proc.stdout.feed_data(json.dumps(msg).encode() + b"\n")
        self.plugin._login_status = AsyncMock(side_effect=["", "ChatGPT"])
        with patch("main.asyncio.sleep", new=AsyncMock()):
            result = await self.plugin._wait_login(self.proc, "test")
        self.assertEqual(result, "ChatGPT")
        self.assertNotIn("deviceCode", self.plugin.state)

    async def test_login_without_event(self):
        self.plugin._login_status = AsyncMock(return_value="ChatGPT")
        result = await asyncio.wait_for(self.plugin._wait_login(self.proc, "test"), 5)
        self.assertEqual(result, "ChatGPT")

    async def test_rear_buttons_trigger_once_per_hold(self):
        p = self.plugin
        p.fd, write = os.pipe()
        self.addCleanup(os.close, write)
        self.addCleanup(os.close, p.fd)
        p.since, p.fired = None, False
        report = bytearray(64)
        report[:3] = bytes([1, 0, 9])
        main.decky.emit.reset_mock()
        for buttons in [2, 4, 6, 6, 6, 0, 6, 6]:
            report[13] = buttons
            os.write(write, report)
            p._read_pad()
            if p.since is not None:
                p.since -= 3
        await asyncio.sleep(0)
        self.assertEqual(main.decky.emit.await_count, 2)

    def test_history(self):
        self.assertFalse(main.visible_chat(dict(source="cli", originator="codex-tui")))
        self.assertFalse(main.visible_chat(dict(source="subAgent", originator="codex")))
        self.assertTrue(main.visible_chat(dict(source="vscode", originator="decky_codex")))
        self.assertTrue(main.visible_chat(dict(source="vscode", originator="codex_chatgpt_ios_remote")))
        self.assertTrue(main.visible_chat(dict(source="exec", originator="codex_exec")))

    def test_active_turn(self):
        self.assertTrue(main.active_turn({"status": {"type": "active"}}))
        self.assertTrue(main.active_turn({"turns": [{"status": "inProgress"}]}))
        self.assertFalse(main.active_turn({"turns": [{"status": "completed"}]}))
