"""Generate independent silent PCM boundary fixtures. No external audio."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker

MIB = 1024*1024
IN = dict(source="dawproject@1.0", target="arrangement-zip@1")
OUT = dict(source=IN["target"], target=IN["source"])


def fixture(size=5*MIB, count=1):
    buf = BytesIO()
    with wave.open(buf, "wb") as out:
        out.setparams((1, 2, 48000, 0, "NONE", ""))
        out.writeframes(bytes(size-44))
    wav = buf.getvalue()
    assert len(wav) == size
    digest = sha256(wav).hexdigest()
    clips = []
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        for i in range(count):
            name = f"audio/silence{i}.wav"
            archive.writestr(name, wav)
            clips.append(f'<Clip time="{i}" duration="1" contentTimeUnit="seconds">'
                         f'<Audio channels="1" sampleRate="48000" duration="{(size-44)/96000:.15f}">'
                         f'<File path="{name}"/></Audio></Clip>')
        archive.writestr("metadata.xml", "<MetaData/>")
        archive.writestr("project.xml", '<Project version="1.0"><Application name="Example" version="1"/>'
                         '<Transport><Tempo unit="bpm" value="120"/><TimeSignature numerator="4" denominator="4"/>'
                         '</Transport><Structure><Track id="a" contentType="audio"><Channel role="regular"/>'
                         '</Track></Structure><Arrangement><Lanes timeUnit="beats" track="a"><Clips>'
                         + "".join(clips) + '</Clips></Lanes></Arrangement></Project>')
    return buf.getvalue(), digest


def check(client):
    with TemporaryDirectory() as tmp:
        def run(path, route, expected=0, *, large=True, accept=True):
            cmd = [sys.executable, "-m", "ostf_sdk.conversion_demo", client, path, route["source"], route["target"]]
            if large:
                cmd.append("--large-media")
            if accept:
                cmd.append("--accept-loss")
            result = subprocess.run(cmd, cwd=tmp, capture_output=True, timeout=120)
            if result.returncode != expected or (accept and not expected and b"Matched " not in result.stderr):
                raise RuntimeError((route, result.returncode, result.stderr[:500]))

        project, digest = fixture(16*MIB, 4)
        source = Path(tmp) / "boundary.dawproject"
        source.write_bytes(project)
        _, payload = worker.prepare(IN, project, large=True)
        bundle = Path(tmp) / "arrangement.zip"
        bundle.write_bytes(payload)
        del project
        _, restored = worker.prepare(OUT, payload, large=True)
        del payload
        with ZipFile(BytesIO(restored)) as z:
            for i in range(4):
                assert sha256(z.read(f"audio/silence{i}.wav")).hexdigest() == digest
        del restored
        run(source, IN)
        run(bundle, OUT)
        run(source, IN, accept=False)
        print("PASS 4 x 16 MiB, WAV identity, acceptance in both directions and cancellation")
        source.write_bytes(fixture(16*MIB+2)[0])
        run(source, IN, 7)
        print("PASS oversized member rejection")
        # Meta payloads are opaque. Do not output their data to the console.
        import struct
        from ostf_sdk._midi_events import vlq
        size = 5*MIB
        track = b"\x00\xff\x7f" + vlq(size) + bytes(size) + b"\x00\xff\x2f\x00"
        smf = Path(tmp) / "metadata.mid"
        smf.write_bytes(struct.pack(">4sIHHH4sI", b"MThd", 6, 0, 1, 960, b"MTrk", len(track))+track)
        run(smf, dict(source="smf@0", target="midi-events@1"))
        print("PASS 5 MiB SMF payload")
        # Each individual JSON stays below the ordinary document limit.
        score = (Path(__file__).resolve().parent.parent / "singing/voices.ostf").read_bytes()
        from ostf_sdk._package import package_score
        from ostf_sdk._zip import OstfpLimits
        padded = score + b" "*(3*MIB)
        package = package_score(padded, OstfpLimits(8*MIB, 8, 8*MIB), "test", "x"*(2*MIB))
        file = Path(tmp) / "expanded.ostfp"
        file.write_bytes(package.original.copy_bytes())
        extract = dict(source="ostfp@2.0.0", target=worker.CORE)
        assert worker.prepare(extract, file.read_bytes(), large=True)[1] == padded
        run(file, extract)
        print("PASS 5 MiB package and byte-exact score")
        if worker.pcm.codec() is not None:
            src = Path(tmp) / "input.wav"
            with ZipFile(source) as archive:
                src.write_bytes(archive.read("audio/silence0.wav"))
            route = dict(source="wav@1", target="flac@1")
            run(src, route, 7)
            with ZipFile(bundle) as archive:
                src.write_bytes(archive.read("audio/silence0.wav"))
            run(src, route)
            print("PASS 16 MiB WAV and rejection at +2 bytes")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
