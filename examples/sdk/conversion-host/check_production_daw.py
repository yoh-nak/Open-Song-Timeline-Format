"""Independent OSTFP 2.0 mixed track fixture with a shared, cropped PCM source."""
from hashlib import sha256
from io import BytesIO
import json
import struct
import wave
from zipfile import ZipFile, ZipInfo

from check_score_daw import fixture as score_fixture, worker

EXPORT = dict(source="ostfp@2.0.0", target=worker.DAW, options=dict(profile="production-daw-v1"))


IMPORT = dict(source=worker.DAW, target="ostfp@2.0.0", options=dict(ppq=960, projectId="mixed"))


LEGACY = dict(source="ostfp@1.2.0", target=worker.DAW)


def fixture(change=None, standalone=False, large=False, *, audio_only=False, pickup=False):
    score = json.loads(score_fixture())
    if pickup:
        add_pickup_loop(score)
    if not standalone or audio_only:
        score["tracks"].append(dict(id="mic", name="Mic", trackType="melodic", clips=[]))
    if audio_only:
        score["tracks"] = [score["tracks"][-1]]
        if standalone:
            score["timeline"]["duration"] = 4200
            last = score["timeline"]["sections"][-1]
            last["duration"] = 4200 - last["start"]
    raw = json.dumps(score).encode()
    buf = BytesIO()
    with wave.open(buf, "wb") as w:
        w.setparams((1, 2, 24000, 0, "NONE", ""))
        if large:
            from random import Random
            w.writeframes(Random(602).randbytes(6 * 1024 * 1024))
        else:
            w.writeframes(b"".join(struct.pack("<h", i % 5000 - 2500) for i in range(24000)))
    wav = buf.getvalue()
    digest = sha256(wav).hexdigest()
    defaults = dict(audioChannels=2, gainDb=0, pan=0, mute=False, solo=False, soloSafe=False, deviceIds=[])
    channels = [dict(defaults, id="strip"+t["id"], kind="track", trackId=t["id"], outputChannelId="master")
                for t in score["tracks"]]
    if standalone:
        channels.append(dict(defaults, id="stripmic", kind="audioTrack", outputChannelId="master"))
        if audio_only:
            channels[-1].update(id="right", name="Right")
    channels.append(dict(defaults, id="master", kind="master"))
    channels[0].update(gainDb=-6, pan=-0.25)
    regions = [dict(id=f"r{i}", channelId="stripmic", sourceAssetId="source", playbackMode="native",
                    startTick=start, durationTicks=length, sourceStartFrame=1000+i*4000,
                    sourceFrameCount=count, gainDb=0, mute=bool(i), fadeInTicks=48, fadeOutTicks=96)
               for i, (start, length, count) in enumerate([(480, 960, 12000), (3360, 840, 14400)])]
    if standalone and audio_only:
        regions[1]["channelId"] = "right"
    prod = dict(profile="OSTF-Production-Session", profileVersion="0.8.0",
                score=dict(formatVersion="6.0.0", sha256=sha256(raw).hexdigest()),
                channels=channels, devices=[], audioRegions=regions,
                assets=[dict(id="source", purpose="audioSource", uri="audio/take.wav", sha256=digest,
                             mediaType="audio/wav", sampleRateHz=24000, frameCount=3 * 1024 * 1024 if large else 24000, audioChannels=1)])
    if change:
        change(prod)
    session = json.dumps(prod).encode()
    manifest = dict(packageFormat="OSTFP", packageVersion="2.0.0", projectId="mixed", title="Mixed",
                    score=dict(path="score.ostf", format="OSTF", version="6.0.0", sha256=sha256(raw).hexdigest()),
                    documents=[dict(id="session", role="productionSession", path="session.json",
                                    family=prod["profile"], version=prod["profileVersion"], required=True,
                                    sha256=sha256(session).hexdigest())],
                    assets=[dict(id="take", path="audio/take.wav", purpose="audioSource",
                                 sha256=digest, sizeBytes=len(wav), mediaType="audio/wav")],
                    bindings=[dict(assetId="take", documentPath="session.json",
                                   resourceKind="productionAsset", resourceId="source")])
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        for name, b in [("mimetype", b"application/vnd.ostf-project+zip"), ("manifest.json", json.dumps(manifest)),
                        ("score.ostf", raw), ("session.json", session), ("audio/take.wav", wav)]:
            z.writestr(ZipInfo(name), b)
    return buf.getvalue()

def add_pickup_loop(score):
    """One pickup, then three equal passes, alongside two native audio regions."""
    clip = score["tracks"][0]["clips"][1]
    note, = clip["notes"]
    clip["notes"] = [dict(note, id="pre", start=-480, duration=480, pitch=55)]
    for i in range(3):
        clip["notes"].append(dict(note, id=f"pass{i}", start=i*960+240, duration=480))


def audio_stop_fixture(*, duration=True, stop=None, seconds=False):
    """A 24 kHz WAV loops from 0.1 to 0.3 seconds, ending on a partial pass."""
    _, data = worker.prepare(EXPORT, fixture(standalone=True))
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = next(g for g in root.iter("Clips") if g.find("Clip/Audio") is not None)
    clip = group[0]
    if seconds:
        group.set("timeUnit", "seconds")
        clip.attrib.update(time="0.25", duration="0.5")
        del group[1:]
    clip.attrib.update(loopStart="0.1", loopEnd="0.3", playStart="0.1",
                       playStop=stop if stop is not None else ("0.25" if duration else "0.6"))
    if not duration:
        del clip.attrib["duration"]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def cursor_fixture(play="0.875"):
    """Shared native WAV with a playback cursor in the first note of a loop."""
    req = dict(EXPORT, options=dict(EXPORT["options"], noteLoopTicks={"c01": 960}))
    _, data = worker.prepare(req, fixture(pickup=True))
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    root.find(".//Clip[@loopEnd]").set("playStart", play)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def stop_fixture(*, loop=False, duration=True, stop="1.25", score_only=False):
    """A note clip with two partial gates or an independent loop over a shared WAV."""
    if score_only:
        score = json.loads(score_fixture())
        opts = dict(profile="score-daw-v1")
        if loop:
            add_pickup_loop(score)
            opts.update(noteLoopTicks={"c01": 960})
        data = worker.prepare(dict(source=worker.CORE, target=worker.DAW, options=opts), json.dumps(score).encode())[1]
    else:
        data = cursor_fixture() if loop else worker.prepare(EXPORT, fixture())[1]
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    node = root.find(".//Clip[@loopEnd]" if loop else ".//Clip[Notes]")
    if loop:
        node.set("playStart", "0.875")
    else:
        node.set("playStart", "0.75")
        notes = node.find("Notes")
        from xml.etree import ElementTree as ET
        ET.SubElement(notes, "Note", dict(notes[0].attrib, time="1.25", duration="0.5", key="69"))
    if not duration:
        del node.attrib["duration"]
    node.set("playStop", stop)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def local_marker_fixture(*, count=3, both=True, long_names=False, grouped=False):
    """Plain note tracks with no shared notes or routed windows."""
    from xml.etree import ElementTree as ET
    _, data = worker.prepare(EXPORT, fixture())
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    groups = root.findall("Arrangement/Lanes/Lanes/Clips")
    for track, group in enumerate(groups[:2 if both else 1]):
        if track == 0:
            tail = group[-1]
            assert not len(tail)
            tail.attrib.update(name="終端", enable="true")
        for i in range(count - int(track == 0)):
            name = ("空" * 1024 if long_names else f"空白 & <{i}>")
            group.insert(i, ET.Element("Clip", time=str(i / 4), duration="0.25",
                                       name=name, enable="true" if i % 2 else "false"))
        if grouped:
            lane = root.findall("Arrangement/Lanes/Lanes")[track]
            split = [i for i, c in enumerate(group) if len(c)][1]
            ET.SubElement(lane, "Clips", timeUnit="beats").extend(group[split:])
            del group[split:]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def local_curve_fixture(*, gain=False, slot=1, mode="linear", single=False, clock="beats", **options):
    """Direct automation before, between or after two note lists."""
    from xml.etree import ElementTree as ET
    data = local_marker_fixture(grouped=True, **options)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    for lane in root.findall("Arrangement/Lanes/Lanes")[:2]:
        if len(lane.findall("Clips")) != 2:
            continue
        first, second = lane.findall("Clips")
        if single:
            first.extend(second)
            lane.remove(second)
        if clock == "inherited":
            lane.set("timeUnit", "seconds")
            first.set("timeUnit", "beats")
        track = lane.get("track")
        channel = root.find(f"Structure/Track[@id='{track}']/Channel")
        for i, tag in enumerate(("Pan", "Volume") if gain else ("Pan",)):
            param = channel.find(tag)
            if i:
                param.attrib.update(unit="decibel", value="0")
            param.set("id", ("gain-" if i else "pan-") + track)
            curve = ET.Element("Points", unit=param.get("unit"))
            if i:
                curve.set("timeUnit", "beats")
            elif clock == "seconds":
                curve.set("timeUnit", "seconds")
            ET.SubElement(curve, "Target", parameter=param.get("id"))
            values = ("-12.0", "-3.0") if i else ("0.125", "0.875")
            for time, value in zip(("0.5", "2.5"), values):
                if not i and clock != "beats":
                    from fractions import Fraction
                    time = str(float(worker.archive_model.step_clock(root)[1](Fraction(time))))
                ET.SubElement(curve, "RealPoint", time=time, value=value, interpolation=mode)
            lane.insert(slot + i, curve)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def local_clip_clock_fixture(*, content="beats", inherited=False, curves=True, count=3, inline=False):
    """Seconds placements, per-clip content clocks and inline or separate spacers."""
    from xml.etree import ElementTree as ET
    from fractions import Fraction
    data = local_curve_fixture(single=True, clock="inherited" if inherited else "seconds", count=count)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    seconds = worker.archive_model.step_clock(root)[1]
    for lane in root.findall("Arrangement/Lanes/Lanes")[:2]:
        group = lane.find("Clips")
        markers = ET.Element("Clips", timeUnit="beats")
        markers.extend(c for c in group if not len(c))
        group[:] = [c for c in group if len(c)]
        if inherited:
            group.attrib.clear()
        else:
            group.set("timeUnit", "seconds")
        for index, clip in enumerate(group):
            unit = content[index] if isinstance(content, tuple) else content
            at = Fraction(clip.get("time"))
            origin = seconds(at)
            clip.attrib.update(time=str(float(origin)), contentTimeUnit=unit,
                               duration=str(float(seconds(at + Fraction(clip.get("duration"))) - origin)))
            if unit == "seconds":
                for note in clip[0]:
                    start = at + Fraction(note.get("time"))
                    end = start + Fraction(note.get("duration"))
                    note.attrib.update(time=str(float(seconds(start) - origin)),
                                       duration=str(float(seconds(end) - seconds(start))))
        if not curves:
            lane[:] = [group]
        if inline:
            for clip in markers:
                at = Fraction(clip.get("time"))
                clip.attrib.update(time=str(float(seconds(at))),
                                   duration=str(float(seconds(at + Fraction(clip.get("duration"))) - seconds(at))))
                group.insert(1, clip)
        else:
            lane.append(markers)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def repeated_marker_fixture(**options):
    """Twenty-four long labels with absent, enabled and disabled states."""
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(routed_markers_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = root.find("Arrangement/Lanes/Lanes[@track='track1']").findall("Clips")[-1]
    markers = [c for c in group if not len(c) and not c.get("reference")]
    for i in range(21):
        markers.append(ET.SubElement(group, "Clip", time=str(i / 4), duration="0.25"))
    for i, clip in enumerate(markers):
        clip.set("name", ("歌" if i % 2 else "空") * 1024)
        if i % 3:
            clip.set("enable", "true" if i % 3 == 1 else "false")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def routed_markers_fixture(*, named=False, long_names=False, **options):
    """Multiple silent intervals, with the song end on this or another track."""
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(plain_destination_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes[@track='track1']")
    group = lane.findall("Clips")[-1]
    group.insert(0, ET.Element("Clip", time="1.25", duration="0.5"))
    group.append(ET.Element("Clip", time="6.5", duration="0.25"))
    if named:
        markers = [c for c in group if not len(c) and not c.get("reference")]
        markers[0].attrib.update(name='休符 & <A> "1"', enable="false")
        markers[1].attrib.update(name="終端", enable="true")
        markers[2].set("name", "")
        if long_names:
            for i, clip in enumerate(markers):
                clip.set("name", ("歌声" * 511) + "・" + str(i))
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def plain_destination_fixture(*, destination="siblings", depth=1, **options):
    """One or two local beat groups without automation, with incoming note visits."""
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(curve_route_fixture(destination="groups", **options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes[@track='track3']")
    first, last = lane
    lane[:] = []
    parts = ((first, "first"), (last, "last"))
    if destination in ("single", "explicit", "seconds"):
        first.extend(last)
        if destination == "explicit":
            first.set("timeUnit", "beats")
        parts = ((first, None),)
    for group, direct in parts:
        node = lane
        if destination != direct:
            for _ in range(depth):
                node = ET.SubElement(node, "Lanes", timeUnit="beats")
        if destination == "seconds":
            node.set("timeUnit", "seconds")
        node.append(group)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def mixed_depth_fixture(*, depth=1, direct_last=False, outer_curves=False, **options):
    """Keep one local group on the destination and one under its child lanes."""
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(curve_route_fixture(destination="mixed", **options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes[@track='track3']")
    first, pan, gain, last = lane
    lane[:] = []
    if not direct_last:
        lane.append(first)
    if outer_curves:
        lane.extend((pan, gain))
    node = lane
    for _ in range(depth):
        node = ET.SubElement(node, "Lanes", timeUnit="beats")
    if not outer_curves:
        node.extend((pan, gain))
    node.append(first if direct_last else last)
    if direct_last:
        lane.append(last)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def nested_destination_fixture(*, depth=1, separate=False, **options):
    """Route into two local note groups and pan/gain curves under child lanes."""
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(curve_route_fixture(destination="mixed", **options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes[@track='track3']")
    children = list(lane)
    lane[:] = []
    for part in ([children[:-1], children[-1:]] if separate else [children]):
        node = lane
        for _ in range(depth):
            node = ET.SubElement(node, "Lanes", timeUnit="beats")
        for child in part:
            if child.tag == "Clips":
                child.set("timeUnit", "beats")
            node.append(child)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def curve_route_fixture(*, destination="pan", before=False, **options):
    """Note visits routed to a strip with pan, gain or two local clip groups."""
    from xml.etree import ElementTree as ET
    grouped = destination in ("groups", "mixed")
    source = multi_route_fixture(destination="populated" if grouped else "lane", **options)
    model = worker.archive_model.unpack(source, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lanes = root.find("Arrangement/Lanes")
    lane = lanes.find("Lanes[@track='track3']")
    if before:
        lanes.remove(lane)
        lanes.insert(0, lane)
    channel = root.find("Structure/Track[@id='track3']/Channel")
    for tag, values in (("Pan", ("0.125", "0.875")), ("Volume", ("-12", "0"))):
        if destination == "groups" or (destination == "pan" and tag != "Pan"):
            continue
        param = channel.find(tag)
        if tag == "Volume":
            param.attrib.update(unit="decibel", value="0")
        param.set("id", "dest" + tag)
        curve = ET.SubElement(lane, "Points", unit=param.get("unit"), timeUnit="beats")
        ET.SubElement(curve, "Target", parameter=param.get("id"))
        for time, value in zip(("0.5", "2.5"), values):
            ET.SubElement(curve, "RealPoint", time=time, value=value, interpolation="linear")
    if grouped:
        first = lane.find("Clips")
        second = ET.SubElement(lane, "Clips", timeUnit="beats")
        second.append(first[1])
        del first[1]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def multi_route_fixture(*, destination="absent", **options):
    """Two different note targets. One may have no arrangement lane yet."""
    from copy import deepcopy
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(routed_note_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    structure = root.find("Structure")
    lanes = root.find("Arrangement/Lanes")
    structure[2].set("id", "track4")
    lanes.find("Lanes[@track='track3']").set("track", "track4")
    track = deepcopy(structure[1])
    track.attrib.update(id="track3", name="Part 3")
    structure.insert(2, track)
    if destination != "absent":
        lane = ET.Element("Lanes", track="track3")
        if destination == "populated":
            lane.append(deepcopy(lanes.find("Lanes[@track='track2']/Clips")))
            for ref in lane[0].findall("Clip[@reference]"):
                lane[0].remove(ref)
        elif destination == "clips":
            ET.SubElement(lane, "Clips")
        else:
            assert destination == "lane"
        lanes.insert(2, lane)
    other = next(g for g in lanes.iter("Clips") if g.find("Clip/Notes[@id='otherNotes']") is not None)
    other.set("track", "track3")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def adjacent_routed_fixture(**options):
    """Two independent routed parents before the same local clip or end marker."""
    from copy import deepcopy
    model = worker.archive_model.unpack(routed_note_fixture(fully=True, **options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = next(g for g in root.findall("Arrangement/Lanes/Lanes/Clips") if g.find("Clip/Lanes") is not None)
    first = group.find("Clip[Lanes]")
    second = deepcopy(first)
    for parent, remove in ((first, 1), (second, 0)):
        siblings = next(l for l in parent.iter("Lanes") if len(l.findall("Lanes")) == 2)
        del siblings[remove]
    group.insert(list(group).index(first) + 1, second)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def routed_note_fixture(*, group=False, fully=False, **options):
    """Route one of two shared sources to a second populated note track."""
    model = worker.archive_model.unpack(lane_source_fixture(pair=True, **options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lanes = root.findall("Arrangement/Lanes/Lanes")
    owner = next(l for l in lanes if l.find("Clips/Clip/Lanes") is not None)
    dest = next(l for l in lanes if l is not owner and l.find("Clips/Clip/Notes") is not None)
    child = next(l for l in owner.iter("Lanes") if l.find("Clips/Clip/Notes[@id='sharedNotes']") is not None)
    (child.find("Clips") if group else child).set("track", dest.get("track"))
    if fully:
        owner.find("Clips/Clip/Lanes").set("track", dest.get("track"))
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def lane_source_fixture(*, explicit=False, **options):
    """Place siblings in separate beat lanes under a shared parent window."""
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(nested_source_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    for clip in root.findall(".//Clip[Clips]"):
        group = clip[0]
        clip.remove(group)
        lanes = ET.SubElement(clip, "Lanes", timeUnit="beats")
        for child in group:
            lane = ET.SubElement(lanes, "Lanes")
            ET.SubElement(lane, "Clips", timeUnit="beats").append(child)
    if explicit:
        for lane in root.findall("Arrangement/Lanes/Lanes"):
            for placement in lane.findall("Clips/Clip"):
                for group in placement.iter():
                    if group.tag in ("Lanes", "Clips"):
                        group.set("track", lane.get("track"))
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def nested_source_fixture(*, depth=1, pair=False, parent_loop=False, siblings=False, **options):
    """Put one or two separately referenced note groups inside beat containers."""
    from copy import deepcopy
    from xml.etree import ElementTree as ET
    model = worker.archive_model.unpack(shared_loop_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = next(g for g in root.iter("Clips") if g.find("Clip/Notes[@id='sharedNotes']") is not None)
    leaf = next(c for c in group if c.find("Notes[@id='sharedNotes']") is not None)
    outer = ET.Element("Clip", time=leaf.get("time"), duration=leaf.get("duration"), contentTimeUnit="beats")
    group[list(group).index(leaf)] = outer
    if parent_loop:
        outer.attrib.update(loopStart="0", loopEnd="2.5")
    for i in range(depth):
        children = ET.SubElement(outer, "Clips", timeUnit="beats")
        if i + 1 < depth:
            outer = ET.SubElement(children, "Clip", time="0", duration="4")
    leaf.attrib.update(time="0", duration="4")
    children.append(leaf)
    if pair:
        other = deepcopy(leaf)
        other.set("name", "Other")
        other[0].set("id", "otherNotes")
        other[0][0].set("key", "67")
        children.append(other)
        destinations = next(g for g in root.iter("Clips") if g.find("Clip[@reference]") is not None)
        ref = deepcopy(destinations.find("Clip[@reference]"))
        ref.set("reference", "otherNotes")
        destinations.append(ref)
    if siblings:
        for ref in group.findall("Clip[@reference]"):
            group.remove(ref)
            # The sibling list is in beats, even when the outer placements use seconds.
            ref.attrib.update(time="0", duration="3")
            children.insert(0 if options.get("forward") else len(children), ref)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def shared_loop_fixture(*, mode="trim", forward=False, cross=False, start="1.5", seconds=False):
    """A looping source and an independent placement of the original notes."""
    from fractions import Fraction
    from xml.etree import ElementTree as ET
    data = linked_note_fixture(mode=mode, forward=forward, cross=cross)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    source = next(c for c in root.iter("Clip") if c.find("Notes[@id='sharedNotes']") is not None)
    source.attrib.update(playStart=start, loopStart="0", loopEnd="2", duration="4")
    if seconds:
        _, clock = worker.archive_model.step_clock(root)
        for group in list(root.findall("Arrangement/Lanes/Lanes/Clips")):
            if source not in group:
                continue
            lane = next(l for l in root.iter("Lanes") if group in l)
            group.set("timeUnit", "seconds")
            for clip in list(group):
                if not len(clip) and not clip.get("reference"):
                    group.remove(clip)
                    ET.SubElement(lane, "Clips", timeUnit="beats").append(clip)
                    continue
                at = Fraction(clip.get("time"))
                stop = at + Fraction(clip.get("duration"))
                clip.attrib.update(time=str(float(clock(at))), duration=str(float(clock(stop)-clock(at))),
                                   contentTimeUnit="beats")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def later_visit_fixture(*, layout="direct", start="2.25", length="2", **options):
    """A loop entered partway through the first gate, recovering it on a later visit."""
    from fractions import Fraction
    if layout == "shared":
        data = inline_window_fixture(window="loop", **options)
    else:
        data = standalone_note_fixture(window="loop", nested=layout == "nested", **options)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    leaf = root.find(".//Clip[@name='Counter']")
    leaf.attrib.pop("playStop")
    leaf.set("playStart", start)
    if layout == "direct" and options.get("seconds"):
        to_beat, clock = worker.archive_model.step_clock(root)
        at = Fraction(leaf.get("time"))
        length = str(float(clock(to_beat(at) + Fraction(length)) - at))
    leaf.set("duration", length)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def standalone_note_fixture(*, nested=False, **options):
    """Independent beat notes, optionally nested, with no shared reference."""
    from fractions import Fraction
    model = worker.archive_model.unpack(inline_window_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    outer = next(c for c in root.findall("Arrangement/Lanes/Lanes/Clips/Clip")
                 if c.find(".//Clip[@name='Counter']") is not None)
    group = next(g for g in root.iter("Clips") if outer in g)
    siblings = next(g for g in outer.iter("Clips") if g.find("Clip[@name='Counter']") is not None)
    siblings.remove(siblings.find("Clip[@reference]"))
    if options.get("forward"):
        siblings[0].find("Notes").set("timeUnit", "beats")
    root.find(".//Notes[@id='sharedNotes']").attrib.pop("id")
    if not nested:
        leaf = siblings[0]
        leaf.set("time", outer.get("time"))
        if group.get("timeUnit") == "seconds":
            leaf.set("contentTimeUnit", "beats")
            if "duration" in leaf.attrib:
                to_beat, clock = worker.archive_model.step_clock(root)
                at = Fraction(leaf.get("time"))
                span = clock(to_beat(at) + Fraction(leaf.get("duration"))) - at
                leaf.set("duration", str(float(span)))
        group[list(group).index(outer)] = leaf
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def inline_window_fixture(*, window="bounded", **options):
    """A local beat cursor inside a partial or repeating parent."""
    from fractions import Fraction
    model = worker.archive_model.unpack(partial_note_fixture(split=window.startswith("split"), **options),
                                        worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    leaf = root.find(".//Clip[@name='Counter']")
    for event in leaf.find("Notes"):
        event.set("time", str(float(Fraction(event.get("time")) + 2)))
    leaf.set("playStart", "2")
    if window != "start":
        leaf.set("playStop", "3" if window.endswith("derived") else "2.875")
    if window.endswith("derived"):
        del leaf.attrib["duration"]
    if "loop" in window:
        leaf.attrib.update(loopStart="2", loopEnd="3")
        leaf.set("duration", "2")
        if window == "loop":
            parent = next(c for c in root.iter("Clip") if c.find("Clips") is not None
                          and c.find(".//Clip[@name='Counter']") is not None)
            parent.attrib.pop("playStart")
            length = Fraction(4)
            if options.get("seconds"):
                to_beat, clock = worker.archive_model.step_clock(root)
                at = Fraction(parent.get("time"))
                length = clock(to_beat(at) + length) - at
            parent.set("duration", str(float(length)))
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def partial_note_fixture(*, split=True, **options):
    """Two intact gates inside one trimmed pass or opposite halves of a loop."""
    from copy import deepcopy
    from fractions import Fraction
    model = worker.archive_model.unpack(mixed_branch_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    parent = next(c for c in root.iter("Clip") if c.find("Clips") is not None
                  and c.find(".//Clip[@name='Counter']") is not None)
    parent.set("playStart", "2" if split else "1.625")
    if split:
        parent.attrib.update(loopStart="1", loopEnd="2.5")
    length = Fraction("1.5" if split else "0.75")
    if options.get("seconds"):
        to_beat, clock = worker.archive_model.step_clock(root)
        at = Fraction(parent.get("time"))
        length = clock(to_beat(at) + length) - at
    parent.set("duration", str(float(length)))
    notes = parent.find(".//Clip[@name='Counter']/Notes")
    notes[0].set("duration", "0.25")
    second = deepcopy(notes[0])
    second.attrib.update(time="0.625", key="73")
    notes.append(second)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def mixed_branch_fixture(**options):
    """A direct beat clip alongside a shared reference."""
    from copy import deepcopy
    model = worker.archive_model.unpack(branched_note_fixture(**options), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    sibling = root.find(".//Clip[@name='Counter']")
    sibling.attrib.pop("reference")
    sibling.set("duration", "1")
    source = root.find(".//Notes[@id='counterNotes']")
    source.attrib.pop("id")
    events = deepcopy(source)
    for note in events:
        note.attrib.update(time="0.125", duration="0.625")
    sibling.append(events)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def branched_note_fixture(*, forward=False, cross=False, mode="trim", depth=1, seconds=False,
                          window=None, distinct=True):
    """Two sibling references, optionally sharing a source or targeting different tracks."""
    from xml.etree import ElementTree as ET
    data = placed_note_fixture(forward=forward, cross=cross, mode=mode, depth=depth,
                               seconds=seconds, window=window)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = next(g for g in root.iter("Clips") if g.find("Clip[@reference='sharedNotes']") is not None)
    key = "sharedNotes"
    if distinct:
        key = "counterNotes"
        root.find("Arrangement/Lanes/Lanes[@track='track2']/Clips/Clip/Notes").set("id", key)
    sibling = ET.Element("Clip", time="1.5", duration="2", reference=key, name="Counter")
    group.insert(0 if forward else 1, sibling)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def placed_note_fixture(*, forward=False, cross=False, mode="trim", depth=0, seconds=False, window=None):
    """Place a beat reference inside containers or on an absolute seconds list."""
    from fractions import Fraction
    from xml.etree import ElementTree as ET
    data = linked_note_fixture(forward=forward, cross=cross, mode=mode)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    ref = root.find(".//Clip[@reference='sharedNotes']")
    if depth:
        owner = next(g for g in root.iter("Clips") if ref in g)
        at = list(owner).index(ref)
        outer = ET.Element("Clip", time="3", duration="4", contentTimeUnit="beats")
        owner[at] = outer
        if window == "loop":
            outer.attrib.update(playStart="1.25", loopStart="1", loopEnd="2.5")
        elif window == "head":
            outer.set("playStart", "1.75")
        elif window == "tail":
            outer.set("duration", "2.5")
        for i in range(depth):
            group = ET.SubElement(outer, "Clips", timeUnit="beats")
            if i+1 < depth:
                outer = ET.SubElement(group, "Clip", time="0", duration="4", contentTimeUnit="beats")
        ref.set("time", "1")
        group.append(ref)
    if seconds:
        _, clock = worker.archive_model.step_clock(root)
        for lane in root.findall("Arrangement/Lanes/Lanes"):
            group = lane.find("Clips")
            if group.find(".//Notes[@id='sharedNotes']") is None and ref not in group.iter("Clip"):
                continue
            markers = [c for c in group if not len(c) and not c.get("reference")]
            if markers:
                group[:] = [c for c in group if c not in markers]
                ET.SubElement(lane, "Clips", timeUnit="beats").extend(markers)
            group.set("timeUnit", "seconds")
            for clip in group:
                start = Fraction(clip.get("time"))
                end = start + Fraction(clip.get("duration"))
                clip.attrib.update(time=str(float(clock(start))), duration=str(float(clock(end)-clock(start))),
                                   contentTimeUnit="beats")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def linked_note_fixture(*, forward=False, cross=False, mode="trim"):
    """One intact note source and a beat-based placement on this or another track."""
    data = shared_note_fixture(loop=mode == "loop")
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    first, other = root.findall("Arrangement/Lanes/Lanes/Clips")[:2]
    source, ref = first[:2]
    del source.attrib["playStart"], source.attrib["playStop"]
    if mode == "plain":
        del ref.attrib["playStart"], ref.attrib["playStop"]
    if cross:
        first.remove(ref)
        other.append(ref)
        if forward:
            lane = root.find("Arrangement/Lanes")
            lane[0], lane[1] = lane[1], lane[0]
    elif forward:
        first[0], first[1] = ref, source
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def shared_note_fixture(*, score_only=False, nested=False, loop=False, forward=False):
    """Two placements of the same notes, one trimmed at the head, one at the tail."""
    from xml.etree import ElementTree as ET
    data = stop_fixture(score_only=score_only)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    clips = root.find("Arrangement/Lanes/Lanes/Clips")
    first, second = clips[:2]
    first.find("Notes").set("id", "sharedNotes")
    second.clear()
    second.attrib.update(reference="sharedNotes", time="4", duration="3", playStart="1.25", playStop="2")
    if loop:
        second.attrib.update(loopStart="1.25", loopEnd="2.25")
    if nested:
        clips.remove(second)
        outer = ET.SubElement(clips, "Clip", time="4", duration="3")
        second.set("time", "0")
        ET.SubElement(outer, "Clips", timeUnit="beats").append(second)
    if forward:
        clips[:] = list(reversed(clips))
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def seconds_note_fixture(*, score_only=False, loop=False, derived=False):
    """Shared beat notes at 1.25 and 2.7 seconds. Tempo changes at 1.5 seconds."""
    data = shared_note_fixture(score_only=score_only)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    clips = root.find("Arrangement/Lanes/Lanes/Clips")
    # Keep the generated silent end marker on the beat clock.
    if len(clips) > 2:
        from xml.etree import ElementTree as ET
        spacer = ET.SubElement(root.find("Arrangement/Lanes/Lanes"), "Clips")
        spacer.extend(clips[2:])
        del clips[2:]
    clips.set("timeUnit", "seconds")
    first, second = clips[:2]
    first.attrib.update(time="1.25", duration="1", contentTimeUnit="beats")
    second.attrib.update(time="2.7", duration="1.8", contentTimeUnit="beats")
    if loop:
        second.attrib.update(loopStart="1.25", loopEnd="2.25")
    if derived:
        first.set("playStop", "1.75")
        del first.attrib["duration"]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def nested_seconds_fixture(*, score_only=False, routed=False, derived=False, loop=False):
    """Reuse a local seconds list under two different positions in the tempo map."""
    from xml.etree import ElementTree as ET
    data = stop_fixture(score_only=score_only)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = root.find("Arrangement/Lanes/Lanes/Clips")
    first, second = group[:2]
    notes = first.find("Notes")
    first.clear()
    first.attrib.update(time="2", duration="2", contentTimeUnit="beats")
    shared = ET.SubElement(first, "Clips", id="phrase", timeUnit="seconds")
    inner = ET.SubElement(shared, "Clip", time="0.25", contentTimeUnit="beats",
                          playStart="0.5", playStop="1.25", name="Local phrase")
    if not derived:
        inner.set("duration", "0.75")
    if loop:
        inner.attrib.update(loopStart="0.5", loopEnd="1.0")
    if routed:
        notes.set("track", root.findall("Structure/Track")[1].get("id"))
    inner.append(notes)
    second.clear()
    second.attrib.update(time="4", duration="2", contentTimeUnit="beats", reference="phrase")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def nested_gate_fixture(*, score_only=False, routed=False, derived=False, loop=False):
    """A shared seconds list with seconds content, crossing a tempo change only once."""
    data = nested_seconds_fixture(score_only=score_only, routed=routed, derived=derived, loop=loop)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    inner = root.find("Arrangement/Lanes/Lanes/Clips/Clip/Clips/Clip")
    inner.set("contentTimeUnit", "seconds")
    notes = inner.find("Notes")
    notes.set("timeUnit", "seconds")
    notes[0].attrib.update(time="0.5", duration="0.5")
    del notes[1:]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def mixed_pan_fixture(*, local=False, inherited=True, beat=False):
    """A mixed pan curve plus an independent uniform volume curve."""
    source = local_seconds_fixture if local else seconds_automation_fixture
    data = source(inherited=inherited, mode="linear")
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    pan = root.find(".//Points[@unit='normalized']")
    if beat:
        pan.set("timeUnit", "beats")
    pan[1].set("interpolation", "hold")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def local_seconds_fixture(*, inherited=True, mode="linear"):
    """Repeat one seconds-based envelope on both sides of a tempo change."""
    from xml.etree import ElementTree as ET
    data = seconds_automation_fixture(inherited=False, mode=mode)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    group = ET.SubElement(lane, "Clips", timeUnit="beats")
    first = ET.SubElement(group, "Clip", time="2", duration="3", contentTimeUnit="beats")
    local = ET.SubElement(first, "Lanes", id="sharedAutomation")
    if inherited:
        local.set("timeUnit", "seconds")
    for curve, base, peak in zip(lane.findall("Points"), ("0.375", "-6"), ("0.75", "-12")):
        lane.remove(curve)
        local.append(curve)
        if inherited:
            del curve.attrib["timeUnit"]
        curve[1].attrib.update(time="0", value=base)
        curve[2].attrib.update(time="0.75", value=peak)
        ET.SubElement(curve, "RealPoint", time="1", value=base, interpolation=mode)
    ET.SubElement(group, "Clip", time="5", duration="2", contentTimeUnit="beats", reference="sharedAutomation")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def split_note_envelope_fixture(*, inherited=True, mode="linear", siblings=False, last=False):
    """Two inline beat lists share a track and a trailing empty interval."""
    from xml.etree import ElementTree as ET
    data = mixed_note_envelope_fixture(inherited=inherited, mode=mode, last=last)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    group = lane.find("Lanes")
    clips = group.find("Clips")
    clips.set("timeUnit", "beats")
    dest = ET.SubElement(lane, "Lanes", id="secondPhrase") if siblings else group
    second = ET.SubElement(dest, "Clips", timeUnit="beats")
    second.extend(list(clips)[1:])
    del clips[1:]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def mixed_note_envelope_fixture(*, inherited=True, mode="linear", nested=False, last=False):
    """One note group and two curves, optionally inside two levels of lanes."""
    from xml.etree import ElementTree as ET
    data = seconds_automation_fixture(inherited=inherited, mode=mode)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    group = ET.Element("Lanes", id="phraseControls")
    inner = ET.SubElement(group, "Lanes", id="phraseContent") if nested else group
    children = list(lane)
    if last:
        children.append(children.pop(0))
    inner.extend(children)
    lane[:] = [group]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def seconds_automation_fixture(*, inherited=True, mode="linear"):
    """Pan and dB gain from 0.5 to 2.5 seconds across a tempo step at 1.5 s."""
    from xml.etree import ElementTree as ET
    _, data = worker.prepare(EXPORT, fixture())
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    if inherited:
        lane.set("timeUnit", "seconds")
        lane.find("Clips").set("timeUnit", "beats")
    channel = root.find("Structure/Track/Channel")
    channel.find("Volume").attrib.update(value="-6", unit="decibel")
    for tag, values in (("Pan", ("0.125", "0.875")), ("Volume", ("-12", "0"))):
        param = channel.find(tag)
        param.set("id", "curve" + tag)
        curve = ET.SubElement(lane, "Points", unit=param.get("unit"))
        if not inherited:
            curve.set("timeUnit", "seconds")
        ET.SubElement(curve, "Target", parameter=param.get("id"))
        for time, value in zip(("0.5", "2.5"), values):
            ET.SubElement(curve, "RealPoint", time=time, value=value, interpolation=mode)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def shared_audio_clock_fixture(*, kind="Clips", forward=False, stop=False, trim=False, reuse=False):
    """One 24 kHz WAV placed first in seconds and then under a beat parent."""
    from xml.etree import ElementTree as ET
    _, data = worker.prepare(EXPORT, fixture())
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes[@track='track3']")
    lane.set("timeUnit", "seconds")
    group = lane.find("Clips")
    del group[1:]
    group.attrib.clear()
    source = group
    if kind == "Lanes":
        lane.remove(group)
        source = ET.SubElement(lane, "Lanes")
        source.append(group)
    source.set("id", "sharedAudio")
    clip = group[0]
    clip.attrib.update(time="0.5", playStart="0.125", duration="0.4375", fadeInTime="0.05", fadeOutTime="0.05")
    clip.attrib.pop("fadeTimeUnit", None)
    if stop:
        clip.set("playStop", "0.375")
    if reuse:
        clip.find("Audio").set("id", "recording")
        ET.SubElement(group, "Clip", reference="recording", contentTimeUnit="seconds",
                      time="1", duration="0.4375", playStart="0.25")
    target = ET.SubElement(lane, "Clips", timeUnit="beats")
    parent = ET.SubElement(target, "Clip", reference="sharedAudio", time="5", duration="2", contentTimeUnit="beats")
    if trim:
        parent.set("playStart", "0.71875")
    if forward:
        lane.remove(target)
        lane.insert(0, target)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def shared_curve_fixture(*, mode="linear", inherited=True, forward=False):
    """Reuse local pan and gain under absolute seconds and beat placements."""
    from xml.etree import ElementTree as ET
    data = local_seconds_fixture(inherited=inherited, mode=mode)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    lane.set("timeUnit", "seconds")
    for existing in lane.findall("Clips")[:-1]:
        existing.set("timeUnit", "beats")
    group = lane.findall("Clips")[-1]
    group.attrib.clear()
    group.set("id", "sharedCurves")
    del group[1:]
    group[0].attrib.update(time="0.5", duration="2")
    target = ET.SubElement(lane, "Clips", timeUnit="beats")
    ET.SubElement(target, "Clip", reference="sharedCurves", time="5", duration="3", contentTimeUnit="beats")
    if forward:
        lane.remove(target)
        lane.insert(0, target)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def placed_loop_fixture(*, kind="Clips", forward=False, trim=False, skip=False):
    """One shared recording, a seconds placement and a beat placement with a trimmed cursor."""
    data = shared_audio_clock_fixture(kind=kind, forward=forward, trim=trim)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    clip = root.find(".//Clip[Audio]")
    clip.attrib.update(loopStart="0.125", loopEnd="0.325")
    if skip:
        clip.set("duration", "0.875")
        root.find(".//Clip[@reference='sharedAudio']").set("playStart", "1.15625")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def mixed_lane_fixture(*, forward=False, seconds=True, mode="linear", trim=False, relative=False):
    """Place the same recording with local pan and gain before and after a tempo change."""
    from xml.etree import ElementTree as ET
    data = shared_curve_fixture(forward=forward, mode=mode)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    source = root.find("Arrangement/Lanes/Lanes")
    dest = root.find("Arrangement/Lanes/Lanes[@track='track3']")
    audio = dest.find("Clips/Clip/Audio")
    dest.remove(dest.find("Clips"))
    dest.set("timeUnit", "seconds")
    for group in list(source):
        if group.get("id") == "sharedCurves" or group.find("Clip[@reference='sharedCurves']") is not None:
            source.remove(group)
            dest.append(group)
    for tag in ("Pan", "Volume"):
        first = root.find("Structure/Track/Channel/" + tag)
        mic = root.find("Structure/Track[@id='track3']/Channel/" + tag)
        first.attrib, mic.attrib = mic.attrib, first.attrib
    if relative:
        shared = dest.find("Clips[@id='sharedCurves']")
        shared.set("timeUnit", "seconds")
        shared[0].set("playStop", "2")
    local = dest.find(".//Lanes[@id='sharedAutomation']")
    group = ET.SubElement(local, "Clips")
    if not seconds:
        group.set("timeUnit", "beats")
    clip = ET.SubElement(group, "Clip", time="0.25", duration="0.5", playStart="0.125",
                         contentTimeUnit="seconds")
    clip.append(audio)
    if trim:
        dest.find(".//Clip[@reference='sharedCurves']").set("playStart", "0.9375")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def track_curve_fixture(*, forward=False, relative=False, mode="linear", routed=False, pan=False, nested=False):
    """Combine a shared clip curve with an independent envelope crossing the tempo change."""
    data = mixed_lane_fixture(forward=forward, relative=relative, mode=mode)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes[@track='track3']")
    local = lane.find(".//Lanes[@id='sharedAutomation']")
    curve = local.findall("Points")[0 if pan else 1]
    local.remove(curve)
    for point, time in zip(curve.findall("RealPoint"), ("0", "0.5", "2.5"), strict=True):
        point.set("time", time)
    if routed:
        lane = root.find("Arrangement/Lanes/Lanes")
        curve.set("timeUnit", "seconds")
    if nested:
        from xml.etree import ElementTree as ET
        curve.attrib.pop("timeUnit", None)
        parent = ET.SubElement(lane, "Lanes", timeUnit="seconds", id="envelopes")
        lane = ET.SubElement(parent, "Lanes", id="control")
    lane.append(curve)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def shared_warp_fixture(*, forward=False, cross=False, markers=True):
    """A beat warp is placed once in seconds and once in beats."""
    from xml.etree import ElementTree as ET
    data = shared_audio_clock_fixture(forward=forward)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    root.find(".//Clip[@reference='sharedAudio']").set("duration", "3")
    clip = root.find(".//Clips[@id='sharedAudio']/Clip")
    audio = clip[0]
    clip.clear()
    clip.attrib.update(time="1.375" if cross else "0.5", duration="0.75",
                       contentTimeUnit="beats", playStop="0.75")
    warp = ET.SubElement(clip, "Warps", timeUnit="beats", contentTimeUnit="seconds")
    warp.append(audio)
    ET.SubElement(warp, "Warp", time="0", contentTime="0.125")
    if markers:
        ET.SubElement(warp, "Warp", time="0.25", contentTime="0.375")
    ET.SubElement(warp, "Warp", time="0.75", contentTime="0.625")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def relative_warp_fixture(*, forward=False, cross=False, markers=True, trim=False):
    """Reuse one seconds-based recording under two different tempo windows."""
    data = shared_warp_fixture(forward=forward, cross=cross, markers=markers)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = root.find(".//Clips[@id='sharedAudio']")
    group.set("timeUnit", "seconds")
    group[0].set("duration", "0.48")
    if trim:
        root.find(".//Clip[@reference='sharedAudio']").set("playStart", "1.0625")
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def nested_reference_fixture(*, score_only=False, forward=False, inner_forward=False, repeat=False):
    """A seconds-based shared list contains both a note source and a reference to it."""
    from xml.etree import ElementTree as ET
    data = lane_clock_fixture(score_only=score_only)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    group = lane.find("Clips")
    group.set("id", "sharedList")
    if inner_forward:
        group[:] = reversed(list(group))
    dest = ET.SubElement(lane, "Clips", timeUnit="beats")
    parent = ET.SubElement(dest, "Clip", time="7", duration="4", contentTimeUnit="beats", reference="sharedList")
    if repeat:
        parent.attrib.update(duration="6", loopStart="0", loopEnd="4")
    if forward:
        lane.remove(dest)
        lane.insert(0, dest)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def shared_clock_fixture(*, score_only=False, kind="Notes", forward=False):
    """Read the same unitless timeline in seconds at source and beats at reference."""
    from xml.etree import ElementTree as ET
    data = direct_seconds_fixture(score_only=score_only)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    lane.set("timeUnit", "seconds")
    for item in lane.findall("Clips"):
        item.set("timeUnit", "beats")
    notes = lane.find("Notes")
    notes.attrib.clear()
    if kind == "Notes":
        shared = notes
    else:
        lane.remove(notes)
        shared = ET.SubElement(lane, kind)
        if kind == "Lanes":
            shared.append(notes)
        else:
            notes[0].set("time", "0")
            ET.SubElement(shared, "Clip", time="1.375", duration="0.25").append(notes)
    shared.set("id", "clockSource")
    group = ET.SubElement(lane, "Clips", timeUnit="beats")
    ET.SubElement(group, "Clip", time="5", duration="3", contentTimeUnit="beats", reference="clockSource")
    if forward:
        lane.remove(group)
        lane.insert(0, group)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def lane_clock_fixture(*, score_only=False, kind="seconds", outer=False):
    """Move time units to a parent while keeping explicit beat siblings unchanged."""
    data = (direct_seconds_fixture(score_only=score_only) if kind == "lane" else
            seconds_gate_fixture(score_only=score_only, placement=kind))
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lanes = root.find("Arrangement/Lanes")
    lane = lanes.find("Lanes")
    if outer:
        lanes.set("timeUnit", "seconds")
        lane.attrib.pop("timeUnit", None)
        for sibling in lanes:
            if sibling is not lane:
                sibling.attrib.setdefault("timeUnit", "beats")
    else:
        lane.set("timeUnit", "seconds")
    for item in lane:
        item.attrib.setdefault("timeUnit", "beats")
    if kind == "lane":
        del lane.find("Notes").attrib["timeUnit"]
    elif kind == "seconds":
        group = lane.find("Clips")
        del group.attrib["timeUnit"]
        for clip in group:
            del clip.attrib["contentTimeUnit"]
        del group[0].find("Notes").attrib["timeUnit"]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def shared_list_fixture(*, score_only=False, kind="seconds", forward=False):
    """Reuse the same root list after the tempo change, without copying notes."""
    from xml.etree import ElementTree as ET
    if kind == "lane":
        data = direct_seconds_fixture(score_only=score_only)
    else:
        data = seconds_gate_fixture(score_only=score_only, placement=kind)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lanes = root.find("Arrangement/Lanes")
    lane = lanes.find("Lanes")
    if kind == "lane":
        lane.set("id", "sharedTop")
        dest = ET.SubElement(lanes, "Lanes", track=lane.get("track"))
    else:
        group = lane.find("Clips")
        del group[1:]
        group.set("id", "sharedTop")
        dest = lane
    target = ET.SubElement(dest, "Clips")
    ET.SubElement(target, "Clip", time="7", duration="4", contentTimeUnit="beats", reference="sharedTop")
    if forward:
        parent, item = (lanes, dest) if kind == "lane" else (dest, target)
        parent.remove(item)
        parent.insert(0, item)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def direct_seconds_fixture(*, score_only=False, shared=False):
    """One absolute lane note across a tempo change, optionally reused later."""
    model = worker.archive_model.unpack(seconds_gate_fixture(score_only=score_only), worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    lane = root.find("Arrangement/Lanes/Lanes")
    group = lane.find("Clips")
    notes = group[0].find("Notes")
    notes[0].set("time", "1.375")
    lane.append(notes)
    if shared:
        del group[0]
        group[0].attrib.update(playStart="1.375", playStop="1.625")
    else:
        lane.remove(group)
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def seconds_gate_fixture(*, score_only=False, loop=False, placement="seconds"):
    """The same quarter-second note before, across and after a tempo change."""
    data = seconds_note_fixture(score_only=score_only)
    model = worker.archive_model.unpack(data, worker.require)
    _, root = worker.archive_model.pack(model, worker.require)
    group = root.find("Arrangement/Lanes/Lanes/Clips")
    group.set("timeUnit", placement)
    first, second = group[:2]
    for clip, pos in zip((first, second), ("1.125", "2.7") if placement == "seconds" else ("2.25", "4.75")):
        clip.attrib.update(time=pos, contentTimeUnit="seconds", playStart="0", playStop="0.75")
        clip.attrib.pop("duration")
        if loop:
            clip.attrib.update(loopStart="0", loopEnd="0.25")
    notes = first.find("Notes")
    notes.set("timeUnit", "seconds")
    notes[0].attrib.update(time="0", duration="0.25")
    del notes[1:]
    model["project"] = worker.archive_model.tree(root)
    return worker.archive_model.pack(model, worker.require)[0]


def add_pan(session):
    session["automation"] = [
        dict(id=f"pan{i}", target=dict(kind="channel", channelId=key, parameter="pan"),
             valueType="number", interpolation=mode,
             points=[dict(atTick=t, value=v) for t, v in [(0, 0.25), (2880, -0.75), (4000, 0.5)]])
        for i, (key, mode) in enumerate([("stript0", "step"), ("stripmic", "linear")])]


def recordings(session):
    add_pan(session)
    session["automation"] = session["automation"][1:]


def verify(source, result, *, audio_only=False):
    mic = 0 if audio_only else 2
    from check_score_daw import projection
    with ZipFile(BytesIO(source)) as before, ZipFile(BytesIO(result)) as after:
        old = json.loads(before.read("session.json"))
        new = json.loads(after.read("session.json"))
        assert projection(before.read("score.ostf")) == projection(after.read("score.ostf"))
        def curves(session):
            order = {ch["id"]: i for i, ch in enumerate(session["channels"])}
            return {order[row["target"]["channelId"]]: (row["interpolation"], row["points"])
                    for row in session.get("automation", [])}

        assert curves(old) == curves(new)
        assert len(new["assets"]) == 1
        assert after.read(new["assets"][0]["uri"]) == before.read(old["assets"][0]["uri"])
        assert len(new["audioRegions"]) == 2
        for a, b in zip(old["audioRegions"], new["audioRegions"], strict=True):
            for key in ("startTick", "durationTicks", "sourceStartFrame", "sourceFrameCount",
                        "fadeInTicks", "fadeOutTicks", "mute", "gainDb", "playbackMode"):
                assert a[key] == b[key], (key, a[key], b[key])
            assert b["channelId"] == new["channels"][mic]["id"]
            assert b["sourceAssetId"] == new["assets"][0]["id"]
        assert new["channels"][mic]["trackId"] == json.loads(after.read("score.ostf"))["tracks"][mic]["id"]
        if audio_only:
            tracks = json.loads(after.read("score.ostf"))["tracks"]
            assert len(tracks) == 1 and tracks[0]["name"] == "Mic" and not tracks[0]["clips"]
        for a, b in zip(old["channels"], new["channels"], strict=True):
            assert abs(a["gainDb"] - b["gainDb"]) <= 1e-5
            assert abs(a["pan"] - b["pan"]) <= 1e-6
            assert (a["mute"], a["solo"]) == (b["mute"], b["solo"])


def check_recordings():
    source = fixture(recordings, audio_only=True)
    meta, daw = worker.prepare(EXPORT, source)
    assert meta["report"]["notes"] == 0
    for target, route in (("ostfp@1.2.0", LEGACY), ("ostfp@2.0.0", EXPORT)):
        info, package = worker.prepare(dict(IMPORT, target=target), daw)
        assert info["report"]["notes"] == 0 and info["report"]["tracks"] == 1
        verify(source, package, audio_only=True)
        _, daw = worker.prepare(route, package)
        with ZipFile(BytesIO(daw)) as z:
            from xml.etree import ElementTree as ET
            root = ET.fromstring(z.read("project.xml"))
            assert not root.findall(".//Notes") and len(root.findall(".//Audio")) == 2
            assert [(float(c.get("time")), float(c.get("duration"))) for c in root.iter("Clip")
                    if not len(c)] == [(4.375, 3.625)]
    print("One recording track, no notes, two regions and timeline tail matched")


def note_mix():
    """Two note tracks and a master with no media, carrying step and linear pan."""
    with ZipFile(BytesIO(fixture(add_pan))) as z:
        members = {k: z.read(k) for k in z.namelist() if k != "audio/take.wav"}
    score = score_fixture()
    session = json.loads(members["session.json"])
    session["score"]["sha256"] = sha256(score).hexdigest()
    session["channels"].pop(2)
    session["channels"][1].update(mute=True, gainDb=-3)
    session["automation"][1]["target"]["channelId"] = "stript1"
    session.update(assets=[], audioRegions=[])
    manifest = json.loads(members["manifest.json"])
    manifest.update(assets=[], bindings=[])
    manifest["score"]["sha256"] = sha256(score).hexdigest()
    members["score.ostf"] = score
    members["session.json"] = json.dumps(session).encode()
    manifest["documents"][0]["sha256"] = sha256(members["session.json"]).hexdigest()
    members["manifest.json"] = json.dumps(manifest).encode()
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        for name, data in members.items():
            z.writestr(ZipInfo(name), data)
    return buf.getvalue()


def with_notes(route):
    return dict(route, options=dict(route.get("options", {}), allowNoteOnly=True))


def verify_notes(package):
    from check_score_daw import projection
    with ZipFile(BytesIO(package)) as z:
        assert projection(z.read("score.ostf")) == projection(score_fixture())
        session = json.loads(z.read("session.json"))
        assert not session["audioRegions"] and not session["assets"]
        assert not any(n.endswith(".wav") for n in z.namelist())
        first, second, master = session["channels"]
        assert abs(first["gainDb"] + 6) < 1e-5 and abs(first["pan"] + .25) < 1e-6
        assert abs(second["gainDb"] + 3) < 1e-5 and second["mute"]
        assert master["kind"] == "master"
        expected = {}
        add_pan(expected)
        for curve, ref, channel in zip(session["automation"], expected["automation"], (first, second), strict=True):
            assert curve["points"] == ref["points"] and curve["interpolation"] == ref["interpolation"]
            assert curve["target"]["channelId"] == channel["id"]


def check():
    _, notes = worker.prepare(with_notes(EXPORT), note_mix())
    for target, route in (("ostfp@1.2.0", LEGACY), ("ostfp@2.0.0", EXPORT)):
        _, package = worker.prepare(with_notes(dict(IMPORT, target=target)), notes)
        verify_notes(package)
        report, notes = worker.prepare(with_notes(route), package)
        assert report["report"]["notes"] == 4 and report["report"]["audioRegions"] == 0
    print("Four notes, two pan curves, mute and levels matched without media")
    check_recordings()
    for standalone in (False, True):
        source = fixture(add_pan, standalone=standalone)
        _, daw = worker.prepare(EXPORT, source)
        _, restored = worker.prepare(IMPORT, daw)
        verify(source, restored)
        _, legacy = worker.prepare(dict(IMPORT, target="ostfp@1.2.0"), daw)
        verify(source, legacy)
        info, exported = worker.prepare(LEGACY, legacy)
        assert info["report"]["panCurves"] == 2
        _, reopened = worker.prepare(IMPORT, exported)
        verify(source, reopened)
        _, again = worker.prepare(EXPORT, restored, large=True)
        _, second = worker.prepare(IMPORT, again, large=True)
        verify(source, second)
    print("Mixed tracks, notes, clock, shared WAV, crops, fades and static levels matched")


def check_large():
    source = fixture(add_pan, large=True)
    try:
        worker.prepare(EXPORT, source)
    except worker.Problem as exc:
        assert (exc.status, exc.code) == ("limit", "FRAME")
    else:
        raise AssertionError("Default frame limit was ignored")
    _, data = worker.prepare(EXPORT, source, large=True)
    assert len(data) > 4 * 1024 * 1024
    for target in ("ostfp@1.2.0", "ostfp@2.0.0"):
        _, back = worker.prepare(dict(IMPORT, target=target), data, large=True)
        verify(source, back)
        if target == LEGACY["source"]:
            _, again = worker.prepare(LEGACY, back, large=True)
            _, restored = worker.prepare(IMPORT, again, large=True)
            verify(source, restored)
        print(target, len(source), len(data), len(back))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--large-media", action="store_true")
    check()
    if parser.parse_args().large_media:
        check_large()
