"""Bind unsaved vocal track settings to the original archive before export."""
from hashlib import sha256
import json
from pathlib import Path

from ostf_sdk import conversion_worker as worker


def check():
    xml = (Path(__file__).resolve().parents[1] / "musicxml-playback/choir-input.musicxml").read_bytes()
    for fmt, core in (("ostfp@1.2.0", "ostf@5.2.0"), ("ostfp@2.0.0", worker.CORE)):
        _, package = worker.prepare(dict(source="musicxml@4.0", target=fmt), xml)
        _, raw = worker.prepare(dict(source=fmt, target=core), package)
        track = json.loads(raw)["tracks"][0]["id"]
        rows = {track: dict(vocal=True, name="Session Vocal")}
        for target in worker.arrangement.TARGETS:
            def export(source, data, digest_field):
                snapshot = {digest_field: sha256(data).hexdigest(), "tracks": rows}
                opts = dict(profile="voices-v1", parts="all", vocalTrackSnapshot=snapshot)
                req = dict(source=source, target=target, options=opts, trackIds=[track])
                return worker.prepare(req, data)

            meta, output = export(fmt, package, "packageSha256")
            _, expected = export(core, raw, "sourceSha256")
            assert output == expected
            assert meta["report"]["vocalPackageChecked"]
            assert meta["report"]["scoreSha256"] == sha256(raw).hexdigest()
            assert meta["report"]["sourceSha256"] == sha256(package).hexdigest()
            print(fmt, target, meta["report"]["notes"], "notes matched")


if __name__ == "__main__":
    check()
