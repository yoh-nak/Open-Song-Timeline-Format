"""Check anonymous ni trials. Only the in-memory test uses simulated answers."""
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import wave

from blind_ni import CASES, CONTROLS, results
from check_blind_turn import check_page
from check_join import rms
from check_palatal_flow import samples


def verify(root):
    sheet = json.loads((root/"listen/responses.json").read_bytes())
    key = json.loads((root/"key.json").read_bytes())["pairs"]
    assert len(key) == len(sheet) == len(CASES) == 8
    check_page(root, CASES, frames={r["file"]: r["frames"] for r in key})
    first = {True: 0, False: 0}
    mock = deepcopy(sheet)
    for row, answer in zip(key, mock, strict=True):
        assert all(v is None for k, v in answer.items() if k not in ("file", "wavSha256"))
        control = (row["profile"], row["part"]) in CONTROLS
        first[control] += row["order"][0] == "base"
        n = row["frames"]
        assert n == (355929 if row["part"] == "high-harmony" else 360292)
        with wave.open(str(root/"listen"/row["file"]), "rb") as stream:
            a = stream.readframes(n)
            assert stream.readframes(24000) == bytes(48000)
            b = stream.readframes(n)
        assert (a == b) == control
        assert abs(20*math.log10(rms(samples(a))/rms(samples(b)))) < .001
        side = "AB"[row["order"].index("revised")]
        if control:
            answer.update(preference="A", naturalnessA=5, naturalnessB=1, heardA="test")
        else:
            answer.update(preference=side, **{"naturalness"+side: 4,
                                             "naturalness"+("B" if side == "A" else "A"): 3})
    assert first == {False: 3, True: 1}
    blank = results(root, sheet)
    assert blank["preferences"]["unanswered"] == 6 and blank["meanPairedDifference"] is None
    assert len(blank["controls"]) == 2
    decoded = results(root, mock[::-1])
    assert decoded["preferences"] == dict(base=0, revised=6, tie=0, unanswered=0)
    assert decoded["pairedRatings"] == 6 and decoded["meanPairedDifference"] == 1
    assert decoded["transcriptions"] == dict(base=0, revised=0)
    assert len(decoded["controls"]) == 2 and all(c["preference"] == "A" for c in decoded["controls"])
    try:
        results(root, [dict(sheet[0], wavSha256="wrong"), *sheet[1:]])
    except ValueError as error:
        assert "does not match audio" in str(error)
    else:
        raise AssertionError("accepted unrelated audio")
    print("16 embedded clips, 6 active pairs, 2 independent controls, no human answers")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
