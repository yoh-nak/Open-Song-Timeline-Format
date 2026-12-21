"""Offline audition only. The host supplies trusted commands, never the project."""
from io import BytesIO
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from negotiate import exchange
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_transport import _prepare, _wire
from reuse import render

HERE = Path(__file__).resolve().parent
VOICES = ("voice.lead", "voice.lower")


def audition(host, archive, receipt, pin, commands, *, window=None):
    """Return a report and mono 48 kHz s16le buffers on the absolute project clock."""
    if set(commands) - set(VOICES):
        raise ValueError("unknown voice")
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        project, approval, dest = folder/"song.ostfp", folder/"receipt", folder/"stored"
        project.write_bytes(archive)
        approval.write_bytes(receipt)
        checked = subprocess.run([host, HERE.parents[2], sys.executable, project, approval, pin,
                                  "-", "-", "fallback", dest], check=True, capture_output=True,
                                 text=True, timeout=30)
        start, count = map(int, checked.stdout.splitlines()[0].split())
        stems = {v: (dest/(v+".s16le")).read_bytes() for v in VOICES}
    with ZipFile(BytesIO(archive)) as z:
        requests = list(_requests(z.read("score.ostf")))
        saved = json.loads(z.read("assets/transfer.json"))["voices"]
    if ([r["voice"]["id"] for r in requests] != list(VOICES)
            or _wire(requests) != _wire([v["request"] for v in saved])
            or any(r["pcm"]["startFrame"] != start or r["pcm"]["frameCount"]+480 != count
                   for r in requests)):
        raise ValueError("unbound score")
    routes = {}
    for voice, request in zip(VOICES, requests):
        route = routes[voice] = dict(source="stored", reason="missing-engine")
        command = commands.get(voice)
        if not command:
            continue
        try:
            caps = exchange(command, dict(protocol="offline-singing/0.2", operation="capabilities"))
            job = _prepare(request, caps, strict=False)
            route.update(engineId=caps["engineId"], timing=caps["timing"])
            if job["unsupported"]:
                route.update(reason="unsupported-phoneme", events=job["unsupported"])
                continue
            _, report, raw = render(command, job, None, exchange)
            if report["diagnostics"]:
                route.update(reason="diagnostics", events=report["diagnostics"])
                continue
            stems[voice] = bytes(raw)
            route.update(source="audition", reason="rendered", requestId=job["requestId"])
        except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, IndexError):
            route.update(reason="render-failed")
    frames = max(map(len, stems.values()))//2
    left, right = window if window is not None else (start, start+frames)
    if not start <= left < right <= start+frames:
        raise ValueError("window outside output")
    for voice, raw in stems.items():
        routes[voice]["endFrame"] = start+len(raw)//2
        stems[voice] = raw.ljust(2*frames, b"\0")[2*(left-start):2*(right-start)]
    a, b = (struct.iter_unpack("<h", stems[v]) for v in VOICES)
    stems["mix"] = b"".join(struct.pack("<h", (x+y)//2) for (x,), (y,) in zip(a, b, strict=True))
    return dict(startFrame=left, frameCount=right-left, rateHz=48000, channels=1, format="s16le",
                routes=routes), stems


if __name__ == "__main__":
    host, project, approval, pin, node, output = sys.argv[1:]
    report, buffers = audition(host, Path(project).read_bytes(), Path(approval).read_bytes(), pin,
                               {v: [node, HERE/"harmonic.mjs", "--mixed-ipa"] for v in VOICES})
    dest = Path(output)
    dest.mkdir()
    for name, data in buffers.items():
        (dest/(name+".s16le")).write_bytes(data)
    (dest/"audition.json").write_bytes(_wire(report))
