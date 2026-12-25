"""Exercise two real subprocesses and inspect the placed WAV samples."""
import base64
from copy import deepcopy
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch
import wave

import negotiate
from negotiate import exchange, run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_transport import _VERSION, _place, _prepare

here = Path(__file__).resolve().parent
source = (here / "duet.ostf").read_bytes()
tone = [sys.executable, str(here / "tone.py")]
node = ["node", str(here / "harmonic.mjs")]


def refuse(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("unexpected acceptance")


def verify(root):
    # Both the isolated and mixed paths must enforce the complete plan.
    layout = dict(stems=[dict(requestId="lead", frameCount=2)], pcm=dict(frameCount=2), divisor=1)
    item = (dict(requestId="lead"), None, bytes(4))
    for check in (negotiate._validated_stems, negotiate._mix_pcm):
        refuse(check, layout, [])
        refuse(check, layout, [item, item])
        refuse(check, layout, [(dict(requestId="other"), None, bytes(4))])
        refuse(check, layout, [(item[0], None, bytes(2))])
        refuse(check, dict(layout, pcm=dict(frameCount=1)), [item])

    dest = root / "mixed"
    with patch.object(negotiate, "exchange", wraps=exchange) as calls:
        plan = run(source, dest, node, inspect_only=True)
        assert calls.call_count == 1 and not dest.exists()
        assert plan[0]["unsupported"] == [{"eventId": "s.lead", "alphabet": "ipa", "symbol": "s"}]
        assert not plan[1]["unsupported"]
        refuse(run, source, dest, node, {}, True)
        assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
        assert not dest.exists()

    reports = run(source, dest, tone, {"voice.lower": node}, strict=True)
    for i, report in enumerate(reports):
        n = 39960 if i else 39000
        assert report["outputPcm"] == dict(startFrame=21000, frameCount=n, rateHz=48000,
                                            channels=1, format="s16le")
        with wave.open(str(dest / f"{i}.wav"), "rb") as f:
            assert f.getnframes() == n
            samples = struct.unpack(f"<{n}h", f.readframes(n))
        first = next(k for k, sample in enumerate(samples) if sample)
        assert first == (3000 if i else 0)
        assert samples[3000] and any(samples[38980:39000])
        if i:
            assert any(samples[39000:]) and samples[-1] == 0
        print(report["voiceId"], "first", first+21000, "vowel sample", samples[3000],
              "frames", n, "end", 21000+n)

    lead, lower = _requests(source)
    caps = exchange(node, dict(protocol=_VERSION, operation="capabilities"))
    job = _prepare(lower, caps)
    result = exchange(node, job)
    raw = base64.b64decode(result["audio"])
    assert len(raw) == 2 * (256+39000+960)
    assert _place(job, result) == raw[512:]
    legacy = base64.b64decode(exchange(node, lower)["audio"])
    legacy_pcm = struct.unpack("<39000h", legacy)
    placed = struct.unpack("<39960h", raw[512:])
    # Verify the 64-frame future peak window independently, including EOF padding.
    for i in (2999, 3000, 3011, 14999, 15000, 28901, 38999):
        peak = max(map(abs, legacy_pcm[i:i+65]))
        assert abs(placed[i] - legacy_pcm[i]*8000/max(8000, peak)) <= .501
    assert placed[3000] != legacy_pcm[3000]
    assert _place(job, result) == (dest / "1.wav").read_bytes()[44:]
    for value in (-1, True, 1.5, 96001):
        refuse(_prepare, lower, dict(caps, timing=dict(caps["timing"], latencyFrames=value)))
    refuse(_prepare, lower, dict(caps, formats=[dict(rateHz=44100, channels=1, format="s16le")]))
    refuse(_prepare, lower, dict(caps, protocol="offline-singing/0.1"))
    for payload in (raw[:-2], raw+b"xx", b"x"+raw[1:]):
        refuse(_place, job, dict(result, audio=base64.b64encode(payload).decode()))
    for changes in (dict(engineId="other"), dict(supportedIPA=["a","s"]),
                    dict(timing=dict(caps["timing"], latencyFrames=255)),
                    dict(requestId=lower["requestId"])):
        refuse(_place, job, dict(result, **changes))
    alternate = deepcopy(caps)
    alternate["timing"]["lookaheadFrames"] = 32
    assert _prepare(lower, alternate)["requestId"] != job["requestId"]
    fallback = _prepare(lead, caps)
    muted = _place(fallback, exchange(node, fallback))
    assert not any(muted[:6000]) and any(muted[6000:6100])
    print("capability checks, strict refusal, timing, diagnostics and legacy comparison passed")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
