"""Reconfirm only affected lyric units when a DAW reroutes the lower voice."""
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import wave
from unittest.mock import patch

from check_mapping import COMPACT
from check_selection import limited_policies
from check_voice_choices import HOLD, encode, example
from negotiate import exchange, run
from ostf_sdk._singing_preflight import _SelectionError
from reuse import previous

HERE = Path(__file__).resolve().parent
NODE = ["node", str(HERE / "harmonic.mjs")]
LOWER = "voice.lower"


def verify(root):
    # Test-only vowels let the single-vowel timing probe participate in strict mode.
    score = json.loads(example())
    for i, language in [(0, "ja"), (2, "es"), (3, "zh"), (4, "fr")]:
        score["lyrics"]["units"][i]["phonetics"].append(
            dict(alphabet="ipa", language=language, symbols=["a"]))
    data = encode(score)
    source = root / "voices.ostf"
    source.write_bytes(data)
    policies, args = limited_policies(root)

    def save(name, engine, rows=None, reuse=None):
        return run(data, root / name, COMPACT, routes={LOWER: engine}, holds=HOLD,
                   mix=True, voice_choices=policies, strict=rows is not None,
                   inspect_only=rows is None, reuse=root / reuse if reuse else None,
                   apply_ipa=batch(rows) if rows is not None else None)

    def batch(rows):
        return encode(dict(format="offline-selection/1", selections=rows))

    def choose(plan, choices):
        return [dict(voiceId=plan["voiceId"], unitId=g["unitId"], selectionId=g["selectionId"],
                     symbols=choices[g["unitId"]]) for g in plan["phonemeIssues"]]

    lead, lower = save("dry", COMPACT)
    kept = choose(lead, {"u.2": ["s", "u"]})
    old = kept + choose(lower, {"u.3": ["i"], "u.4": ["e"]})
    save("before", COMPACT, old)
    path = root / "before.json"
    path.write_bytes(batch(old))
    cli = [sys.executable, str(HERE / "negotiate.py"), "--strict", "--mix", "--hold", *HOLD[0],
           *args, "--route", LOWER, json.dumps(NODE), "--apply-ipa", str(path),
           str(source), str(root / "bad"), *COMPACT]
    reply = subprocess.run(cli, capture_output=True, timeout=30)
    assert reply.returncode == 3 and not reply.stderr and not (root / "bad").exists()
    report = json.loads(reply.stdout)
    assert report["code"] == "invalid-ipa-selection"
    assert report["conflicts"] == [dict(voiceId=LOWER, unitId=u, reason="selection-changed")
                                    for u in ("u.3", "u.4")]
    (root / "conflicts.json").write_bytes(encode(report))
    recovery = report["recovery"]
    assert recovery["format"] == "offline-selection-recovery/1"
    assert recovery["sourceSha256"] == hashlib.sha256(data).hexdigest()
    assert recovery["reusableSelections"] == kept
    pending, = recovery["voices"]
    assert pending["voiceId"] == LOWER and pending["engineId"] == "harmonic/1"
    assert [(g["unitId"], g["selectionStatus"]) for g in pending["phonemeIssues"]] == [
        ("unit.sa", "unselected"), ("u.2", "unselected"), ("u.3", "conflict"), ("u.4", "conflict")]
    # Prepare the retry from the failure alone. The fixture explicitly chooses each vowel.
    new = recovery["reusableSelections"] + choose(pending, {
        u: ["a"] for u in ("unit.sa", "u.2", "u.3", "u.4")})
    assert len(new) == 5
    (root / "after.json").write_bytes(batch(new))
    with patch("negotiate.exchange", wraps=exchange) as calls:
        try:
            save("bad", NODE, [dict(kept[0], symbols=["x"]), dict(old[1], unitId="absent")])
        except _SelectionError as exc:
            exc_report = exc.report["recovery"]
            assert [c["reason"] for c in exc.report["conflicts"]] == [
                "symbols-unavailable", "no-current-issue"]
        else:
            raise AssertionError("invalid group accepted")
        assert [c.args[1]["operation"] for c in calls.call_args_list] == ["capabilities"] * 2
        assert [v["voiceId"] for v in exc_report["voices"]] == ["voice.lead", LOWER]
        assert not exc_report["reusableSelections"]
        reports = save("after", NODE, new, "before")
        assert [list(c.args[0]) for c in calls.call_args_list if c.args[1]["operation"] == "render"] == [NODE]
    assert [r["mode"] for r in reports] == ["reused", "full"]
    # Independently compare the recovery contents with a clean inspection after the retry.
    current, new_lower = save("dry", NODE)
    assert current["mixPcm"]["frameCount"] == lead["mixPcm"]["frameCount"] + 480
    assert current == dict(lead, mixPcm=current["mixPcm"])
    assert pending["pcm"] == new_lower["pcm"] and pending["ppq"] == new_lower["ppq"]
    assert [{k: v for k, v in g.items() if k != "selectionStatus"}
            for g in pending["phonemeIssues"]] == new_lower["phonemeIssues"]
    save("fresh", NODE, new)
    folder = root / "after"
    assert previous(folder, 0) == previous(root / "before", 0)
    assert (folder / "mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    manifest = json.loads((folder / "mix.json").read_bytes())
    assert [s["timing"]["latencyFrames"] for s in manifest["stems"]] == [0, 256]
    assert [s["frameCount"] for s in manifest["stems"]] == [231480, 231960]
    assert manifest["pcm"]["startFrame"] == 21000
    job, pcm, _ = previous(folder, 0)
    assert job["phonemes"][0]["startFrame"] == 21000 and job["notes"][0]["startFrame"] == 24000
    assert [n["endFrame"] for n in job["notes"]] == [60000, 108000, 124000, 140000, 156000, 204000, 252000]
    a = struct.unpack("<231480h", pcm)
    b = struct.unpack("<231960h", previous(folder, 1)[1])
    assert any(a[:3000]) and not any(b[:3000]) and b[3000] != 0
    with wave.open(str(folder / "mix.wav"), "rb") as wav:
        assert wav.getparams()[:4] == (1, 2, 48000, 231960)
        mixed = struct.unpack("<231960h", wav.readframes(231960))
    assert all(v == ((a[i] if i < len(a) else 0) + b[i]) // 2 for i, v in enumerate(mixed))
    save("restored", COMPACT, old, "after")
    assert (root / "before/mix.wav").read_bytes() == (root / "restored/mix.wav").read_bytes()
    print("2 conflicts, lead reused, lower rerendered, 231960 aligned frames, fresh and restored WAV exact")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
