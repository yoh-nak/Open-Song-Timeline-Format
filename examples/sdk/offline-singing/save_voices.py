"""Package a two-voice IPA performance without embedding fonts or local paths."""
import json
from io import BytesIO
from pathlib import Path
import sys
import wave

from make_transfer import digest, package
from negotiate import exchange
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_transport import _prepare
from reuse import render

HERE = Path(__file__).resolve().parent


def save(score, config, output):
    assignments = json.loads(config.read_bytes())
    by_id = {a["voiceId"]:a for a in assignments}
    if len(assignments) != 2 or len(by_id) != 2:
        raise ValueError("expected two distinct assignments")

    def build(source, add):
        jobs = []
        for request in _requests(source):
            key = request["voice"]["id"]
            a = by_id[key]
            command = [sys.executable, "-B", "-X", "utf8", str(HERE/"ipa_font.py"),
                       str(config.parent/a["fontFile"])]
            caps = exchange(command, dict(protocol="offline-singing/0.2", operation="capabilities"))
            if caps["voiceSelection"] != a["selection"]:
                raise ValueError("voice-selection-mismatch: "+key)
            jobs.append((request, command, _prepare(request, caps, strict=True)))
        if len(jobs) != 2 or {j["voice"]["id"] for _,_,j in jobs} != set(by_id):
            raise ValueError("score voice mismatch")
        voices = []
        for i,(request,command,job) in enumerate(jobs):
            _, report, raw = render(command, job, None, exchange)
            buf = BytesIO()
            with wave.open(buf,"wb") as wav:
                wav.setparams((1,2,48000,0,"NONE","NONE"))
                wav.writeframes(raw)
            data = buf.getvalue()
            key = "stem."+str(i)
            add(key, "assets/"+key+".wav", data, "audioSource", "audio/wav")
            voices.append(dict(request=request, capabilities=job["capabilities"],
                               renderId=job["requestId"], assetId=key, wavSha256=digest(data),
                               pcmSha256=digest(raw), diagnostics=report["diagnostics"]))
        return dict(profile="ipa-voice-transfer/1", scoreSha256=digest(source), voices=voices,
                    engine=dict(id="ipa-formants", version="1",
                                adapterSha256=digest((HERE/"ipa_font.py").read_bytes()),
                                coreSha256=digest((HERE/"continuous.py").read_bytes())))

    return package(output, score.read_bytes(), False, build_contract=build)


if __name__ == "__main__":
    print(save(*map(Path, sys.argv[1:])))
