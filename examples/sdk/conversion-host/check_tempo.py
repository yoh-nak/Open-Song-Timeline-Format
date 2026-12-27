"""Run the optional tempo examples with the installed worker and C++ client."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def fixtures(root):
    original = Path(__file__).resolve().parents[1] / "musicxml-playback/choir-input.musicxml"
    xml = root / "unmarked.musicxml"
    original_bytes = original.read_bytes()
    mark = b'<sound tempo="96"/>'
    if original_bytes.count(mark) != 1:
        raise ValueError("Expected one opening tempo")
    xml.write_bytes(original_bytes.replace(mark, b""))
    mxl = root / "unmarked.mxl"
    with ZipFile(mxl, "w") as z:
        z.writestr("META-INF/container.xml",
                   '<container><rootfiles><rootfile full-path="score.musicxml" '
                   'media-type="application/vnd.recordare.musicxml+xml"/></rootfiles></container>')
        z.writestr("score.musicxml", xml.read_bytes())
    return [(xml, "musicxml@4.0"), (mxl, "mxl@4.0"), (original, "musicxml@4.0")]


def check(client):
    with TemporaryDirectory() as tmp:
        for path, fmt in fixtures(Path(tmp)):
            subprocess.run([sys.executable, "-m", "ostf_sdk.conversion_demo", client, path, fmt,
                            "ostf@6.0.0", "--fallback-bpm", "120", "--accept-loss"],
                           cwd=tmp, check=True, timeout=105)


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
