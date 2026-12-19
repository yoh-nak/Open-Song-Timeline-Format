"""Validate all embedded clips and exercise preference decoding in memory."""
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import wave

from blind_phase import CASES, FRAMES, PAIRS, results
from check_blind_turn import check_page
from check_join import rms
from check_palatal_flow import samples


def verify(root):
    check_page(root, CASES, frames=FRAMES)
    sheet = json.loads((root/"listen/responses.json").read_bytes())
    pairs = json.loads((root/"key.json").read_bytes())["pairs"]
    blank = results(root, sheet)
    assert len(blank["trials"]) == 6 and len(blank["controls"]) == 2
    assert all(r["preference"] == "unanswered" for r in blank["trials"])
    mock = deepcopy(sheet)
    expected = {}
    for item, row in zip(pairs, mock, strict=True):
        assert all(v is None for k, v in row.items() if k not in ("file", "wavSha256"))
        with wave.open(str(root/"listen"/item["file"]), "rb") as wav:
            a = samples(wav.readframes(FRAMES))
            assert wav.readframes(24000) == bytes(48000)
            b = samples(wav.readframes(FRAMES))
        assert abs(20*math.log10(rms(a)/rms(b))) < .001
        assert (a == b) == (item["part"] == "control")
        row.update(preference="A", naturalnessA=4, naturalnessB=3)
        expected[row["file"]] = PAIRS[item["part"]][int(item["order"][0] == "revised")]
    decoded = results(root, mock[::-1])
    for trial in decoded["trials"]:
        assert trial["preference"] == expected[trial["file"]]
        assert next(t for t in trial["takes"] if t["degrees"] == trial["preference"])["naturalness"] == 4
    mock[0]["wavSha256"] = "0"*64
    try:
        results(root, mock)
    except ValueError:
        pass
    else:
        raise AssertionError("wrong audio binding accepted")
    metrics = json.loads((root/"intervals.json").read_bytes())
    for name in ("compact", "extended"):
        by_phase = {m["degrees"]: m for m in metrics if m["lower"] == name}
        assert set(by_phase) == {-60, 0, 60}
        for field in ("intervalSdCents", "intervalPeakCents"):
            assert by_phase[0][field] < by_phase[60][field] < by_phase[-60][field]
        assert all(abs(r["intervalMeanCents"]) < 1 for r in by_phase.values())


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
