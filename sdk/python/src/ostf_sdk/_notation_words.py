"""Explicit plain text edits to the generated MusicXML lyric bindings."""
import json
from collections import Counter, defaultdict

from ._musicxml_lyrics import vocal_data, _string
from ._musicxml_parts import _bind, _join_scores, _split_scores


def select_text(lyrics, options, require):
    """Select one text projection without inferring syllable boundaries."""
    source = options.get("lyricSource")
    require(source in ("units", "phrases", "readings"), "invalid", "LYRIC_SOURCE", "/options/lyricSource")
    splits = options.get("phraseUnits", {})
    require(isinstance(splits, dict) and (source == "phrases" or "phraseUnits" not in options)
            and all(isinstance(k, str) and _string(v) for k, v in splits.items()),
            "invalid", "PHRASE_UNITS", "/options/phraseUnits")
    used = set()
    groups = defaultdict(list)
    readings = 0
    for i, unit in enumerate(lyrics["units"]):
        path = f"/lyrics/units/{i}"
        require(_string(unit["text"]), "invalid", "LYRIC_TEXT", path)
        require("phonetics" not in unit and ("pronunciation" not in unit or source == "readings"),
                "unsupported", "LYRIC_READING", path)
        if "pronunciation" in unit:
            reading = unit.pop("pronunciation")
            require(_string(reading), "invalid", "LYRIC_READING", path)
            unit["text"] = reading
            readings += 1
        groups[unit["phraseId"]].append(unit)
    # Explicit segments follow the existing sung alignment order, even if
    # units were serialized in a different order by a host.
    positions = {}
    for i, row in enumerate(lyrics["alignments"]):
        require(len(row["unitIds"]) == 1 and row["unitIds"][0] not in positions,
                "unsupported", "LYRIC_TARGET", f"/lyrics/alignments/{i}")
        positions[row["unitIds"][0]] = i
    conflicts = []
    for i, phrase in enumerate(lyrics["phrases"]):
        path = f"/lyrics/phrases/{i}"
        units = groups[phrase["id"]]
        require(units and _string(phrase["text"]), "unsupported", "LYRIC_BINDING", path)
        require(all(u["id"] in positions for u in units), "unsupported", "LYRIC_BINDING", path)
        units.sort(key=lambda u: positions[u["id"]])
        sung = "".join(u["text"] for u in units)
        if sung == phrase["text"]:
            continue
        conflicts.append(path)
        if source != "phrases":
            phrase["text"] = sung
        elif len(units) == 1:
            units[0]["text"] = phrase["text"]
        else:
            require(all(u["id"] in splits for u in units), "unsupported", "PHRASE_SPLIT_REQUIRED", path)
            require("".join(splits[u["id"]] for u in units) == phrase["text"],
                    "invalid", "PHRASE_TEXT", path)
            for unit in units:
                unit["text"] = splits[unit["id"]]
                used.add(unit["id"])
    require(used == set(splits), "invalid", "PHRASE_UNITS", "/options/phraseUnits")
    return conflicts, readings


def detach(score, require):
    lyrics = score["lyrics"]
    for i, unit in enumerate(lyrics["units"]):
        require("pronunciation" not in unit and "phonetics" not in unit,
                "unsupported", "LYRIC_READING", f"/lyrics/units/{i}")
    notes = {n["id"] for t in score["tracks"] for c in t["clips"] for n in c["notes"]}
    for i, row in enumerate(lyrics["alignments"]):
        require(len(row["noteIds"]) == len(row["unitIds"]) == 1 and row["noteIds"][0] in notes,
                "unsupported", "LYRIC_TARGET", f"/lyrics/alignments/{i}")
    score["lyrics"] = dict(documents=[], phrases=[], units=[], alignments=[])
    return lyrics, score["notation"].pop("lyrics", [])


def reconcile(current, saved, lines, inserted, require):
    """Match generated voices to their verse, then apply text by unit ID."""
    raw_parts = _split_scores(current)
    parts = [json.loads(raw) for raw in raw_parts]
    prefixes = [f"p{i+1}:" if len(parts) > 1 else "" for i in range(len(parts))]
    expected = defaultdict(dict)
    verse_by_voice = {}
    by_note = {}
    part_lines = []
    for part, prefix in zip(parts, prefixes):
        local = [_bind(row, prefix, True) for row in lines if row["id"].startswith(prefix)]
        part_lines.append(local)
        for track in part["tracks"]:
            for note in track["clips"][0]["notes"]:
                by_note[prefix + note["id"]] = (prefix + track["id"], local, "event:" + note["id"] + ":0")
        original = vocal_data(part, local)
        for key, rows in original.items():
            for row in _bind(rows, prefix):
                expected[key][row["id"]] = row
        # vocal_data groups voices by first appearance of each track/verse pair.
        verses = {}
        for line in local:
            note = prefix + line["eventId"][6:-2]
            track, _, _ = by_note[note]
            verses.setdefault((track, line["verse"]), len(verses))
        for (track, verse), index in verses.items():
            verse_by_voice[prefix + original["voices"][index]["id"]] = verse
    require(sum(map(len, part_lines)) == len(lines), "unsupported", "LYRIC_TARGET", "/notation/lyrics")

    def check(ok, path="/lyrics"):
        require(ok, "unsupported", "LYRIC_BINDING", path)

    check(set(saved) <= {"documents", "units", "voices", "alignments", "phrases"})
    actual = {}
    for key in ("documents", "units", "voices", "alignments", "phrases"):
        rows = saved.get(key, [])
        actual[key] = {row["id"]: row for row in rows}
        check(len(actual[key]) == len(rows) and expected[key].keys() <= actual[key].keys())
    voices = actual["voices"]
    documents = actual["documents"]
    check(all(doc == {"id": key} for key, doc in documents.items()))
    check(set(documents) == {v["documentId"] for v in voices.values()})
    counts = Counter(v["trackId"] for v in voices.values())
    for key, voice in voices.items():
        if key in expected["voices"]:
            check(voice == expected["voices"][key])
        else:
            check(set(voice) == {"id", "trackId", "documentId"} and
                  counts[voice["trackId"]] == 1)
            verse_by_voice[key] = "1"

    # Multipart rebuilding prefixes fresh IDs. Resolve only the exact inserted
    # note from its source track, never an arbitrary suffix or nearby onset.
    for track, additions in inserted.items():
        prefix = track.split(":")[0] + ":" if len(parts) > 1 else ""
        for note, path in additions:
            raw = note["id"]
            target = prefix + raw
            check(target in by_note and by_note[target][0] == track, path)
            check(raw == target or raw not in by_note, path)
            by_note[raw] = by_note[target]

    edits = {}
    used = set()
    texts = defaultdict(list)
    for i, row in enumerate(saved["alignments"]):
        path = f"/lyrics/alignments/{i}"
        voice = row["voiceId"]
        note, unit = row["noteIds"][0], row["unitIds"][0]
        check(voice in voices and note in by_note and unit in actual["units"] and unit not in used, path)
        used.add(unit)
        track, local, event = by_note[note]
        check(track == voices[voice]["trackId"], path)
        record = actual["units"][unit]
        phrase = record["phraseId"]
        text = record["text"]
        check(set(record) == {"id", "phraseId", "text"} and _string(text), path)
        check(phrase in actual["phrases"] and
              actual["phrases"][phrase]["documentId"] == voices[voice]["documentId"], path)
        texts[phrase].append(text)
        verse = verse_by_voice[voice]
        if row["id"] in expected["alignments"]:
            check(row == expected["alignments"][row["id"]] and
                  phrase == expected["units"][unit]["phraseId"], path)
            if text != expected["units"][unit]["text"]:
                edits[event, verse, track] = text
        else:
            check(set(row) == {"id", "voiceId", "noteIds", "unitIds"} and
                  unit not in expected["units"] and phrase not in expected["phrases"], path)
            local.append(dict(eventId=event, verse=verse, kind="text",
                              components=[dict(kind="text", text=text)]))
    check(used == set(actual["units"]) and set(texts) == set(actual["phrases"]))
    check(set(voices) == {row["voiceId"] for row in saved["alignments"]})
    for key, phrase in actual["phrases"].items():
        check(phrase == expected["phrases"].get(key) or
              (set(phrase) == {"id", "documentId", "text"} and phrase["text"] == "".join(texts[key])))

    result = []
    for prefix, part, local in zip(prefixes, parts, part_lines):
        if local:
            order = {e["id"]: i for i, e in enumerate(part["notation"]["events"])}
            check(all(line["eventId"] in order for line in local))
            local.sort(key=lambda line: order[line["eventId"]])
            for i, line in enumerate(local):
                line["id"] = f"lyric:{i}"
                event = line["eventId"]
                track = by_note[prefix + event[6:-2]][0]
                key = (event, line["verse"], track)
                if key in edits:
                    line["components"][0]["text"] = edits[key]
            part["notation"]["lyrics"] = local
            part["lyrics"] = vocal_data(part, local)
        result.append(json.dumps(part, separators=(",", ":")).encode())
    output = _join_scores(result) if len(result) > 1 else result[0]
    return output, len(edits), len(saved["alignments"]) - len(expected["alignments"])
