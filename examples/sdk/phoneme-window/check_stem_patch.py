"""Run the patched PCM receiver without the SDK and compare with fresh renders."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from check_rest_s_edit import previous, render_edits
from stem_patch import make_stem_patch, apply_stem_patch

RECEIVER = """
import json,sys
sys.path.insert(0,sys.argv[1])
from stem_patch import apply_stem_patch
assert 'ostf_sdk' not in sys.modules and 'reuse' not in sys.modules
header, expected = map(json.loads,sys.argv[2:4])
pcm = sys.stdin.buffer.read(2*header['frames'])
sys.stdout.buffer.write(apply_stem_patch(pcm, header, sys.stdin.buffer.read(), **expected))
"""


def analyze(root):
    for singer in ("extended","compact-wide"):
        folder = root/singer
        for first,last,fresh in (("base","edited","direct"),("edited","undo","base")):
            for index,voice in enumerate(("voice.lead","voice.lower")):
                old,pcm,states = previous(folder/first,index)
                new,expected,points = previous(folder/fresh,index)
                header,data = make_stem_patch(folder/first,folder/last,voice)
                target = dict(voice_id=voice,origin=old["pcm"]["startFrame"],
                              before_id=old["requestId"],after_id=new["requestId"],
                              after_sha256=sha256(expected).hexdigest())
                result = subprocess.run([sys.executable,"-I","-S","-B","-c",RECEIVER,
                                         str(Path(__file__).resolve().parent),json.dumps(header),
                                         json.dumps(target)],input=pcm+data,capture_output=True)
                assert result.returncode==0 and result.stdout==expected, result.stderr
                if index:
                    assert not data and header["startFrame"]==header["endFrame"]==target["origin"]
                    continue
                info = json.loads((folder/last/"0.report.json").read_bytes())
                diff = info["pcmDifference"]
                assert (header["startFrame"],header["endFrame"]) == (diff["startFrame"],diff["endFrame"])
                assert header["startFrame"] >= 76000 and header["endFrame"] > points[5]["frame"]==81300
                assert states[5]!=points[5] and states[6]==points[6]
                assert header["endFrame"] < points[6]["frame"]
                for h,p,x in (
                    (dict(header,voiceId="voice.lower"),data,pcm),
                    (dict(header,origin=0),data,pcm),
                    (dict(header,beforeId="stale"),data,pcm),
                    (dict(header,afterId="stale"),data,pcm),
                    (dict(header,afterSha256="0"*64),data,pcm),
                    (dict(header,startFrame=True),data,pcm),
                    (dict(header,startFrame=11999),data,pcm),
                    (header,data[:-1],pcm),
                    (header,bytes([data[0]^1])+data[1:],pcm),
                    (header,data,pcm[:-1]+bytes([pcm[-1]^1]))):
                    try:
                        apply_stem_patch(x,h,p,**target)
                    except ValueError:
                        continue
                    raise AssertionError("invalid patch accepted")
                print(singer,last,header["startFrame"],header["endFrame"],
                      len(data),len(pcm),diff["changedFrameCount"],flush=True)
                (folder/(last+".patch.json")).write_text(json.dumps(header,indent=2),encoding="utf8")
                (folder/(last+".s16le")).write_bytes(data)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    render_edits(folder,air_clock=True,vowel_ticks=96)
    analyze(folder)
