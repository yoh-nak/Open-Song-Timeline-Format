"""Reviewed local JSON bridge. No PDF execution, network or project writes."""
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python/src"))
from ostf_sdk.core import CoreNotePlacement, stage_notation_melody, read_core_note_window

PROFILE = "ostf.score-recognition/0.1"
STEPS = "CDEFGAB"
ALTER = {"sharp": 1, "natural": 0, "flat": -1}


def require(condition, field):
    if not condition:
        raise ValueError(field)


def fields(obj, keys, path):
    require(type(obj) is dict and set(obj) == set(keys.split()), path)


def number(value):
    return type(value) in (float, int) and 0 <= value <= 1 and math.isfinite(value)


def request(pdf, bars):
    require(type(pdf) is bytes and pdf.startswith(b"%PDF-") and len(pdf) <= 16 << 20, "pdf")
    require(type(bars) is int and 1 <= bars <= 16, "bars")
    return dict(profile=PROFILE, sha256=sha256(pdf).hexdigest(), page=1, bars=bars)


def choice(value, path):
    if value == {"kind": "rest"}:
        return
    fields(value, "kind step octave accidental", path)
    require(value["kind"] == "note" and value["step"] in list(STEPS)
            and type(value["octave"]) is int and 0 <= value["octave"] <= 8
            and value["accidental"] in [*ALTER, "none"], path)


def validate(pdf, bars, result):
    fields(result, "request engine version cells", "result")
    expected = request(pdf, bars)
    require(result["request"] == expected and type(result["request"]["page"]) is int
            and type(result["request"]["bars"]) is int, "request")
    return _validate_cells(bars, result)


def _validate_cells(bars, result, validate_choice=choice):
    for key in ("engine", "version"):
        require(type(result[key]) is str and re.fullmatch(r"[A-Za-z0-9._:-]{1,96}", result[key]), key)
    cells = result["cells"]
    require(type(cells) is list and len(cells) == bars * 4, "measure length")
    pending = []
    for i, cell in enumerate(cells):
        key = f"m{i // 4 + 1}b{i % 4 + 1}"
        fields(cell, "id page box confidence choices", key)
        require(cell["id"] == key and type(cell["page"]) is int and cell["page"] == 1, key)
        box = cell["box"]
        require(type(box) is list and len(box) == 4 and all(map(number, box))
                and box[0] < box[2] and box[1] < box[3], key + ".box")
        require(number(cell["confidence"]), key + ".confidence")
        options = cell["choices"]
        require(type(options) is list and len(options) <= 8, key + ".choices")
        for j, option in enumerate(options):
            validate_choice(option, key)
            require(option not in options[:j], key + ".duplicate")
        if len(options) != 1:
            pending.append(key)
    return pending


def _prepare(pdf, bars, result_bytes, corrections):
    result = parse(result_bytes)
    pending = validate(pdf, bars, result)
    return _convert(bars, result_bytes, result, pending, corrections)


def _convert(bars, result_bytes, result, pending, corrections, validate_choice=choice):
    cells = result["cells"]
    require(type(corrections) is dict and corrections.keys() <= {c["id"] for c in cells}, "corrections")
    notes, rows, state = [], [], {}
    for i, cell in enumerate(cells):
        if i % 4 == 0:
            state.clear()
        key, options = cell["id"], cell["choices"]
        if key in corrections:
            event = corrections[key]
            validate_choice(event, key)
        elif key in pending:
            # An unread beat may change accidental state for the rest of this bar.
            raise ValueError("unresolved " + key)
        else:
            event = options[0]
        group = event["notes"] if event["kind"] in ("eighthPair","mixedEighths") else [event]
        duration = 480 // len(group)
        for index, event in enumerate(group):
            start = i * 480 + index * duration
            note_id = key if len(group) == 1 else f"{key}.{index+1}"
            row = dict(id=note_id, event=event, startTick=start, corrected=key in corrections)
            if event["kind"] == "note":
                step, octave = event["step"], event["octave"]
                if event["accidental"] != "none":
                    state[step, octave] = ALTER[event["accidental"]]
                pitch = 12 * (octave + 1) + (0, 2, 4, 5, 7, 9, 11)[STEPS.index(step)] + state.get((step, octave), 0)
                row["pitch"] = pitch
                notes.append(CoreNotePlacement(note_id, start, start + duration, pitch))
            rows.append(row)
            if len(group) == 2:
                row.update(sourceId=key, durationTick=duration)
    # Core-only output avoids re-spelling flats or reconstructing printed rests.
    score = json.loads(stage_notation_melody(bars, notes).copy_bytes())
    del score["notation"]
    candidate = json.dumps(score, separators=(",", ":")).encode()
    actual = read_core_note_window(candidate, 0, bars * 1920, 100000, 10000)
    require([(n.id, n.start_tick, n.end_tick, n.pitch) for n in actual] ==
            [(n.id, n.start_tick, n.end_tick_exclusive, n.pitch) for n in notes],
            "reviewed note replay mismatch")
    report = dict(request=result["request"], resultSha256=sha256(result_bytes).hexdigest(),
                  candidateSha256=sha256(candidate).hexdigest(), rows=rows, bpmDefault=120,
                  engine=result["engine"], version=result["version"], sourceCells=cells,
                  omitted=["engraving", "written spelling", "explicit rests", "recognition metadata"])
    return report, candidate


def preview(pdf, bars, result_bytes, corrections):
    return _prepare(pdf, bars, result_bytes, corrections)[0]


def stage(pdf, bars, result_bytes, corrections, approved):
    report, candidate = _prepare(pdf, bars, result_bytes, corrections)
    require(dump(report) == dump(approved), "stale or missing approval")
    return candidate


def dump(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def parse(data):
    require(type(data) is bytes and len(data) <= 262144, "JSON size")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique)


def read(path, limit=262144):
    with Path(path).open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, "file size")
    return data


def main(op, pdf_path, count, *paths):
    pdf, bars = read(pdf_path, 16 << 20), int(count)
    require(op in ("request", "validate", "preview", "stage")
            and len(paths) == ("request", "validate", "preview", "stage").index(op), "arguments")
    args = [read(p) for p in paths]
    if op == "request":
        print(dump(request(pdf, bars)))
    elif op == "validate":
        print(dump({"unresolved": validate(pdf, bars, parse(args[0]))}))
    elif op == "preview":
        print(dump(preview(pdf, bars, args[0], parse(args[1]))))
    else:
        sys.stdout.buffer.write(stage(pdf, bars, args[0], parse(args[1]), parse(args[2])))


if __name__ == "__main__":
    try:
        require(len(sys.argv) >= 4, "expected operation PDF bars [result [fixes [approval]]]")
        main(*sys.argv[1:])
    except (ValueError, OSError, RecursionError) as error:
        sys.exit(str(error))
