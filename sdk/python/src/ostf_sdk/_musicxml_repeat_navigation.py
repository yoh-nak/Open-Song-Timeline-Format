"""Read the written measure order and expand one bounded MusicXML repeat."""

import re

from ._musicxml_measure_timing import core_visit_timing
from ._musicxml import TempoError, read_xml


MAX_VISITS = 4096
MAX_REPEAT_COUNT = 16
JUMPS = {"dacapo", "dalsegno", "segno", "coda", "tocoda", "fine", "forward-repeat"}


def require(condition, message, code="navigation-outside-scope"):
    if not condition:
        raise TempoError(code, message)


def part_navigation(part, observed, diagnostics):
    measures = part.findall("measure")
    numbers = [measure.get("number") for measure in measures]
    require(numbers and all(numbers) and len(set(numbers)) == len(numbers),
            "Each part needs nonempty, unique measure numbers.")
    repeats = []
    endings = []
    for index, measure in enumerate(measures):
        timed = [position for position, child in enumerate(measure) if child.tag in {"note", "backup", "forward"}]
        for position, barline in enumerate(measure):
            if barline.tag != "barline":
                continue
            location = barline.get("location", "right")
            for marker_index, marker in enumerate(barline, 1):
                if marker.tag not in ("repeat", "ending"):
                    continue
                observed.add(marker)
                require(not timed or (location == "left" and position < timed[0])
                        or (location == "right" and position > timed[-1]),
                        "A repeat or ending must occur at a measure boundary.")
                if marker.tag == "repeat":
                    direction = marker.get("direction")
                    times = marker.get("times")
                    require("after-jump" not in marker.attrib and
                            ((direction == "forward" and location == "left" and times is None)
                             or (direction == "backward" and location == "right")),
                            "Use a forward repeat at the left boundary and a backward repeat at the right boundary.")
                    repeats.append((index, direction, times))
                else:
                    kind = marker.get("type")
                    number = marker.get("number")
                    require(number in ("1", "2") and
                            ((kind == "start" and location == "left") or
                             (kind in ("stop", "discontinue") and location == "right")),
                            "Use single-number first and second endings with start and end barlines.")
                    endings.append((index, int(number), kind))
                if marker.tag == "repeat":
                    omitted = marker.get("winged", "none") != "none"
                else:
                    omitted = bool((marker.text or "").strip()) or any(
                        name not in {"number", "type"} and (name, value) != ("print-object", "yes")
                        for name, value in marker.attrib.items()
                    )
                if omitted:
                    diagnostics.append({
                        "code": f"{marker.tag}-formatting-not-imported",
                        "severity": "info",
                        "sourceLocation": {
                            "partId": part.get("id"), "measure": numbers[index], "measureChild": position + 1,
                            "barlineChild": marker_index, "element": marker.tag,
                        },
                    })
    return numbers, repeats, endings


def expand_order(numbers, repeats, endings):
    require(len(numbers) <= MAX_VISITS, "The written score exceeds the measure Visit limit.", "navigation-limit")
    if not repeats and not endings:
        return numbers, None
    require(len(repeats) == 2 and [repeat[1] for repeat in repeats] == ["forward", "backward"],
            "Use one explicitly opened and closed repeat without nested repeats.")
    first, _, _ = repeats[0]
    last, _, times = repeats[1]
    require(first <= last, "The backward repeat must follow its opening.")
    repeat = {"startMeasure": numbers[first], "backwardMeasure": numbers[last], "endings": []}
    if not endings:
        token = times.strip() if times is not None else "2"
        require(re.fullmatch(r"\+?[0-9]{1,8}", token), "Use a positive whole-number repeat count.")
        count = int(token)
        require(1 <= count <= MAX_REPEAT_COUNT and len(numbers) + (last - first + 1) * (count - 1) <= MAX_VISITS,
                "The repeat exceeds the supported count or measure Visit limit.", "navigation-limit")
        repeat["count"] = count
        return numbers[:first] + numbers[first:last + 1] * count + numbers[last + 1:], repeat

    require(times is None, "Use ending numbers to determine the passes. A backward repeat in an ending cannot set times.")
    require(len(endings) == 4 and [entry[1] for entry in endings] == [1, 1, 2, 2]
            and [entry[2] for entry in endings[::2]] == ["start", "start"]
            and all(entry[2] in ("stop", "discontinue") for entry in endings[1::2]),
            "Use one matched first ending followed by one matched second ending.")
    ((first_ending, _, _), (first_end, _, first_type),
     (second_ending, _, _), (second_end, _, second_type)) = endings
    require(first < first_ending <= first_end == last and second_ending == last + 1 <= second_end,
            "The first ending must end at the repeat. The second ending must follow it immediately.")
    common = numbers[first:first_ending]
    require(len(numbers) + len(common) <= MAX_VISITS,
            "The repeat exceeds the measure Visit limit.", "navigation-limit")
    repeat["count"] = 2
    repeat["endings"] = [
        {"pass": 1, "startMeasure": numbers[first_ending], "endMeasure": numbers[first_end], "endType": first_type},
        {"pass": 2, "startMeasure": numbers[second_ending], "endMeasure": numbers[second_end], "endType": second_type},
    ]
    return numbers[:last + 1] + common + numbers[second_ending:], repeat


def read_repeat_order(source, *, ppq=None):
    """Return measure labels and their finite playback order without modifying the score."""
    score = read_xml(source)
    require(not any(node.tag in ("segno", "coda") or
                    (node.tag in ("sound", "barline") and JUMPS.intersection(node.attrib))
                    for node in score.iter()), "Da capo, dal segno, coda and implicit repeat jumps are outside this profile.")
    parts = score.findall("part")
    ids = [part.get("id") for part in parts]
    require(ids and all(ids) and len(set(ids)) == len(ids), "The score needs nonempty, unique part IDs.")
    observed = set()
    diagnostics = []
    numbers, repeats, endings = part_navigation(parts[0], observed, diagnostics)
    order, repeat = expand_order(numbers, repeats, endings)
    for part in parts[1:]:
        part_numbers, part_repeats, part_endings = part_navigation(part, observed, diagnostics)
        require(part_numbers == numbers and expand_order(part_numbers, part_repeats, part_endings) == (order, repeat),
                f"Measure numbers or navigation differ in part {part.get('id')}.", "navigation-conflict")
    require(observed == {*score.iter("repeat"), *score.iter("ending")},
            "Repeat and ending instructions must occur on measure barlines.")
    result = {"partIds": ids, "writtenMeasureOrder": numbers, "playbackMeasureOrder": order, "repeat": repeat}
    if diagnostics:
        result["diagnostics"] = diagnostics
    if ppq is not None:
        result.update(core_visit_timing(parts, order, ppq))
    return result
