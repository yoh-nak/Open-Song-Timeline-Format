"""MusicXML/MXL to score-only projects and back, using installed worker routes."""
from hashlib import sha256
import json
from pathlib import Path

from ostf_sdk import conversion_worker as worker

FIXTURES = Path(__file__).resolve().parents[1] / "musicxml-playback"


def check():
    for name in ("choir", "chord", "dotted", "rests"):
        raw = (FIXTURES / (name + "-input.musicxml")).read_bytes()
        _, score = worker.prepare(dict(source="musicxml@4.0", target=worker.CORE), raw)
        for fmt in ("musicxml@4.0", "mxl@4.0"):
            _, normalized = worker.prepare(dict(source=worker.CORE, target=fmt), score)
            data = raw if fmt == "musicxml@4.0" else normalized
            for dst, edition in (("ostfp@1.2.0", "ostf@5.2.0"), ("ostfp@2.0.0", worker.CORE)):
                req = dict(source=fmt, target=dst, options=dict(projectId="choir-take"))
                header, project = worker.prepare(req, data)
                assert worker.prepare(req, data)[1] == project
                _, embedded = worker.prepare(dict(source=dst, target=edition), project)
                assert sha256(embedded).hexdigest() == header["report"]["scoreSha256"]
                actual = json.loads(embedded)
                for key in ("lyrics", "notation", "timeline", "ppq"):
                    assert actual[key] == json.loads(score)[key], (name, key)
                _, returned = worker.prepare(dict(source=dst, target=fmt), project)
                assert returned == normalized, (name, fmt, dst)
        print(name, "four project round trips matched")


if __name__ == "__main__":
    check()
