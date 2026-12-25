"""Same absolute pre-note m/n windows with and without an internal tempo change."""
from base64 import b64decode, b64encode
from hashlib import sha256
import json
import struct
import subprocess
import sys

from check_cast_nasal_curve import HERE, pitch, source
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render_frames
from check_timed_nasal_pitch import OPTIONS, estimate
from refresh import PreviewSession


def variant(raw, ticks, first_bpm=40):
    doc = json.loads(raw)
    # At 960 PPQ the two equal tick spans cost 75 and 25 frames per tick.
    # The unedited score uses 50 throughout. Only the interior clock differs.
    doc["timeline"]["tempoChanges"].extend([
        dict(at=2880-ticks,bpm=first_bpm), dict(at=2880-ticks//2,bpm=120), dict(at=2880,bpm=60)])
    data = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(data,len(data))
    return data


def check():
    args = [sys.executable,"-B",str(HERE/"cast_worker.py"),"--nasal-curve","--pin-profile","--event-plan"]
    with subprocess.Popen(args,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as worker:
        try:
            hello = json.loads(worker.stdout.readline())
            cast = {v:dict(route=r,binding=hello["routes"][r]) for v,r in
                    [("voice.lead","extended"),("voice.lower","compact-wide")]}
            ticket = 0
            session = PreviewSession()
            for phone,ticks,cents,mode in [("m",8,100,"linear"),("n",16,-100,"step")]:
                raw = source(phone,ticks,cents,mode)
                baseline = None
                for score,shift in [(raw,0), (variant(raw,ticks),0),
                                    (variant(raw,ticks,60),-25*ticks//2), (raw,0)]:
                    edge = 108000+shift
                    start = 108000-50*ticks
                    ticket += 1
                    if edge-start < 384:
                        # The 24 kHz preview explicitly excludes lead-ins below 8 ms.
                        try:
                            _plan(score,["lead"],timed_ipa=True)
                        except ValueError as exc:
                            assert "8–150 ms lead-in: lead.2" in str(exc)
                        else:
                            raise AssertionError("short onset unexpectedly accepted")
                    plan = dict(_plan(score,["lead"],**OPTIONS), independentAttacks=True)
                    row = plan["events"][2]
                    assert (row["start"],row["vowelFrame"]) == (start//2,edge//2)
                    singer = {"lead":"warm" if phone=="m" else "bright"}
                    preview, report = session.render(score,singer,**OPTIONS)
                    assert report["timedIpa"][2]["vowelFrame"] == edge//2
                    assert preview[53000:55000] == _render_frames(plan,singer,53000,2000)
                    assert abs(estimate(preview,edge//2+550)-cents) < 2
                    digest = sha256(score).hexdigest()
                    msg = dict(protocol=hello["protocol"],ticket=ticket,renderProfile=hello["renderProfile"],
                               eventPlan=dict(format=hello["eventPlan"]),start=102000,frames=9000,
                               score=b64encode(score).decode(),
                               cast=dict(format="offline-cast/1",sourceSha256=digest,voices=cast))
                    worker.stdin.write(json.dumps(msg).encode()+b"\n")
                    worker.stdin.flush()
                    reply = json.loads(worker.stdout.readline())
                    assert "error" not in reply, reply.get("error")
                    assert reply["ticket"] == ticket and reply["sourceSha256"] == digest
                    lead = reply["voices"]["voice.lead"]
                    packets = {v:b64decode(reply["voices"][v]["state"],validate=True) for v in cast}
                    pcm = packets["voice.lead"]
                    assert reply["eventPlan"]["rateHz"] == 48000
                    left,nasal,vowel = lead["events"]
                    assert nasal["symbol"] == phone and nasal["requestedIPA"] == phone
                    assert nasal["resolvedNoteId"] == vowel["resolvedNoteId"] == "lead.2"
                    assert left["endFrame"] == nasal["startFrame"] == start
                    assert nasal["endFrame"] == vowel["startFrame"] == edge
                    assert (nasal["offsetFrames"],nasal["frameCount"]) == (start-102000,edge-start)
                    assert vowel["scorePitchSegments"][0]["firstCents"] == cents
                    for packet in packets.values():
                        assert struct.unpack_from("<8sIIQ",packet) == (b"OSTFPCM1",48000,9000,102000)
                        assert len(packet)==18024 and any(packet[24:])
                    measured = pitch(pcm,edge+500)
                    assert abs(measured-cents) < 2
                    if baseline is None:
                        baseline = packets
                        reference = preview
                    elif shift:
                        assert pcm != baseline["voice.lead"]
                    else:
                        assert packets == baseline and preview == reference
                    print(phone,ticket,start,edge,measured,flush=True)
        finally:
            worker.stdin.close()
            worker.wait(timeout=10)
    assert worker.returncode == 0
    for phone in ("m","n"):
        short = source(phone,6,100,"linear")
        assert _plan(short,["lead"],**OPTIONS)["events"][2]["start"] == 53850
        for data in (source(phone,5,100,"linear"),source("s",6,100,"linear")):
            try:
                _plan(data,["lead"],**OPTIONS)
            except ValueError as exc:
                assert "ms lead-in: lead.2" in str(exc)
            else:
                raise AssertionError("invalid short onset accepted")
    print("PASS 6.25 ms linked nasal floor, two clocks, tempo change and undo")


if __name__ == "__main__":
    check()
