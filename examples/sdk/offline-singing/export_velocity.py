"""Export the paired reference host's lead velocity envelope and monitor inputs."""
from contextlib import redirect_stdout
import hashlib
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory

from connected_si import encode
from paired_s import paired
from remix_si import update
from swap_si import bridge,monitor,previous_by_voice


def digest(data):
    return hashlib.sha256(data).hexdigest()


def export(folder,edit,dest):
    if (folder/"paired.ostf").read_bytes()!=paired():
        raise ValueError("expected the paired reference score")
    audit=json.loads((edit/"remix.json").read_bytes())
    edits=audit["edits"]
    if len(edits)<2 or any((e["trackId"],e["clipId"])!=("lead","clip.lead") for e in edits):
        raise ValueError("expected multiple lead edits")
    requests=[(e["noteId"],e["velocity"]) for e in edits]
    with TemporaryDirectory() as temp, redirect_stdout(sys.stderr):
        check=Path(temp)/"check"
        update(folder,"lead","clip.lead",*requests[0],check,then=requests[1:])
        for name in ("edited.ostf","remix.json","monitor.wav"):
            if (check/name).read_bytes()!=(edit/name).read_bytes():
                raise ValueError("stale "+name)
    if any(audit["vowelSupport"].values()) or set(audit["softNotes"])!={"voice.lead"}:
        raise ValueError("expected only lead attenuation")
    rows=audit["softNotes"]["voice.lead"]
    if len(rows)!=len(edits):
        raise ValueError("all edits must be soft vowels")
    takes=previous_by_voice(folder/"edit")
    _,_,base=monitor(takes)
    job,pcm,_=takes["voice.lead"]
    stem,_=bridge(job,pcm)
    if len(base)!=len(stem) or audit["divisor"]!=2:
        raise ValueError("expected aligned lead and monitor")
    assets={"edited.ostf":(edit/"edited.ostf").read_bytes(),
            "base.pcm":struct.pack(f"<{len(base)}h",*base),
            "lead.pcm":struct.pack(f"<{len(stem)}h",*stem),
            "stored.wav":(edit/"monitor.wav").read_bytes()}
    plan=encode(dict(format="paired-velocity/1",pcm=audit["pcm"],rows=rows,
                     monitorSha256=audit["monitorSha256"],
                     sha256={name:digest(data) for name,data in assets.items()}))
    dest.mkdir()
    for name,data in assets.items():
        (dest/name).write_bytes(data)
    (dest/"plan.json").write_bytes(plan)
    return digest(plan)


if __name__=="__main__":
    print(export(*(Path(arg) for arg in sys.argv[1:])))
