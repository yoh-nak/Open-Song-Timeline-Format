"""Feed consecutive two-voice preview edits to a separate Node cache."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_timed_ipa import CAST, source
from refresh import PreviewSession


def check(root):
    host = PreviewSession()
    takes = {}

    def save(name, doc):
        pcm, report = host.render(json.dumps(doc).encode(), CAST, timed_ipa=True)
        if sys.byteorder == "big":
            pcm.byteswap()
        path = root / (name + ".wav")
        with wave.open(str(path), "wb") as wav:
            wav.setparams((1, 2, 24000, len(pcm), "NONE", "NONE"))
            wav.writeframes(pcm.tobytes())
        takes[name] = dict(path=str(path), report=report)
        return report

    doc = json.loads(source(-119))
    save("base", doc)
    doc["lyrics"]["units"][0].update(text="差", pronunciation="さ")
    assert not save("text", doc)["windows"]
    lead, lower = [t["clips"][0]["vocalPerformances"][0] for t in doc["tracks"]]
    lead["phonemeEvents"][0].update(start=-90, duration=90)
    assert not save("pickup", doc)["voiceWindows"]["lower"]
    lower["phonemeEvents"][0]["symbol"] = "i"
    assert not save("vowel", doc)["voiceWindows"]["lead"]
    doc["timeline"]["tempoChanges"][0]["bpm"] = 123.456
    save("length", doc)

    # Numeric boundary probes in a temporary copy of the existing take.
    base = takes["base"]
    data = bytearray(Path(base["path"]).read_bytes())
    for frame in (0, 11007, 11008, base["report"]["frames"]-1):
        data[45 + 2*frame] ^= 0x40
    path = root / "edges.wav"
    path.write_bytes(data)
    takes["edges"] = dict(path=str(path), report=dict(
        base["report"], pcm16leSha256=hashlib.sha256(data[44:]).hexdigest()))
    subprocess.run(["node", Path(__file__).with_name("check_preview_cache.mjs")],
                   input=json.dumps(takes).encode(), check=True)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp))
