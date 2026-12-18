"""Measure voiced IPA m, adjacent vowels and checkpoint reuse in a two-voice phrase."""
from copy import deepcopy
from pathlib import Path
import struct
import sys
import tempfile

from check_continuous import example
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_onset import example as onset
from check_sibilant import SHAPED
from check_voice_choices import encode
from negotiate import UnsupportedPhonemes, exchange, run
from ostf_sdk._singing_transport import _place, _prepare
from reuse import previous
from vowel_gaps import inspect_render

NASAL = SHAPED + ["--nasal-m"]


def phrase():
    score = example()
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "さあ前へ"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], ["さ", "あ", "ま", "え", "へ"],
                                     "サアマエエ", ["sa", "a", "ma", "e", "e"], strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
        for track in score["tracks"]:
            for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
                if event["unitId"] == unit["id"]:
                    event["symbol"] = ipa[0] if event["symbol"] == "s" else ipa[-1]
    for track in score["tracks"]:
        for note in track["clips"][0]["notes"]:
            note["pitch"] -= 5
    return score


def verify(root):
    score = phrase()
    source = encode(score)
    (root / "song.ostf").write_bytes(source)

    def save(label, data=source, lead=NASAL, prior=None, strict=True):
        return run(data, root / label, SHAPED, routes={"voice.lead": lead},
                   reuse=root / prior if prior else None, strict=strict, mix=True)

    try:
        save("blocked", lead=SHAPED)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "m"
    else:
        raise AssertionError("unadvertised m accepted")
    assert not (root / "blocked").exists()
    save("muted", lead=SHAPED, strict=False)
    reports = save("nasal", prior="muted")
    assert [r["mode"] for r in reports] == ["full", "reused"]
    job, pcm, states = previous(root / "nasal", 0)
    old = previous(root / "muted", 0)[0]
    assert job["capabilities"]["supportedIPA"] == old["capabilities"]["supportedIPA"] + ["m"]
    for key in ("notes", "pitchCurves", "sourceSha256", "phonemes", "units", "pcm"):
        assert job[key] == old[key]
    assert previous(root / "muted", 1) == previous(root / "nasal", 1)
    tracks = matched(root, ("muted", "nasal"))
    origin = job["pcm"]["startFrame"]
    m, vowel = job["phonemes"][3:5]
    assert m["startFrame"] == 102000 and m["endFrame"] == vowel["startFrame"] == 108000
    a, b = m["startFrame"] - origin, m["endFrame"] - origin
    assert not any(tracks["muted"][a:b])
    x = tracks["nasal"]
    hz = pitch(x, a+960, frames=2880)
    metrics = dict(nasalHz=hz, nasalRms=rms(x[a+600:b-1200]), vowelRms=rms(x[b+2400:b+6600]),
                   firstJoinDelta=abs(x[a]-x[a-1]), secondJoinDelta=abs(x[b]-x[b-1]))
    print(metrics)
    assert abs(hz - 392) < .5
    assert 0 < metrics["nasalRms"] < metrics["vowelRms"]
    assert not any(v["gaps"] for v in inspect_render(root / "nasal")["voices"])
    (root / "metrics.json").write_bytes(encode(metrics))

    for index in (3, 4):
        start = states[index]["frame"]
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-(start-origin))
        context = _prepare(dict(job, resume=states[index], pcm=shape, phonemes=job["phonemes"][index:]),
                           job["capabilities"])
        assert _place(context, exchange(NASAL, context)) == pcm[2*(start-origin):]
    edited = deepcopy(score)
    edited["tracks"][0]["clips"][0]["notes"][2]["pitch"] += 2
    updates = save("partial", encode(edited), prior="nasal")
    save("full", encode(edited))
    assert [r["mode"] for r in updates] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "full", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "full/mix.wav").read_bytes()

    compact = COMPACT + ["--glottal", "--nasal-m"]
    save("compact", lead=compact)
    assert previous(root / "compact", 0)[0]["capabilities"]["timing"]["lookaheadFrames"] == 1440
    # A four-tick onset at the slower tempo lasts only 200 frames.
    brief = onset(4)
    unit = brief["lyrics"]["units"][1]
    unit.update(text="む", pronunciation="ム")
    unit["phonetics"][0]["symbols"] = ["m", "u"]
    brief["lyrics"]["phrases"][0]["text"] = "さむ"
    events = brief["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[2]["symbol"] = "m"
    save("brief", encode(brief))
    short, audio, _ = previous(root / "brief", 0)
    edge = 78000 - short["pcm"]["startFrame"]
    assert short["phonemes"][2]["startFrame"] == 77800
    assert any(audio[2*(edge-200):2*edge])
    events[2]["duration"] -= 1
    save("gap", encode(brief))
    _, separated, points = previous(root / "gap", 0)
    assert not any(separated[2*(edge-50):2*edge])
    assert points[-1]["state"] == points[0]["state"]
    assert audio[2*edge:2*(edge+240)] != separated[2*edge:2*(edge+240)]
    print("m supported on two singers, strict refusal on legacy, checkpoints and incremental mix exact")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
