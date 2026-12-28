"""The same transposing score with concert or written chord symbols."""
import json
from check_notation_transpose import keyed, transpose, worker


def fixture():
    return keyed().replace(b"</attributes>", transpose(-1, -2) + b"</attributes>", 1)


def check():
    for reference, labels in (("concert", ["Cmaj7/E", "Bbm"]), ("written", ["Bbmaj7/D", "Abm"])):
        opts = dict(chordReference=reference)
        route = dict(source="musicxml@4.0", target=worker.CORE, options=opts)
        h, raw = worker.prepare(route, fixture())
        assert h["report"]["chordReference"] == reference
        assert [c["label"] for c in json.loads(raw)["harmony"]["chords"]] == labels
        for fmt in ("musicxml@4.0", "mxl@4.0"):
            _, out = worker.prepare(dict(source=worker.CORE, target=fmt, options=opts), raw)
            assert worker.prepare(dict(route, source=fmt), out)[1] == raw
    print("Concert and written chord roots, qualities and bass notes matched")


if __name__ == "__main__":
    check()
