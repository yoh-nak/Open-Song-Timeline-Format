"""Compare the same bilingual score with and without host-side accents."""
import json
from pathlib import Path
import sys

from accent_host import digest, project, sing
from ostf_sdk import SdkError
from ostf_sdk._offline_singing import _project_score
from check_phrase_v2 import compare, db, encode, previous, read_stem, samples
from first_hearing import command, score
from negotiate import UnsupportedPhonemes


def marked(index, intensity=1.):
    data = json.loads(score(index))
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        perf["techniques"] = []
        for i in (0, 5, 6):
            note = clip["notes"][i]
            weight = intensity if not v and i == 5 else .6
            perf["techniques"].append(dict(id="accent."+note["id"], kind="accent",
                targetNoteId=note["id"], start=note["start"], duration=note["duration"], intensity=weight))
    return encode(data)


def generate(root):
    root.mkdir(parents=True)
    for label, index, swap, intensity, reuse in (
            ("hand", 1, False, 1., None), ("swap", 1, True, 1., "hand"),
            ("wind", 0, False, 1., None), ("edit", 1, False, .25, "hand"),
            ("fresh", 1, False, .25, None)):
        source = marked(index, intensity)
        (root/f"{label}.ostf").write_bytes(source)
        lead, lower = ("compact", "extended") if swap else ("extended", "compact")
        reports = sing(source, root/label, command(lower)+["--phrase-level"],
                       {"voice.lead": command(lead)+["--phrase-level"]},
                       root/reuse/"dry" if reuse else None)
        modes = [r["mode"] for r in reports]
        print(label, modes, flush=True)
        assert modes == (["reused", "reused"] if label == "edit" else ["full", "full"])


def guards():
    try:
        _project_score(marked(1))
    except ValueError as exc:
        assert "unsupported vocal controls" in str(exc)
    else:
        raise AssertionError("ordinary projection must still reject techniques")
    for change in ({"kind": "fall"}, {"start": 1}, {"duration": 319}, {"intensity": True},
                   {"intensity": 1.01}, {"targetNoteId": "missing"}, "duplicate", "missing", "curve"):
        data = json.loads(marked(1))
        perf = data["tracks"][0]["clips"][0]["vocalPerformances"][0]
        first = perf["techniques"][0]
        if change == "duplicate":
            perf["techniques"].append(dict(first, id="another"))
        elif change == "missing":
            del first["intensity"]
        elif change == "curve":
            perf["pitchCurves"] = [dict(id="curve", targetNoteId=first["targetNoteId"], unit="cents",
                                        interpolation="linear", points=[dict(at=0, value=0)])]
        else:
            first.update(change)
        try:
            project(encode(data))
        except (ValueError, SdkError):
            continue
        raise AssertionError(change)


def probe(root):
    tone = [sys.executable, str(Path(__file__).with_name("tone.py"))]
    try:
        sing(marked(1), root/"blocked", tone)
    except UnsupportedPhonemes as exc:
        assert exc.report["blockedVoiceCount"] == 2
    else:
        raise AssertionError("timing probe must reject unsupported IPA")
    data = json.loads(marked(1))
    data["song"]["title"] = data["lyrics"]["phrases"][0]["text"] = "さ"*7
    for unit in data["lyrics"]["units"]:
        unit.update(text="さ", pronunciation="サ",
                    phonetics=[dict(language="ja", alphabet="ipa", symbols=["s", "a"])])
    for track in data["tracks"]:
        perf = track["clips"][0]["vocalPerformances"][0]
        for i, phone in enumerate(perf["phonemeEvents"]):
            phone["symbol"] = "sa"[i % 2]
    source = encode(data)
    (root/"timing.ostf").write_bytes(source)
    for name, engine in (("tone", tone), ("sung", command("extended"))):
        sing(source, root/name, engine)
    for v in (0, 1):
        a, b = [previous(root/name/"dry", v)[0] for name in ("tone", "sung")]
        assert all(a[k] == b[k] for k in ("sourceSha256", "notes", "phonemes", "pcm"))
        assert a["capabilities"]["timing"]["tailFrames"] == 0
        assert b["capabilities"]["timing"]["tailFrames"] == 480
        for name, extra in (("tone", 0), ("sung", 480)):
            assert len(read_stem(root/name/"mix.wav")) == a["pcm"]["frameCount"]+extra


def verify(root):
    for label in ("hand", "swap", "wind", "edit", "fresh"):
        folder = root/label
        source = (root/f"{label}.ostf").read_bytes()
        audit = json.loads((folder/"accents.json").read_bytes())
        assert audit["sourceSha256"] == digest(source)
        assert audit["drySourceSha256"] == digest(project(source)[0])
        for v, voice in enumerate(audit["voices"]):
            job, pcm, _ = previous(folder/"dry", v)
            assert job["sourceSha256"] == audit["drySourceSha256"] and job["voice"]["id"] == voice
            x, y = samples(pcm), read_stem(folder/f"{v}.wav")
            assert len(x) == len(y) == audit["pcm"]["frameCount"]
            cursor = 0
            for row in audit["accents"][voice]:
                start = row["startFrame"]-job["pcm"]["startFrame"]
                end = row["endFrame"]-job["pcm"]["startFrame"]
                assert x[cursor:start+240] == y[cursor:start+240]
                cursor = end-240
                assert row["gainDb"] == 2.5*row["technique"]["intensity"]
                level = db(y[start:end])-db(x[start:end])
                assert 0 < level < row["gainDb"]
                if v == 0:
                    print(label, row["eventId"], round(level, 3), flush=True)
            assert x[cursor:] == y[cursor:]
            target = folder/f"compare-{v}.wav"
            compare(target, (x, y))
            ab = read_stem(target)
            assert abs(db(ab[:len(x)])-db(ab[-len(y):])) < .001
    for name in ("0.wav", "1.wav", "mix.wav", "accents.json"):
        assert (root/"edit"/name).read_bytes() == (root/"fresh"/name).read_bytes()
    assert (root/"edit/1.wav").read_bytes() == (root/"hand/1.wav").read_bytes()
    assert (root/"edit/0.wav").read_bytes() != (root/"hand/0.wav").read_bytes()


if __name__ == "__main__":
    root = Path(sys.argv[1])
    guards()
    generate(root)
    verify(root)
    probe(root)
