"""Compare host-selected notation against rendering the same part on its own."""
from hashlib import sha256
import json
from pathlib import Path

from ostf_sdk import conversion_worker as worker
from ostf_sdk._musicxml_parts import _join_scores


def fixture():
    first = (Path(__file__).resolve().parents[1] / "score-pdf/meadow.ostf").read_bytes()
    second = json.loads(first)
    second["notation"]["parts"][0]["name"] = "Adopted"
    # Different written and sounding content, independent of the part name.
    second["tracks"][0]["clips"][0]["notes"][0]["pitch"] += 2
    pitch = second["notation"]["events"][0]["writtenPitch"]
    assert pitch["step"] == "E"
    pitch["step"] = "F"
    pitch["alter"]["numerator"] = 1
    second["notation"]["events"][0]["technical"] = dict(fingerings=["1", "3"], stringNumber=1, fret=2)
    second["notation"]["events"][1]["technical"] = dict(fingerings=["p"], stringNumber=2, fret=0)
    selected = json.dumps(second, separators=(",", ":")).encode()
    return _join_scores([first, selected]), selected


def choice(raw):
    return dict(partId="p2:part", trackIds=["p2:melody"], revision="edit-8",
                scoreSha256=sha256(raw).hexdigest())


def inspect_parts(fmt, data, *, track_id=None):
    """Ask for written bindings without previewing or adopting a part."""
    from io import BytesIO
    import struct
    query = dict(v=1, op="notationParts", source=fmt)
    if track_id is not None:
        query["trackId"] = track_id
    header = json.dumps(query).encode()
    request = struct.pack(">II", len(header), len(data)) + header + data
    out = BytesIO()
    worker.serve(BytesIO(request), out)
    out.seek(0)
    status, length, size = struct.unpack(">III", out.read(12))
    result = json.loads(out.read(length))
    assert status == size == 0 and not out.read() and result["status"] == "ok"
    assert result["sourceSha256"] == sha256(data).hexdigest()
    return result


def check():
    source, selected = fixture()
    targets = ["musicxml@4.0", "mxl@4.0"]
    if worker.notation.pdf_version() in ("4.4.9", "4.4.10"):
        targets.append("score-pdf@1")
    _, package = worker.prepare(dict(source=worker.CORE, target="ostfp@2.0.0",
                                     options=dict(projectId="adopted")), source)
    _, xml = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0"), source)
    _, old = worker.prepare(dict(source="musicxml@4.0", target="ostfp@1.2.0"), xml)
    _, embedded = worker.prepare(dict(source="ostfp@1.2.0", target="ostf@5.2.0"), old)
    for fmt, data, original in [(worker.CORE, source, source), ("ostfp@2.0.0", package, source),
                                ("ostfp@1.2.0", old, embedded)]:
        info = inspect_parts(fmt, data)
        assert info["parts"] == [dict(partId=f"p{i}:part", trackIds=[f"p{i}:melody"]) for i in (1, 2)]
        # The editor, not the ordering of the catalog, supplies this adoption.
        part, = [p for p in info["parts"] if p["partId"] == "p2:part"]
        assert dict(part, revision="edit-8", scoreSha256=info["scoreSha256"]) == choice(original)
    for target in targets:
        _, expected = worker.prepare(dict(source=worker.CORE, target=target), selected)
        for fmt, data in [(worker.CORE, source), ("ostfp@2.0.0", package)]:
            req = dict(source=fmt, target=target, options=dict(adoptedPart=choice(source)))
            meta, result = worker.prepare(req, data)
            assert result == expected and meta["report"]["excludedParts"] == 1
            assert meta["report"]["sourceSha256"] == sha256(data).hexdigest()
            assert meta["report"]["selectedScoreSha256"] == sha256(selected).hexdigest()
            assert meta["report"]["adoptedPart"] == choice(source)
            assert any(w["code"] == "EXCLUDED_PARTS" for w in meta["warnings"])
            if target == "score-pdf@1":
                assert not meta["report"]["notationRebuilt"]
                assert meta["report"]["fingeringEvents"] == meta["report"]["stringFretEvents"] == 2
            print(fmt, target, "matched")
        req = dict(source="ostfp@1.2.0", target=target, options=dict(adoptedPart=choice(embedded)))
        meta, result = worker.prepare(req, old)
        assert meta["report"]["adoptedPart"] == choice(embedded)
        assert result == expected
        print("ostfp@1.2.0", target, "matched")


if __name__ == "__main__":
    check()
