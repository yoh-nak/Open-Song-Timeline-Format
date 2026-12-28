"""One written percussion staff with explicit, independent channel-10 mappings."""
from copy import deepcopy
import re
from xml.etree import ElementTree as ET

from . import SdkError


def check(ok):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a mapped percussion staff with plain noteheads.")


def read(root, part):
    """Stage rhythm with distinct chord positions. Never derive playback keys from display positions."""
    if part.find(".//unpitched") is None:
        return part, None
    check(len(root.findall("part")) == 1 and part.find(".//backup") is None
          and part.find(".//tie") is None and part.find(".//lyric") is None
          and part.find(".//key") is None and part.find(".//transpose") is None)
    definition = root.find("part-list/score-part")
    instruments = definition.findall("score-instrument")
    mappings = definition.findall("midi-instrument")
    check(1 <= len(instruments) == len(mappings) <= 128)
    kit = {}
    for instrument, mapping in zip(instruments, mappings):
        key = instrument.get("id", "")
        number = mapping.findtext("midi-unpitched", "")
        check(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]{0,63}", key) and key not in kit
              and key == mapping.get("id") and mapping.findtext("midi-channel") == "10"
              and re.fullmatch(r"[1-9][0-9]{0,2}", number) and int(number) <= 128)
        kit[key] = (instrument.findtext("instrument-name"), int(number)-1)
    # Some writers supply exact durations without a written type. Normalize
    # only undotted values that can be checked by the existing replay.
    types = {1920: "whole", 960: "half", 480: "quarter", 240: "eighth", 120: "16th"}
    for note in part.findall("measure/note"):
        if note.find("type") is None and note.find("rest[@measure='yes']") is None:
            ticks = int(note.findtext("duration"))
            check(ticks in types and note.find("dot") is None and note.find("time-modification") is None)
            value = ET.Element("type")
            value.text = types[ticks]
            note.insert(list(note).index(note.find("voice")) + 1, value)
    proxy = deepcopy(part)
    rows = []
    rank = 0
    for note in proxy.findall("measure/note"):
        if note.find("rest") is not None:
            continue
        tone = note.find("unpitched")
        key = note.find("instrument")
        check(tone is not None and key is not None and key.get("id") in kit)
        rows.append((key.get("id"), tone.findtext("display-step"), tone.findtext("display-octave"),
                     note.findtext("notehead")))
        # The existing rhythm reviewer needs an ordered score note for each chord member.
        rank = rank + 1 if note.find("chord") is not None else 0
        check(rank < 8)
        tone.clear()
        tone.tag = "pitch"
        ET.SubElement(tone, "step").text = "CDEFGABC"[rank]
        ET.SubElement(tone, "octave").text = "5" if rank == 7 else "4"
    return proxy, (kit, rows)


def bind(score, metadata):
    kit, rows = metadata
    notation = score["notation"]
    notation["instruments"] = [dict(id=k, name=v[0]) for k, v in kit.items()]
    notation["parts"][0]["instrumentIds"] = list(kit)
    notation["staves"][0]["kind"] = "percussion"
    notation["staves"][0]["initialAttributes"]["clef"] = dict(sign="percussion", line=3)
    score["soundSlots"] = [dict(id=f"drum{pitch}", name=name, midiMapping=dict(standard="custom", note=pitch))
                           for name, pitch in kit.values()]
    track = score["tracks"][0]
    track.update(trackType="drum", midi=dict(mode="singleChannel", channel=10))
    events = {e["id"]: e for e in notation["events"] if e["kind"] == "note"}
    notes = track["clips"][0]["notes"]
    check(len(events) == len(notes) == len(rows))
    for note, (key, step, octave, head) in zip(notes, rows):
        check(octave in tuple("0123456789") and step in tuple("CDEFGAB"))
        event = events[f"event:{note['id']}:0"]
        del event["writtenPitch"], note["pitch"]
        event.update(kind="unpitched", unpitched=dict(instrumentId=key, displayStep=step, displayOctave=int(octave)))
        if head is not None:
            event["notehead"] = head
        note["soundSlotId"] = f"drum{kit[key][1]}"


def review_copy(score):
    """Remove only validated percussion bindings from a private copy for rhythm review."""
    proxy = deepcopy(score)
    notation = proxy["notation"]
    instruments = notation.pop("instruments")
    slots = proxy["soundSlots"]
    check(isinstance(slots, list) and isinstance(instruments, list) and 1 <= len(instruments) == len(slots) <= 128 and len(proxy["tracks"]) == len(notation["staves"]) == 1)
    kit = {}
    for instrument, slot in zip(instruments, slots):
        key, name = instrument["id"], instrument["name"]
        pitch = slot["midiMapping"]["note"]
        check(type(pitch) is int and 0 <= pitch <= 127 and key not in kit
              and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]{0,63}", key) and key != "P1"
              and isinstance(name, str) and name.strip() and len(name) <= 256
              and set(instrument) == {"id", "name"} and slot == dict(
                  id=f"drum{pitch}", name=name, midiMapping=dict(standard="custom", note=pitch)))
        kit[key] = pitch
    check(len(set(kit.values())) == len(kit) and notation["parts"][0].pop("instrumentIds") == list(kit))
    check(not set(kit).intersection(e["id"] for group in notation.values() if isinstance(group, list)
                                    for e in group if isinstance(e, dict) and "id" in e))
    slots.clear()
    staff = notation["staves"][0]
    check(staff["kind"] == "percussion" and staff["initialAttributes"]["clef"] == dict(sign="percussion", line=3))
    staff["kind"] = "standard"
    staff["initialAttributes"]["clef"] = dict(sign="G", line=2)
    track = proxy["tracks"][0]
    check(track["trackType"] == "drum" and track.pop("midi") == dict(mode="singleChannel", channel=10))
    track["trackType"] = "melodic"
    notes = {f"event:{n['id']}:0": n for n in track["clips"][0]["notes"]}
    previous = None
    rank = 0
    for event in notation["events"]:
        if event["kind"] == "rest":
            continue
        check(event["kind"] == "unpitched" and "writtenPitch" not in event and "technical" not in event)
        value = event.pop("unpitched")
        key = value["instrumentId"]
        check(set(value) == {"instrumentId", "displayStep", "displayOctave"} and key in kit
              and value["displayStep"] in tuple("CDEFGAB") and type(value["displayOctave"]) is int
              and 0 <= value["displayOctave"] <= 9 and event.pop("notehead", "normal") in ("normal", "x"))
        group = event.get("chordGroup")
        rank = rank + 1 if group and group == previous else 0
        previous = group
        note = notes.pop(event["id"])
        check(rank < 8 and "pitch" not in note and note.pop("soundSlotId") == f"drum{kit[key]}")
        note["pitch"] = 60 + (0, 2, 4, 5, 7, 9, 11, 12)[rank]
        event.update(kind="note", writtenPitch=dict(step="CDEFGABC"[rank], alter=dict(numerator=0, denominator=1),
                                                  octave=5 if rank == 7 else 4))
    check(not notes)
    return proxy, kit


def write(definition, notation, kit):
    for item in notation["instruments"]:
        child = ET.SubElement(definition, "score-instrument", id=item["id"])
        ET.SubElement(child, "instrument-name").text = item["name"]
    for key, pitch in kit.items():
        child = ET.SubElement(definition, "midi-instrument", id=key)
        ET.SubElement(child, "midi-channel").text = "10"
        ET.SubElement(child, "midi-unpitched").text = str(pitch+1)
