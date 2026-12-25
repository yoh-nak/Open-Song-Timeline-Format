"""Compare isolated offline voices with independent playback and the complete mix."""
from zipfile import ZipFile
import struct
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch

from check_formant_bank import BANK, PIN, cast, fixture, bank_route
from cast_fallback import bounce, deliver
from cast_routes import FileBank



def check(root):
    root.mkdir(parents=True, exist_ok=False)
    source, edits = fixture()
    profile = cast("extended")
    lead, lower = "voice.lead", "voice.lower"
    pin = bank_route(BANK, PIN)[1]
    full = profile["singer_bindings"][lower]
    local = root/"alto.json"
    local.write_bytes(BANK.read_bytes())
    routes = {"alto": FileBank(local, pin), "full": (profile["default"], full)}
    saved = json.dumps(dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                            voices={lead: dict(route="alto", binding=pin),
                                    lower: dict(route="full", binding=full)})).encode()
    settings = dict(start_frame=12000, **edits)
    archive = root/"cast.ostfp"
    digest = deliver(archive, source, saved, routes, include_stems=True, **settings)

    def take(registry, voice=None, start=104000, end=116000, project=archive, pin=digest):
        return bounce(source, saved, registry, start, end, project=project, approved=pin,
                      voice_id=voice, **settings)

    live = {v: take(routes, v)["audio"] for v in (lead, lower)}
    assert live[lead] != live[lower] and all(any(x) for x in live.values())
    with patch("negotiate.exchange", side_effect=AssertionError("unexpected engine call")):
        for voice in (lead, lower):
            part = take({}, voice)
            assert part["mode"] == "stored" and part["voiceId"] == voice
            assert part["audio"] == live[voice] and "mix" not in part
        with ZipFile(archive) as z:
            files = {name:z.read(name) for name in z.namelist()}
        for start, end in ((12000, 252480), (23999, 24001), (252000, 252480)):
            tracks = [take({}, v, start, end)["audio"] for v in (lead, lower)]
            mix = take({}, None, start, end)["mix"]
            assert len(mix) == 2*(end-start)
            assert all((a+b)//2 == m for (a,), (b,), (m,) in
                       zip(*(struct.iter_unpack("<h", x) for x in [*tracks, mix]), strict=True))
        def reject(voice, file, pin):
            try:
                take({}, voice, project=file, pin=pin)
            except ValueError as exc:
                assert "unconfirmed" in str(exc)
            else:
                raise AssertionError("invalid stem accepted")
        reject("voice.unknown", archive, digest)
        # Update all byte digests. The receiver must still catch a changed sample
        # outside the requested region and a reordered voice index.
        for case in ("changed", "swapped"):
            altered = files.copy()
            clock = json.loads(files["assets/clock.json"])
            if case == "changed":
                name = "assets/stem.1.wav"
                wav = bytearray(files[name])
                wav[44] ^= 16
                altered[name] = bytes(wav)
                clock["stems"][1]["wavSha256"] = sha256(wav).hexdigest()
            else:
                clock["stems"].reverse()
            altered["assets/clock.json"] = json.dumps(clock).encode()
            manifest = json.loads(files["manifest.json"])
            for asset in manifest["assets"]:
                data = altered[asset["path"]]
                asset.update(sha256=sha256(data).hexdigest(), sizeBytes=len(data))
            altered["manifest.json"] = json.dumps(manifest).encode()
            path = root/(case+".ostfp")
            with ZipFile(path, "w") as z:
                for name, data in altered.items():
                    z.writestr(name, data)
            reject(lead, path, sha256(path.read_bytes()).hexdigest())
        for key in ("stem.0", "stem.1", "mix"):
            (root/(key+".wav")).write_bytes(files["assets/"+key+".wav"])
    print("PASS two exact 12000-frame stems, 240480-frame mix, onset, tail, three refusals")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
