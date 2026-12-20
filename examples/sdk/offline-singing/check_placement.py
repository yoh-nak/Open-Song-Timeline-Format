"""Independent PCM oracle for the off-grid two-voice transfer fixture."""
import json
from pathlib import Path
import struct
import subprocess
import sys
import wave

from check_variant_edits import members
from make_transfer import HERE, digest


def check_placement(root, package, pin):
    original = members(package)
    command = ["node", HERE/"place_variants.mjs", package, pin]
    normal = ("extended","compact")
    swapped = normal[::-1]

    def run(label, origin, start, end, cast=normal, synth=False, ppq=480):
        dest = root/label
        subprocess.run([*command,dest,str(ppq),str(origin),str(start),str(end),*cast,
                        "allow-approximation",*([sys.executable] if synth else [])],check=True)
        report = json.loads((dest/"placement.json").read_bytes())
        assert report["packageSha256"] == pin
        assert report["preflight"]["targetPpq"] == ppq
        assert len(report["preflight"]["issues"]) == (4 if ppq == 480 else 0)
        assert report["output"] == dict(startFrame=start,frameCount=end-start,rateHz=48000,
                                        channels=1,format="s16le")
        assert report["scoreOriginFrame"] == origin
        rows = report["stems"]
        assert len(rows) == 2
        assert rows[0]["phonemes"][3]["hostStartFrame"] == origin+101950
        assert rows[0]["phonemes"][4]["hostStartFrame"] == rows[1]["phonemes"][2]["hostStartFrame"] == origin+106800
        assert rows[1]["pitchCurves"][0]["points"][1]["hostFrame"] == origin+36050
        first, stop = origin+21000, origin+179280
        a, b = max(first,start), min(stop,end)
        assert report["overlap"] == (dict(sourceStartFrame=a-origin,hostStartFrame=a,
            outputOffsetFrames=a-start,frameCount=b-a) if a<b else None)

        def read(entry):
            path = dest/entry["file"]
            assert digest(path.read_bytes()) == entry["sha256"]
            with wave.open(str(path)) as stream:
                assert stream.getparams()[:4] == (1,2,48000,end-start)
                return struct.unpack(f"<{end-start}h",stream.readframes(end-start))

        tracks = []
        for i, row in enumerate(rows):
            assert row["singer"] == cast[i] and row["voiceId"] == ("voice.lead","voice.lower")[i]
            route = "resynthesized" if synth else "stored"
            assert row["route"] == (route if a<b else "silence"), row
            raw = original[f'assets/{row["voiceId"]}.{cast[i]}.wav'][44:]
            src = struct.unpack("<158280h",raw)
            data = read(row)
            assert all(x == (src[t-first] if first<=t<stop else 0) for t,x in enumerate(data,start))
            tracks.append(data)
        mix = read(report["mix"])
        assert all(v == (l+r)//2 for l,r,v in zip(*tracks,mix,strict=True))
        return mix

    full = run("stored",1237,0,192000)
    assert full == run("exact-grid",1237,0,192000,ppq=960)
    assert full == run("fresh",1237,0,192000,synth=True)
    parts = [run(f"part-{a}",1237,a,b) for a,b in
             [(0,22237),(22237,103188),(103188,108037),(108037,180517),(180517,192000)]]
    assert sum(parts,()) == full
    assert run("inside",1237,103188,111003,synth=True) == full[103188:111003]
    run("negative",-102001,0,11000,swapped,True)
    run("tail",1237,180037,181000,swapped,True)
    run("no-overlap",-179280,0,300,swapped,True)
    for origin,start,end,policy in [(0,1,1,"exact"),(0,-1,1,"exact"),(0,0,1440001,"exact"),
                                    (2**53-1,0,10,"allow-approximation"),(0,0,10,"exact")]:
        bad = root/"rejected"
        result = subprocess.run([*command,bad,"480",str(origin),str(start),str(end),*normal,policy],
                                capture_output=True)
        assert result.returncode and not bad.exists()
    assert digest(package.read_bytes()) == pin
    print("12 host windows, 480/960 PPQ, 5 joined blocks, 5 rejected requests, source unchanged")


if __name__ == "__main__":
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as tmp:
        check_placement(Path(tmp),Path(sys.argv[1]),sys.argv[2])
