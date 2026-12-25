"""Time a local JSON-lines round trip, including packet decoding. No DAW required."""
from base64 import b64decode, b64encode
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast_worker import OFFLINE, PROTOCOL, registry, serve
from cast_fallback import deliver
from check_cast_recall import PIN


def worker(project, approved):
    run = subprocess.run
    timings = {"reader": [], "engine": []}

    def timed(cmd, *args, **kwargs):
        t = perf_counter()
        try:
            return run(cmd, *args, **kwargs)
        finally:
            timings["reader" if cmd[0] == "node" else "engine"].append(
                round(1000*(perf_counter()-t), 2))

    with patch("subprocess.run", timed):
        serve(registry([]), (project, approved), hybrid=True, reuse_hybrid=True)
    print(json.dumps(timings), file=sys.stderr)


def measure(folder):
    project = folder/"group.ostfp"
    routes = registry([("alto", OFFLINE/"alto.formants.json", PIN)])
    source = (OFFLINE/"mixed.ostf").read_bytes()
    keys = ["voice.lead", "voice.lower"]
    cast = dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                voices={keys[0]:dict(route="extended", binding=routes["extended"][1]),
                        keys[1]:dict(route="alto", binding=routes["alto"].binding)})
    approved = deliver(project, source, json.dumps(cast, ensure_ascii=False).encode(),
                       routes, include_stems=True)
    with ZipFile(project) as archive:
        reference = [archive.read(f"assets/stem.{i}.wav")[44:] for i in range(2)]
    command = [sys.executable, "-I", "-B", "-X", "utf8", __file__, "--worker", str(project), approved]
    results = []
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE) as child:
        try:
            assert json.loads(child.stdout.readline())["protocol"] == PROTOCOL
            for ticket, start in enumerate([21000,35000,65000,21000,90000,170000,242880,35000],1):
                msg = dict(protocol=PROTOCOL, ticket=ticket, score=b64encode(source).decode(),
                           cast=cast, start=start, frames=9600)
                t = perf_counter()
                child.stdin.write(json.dumps(msg).encode()+b"\n")
                child.stdin.flush()
                reply = json.loads(child.stdout.readline())
                assert reply.get("ticket")==ticket and reply.get("storedProjectSha256")==approved, reply.get("error")
                for i, key in enumerate(keys):
                    item = reply["voices"][key]
                    assert item["reuse"]["mode"] == ("stored" if i else "full" if ticket==1 else "reused")
                    data = b64decode(item["state"], validate=True)
                    assert struct.unpack_from("<8sIIQ",data)==(b"OSTFPCM1",48000,9600,start)
                    left = (start-21000)*2
                    assert data[24:]==reference[i][left:left+19200]
                results.append(round(1000*(perf_counter()-t),2))
                print(ticket,start,results[-1],flush=True)
            child.stdin.close()
            assert child.wait(timeout=30)==0
            calls = json.loads(child.stderr.read())
        finally:
            if child.poll() is None:
                child.kill()
    print(json.dumps(dict(firstMs=results[0],warmMedianMs=median(results[1:]),
                          warmMs=results[1:],childMs=calls)))


if __name__=="__main__":
    if sys.argv[1:2]==["--worker"]:
        worker(*sys.argv[2:])
    else:
        with TemporaryDirectory() as tmp:
            measure(Path(tmp))
