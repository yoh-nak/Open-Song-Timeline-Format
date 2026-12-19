"""Select one sustained unison take without changing either vibrato clock."""
import json
import math
from pathlib import Path
import sys

from check_evolving_vibrato import COMPACT, EVOLVE, EXTENDED, POLICY
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_vibrato_duet import duet, measure, mix
from check_voice_choices import encode
from duet_preview import save
from unison_balance import band_levels, band_shift, held_span, interference
from unison_mix import select, settings
from negotiate import run
from reuse import previous


def render_take(root, label, source, rate, phase, prior=None, *, choices=None):
    options = [] if rate == "auto" else ["--vibrato-rate", rate]
    if phase:
        options += ["--pulse-phase", str(phase)]
    if choices is None:
        choices = (root / "mi.json").read_bytes()
    reports = run(source, root / label, COMPACT+EVOLVE+options,
                  routes={"voice.lead": EXTENDED+EVOLVE}, strict=True, mix=True,
                  ipa_choices=choices, reuse=prior)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    (root / "mi.json").write_bytes(encode(policy))
    source = duet(67)
    (root / "unison.ostf").write_bytes(source)
    control = duet(64)
    (root / "third.ostf").write_bytes(control)
    render_take(root, "third", control, "auto", 0)
    for rate in ("auto", "4.9", "5.75"):
        for k in range(4):
            prior = root / "auto-0" if k or rate != "auto" else None
            modes = render_take(root, f"{rate}-{k}", source, rate, k/4, prior)
            assert modes == ["reused" if prior else "full", "full"]


def edit_test(root):
    folders = [root / f"5.75-{k}" for k in range(4)]
    i, rows = select(folders)
    edit = duet(67, 69)
    (root / "edit.ostf").write_bytes(edit)
    for label, prior in (("partial", folders[i]), ("fresh", None)):
        modes = render_take(root, label, edit, "5.75", rows[i]["phase"], prior)
        assert modes == (["partial", "reused"] if prior else ["full", "full"])


def verify(root):
    assert select([root / "third"]) == (0, [])
    assert select([root / "partial"]) == (0, [])
    try:
        select([root / "auto-0", root / "4.9-2"])
    except ValueError as error:
        assert "incompatible" in str(error)
    else:
        raise AssertionError("mixed vibrato settings")
    results = {}
    for rate in ("auto", "4.9", "5.75"):
        folders = [root / f"{rate}-{k}" for k in range(4)]
        i, scores = select(folders)
        assert i == 2 and scores[i]["windows"] == 197
        assert scores[i]["spread"] < scores[0]["spread"]-3
        assert scores[i]["deviation"] < .6*scores[0]["deviation"]
        pair = [folders[0], folders[i]]
        original, chosen = [measure(f, 67) for f in pair]
        for key, limit in (("rates", .01), ("tuning", .05), ("pitchSD", .05)):
            assert abs(original[key][1]-chosen[key][1]) < limit
        assert max(map(abs, chosen["tuning"])) < 1
        positions = []
        for f in pair:
            assert previous(f, 0) == previous(folders[0], 0)
            job, raw, _ = previous(f, 1)
            assert [t["bpm"] for t in job["tempos"]] == [120, 60]
            positions.append(pulse_positions(job, raw, "compact"))
        assert len(positions[0]) == 132480
        assert positions[1] == [(v+scores[i]["phase"]) % 1 for v in positions[0]]
        before, after = [mix(f) for f in pair]
        protected = save(pair[1], vowels_only=True)
        assert tuple(protected[:3000]) == after[:3000]
        assert tuple(protected[-11040:]) == after[-11040:]
        lead = samples(previous(pair[1], 0)[1])
        low = samples(previous(pair[1], 1)[1])
        assert after == tuple((x+y)//2 for x, y in zip(lead, low, strict=True))
        levels = [20*math.log10(sum(v*v for v in protected[a:a+1920])**.5)
                  for a in range(27000, 121081, 480)]
        spread = max(levels)-min(levels)
        assert spread < scores[i]["spread"]
        compare(root / (rate+".wav"), [before, after])
        compare(root / (rate+"-preview.wav"), [after, protected])
        print(rate, scores[0]["spread"], scores[i]["spread"], spread, flush=True)
        results[rate] = dict(folder=folders[i].name, candidates=scores, previewSpread=spread,
                             original=original, selected=chosen)
    for i in range(2):
        assert previous(root / "partial", i) == previous(root / "fresh", i)
    assert mix(root / "partial") == mix(root / "fresh")
    assert save(root / "partial", vowels_only=True) == save(root / "fresh", vowels_only=True)
    (root / "selection.json").write_bytes(encode(results))


if __name__ == "__main__":
    selectors = ("--select", "--select-balanced")
    if len(sys.argv) >= 3 and sys.argv[1] in selectors:
        folders = list(map(Path, sys.argv[2:]))
        index, scores = select(folders, protect_bands=sys.argv[1] == "--select-balanced")
        print(json.dumps(dict(index=index, eligible=bool(scores), candidates=scores)))
    elif len(sys.argv) == 2 and sys.argv[1] not in selectors:
        destination = Path(sys.argv[1])
        prepare(destination)
        edit_test(destination)
        verify(destination)
    else:
        sys.exit("expected OUTPUT_DIRECTORY or (--select | --select-balanced) BASE_DIRECTORY [CANDIDATE_DIRECTORY ...]")
