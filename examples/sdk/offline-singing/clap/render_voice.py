"""Render an explicit score voice to OSTFPCM1 for an offline plugin host."""
from hashlib import sha256
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

HERE = Path(__file__).resolve().parent
OFFLINE = HERE.parent
PATHS = [str(HERE), str(OFFLINE), str(OFFLINE.parent/"phoneme-window"),
         str(OFFLINE.parents[2]/"sdk/python/src")]
sys.path[:0] = PATHS
os.environ["PYTHONPATH"] = os.pathsep.join(PATHS)

from bank_route import bank_route
from cast_routes import resolve_cast
from prepare import encode_voice
from xsampa_host import render

PINS = {
    "extended": "ca44c7be0f98f5e976bee2d0634bf1cc36b5cefedc0f874b605520853c507ba5",
    "compact-wide": "aa9a57a13a591f61721fcfebd46b63ff3e79673185d0143278dd56cd868c7769",
}


NASAL_LINKS = ("--nasal-m", "--nasal-n", "--nasal-blend", "--nasal-balance",
               "--nasal-slide", "--nasal-closure", "--nasal-support", "--nasal-n-support")


def enable_nasals(command, *, curved=False):
    """Apply the local reference engine's controls only to that engine."""
    if command[:3] != [sys.executable, "-B", str(OFFLINE/"continuous.py")]:
        raise ValueError("nasal links require the reference formant engine")
    command.extend(NASAL_LINKS)
    if curved:
        command.append("--nasal-curve")


def run(source, voice, singer, bank=None, digest=None, *, nasal_links=False,
        start=None, frames=None, nasal_curve=False):
    region = start is not None or frames is not None
    if region and (type(start) is not int or type(frames) is not int or start < 0
                   or not 0 < frames <= 60*48000 or start+frames > 2147483647*48000):
        raise ValueError("supply --start and --frames together for a positive span up to 60 s")
    score = json.loads(source)
    ids = [v["id"] for v in score["lyrics"]["voices"]]
    if voice not in ids or len(ids)!=len(set(ids)):
        raise ValueError("unknown or duplicate voice ID")
    if bank:
        command, pin = bank_route(bank, digest)
    else:
        command = [sys.executable, "-B", str(OFFLINE/"continuous.py"), "--glottal",
                   "--shared-boundary-resume", "--singer-binding", "--singer", singer]
        pin = dict(format="offline-singer/1", model=None, voicebank=None,
                   singer=dict(id=singer, version="1", sha256=PINS[singer]))
    if nasal_links or nasal_curve:
        enable_nasals(command, curved=nasal_curve)
    # The reference worker uses one explicitly selected bank for the full score.
    saved = json.dumps(dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                            voices={key:dict(route="selected", binding=pin) for key in ids})).encode()
    options = resolve_cast(source, saved, {"selected":(command, pin)})
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)/"take"
        reports, audit = render(source, folder, **options)
        if not reports:
            raise ValueError(str(audit.get("diagnostics", "unsupported pronunciation")))
        index = next(i for i,r in enumerate(reports) if r["voiceId"] == voice)
        report = reports[index]
        shape = report["outputPcm"]
        if report["singerBinding"] != pin:
            raise ValueError("singer mismatch")
        with wave.open(str(folder/f"{index}.wav")) as stream:
            if stream.getparams()[:4] != (1, 2, 48000, shape["frameCount"]):
                raise ValueError("unexpected stem format")
            origin, count = shape["startFrame"], shape["frameCount"]
            if not region:
                start, frames = origin, count
            elif start < origin or start+frames > origin+count:
                raise ValueError(f"requested region outside voice extent [{origin}, {origin+count})")
            # Preserve pickup, pitch and filter history by rendering with full context.
            stream.setpos(start-origin)
            pcm = stream.readframes(frames)
        return encode_voice(pcm, start, frames)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--score", type=Path, required=True)
    parser.add_argument("--voice", required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--singer", choices=PINS)
    group.add_argument("--bank", type=Path)
    parser.add_argument("--bank-sha256")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--nasal-curve", action="store_true",
                        help="include nasal links and follow pitch across pre-note m/n")
    parser.add_argument("--nasal-links", action="store_true",
                        help="connect timed IPA m/n to neighboring vowels")
    parser.add_argument("--start", type=int, help="absolute first frame at 48 kHz, requires --frames")
    parser.add_argument("--frames", type=int, help="number of frames to export, requires --start")
    args = parser.parse_args()
    if bool(args.bank) != bool(args.bank_sha256):
        parser.error("supply --bank and --bank-sha256 together")
    try:
        with args.score.open("rb") as f:
            source = f.read(1048577)
        if len(source)>1048576:
            raise ValueError("score exceeds 1 MiB")
        result = run(source, args.voice, args.singer, args.bank, args.bank_sha256,
                     nasal_links=args.nasal_links, nasal_curve=args.nasal_curve, start=args.start, frames=args.frames)
        with args.output.open("xb") as f:
            f.write(result)
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        issues = getattr(exc, "notation", {}).get("diagnostics", [])
        print(str(issues or exc)[:450], file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
