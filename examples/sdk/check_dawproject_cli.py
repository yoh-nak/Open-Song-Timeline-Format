"""Run against an installed ostf-convert executable, without importing the SDK."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def check(cli, xsd=None):
    def run(*args):
        result = subprocess.run([cli, *args], cwd=folder, capture_output=True, check=True)
        return json.loads(result.stdout)

    def exchange(op, source, target):
        report = run(op, source, "--preview")
        assert report["projectionChecked"] and not report["written"] and not target.exists()
        assert report["sourceSha256"] == sha256(source.read_bytes()).hexdigest()
        saved = run(op, source, target, "--approve", report["approval"])
        assert saved == dict(report, written=True)
        assert saved["outputSha256"] == sha256(target.read_bytes()).hexdigest()
        assert saved["notes"] == 24 and saved["tracks"] == 3
        return saved

    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        src = folder / "source.ostf"
        src.write_bytes((Path(__file__).parent / "singing/voices.ostf").read_bytes())
        project = folder / "notes.dawproject"
        result = folder / "reopened.ostf"
        outgoing = exchange("export-dawproject", src, project)
        if xsd:
            from lxml import etree
            with ZipFile(BytesIO(project.read_bytes())) as z:
                for member, schema in [("project.xml", "Project.xsd"), ("metadata.xml", "MetaData.xsd")]:
                    etree.XMLSchema(etree.parse(str(xsd / schema))).assertValid(etree.fromstring(z.read(member)))
                    print("PASS", schema)
        incoming = exchange("import-dawproject", project, result)
        assert incoming["sourceSha256"] == outgoing["outputSha256"]
        a, b = (json.loads(p.read_bytes()) for p in (src, result))
        for left, right in zip(a["tracks"], b["tracks"], strict=True):
            assert left["name"] == right["name"]
            for x, y in zip(left["clips"][0]["notes"], right["clips"][0]["notes"], strict=True):
                assert (x["pitch"], x.get("velocity", 100)) == (y["pitch"], y["velocity"])
                for field in ("start", "duration"):
                    assert x[field] * b["ppq"] == y[field] * a["ppq"]
        print("PASS installed CLI, 3 tracks, 24 notes, 960 to 480 PPQ", outgoing["outputSha256"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cli", type=Path)
    parser.add_argument("--xsd", type=Path)
    args = parser.parse_args()
    check(args.cli.resolve(), args.xsd)
