"""D major to B-flat minor at the second bar, alongside tempo and harmony."""
import json
from check_notation_symbols import fixture as symbols, worker


def signature(fifths, mode):
    return f"<key><fifths>{fifths}</fifths><mode>{mode}</mode></key>".encode()


def fixture():
    return (symbols().replace(b"<time>", signature(2, "major") + b"<time>", 1)
            .replace(b"12</divisions>", b"12</divisions>" + signature(-5, "minor")
                     + b"<time><beats>4</beats><beat-type>4</beat-type></time>"
                     + b"<clef><sign>G</sign><line>2</line></clef>"))


def check():
    req = dict(source="musicxml@4.0", target=worker.CORE)
    meta, raw = worker.prepare(req, fixture())
    assert meta["report"]["restatedClefs"] == [dict(part=1, measure=2)]
    score = json.loads(raw)
    assert meta["report"]["keySignatureCount"] == 2
    assert score["song"]["key"]["label"] == "D major"
    change, = score["timeline"]["keyChanges"]
    assert (change["at"], change["key"]["label"]) == (1920, "Bb minor")
    for fmt in ("musicxml@4.0", "mxl@4.0"):
        _, xml = worker.prepare(dict(source=worker.CORE, target=fmt), raw)
        assert worker.prepare(dict(req, source=fmt), xml)[1] == raw
    for mode, tonics in (("major", "Cb Gb Db Ab Eb Bb F C G D A E B F# C#"),
                         ("minor", "Ab Eb Bb F C G D A E B F# C# G# D# A#")):
        for fifths, tonic in enumerate(tonics.split(), -7):
            xml = fixture().replace(signature(2, "major"), signature(fifths, mode))
            _, src = worker.prepare(req, xml)
            assert json.loads(src)["song"]["key"]["label"] == f"{tonic} {mode}"
            _, exported = worker.prepare(dict(source=worker.CORE, target=req["source"]), src)
            assert worker.prepare(req, exported)[1] == src
    print("30 opening signatures and a second-bar change matched across divisions and tempo")


if __name__ == "__main__":
    check()
