"""Create independently selectable, verified offline-singing/0.2 renditions."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
import wave

from negotiate import exchange
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_checkpoints import _checkpoints
from ostf_sdk._singing_mapping import _map_phones, _read_map
from ostf_sdk._singing_transport import _prepare, _wire
from reuse import render

HERE = Path(__file__).resolve().parent


def index_for(job, engine_hash, key, raw, points):
    caps = job["capabilities"]
    binding = [job["sourceSha256"], engine_hash, key, sha256(raw).hexdigest(),
               caps["engineId"], caps["range"]["stateFormat"],
               [[p["eventId"], p["frame"], p["state"]] for p in points]]
    identity = sha256(json.dumps(binding, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
    return dict(points=points, sha256=identity)


def previous_render(prior, name, key, caps, rules, engine_hash):
    if prior is None:
        return None
    old, record, data = prior[key]
    if record["singer"] != name or record["capabilities"] != caps:
        raise ValueError("changed singer capabilities")
    projected, decisions = _map_phones(old, caps, rules)
    if _wire(record["decisions"]) != _wire(decisions) or record["diagnostics"]:
        raise ValueError("stale pronunciation")
    job = _prepare(projected, caps, strict=True)
    size = job["pcm"]["frameCount"] + caps["timing"]["tailFrames"]
    with wave.open(BytesIO(data)) as stream:
        if stream.getparams()[:4] != (1, 2, 48000, size):
            raise ValueError("stale WAV shape")
        raw = stream.readframes(size)
    if (len(raw) != 2*size or sha256(data).hexdigest() != record["wavSha256"]
            or sha256(raw).hexdigest() != record["pcmSha256"]):
        raise ValueError("stale audio")
    if "resumeIndex" not in record:
        return None
    index = record["resumeIndex"]
    points = _checkpoints(job, index["points"])
    if index != index_for(job, engine_hash, key, raw, points):
        raise ValueError("stale resume index")
    return job, raw, points


def variants(source, add, prior=None, reports=None):
    engine = HERE / "continuous.py"
    engine_hash = sha256(engine.read_bytes()).hexdigest()
    rules = _read_map((HERE / "compact.json").read_bytes())
    voices = [dict(request=j, renders=[]) for j in _requests(source)]
    for name in ("extended", "compact"):
        command = [sys.executable, str(engine), "--singer", name]
        caps = exchange(command, dict(protocol="offline-singing/0.2", operation="capabilities"))
        for voice in voices:
            projected, decisions = _map_phones(voice["request"], caps, rules)
            job = _prepare(projected, caps, strict=True)
            key = job["voice"]["id"] + "." + name
            previous = previous_render(prior, name, key, caps, rules, engine_hash)
            _, reply, raw = render(command, job, previous, exchange)
            if reports is not None:
                reports[key] = {k: reply[k] for k in ("mode", "resumedAt", "verifiedOverlapFrames",
                                                       "replacedFrames") if k in reply}
            buf = BytesIO()
            with wave.open(buf, "wb") as out:
                out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
                out.writeframes(raw)
            data = buf.getvalue()
            add(key, f"assets/{key}.wav", data, "audioSource", "audio/wav")
            points = _checkpoints(job, reply["checkpoints"])
            voice["renders"].append(dict(singer=name, capabilities=caps, decisions=decisions,
                resumeIndex=index_for(job, engine_hash, key, raw, points),
                assetId=key, wavSha256=sha256(data).hexdigest(), pcmSha256=sha256(raw).hexdigest(),
                diagnostics=reply["diagnostics"]))
    return dict(profile="singing-transfer/2", scoreSha256=sha256(source).hexdigest(),
                engine=dict(id="continuous", version="1", sha256=engine_hash),
                model=None, voicebank=None, voices=voices)
