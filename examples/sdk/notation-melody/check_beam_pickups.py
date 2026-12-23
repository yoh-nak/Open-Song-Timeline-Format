"""Independent expected beat boundaries for pickups and shortened final measures."""
from move_staff import inspect_beams
from ostf_sdk.core import CoreNotePlacement, stage_notation_beams, stage_notation_ending, stage_piano_score


def check():
    # Number each eighth by its beat, then take a suffix for the short first bar.
    profiles = [
        ((0, 3, 4), "112233"), ((0, 4, 4), "11223344"),
        ((0, 5, 8), "11122"), ((0, 6, 8), "111222"),
        ((0, 7, 8), "1122333"), ((0, 9, 8), "111222333"),
        ((0, 12, 8), "111222333444"),
        ((0, 5, 8, [2, 3]), "11222"), ((0, 7, 8, [3, 2, 2]), "1112233"),
    ]
    count = 0
    for meter, beats in profiles:
        for length in range(1, len(beats)):
            # Change to 3/4 after the pickup. Letters keep the barline distinct.
            pattern = beats[-length:] + "aabbcc"
            hand = [CoreNotePlacement(f"n{i}", i * 240, (i+1) * 240, 60)
                    for i in range(len(pattern))]
            score = stage_piano_score(2, hand, [], [], meters=[meter, (1, 3, 4)],
                                      pickup_ticks=length * 240).copy_bytes()
            expected = [i * 240 for i in range(1, len(pattern)) if pattern[i] == pattern[i-1]]
            for data, action in [(score, "join"), (stage_notation_beams(score).copy_bytes(), "split")]:
                rows = inspect_beams(data)["events"]
                actual = [(r["sourceTick"], r["action"]) for r in rows if r["action"]]
                assert actual == [(tick, action) for tick in expected], (meter, length, actual)
                count += 1
    print(f"PASS {count} pickup and meter boundary cases")


    check_endings(profiles)


def check_endings(profiles):
    # Pickups follow the suffix of a bar. Short endings use its prefix.
    count = 0
    for meter, beats in profiles:
        for length in range(1, len(beats)):
            pattern = beats[:length]
            closing = length * 240
            for pickup in (0, (len(beats) - length) * 240):
                first = pickup or len(beats) * 240
                right = [CoreNotePlacement(f"n{i}", first+i*240, first+(i+1)*240, 60)
                         for i in range(length)]
                piano = stage_piano_score(2, right, [], [], meters=[meter],
                                          pickup_ticks=pickup).copy_bytes()
                barline = ("regular", "light-light", "light-heavy")[length % 3]
                short = stage_notation_ending(piano, closing, barline).copy_bytes()
                expected = [first+i*240 for i in range(1, length) if pattern[i] == pattern[i-1]]
                for data, action in [(short, "join"), (stage_notation_beams(short).copy_bytes(), "split")]:
                    report = inspect_beams(data)
                    start, end = report["measures"]
                    assert start["pickup"] == bool(pickup) and not start["shortFinal"]
                    assert start["endTickExclusive"] == first == end["startTick"]
                    assert end["endTickExclusive"] == first + closing
                    assert end["nominalTicks"] == len(beats)*240
                    assert end["shortFinal"] and not end["pickup"] and end["rightBarline"] == barline
                    actual = [(r["sourceTick"], r["action"]) for r in report["events"] if r["action"]]
                    assert actual == [(tick, action) for tick in expected], (meter, length, actual)
                    count += 1
    print(f"PASS {count} short final measure cases")

    # A lone pickup is not a shortened closing bar. A final line alone
    # does not shorten a complete measure either.
    for pickup in (0, 480):
        piano = stage_piano_score(1, [], [], [], pickup_ticks=pickup).copy_bytes()
        score = stage_notation_ending(piano, 0, "light-heavy").copy_bytes()
        bar, = inspect_beams(score)["measures"]
        assert not bar["shortFinal"] and bar["pickup"] == bool(pickup)
        assert bar["endTickExclusive"] == (pickup or 1920)
    print("PASS single pickup and full measure with final barline")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    check()
