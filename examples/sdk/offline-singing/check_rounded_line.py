"""Direct rounded-vowel route and high, brief close-vowel measurements."""
import base64
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_unison_core import unison
from check_vowel_core import spectrum
from check_vowel_line import line
from continuous import COMPACT_WIDE, render
from mixed_entries import line_route, mapping, sing_line
from negotiate import _plan_voice, _project_score
from reuse import previous


def probe(midi, ticks, caps):
    requests, expansions = _project_score(unison(midi, ticks), (), None, False)
    job, _ = _plan_voice(requests[0], caps, {}, {}, expansions, True, False)
    hz = 440*2**((midi-69)/12)
    phone = job["phonemes"][5]
    start = phone["startFrame"]
    width = ticks*50

    def pcm(part, settings):
        return samples(base64.b64decode(render(part, settings, COMPACT_WIDE)["audio"]))

    # Isolated sustained reference at the same pitch and analysis width.
    for symbol in "iyu":
        held = dict(phone, symbol=symbol, endFrame=start+12000)
        note = dict(job["notes"][3], endFrame=start+12000)
        reference = dict(job, notes=[note], phonemes=[held],
                         pcm=dict(job["pcm"], startFrame=start, frameCount=12000))
        target = spectrum(pcm(reference, caps)[4800-width//2:4800+width//2], hz, width)
        # Renderer-only probes replace the central sound in a connected triplet.
        phones = job["phonemes"][3:7]
        phones[2] = dict(phone, symbol=symbol)
        part = dict(job, phonemes=phones, pcm=dict(job["pcm"], startFrame=102000,
                                                 frameCount=phones[-1]["endFrame"]-102000))
        pair = [pcm(part, settings) for settings in (dict(caps, briefCoreSupport=False), caps)]
        if ticks == 48 or midi <= 72:
            assert pair[0] == pair[1]
            continue
        at = start-102000
        distances = [math.dist(spectrum(x[at:at+width], hz, width), target) for x in pair]
        print(midi, symbol, *(round(d, 3) for d in distances), flush=True)
        assert distances[1] < distances[0]
        assert max(map(abs, pair[1])) < 32767


def check(output, root):
    source = line()
    (output/"line.ostf").write_bytes(source)
    sing_line(source, root/"compact", "compact")
    reports = sing_line(source, root/"direct", "compact-wide", root/"compact")
    assert [r["mode"] for r in reports] == ["full", "reused"]
    mapped, old, _ = previous(root/"compact", 0)
    job, data, states = previous(root/"direct", 0)
    assert [p["symbol"] for p in mapped["phonemes"][4:7]] == ["i"]*3
    assert [p["symbol"] for p in job["phonemes"][4:7]] == ["i", "y", "i"]
    assert not job["unsupported"] and not job["capabilities"].get("reattackEvents")
    for key in ("sourceSha256", "notes", "units", "tempos", "pitchCurves", "pcm"):
        assert mapped[key] == job[key]
    assert previous(root/"compact", 1)[1] == previous(root/"direct", 1)[1]
    origin = job["pcm"]["startFrame"]
    for i in (5, 6):
        tail = render(suffix(job, states[i], i), job["capabilities"], COMPACT_WIDE)
        assert base64.b64decode(tail["audio"]) == data[2*(states[i]["frame"]-origin):]
        assert tail["checkpoints"] == states[i:]
    compare(output/"line.wav", [samples(p)[102000-origin:174000-origin] for p in (old, data)])
    modes = sing_line(line(True), root/"edit", "compact-wide", root/"direct")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing_line(line(True), root/"fresh", "compact-wide")
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert data != previous(root/"edit", 0)[1]


def brief(output):
    score = unison(76, 24)
    (output/"brief.ostf").write_bytes(score)
    requests, expansions = _project_score(score, (), None, False)
    cmd, policy = line_route(requests[0], "compact-wide")
    assert policy is None
    caps, _ = mapping(cmd)
    # Isolate the support depth from the later equal-pitch handoff.
    caps = dict(caps, briefCoreJoin=False, backVowelJoin=False)
    for midi in (72, 74, 76, 79):
        probe(midi, 24, caps)
    probe(76, 48, caps)
    job, _ = _plan_voice(requests[0], caps, {}, {}, expansions, True, False)
    pair = []
    for settings in (dict(caps, briefCoreSupport=False), caps):
        result = render(job, settings, COMPACT_WIDE)
        data = base64.b64decode(result["audio"])
        states = result["checkpoints"]
        edge = states[5]["frame"]-job["pcm"]["startFrame"]
        tail = render(suffix(job, states[5], 5), settings, COMPACT_WIDE)
        assert base64.b64decode(tail["audio"]) == data[2*edge:]
        assert tail["checkpoints"] == states[5:]
        pair.append(samples(data)[edge-14400:edge+14400])
    assert pair[0][:14400] == pair[1][:14400] and pair[0] != pair[1]
    compare(output/"brief.wav", pair)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    brief(folder)
    with TemporaryDirectory() as temp:
        check(folder, Path(temp))
