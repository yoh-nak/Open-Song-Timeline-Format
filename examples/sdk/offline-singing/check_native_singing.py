"""Compare the Windows C++17 embedding host with the Node JSONL host."""
from pathlib import Path
import json
import os
import shutil
import struct
import subprocess
import sys
import sysconfig
import wave


def main(compiler, out):
    if sys.version_info[:2] != (3,12) or sys.platform != "win32":
        raise RuntimeError("tested build recipe requires Windows CPython 3.12")
    d = Path(__file__).resolve().parent
    root = d.parents[2]
    python = Path(sys.executable)
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node required")
    out = out.resolve()
    out.mkdir(parents=True)
    env = dict(os.environ, TEMP=str(out), TMP=str(out), PYTHONPATH="", PYTHONNOUSERSITE="1",
               PATH=os.pathsep.join([str(python.parent),str(compiler.parent),os.environ["PATH"]]))
    def execute(args, success=True):
        r = subprocess.run(args, cwd=out, env=env, capture_output=True, timeout=180)
        if success != (r.returncode == 0):
            raise RuntimeError((r.returncode,r.stdout[-500:],r.stderr[-1200:]))
        return r

    exe = out/"host.exe"
    execute([compiler,"-std=c++17","-Wall","-Wextra","-Werror","-O2","-municode",
             "-I"+sysconfig.get_path("include"), d/"native_singing.cpp",
             Path(sys.base_prefix)/"libs/python312.lib","-o",exe])
    ref = out/"node"
    execute([node,d/"check_singing_host.mjs",python,ref])
    plan = json.loads((ref/"plan.json").read_bytes())
    score = d/"duet.ostf"
    cmd = [exe,root,python,node]
    native = out/"native"
    result = execute([*cmd,score,native,plan["planId"]])
    assert json.loads((native/"plan.json").read_bytes()) == plan
    assert result.stdout.splitlines()[-1].decode() == plan["planId"]+" 21000 39960"
    for name,n in (("lead",39480),("lower",39960)):
        raw = (native/(name+".s16le")).read_bytes()
        assert len(raw) == 2*n and raw == (ref/(name+".s16le")).read_bytes()
    with wave.open(str(ref/"mix.wav"),"rb") as w:
        assert w.getparams()[:4] == (1,2,48000,39960)
        mix = w.readframes(39960)
    assert mix == (native/"mix.s16le").read_bytes()
    pcm = struct.unpack("<39960h",mix)
    floats = (native/"blocks.f32").read_bytes()
    assert len(floats) == 6*257*4
    for i,start in enumerate((20888,23964,35999,60000,60900,60960)):
        block = struct.unpack_from("<257f",floats,i*257*4)
        expected = tuple(pcm[f-21000]/32768 if 21000 <= f < 60960 else 0.
                         for f in range(start,start+257))
        assert block == expected
        assert result.stdout.splitlines()[i].split() == [str(start).encode(),
            str(max(0,min(60960,start+257)-max(21000,start))).encode()]
    changed = out/"changed.ostf"
    changed.write_bytes(score.read_bytes()+b" ")
    r = execute([*cmd,changed,out/"stale",plan["planId"]],False)
    assert b"stale-plan" in r.stderr and not (out/"stale").exists()
    data = json.loads(score.read_bytes())
    data["tracks"][1]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0]["symbol"] = "s"
    changed.write_text(json.dumps(data),encoding="utf8")
    r = execute([*cmd,changed,out/"blocked"],False)
    assert r.returncode == 2 and not (out/"blocked").exists()
    report = json.loads(r.stderr)
    assert not report["ready"] and report["voices"][1]["job"]["unsupported"] == [
        dict(eventId="a.lower",alphabet="ipa",symbol="s")]
    print(result.stdout.decode(), "verified stems, mix, six blocks, stale score and unsupported IPA")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(strict=True), Path(sys.argv[2]))
