"""Test the draft framing and static-to-live startup checks with an independent Tool."""

import asyncio
from pathlib import Path
import platform
import sys
from tempfile import TemporaryDirectory
import unittest

from draft_stdio import FRAME_LIMIT, encode_frame, initialize_tool, read_frame
from scan_discovery_layout import STDIO_TRANSPORT, scan_roots
from select_discovered_tool import select_tool
from test_scan_discovery_layout import VELOCITY, entry
from test_select_discovered_tool import FEATURES, HOST, install, reference


FIXTURE = Path(__file__).with_name("tool-framed-initialize.py")
TARGET_PLATFORM = {"win32": "windows", "darwin": "macos", "linux": "linux"}[sys.platform]
TARGET_ARCH = {"amd64": "x86_64", "aarch64": "arm64"}.get(platform.machine().lower(), platform.machine().lower())
TARGET = TARGET_PLATFORM, TARGET_ARCH, STDIO_TRANSPORT


class DraftStdioTests(unittest.IsolatedAsyncioTestCase):
    async def test_fragmented_child_initialization(self):
        result = await self.initialize_fixture("ok")
        self.assertEqual(result["capabilities"]["revisions"], (1,))
        self.assertEqual(result["settingsSchemas"], ["velocity-style/1"])

    async def test_child_identity_capabilities_and_settings_must_match(self):
        for mode, message in (
            ("wrong-id", "response ID"), ("wrong-tool", "runtime tool identity"),
            ("wrong-package", "runtime tool identity"), ("wrong-transport", "transport version mismatch"),
            ("expanded-capabilities", "runtime capabilities exceed"),
            ("withdrawn-operation", "do not satisfy the saved reference"),
            ("unknown-settings-schema", "runtime settings schemas exceed"),
            ("missing-settings-schema", "do not satisfy the saved reference"),
            ("rejected", "initialization rejected"),
        ):
            with self.subTest(mode=mode):
                await self.initialize_fixture(mode, message=message)

    async def test_initialization_timeout(self):
        await self.initialize_fixture("stall", timeout=0.1)

    async def test_invalid_frames_are_rejected(self):
        for payload, message in (
            (b"\x00\x00", "incomplete frame"),
            ((0).to_bytes(4, "big"), "frame size out of bounds"),
            ((FRAME_LIMIT + 1).to_bytes(4, "big"), "frame size out of bounds"),
            ((3).to_bytes(4, "big") + b"{", "incomplete frame"),
            ((1).to_bytes(4, "big") + b"\xff", "utf-8"),
            ((2).to_bytes(4, "big") + b"[]", "JSON object"),
            ((13).to_bytes(4, "big") + b'{"a":1,"a":2}', "duplicate JSON key"),
        ):
            with self.subTest(payload=payload):
                stream = asyncio.StreamReader()
                stream.feed_data(payload)
                stream.feed_eof()
                with self.assertRaisesRegex(ValueError, message):
                    await read_frame(stream)
        with self.assertRaisesRegex(ValueError, "frame size out of bounds"):
            encode_frame({"value": "x" * FRAME_LIMIT})

    async def initialize_fixture(self, mode, *, message=None, timeout=None):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            manifest = install(root, "1.2.0", schemas=["velocity-style/1", "velocity-style/legacy"],
                               offered={"revisions": [1, 2], "operations": [VELOCITY]},
                               target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
            saved = reference()
            selection = select_tool(scan_roots([root], target=TARGET)["candidates"], saved, HOST, FEATURES)
            candidate = selection["candidate"]
            executable = manifest.parent / candidate["entryPoint"]
            executable.write_bytes(FIXTURE.read_bytes())
            child = await asyncio.create_subprocess_exec(
                sys.executable, str(executable), mode, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            )
            try:
                args = child.stdout, child.stdin, candidate, saved, HOST, FEATURES
                if timeout is not None:
                    with self.assertRaises(TimeoutError):
                        await initialize_tool(*args, timeout=timeout)
                    return None
                if message:
                    with self.assertRaisesRegex(ValueError, message):
                        await initialize_tool(*args)
                    result = None
                else:
                    result = await initialize_tool(*args)
                child.stdin.close()
                self.assertEqual(await asyncio.wait_for(child.wait(), timeout=2), 0)
                return result
            finally:
                if child.returncode is None:
                    child.kill()
                    await child.wait()


if __name__ == "__main__":
    unittest.main()
