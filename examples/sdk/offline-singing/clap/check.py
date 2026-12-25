"""End-to-end Windows test. Pass a directory containing host.exe and voice.clap."""
import json
from hashlib import sha256
from pathlib import Path
import struct
import subprocess
import sys
import wave

here = Path(__file__).resolve().parent
offline = here.parent
sys.path[:0] = [str(offline), str(offline.parent/"phoneme-window")]
from check_formant_bank import BANK, PIN, cast, fixture, bank_route
from cast_routes import FileBank
from cast_fallback import deliver
from prepare import prepare_voice, prepare_request


def check_transport(root, states):
    """Use real, distinct singer output for the in-block transport probe."""
    from tempfile import TemporaryDirectory
    from read_join import blocks

    with TemporaryDirectory() as folder:
        directory = Path(folder)
        for hz in (44100, 48000, 96000):
            first, count = hz + 1, 1031
            start = first * 48000 // hz
            end = ((first + count - 1) * 48000 + hz - 1) // hz + 1
            (directory/"window.txt").write_text(f"{hz} {first} {count}", encoding="ascii")
            voices = []
            for name, packet in zip(("lead", "lower"), states):
                origin, = struct.unpack_from("<Q", packet, 16)
                cut = struct.pack("<8sIIQ", b"OSTFPCM1", 48000, end-start, start)
                cut += packet[24+2*(start-origin):24+2*(end-origin)]
                (directory/("whole-"+name)).write_bytes(packet)
                (directory/("region-"+name)).write_bytes(cut)
                data = b"".join(blocks(packet, origin, hz, first, count))
                (directory/(name+".f32le")).write_bytes(data)
                samples = struct.unpack(f"<{count}f", data)
                assert any(samples[37:93]) and any(samples[301:335])
                voices.append(samples[:512])
            assert voices[0] != voices[1]
            subprocess.run([root/"host.exe", root/"voice.clap", "--compare-f32", directory],
                           check=True)


def verify(root, label, state):
    path = root/(label+".state")
    path.write_bytes(state)
    raw = root/(label+".f32")
    subprocess.run([str(root/"host.exe"), str(root/"voice.clap"), str(path), str(raw)], check=True)
    with wave.open(str(root/(label+".wav")), "wb") as out:
        out.setparams((1,2,48000,0,"NONE","NONE"))
        out.writeframes(state[24:])
    _, rate, count, origin = struct.unpack_from("<8sIIQ", state)
    pcm = struct.unpack_from(f"<{count}h", state, 24)
    assert any(pcm)
    received = raw.read_bytes()
    offset = 0
    for hz in (48000,44100,96000):
        def expected(frame):
            i, rem = divmod(frame*rate, hz)
            i -= origin
            if not 0 <= i < count:
                return 0.
            a = pcm[i]
            b = pcm[i+1] if i+1 < count else 0
            return (a*(hz-rem)+b*rem)/(hz*32768)
        seq = [expected(i) for i in range(6*hz)]
        seq.extend(expected(2*hz+i) for i in range(257))
        seq.extend([0.]*514)
        seq.extend(expected(2*hz+i) for i in range(17))
        seq.extend(expected(hz//2+i) for i in range(240))
        actual = struct.unpack_from(f"<{len(seq)}f",received,offset)
        offset += 4*len(seq)
        assert all(abs(a-b) <= (0 if hz==48000 else 1e-7) for a,b in zip(seq,actual))
        print(label,hz,len(seq),max(abs(a-b) for a,b in zip(seq,actual)),flush=True)
    assert offset == len(received)


def via_request(root, key, snapshots, registry):
    path = root/(key+".requested.state")
    raw = root/(key+".requested.f32")
    command = [str(root/"host.exe"), str(root/"voice.clap"), str(path), str(raw), key]
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as host:
        try:
            ticket, snapshot, start, frames, voice, route = host.stdout.readline().split()
            request = dict(ticket=int(ticket), snapshot=int(snapshot), start=int(start),
                           frames=int(frames), voice=voice, route=route)
            assert key == voice
            for bad in (dict(route="wrong"), dict(snapshot=2), dict(frames=0), dict(ticket=0)):
                try:
                    prepare_request(dict(request, **bad), snapshots, registry)
                except ValueError:
                    pass
                else:
                    raise AssertionError("accepted invalid selection")
            result, state, info = prepare_request(request, snapshots, registry)
            assert result == int(ticket) and info["route"] == route and info["voiceId"] == key
            path.write_bytes(state)
            host.communicate(str(result)+"\n", timeout=30)
            assert host.returncode == 0
            return state, info
        finally:
            if host.poll() is None:
                host.kill()


def check(root):
    source, edits = fixture()
    profile = cast("extended")
    lead, lower = "voice.lead", "voice.lower"
    pin = bank_route(BANK, PIN)[1]
    full = profile["singer_bindings"][lower]
    registry = {"alto": FileBank(BANK,pin), "full": (profile["default"],full)}
    saved = json.dumps(dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                      voices={lead:dict(route="alto",binding=pin),
                              lower:dict(route="full",binding=full)})).encode()
    settings = dict(start_frame=12000, **edits)
    project = root/"voices.ostfp"
    approved = deliver(project,source,saved,registry,include_stems=True,**settings)
    states = []
    for key in (lead,lower):
        def prepare(routes):
            return prepare_voice(source,saved,routes,key,12000,252480,
                                 project=project,approved=approved,**settings)
        snapshots = {1:(source,saved,dict(settings,project=project,approved=approved))}
        state, info = via_request(root,key,snapshots,registry)
        stored, other = prepare({})
        assert info["mode"]=="live" and other["mode"]=="stored" and state==stored
        verify(root,key,state)
        assert (root/(key+".requested.f32")).read_bytes() == (root/(key+".f32")).read_bytes()
        states.append(state)
    assert states[0]!=states[1]
    check_transport(root, states)
    print("PASS two singer assignments, archived and live, three output rates, state reopen and seeks")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
