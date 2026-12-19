"""Verify timing, independence and listening materials without rating a singer."""
import base64
import io
import json
import wave
from pathlib import Path
import sys
import tempfile

from blind_phrase import encode, take
from blind_turn import CASES, MODES, NAMES, generate, song
from check_blind_phrase import check_pack
from check_blue_sky import frame
from check_carry_arrival import measure as descent, sing
from check_palatal_rise import measure as opening
from check_stop_ending import suffix
from check_wind_sustain import track
from continuous import PROFILES, render
from reuse import previous


def check_page(root, cases=CASES, *, frames=209280):
    html = (root / "compare.html").read_text(encoding="utf-8")
    data = json.loads(html.split('id="trials">', 1)[1].split("</script>", 1)[0])
    sheet = json.loads((root / "listen/responses.json").read_bytes())
    assert len(data) == len(cases)
    for item, response in zip(data, sheet, strict=True):
        assert set(item) == {"A", "B", "response"} and item["response"] == response
        with wave.open(str(root / "listen" / response["file"]), "rb") as pair:
            length = frames if isinstance(frames, int) else frames[response["file"]]
            for side, at in (("A", 0), ("B", length+24000)):
                pair.setpos(at)
                with wave.open(io.BytesIO(base64.b64decode(item[side])), "rb") as clip:
                    assert clip.getparams()[:4] == (1, 2, 48000, length)
                    assert clip.readframes(length) == pair.readframes(length)


def verify(root):
    check_pack(root, CASES)
    check_page(root)
    assert (root / "turn.ostf").read_bytes() == song()
    metrics = {}
    for name in NAMES:
        paths = [root / f"{name}-{mode}" for mode in MODES]
        base, attack, arrival, revised = [take(p, "lead") for p in paths]
        # Factorial contrast on raw signed PCM, before per-take matching.
        assert base != attack and base != arrival
        assert base[:12000] == attack[:12000] and base[13536:] == attack[13536:]
        assert base[:18000] == arrival[:18000]
        assert all(b-a == d-c for a, b, c, d in zip(base, attack, arrival, revised, strict=True))
        assert max(map(abs, revised)) < 32767
        job, pcm, states = previous(paths[-1], 0)
        for path in paths:
            assert previous(path, 1) == previous(paths[0], 1)
            old = previous(path, 0)[0]
            for k in ("sourceSha256", "notes", "units", "phonemes", "tempos", "pitchCurves", "pcm"):
                assert old[k] == job[k]
        assert [p["bpm"] for p in job["tempos"]] == [120, 100, 80]
        assert [p["frame"] for p in job["pitchCurves"][0]["points"]] == [48000, 60000, 63600, 67200]
        assert {u["phonetics"][0]["language"] for u in job["units"]} == {"ja", "es"}
        assert [e["symbol"] for e in job["phonemes"][3:6]] == ["u" if name == "compact" else "ɯ"]*3
        for voice in (job, previous(paths[-1], 1)[0]):
            assert voice["pcm"]["startFrame"] == 24000 and voice["pcm"]["frameCount"] == 208800
            for e in voice["phonemes"]:
                assert e["startFrame"] == frame(e["start_tick"]-960)
                assert e["endFrame"] == frame(e["end_tick"]-960)
        onset = [opening(x, 12000) for x in (base, revised)]
        fall = [descent(x) for x in (base, revised)]
        rise = track(revised, 18000, 64, 76)
        assert abs(rise[0]-64) < .1 and abs(rise[-1]-76) < .1
        assert 0 < onset[1]["excessDb"] < 1 < onset[0]["excessDb"]
        assert fall[1]["span"] < 2 < fall[0]["span"]
        assert fall[1]["step"] < 3.5 < fall[0]["step"]
        assert abs(fall[1]["bend"][-2]-65.25) < .04
        for k in (3, 4, 5):
            reply = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
            offset = states[k]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        metrics[name] = dict(onset=onset, rise=rise, fall=fall)
        print(name, flush=True)
    edited = json.loads(song())
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", True, root / "extended-revised", rise=True)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", True, rise=True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(parents=True, exist_ok=False)
        generate(dest)
        verify(dest)
    else:
        with tempfile.TemporaryDirectory() as folder:
            generate(Path(folder), 731)
            verify(Path(folder))
