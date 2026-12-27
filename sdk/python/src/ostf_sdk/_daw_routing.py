# SPDX-License-Identifier: MIT
"""Static stereo routing shared by the two Production Session projections."""
from math import log10
from xml.etree import ElementTree as ET


def destinations(channels, master, require):
    """Classify buses by actual incoming edges. Never guess from a display name."""
    direct = set()
    returns = set()
    buses = set()
    sends = set()
    for i, row in enumerate(channels):
        path = f"/channels/{i}"
        key = row["id"]
        target = row.get("outputChannelId")
        if row["kind"] == "bus":
            buses.add(key)
            require(target == master and not row.get("sends") and not row["solo"] and row["pan"] == 0
                    and row["audioChannels"] == 2, "unsupported", "BUS", path)
        elif key == master:
            require(target is None and not row.get("sends"), "unsupported", "MASTER", path)
        elif target != master:
            direct.add(target)
        require(isinstance(row.get("sends", []), list), "invalid", "SEND", path+"/sends")
        seen = set()
        for j, send in enumerate(row.get("sends", [])):
            sp = f"{path}/sends/{j}"
            dest = send["targetChannelId"]
            require(send["id"] and send["id"] not in sends and dest not in seen, "invalid", "DUPLICATE", sp)
            require(type(send["preFader"]) is bool and type(send["enabled"]) is bool and
                    type(send["gainDb"]) in (int, float), "invalid", "SEND", sp)
            require(-100 <= send["gainDb"] <= 24, "unsupported", "SEND_LEVEL", sp)
            sends.add(send["id"])
            seen.add(dest)
            returns.add(dest)
    require(direct <= buses and returns <= buses, "unsupported", "OUTPUT", "/channels")
    require(not direct & returns, "unsupported", "BUS_ROLE", "/channels")
    mapping = {master: "master"}
    counts = dict(submix=0, effect=0)
    for row in channels:
        key = row["id"]
        if key in buses:
            role = "effect" if key in returns else "submix"
            counts[role] += 1
            require(counts[role] <= 8, "limit", "BUSES", "/channels")
            mapping[key] = role + str(counts[role])
    return mapping, returns


def write_sends(strip, sends, outputs):
    if sends:
        group = ET.SubElement(strip, "Sends")
        for send in sends:
            node = ET.SubElement(group, "Send", destination=outputs[send["targetChannelId"]],
                                 type="pre" if send["preFader"] else "post")
            ET.SubElement(node, "Enable", value=str(send["enabled"]).lower())
            ET.SubElement(node, "Volume", unit="decibel", value=str(send["gainDb"]))


def read_buses(structure, master, require):
    mapping = {}
    counts = dict(submix=0, effect=0)
    for i, track in enumerate(structure):
        strip = track.find("Channel")
        role = strip.get("role", "regular")
        if role in ("regular", "master"):
            continue
        path = f"/project/Structure/Track[{i+1}]"
        require(role in counts and strip.get("id") and track.get("loaded", "true") == "true"
                and master and strip.get("destination") == master and strip.find("Sends") is None,
                "unsupported", "BUS", path)
        counts[role] += 1
        require(counts[role] <= 8, "limit", "BUSES", path)
        prefix = "bus" if role == "submix" else "return"
        mapping[strip.get("id")] = (role, f"{prefix}-{counts[role]}")
    return mapping


def read_sends(strip, buses, channel_id, legacy, require, path):
    result = []
    seen = set()
    for i, node in enumerate(strip.findall("Sends/Send")):
        sp = f"{path}/Sends/Send[{i+1}]"
        dest = node.get("destination")
        require(dest in buses and buses[dest][0] == "effect" and dest not in seen,
                "unsupported", "SEND_TARGET", sp)
        seen.add(dest)
        volume = node.find("Volume")
        require(volume.get("unit") in ("linear", "decibel"), "unsupported", "SEND_UNIT", sp)
        db = float(volume.attrib["value"])
        if volume.get("unit") == "linear":
            require(db > 0, "unsupported", "SILENT_GAIN", sp)
            db = 20*log10(db)
        require(-100 <= db <= 24, "unsupported", "SEND_LEVEL", sp)
        pre = node.get("type") == "pre"
        require(not legacy or (not pre and db <= 0), "unsupported", "LEGACY_SEND", sp)
        enable = node.find("Enable")
        result.append(dict(id=f"send-{channel_id}-{i+1}", targetChannelId=buses[dest][1],
                           gainDb=db, enabled=enable is None or enable.get("value") == "true", preFader=pre))
    return result


def summary(root):
    strips = root.findall("Structure/Track/Channel")
    sends = root.findall("Structure/Track/Channel/Sends/Send")
    return dict(submixes=sum(c.get("role") == "submix" for c in strips),
                returns=sum(c.get("role") == "effect" for c in strips), sends=len(sends),
                preFader=sum(s.get("type") == "pre" for s in sends),
                disabled=sum(s.find("Enable") is not None and s.find("Enable").get("value") == "false" for s in sends))
