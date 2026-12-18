"""Short vowel attacks on both sides of a Japanese/Spanish phrase break."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import secrets
import struct
import sys
import tempfile

from blind_phrase import blind, command, encode, song
from blind_turn import page
from check_blind_phrase import check_pack
from check_blind_turn import check_page
from check_blue_sky import frame
from check_long_breath import db
from check_mixed_entries import frequency
from check_palatal_flow import samples
from check_stop_ending import suffix
from continuous import PROFILES, _settle_entry, render
from negotiate import run
from reuse import previous
from wind_song import lead_choices

CASES = (("extended", "lead"), ("compact", "lead"),
         ("compact-wide", "lower"), ("extended", "duet"))
HANDOFF_CASES = tuple((name, part) for name in ("extended", "compact") for part in ("lead", "duet"))
STAGES = ("--brief-entry", "--k-burst-balance", "--air-handoff", "--low-air-flow", "--tap-release")


def sing(data, folder, profile, enabled, prior=None, *, trial="--brief-entry"):
    flags = list(STAGES[:STAGES.index(trial)+int(enabled)])
    return run(data, folder, command("compact-wide", "lower", True)+flags,
               routes={"voice.lead": command(profile, "lead", True)+flags},
               voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True, reuse=prior)


def prepare(root, seed=None, *, trial="--brief-entry"):
    data = song()
    (root / "short.ostf").write_bytes(data)
    for mode in ("base", "revised"):
        prior = None
        for profile in ("extended", "compact"):
            dest = root / f"{profile}-{mode}"
            reports = sing(data, dest, profile, mode=="revised", prior, trial=trial)
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest
            print(dest.name, flush=True)
    cases = HANDOFF_CASES if trial == "--air-handoff" else None
    blind(root, secrets.randbits(63) if seed is None else seed, cases=cases)
    page(root, cases or CASES)


def boundaries():
    # A fixed 6 dB excess isolates the time weighting from phoneme context.
    for ms in (60, 70, 75, 80, 85, 90, 100, 110, 120, 125, 140):
        data = struct.pack("<h", 8000)*(30*48)+struct.pack("<h", 4000)*((ms-30)*48)
        old, new = bytearray(data), bytearray(data)
        _settle_entry(old, 0, ms*48)
        _settle_entry(new, 0, ms*48, brief=True)
        if ms <= 70 or ms >= 125:
            assert old == new
        elif ms <= 100:
            assert old != new
        assert new[2*60*48:] == data[2*60*48:]
        assert all(0 <= b <= a for a,b in zip(samples(data), samples(new)))
    for level in (0, 3000):
        data = struct.pack("<h", level)*(90*48)
        new = bytearray(data)
        _settle_entry(new, 0, 90*48, brief=True)
        assert new == data


def guards(job, states, profile):
    for guard in ("curve", "namespace", "short"):
        p = deepcopy(suffix(job, states[20], 20))
        p["phonemes"] = p["phonemes"][:2]
        e = p["phonemes"][0]
        if guard == "curve":
            p["pitchCurves"].append(dict(p["pitchCurves"][0], targetNoteId=e["resolvedNoteId"],
                                         points=[dict(frame=e["startFrame"], value=10)]))
        elif guard == "namespace":
            e["namespace"] = "private"
        else:
            e["endFrame"] = e["startFrame"]+70*48
        p["pcm"]["frameCount"] = p["phonemes"][-1]["endFrame"]-e["startFrame"]
        x,y = [render(p, dict(job["capabilities"], briefEntry=enabled), PROFILES[profile])
               for enabled in (False, True)]
        assert x["audio"] == y["audio"] and x["checkpoints"] == y["checkpoints"], guard


def verify(root):
    boundaries()
    check_pack(root)
    check_page(root, CASES)
    assert (root / "short.ostf").read_bytes() == song()
    metrics = {}
    for singer, i in (("extended", 0), ("compact", 0), ("extended", 1)):
        profile = singer if not i else "compact-wide"
        old, raw, prior = previous(root / (singer+"-base"), i)
        job, pcm, states = previous(root / (singer+"-revised"), i)
        for field in ("sourceSha256", "notes", "tempos", "pitchCurves", "units", "phonemes", "pcm"):
            assert job[field] == old[field]
        assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
        assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
        assert states == prior and len(raw) == len(pcm)
        assert [p["bpm"] for p in job["tempos"]] == [120, 100, 80]
        assert [e["startFrame"] for e in job["phonemes"][19:22]] == [143520, 146400, 150720]
        assert job["phonemes"][18]["endFrame"] == 139200
        for e in job["phonemes"]:
            assert e["startFrame"] == frame(e["start_tick"]-960)
            assert e["endFrame"] == frame(e["end_tick"]-960)
        x,y = samples(raw), samples(pcm)
        start = job["pcm"]["startFrame"]
        cursor = 0
        rows = metrics[profile] = []
        units = {u["id"]: u for u in job["units"]}
        notes = {n["id"]: n for n in job["notes"]}
        for k, lang in ((13, "ja"), (20, "es")):
            event = job["phonemes"][k]
            a = event["startFrame"]-start
            assert job["phonemes"][k-1]["symbol"] == "t" and event["symbol"] == "o"
            assert units[event["unit_id"]]["phonetics"][0]["language"] == lang
            assert event["endFrame"]-event["startFrame"] == 4320
            assert x[cursor:a+1] == y[cursor:a+1]
            cursor = a+40*48
            contrast = [db(z,a+384,960)-db(z,a+1920,1056) for z in (x,y)]
            assert 1 <= contrast[1] < 1.3 < contrast[0]
            hz = 440*2**((notes[event["resolvedNoteId"]]["midi"]-69)/12)
            pitches = [frequency(z,a+720,hz) for z in (x,y)]
            assert abs(pitches[1]-pitches[0]) < .5
            rows.append(dict(language=lang, frame=start+a, contrastDb=contrast, hz=pitches))
            result = render(suffix(job, states[k], k), job["capabilities"], PROFILES[profile])
            assert base64.b64decode(result["audio"]) == pcm[2*a:]
            assert result["checkpoints"] == states[k:]
        assert x[cursor:] == y[cursor:]
        guards(job, states, profile)
        print(profile, rows, flush=True)
    edited = json.loads(song())
    edited["tracks"][0]["clips"][0]["notes"][12]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", True, root / "extended-revised")
    print([r["mode"] for r in modes], flush=True)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(parents=True, exist_ok=False)
        prepare(dest)
        verify(dest)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder), 731)
            verify(Path(folder))
