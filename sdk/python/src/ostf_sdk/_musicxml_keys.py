"""Bind common major/minor signatures to the score and the written staves."""
import json

from . import SdkError
from ._musicxml_tempos import _bars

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


def bind_keys(score, keys):
    starts = [start for start, _ in _bars(score)]
    for index, (fifths, mode) in keys.items():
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
