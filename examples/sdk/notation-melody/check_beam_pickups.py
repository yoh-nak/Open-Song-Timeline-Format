"""Independent expected beat boundaries for every supported eighth-grid pickup."""
from move_staff import inspect_beams
from ostf_sdk.core import CoreNotePlacement, stage_notation_beams, stage_piano_score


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


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    check()
