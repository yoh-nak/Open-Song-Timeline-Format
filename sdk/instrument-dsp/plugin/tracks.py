"""Replay the C11 host example through the CLAP module in 127-frame calls."""
from pathlib import Path
import recall


def compare(api, plugin):
    expected = [(0, 207, 0, 0), (0, 191, 10, 0), (0, 194, 1, 0), (0, 178, 10, 127),
                (127, 159, 60, 100), (127, 146, 60, 100), (128, 191, 66, 127),
                (256, 143, 60, 0), (512, 191, 64, 127), (1024, 226, 0, 80),
                (2048, 191, 64, 0), (2048, 191, 66, 0), (2048, 191, 123, 0),
                (4095, 178, 64, 127), (4096, 130, 60, 0), (5120, 178, 64, 0)]
    score = [tuple(map(int, line.split())) for line in Path("tracks.events").read_text().splitlines()]
    assert score == expected
    reference = Path("tracks.f32").read_bytes()
    assert len(reference) == 65536 and any(reference)
    assert api.activate(plugin, 48000, 1, 127)
    try:
        assert api.start(plugin)
        try:
            assert recall.render(api, plugin, score) == reference
        finally:
            api.stop(plugin)
    finally:
        api.deactivate(plugin)
    print("CLAP shared synth: 16 events, 8192 stereo frames byte-identical")


if __name__ == "__main__":
    recall.main(compare)
