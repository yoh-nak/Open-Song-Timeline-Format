"""Bind common major/minor signatures to the score and the written staves."""
import json
import re

from . import SdkError
from ._musicxml_tempos import _bars
from ._notation_melody import _fifth_shift

_TONICS = {
    "major": "Cb Gb Db Ab Eb Bb F C G D A E B F# C#".split(),
    "minor": "Ab Eb Bb F C G D A E B F# C# G# D# A#".split(),
}


def _require(ok):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected matching major/minor keys at measure starts.")


def read_keys(part):
    keys = {}
    for index, measure in enumerate(part):
        for key in measure.findall("attributes/key"):
            fifths = key.findtext("fifths")
            mode = key.findtext("mode")
            _require(index not in keys and (index == 0 or 0 in keys)
                     and mode in _TONICS and fifths in {str(v) for v in range(-7, 8)})
            keys[index] = (int(fifths), mode)
    return keys


def read_interval(part):
    nodes = part.findall("measure/attributes/transpose")
    if not nodes:
        return None
    _require(len(nodes) == 1 and nodes[0] is part[0].find("attributes/transpose"))
    node = nodes[0]
    chromatic = node.find("chromatic")
    if chromatic is not None and re.fullmatch(r"-?[0-9]{1,2}\.0{1,6}", chromatic.text or ""):
        chromatic.text = chromatic.text.split(".")[0]
    tokens = [node.findtext("diatonic"), node.findtext("chromatic"), node.findtext("octave-change", "0")]
    _require(all(t in {str(i) for i in range(-11, 12)} for t in tokens))
    interval = tuple(map(int, tokens))
    _require(any(interval))
    try:
        _fifth_shift(interval)
    except SdkError:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported written-to-sounding interval.") from None
    return interval


def staff_interval(notation):
    trans = notation["staves"][0]["initialAttributes"].get("transpose")
    if trans is None:
        return None
    _require(trans["chromatic"]["denominator"] == 1)
    return trans["diatonic"], trans["chromatic"]["numerator"], trans["octaveChange"]


def report_intervals(report, parts):
    rows = [dict(part=i, diatonic=value[0], chromatic=value[1], octaveChange=value[2],
                 semitones=value[1] + 12 * value[2])
            for i, value in enumerate(parts, 1) if value]
    if rows:
        report["transpositions"] = rows


def bind_keys(score, keys):
    starts = [start for start, _ in _bars(score)]
    shift = _fifth_shift(staff_interval(score["notation"]))
    for index, (fifths, mode) in keys.items():
        fifths += shift
        _require(0 <= index < len(starts) and -7 <= fifths <= 7 and mode in _TONICS)
        name = _TONICS[mode][7 + fifths]
        key = dict(state="tonal", tonic=dict(step=name[0], alter=name.count("#") - name.count("b")),
                   mode=mode, label=f"{name} {mode}")
        if index == 0:
            score["song"]["key"] = key
        else:
            score["timeline"].setdefault("keyChanges", []).append(
                dict(id=f"key-{index}", at=starts[index], key=key))


def detach_keys(score):
    """Leave the author's written signatures in place for the notation reviewer."""
    if "key" not in score["song"]:
        return {}
    first = score["song"].pop("key")
    changes = score["timeline"].pop("keyChanges", [])
    _require(isinstance(changes, list) and len(changes) <= 63)
    notation = score["notation"]
    written = [(0, notation["staves"][0]["initialAttributes"]["key"]["fifths"])]
    written.extend((int(row["measureId"][4:]), row["attributes"]["key"]["fifths"])
                   for row in notation.get("attributeChanges", []) if "key" in row["attributes"])
    _require(len(written) == len(changes) + 1)
    keys = {}
    for (index, fifths), item in zip(written, [first] + [row["key"] for row in changes]):
        _require(type(fifths) is int and isinstance(item["mode"], str))
        keys[index] = fifths, item["mode"]
    expected = dict(song={}, timeline={}, notation=notation)
    bind_keys(expected, keys)
    wanted = [expected["song"]["key"], expected["timeline"].get("keyChanges", [])]
    _require(json.dumps([first, changes], sort_keys=True) == json.dumps(wanted, sort_keys=True))
    return keys
