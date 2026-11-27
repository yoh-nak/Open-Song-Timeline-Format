"""Authored example; no execution claimed. Uses the local source without installation."""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sdk" / "python" / "src"))
from ostf_sdk import ByteSequence, SDK_VERSION

source = bytearray(b"abc")
snapshot = ByteSequence.capture(source, max_byte_length=1024)
source[0] = 120
print(json.dumps({
    "sdkVersion": SDK_VERSION,
    "purpose": "Original byte identity; no OSTF parsing or music processing",
    "identity": snapshot.identify().as_dict(),
    "retainedText": snapshot.copy_bytes().decode("utf-8"),
}, indent=2))
