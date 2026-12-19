"""Compare seven vowel joins in a three-second multilingual line."""
import base64
import json
from math import log10
from pathlib import Path
import sys

from check_close_reattack import FLAGS
from check_high_join import level
from check_join import rms
from check_palatal_flow import compare, samples
from check_short_fall import falling_score
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import _mix_pcm, _mix_plan, _plan_voice, _project_score, _read_map, exchange
from reuse import render as reuse_render

OPTIONS = FLAGS+["--syllable-slide", "--vowel-blend", "--vowel-level", "--rest-entry-level"]


def line(edit=False):
    song = json.loads(falling_score(-7, 96))
    lyrics = song["lyrics"]
    clip = song["tracks"][0]["clips"][0]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    for n, symbol in enumerate("oeua", 6):
        unit, note = f"u.{n}", f"lead.{n}"
        lyrics["phrases"][0]["text"] += " "+symbol
        lyrics["units"].append(dict(id=unit, phraseId=lyrics["phrases"][0]["id"],
                                    text=symbol, pronunciation=symbol,
                                    phonetics=[dict(language="es", alphabet="ipa", symbols=[symbol])]))
        lyrics["alignments"].append(dict(id=f"link.lead.{n}", voiceId="voice.lead",
                                         noteIds=[note], unitIds=[unit]))
        clip["notes"].append(dict(id=note))
        phones.append(dict(id=f"a.lead.{n}", unitId=unit, noteId=note, alphabet="ipa", symbol=symbol))
    for i, midi in enumerate((68, 71, 67, 64, 69, 72, 65 if edit else 67, 64)):
        gate = dict(start=1920+i*360, duration=360)
        clip["notes"][2+i].update(pitch=midi, **gate)
        phones[4+i].update(gate)
    return encode(song)


def reversal(x, edge):
    values = []
    for t in range(-75, 1, 5):
        center = edge+48*t
        values.append(20*log10(rms(x[center-360:center+360])))
    return sum(abs(a-b) for a, b in zip(values, values[1:]))-abs(values[0]-values[-1])


def check(output, singer):
    cmd = singer+OPTIONS
    caps, policy = mapping(cmd)
    profile, rules = (COMPACT, _read_map(policy)) if singer == SMALL else (EXTENDED, {})
    requests, expansions = _project_score(line(), (), None, False)
    job, _ = _plan_voice(requests[0], caps, {}, rules, expansions, True, False)
    result = render(job, caps, profile)
    states = result["checkpoints"]
    control = render(job, dict(caps, vowelSlideLevel=False), profile)
    assert control["checkpoints"] == states
    origin = job["pcm"]["startFrame"]
    edges = [p["startFrame"]-origin for p in job["phonemes"][5:]]
    assert edges == [108000+18000*i-origin for i in range(1, 8)]
    pair = [samples(base64.b64decode(r["audio"])) for r in (control, result)]
    old, new = pair
    first = job["phonemes"][2]["startFrame"]-origin
    assert old[:first-3456] == new[:first-3456] and old[first-1] == new[first-1]
    left = first
    for edge, note in zip(edges, job["notes"][3:], strict=True):
        assert old[left:edge-3456] == new[left:edge-3456]
        assert old[edge-1] == new[edge-1]
        left = edge
        peak = max(range(-100, 101, 5), key=lambda c: level(new, edge+4800, note["midi"]+c/100))
        assert abs(peak) <= 15, (note["id"], peak)
    assert old[left:] == new[left:] and len(old) == len(new)
    rows = [[reversal(x, edge) for edge in edges] for x in pair]
    name = "compact" if singer == SMALL else "extended"
    for row in rows:
        print(name, [round(v, 2) for v in row], round(sum(row), 2), flush=True)
    assert sum(rows[1]) < .85*sum(rows[0])
    assert rows[1][-2] < rows[0][-2]
    for index in (9, 10):
        part = suffix(job, states[index], index)
        tail = render(part, caps, profile)
        assert tail["checkpoints"] == states[index:]
        assert samples(base64.b64decode(tail["audio"])) == new[states[index]["frame"]-origin:]
    compare(output/f"{name}.wav", [x[102000-origin:252000-origin] for x in pair])


def check_mix():
    engines = [(cmd, mapping(cmd)[0]) for cmd in (FULL+OPTIONS, FULL+FLAGS)]

    def mix(edit, prior=(None, None)):
        requests, exp = _project_score(line(edit), (), None, False)
        jobs = [(cmd, _plan_voice(req, caps, {}, {}, exp, True, False)[0])
                for req, (cmd, caps) in zip(requests, engines, strict=True)]
        results = [reuse_render(cmd, job, saved, exchange)
                   for (cmd, job), saved in zip(jobs, prior, strict=True)]
        saved = [(job, pcm, reply["checkpoints"]) for job, reply, pcm in results]
        return saved, _mix_pcm(_mix_plan(jobs), results), [reply["mode"] for _, reply, _ in results]

    base, original, _ = mix(False)
    edited, partial, modes = mix(True, base)
    print(modes, flush=True)
    assert modes == ["partial", "reused"] and edited[1][1] == base[1][1]
    fresh, reference, _ = mix(True)
    assert edited == fresh and partial == reference and original != partial


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    (folder/"line.ostf").write_bytes(line())
    for singer in (FULL, SMALL):
        check(folder, singer)
    check_mix()
