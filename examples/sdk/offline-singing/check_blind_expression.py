"""Check presentation and decoding. All artificial answers stay in memory."""
import base64
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import wave

from blind_expression import CASES, generate, rms, samples, summarize
from blind_turn import page
from check_blind_turn import check_page


def verify(root):
    sheet = json.loads((root/"listen/responses.json").read_bytes())
    key = json.loads((root/"key.json").read_bytes())["pairs"]
    html = (root/"compare.html").read_text(encoding="utf-8")
    data = json.loads(html.split('id="trials">', 1)[1].split("</script>", 1)[0])
    assert len(data) == len(CASES) == 8
    assert sum(r["order"][0] == "base" for r in key) == 4
    assert {r["frames"] for r in key} == {65280, 66560, 87480}
    for item, response, row in zip(data, sheet, key, strict=True):
        assert set(item) == {"A", "B", "response"} and item["response"] == response
        assert all(v is None for k, v in response.items() if k not in ("file", "wavSha256"))
        values = []
        for i, side in enumerate("AB"):
            with wave.open(io.BytesIO(base64.b64decode(item[side], validate=True))) as stream:
                assert stream.getparams()[:4] == (1, 2, 48000, row["frames"])
                clip = stream.readframes(row["frames"])
                assert hashlib.sha256(clip).hexdigest() == row["pcmSha256"][i]
                values.append(rms(samples(clip)))
        assert abs(values[0]-values[1]) < 1 and min(values) > 0
    blank = summarize(root, sheet)
    assert blank["preferences"]["unanswered"] == 8 and blank["meanPairedDifference"] is None
    assert blank["transcriptions"] == {"base": 0, "revised": 0}
    mock = deepcopy(sheet)
    for i in range(2):
        side = "AB"[key[i]["order"].index("revised")]
        mock[i].update(preference=side, **{"heard"+side: "test", "naturalness"+side: 4})
    mock[0]["naturalness"+"AB"[key[0]["order"].index("base")]] = 2
    mock[2]["preference"] = "tie"
    result = summarize(root, mock[::-1])
    assert result["preferences"] == dict(base=0, revised=2, tie=1, unanswered=5)
    assert result["pairedRatings"] == 1 and result["meanPairedDifference"] == 2
    assert result["transcriptions"] == dict(base=0, revised=2)
    for change in (dict(naturalnessA=True), dict(naturalnessA=6), dict(file="02.wav"),
                   dict(wavSha256="wrong"), dict(heardB=2), dict(preference="unknown")):
        try:
            summarize(root, [dict(sheet[0], **change), *sheet[1:]])
        except ValueError:
            continue
        raise AssertionError(change)
    print("8 blind pairs, 16 matching clips, blank responses and in-memory decoding checks passed")


def legacy():
    # Keep the original fixed-length page path covered.
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        (root/"listen").mkdir()
        path = root/"listen/01.wav"
        with wave.open(str(path), "wb") as out:
            out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            out.writeframes(bytes(2*442560))
        page(root, [1])
        html = (root/"compare.html").read_text(encoding="utf-8")
        data = json.loads(html.split('id="trials">', 1)[1].split("</script>", 1)[0])
        (root/"listen/responses.json").write_text(json.dumps([data[0]["response"]]), encoding="utf-8")
        check_page(root, [1])


if __name__ == "__main__":
    legacy()
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)/"study"
            generate(root, 41)
            verify(root)
