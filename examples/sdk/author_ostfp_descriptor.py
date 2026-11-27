"""Author tiny OSTFP inputs with streaming descriptors and forced ZIP64 member sizes."""

import argparse
from hashlib import sha256
import io
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile


class StreamingBuffer(io.BytesIO):
    """Expose a sequential output stream to zipfile."""

    def tell(self) -> int:
        raise OSError("Position unavailable")

    def seek(self, *args: object, **kwargs: object) -> int:
        raise OSError("Not seekable")


def build(
    force_zip64: bool,
    lite_supplement: bytes | None = None,
    score_path: str = "score.ostf",
    unbound_resource: bool = False,
) -> bytes:
    resources = []
    if unbound_resource:
        resources.append({"id": "demo-audio", "kind": "audio", "uri": "https://example.invalid/demo.wav"})
    score = json.dumps({
        "format": "OSTF", "version": "5.4.0", "ppq": 960, "song": {"title": "ZIP descriptor"},
        "timeline": {"sections": [], "tempoChanges": [], "meterChanges": []},
        "harmony": {"chords": [], "scales": []}, "tracks": [], "soundSlots": [],
        "lyrics": {"documents": [], "phrases": [], "units": [], "alignments": []},
        "resources": resources,
    }).encode("utf-8")
    documents = []
    if lite_supplement is not None:
        documents.append({
            "id": "lite-input", "role": "supplement", "path": "source.ostfl.json",
            "family": "OSTF-Lite", "version": "1.0.0",
            "sha256": sha256(lite_supplement).hexdigest(),
        })
    manifest = {
        "packageFormat": "OSTFP", "packageVersion": "1.4.0",
        "projectId": "zip-descriptor", "title": "ZIP descriptor",
        "score": {"path": score_path, "format": "OSTF", "version": "5.4.0",
                  "sha256": sha256(score).hexdigest()},
        "documents": documents, "assets": [], "bindings": [],
    }
    output = StreamingBuffer()
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr("mimetype", b"application/vnd.ostf-project+zip", compress_type=ZIP_STORED)
        archive.writestr("manifest.json", json.dumps(manifest).encode("utf-8"))
        with archive.open(score_path, "w", force_zip64=force_zip64) as member:
            member.write(score)
        if lite_supplement is not None:
            archive.writestr("source.ostfl.json", lite_supplement)
    return output.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--zip64-member", action="store_true")
    parser.add_argument("--lite-supplement", type=Path, help="Exact bytes of a Lite 1.0.0 supplement")
    parser.add_argument("--score-path", default="score.ostf", help="Member name recorded in ZIP and Manifest")
    parser.add_argument("--unbound-resource", action="store_true", help="Declare a Core resource without a package binding")
    args = parser.parse_args()
    lite = args.lite_supplement.read_bytes() if args.lite_supplement is not None else None
    with args.output.open("xb") as output:
        output.write(build(args.zip64_member, lite, args.score_path, args.unbound_resource))


if __name__ == "__main__":
    main()
