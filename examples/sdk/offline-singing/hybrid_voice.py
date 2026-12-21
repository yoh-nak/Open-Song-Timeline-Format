"""Trusted host adapter. Never select an executable from project metadata."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

from singer_variants import HERE, _map_phones, _prepare, _read_map, _requests, _wire, exchange, render


def regenerate(archive, voice, singer, python, engine):
    with ZipFile(BytesIO(archive)) as package:
        transfer = json.loads(package.read("assets/transfer.json"))
        score = package.read("score.ostf")
    if not Path(engine).is_file():
        raise ValueError("missing-engine")
    identity = dict(id="continuous", version="1", sha256=sha256(Path(engine).read_bytes()).hexdigest())
    if (transfer["profile"] != "singing-transfer/2" or transfer["engine"] != identity
            or transfer["model"] is not None or transfer["voicebank"] is not None):
        raise ValueError("engine-mismatch")
    request, = [r for r in _requests(score) if r["voice"]["id"] == voice]
    entry, = [v for v in transfer["voices"] if v["request"]["voice"]["id"] == voice]
    record, = [r for r in entry["renders"] if r["singer"] == singer]
    if _wire(request) != _wire(entry["request"]):
        raise ValueError("pronunciation-mismatch")
    command = [python, "-B", "-X", "utf8", engine, "--singer", singer]
    caps = exchange(command, dict(protocol="offline-singing/0.2", operation="capabilities"))
    if _wire(caps) != _wire(record["capabilities"]):
        raise ValueError("engine-mismatch")
    projected, decisions = _map_phones(request, caps, _read_map((HERE / "compact.json").read_bytes()))
    if _wire(decisions) != _wire(record["decisions"]) or record["diagnostics"]:
        raise ValueError("pronunciation-mismatch")
    job = _prepare(projected, caps, strict=True)
    _, reply, raw = render(command, job, None, exchange)
    if reply["diagnostics"]:
        raise ValueError("pronunciation-mismatch")
    return job["voice"]["id"], record["singer"], (job["pcm"]["startFrame"], len(raw)//2, bytes(raw))
