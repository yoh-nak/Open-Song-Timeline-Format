"""Compare trusted external golden projections. Never write the caller's inputs."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker
from ostf_sdk._vocal_arrangement import decode, TARGETS


def check_vocals(score, prefix):
    raw = score.read_bytes()
    source = "ostf@" + json.loads(raw)["version"]
    for target in TARGETS:
        ref = Path(str(prefix) + "." + target.split("@")[0]).read_bytes()
        meta, data = worker.prepare(dict(source=source, target=target, options=dict(profile="voices-v1")), raw)
        if decode(target, data) != decode(target, ref):
            raise ValueError(target + " projection differs")
        print(target, meta["report"]["tracks"], meta["report"]["notes"])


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
    parser.add_argument("--score", type=Path)
    parser.add_argument("--prefix", type=Path)
    parser.add_argument("--schemas", type=Path)
    parser.add_argument("projects", type=Path, nargs="*")
    args = parser.parse_args()
    if args.score and args.prefix:
        check_vocals(args.score, args.prefix)
    elif args.score or args.prefix or not args.projects:
        parser.error("provide --score and --prefix together or a DAWproject file")
    for project in args.projects:
        check_daw(project, args.schemas)
