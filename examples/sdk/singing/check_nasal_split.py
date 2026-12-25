"""Test split kana nasals and pitch glides against whole-note PCM."""
import json
from pathlib import Path
import sys

from check_nasal_context import (walk, expressive, write_audio, validate_core_vocal_references,
                                 PreviewSession, _plan, _render, _render_frames)


def split(ticks, *, delta=0, explicit=False, gap=0):
    doc = json.loads(walk(explicit))
    notes = doc["tracks"][0]["clips"][0]["notes"]
    for index in (5, 1):
        note = notes[index]
        group = doc["lyrics"]["alignments"][index]
        assert group["noteIds"] == [note["id"]]
        note["duration"] -= sum(ticks) + gap
        start = note["start"] + note["duration"] + gap
        for j, duration in enumerate(ticks, 1):
            key = note["id"] + ".part" + str(j)
            notes.insert(index+j, dict(note, id=key, start=start, duration=duration,
                                       pitch=note["pitch"] + delta*j))
            group["noteIds"].append(key)
            start += duration
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def plan(source):
    return expressive(_plan(source, ["lead"]))


def check(directory=None):
    for singer in ("warm", "bright"):
        cast = {"lead": singer}
        whole = plan(walk())
        reference = _render(whole, cast)
        for ticks in [(48,), (420,), (48,48)]:
            divided = plan(split(ticks))
            frozen = json.dumps(divided)
            pcm = _render(divided, cast)
            assert json.dumps(divided) == frozen
            assert len(divided["events"]) == 8 + 2*len(ticks)
            assert pcm == reference, (singer, ticks, sum(x!=y for x,y in zip(pcm,reference)))
            print(singer, ticks, "identical", len(pcm))
        assert _render(plan(split((48,), explicit=True)), cast) == _render(plan(walk(True)), cast)
        gap = plan(split((48,), gap=48))
        assert not gap["events"][2].get("nasalContinuation")
        assert not any(_render(gap, cast)[13500:14250])
        session = PreviewSession()
        controls = dict(vibrato=whole["previewVibrato"], breath=whole["previewBreath"],
                        dynamics=whole["previewDynamics"])
        base, _ = session.render(walk(), cast, **controls)
        repeated, report = session.render(split((48,48)), cast, **controls)
        assert repeated == base and report["windows"] == []
        for delta in (-3, 3):
            raw = split((48,48), delta=delta)
            glide = plan(raw)
            pcm = _render(glide, cast)
            fixed = _render(plan(split((48,48), delta=delta, explicit=True)), cast)
            cursor = 0
            for end in [15000,60000]:
                start = end-1920
                assert pcm[cursor:start] == fixed[cursor:start]
                assert all(pcm[a:b] != fixed[a:b] for a,b in
                           [(start,end-1500),(end-1500,end-750),(end-750,end)])
                assert _render_frames(glide,cast,start+250,2010) == pcm[start+250:start+2260]
                cursor = end
            assert pcm[cursor:] == fixed[cursor:]
            result, report = session.render(raw, cast, **controls)
            assert report["windows"] and result == _render(dict(glide, independentAttacks=True),cast)
        if directory:
            directory.mkdir(exist_ok=True, parents=True)
            (directory/"split.ostf").write_bytes(split((48,48)))
            (directory/"rising.ostf").write_bytes(raw)
            write_audio(directory/(singer+"-split.wav"), reference)
            write_audio(directory/(singer+"-rising.wav"), pcm)
    print("PASS subdivisions, glides, rest, fixed IPA, windows, edits and original note identities")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
