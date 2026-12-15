# SPDX-License-Identifier: MIT
"""Move a legacy retained clip's track binding onto its own DAWproject lane."""

import argparse
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
from xml.etree.ElementTree import Element, ParseError, fromstring, tostring
from zipfile import BadZipFile, ZipFile


capture = import_module("check-retained-dawproject-capture")
MEMBERS = {"project.xml", "metadata.xml", capture.WAVE_PATH}


def read_member(archive, name, limit):
    with archive.open(name) as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{name} exceeds the retained handoff limit.")
    return data


def upgrade(project):
    with ZipFile(BytesIO(project)) as archive:
        if sorted(archive.namelist()) != sorted(MEMBERS):
            raise ValueError("Expected a single retained-audio DAWproject with exactly three members.")
        xml = read_member(archive, "project.xml", 65536)
        if b"<!DOCTYPE" in xml or b"<!ENTITY" in xml:
            raise ValueError("Unsupported declarations in the saved project XML.")
        root = fromstring(xml.decode("utf-8-sig"))
        arrangements = root.findall("./Arrangement/Lanes")
        if (root.tag != "Project" or len(arrangements) != 1 or len(root.findall(".//Clip")) != 1
                or arrangements[0].attrib != {"timeUnit": "seconds"}):
            raise ValueError("Expected the retained audio arrangement in seconds with one clip.")
        lanes = arrangements[0]
        if len(lanes) != 1:
            raise ValueError("Expected a single retained audio lane.")
        child = lanes[0]
        if child.tag == "Lanes":
            track_id = child.get("track")
            clips = child.find("Clips")
            if child.attrib != {"track": track_id, "timeUnit": "seconds"} or len(child) != 1:
                raise ValueError("Unexpected fields on the retained track lane.")
            attributes = {"timeUnit": "seconds"}
        else:
            clips = child
            track_id = clips.get("track")
            attributes = {"track": track_id, "timeUnit": "seconds"}
        tracks = [track for track in root.findall("./Structure/Track") if track.get("id") == track_id]
        if (not track_id or len(tracks) != 1 or tracks[0].get("contentType") != "audio"
                or clips is None or clips.tag != "Clips" or clips.attrib != attributes or len(clips) != 1
                or clips[0].tag != "Clip" or len(clips[0].findall("./Audio/File")) != 1
                or clips[0].find("./Audio/File").attrib != {"path": capture.WAVE_PATH, "external": "false"}):
            raise ValueError("The track binding must identify the single embedded retained clip.")
        if child.tag == "Lanes":
            return project, track_id
        del clips.attrib["track"]
        lane = Element("Lanes", track=track_id, timeUnit="seconds")
        lane.append(clips)
        lanes[0] = lane
        output = BytesIO()
        with ZipFile(output, "w") as result:
            for entry in archive.infolist():
                if entry.filename == "project.xml":
                    payload = tostring(root, encoding="utf-8", xml_declaration=True)
                else:
                    limit = 65536 if entry.filename == "metadata.xml" else 2_000_000
                    payload = read_member(archive, entry.filename, limit)
                result.writestr(entry, payload)
        return output.getvalue(), track_id


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("original", "timeline_report", "source_observation", "destination"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        original, observation, (first, end), wave, _ = capture.checked_handoff(
            args.original, args.timeline_report, args.source_observation)
        upgraded, track = upgrade(original)
        with args.destination.open("xb") as stream:
            stream.write(upgraded)
    except (OSError, ValueError, KeyError, TypeError, BadZipFile, ParseError) as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps({"format": "OSTF-RetainedDawprojectLaneUpgrade-1", "trackId": track,
                      "changed": upgraded != original, "originalSha256": capture.digest(original),
                      "dawprojectSha256": capture.digest(upgraded), "sourceArchive": observation["archiveIdentity"],
                      "targetFrameRange": [first, end], "sampleRateHz": capture.RATE,
                      "waveSha256": capture.digest(wave)}, indent=2))


if __name__ == "__main__":
    main()
