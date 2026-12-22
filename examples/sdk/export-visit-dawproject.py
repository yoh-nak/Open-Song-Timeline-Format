# SPDX-License-Identifier: MIT
"""Preview a score-only OSTFP Visit handoff as beat-timed DAWproject MIDI clips."""

import argparse
from fractions import Fraction
from io import BytesIO
import json
from pathlib import Path
from xml.etree.ElementTree import Element, ParseError, SubElement, fromstring, tostring
from zipfile import ZipFile, ZipInfo

from ostf_sdk import OstfpInspection, SDK_VERSION, SdkError, open_project, read_core_visit_note_window
from ostfp_handoff_preview import LIMITS, digest, write_new_handoff_file


def beat(tick, ppq):
    value = Fraction(tick, ppq)
    number = float(value)
    if Fraction(number) != value:
        raise ValueError("The destination beat clock would round a note or clip boundary.")
    return str(number)


class UnsupportedVisitFields(ValueError):
    def __init__(self, findings):
        super().__init__(findings[0]["cause"])
        self.findings = findings


def check_fields(row, supported, location, *, findings=None, member=None, pointer="", target=None):
    unsupported = sorted(row.keys() - set(supported.split()))
    if not unsupported:
        return
    cause = f"{location}: unsupported fields {', '.join(unsupported)}."
    if findings is None:
        raise ValueError(cause)
    for field in unsupported:
        field_pointer = f"{pointer}/{field.replace('~', '~0').replace('/', '~1')}"
        if field == "midiEvents" and isinstance(row[field], list) and row[field]:
            for index, event in enumerate(row[field]):
                event = event if isinstance(event, dict) else {}
                event_type = event.get("type", "this event")
                findings.append({"code": "DAWPROJECT_MIDI_EVENT_UNSUPPORTED", "targetId": event.get("id", target),
                                 "memberPath": member, "pointer": f"{field_pointer}/{index}",
                                 "cause": f"The note export cannot carry {event_type}."})
        else:
            findings.append({"code": "DAWPROJECT_FIELD_UNSUPPORTED", "targetId": target, "memberPath": member,
                             "pointer": field_pointer, "cause": cause})


def clock_change(changes, fields):
    if len(changes) != 1 or changes[0].get("at") != 0 or changes[0].keys() != set(fields.split()):
        raise ValueError("The handoff needs one plain tempo and one plain meter at Source Tick 0.")
    return changes[0]


def separate_note_routes(tracks):
    """Allocate same-pitch overlaps to additional editable tracks."""
    used_ids = {track["trackId"] for track in tracks}
    used_names = {track["name"] for track in tracks}
    result = []
    routes = []
    for track in tracks:
        lanes = [{**track, "notes": []}]
        pitch_ends = {}
        label = 2
        for note in sorted(track["notes"], key=lambda item: item["start"]):
            ends = pitch_ends.setdefault(note["pitch"], [])
            lane = next((i for i, end in enumerate(ends) if end <= note["start"]), len(ends))
            if lane == len(ends):
                ends.append(note["end"])
            else:
                ends[lane] = note["end"]
            if lane == len(lanes):
                while True:
                    identifier = f"{track['trackId']}.overlap.{label}"
                    name = f"{track['name']} (overlap {label})"
                    label += 1
                    if identifier not in used_ids and name not in used_names:
                        break
                used_ids.add(identifier)
                used_names.add(name)
                lanes.append({"trackId": identifier, "name": name, "notes": []})
                routes.append({"sourceTrackId": track["trackId"], "isolatedTrackId": identifier,
                               "isolatedTrackName": name})
            lanes[lane]["notes"].append(note)
        result.extend(lanes)
    return result, routes


def preview(source, plan_id, *, isolate_overlaps=False):
    project = open_project(source, LIMITS)
    if not isinstance(project, OstfpInspection) or set(project.member_paths) != {"mimetype", "manifest.json", project.score_path}:
        raise ValueError("This handoff accepts a score-only OSTFP.")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    if manifest.get("packageVersion") != "2.0.0" or manifest["score"].get("version") != "6.0.0":
        raise ValueError("Expected OSTFP 2.0.0 with a Core 6.0.0 score.")
    if any(manifest.get(field) for field in ("documents", "assets", "bindings")):
        raise ValueError("The handoff cannot carry declared companion documents, assets or bindings.")
    score = project.score.original.copy_bytes()
    core = json.loads(score)
    check_fields(core, "format version ppq song timeline harmony tracks soundSlots lyrics resources notation performancePlans", "Score")
    check_fields(core["song"], "title", "Song metadata")
    if core["soundSlots"] or core["resources"]:
        raise ValueError("External sounds and resources require a separate mapping.")
    timeline = core["timeline"]
    check_fields(timeline, "duration sections tempoChanges meterChanges", "Timeline")
    tempo = clock_change(timeline["tempoChanges"], "at bpm")
    meter = clock_change(timeline["meterChanges"], "at numerator denominator")
    plans = [plan for plan in core.get("performancePlans", []) if plan["id"] == plan_id]
    if len(plans) != 1 or plans[0]["mode"] != "orderedFinite" or plans[0].get("defaultRealization") != "fixed":
        raise ValueError("Select an existing finite plan with fixed realization.")
    check_fields(plans[0], "id mode defaultRealization visits", f"Plan {plan_id}")
    visits = plans[0]["visits"]
    if not visits or len(visits) > 4096 or any(visit["parts"] for visit in visits):
        raise ValueError("Use a bounded finite plan without track-specific Visit overrides.")
    for visit in visits:
        check_fields(visit, "id ordinal sourceRange parts", f"Visit {visit['id']}")
    duration = sum(visit["sourceRange"]["duration"] for visit in visits)
    ppq = core["ppq"]
    beat(duration, ppq)
    tracks = []
    unsupported = []
    for i, track in enumerate(core["tracks"]):
        track_pointer = f"/tracks/{i}"
        check_fields(track, "id name trackType clips", f"Track {track['id']}",
                     findings=unsupported, member=project.score_path, pointer=track_pointer, target=track["id"])
        if track["trackType"] != "melodic":
            raise ValueError(f"Track {track['id']} is outside the melodic note handoff scope.")
        for j, clip in enumerate(track["clips"]):
            clip_pointer = f"{track_pointer}/clips/{j}"
            check_fields(clip, "id start duration notes", f"Clip {clip['id']}",
                         findings=unsupported, member=project.score_path, pointer=clip_pointer, target=clip["id"])
            for k, note in enumerate(clip["notes"]):
                check_fields(note, "id pitch start duration velocity", f"Note {note['id']}",
                             findings=unsupported, member=project.score_path, pointer=f"{clip_pointer}/notes/{k}",
                             target=note["id"])
        tracks.append({"trackId": track["id"], "name": track.get("name") or track["id"], "notes": []})
    if unsupported:
        raise UnsupportedVisitFields(unsupported)
    gates = read_core_visit_note_window(score, plan_id, 0, duration, 262144, 200000)
    if len(gates) > 4096:
        raise ValueError("The handoff supports at most 4096 resolved notes.")
    by_id = {track["trackId"]: track for track in tracks}
    defaults = 0
    for gate in gates:
        start, end = gate.performance_start_tick, gate.performance_end_tick
        beat(start, ppq)
        beat(end - start, ppq)
        if gate.note.pitch is None or not 0 <= start < end <= duration:
            raise ValueError("Every exported note needs a pitch and positive gate within the Visit timeline.")
        velocity = gate.note.velocity
        if velocity is None:
            defaults += 1
            velocity = 80
        if not 1 <= velocity <= 127:
            raise ValueError("Exported note velocity must be a positive MIDI 7-bit value.")
        by_id[gate.note.track_id]["notes"].append({"start": start, "end": end, "pitch": gate.note.pitch, "velocity": velocity})
    if not gates or any(not track["notes"] for track in tracks):
        raise ValueError("Every exported track needs a note in the selected performance.")
    result = {"sourceSha256": digest(source), "planId": plan_id, "ppq": ppq, "durationTicks": duration,
              "title": core["song"]["title"], "tempo": tempo["bpm"], "meter": [meter["numerator"], meter["denominator"]],
              "tracks": tracks, "defaultedVelocities": defaults, "midiChannel": 0,
              "omitted": ["source-clips", "sections", "harmony", "lyrics", "notation", "performance-plan-editability"]}
    overlaps = []
    for track in tracks:
        ends = {}
        for note in sorted(track["notes"], key=lambda item: item["start"]):
            pitch, start = note["pitch"], note["start"]
            prior_end = ends.get(pitch, 0)
            if prior_end > start:
                overlaps.append({"code": "DAWPROJECT_SAME_PITCH_OVERLAP", "targetId": track["trackId"],
                                 "pitch": pitch, "performanceTick": start,
                                 "cause": ("Overlapping gates are exported to separate tracks." if isolate_overlaps else
                                           "The output preserves both gates; the receiver must keep them distinct.")})
            ends[pitch] = max(prior_end, note["end"])
    if overlaps:
        result["playbackFindings"] = overlaps
    if isolate_overlaps:
        result["tracks"], routes = separate_note_routes(tracks)
        result["overlapRouting"] = {"mode": "separate-tracks", "routes": routes,
                                    "requiresSeparateInstrumentInstances": bool(routes)}
    return result


def write_bundle(review, *, visit=True):
    root = Element("Project", version="1.0")
    SubElement(root, "Application", name="OSTF SDK Visit handoff example" if visit else "OSTF note exchange", version=SDK_VERSION)
    transport = SubElement(root, "Transport")
    SubElement(transport, "Tempo", unit="bpm", value=str(review["tempo"]))
    numerator, denominator = review["meter"]
    SubElement(transport, "TimeSignature", numerator=str(numerator), denominator=str(denominator))
    structure = SubElement(root, "Structure")
    arrangement = SubElement(root, "Arrangement")
    lanes = SubElement(arrangement, "Lanes", timeUnit="beats")
    ppq = review["ppq"]
    duration = beat(review["durationTicks"], ppq)
    for index, track in enumerate(review["tracks"], 1):
        track_id = f"track-{index}"
        entry = SubElement(structure, "Track", id=track_id, name=track["name"], contentType="notes", loaded="true")
        SubElement(entry, "Channel", id=f"channel-{index}", role="regular", audioChannels="2")
        lane = SubElement(lanes, "Lanes", track=track_id, timeUnit="beats")
        clips = SubElement(lane, "Clips", timeUnit="beats")
        clip = SubElement(clips, "Clip", time="0", duration=duration, playStart="0", playStop=duration, contentTimeUnit="beats")
        notes = SubElement(clip, "Notes", timeUnit="beats")
        for note in track["notes"]:
            SubElement(notes, "Note", time=beat(note["start"], ppq), duration=beat(note["end"] - note["start"], ppq),
                       channel=str(review["midiChannel"]), key=str(note["pitch"]), vel=str(note["velocity"] / 127))
    metadata = Element("MetaData")
    SubElement(metadata, "Title").text = review["title"]
    if visit:
        SubElement(metadata, "Comment").text = "Resolved MIDI notes from a finite OSTF performance. Keep the source OSTFP."
    output = BytesIO()
    with ZipFile(output, "w") as bundle:
        for name, element in [("project.xml", root), ("metadata.xml", metadata)]:
            payload = tostring(element, encoding="utf-8", xml_declaration=True)
            try:
                fromstring(payload)
            except ParseError as error:
                raise ValueError(f"{name} cannot represent the input text as XML.") from error
            bundle.writestr(ZipInfo(name), payload)
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--plan-id", required=True)
    parser.add_argument("--isolate-overlaps", action="store_true",
                        help="Place overlapping same-pitch gates on separate instrument tracks.")
    parser.add_argument("--accept", type=Path, help="Exact reviewed preview JSON")
    parser.add_argument("--output", type=Path, help="Write to a new DAWproject ZIP")
    args = parser.parse_args()
    if (args.accept is None) != (args.output is None):
        parser.error("Supply --accept and --output together")
    try:
        with args.archive.open("rb") as archive:
            source = archive.read(LIMITS.max_archive_bytes + 1)
        review = preview(source, args.plan_id, isolate_overlaps=args.isolate_overlaps)
        if args.output is not None:
            with args.accept.open("rb") as receipt:
                reviewed = receipt.read(LIMITS.max_archive_bytes + 1)
            if len(reviewed) > LIMITS.max_archive_bytes or json.loads(reviewed) != review:
                raise ValueError("Stale or modified preview.")
            output = write_bundle(review)
            write_new_handoff_file(args.output, output)
            review = {**review, "dawprojectSha256": digest(output)}
        print(json.dumps(review, indent=2))
    except UnsupportedVisitFields as error:
        print(json.dumps({"status": "refused", "findings": error.findings}, indent=2))
        parser.exit(1)
    except (SdkError, OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
