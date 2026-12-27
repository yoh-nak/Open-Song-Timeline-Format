"""Worker-only, host-registered mono recordings for the C++ vocal player."""
from dataclasses import dataclass
from bisect import bisect_left
from hashlib import sha256
from io import BytesIO
import math
from pathlib import Path
import struct
import wave

from prepare import encode_voice


@dataclass(frozen=True)
class Recording:
    singer: str
    version: str
    language: str
    ipa: tuple[str, ...]
    digest: str
    root: int | None  # None explicitly opts into worker pitch detection
    start: int
    vowel: int
    end: int


def _validate(selection):
    """Validate the complete recording identity.
    Input coordinates are frames of the original WAV, end exclusive. The entire
    region after vowel must be a single sustain-safe vowel selected by the host.
    """
    if (not isinstance(selection, Recording)
            or not all(isinstance(x,str) and x.strip() for x in
                       (selection.singer,selection.version,selection.language,selection.digest))
            or not isinstance(selection.ipa,tuple) or not selection.ipa
            or not all(isinstance(x,str) and x.strip() for x in selection.ipa)
            or any(type(x) is not int for x in
                   (selection.start,selection.vowel,selection.end))
            or (selection.root is not None and (type(selection.root) is not int or not 0<=selection.root<=127))
            or not 0<=selection.start<=selection.vowel<selection.end):
        raise ValueError("invalid recorded syllable")


def prepare_recording(selection, registry):
    """Resolve an exact host entry, returning packet, root and vowel interval."""
    _validate(selection)
    path = registry.get(selection)
    if path is None:
        raise ValueError("unregistered singer, version, pronunciation or region")
    raw = _snapshot(path,selection.digest)
    return _decode(selection,raw)


def _snapshot(path,digest):
    # No path from the song. Check and decode the same bounded snapshot.
    with Path(path).open("rb") as stream:
        raw = stream.read(8*1024*1024+1)
    if len(raw)>8*1024*1024 or sha256(raw).hexdigest()!=digest:
        raise ValueError("oversize or stale recording")
    return raw


def _decode(selection,raw):
    count = selection.end-selection.start
    try:
        with wave.open(BytesIO(raw),"rb") as w:
            rate = w.getframerate()
            if (rate not in (44100,48000) or w.getnchannels()!=1 or w.getsampwidth()!=2
                    or w.getcomptype()!="NONE"):
                raise ValueError("requires mono PCM16 at 44100 or 48000 Hz")
            if (selection.end>w.getnframes() or count>4*rate
                    or selection.end-selection.vowel<rate//10):
                raise ValueError("invalid recorded extent")
            w.setpos(selection.start)
            pcm = w.readframes(count)
    except (wave.Error,EOFError,struct.error) as error:
        raise ValueError("invalid WAV") from error
    if len(pcm)!=count*2:
        raise ValueError("truncated recorded extent")
    lead = selection.vowel-selection.start
    if max(abs(x) for x, in struct.iter_unpack("<h",pcm[2*lead:]))<33:
        raise ValueError("silent recorded vowel")
    if rate==44100:
        # Linear interpolation on a rational source clock, hold the final sample.
        samples = struct.unpack(f"<{count}h",pcm)
        count = (count*160+73)//147
        lead = (lead*160+73)//147
        pcm = bytearray(2*count)
        for i in range(count):
            j,r = divmod(i*147,160)
            x = samples[j]*(160-r)+samples[min(j+1,len(samples)-1)]*r
            struct.pack_into("<h",pcm,2*i,round(x/160))
    root = selection.root
    if root is None:
        root = _estimate_root(pcm,lead,count)
    return encode_voice(pcm,0,count),root,lead,count


def _estimate_root(pcm,begin,end,*,full_rate=False):
    """Steady monophonic vowel only. Estimate on three 60 ms windows at 48 kHz."""
    def window(start,factor=4):
        raw = struct.unpack_from("<2880h",pcm,2*start)
        # Average four frames before decimation. Remove DC before correlation.
        mean = sum(raw)/len(raw)
        x = [sum(raw[i:i+factor])/factor-mean for i in range(0,len(raw),factor)]
        size = 2080//factor
        energy = sum(t*t for t in x[:size])
        if energy < size*32**2:
            raise ValueError("insufficient voiced energy")
        values = []
        for lag in range(12//factor,752//factor):
            shifted = x[lag:lag+size]
            norm = sum(t*t for t in shifted)
            cross = sum(a*b for a,b in zip(x,shifted))
            values.append(cross/math.sqrt(energy*norm) if norm else 0.)
        peaks = [i for i in range(1,len(values)-1)
                 if values[i-1]<values[i]>=values[i+1]]
        # Compare interpolated maxima. A near-integer lag at twice the
        # true period otherwise wins over a fractional fundamental lag.
        def peak(i):
            left,mid,right = values[i-1:i+2]
            delta = .5*(left-right)/(left-2*mid+right)
            return mid+.25*(right-left)*delta,delta
        best = max((peak(i)[0] for i in peaks),default=0.)
        if best<.85:
            raise ValueError("unvoiced or irregular recording")
        i = next(i for i in peaks if peak(i)[0]>=best-.025)
        lag = 12//factor+i+peak(i)[1]
        hz = (48000/factor)/lag
        if not 65<=hz<=800:
            raise ValueError("recording pitch outside detection range")
        return 69+12*math.log2(hz/440)

    span = end-begin-2880
    estimates = sorted(window(begin+span*k//4,1 if full_rate else 4) for k in (1,2,3))
    if estimates[-1]-estimates[0]>.35:
        if full_rate:
            raise ValueError("unstable recorded pitch")
        # Coarse sampling can favor two or three periods over one when
        # strong upper harmonics make the correlation peaks narrow. Remeasure
        # all three windows independently, never snap to a requested pitch.
        estimates = sorted(window(begin+span*k//4,1) for k in (1,2,3))
        if estimates[-1]-estimates[0]>.35:
            raise ValueError("unstable recorded pitch")
    return estimates[1]


def retune_vowel(prepared,target,*,track_cycles=False):
    """Worker-only pitch-synchronous overlap-add for one steady recorded vowel.
    Pass the intact result of prepare_recording, or the PCM tuple of an alias.
    Return a replacement packet with unchanged timing, rooted at target.
    track_cycles selects local source periods for a steady monophonic recording.
    """
    packet,root,lead,count = prepared
    if (not isinstance(packet,bytes) or type(count) is not int or type(lead) is not int
            or not 0<=lead<=count-4800 or count>192000 or len(packet)!=24+2*count
            or struct.unpack_from("<8sIIQ",packet)!=(b"OSTFPCM1",48000,count,0)
            or type(root) not in (int,float) or not 0<=root<=127
            or type(target) is not int or not 0<=target<=127):
        raise ValueError("invalid recorded transposition")
    if target==root and not track_cycles:
        return prepared
    if abs(target-root)>5.01:
        raise ValueError("recorded shift exceeds five semitones")
    pcm = packet[24:]
    measured = _estimate_root(pcm,lead,count)
    if abs(measured-root)>.2:
        raise ValueError("recorded root disagrees with measured vowel")
    if target==root:
        return prepared
    period = 48000/(440*2**((measured-69)/12))
    stride = 48000/(440*2**((target-69)/12))
    n = count-lead
    def centers(anchor):
        for k in range(-2,math.ceil(n/stride)+2):
            yield anchor+k*stride
    marks = _pitch_marks(pcm,lead,period) if track_cycles else None
    result = _overlap_add(pcm,lead,n,period,centers,marks)
    if abs(_estimate_root(result,lead,count)-target)>.2:
        raise ValueError("unstable transposed vowel")
    return encode_voice(result,0,count),target,lead,count


def _pitch_marks(pcm,lead,period):
    """Estimate one source mark per cycle, relative to the vowel, at 48 kHz."""
    n = len(pcm)//2-lead
    x = struct.unpack_from(f"<{n}h",pcm,lead*2)
    # Start inside the voiced region, away from both the consonant and tail.
    middle = n//2
    anchor = max(range(middle,middle+round(period)),key=lambda i: abs(x[i]))
    radius = max(2,round(.08*period))
    width = round(.4*period)
    step = max(1,width//16)

    def follow(direction):
        current = anchor
        while True:
            expected = round(current+direction*period)
            if not 0<=expected<n:
                return
            # Correlate a bounded neighborhood with the preceding cycle.
            # At an exposed edge use the last complete phase estimate.
            if expected-width-radius>=0 and expected+width+radius<n:
                offsets = range(-width,width+1,step)
                def correlation(candidate):
                    energy = sum(x[candidate+j]**2 for j in offsets)
                    if not energy:
                        return -math.inf
                    return sum(x[current+j]*x[candidate+j] for j in offsets)/math.sqrt(energy)
                expected = max(range(expected-radius,expected+radius+1),
                               key=lambda i:(correlation(i),-abs(i-expected)))
            current = expected
            yield current
    return tuple(reversed(list(follow(-1))))+(anchor,)+tuple(follow(1))


def _overlap_add(pcm,lead,n,period,centers,marks=None):
    source_length = len(pcm)//2-lead
    x = struct.unpack_from(f"<{source_length}h",pcm,lead*2)
    # Keep two source periods at either end at their original speed.
    edge = math.ceil(2*period)
    def source_time(dst):
        if source_length==n or dst<=edge:
            return dst
        if dst>=n-edge:
            return dst+source_length-n
        return edge+(dst-edge)*(source_length-2*edge)/(n-2*edge)
    # Place glottal pulse candidates at a common phase. Each grain keeps
    # its original spacing internally, only the synthesis centers move.
    anchor = marks[0] if marks else max(range(round(period)),key=lambda i: abs(x[i]))
    sums = [0.]*n
    weights = [0.]*n
    for dst in centers(anchor):
        where = source_time(dst)
        if marks:
            k = bisect_left(marks,where)
            src = min(marks[max(0,k-1):k+1],key=lambda m:abs(m-where))
        else:
            src = anchor+round((where-anchor)/period)*period
        for i in range(max(0,math.ceil(dst-period)),min(n,math.ceil(dst+period))):
            delta = i-dst
            where = src+delta
            if not 0<=where<source_length-1:
                continue
            j = int(where)
            weight = .5+.5*math.cos(math.pi*delta/period)
            sums[i] += weight*(x[j]+(x[j+1]-x[j])*(where-j))
            weights[i] += weight
    result = bytearray(pcm[:2*lead])+bytearray(n*2)
    for i in range(n):
        mix = min(1.,i/period,(n-1-i)/period)
        # Only the edges need an original sample. Preserve the existing
        # fallback for uncovered grains when no duration change was requested.
        if i<edge or source_length==n:
            value = x[i]
        elif i>=n-edge:
            value = x[source_length-n+i]
        elif weights[i]<=1.e-8:
            raise ValueError("gap in recorded vowel")
        else:
            value = 0
        if weights[i]>1.e-8:
            value += mix*(sums[i]/weights[i]-value)
        struct.pack_into("<h",result,2*(lead+i),round(value))
    return result


def _curve_centers(anchor,n,period,midi,curve,origin):
    """Integrate cycles across tempo-split points without resetting oscillator phase."""
    points = curve["points"]
    linear = curve["interpolation"]=="linear"
    segment = 0
    def frequency(i):
        nonlocal segment
        at = origin+max(0,i)
        while segment+1<len(points) and points[segment+1]["frame"]<=at:
            segment += 1
        left = points[segment]
        cents = left["value"]
        if linear and segment+1<len(points):
            right = points[segment+1]
            cents += (right["value"]-cents)*(at-left["frame"])/(right["frame"]-left["frame"])
        return 440*2**((midi-69+cents/100)/12)
    # Integrate from the start, placing a synthesis pulse on the first
    # strong source pulse. Extend just far enough to cover both seams.
    step = frequency(0)/48000
    first = -math.ceil(period)
    phase = first*step
    phases = [phase]
    for i in range(first,n-first):
        phase += frequency(i+.5)/48000
        phases.append(phase)
    zero = phases[anchor-first]
    crossing = zero+math.ceil(phases[0]-zero)
    for j,(a,b) in enumerate(zip(phases,phases[1:])):
        if a<=crossing<b:
            yield first+j+(crossing-a)/(b-a)
            crossing += 1


def prepare_score_note(source,voice_id,note_id,selection,registry,*,fit_vowel=False,delivery_depth=1.):
    """Prepare one fitted IPA vowel or CV as a one-shot packet, with baked pitch.
    The host selects the recorded take. No implicit stretch, fallback or second bend.
    """
    from ostf_sdk._offline_singing import _requests
    if type(fit_vowel) is not bool:
        raise ValueError("invalid vowel fit option")
    from recorded_delivery import project_delivery, apply_delivery
    dry,ranges,controls = project_delivery(source,voice_id)
    jobs = [job for job in _requests(dry) if job["voice"]["id"]==voice_id]
    if len(jobs)!=1 or jobs[0]["pcm"]["rateHz"]!=48000:
        raise ValueError("unknown or ambiguous recorded voice")
    apply_delivery(jobs[0],ranges,controls,delivery_depth=delivery_depth)
    return _score_note(jobs[0],note_id,selection,registry,fit_vowel)


def _fit_fricative(pcm,symbol,source,target):
    """Align both ends of an unvoiced fricative; blend only the middle."""
    if (symbol not in ("s","ʃ","ɕ","f","θ","x") or min(source,target)<960
            or not 2*source<=3*target or not 2*target<=3*source):
        raise ValueError("unsupported fricative or stretch outside 2/3..3/2")
    # Source-aligned head, end-aligned tail. Keep at least 5 ms at each end.
    delta = source-target
    margin = max(0,-delta)
    width = min(480,target-2*margin-480)
    if width<96:
        raise ValueError("insufficient fricative overlap")
    left = (target-width)//2
    result = bytearray(pcm[:2*left])
    for i in range(width):
        a = struct.unpack_from("<h",pcm,2*(left+i))[0]
        b = struct.unpack_from("<h",pcm,2*(left+i+delta))[0]
        t = i/(width-1)
        result.extend(struct.pack("<h",round(a+(b-a)*t*t*(3-2*t))))
    result.extend(pcm[2*(left+width+delta):])
    return result


def _score_note(job,note_id,selection,registry,fit_vowel,*,phrase=False,next_attack=None,
                fit_fricatives=False):
    from ostf_sdk._singing import _VOWELS
    notes = [n for n in job["notes"] if n["id"]==note_id]
    curves = [c for c in job["pitchCurves"] if c["targetNoteId"]==note_id]
    if len(notes)!=1 or len(curves)>1:
        raise ValueError("expected one note and at most one pitch curve")
    note = notes[0]
    curve = curves[0] if curves else dict(interpolation="step",
                                         points=[dict(frame=note["startFrame"],value=0)])
    phones = [e for e in job["phonemes"] if e["resolvedNoteId"]==note_id]
    _validate(selection)
    if (len(phones) not in (1,2) or tuple(e["symbol"] for e in phones)!=selection.ipa
            or any(e["alphabet"]!="ipa" or e.get("namespace") for e in phones)
            or phones[-1]["symbol"] not in _VOWELS
            or (len(phones)==2 and phones[0]["symbol"] in _VOWELS)):
        raise ValueError("recorded IPA mismatch")
    unit_ids = {e["unit_id"] for e in phones}
    units = [u for u in job["units"] if u["id"] in unit_ids]
    if len(units)!=1 or len(unit_ids)!=1:
        raise ValueError("ambiguous recorded lyric unit")
    variants = [v for v in units[0].get("phonetics",[]) if v["alphabet"]=="ipa"
                and tuple(v["symbols"])==selection.ipa]
    if {v.get("language") for v in variants}!={selection.language}:
        raise ValueError("missing or mismatched recorded language")
    start,end = note["startFrame"],note["endFrame"]
    origin = phones[0]["startFrame"]
    vowel = phones[-1]["startFrame"]
    # A following pickup may own the final part of this note's gate.
    # The extra source tail is used only during the short audio crossfade.
    expected_end = min(end,next_attack) if next_attack is not None else end
    if (not (vowel==start or (phrase and origin==start and vowel>start))
            or phones[-1]["endFrame"]!=expected_end or expected_end-vowel<4800
            or (len(phones)==2 and phones[0]["endFrame"]!=vowel)):
        raise ValueError("expected contiguous pickup and vowel")
    points = curve["points"]
    if points[0]["frame"]!=start or points[-1]["frame"]>end:
        raise ValueError("recorded curve outside note")
    packet,root,lead,count = prepare_recording(selection,registry)
    adjust = fit_fricatives and len(phones)==2 and vowel-origin!=lead
    if (not adjust and vowel-origin!=lead) or (not fit_vowel and end-origin!=count):
        raise ValueError("recorded timing mismatch")
    duration = end-vowel
    if (duration<4800 or end-origin>192000 or not count-lead<=2*duration
            or duration>2*(count-lead)):
        raise ValueError("recorded vowel fit outside limits")
    midi = note["midi"]
    if any(abs(midi+p["value"]/100-root)>5.01 for p in points):
        raise ValueError("recorded curve exceeds five semitones")
    pcm = packet[24:]
    measured = _estimate_root(pcm,lead,count)
    if abs(measured-root)>.2:
        raise ValueError("recorded root disagrees with measured vowel")
    period = 48000/(440*2**((measured-69)/12))
    def centers(anchor):
        return _curve_centers(anchor,duration,period,midi,curve,vowel)
    result = _overlap_add(pcm,lead,duration,period,centers)
    if adjust:
        result = _fit_fricative(result,phones[0]["symbol"],lead,vowel-origin)
    from recorded_delivery import apply_accents
    result = apply_accents(result,origin,note.get("_accents",()))
    from recorded_dynamics import apply_dynamics
    result = apply_dynamics(result,origin,note)
    return encode_voice(result,origin,end-origin),midi


def prepare_score_phrase(source,voice_id,selections,registry,*,delivery_depth=1.,fit_fricatives=False):
    '''Return one absolute OSTFPCM1 stem. Bind each note ID to a host Recording.
    Offline only. No MIDI transposition, looping or second pitch application.
    '''
    from ostf_sdk._offline_singing import _requests
    import json
    from breath_placement import separate_breaths, place_breaths
    if type(fit_fricatives) is not bool:
        raise ValueError("invalid fitFricatives flag")
    score = json.loads(source)
    voices = [v["id"] for v in score["lyrics"]["voices"]]
    if voice_id not in voices or len(voices)!=len(set(voices)):
        raise ValueError("unknown or duplicate voice ID")
    dry,spans = separate_breaths(source,score,voice_id,voices)
    from recorded_delivery import project_delivery, apply_delivery
    dry,ranges,controls = project_delivery(dry,voice_id)
    jobs = [j for j in _requests(dry) if j["voice"]["id"]==voice_id]
    if len(jobs)!=1 or jobs[0]["pcm"]["rateHz"]!=48000:
        raise ValueError("unknown or ambiguous recorded voice")
    job = jobs[0]
    apply_delivery(job,ranges,controls,delivery_depth=delivery_depth)
    notes = job["notes"]
    ids = [n["id"] for n in notes]
    if not 1<=len(ids)<=1024 or len(set(ids))!=len(ids) or set(selections)!=set(ids):
        raise ValueError("recorded phrase needs one selection per note")
    attacks = {}
    for event in job["phonemes"]:
        attacks.setdefault(event["resolvedNoteId"],event["startFrame"])
    first = attacks[ids[0]]
    length = notes[-1]["endFrame"]-first
    if not 0<length<=60*48000:
        raise ValueError("recorded phrase outside preview limits")
    # Protect assigned gates including silent material and the pickup.
    for a,b,name,_ in spans:
        for note in notes:
            if a<note["endFrame"] and b>attacks[note["id"]]:
                raise ValueError(f"breath {name} overlaps recorded note {note['id']}")
    stem = bytearray(2*length)
    previous_end = first
    for i,note_id in enumerate(ids):
        attack = attacks[note_id]
        following = attacks[ids[i+1]] if i+1<len(ids) else None
        try:
            packet,_ = _score_note(job,note_id,selections[note_id],registry,True,
                                   phrase=True,next_attack=following,fit_fricatives=fit_fricatives)
        except ValueError as error:
            raise ValueError(f"{note_id}: {error}") from error
        begin = (attack-first)*2
        end = notes[i]["endFrame"]
        incoming = bytearray(packet[24:])
        # Only mix where the previous gate actually overlaps the next pickup.
        # For abutting gates or rests, taper each exposed side independently.
        overlap = min(144,max(0,previous_end-attack))
        if overlap==1:
            raise ValueError(f"{note_id}: overlap shorter than two frames")
        if i:
            size = overlap or 144
            for j in range(size):
                old = struct.unpack_from("<h",stem,begin+2*j)[0] if overlap else 0
                new = struct.unpack_from("<h",incoming,2*j)[0]
                struct.pack_into("<h",incoming,2*j,round(old+(new-old)*j/(size-1)))
        if following is not None and following>=end:
            for j in range(144):
                at = len(incoming)-2*(j+1)
                value = struct.unpack_from("<h",incoming,at)[0]
                struct.pack_into("<h",incoming,at,round(value*j/143))
        stem[begin:begin+len(incoming)] = incoming
        previous_end = end
    if spans:
        first,stem = place_breaths(score,voice_id,spans,first,stem)
    return encode_voice(stem,first,len(stem)//2)
