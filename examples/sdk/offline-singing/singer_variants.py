"""Create independently selectable, verified offline-singing/0.2 renditions."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import sys
import wave

from negotiate import exchange
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _map_phones, _read_map
from ostf_sdk._singing_transport import _prepare, _place

HERE = Path(__file__).resolve().parent


def variants(source, add):
    engine = HERE / "continuous.py"
    rules = _read_map((HERE / "compact.json").read_bytes())
    voices = [dict(request=j, renders=[]) for j in _requests(source)]
    for name in ("extended", "compact"):
        command = [sys.executable, str(engine), "--singer", name]
        caps = exchange(command, dict(protocol="offline-singing/0.2", operation="capabilities"))
        for voice in voices:
            projected, decisions = _map_phones(voice["request"], caps, rules)
            job = _prepare(projected, caps, strict=True)
            reply = exchange(command, job)
            raw = _place(job, reply)
            buf = BytesIO()
            with wave.open(buf, "wb") as out:
                out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
                out.writeframes(raw)
            data = buf.getvalue()
            key = job["voice"]["id"] + "." + name
            add(key, f"assets/{key}.wav", data, "audioSource", "audio/wav")
            voice["renders"].append(dict(singer=name, capabilities=caps, decisions=decisions,
                assetId=key, wavSha256=sha256(data).hexdigest(), pcmSha256=sha256(raw).hexdigest(),
                diagnostics=reply["diagnostics"]))
    return dict(profile="singing-transfer/2", scoreSha256=sha256(source).hexdigest(),
                engine=dict(id="continuous", version="1", sha256=sha256(engine.read_bytes()).hexdigest()),
                model=None, voicebank=None, voices=voices)
