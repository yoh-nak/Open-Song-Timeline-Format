"""Offline 48 kHz mono PCM16 breath layer. Never run on the audio callback."""
import hashlib
import math
import struct


def _ease(x):
    x = min(1., max(0., x))
    return x*x*(3-2*x)


def texture(key, length, strength, kind="inhale"):
    if (type(key) is not bytes or len(key) < 8 or type(length) is not int
            or not 2 <= length <= 48000*10 or kind not in ("inhale", "exhale")
            or type(strength) not in (int, float) or not 0 <= strength <= 1):
        raise ValueError("invalid breath parameters")
    if not strength or length < 4:
        return bytes(length*2)
    inward = kind == "inhale"
    seed, shade, timing = struct.unpack("<IHH", key[:8])
    scale = (.91+.18*shade/65535)*(1 if inward else .83)
    crest = (.38 if inward else .19)+.12*timing/65535
    # Broader, independently moving resonances. Lower the bright band as
    # airflow subsides. Smooth irregular pressure changes in physical time.
    bands = ((640,410,.88), (1540,710,.59), (2680,1080,.22 if inward else .12))
    poles = [math.exp(-math.pi*w/48000) for _,w,_ in bands]
    prev, older = [0.]*3, [0.]*3
    values = []
    pressure = target = noise = 0.
    due = 0
    for i in range(length):
        if i == due:
            seed = (1664525*seed+1013904223) & 0xffffffff
            target = seed/2**31-1
            due += 480+seed%1177
        pressure += .003*(target-pressure)
        t = i/(length-1)
        opening = _ease(t/crest)
        closing = _ease((t-crest)/(1-crest))
        flow = opening*(1-closing)*(1+.22*pressure)
        seed = (1664525*seed+1013904223) & 0xffffffff
        white = seed/2**31-1
        drive = white-.60*noise
        noise = white
        sample = 0.
        for k,(center,_,gain) in enumerate(bands):
            r = poles[k]
            shift = (.13-.035*k)*opening-(.07+.035*k)*closing+.025*pressure
            angle = math.tau*center*scale*(1+shift)/48000
            y = 2*r*math.cos(angle)*prev[k]-r*r*older[k]+math.sin(angle)*(1-r)*drive
            older[k],prev[k] = prev[k],y
            sample += gain*y*(1-.21*k*closing)
        values.append(flow*sample)
    rms = math.sqrt(sum(x*x for x in values)/length)
    if not rms:
        return bytes(length*2)
    gain = min(32768*.01*strength/rms,32767/max(map(abs,values)))
    return struct.pack(f"<{length}h",*(round(x*gain) for x in values))


def render_breaths(voice_id, events, frame, start, count, *, occupied=()):
    """Explicit clip events with absolute ticks. Return a separate layer and conflicts."""
    if (not isinstance(voice_id,str) or not voice_id or type(start) is not int or start < 0
            or type(count) is not int or not 1 <= count <= 48000*60):
        raise ValueError("invalid breath window")
    busy = list(occupied)
    data = bytearray(2*count)
    issues = []
    for event in events:
        tick, duration = event["start"],event["duration"]
        if type(tick) is not int or type(duration) is not int or duration <= 0:
            raise ValueError("invalid breath ticks")
        if event.get("intensity",.5) == 0 and type(event.get("intensity")) in (int,float):
            continue
        a,b = frame(tick),frame(tick+duration)
        if type(a) is not int or type(b) is not int or b <= a:
            raise ValueError("invalid breath clock")
        if any(a < right and b > left for left,right in busy):
            issues.append((a,b,"occupied"))
            continue
        busy.append((a,b))
        lo,hi = max(a,start),min(b,start+count)
        if lo >= hi:
            continue
        key = hashlib.sha256(f"{voice_id}\0{tick}\0{event['kind']}".encode()).digest()
        pcm = texture(key,b-a,event.get("intensity",.5),event["kind"])
        data[2*(lo-start):2*(hi-start)] = pcm[2*(lo-a):2*(hi-a)]
    return bytes(data), issues
