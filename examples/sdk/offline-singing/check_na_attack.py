"""Compare /na/ at song start and after a 240 ms rest."""
import base64
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_bilingual_gaps import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_wave_lines import FLAGS, prepare
from continuous import PROFILES, render
from duet_preview import read_stem
from reuse import previous


def contrast(x, start, edge):
    return db(x[edge+480:edge+4320])-db(x[start+480:edge-720])


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    (output / "lines.ostf").write_bytes((root / "lines.ostf").read_bytes())
    for name in ("compact", "extended"):
        plain, revised = root / (name+"-old"), root / name
        for voice in (0, 1):
            control, before, old_states = previous(plain, voice)
            job, after, states = previous(revised, voice)
            assert old_states == states and control["pcm"] == job["pcm"]
            x, y = samples(before), samples(after)
            cursor = 0
            for index, start, edge in ((0, 0, 2400), (14, 98520, 101400)):
                assert [p["symbol"] for p in job["phonemes"][index:index+2]] == ["n", "a"]
                assert states[index]["frame"] == start+21600
                assert states[index+1]["frame"] == edge+21600
                assert x[cursor:start+100] == y[cursor:start+100]
                cursor = edge-1
                a, b = contrast(x, start, edge), contrast(y, start, edge)
                print(name, voice, start, round(a, 3), round(b, 3), flush=True)
                assert 1 < b < 3 and b > a+1.5
                if index:
                    part = suffix(job, states[index], index)
                    reply = render(part, job["capabilities"], PROFILES[name])
                    assert base64.b64decode(reply["audio"]) == after[2*start:]
                    assert reply["checkpoints"] == states[index:]
            assert x[cursor:] == y[cursor:]
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output / (name+"-"+label+".wav"), [read_stem(f / filename) for f in (plain, revised)])
    for i in (0, 1):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert (root / "edit/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    assert (root / "edit/mix.wav").read_bytes() != (root / "extended/mix.wav").read_bytes()


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        folder = Path(temp) / "stems"
        prepare(folder, base=FLAGS+["--s-sustain"], option="--na-attack")
        verify(folder, Path(sys.argv[1]))
