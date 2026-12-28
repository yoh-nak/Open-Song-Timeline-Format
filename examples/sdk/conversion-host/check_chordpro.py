"""Run against an installed SDK with the compiled C++20 pipe example."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from ostf_sdk import conversion_worker as worker


def main(client):
    score = (Path(__file__).resolve().parents[1] / "singing/voices.ostf").read_bytes()
    _, package = worker.prepare(dict(source=worker.CORE, target="ostfp@2.0.0",
                                     options=dict(projectId="test")), score)
    with tempfile.TemporaryDirectory() as tmp:
        for variant in ("phrases", "units", "readings", "live"):
            mode = "phrases" if variant == "live" else variant
            options = dict(documentId="lite.lyrics", lyricSource=mode)
            if variant == "live":
                options["displaySnapshot"] = dict(sourceSha256=sha256(score).hexdigest(), documentId="lite.lyrics",
                                                  phrases=[dict(id="live", start=0, text="更新")])
            request = dict(source=worker.CORE, target="chordpro@1", options=options)
            meta, expected = worker.prepare(request, score)
            assert meta["report"]["lyricSource"] == mode
            assert meta["report"]["units"] == (0 if mode == "phrases" else 8)
            for source, data in ((worker.CORE, score), ("ostfp@2.0.0", package)):
                path = Path(tmp) / ("example.ostf" if source == worker.CORE else "example.ostfp")
                path.write_bytes(data)
                extra = []
                if variant == "live":
                    assert "[Dm]更新 ".encode() in expected and meta["report"]["phrases"] == 1
                    snapshot = dict(options["displaySnapshot"], sourceSha256=sha256(data).hexdigest())
                    extra = ["--display-snapshot", json.dumps(snapshot)]
                run = subprocess.run([sys.executable, "-m", "ostf_sdk.conversion_demo",
                                      client, path, source, "chordpro@1", "--document-id", "lite.lyrics",
                                      "--lyric-source", mode, *extra, "--accept-loss"],
                                     check=True, capture_output=True, timeout=90)
                reports = [json.loads(line) for line in run.stderr.splitlines() if line.startswith(b"{")]
                assert [r["status"] for r in reports] == ["lossy", "ok"]
                assert b"Matched" in run.stderr and path.read_bytes() == data
                for result in reports:
                    assert result["report"]["outputSha256"] == sha256(expected).hexdigest()
                    assert result["report"]["sourceSha256"] == sha256(data).hexdigest()
                    assert result["report"]["lyricSource"] == mode
                print(source, variant, len(expected))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
