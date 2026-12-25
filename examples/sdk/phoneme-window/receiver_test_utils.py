import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import validate_core_vocal_references

here = Path(__file__).resolve().parent


def receive(score, requests):
    with TemporaryDirectory() as tmp:
        source, request = (Path(tmp)/name for name in ("score.ostf", "requests.json"))
        raw = json.dumps(score, ensure_ascii=False).encode()
        validate_core_vocal_references(raw, len(raw))
        source.write_bytes(raw)
        request.write_text(json.dumps(requests), encoding="utf8")
        result = subprocess.check_output(["node", here/"receive.mjs", source, request])
        assert source.read_bytes() == raw
        return json.loads(result)
