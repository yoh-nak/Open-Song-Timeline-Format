"""Run the two published Daybreak peer examples against isolated installed packages."""
import base64
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

node, npm_consumer, python_site = sys.argv[1:]
sys.path.insert(0, str(Path(python_site).resolve()))
from ostf_sdk import SdkError

workshop = Path(__file__).resolve().parents[1] / "examples/sdk/workshop"
with TemporaryDirectory(dir=npm_consumer) as directory:
    root = Path(directory)
    (root / "song").mkdir()
    shutil.copy(workshop / "song/variation.ostfp", root / "song")
    for name in ("exchange-pair.py", "exchange-peer.mjs"):
        shutil.copy(workshop / name, root)
    spec = importlib.util.spec_from_file_location("daybreak_peers", root / "exchange-pair.py")
    example = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(example)
    peer, identity, from_js, from_python = example.exchange(node)
    source = (root / "song/variation.ostfp").read_bytes()
    for pairs, receive in (
        (from_js, lambda p: example.receive_in_python(identity, p)),
        (from_python, lambda p: example.receive_in_js(peer, identity, p)),
    ):
        last, first = pairs
        assert receive([last, last, first]) == source, "retry changed project"
        damaged = json.loads(first[1])
        data = bytearray(base64.b64decode(damaged["payload"]["dataBase64"], validate=True))
        data[0] ^= 1
        damaged["payload"]["dataBase64"] = base64.b64encode(data).decode()
        for label, invalid in (
            ("missing range", [last]),
            ("reply to a different request", [last, (first[0], last[1])]),
            ("one changed byte", [last, (first[0], json.dumps(damaged).encode())]),
        ):
            try:
                receive(invalid)
            except SdkError as exc:
                assert exc.diagnostic.code == "SDK.INVALID_STRUCTURE", (label, exc)
            except subprocess.CalledProcessError as exc:
                assert exc.stdout == b"" and b"SDK.INVALID_STRUCTURE" in exc.stderr, (label, exc.stderr)
            else:
                raise AssertionError(f"Accepted {label}")
print("Both directions passed: reverse order, exact retry, missing range, wrong reply and corrupt content.")
