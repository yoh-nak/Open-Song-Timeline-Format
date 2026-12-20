"""Exercise the consumer with altered state records in isolated directories."""
from pathlib import Path
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory
from zlib import crc32

exe = Path(argv[1]).resolve()
state = (Path(__file__).resolve().parent/"handoff/keys.state").read_bytes()
body = state.split(b"\n", 1)[1]
for old, new, expected in [
    (b"cpp17-source", b"other", "identityMismatch"),
    (b"org.open-song-timeline-format", b"org.other", "identityMismatch"),
    (b"instrument.keys", b"other.keys", "identityMismatch"),
    (b"0.26.0-rc.1", b"0.26.0", "versionMismatch"),
    (b"KeysState 1", b"KeysState 2", "versionMismatch"),
    (b"SharedKeys 4", b"SharedKeys 5", "versionMismatch"),
    (b"routes 3 0 0 1", b"routes 3 0 0 2", "corruptState"),
    (b"lowPass 620", b"lowPass 30000", "applyFailed"),
    (b"channels 3 11", b"channels 4 11", "verificationFailed"),
]:
    changed = body.replace(old, new, 1)
    if changed == body:
        raise ValueError("unexpected fixture")
    with TemporaryDirectory() as root:
        blob = f"{crc32(changed):08x}\n".encode() + changed
        path = Path(root)/"keys.state"
        path.write_bytes(blob)
        test = run([exe], cwd=root, text=True, capture_output=True)
        if (test.returncode != 2 or test.stderr.strip() != expected or
                path.read_bytes() != blob or (Path(root)/"restored.f32").exists()):
            raise RuntimeError((old, expected, test.returncode, test.stderr))
        print(old, expected)
