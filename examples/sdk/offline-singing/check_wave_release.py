"""Japanese and Spanish in one breath, with a nasal release across the language change."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_linked_nasals import FLAGS, song as linked, steps
from check_low_ni import cycle_steps
from check_mapping import COMPACT, EXTENDED
from duet_preview import read_stem
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

BASE = FLAGS+["--oral-opening", "--mi-opening", "--ni-opening", "--low-ni-opening",
              "--soft-s", "--soft-onset", "--sibilant", "--s-release"]
IPA = "na mi no ne me me se".split()


def song():
    data = json.loads(linked())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "なみのね、me mece"
    lyrics["units"].append(deepcopy(lyrics["units"][-1]))
    for i, (unit, text, reading) in enumerate(zip(lyrics["units"], list("なみのね")+["me", "me", "ce"],
                                                  list("ナミノネ")+["me", "me", "se"], strict=True)):
        unit.update(id=f"unit.{i}", text=text, pronunciation=reading,
                    phonetics=[dict(language="ja" if i < 4 else "es", alphabet="ipa", symbols=list(IPA[i]))])
    for track in data["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip["duration"] += 320
        key = track["id"]+".6"
        clip["notes"].append(dict(clip["notes"][-1], id=key, start=1920, pitch=clip["notes"][-1]["pitch"]-2))
        perf["noteIds"].append(key)
        lyrics["alignments"].append(dict(id="link."+key, voiceId=perf["voiceId"],
                                         noteIds=[key], unitIds=["unit.6"]))
        phones = perf["phonemeEvents"]
        phones[-1]["duration"] -= 96
        for k, phone in enumerate(phones[-2:]):
            phones.append(dict(phone, id=f"{key}.p{k}", unitId="unit.6", noteId=key,
                               start=phone["start"]+320, duration=320 if k else 96))
        for phone, symbol in zip(phones, "".join(IPA), strict=True):
            phone["symbol"] = symbol
    return encode(data)


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    original = song()
    (root / "wave.ostf").write_bytes(original)
    data = json.loads(original)
    data["tracks"][0]["clips"][0]["notes"][5]["pitch"] -= 2
    edited = encode(data)
    (root / "edit.ostf").write_bytes(edited)
    for label, lead, lower, prior in (
            ("compact-old", COMPACT, COMPACT, None), ("compact", COMPACT, COMPACT, None),
            ("extended-old", EXTENDED, EXTENDED, None), ("extended", EXTENDED, EXTENDED, None),
            ("switch", EXTENDED, COMPACT, "compact"), ("edit", EXTENDED, COMPACT, "switch"),
            ("fresh", EXTENDED, COMPACT, None)):
        flags = BASE+([] if label.endswith("-old") else ["--mid-front-opening"])
        reports = run(edited if label in ("edit", "fresh") else original, root / label, lower+flags,
                      routes={"voice.lead": lead+flags}, strict=True, mix=True,
                      reuse=root / prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(label, modes, flush=True)
        assert modes == {"switch": ["full", "reused"], "edit": ["partial", "reused"]}.get(label, ["full", "full"])


def verify(root):
    assert (root / "wave.ostf").read_bytes() == song()
    assert json.loads((root / "edit.ostf").read_bytes())["tracks"][0]["clips"][0]["notes"][5]["pitch"] == 62
    for index, expected in enumerate(("extended", "compact")):
        assert previous(root / "switch", index) == previous(root / expected, index)
        assert previous(root / "edit", index) == previous(root / "fresh", index)
    assert (root / "edit/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    assert (root / "edit/mix.wav").read_bytes() != (root / "switch/mix.wav").read_bytes()
    for name in ("compact", "extended"):
        old, new = root / (name+"-old"), root / name
        for voice in (0, 1):
            # Metric helpers use the renderer order (job, checkpoints, PCM).
            def rendered(folder):
                request, audio, points = previous(folder, voice)
                return request, points, audio

            before, after = rendered(old), rendered(new)
            job, states, raw = after
            for key in ("phonemes", "notes", "units", "alignments", "tempos", "pcm", "sourceSha256"):
                assert job[key] == before[0][key]
            assert [u["phonetics"][0]["language"] for u in job["units"]] == ["ja"]*4+["es"]*3
            assert "".join(p["symbol"] for p in job["phonemes"]) == "".join(IPA)
            assert [p["startFrame"] for p in job["phonemes"]] == [
                21600, 24000, 29600, 32000, 37600, 40000, 45600, 48000, 54720, 57600, 64320, 67200, 73920, 76800]
            assert [t["bpm"] for t in job["tempos"]] == [120, 100]
            assert len(raw) == 2*65280 and job["pcm"]["startFrame"] == 21600
            assert job["pcm"]["frameCount"] == 64800 and job["capabilities"]["timing"]["tailFrames"] == 480
            phases = pulse_positions(job, raw, name)
            assert phases == pulse_positions(before[0], before[2], name)
            assert len(phases) == 65280
            x, y = samples(before[2]), samples(raw)
            assert x[:24768] == y[:24768]
            residual = max(abs(a-b) for a, b in zip(x[52320:], y[52320:]))
            assert residual <= 3
            fixed_old, fixed_new = steps(before)[3:6], steps(after)[3:6]
            print(name, voice, "5 ms", fixed_old, fixed_new, "residual", residual, flush=True)
            if voice == 0:
                assert all(b < a for a, b in zip(fixed_old, fixed_new))
            else:
                # Fixed windows can split the stronger cycles of the low /ne/.
                assert fixed_new[0] < fixed_old[0]+1.1
            for index in (7, 9, 11):
                edge = job["phonemes"][index]["startFrame"]-21600
                a, b = (cycle_steps(pcm, phases, edge) for pcm in (before[2], raw))
                assert all(v < u for u, v in zip(a, b, strict=True))
                assert states[index]["frame"] == edge+21600
                reply = render(suffix(job, states[index], index), job["capabilities"], PROFILES[name])
                assert base64.b64decode(reply["audio"]) == raw[2*edge:]
                assert reply["checkpoints"] == states[index:]
        for stem, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(root / (name+"-"+stem+".wav"), [read_stem(folder / filename) for folder in (old, new)])


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
