"""Run the host completion test using the existing two-voice timing fixtures."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_timed_ipa import OFFLINE, source
from formant_bank import load_bank


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        raw = (OFFLINE / "alto.formants.json").read_bytes()
        doc = json.loads(raw)
        doc["voicebank"]["version"] = "2"
        bindings = {}
        for key, data in (("original", raw), ("version", json.dumps(doc).encode()),
                          ("repacked", raw + b"\n")):
            path = root / (key + ".json")
            path.write_bytes(data)
            _, bindings[key] = load_bank(path, sha256(data).hexdigest())
        assert bindings["original"]["singer"] == bindings["repacked"]["singer"]
        (root / "bindings.json").write_text(json.dumps(bindings), encoding="utf8")
        (root / "source.ostf").write_bytes(source(-119))
        (root / "edited.ostf").write_bytes(source(-90))
        subprocess.run(["node", Path(__file__).with_name("check_preview_host.mjs"),
                        sys.executable, root], check=True)
        assert not (root / "invalid").exists()
