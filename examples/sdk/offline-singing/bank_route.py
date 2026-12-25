"""Host route for a trusted local formant file. Use only host-supplied paths."""
from pathlib import Path
import sys

from formant_bank import load_bank


def bank_route(path, expected_sha256):
    """Return (command, binding) after checking the locally registered file."""
    path = Path(path).resolve()
    _,binding = load_bank(path, expected_sha256)
    engine = Path(__file__).resolve().with_name("continuous.py")
    command = [sys.executable,"-B",str(engine),"--glottal","--shared-boundary-resume",
               "--voicebank",str(path),"--voicebank-sha256",expected_sha256]
    return command,binding


def registered_bank_route(requested, registry):
    """Resolve an offline-singer/1 selection against host-owned digest -> path entries."""
    bank = requested.get("voicebank") if isinstance(requested, dict) else None
    digest = bank.get("sha256") if isinstance(bank, dict) else None
    if not isinstance(digest, str) or requested.get("format") != "offline-singer/1":
        raise ValueError("invalid file singer selection")
    if digest not in registry:
        raise ValueError("voicebank not registered")
    command, actual = bank_route(registry[digest], digest)
    if actual != requested:
        raise ValueError("registered singer identity mismatch")
    return command, actual
