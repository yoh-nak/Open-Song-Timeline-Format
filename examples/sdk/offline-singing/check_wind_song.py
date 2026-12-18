"""Check mixed-language substitutions, singer changes and timed French coda."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_blue_sky import frame, matched_mix
from check_join import rms
from check_sibilant import band_share
from check_mixed_entries import frequency
from check_nasal_n import amplitude
from check_palatal_flow import compare, samples
from continuous import G_RELEASE, PROFILES, render
from check_fricative_z import fundamental
from check_long_breath import db
from negotiate import UnsupportedPhonemes, run
from reuse import previous
from wind_song import BREATH, IPA, SUBSTITUTES, connected_singer, demo, encode, lead_choices, sing, singer, supported_lead, wind


def contrast(x, edge, hz):
    # Compare harmonics around the two second-formant regions for y and u.
    segment = x[edge+1440:edge+3840]
    def power(center):
        return sum(amplitude(segment, hz*k)**2 for k in range(1, 9) if abs(hz*k-center) < 350)
    return 10*math.log10(power(1860)/power(930))


def trace(x, onset, lo=80, hi=140):
    # Local period fit for this score. Keep the search within
    # one cycle. A changing resonance can bias short-window estimates.
    def estimate(t):
        def error(lag):
            return sum((x[i]-x[i+lag])**2 for i in range(t-300, t+180))
        k = min(range(lo, hi), key=error)
        assert lo < k < hi-1
        a, b, c = [error(j) for j in (k-1, k, k+1)]
        period = k+.5*(a-c)/(a-2*b+c)
        return 69+12*math.log2(48000/period/440)

    return [estimate(onset+ms*48) for ms in range(-20, 91, 10)]


def check_slide(root, source, label, name, job, backing, x):
    folder = root / ("step-"+name)
    modes = run(source, folder, connected_singer("compact-wide"), routes={"voice.lead": supported_lead(name)},
                voice_choices={"voice.lead": lead_choices(source)}, strict=True, mix=True,
                reuse=root / label)
    assert [r["mode"] for r in modes] == ["full", "reused"]
    control, raw, _ = previous(folder, 0)
    assert previous(folder, 1) == backing
    for field in ("notes", "phonemes", "tempos", "pitchCurves", "pcm"):
        assert control[field] == job[field]
    step = samples(raw)
    compare(root / (name+"-slide-ab.wav"), [step, x])
    rows = []
    for k, start, end in ((24, 69, 72), (26, 72, 69)):
        event = job["phonemes"][k]
        onset = event["startFrame"]-job["pcm"]["startFrame"]
        assert event["endFrame"]-event["startFrame"] == 3600
        old, new = trace(step, onset), trace(x, onset)
        peaks = [max(abs(b-a) for a, b in zip(y, y[1:])) for y in (old, new)]
        assert peaks[0] > 1.4 and peaks[1] < .9
        assert abs(new[0]-start) < .1 and abs(new[10]-end) < .1
        assert all((b-a)*(end-start) > 0 for a, b in zip(new[3:8], new[4:9]))
        assert abs(db(x, onset, 480)-db(x, onset-480, 480)) < 1.5
        rows.append(dict(frame=event["startFrame"], stepMidi=old, slideMidi=new, peakStep=peaks))
        print(name, k, peaks, flush=True)
    return rows


def fricative_trace(audio, at, lower, french):
    # The 31-sample averages are centered. Only the estimator sees them.
    y = audio[at-1600:at+5700]
    for _ in range(2):
        y = [sum(y[i-15:i+16])/31 for i in range(15, len(y)-15)]
    # Period ranges for this score, including F3 in the lower part.
    lo, hi = ((158, 310) if french else (135, 245)) if lower else (
        (95, 181) if french else (92, 141))
    return trace(y, 1570, lo, hi)


def check_z(root, source, label, name, i, job, x):
    folder = root / ("fixed-z-"+name)
    if not i:
        melody = supported_lead(name)+["--nasal-slide"]
        melody.remove("--z-slide")
        run(source, folder, singer("compact-wide")+["--settle-entry", "--t-burst-balance"]+BREATH, routes={"voice.lead": melody},
            voice_choices={"voice.lead": lead_choices(source)}, strict=True, mix=True)
    else:
        folder = root / "fixed-z-extended"
    control, raw, _ = previous(folder, i)
    for field in ("sourceSha256", "notes", "phonemes", "tempos", "pitchCurves", "pcm"):
        assert control[field] == job[field]
    step = samples(raw)
    compare(root / (("lower" if i else name)+"-z-ab.wav"), [step, x])
    rows = []
    for k, start, duration, target in ((10, 85920, 2880, 60 if i else 69),
                                       (28, 193200, 3600, 53 if i else 62)):
        event, vowel = job["phonemes"][k:k+2]
        assert event["symbol"] == "z" and event["startFrame"] == start
        assert event["endFrame"] == vowel["startFrame"] == start+duration
        at = start-job["pcm"]["startFrame"]
        if k == 10:
            assert step[:at] == x[:at]
        old, new = [fricative_trace(y, at, i, k == 28) for y in (step, x)]
        peaks = [max(abs(b-a) for a, b in zip(y, y[1:])) for y in (old, new)]
        share = [band_share(y[at+960:at+1920]) for y in (step, x)]
        print(label, i, k, peaks, share, flush=True)
        assert peaks[1] < .7*peaks[0] and abs(new[-1]-target) < .1
        assert .7*share[0] < share[1] < 1.5*share[0] and share[1] > .08
        rows.append(dict(frame=start, stepMidi=old, slideMidi=new, peakStep=peaks, bandShare=share))
    return rows


def check_release(root, name, i, job, states, x):
    caps = dict(job["capabilities"])
    assert caps.pop("zReleaseLevel") and "-zblend2" in caps["engineId"]
    caps["engineId"] = caps["engineId"].replace("-zblend2", "-zblend")
    prior = render(job, caps, PROFILES[name])
    assert prior["checkpoints"] == states
    old = samples(base64.b64decode(prior["audio"]))
    end = job["phonemes"][10]["endFrame"]-job["pcm"]["startFrame"]
    # Only the final 30 ms of Japanese z should change in this score.
    assert old[:end-1440+1] == x[:end-1440+1] and old[end-1:] == x[end-1:]
    compare(root / (("lower" if i else name)+"-release-ab.wav"), [old, x])

    def peak(audio, width):
        # Adjacent RMS windows with all whole-millisecond alignments.
        w = width*48
        return max(db(audio, t, w)-db(audio, t-w, w)
                   for t in range(end-1536+w, end+288, 48))

    rows = []
    for width in (4, 5, 8, 10, 12):
        a, b = peak(old, width), peak(x, width)
        assert b < a
        rows.append(dict(ms=width, beforeDb=a, afterDb=b))
    print(name, i, "release", rows, flush=True)
    return rows


def check_velar(root, name, i, job, states, x):
    caps = dict(job["capabilities"])
    assert caps.pop("velarSupport") and "-velar-g2" in caps["engineId"]
    caps["engineId"] = caps["engineId"].replace("-velar-g2", "-velar-g")
    old = render(job, caps, PROFILES[name])
    assert old["checkpoints"] == states
    plain = samples(base64.b64decode(old["audio"]))
    event = job["phonemes"][12]
    assert (event["symbol"], event["startFrame"], event["endFrame"]) == ("ɡ", 93120, 96000)
    end = event["endFrame"]-job["pcm"]["startFrame"]
    start, burst = end-2880, end-G_RELEASE
    assert x[:start] == plain[:start] and x[end:] == plain[end:]
    if i:
        assert x == plain
    else:
        compare(root / (name+"-velar-ab.wav"), [plain, x])

    def measure(audio):
        # Middle 25 ms, half a semitone above the departing note.
        core = audio[start+720:start+1920]
        hz = 440*2**(((60 if i else 69)+.5-69)/12)
        return dict(closureDb=db(audio, start+720, 1200),
                    voiceRatio=fundamental(core, hz)/rms(core),
                    burstDb=db(audio, burst, 192),
                    jumpDb=db(audio, burst, 192)-db(audio, burst-192, 192))

    a, b = measure(plain), measure(x)
    assert b["voiceRatio"] > .9 and abs(a["voiceRatio"]-b["voiceRatio"]) < .01
    assert abs(b["burstDb"]-a["burstDb"]) < 1
    if not i:
        assert 4 < b["closureDb"]-a["closureDb"] < 5
        assert 5 < b["jumpDb"] < a["jumpDb"]-3
    print(name, i, "velar", a, b, flush=True)
    return dict(before=a, after=b)


def verify(root):
    source = wind()
    try:
        sing(source, root / "blocked", "compact", choices=False)
        raise AssertionError("unapproved substitution")
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 9
        assert [d["symbol"] for d in exc.report["voices"][0]["unsupported"]] == list("ɯɯɯɯɯɯyɛy")
        assert not exc.report["voices"][1]["unsupported"]
    native, limited, wide = demo(root)
    assert (root / "wind.ostf").read_bytes() == source
    changes = json.loads((root / "substitutions.json").read_bytes())
    assert not changes["before"] and not changes["wide"] and len(changes["after"]) == 9
    for d in changes["after"]:
        event = next(e for e in json.loads(source)["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
                     if e["id"] == d["eventId"])
        assert d["startFrame"] == frame(event["start"]) and d["endFrame"] == frame(event["start"]+event["duration"])
        assert d["candidateRank"] == 2 and d["requested"] == SUBSTITUTES[d["language"], d["source"]]
    for reports in (limited, wide):
        assert [r["mode"] for r in reports] == ["full", "reused"]
    matched_mix(root)
    original = previous(root / "before", 0)[0]
    backing = previous(root / "before", 1)
    tracks, metrics = {}, {}
    for label, name, i, reports in (("before", "extended", 0, native), ("after", "compact", 0, limited),
                                    ("wide", "compact-wide", 0, wide), ("before", "compact-wide", 1, native)):
        job, pcm, states = previous(root / label, i)
        assert not job["unsupported"] and not reports[i]["diagnostics"]
        if not i:
            assert previous(root / label, 1) == backing
            for key in ("sourceSha256", "notes", "units", "alignments", "pitchCurves", "pcm"):
                assert original[key] == job[key]
            for first, event, d in zip(original["phonemes"], job["phonemes"], reports[i]["ipaDecisions"], strict=True):
                assert first["symbol"] == d["source"] and event == dict(first, symbol=d["requested"])
        origin = job["pcm"]["startFrame"]
        x = samples(pcm)
        assert origin == 21600 and len(x) == 211680 and max(map(abs, x)) < 32767 and x[-1] == 0
        for start, stop in ((67200, 71520), (139200, 146400)):
            assert not any(x[start-origin:stop-origin])
        events = job["phonemes"]
        assert len(events) == 31 and events[-1]["symbol"] == "k"
        assert (events[-1]["startFrame"], events[-1]["endFrame"]) == (229200, 232800)
        for e in events:
            assert (e["startFrame"], e["endFrame"]) == (frame(e["start_tick"]-960), frame(e["end_tick"]-960))
            assert rms(x[e["startFrame"]-origin:e["endFrame"]-origin]) > 100
        for n, text in zip(job["notes"], IPA, strict=True):
            group = [e for e in events if e["resolvedNoteId"] == n["id"]]
            assert next(e for e in group if e["symbol"] in PROFILES[name])["startFrame"] == n["startFrame"]
            if i or label != "after":
                assert "".join(e["symbol"] for e in group) == text
        assert [(p["frame"], p["value"]) for p in job["pitchCurves"][0]["points"]] == [
            (48000, 0), (60000, 20), (63600, 25), (67200, 0)]
        errors, ratios = [], []
        for k in (0, 2, 4, 8, 10, 13, 14, 16, 17):
            note = job["notes"][k]
            hz = 440*2**((note["midi"]-69+(.2 if k == 4 else 0))/12)
            edge = note["startFrame"]-origin
            at = 60000-origin-1200 if k == 4 else edge+1400
            errors.append(abs(frequency(x, at, hz)-hz))
            if k in (13, 16):
                ratios.append(contrast(x, edge, hz))
        key = "lower" if i else label
        tracks[key] = x
        metrics[key] = dict(maxErrorHz=max(errors), highToLowDb=ratios)
        metrics[key]["velar"] = check_velar(root, name, i, job, states, x)
        metrics[key]["release"] = check_release(root, name, i, job, states, x)
        metrics[key]["z"] = check_z(root, source, label, name, i, job, x)
        if not i:
            metrics[key]["slide"] = check_slide(root, source, label, name, job, backing, x)
            baseline = root / ("plain-"+name)
            run(source, baseline, connected_singer("compact-wide"), routes={"voice.lead": connected_singer(name)},
                voice_choices={"voice.lead": lead_choices(source)}, strict=True, mix=True,
                reuse=root / label)
            old, raw, _ = previous(baseline, 0)
            assert old["phonemes"] == events and old["pcm"] == job["pcm"]
            assert previous(baseline, 1) == backing
            plain = samples(raw)
            assert plain[:events[23]["startFrame"]-origin] == x[:events[23]["startFrame"]-origin]
            compare(root / (name+"-nasal-ab.wav"), [plain, x])
            rows = []
            for k in (24, 26):
                assert events[k]["symbol"] == "m"
                at = events[k]["startFrame"]-origin
                # Adjacent 10 ms windows and the sustained nasal, before release.
                def levels(audio):
                    return [db(audio, at+offset, 480) for offset in (-480, 0, 1920)]
                a, b = levels(plain), levels(x)
                rows.append(dict(frame=at+origin, plain=a, supported=b))
                print(name, k, a, b, flush=True)
                assert abs(b[1]-b[0]) < abs(a[1]-a[0])
                assert b[2] > a[2]+3
            metrics[key]["nasalDbfs"] = rows
        print(key, errors, ratios, flush=True)
        assert max(errors) < .5
        for k in (10, 11, 12, 13, 20, 22, 24, 26, 28, 29, 30):
            first = states[k]["frame"]
            offset = first-origin
            shape = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], pcm=shape, phonemes=events[k:])
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
    for limited_db, full_db in zip(metrics["after"]["highToLowDb"], metrics["wide"]["highToLowDb"], strict=True):
        assert limited_db < 0 < full_db
    compare(root / "inventory-ab.wav", [tracks["after"], tracks["wide"]])
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] -= 2
    changed = encode(edited)
    modes = sing(changed, root / "partial", "compact", root / "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(changed, root / "fresh", "compact")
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
