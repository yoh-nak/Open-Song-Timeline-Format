"""Control-thread example. Pin the original worker result, never an imported plan."""
from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def checked_sustain(packet, result, result_sha256, score, voice, binding):
    """Verify host-owned result bytes and return absolute vowel times and root."""
    if sha256(result).hexdigest() != result_sha256 or len(packet)<26:
        raise ValueError("stale sustain result")
    plan = json.loads(result)
    magic,rate,count,origin = struct.unpack_from("<8sIIQ",packet)
    a,b,key = plan["startFrame"],plan["endFrame"],plan["root"]
    if (magic != b"OSTFPCM1" or plan["format"] != "vocal-sustain/1"
            or rate != 48000 or plan["rateHz"] != rate or len(packet)!=24+count*2
            or plan["packetSha256"] != sha256(packet).hexdigest()
            or plan["sourceSha256"] != sha256(score).hexdigest()
            or plan["voiceId"] != voice or plan["singerBinding"] != binding
            or not all(type(v) is int for v in (a,b,key)) or not 0<=key<=127
            or not origin<=a<b<=origin+count or b-a<4800 or type(plan["includesAir"]) is not bool):
        raise ValueError("stale sustain binding")
    return a,b,key,int(plan["includesAir"])


def checked_attack(packet, result, result_sha256, score, voice, binding):
    """Return elapsed for immediate MIDI attack, preserving the initial consonant."""
    vowel, _, _, air = checked_sustain(packet, result, result_sha256, score, voice, binding)
    origin, = struct.unpack_from("<Q", packet, 16)
    start = json.loads(result).get("voiceStartFrame")
    if type(start) is not int or not origin <= start <= vowel or (not air and start != origin):
        raise ValueError("missing or invalid voice onset")
    return start - origin


def check(executable):
    from render_voice import PINS
    with TemporaryDirectory() as tmp:
        path = Path(tmp)
        for singer in ("extended","compact-wide"):
            score = HERE.parent/"duet.ostf"
            voice = "voice.lead"
            binding = dict(format="offline-singer/1",voicebank=None,model=None,
                           singer=dict(id=singer,version="1",sha256=PINS[singer]))
            dest = path/(singer+".ostfpcm")
            command = [sys.executable,"-I","-B","-X","utf8",HERE/"render_voice.py",
                       "--score",score,"--voice",voice,"--singer",singer,"--output",dest,"--sustain-plan"]
            raw = subprocess.check_output(command)
            packet = dest.read_bytes()
            args = [packet,raw,sha256(raw).hexdigest(),score.read_bytes(),voice,binding]
            values = checked_sustain(*args)
            assert values == (24000,60000,69,0)
            for i,wrong in enumerate([packet[:-1]+bytes([packet[-1]^1]),raw+b" ","0"*64,
                                      args[3]+b" ","voice.lower",dict(binding,singer=None)]):
                invalid = args.copy()
                invalid[i] = wrong
                try:
                    checked_sustain(*invalid)
                except ValueError:
                    continue
                raise AssertionError("accepted stale input "+str(i))
            subprocess.run([executable,dest,path/"held.wav",*map(str,values)],check=True)
            assert checked_attack(*args) == 0
            wet = json.loads(args[3])
            perf = wet["tracks"][0]["clips"][0]["vocalPerformances"][0]
            perf["breathEvents"] = [
                dict(id="in",start=-720,duration=480,intensity=.6,kind="inhale"),
                dict(id="out",start=1200,duration=240,intensity=.4,kind="exhale")]
            source = path/"air.ostf"
            source.write_bytes(json.dumps(wet,ensure_ascii=False).encode())
            baked = path/(singer+"-air.ostfpcm")
            job = command.copy()
            job[job.index(score)] = source
            job[job.index(dest)] = baked
            reply = subprocess.check_output(job)
            inputs = [baked.read_bytes(),reply,sha256(reply).hexdigest(),source.read_bytes(),voice,binding]
            values = checked_sustain(*inputs)
            elapsed = checked_attack(*inputs)
            assert values == (24000,60000,69,1) and elapsed == 15000
            for bad in (None,5999,24001,True):
                invalid = json.dumps(dict(json.loads(reply),voiceStartFrame=bad)).encode()
                try:
                    checked_attack(inputs[0],invalid,sha256(invalid).hexdigest(),*inputs[3:])
                except ValueError:
                    continue
                raise AssertionError("accepted invalid attack")
            subprocess.run([executable,baked,path/"air.wav",*map(str,values),str(elapsed),dest],check=True)
            # Independent lyric and phoneme input for the next attack.
            second = json.loads(args[3])
            second["lyrics"]["phrases"][0]["text"] = "せ"
            unit = second["lyrics"]["units"][0]
            unit.update(text="せ",pronunciation="セ")
            unit["phonetics"][0]["symbols"] = ["s","e"]
            for track in second["tracks"]:
                events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
                events[-1]["symbol"] = "e"
            source = path/"se.ostf"
            source.write_bytes(json.dumps(second,ensure_ascii=False).encode())
            target = path/(singer+"-se.ostfpcm")
            job = command.copy()
            job[job.index(score)] = source
            job[job.index(dest)] = target
            reply = subprocess.check_output(job)
            meta = [target.read_bytes(),reply,sha256(reply).hexdigest(),source.read_bytes(),voice,binding]
            assert checked_sustain(*meta) == (24000,60000,69,0)
            assert checked_attack(*meta) == 0 and json.loads(reply)["ipa"] == "e"
            subprocess.run([executable,"--join",dest,target],check=True)
            print("PASS",singer,"worker to native, 6 stale and 4 onset refusals")
            lower = path/(singer+"-lower.ostfpcm")
            job = command.copy()
            job[job.index(voice)] = "voice.lower"
            job[job.index(dest)] = lower
            reply = subprocess.check_output(job)
            meta = [lower.read_bytes(),reply,sha256(reply).hexdigest(),score.read_bytes(),"voice.lower",binding]
            assert checked_sustain(*meta) == (24000,60000,57,0)
            assert checked_attack(*meta) == 0
        for lead,low in [("extended","compact-wide"),("compact-wide","extended")]:
            subprocess.run([executable,"--ensemble",path/(lead+".ostfpcm"),
                            path/(low+"-lower.ostfpcm")],check=True)
        command[command.index(score)] = HERE.parent/"melisma.ostf"
        command[command.index(dest)] = path/"refused.ostfpcm"
        for extra,reason in [([],b"one fully supported note"),(["--start","0","--frames","100"],b"complete packet")]:
            proc = subprocess.run(command+extra,capture_output=True)
            assert proc.returncode and reason in proc.stderr and not (path/"refused.ostfpcm").exists(),proc.stderr


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
