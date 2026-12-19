"""Check short IPA s and z without extending the consonant into either vowel."""
import base64
from copy import deepcopy
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_fricative_sh import pair
from check_fricative_z import fundamental, kaza
from check_join import rms
from check_palatal_flow import compare, samples
from check_sibilant import band_share
from check_stop_ending import suffix
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, supported_lead


def excerpt(job, states, ticks, midi):
    part = deepcopy(suffix(job, states[1], 1))
    left, consonant, right = part["phonemes"]
    left["endFrame"] = consonant["startFrame"] = 78000-50*ticks
    part["notes"][0]["midi"] = part["notes"][1]["midi"] = midi
    # Use a fresh, short vowel lead-in to a steady pitch for the meter.
    left["startFrame"] = consonant["startFrame"]-4800
    right["endFrame"] = 80400
    part.pop("resume")
    part["pcm"].update(startFrame=left["startFrame"], frameCount=7200+50*ticks)
    return part


def sweep(jobs, name):
    changes, voiced, quiet, bands = [], [], [], []
    for midi in (57, 65, 74):
        for ticks in (4, 12, 16, 20, 24, 48, 120):
            metrics = []
            for label in ("kasa", "kaza"):
                part = excerpt(*jobs[label], ticks, midi)
                caps = part["capabilities"]
                on = render(part, caps, PROFILES[name])
                off = render(part, dict(caps, briefS=False), PROFILES[name])
                assert on["checkpoints"] == off["checkpoints"]
                a, b = [samples(base64.b64decode(r["audio"])) for r in (off, on)]
                end = 4800+50*ticks
                assert a[:4800] == b[:4800] and a[end:] == b[end:]
                if label == "kaza" or ticks in (4, 48, 120):
                    assert a == b
                else:
                    changes.append(20*log10(rms(b[4800:end])/rms(a[4800:end])))
                if ticks >= 12:
                    body = b[4800:end]
                    hz = 440*2**((midi-69)/12)
                    (quiet if label == "kasa" else voiced).append(fundamental(body, hz)/rms(body))
                if ticks >= 20:
                    mid = (4800+end)//2
                    metrics.append(band_share(b[mid-480:mid+480]))
            if metrics:
                bands.append(metrics[0]-metrics[1])
    print(name, "dB", min(changes), max(changes), "f0/rms", max(quiet), min(voiced),
          "band gap", min(bands), flush=True)
    assert min(changes) > 0 and max(changes) < 4
    assert max(quiet) < min(voiced) and min(bands) > .25


def check(output, root):
    sources = {"kasa": pair("s", 12), "kaza": kaza(12)}
    for label, data in sources.items():
        (output/(label+".ostf")).write_bytes(data)
    for name in ("extended", "compact-wide", "compact"):
        cmd = supported_lead(name)+["--brief-s", "--z-balance"]

        def save(data, target, reuse=None):
            return run(data, root/target, connected_singer("compact-wide"),
                       routes={"voice.lead": cmd}, strict=True, mix=True,
                       reuse=root/reuse if reuse else None)

        jobs, clips = {}, {}
        for label, data in sources.items():
            save(data, name+label)
            job, pcm, states = previous(root/(name+label), 0)
            jobs[label] = job, states
            caps = job["capabilities"]
            assert caps["briefS"] and caps["zBalance"]
            assert [s["frame"] for s in states[:4]] == [21000, 24000, 77400, 78000]
            for index in (2, 3):
                part = suffix(job, states[index], index)
                answer = render(part, caps, PROFILES[name])
                assert base64.b64decode(answer["audio"]) == pcm[2*(states[index]["frame"]-21000):]
            control = render(job, dict(caps, briefS=False), PROFILES[name])
            old = samples(base64.b64decode(control["audio"]))
            new = clips[label] = samples(pcm)
            assert old[:56400] == new[:56400] and old[57000:] == new[57000:]
            if label == "kasa":
                compare(output/f"{name}-level.wav", (old, new))
                print(name, [20*log10(rms(x[56400:57000])/32768) for x in (old, new)], flush=True)
            else:
                assert old == new
        compare(output/f"{name}-contrast.wav", (clips["kasa"], clips["kaza"]))
        modes = save(sources["kaza"], name+"edit", name+"kasa")
        assert [m["mode"] for m in modes] == ["partial", "reused"]
        assert (root/(name+"edit")/"mix.wav").read_bytes() == (root/(name+"kaza")/"mix.wav").read_bytes()
        sweep(jobs, name)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
