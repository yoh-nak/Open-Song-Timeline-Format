"""Verify phrase-wide phase selection using the same paired offline receipts."""
import json
from pathlib import Path
import sys

from check_short_unison import WORDS, command, compare, encode, read_stem, run, save, unison
from unison_mix import choose_short, write_mix


def shifted(root):
    # An independent lead offset prevents a fixed preference for phase zero.
    data = unison("e", 240)
    flags = ["--phrase-contour", "--long-air-blend", "--brief-h"]
    for q in range(4):
        options = ["--pulse-phase", str(q/4)] if q else []
        run(data, root/str(q), command("compact")+flags+options,
            routes={"voice.lead": command("extended")+flags+["--pulse-phase", "0.25"]},
            strict=True, mix=True, reuse=root/"0" if q else None)
        save(root/str(q), short_unison=True)


def check(folder, destination, phase):
    order = [(phase+2)%4, (phase+1)%4, (phase+3)%4, phase]
    folders = [folder/str(q) for q in order]
    report = write_mix(destination, folders, short=True)
    assert json.loads((destination/"unison.json").read_bytes()) == report
    rows = report["candidates"]
    assert report["mode"] == "selected" and report["index"] == 3
    initial, selected = rows[0], rows[3]
    assert initial["cancellations"] and not selected["cancellations"]
    assert selected["minimumRatio"] > initial["minimumRatio"]
    assert report["lowerRequestId"] == selected["requestId"]
    assert selected["phase"] == phase/4
    expected = read_stem(folders[3]/"short-unison.wav")
    assert read_stem(destination/"unison.wav") == expected
    baseline = read_stem(folders[0]/"short-unison.wav")
    assert len(expected) == len(baseline) == report["pcm"]["frameCount"]
    compare(destination/"compare.wav", (baseline, expected))
    # A cancellation-free baseline stays first; no phase switching within a take.
    stable, held = choose_short(folders[::-1])
    assert held["mode"] == "baseline" and held["index"] == 0 and tuple(stable) == expected
    losses = [initial["phones"][i]["vowel"] for i in initial["cancellations"]]
    print(folder.name, phase/4, len(losses), sum(losses), flush=True)
    return dict(case=folder.name, lostVowels=sum(losses), lostConsonants=losses.count(False),
                phase=selected["phase"], remaining=len(selected["cancellations"]))


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for vowel in WORDS:
        for bpm in (160, 240):
            key = f"{vowel}-{bpm}"
            rows.append(check(root/key, output/key, 0))
    assert sum(r["lostVowels"] for r in rows) == 22
    other = output/"shifted"
    other.mkdir()
    shifted(other)
    rows.append(check(other, output/"offset", 1))
    for wrong in (root/"a-240"/"0", root/"e-160"/"0", other/"0"):
        try:
            choose_short([root/"e-240"/"2", wrong])
        except ValueError as exc:
            assert "incompatible" in str(exc)
        else:
            raise AssertionError("mismatched render accepted")
    (output/"selection.json").write_bytes(encode(rows))


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
