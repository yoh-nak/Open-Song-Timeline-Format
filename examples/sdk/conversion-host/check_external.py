"""Compare trusted external golden projections. Never write the caller's inputs."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker
from ostf_sdk._vocal_arrangement import decode, TARGETS


def check_performance(score):
    """Check notes as a multiset. Track names and clip IDs are outside this projection."""
    from collections import Counter

    def notes(doc):
        slots = {s["id"]: s["midiMapping"]["note"] for s in doc["soundSlots"] if "midiMapping" in s}
        return Counter((n.get("channel", t.get("midi", {}).get("channel", i + 1)),
                        n.get("pitch", slots.get(n.get("soundSlotId"))),
                        clip["start"] + n["start"], n["duration"], n.get("velocity", 92), n.get("releaseVelocity", 0))
                       for i, t in enumerate(doc["tracks"]) if t.get("enabled", True)
                       for clip in t["clips"] if clip.get("enabled", True)
                       for n in clip["notes"] if n.get("enabled", True))

    raw = score.read_bytes()
    doc = json.loads(raw)
    expected = notes(doc)
    for fmt in ("smf@0", "smf@1"):
        meta, data = worker.prepare(dict(source="ostf@" + doc["version"], target=fmt), raw)
        _, restored = worker.prepare(dict(source=fmt, target=worker.CORE,
                                          options=dict(overlap="fifo", drumChannels=[10])), data)
        result = json.loads(restored)
        if result["ppq"] != doc["ppq"] or notes(result) != expected:
            raise ValueError(fmt + " note projection differs")
        print(fmt, len(result["tracks"]), sum(expected.values()), [w["code"] for w in meta["warnings"]])


def check_vocals(score, prefix):
    raw = score.read_bytes()
    source = "ostf@" + json.loads(raw)["version"]
    for target in TARGETS:
        ref = Path(str(prefix) + "." + target.split("@")[0]).read_bytes()
        meta, data = worker.prepare(dict(source=source, target=target, options=dict(profile="voices-v1")), raw)
        if decode(target, data) != decode(target, ref):
            raise ValueError(target + " projection differs")
        _, restored = worker.prepare(dict(source=target, target=worker.CORE), ref)
        _, external = worker.prepare(dict(source=worker.CORE, target=target,
                                          options=dict(profile="voices-v1")), restored)
        if decode(target, external) != decode(target, ref):
            raise ValueError(target + " reverse projection differs")
        print(target, meta["report"]["tracks"], meta["report"]["notes"], "both ways")


def check_parts(score, lead, chorus):
    """Compare two independent SVP exports and all three split projections."""
    raw = score.read_bytes()
    source = "ostf@" + json.loads(raw)["version"]
    for target in TARGETS:
        def export(part):
            meta, payload = worker.prepare(dict(source=source, target=target,
                                                options=dict(profile="voices-v1", parts=part)), raw)
            return meta["report"], decode(target, payload)

        report, full = export("all")
        for part, reference in (("lead", lead), ("chorus", chorus)):
            subset, split = export(part)
            rows = [(lane, events) for lane, events in zip(report["lanes"], full[2]) if lane["part"] == part]
            if (full[:2] != split[:2] or [row[1] for row in rows] != split[2]
                    or [row[0] for row in rows] != subset["lanes"]):
                raise ValueError(target + " part projection differs")
            if target == "svp@113" and split != decode(target, reference.read_bytes()):
                raise ValueError("External SVP differs for " + part)
            print(target, part, subset["notes"], "external" if target == "svp@113" else "subset")


def check_daw(file, schemas):
    read = dict(source=worker.DAW, target="arrangement@1")
    meta, model = worker.prepare(read, file.read_bytes())
    _, data = worker.prepare(dict(source=read["target"], target=read["source"]), model)
    if worker.prepare(read, data)[1] != model:
        raise ValueError("arrangement changed")
    with ZipFile(BytesIO(data)) as archive, ZipFile(file) as original:
        for name in json.loads(model)["assets"]:
            if archive.read(name) != original.read(name):
                raise ValueError("asset changed")
        if schemas:
            from lxml import etree
            for kind in ("Project", "MetaData"):
                schema = etree.XMLSchema(etree.parse(str(schemas / (kind + ".xsd"))))
                schema.assertValid(etree.fromstring(archive.read(kind.lower() + ".xml")))
    print(file.name, meta["report"]["notes"], meta["report"]["assets"], "XSD" if schemas else "no XSD")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--performance", type=Path)
    parser.add_argument("--score", type=Path)
    parser.add_argument("--prefix", type=Path)
    parser.add_argument("--parts", nargs=2, type=Path, metavar=("LEAD_SVP", "CHORUS_SVP"))
    parser.add_argument("--schemas", type=Path)
    parser.add_argument("projects", type=Path, nargs="*")
    args = parser.parse_args()
    if args.performance:
        check_performance(args.performance)
    if args.parts:
        if not args.score or not args.prefix:
            parser.error("--parts requires --score and --prefix")
        check_parts(args.score, *args.parts)
    if args.score and args.prefix:
        check_vocals(args.score, args.prefix)
    elif args.score or args.prefix or not (args.projects or args.performance):
        parser.error("provide --score and --prefix together or a DAWproject file")
    for project in args.projects:
        check_daw(project, args.schemas)
