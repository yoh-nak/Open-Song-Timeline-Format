"""Compare phrase recovery and silent gaps in the complete bilingual duet."""
import base64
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
from wind_song import BREATH, connected_singer, encode, lead_choices, sing, supported_lead, wind


def verify(root):
    data = wind()
    (root / "wind.ostf").write_bytes(data)

    def control(cmd):
        return [token for token in cmd if token not in BREATH]

    run(data, root / "before", control(connected_singer("compact-wide")),
        routes={"voice.lead": control(supported_lead("extended"))+["--nasal-slide"]},
        voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True)
    reports = sing(data, root / "after", "extended", root / "before")
    assert [r["mode"] for r in reports] == ["full", "full"]
    matched_mix(root)
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        control_job, raw, _ = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == control_job[key]
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), [x, y])
        origin = job["pcm"]["startFrame"]
        assert x[:67200-origin-9600] == y[:67200-origin-9600]
        rows = []
        for k, end, restart, vowel in ((7, 67200, 71520, 74400), (19, 139200, 146400, 146400)):
            left, right = job["phonemes"][k:k+2]
            assert left["endFrame"] == end and right["startFrame"] == restart
            assert left["symbol"] == "o" and right["symbol"] == ("k" if k == 7 else "o")
            stop = end-origin
            start = vowel-origin
            assert x[stop-1] != 0 and y[stop-1] == 0
            assert all(not any(z[stop:restart-origin]) for z in (x, y))
            # Read the actual nucleus after the preceding k in the first gap.
            note = job["notes"][5 if k == 7 else 12]
            assert note["startFrame"] == vowel
            hz = 440*2**((note["midi"]-69)/12)
            pitch = [frequency(z, start+960, hz) for z in (x, y)]
            levels = [db(z, start+960, 960) for z in (x, y)]
            assert max(abs(f-hz) for f in pitch) < .5
            assert .5 < levels[1]-levels[0] < 3
            rows.append(dict(gapMs=(restart-end)/48, lastSample=[x[stop-1], y[stop-1]],
                             endDbfs=[db(z, stop-1920, 960) for z in (x, y)],
                             entryDbfs=levels, pitchHz=pitch))
            print(name, rows[-1], flush=True)
            for index in (k, k+1):
                part = suffix(job, states[index], index)
                result = render(part, job["capabilities"], PROFILES[name])
                offset = states[index]["frame"]-origin
                assert base64.b64decode(result["audio"]) == pcm[2*offset:]
                assert result["checkpoints"] == states[index:]
        metrics[name] = rows
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][11]["pitch"] -= 2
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
