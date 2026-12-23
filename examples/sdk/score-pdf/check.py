"""Render the two reviewed recognition fixtures with the development PDF writer."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "score-recognition"))
from verify import raster, vector, verify
from ostf_sdk.convert_cli import main
from pypdf import PdfReader


def check():
    electronic = verify("study.pdf", vector)
    scanned = verify("scan.pdf", raster)
    assert electronic == scanned
    with TemporaryDirectory() as tmp:
        source = Path(tmp) / "reviewed.ostf"
        source.write_bytes(electronic)
        for path in (source, HERE / "meadow.ostf"):
            target = Path(tmp) / (path.stem + ".pdf")
            assert main(["export-pdf", str(path), str(target)]) == 0
            reader = PdfReader(target, strict=True)
            assert len(reader.pages) == 1 and "Quarter =" in reader.pages[0].extract_text()
        assert source.read_bytes() == electronic


if __name__ == "__main__":
    check()
