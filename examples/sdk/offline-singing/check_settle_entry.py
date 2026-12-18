"""Compare vowel attacks after residual air in the complete bilingual duet."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_blue_sky import matched_mix
from check_long_breath import db
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, sing, supported_lead, wind


def pitch_sweep(job, states, profile):
    """Probe the renderer directly in frames, independently of score conversion."""
    part = deepcopy(suffix(job, states[8], 8))
    part["phonemes"] = part["phonemes"][:2]
    start = part["pcm"]["startFrame"]
    vowel = part["phonemes"][1]
    a = vowel["startFrame"]-start
    caps = job["capabilities"]
    levels = []
    for midi in (55, 60, 65, 67, 69, 72, 76, 79):
        part["notes"][5]["midi"] = midi
        for ms in (100, 240):
            vowel["endFrame"] = vowel["startFrame"]+48*ms
            part["pcm"]["frameCount"] = a+48*ms
            def audio(enabled):
                result = render(part, dict(caps, settleEntry=enabled), profile)
                return samples(base64.b64decode(result["audio"]))

            x, y = audio(False), audio(True)
            if ms == 100:
                assert x == y
                continue
            assert x[:a] == y[:a] and x[a+2880:] == y[a+2880:]
            pair = [db(z, a+384, 960)-db(z, a+2400, 1440) for z in (x, y)]
            assert 0 <= pair[0]-pair[1] <= 2.26
            if pair[0] <= 1:
                assert x == y
            if pair[0] > 1.5:
                assert pair[1] < 1.3
            levels.append(dict(midi=midi, contrastDb=pair))
    return levels


def verify(root):
    data = wind()
    (root / "wind.ostf").write_bytes(data)

    def control(cmd):
        return [token for token in cmd if token != "--settle-entry"]

    run(data, root / "before", control(connected_singer("compact-wide")),
        routes={"voice.lead": control(supported_lead("extended"))+["--nasal-slide"]},
        voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True)
    reports = sing(data, root / "after", "extended", root / "before")
    assert [r["mode"] for r in reports] == ["full", "full"]
    matched_mix(root)
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        control_job, raw, old_states = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == control_job[key]
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), [x, y])
        origin = job["pcm"]["startFrame"]
        assert states == old_states and len(x) == len(y)
        assert job["capabilities"]["timing"]["lookaheadFrames"] == (
            control_job["capabilities"]["timing"]["lookaheadFrames"] + 3840)
        rows = []
        cursor = 0
        for k in (1, 4, 9, 16, 22):
            event = job["phonemes"][k]
            a = event["startFrame"]-origin
            assert x[cursor:a+1] == y[cursor:a+1]
            cursor = a+2879
            assert all(abs(u) <= abs(v) for u, v in zip(y[a:cursor], x[a:cursor]))
            contrast = [db(z, a+384, 960)-db(z, a+2400, 1440) for z in (x, y)]
            if contrast[0] > 1.05:
                assert 0 < contrast[0]-contrast[1] <= 2.26
            elif contrast[0] <= 1:
                assert x[a:cursor] == y[a:cursor]
            note = next(n for n in job["notes"] if n["id"] == event["resolvedNoteId"])
            hz = 440*2**((note["midi"]-69)/12)
            pitch = [frequency(z, a+960, hz) for z in (x, y)]
            print(name, k, contrast, pitch, flush=True)
            assert abs(pitch[0]-pitch[1]) < .1
            rows.append(dict(index=k, contrastDb=contrast, pitchHz=pitch))
        assert x[cursor:] == y[cursor:]
        assert rows[0]["contrastDb"][0]-rows[0]["contrastDb"][1] > 1.
        for index in (8, 9):
            part = suffix(job, states[index], index)
            result = render(part, job["capabilities"], PROFILES[name])
            offset = states[index]["frame"]-origin
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[index:]
        metrics[name] = dict(events=rows, sweep=pitch_sweep(job, states, PROFILES[name]))
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][5]["pitch"] += 1
    changed = encode(edited)
    modes = sing(changed, root / "partial", "extended", root / "after")
    assert [m["mode"] for m in modes] == ["partial", "reused"]
    sing(changed, root / "fresh", "extended")
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
