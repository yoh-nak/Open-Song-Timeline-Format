"""Standalone formant engine with optional anticipatory vowel transitions."""
import argparse
import base64
import hashlib
import json
import math
import struct
import sys
import zlib

RATE = 48000
VOWELS = {"a": (770, 1230, 2650), "i": (300, 2250, 3050), "u": (330, 860, 2300),
          "e": (490, 1960, 2800), "o": (500, 940, 2490), "ɯ": (350, 1300, 2350)}
STATE = struct.Struct("<9dI")
ONSET_STATE = struct.Struct("<9dII")
GLOTTAL_STATE = struct.Struct("<9dIId")
PHRASE_STATE = struct.Struct("<9dIIdIQ")
ENTRY_STATE = struct.Struct("<9dIIdIQB")
PHRASE_END = RATE * 260 // 1000
FULL_REST = RATE // 4
ENTRY_DRY = RATE*20//1000
ENTRY_AIR = RATE*100//1000
VOWEL_DRY = RATE*50//1000
VOWEL_AIR = RATE*125//1000
AIR_STATE = struct.Struct("<9dIIdI")
CAPS = dict(protocol="offline-singing/0.2", operation="capabilities", engineId="continuous-formants/1",
            endPitchModes=["hold-last-frame/1"],
            supportedIPA=[*VOWELS, "s"], formats=[dict(rateHz=RATE, channels=1, format="s16le")],
            timing=dict(latencyFrames=0, lookaheadFrames=0, tailFrames=480),
            range=dict(mode="causal-checkpoints/1", stateFormat="formant-state-le/1"))


ANTICIPATE = dict(CAPS, engineId="anticipatory-formants/1",
                  timing=dict(CAPS["timing"], lookaheadFrames=1440),
                  range=dict(CAPS["range"], mode="bounded-lookahead/1"))


# Illustrative synthetic profiles. Each identity binds both timbre and inventory.
EXTENDED = {**VOWELS, "ɑ": (735, 1090, 2440), "y": (310, 1720, 2230), "ɛ": (600, 1820, 2660)}
# Keep the five-vowel inventory stable for hosts with explicit fallback maps.
# The optional unrounded vowel uses the same resonance scaling as its neighbours.
COMPACT_WIDE = {s: tuple(f * 1.08 for f in formants) for s, formants in EXTENDED.items()}
COMPACT_UNROUNDED = {s: COMPACT_WIDE[s] for s in "aiueoɯ"}
COMPACT = {s: COMPACT_WIDE[s] for s in "aiueo"}
PROFILES = {"extended": EXTENDED, "compact": COMPACT, "compact-unrounded": COMPACT_UNROUNDED,
            "compact-wide": COMPACT_WIDE}


def coefficients(frequencies):
    result = []
    for frequency, width in zip(frequencies, (115, 155, 200)):
        radius = math.exp(-math.pi * width / RATE)
        angle = math.tau * frequency / RATE
        result.append((2 * radius * math.cos(angle), radius**2, (1-radius)*math.sin(angle)))
    return result


def _mid_vowel_balance(source, pitch, duration):
    """Estimate harmonic energy in the parallel vowel filters once per note."""
    weight = (_ease((pitch-600.)/120.)*_ease((1600.-pitch)/160.)
              *_ease((duration-.100*RATE)/(.080*RATE)))
    if not weight:
        return 0.
    poles = coefficients(source)
    energy = 0.
    for k in range(1, 6):
        angle = math.tau*pitch*k/RATE
        z = complex(math.cos(angle), -math.sin(angle))
        response = sum(w*g/(1-a*z+b*z*z)
                       for w,(a,b,g) in zip((1.,.7,.4), poles))
        energy += abs(response/k)**2
    # Compensate only part of the predicted loss. Preserve dynamics and
    # leave headroom for vibrato and differences from the ideal source.
    target = -21. if source[1] > 1500 else -18.
    db = .42*(target-10*math.log10(max(energy, 1e-12)))
    return weight*max(-2., min(3., db))


def _breath_onset(voice_id, event_id):
    """Stable aspiration texture, ±1 dB and a 72–84% voicing crossover."""
    key = json.dumps([voice_id, event_id], ensure_ascii=False, separators=(",", ":"))
    seed, level, duration = struct.unpack("<IHH", hashlib.sha256(key.encode("utf8")).digest()[:8])
    return seed, .17*10**((2*level/65535-1)/20), .72+.12*duration/65535


def _friction_seed(voice_seed, frame):
    """Seek the independent full-period 32-bit friction generator in O(log n)."""
    # Compose affine steps by squaring. Negative pre-roll wraps to the
    # preceding part of the period, so adjacent samples also agree across zero.
    value = voice_seed ^ 0x94D049BB
    count = frame & 0xffffffff
    multiplier, increment = 22695477, 1
    while count:
        if count & 1:
            value = (multiplier*value + increment) & 0xffffffff
        increment = ((multiplier+1)*increment) & 0xffffffff
        multiplier = multiplier*multiplier & 0xffffffff
        count >>= 1
    return value


def _lip_overlap(seed, edge, frames, incoming):
    """Reconstruct either half of one band-limited jet at a vowel /ɸ/ edge."""
    ms = RATE//1000
    span = 6*ms
    depth = .10*_ease((frames-12*ms)/(6*ms))*_ease((42*ms-frames)/(12*ms))
    if not depth:
        return ()
    a,b,c = LIP_BAND
    y1 = y2 = x1 = x2 = 0.
    state = _friction_seed(seed ^ 0x314C4950, edge-span)
    jet = []
    for i in range(2*span if incoming else span):
        state = (22695477*state+1) & 0xffffffff
        x = state/2**31-1
        y1,y2 = a*y1-b*y2+c*(x-x2),y1
        x1,x2 = x,x1
        if not incoming or i >= span:
            jet.append(depth*y1*_ease(min(i,2*span-1-i)/(span-1)))
    return jet


def glottal_pulse(phase, air, softness=0.):
    """Derivative of a raised-cosine opening and a faster closure, then a closed phase."""
    # Lengthen closure while keeping the centre of the closing pulse fixed.
    # This reduces its high harmonics without moving the strongest pulse.
    opening, closing = .53 - .055*softness, .135 + .11*softness
    if phase < opening:
        angle = math.pi * phase / opening
        flow = .5 * (1 - math.cos(angle))
        pulse = math.sin(angle)
    elif phase < opening + closing:
        angle = math.pi * (phase - opening) / closing
        flow = .5 * (1 + math.cos(angle))
        pulse = -(opening / closing) * math.sin(angle)
    else:
        return 0.
    # Balance the signed areas and gate aspiration by the instantaneous airflow.
    return .30 * pulse + (.045 + .15*softness) * flow * air


# Resonance centers and attenuation of the three oral resonators.
NASALS = {"m": ((275, 1040, 2480), (.38, .59, .36)),
          "n": ((300, 1740, 2740), (.38, .39, .31)),
          "ɴ": ((285, 1190, 2310), (.32, .63, .375))}
ORAL_OPENING = RATE*34//1000
NI_OPENING = RATE*28//1000
LOW_NI_OPENING = RATE*44//1000
NASAL_FRAMES = 1152  # Up to 24 ms of closure or opening.
LEGATO_FRAMES = 2304  # 48 ms at 48 kHz


def _ni_span(hz, resonance):
    """Allow up to seven source periods without prolonging very low releases."""
    # Below the nasal low pole's second-harmonic crossing the extra
    # opening can amplify a resonance peak. Fade back to the normal span.
    weight = _ease((2*hz/resonance-.9)/.1)
    frames = min(LOW_NI_OPENING, 7*RATE/hz)
    return NI_OPENING + round(weight*max(0., frames-NI_OPENING))


def _turn_release(to_target, to_end):
    """Bound F1 recovery by the next pitch target and the vowel release."""
    frames = min(RATE*110//1000, to_target, to_end-RATE*12//1000)
    return frames, _ease((frames-RATE*8//1000)/(RATE*20//1000))


def _back_pole(tract, hz, elapsed):
    # Near F2, the second harmonic can mask the fundamental on both sides
    # of the join. Leave clearance below F0 and taper over 25 ms.
    weight = _ease((210.-abs(2*hz-tract[1]))/100.)*_ease(1-elapsed/(.025*RATE))
    return coefficients((tract[0]+weight*max(0., hz-145.-tract[0]),))[0]


def _nasal_body(departure, cents):
    # Keep the low register and small pitch fluctuations untouched.
    return (_ease(departure-65)*_ease(69-departure)
            * _ease((abs(cents)-100)/200))


def _nasal_resonance(symbol, hz, register=0., high_n=0., high_m=0., falling_n=0., focus=0., body=0., descent=0.):
    """Move only the lowest nasal resonance, retaining each place of articulation."""
    base = NASALS[symbol][0][0]
    rise = max(0., hz-base-75.)
    # Keep more separation from F0 at the top of the range so the
    # nasal does not overpower the opening vowel.
    rise_scale = 1-.28*_ease((hz-400.)/240.)
    shift = min(475., rise*rise_scale)*_ease(rise/90.)
    if symbol == "n":
        # The stronger upper resonances of n need less low-pole support.
        shift *= 1-.16*_ease((hz-600.)/180.)
        if high_n:
            # Retain some fundamental through the closure at high F0.
            strength = high_n*_ease((hz-440.)/280.)*_ease((875.-hz)/110.)
            shift += strength*max(0., min(475., hz-base-115.)-shift)
        if falling_n:
            # Narrow the separation from the fundamental on the descent.
            band = _ease((hz-390.)/90.)*_ease((690.-hz)/110.)
            shift += falling_n*band*max(0., hz-base-55.-shift)
            if focus:
                shift += focus*falling_n*band*max(0., hz-base-40.-shift)
        if descent:
            # Follow F0 above the usual low pole on a wide descent. Keep
            # clearance below F0 and withdraw before reaching the upper pole.
            weight = descent*_ease((hz-820.)/200.)*_ease((1460.-hz)/200.)
            shift += weight*max(0., hz-base-160.-shift)
        if body:
            band = _ease((hz-325.)/65.)*_ease((470.-hz)/65.)
            shift += body*band*max(0., hz-base-55.-shift)
    if register and symbol == "m":
        # Keep the low pole closer to the fundamental around A4 while
        # preserving the original bass and upper-register separation.
        shift += 30.*register*_ease((hz-330.)/85.)*_ease((570.-hz)/90.)
        if high_m:
            # The second resonance carries more of the fundamental as
            # F0 approaches it. Withdraw the extra low pole there.
            strength = high_m*_ease((hz-610.)/185.)*_ease((960.-hz)/130.)
            shift += strength*max(0., min(600., hz-base-100.)-shift)
    return base + shift


def _high_support(midi, source):
    fundamental = 440 * 2**((midi-69)/12)
    threshold = max(480., 1.6*source[0])
    # A nearby second resonance already carries the fundamental.
    separation = _ease((source[1]/fundamental-1.5)/.5)
    return fundamental, .30*separation*_ease((fundamental-threshold)/200)


def _held_pair(event, following, notes):
    stop = event["endFrame"]
    return (following["startFrame"] == stop and following["unit_id"] == event["unit_id"]
            and following["symbol"] == event["symbol"] and following["alphabet"] == "ipa"
            and event.get("namespace") is None and following.get("namespace") is None
            and notes[event["resolvedNoteId"]]["endFrame"] == stop
            and notes[following["resolvedNoteId"]]["startFrame"] == stop)


def _gate_offsets(left, right, curves):
    """At least one tuning point, with no delayed or moving curve on either note."""
    points = [(n, curves[n["id"]]["points"]) for n in (left, right) if n["id"] in curves]
    return bool(points) and all(len(p) == 1 and p[0]["frame"] == n["startFrame"] for n, p in points)


def _legato(event, following, notes, curves, carry=False, arrival=False, *, wide=False, offsets=False):
    """Anticipate the next gate only for one uninterrupted, explicitly timed vowel."""
    stop = event["endFrame"]
    if carry:
        # The host identifies both events. Never infer a long vowel just
        # because a singer's fallback happened to collapse two symbols.
        if (event["unit_id"] == following["unit_id"] or event["alphabet"] != "ipa"
                or following["alphabet"] != "ipa" or event["symbol"] != following["symbol"]
                or event.get("namespace") is not None or following.get("namespace") is not None
                or following["startFrame"] != stop or following["endFrame"]-stop < RATE//40
                or notes[event["resolvedNoteId"]]["endFrame"] != stop
                or notes[following["resolvedNoteId"]]["startFrame"] != stop
                or event["resolvedNoteId"] in curves):
            return 0, 0
        incoming = curves.get(following["resolvedNoteId"])
        # Only anticipate an explicit pitch at the gate. The incoming note
        # still evaluates its complete authored curve, including on resume.
        if incoming and not (arrival and incoming["interpolation"] == "linear"
                             and incoming["points"][0]["frame"] == stop):
            return 0, 0
    elif not _held_pair(event, following, notes):
        return 0, 0
    left, right = (notes[e["resolvedNoteId"]] for e in (event, following))
    pitches = []
    for note in (left, right):
        curve = curves.get(note["id"])
        if curve and not carry and len(curve["points"]) != 1:
            return 0, 0
        pitches.append(100 * note["midi"] + (curve["points"][0]["value"] if curve else 0))
    delta = pitches[1] - pitches[0]
    extend = wide and not carry and left["id"] not in curves and right["id"] not in curves
    if offsets and not carry and _gate_offsets(left, right, curves):
        extend = True
    span = LEGATO_FRAMES
    if extend:
        # Spread large intervals over up to 72 ms, retaining half the gate.
        span += round((SLIDE_FRAMES-LEGATO_FRAMES)*_ease((abs(delta)-600)/600))
    length = min(span, (stop - max(left["startFrame"], event["startFrame"])) // 2)
    if not 0 < abs(delta) <= (1800 if extend else 1200) or length < RATE // 100:
        return 0, 0
    return length, delta


REENTRY_HALF = RATE * 24 // 1000
SLIDE_FRAMES = RATE * 72 // 1000


def _brief_fraction(frames):
    return _ease((frames-.040*RATE)/(.045*RATE))


def _front_fraction(frames):
    return _ease((frames-.012*RATE)/(.016*RATE))


def _syllable_slide(left, right, notes, curves, vowels, *, brief=False, front=False, arrival=False,
                    portamento=False):
    """Approach the next pitch only across different contiguous vowels or a sung nasal."""
    stop = left["endFrame"]
    if (right["startFrame"] != stop or left["unit_id"] == right["unit_id"]
            or left["symbol"] == right["symbol"]
            or any(p["alphabet"] != "ipa" or p["symbol"] not in vowels
                   or p.get("namespace") is not None for p in (left, right))):
        return 0, 0
    a, b = (notes[p["resolvedNoteId"]] for p in (left, right))
    if a["endFrame"] != stop or b["startFrame"] != stop or a["id"] in curves:
        return 0, 0
    cents = 100*(b["midi"] - a["midi"])
    if b["id"] in curves:
        if not arrival:
            return 0, 0
        curve = curves[b["id"]]
        if curve["interpolation"] != "linear" or curve["points"][0]["frame"] != stop:
            return 0, 0
        cents += curve["points"][0]["value"]
    delta = cents/100
    available = min(stop-max(left["startFrame"], a["startFrame"]),
                    min(right["endFrame"], b["endFrame"])-stop)
    if not 0 < abs(delta) <= 12 or (not brief and available < RATE//10):
        return 0, 0
    # A short step takes less time than a leap. Keep most of both vowels steady.
    length = min(available//3, SLIDE_FRAMES, round(RATE*(.036+.006*abs(delta))))
    if brief:
        # Shorten the approach rather than leaving a pitch step at its end.
        # The short approach also covers plain vowel transitions where
        # the regular ramp would collapse to a few samples near 40 ms.
        regular = round(length*_brief_fraction(available))
        if front:
            # Keep a short approach as the ordinary slide takes over.
            # Increasing the gate must never shorten the pitch ramp.
            regular = max(regular, round(min(length, RATE//100)*_front_fraction(available)))
            if arrival and cents > 0 and b["id"] in curves:
                # Let a rising pickup use the final third of the shorter
                # vowel. Fade in the extra time above the 10 ms approach.
                weight = _ease((available-.030*RATE)/(.010*RATE))
                regular += round((length-regular)*weight)
        if portamento and b["id"] not in curves:
            # Keep at least two thirds steady. The ordinary approach takes
            # over continuously once it is longer than 20 ms.
            regular = max(regular, min(length, RATE//50))
        length = regular
        if length <= 0:
            return 0, 0
    return length, cents


def _consonant_weight(left, right, notes, phones, smooth, short_nasal=False, *, curved_z=False, full_tap=False):
    """Carry the departing voiced pitch only into a contiguous pre-note consonant."""
    start, end = right["startFrame"], right["endFrame"]
    # None rejects the join. Zero still permits a pitch target.
    # A short voiced tap can move between pitches without restarting the
    # glottis. Reserve the original onset rule for longer fricatives and stops.
    short_tap = smooth and right["symbol"] == "ɾ"
    minimum = RATE*(0 if short_nasal else 6 if short_tap else 20 if smooth else 36)//1000
    if full_tap and short_tap and end-start < RATE*12//1000:
        # The glide already fits in the available frames. Scaling its
        # interval as well would move the missing cents to the first frame.
        minimum = 1
    if curved_z:
        minimum = 1
    if (left["endFrame"] != start or right["alphabet"] != "ipa"
            or right["symbol"] not in phones or left["unit_id"] == right["unit_id"]
            or left.get("namespace") is not None or right.get("namespace") is not None
            or not minimum <= end-start <= RATE//4):
        return None
    a, b = (notes[p["resolvedNoteId"]] for p in (left, right))
    if a["endFrame"] != end or b["startFrame"] != end or start <= a["startFrame"]:
        return None
    if full_tap and short_tap and end-start < RATE*12//1000:
        return 1.
    if curved_z:
        # Shorten the glide with the consonant, never scale its endpoints.
        return 1. if end-start <= RATE*220//1000 else None
    if smooth:
        if short_nasal:
            # Duration scales only the excursion. Even a brief nasal must
            # arrive on the authored pitch, including its cents offset.
            return _ease((end-start-.006*RATE)/(.012*RATE))*_ease((RATE//4-end+start)/(.030*RATE))
        ramp = .006 if short_tap else .032
        return _ease((end-start-minimum)/(ramp*RATE))*_ease((RATE//4-end+start)/(.030*RATE))
    return 1.


def _rest_nasal_offset(left, right, notes, curves, vowels, nasals, *, glide=False, rise=False):
    """A small residual interval after silence, in cents at nasal onset."""
    start, end = right["startFrame"], right["endFrame"]
    gap = start-left["endFrame"]
    if (not 0 < gap < RATE*.120 or left["symbol"] not in vowels
            or right["symbol"] not in ("m", "n") or right["symbol"] not in nasals
            or left["unit_id"] == right["unit_id"]
            or any(p["alphabet"] != "ipa" or p.get("namespace") is not None
                   or p["resolvedNoteId"] in curves for p in (left, right))):
        return 0.
    a, b = (notes[p["resolvedNoteId"]] for p in (left, right))
    delta = a["midi"]-b["midi"]
    if (a["endFrame"] != left["endFrame"] or b["startFrame"] != end
            or abs(delta) > 12 or end-start > RATE//4):
        return 0.
    depth = 95*math.tanh(delta/4)
    if rise and right["symbol"] == "n" and delta < -2:
        # Reconnect the rise inside /n/ without voicing the intervening rest.
        depth += (100*delta-depth)*_ease((-delta-2)/3)*_ease(1-gap/(.020*RATE))
    if glide:
        # With almost no silence, approach the connected pitch excursion.
        # Leave the existing rest gesture unchanged beyond 20 ms.
        depth += (100*delta-depth)*_ease((delta-4)/3)*_ease(1-gap/(.020*RATE))
    return (depth*_ease((end-start-.020*RATE)/(.030*RATE))
            *_ease((.120*RATE-gap)/(.100*RATE))
            *_ease((RATE//4-end+start)/(.030*RATE)))


def _cross_note_pair(left, right, notes):
    a,b = (notes[p["resolvedNoteId"]] for p in (left,right))
    start,end = right["startFrame"],right["endFrame"]
    if (left["unit_id"] == right["unit_id"]
            or any(p["alphabet"] != "ipa" or p.get("namespace") is not None for p in (left,right))
            or left["endFrame"] != start or a["endFrame"] != b["startFrame"]
            or not a["startFrame"] < start < b["startFrame"] < end <= b["endFrame"]
            or not RATE*24//1000 <= end-start <= RATE*90//1000):
        return None
    return (a,b) if abs(a["midi"]-b["midi"]) <= 7 else None


def _cross_note_nasal(left, right, notes, curves):
    """Carry the preceding vowel pitch across a gate inside an IPA nasal."""
    pair = _cross_note_pair(left,right,notes)
    if not pair or any(n["id"] in curves for n in pair):
        return 0.
    a,b = pair
    return 100.*(a["midi"]-b["midi"])


def _cross_note_bend(left, right, notes, curves, *, gate_line=False):
    """Use only the pickup before a receiving curve. Never cover a late edit."""
    pair = _cross_note_pair(left,right,notes)
    if not pair:
        return 0.,0.
    a,b = pair
    outgoing,incoming = (curves.get(n["id"]) for n in pair)
    if (not incoming or incoming["points"][0]["frame"] != b["startFrame"]
            or incoming["points"][-1]["frame"] > b["endFrame"]
            or b["startFrame"]-right["startFrame"] < RATE*8//1000):
        return 0.,0.
    departure = 0.
    if outgoing:
        points = outgoing["points"]
        if points[0]["frame"] != a["startFrame"]:
            return 0.,0.
        if points[-1]["frame"] < right["startFrame"]:
            departure = points[-1]["value"]
        elif (gate_line and outgoing["interpolation"] == "linear" and len(points) == 2
              and points[-1]["frame"] == a["endFrame"]):
            # Sample the outgoing ramp at the vowel cut. Only the pickup
            # is free for a glide. Never cross an interior authored point.
            fraction = (right["startFrame"]-a["startFrame"])/(a["endFrame"]-a["startFrame"])
            departure = points[0]["value"] + fraction*(points[1]["value"]-points[0]["value"])
        else:
            return 0.,0.
    arrival = incoming["points"][0]["value"]
    interval = 100.*(a["midi"]-b["midi"])+departure-arrival
    return (interval,arrival) if abs(interval) <= 700 else (0.,0.)


def _consonant_offset(left, right, notes, curves, phones, smooth=False, *, wide_z=False):
    if left["resolvedNoteId"] in curves or right["resolvedNoteId"] in curves:
        return 0.
    weight = _consonant_weight(left, right, notes, phones, smooth)
    if not weight:
        return 0.
    a, b = (notes[p["resolvedNoteId"]] for p in (left, right))
    offset = 100*(a["midi"]-b["midi"])
    if wide_z and right["symbol"] == "z" and 1200 < offset <= 1800:
        # Scaling the excursion leaves the missing interval as a one-sample
        # jump at onset. Scale time instead (approach is capped at 90 ms).
        return offset if right["endFrame"]-right["startFrame"] >= RATE*.036 else 0.
    return offset*weight if abs(offset) <= 1200 else 0.


def _pre_note_bend(left, right, notes, curves, phones, short_nasal=False, *,
                   wide_nasal=False, full_short_slide=False, full_tap=False, wide_tap=False):
    """Offsets relative to the receiving note, for an enabled pre-note consonant."""
    if right["symbol"] not in phones:
        return 0., 0.
    a, b = (notes[p["resolvedNoteId"]] for p in (left, right))
    outgoing, incoming = curves.get(a["id"]), curves.get(b["id"])
    if not (short_nasal or outgoing or incoming or full_tap or wide_tap):
        return 0., 0.
    for note, curve in ((a, outgoing), (b, incoming)):
        if curve and (curve["points"][0]["frame"] != note["startFrame"]
                      or curve["points"][-1]["frame"] > note["endFrame"]):
            return 0., 0.
    cut = right["startFrame"]
    departure = 0.
    if outgoing:
        # The last sounding sample is before cut. A step at cut belongs
        # to the following interval. A linear segment reaches its limit.
        points = outgoing["points"]
        p = points[0]
        departure = p["value"]
        for q in points[1:]:
            if q["frame"] >= cut:
                if outgoing["interpolation"] == "linear":
                    departure += (q["value"]-departure)*(cut-p["frame"])/(q["frame"]-p["frame"])
                break
            p, departure = q, q["value"]
    arrival = incoming["points"][0]["value"] if incoming else 0.
    interval = 100*(a["midi"]-b["midi"]) + departure-arrival
    # A voiced nasal interpolates in cents between the two sounding pitches.
    # A small authored bend can take an octave past 1200 cents. Use the
    # full interval only where the tap reaches both endpoints at full weight.
    wide_join = (wide_tap and right["symbol"] == "ɾ" and abs(interval) <= 1800
                 and 0 < right["endFrame"]-cut <= RATE*220//1000)
    if abs(interval) > 1200 and not (short_nasal and wide_nasal) and not wide_join:
        return 0., 0.
    if right["symbol"] == "r":
        # Only interpolate complete, adjoining trills. Scaling the interval
        # here would turn the missing cents into a discontinuity at onset.
        if not RATE*48//1000 <= right["endFrame"]-cut <= RATE*220//1000:
            return 0., 0.
        if _consonant_weight(left, right, notes, phones, False) is None:
            return 0., 0.
        return interval, arrival
    weight = _consonant_weight(left, right, notes, phones, True, short_nasal,
                               curved_z=right["symbol"] == "z", full_tap=full_tap)
    if weight is None:
        return 0., 0.
    if short_nasal and full_short_slide and right["endFrame"]-cut < .018*RATE:
        # The approach already fits inside the nasal. Scaling the interval
        # as well moves the missing part to a single sample at the onset.
        weight = 1.
    return interval*weight, arrival if short_nasal else arrival*weight


def _tap_boundary(vowel, frames):
    """Match the last vowel frame to the initial tract of the tap."""
    weight = _ease((frames-.028*RATE)/(.032*RATE))
    if weight == 1:
        return vowel
    return tuple(x+weight*(y-x) for x, y in zip(TAP_TRACT, vowel))


def _slide_half(cents, wide):
    # Recover the same duration from signed checkpoint cents on either side.
    if not wide:
        return REENTRY_HALF
    return REENTRY_HALF+round(REENTRY_HALF*_ease((abs(cents)-200)/1000))


def _slide_progress(distance, half, ratio):
    # Keep the original boundary slope. At distance = half*ratio the
    # remapped progress reaches one and the easing slope becomes zero.
    t = distance/half
    return min(1., t+(1-ratio)*(t/ratio)**2)


def _can_repeat(left, right, notes, *, close_pair=False, minimum=RATE//10):
    """A selected second syllable must start on a new, contiguous note."""
    boundary = left["endFrame"]
    return (right["startFrame"] == boundary and left["unit_id"] != right["unit_id"]
            and right["alphabet"] == "ipa" and (close_pair or right["symbol"] == left["symbol"])
            and left.get("namespace") is None and right.get("namespace") is None
            and boundary - left["startFrame"] >= minimum
            and right["endFrame"] - boundary >= minimum
            and notes[left["resolvedNoteId"]]["endFrame"] == boundary
            and notes[right["resolvedNoteId"]]["startFrame"] == boundary)


def _hold_attack(left, right, notes, curves, minimum=RATE//10):
    """A light pulse on a held vowel, without resetting vibrato or pitch."""
    a, b = notes[left["resolvedNoteId"]], notes[right["resolvedNoteId"]]
    return (left["unit_id"] and left["alphabet"] == "ipa" and _held_pair(left, right, notes)
            and a["id"] != b["id"] and a["midi"] == b["midi"]
            and a["id"] not in curves and b["id"] not in curves
            and left["endFrame"]-left["startFrame"] >= minimum
            and right["endFrame"]-right["startFrame"] >= minimum)


def _hold_code(left, right, notes, curves, short):
    """Encode both sides of a pulse in the existing entry checkpoint byte."""
    if not _hold_attack(left, right, notes, curves, RATE//20 if short else RATE//10):
        return 0
    length = min(p["endFrame"]-p["startFrame"] for p in (left, right))
    if length >= RATE//10:
        return 3
    # Codes 4..243 resolve 50..100 ms at 10-frame steps. Fade out at 50 ms.
    return 4+(length-RATE//20)//10


def _hold_shape(code, even=False):
    fraction = 1. if code == 3 else (code-4)/240
    strength = _ease(fraction)
    # For a regular pulse, keep shortening both ramps as the tempo increases,
    # but reserve the depth taper for the last 12.5 ms above the 50 ms floor.
    depth = .27*_ease(4*fraction) if even else .45*strength
    return round(432*(1+strength)), round(672*(1+strength)), depth


def _ease(t):
    t = min(1., max(0., t))
    return t*t*(3-2*t)


def _damp_crossing(low, hz, weight):
    """Shorten the low pole's memory while matching its gain at the current F0."""
    a, b, c = low
    decay = math.exp(-math.pi*100*weight/RATE)
    aa, bb = a*decay, b*decay*decay
    angle = math.tau*hz/RATE
    q = complex(math.cos(angle), math.sin(angle))
    gain = abs(1-aa*q+bb*q*q)/abs(1-a*q+b*q*q)
    return aa, bb, c*gain


def _nasal_progress(t, blend, bias):
    # Quadratic shoulders join a straight middle at equal velocity.
    linear = (t*t*8 if t < .25 else 3-8*(1-t)**2 if t > .75 else 4*t-.5)/3
    return _ease(t)*(1-blend)+linear*blend+bias*(t*(1-t))**2


def _nasal_slope(offset, frames):
    """Spread wide glides while preserving integrated cycles at the vowel."""
    blend = _ease((abs(offset)-300)/200)*_ease((frames-.035*RATE)/(.02*RATE))
    if not blend:
        return 0., 0.
    # Equal cents areas do not imply equal phase. Match the sum of frequency
    # ratios on the actual sample grid, using a correction with flat ends.
    scale = -offset*math.log(2)/1200
    target = value = derivative = curvature = 0.
    for i in range(frames):
        t = i/frames
        target += math.exp(scale*_ease(t))
        ratio = math.exp(scale*_nasal_progress(t, blend, 0.))
        value += ratio
        weight = scale*(t*(1-t))**2
        derivative += ratio*weight
        curvature += ratio*weight**2
    bias = (target-value)/derivative
    return blend, bias-.5*curvature*bias**2/derivative


def _rest_e_register(midi):
    return _ease((midi-48)/4)*_ease((58-midi)/5)


def _rest_e_air(midi, depth):
    return _rest_e_register(midi)*min(1., depth)


def _rest_e_depth(midi, frames):
    # Around E3 the last breath can mask a deep dip in the periodic
    # spectrum. Start easing the closure earlier for these shorter holds.
    regular = _ease((frames-.600*RATE)/(.200*RATE))
    low = _rest_e_register(midi)
    early = _ease((frames-.500*RATE)/(.175*RATE))
    return regular+low*(1.65*early-regular)


SWELL_FRAMES = RATE * 3 // 2


# Beyond the selected horizon the level is constant. Older contributions can be
# combined, and each new contribution requires a gap longer than 20 ms.
BREATH_LIMIT = RATE*385//100
LONG_BREATH_LIMIT = 8*RATE
BREATH_POINT = struct.Struct("<Id")


def _breath_db(age, limit=BREATH_LIMIT):
    level = -2.8 + 3.6*_ease(age/(.52*RATE)) - 2.1*_ease((age-.65*RATE)/(3.2*RATE))
    if limit > BREATH_LIMIT and age > BREATH_LIMIT:
        level -= 2.*_ease((age-BREATH_LIMIT)/(limit-BREATH_LIMIT))
    return level


def _carry_breath(age, gap, prior, limit=BREATH_LIMIT):
    if not age or gap >= FULL_REST:
        return 0, ()
    if gap <= ENTRY_DRY:
        return age+gap, prior
    keep = 1-_ease((gap-ENTRY_DRY)/(FULL_REST-ENTRY_DRY))
    elapsed = age+gap
    points = [(min(elapsed, limit), keep*max(0., 1-sum(w for _, w in prior)))]
    for offset, weight in prior:
        offset = min(offset+elapsed, limit)
        if points[-1][0] == offset:
            points[-1] = (offset, points[-1][1]+keep*weight)
        else:
            points.append((offset, keep*weight))
    return 0, tuple(points)


def _swell(position, duration, joined):
    """Shared depth and shape for level and glottal closure."""
    if joined and duration > SWELL_FRAMES:
        # Bound each shoulder to 750 ms even on an arbitrarily long hold.
        progress = max(0., min(.5, min(position, duration-position)/SWELL_FRAMES))
    else:
        progress = min(1., position/duration)
    return _ease((duration-RATE/3)/(.42*RATE)), math.sin(math.pi*progress)**2


def _phrase_level(age, position, duration, vowel, ending, joined=False, end_weight=1.,
                  prior=(), limit=BREATH_LIMIT):
    """Mix continuing and fresh breath levels in dB, before syllable shaping."""
    db = _breath_db(age, limit)
    if prior:
        fresh = db
        for offset, weight in prior:
            db += weight*(_breath_db(age+offset, limit)-fresh)
    if vowel and duration >= RATE//3:
        depth, crest = _swell(position, duration, joined)
        db += 1.45 * depth * crest
    if ending:
        db -= 9 * end_weight * _ease(1 - (duration-position)/ending)
    return 10**(db/20)


def _vibrato_window(event, note, curve, voice, *, short_exit=False):
    """Derive motion from the vowel and score clocks, never from the render origin."""
    if curve is not None or event.get("namespace") is not None:
        return None
    start = max(event["startFrame"], note["startFrame"])
    end = min(event["endFrame"], note["endFrame"])
    if not short_exit and end - start < RATE * 600 // 1000:
        return None
    # Slightly different rates and initial phases keep separate voices independent.
    key = zlib.crc32(voice.encode("utf8"))
    rate = 5.1 + .4 * (key & 65535) / 65535
    phase = math.tau * zlib.crc32(event["id"].encode("utf8"), key) / 2**32
    return start + RATE * 260 // 1000, end, rate, phase


def _matching_pitch(left, right, curves, allow_plain=False):
    """Compare the left limit and right onset in absolute cents."""
    a, b = curves.get(left["id"]), curves.get(right["id"])
    if not a or not b:
        if not allow_plain or not (a or b):
            return False
    for note, curve in ((left, a), (right, b)):
        if not curve:
            continue
        points = curve["points"]
        if points[0]["frame"] != note["startFrame"] or points[-1]["frame"] > note["endFrame"]:
            return False
    # A missing curve on a held note contributes zero cents. Never add a
    # synthetic curve to the request or change the authored interpolation.
    departure = 100*left["midi"]
    if a:
        last = a["points"][-1]
        # A step exactly at note-off is outside the half-open gate.
        if a["interpolation"] == "step" and last["frame"] == left["endFrame"]:
            last = a["points"][-2]
        departure += last["value"]
    return departure == 100*right["midi"] + (b["points"][0]["value"] if b else 0)


def _held_end(events, index, notes, curves, repeats, limit, join_curves=False, plain_hold=False, *, wide_ids=()):
    event = events[index]
    end = min(event["endFrame"], notes[event["resolvedNoteId"]]["endFrame"])
    left = event
    last = index
    for i in range(index+1, len(events)):
        right = events[i]
        if end >= limit or not _held_pair(left, right, notes) or right["id"] in repeats:
            break
        prev_note, next_note = notes[left["resolvedNoteId"]], notes[right["resolvedNoteId"]]
        if prev_note["id"] in curves or next_note["id"] in curves:
            if not join_curves or not _matching_pitch(prev_note, next_note, curves, plain_hold):
                break
        elif (prev_note["midi"] != next_note["midi"]
              and not _legato(left, right, notes, curves, wide=right["id"] in wide_ids)[0]):
            break
        end = min(right["endFrame"], next_note["endFrame"])
        left, last = right, i
    return end, last


def _nucleus_depth(event, note, curve):
    """Fade in pitch motion on a vowel that leaves room for a final consonant."""
    start, stop = event["startFrame"], event["endFrame"]
    if (curve is not None or event.get("namespace") is not None
            or start < note["startFrame"] or stop >= note["endFrame"]):
        return 0.
    return _ease((stop-start-.400*RATE)/(.200*RATE))


def _held_vibrato(events, index, notes, curves, repeats, voice, saved, *, curve_exit=False, ramp=False, wide_ids=()):
    """Look through short gates only as far as the onset and fade require."""
    event = events[index]
    note = notes[event["resolvedNoteId"]]
    if note["id"] in curves or event.get("namespace") is not None:
        return None, False
    start = max(event["startFrame"], note["startFrame"])
    end = min(event["endFrame"], note["endFrame"])
    # An already active run only needs to see the final 110 ms fade.
    limit = end + RATE*110//1000
    if not saved[0]:
        limit = max(limit, start + RATE*600//1000)
    if (curve_exit or ramp) and saved[0]:
        # Reconstruct the depth from the saved onset even on short split notes.
        limit = max(limit, saved[1]+RATE*340//1000)
    end, last = _held_end(events, index, notes, curves, repeats, limit, wide_ids=wide_ids)
    short_exit = False
    if curve_exit and last+1 < len(events) and end < start+RATE*600//1000:
        left, right = events[last:last+2]
        short_exit = (right["id"] not in repeats and _held_pair(left, right, notes)
                      and _matching_pitch(notes[left["resolvedNoteId"]],
                                          notes[right["resolvedNoteId"]], curves, True))
    if saved[0]:
        motion = (saved[1], end, saved[2], saved[3])
    else:
        motion = _vibrato_window(dict(event, endFrame=end), dict(note, endFrame=end), None, voice,
                                 short_exit=short_exit or ramp)
    return motion, bool(motion and end > event["endFrame"])


def _vibrato_cents(frame, onset, end, rate, phase, *, evolving=False, delay=0., offset=0.):
    if frame <= onset+delay*RATE or frame >= end - 1:
        return 0.
    elapsed = (frame - onset) / RATE
    remaining = (end - 1 - frame) / RATE
    t = min(1., (elapsed-delay) / (.22-delay), remaining / .11)
    depth = 23 * t*t*(3 - 2*t)
    if evolving:
        # Use the held vowel clock, not note age or remaining phrase length.
        # Build depth over the first few cycles. The two slow modulations
        # avoid replaying the same excursion on each glottal pitch sweep.
        grow = _ease(elapsed/1.15)
        swell = math.sin(phase + math.tau*.71*elapsed)
        shade = math.sin(2*phase + math.tau*.39*elapsed)
        depth *= .66 + .34*grow + .11*swell + .06*shade
        phase += .18*(swell-math.sin(phase)) + .15*(shade-math.sin(2*phase))
    # Gradual rate variation, without discontinuities or per-sample random pitch.
    # Rotate only the pitch oscillator. Depth, rate variation and the stored
    # phase of a split vowel remain independent of this per-voice setting.
    return depth * math.sin(phase + math.tau*rate*elapsed + .12*math.sin(math.tau*.8*elapsed) + offset)


def _settled_release(curve, stop):
    """Ramp in the existing breath tail after 60–120 ms at zero cents."""
    if curve.get("unit") != "cents" or curve.get("interpolation") != "linear":
        return 0.
    settled = stop
    for point in reversed(curve["points"]):
        if point["value"] != 0:
            break
        settled = point["frame"]
    return _ease((stop-settled-.060*RATE)/(.060*RATE))


def _release_air(amount, air_drive, noise_sample):
    return .16*amount*air_drive*noise_sample


def _release_cents(oscillation, remaining, span, strength):
    """Retire vibrato before the end of a separate pitch descent."""
    fade = _ease((span-remaining)/(span-.090*RATE))
    fall = _ease(1-remaining/(.180*RATE))
    return oscillation*(1-strength*fade)-24.*strength*fall


def _friction_band(center, width):
    """Band-pass with a zero at DC and at Nyquist, normalized at its center."""
    angle = math.tau * center / RATE
    alpha = math.sin(angle) * width / (2 * center)
    return 2 * math.cos(angle) / (1 + alpha), (1 - alpha) / (1 + alpha), alpha / (1 + alpha)


SEMIVOWEL_FRAMES = RATE * 70 // 1000
P_RELEASE = RATE * 24 // 1000
B_RELEASE = RATE * 11 // 1000
B_TRACT = (300, 880, 2450)
K_RELEASE = RATE * 32 // 1000
T_RELEASE = RATE * 22 // 1000
D_RELEASE = RATE * 12 // 1000
D_TRACT = (340, 1650, 2700)
G_RELEASE = RATE * 17 // 1000
G_TRACT = (310, 1750, 2250)
TS_RELEASE = RATE * 76 // 1000
LIP_BAND = _friction_band(3200, 4100)
Z_TRACT = (360, 1750, 2800)
TAP_TRACT = (470, 1550, 2600)
S_BANDS = (_friction_band(5700, 2200), _friction_band(8800, 3400))
PALATAL_BANDS = (_friction_band(3350, 1600), _friction_band(5400, 2250))


def _support_air_tail(audio, end, length):
    """Lift a fading last 5 ms only inside the consonant's PCM."""
    span = RATE//200
    if length < 2*span:
        return
    start = end-span
    x = struct.unpack_from(f"<{2*span}h", audio, 2*(start-span))
    before = sum(v*v for v in x[:span])
    tail = sum(v*v for v in x[span:])
    if not tail or tail >= before:
        return
    # Cap the correction at 3 dB and taper both edges over 1 ms.
    gain = min(10**(.15), math.sqrt(before/tail), 32767/max(map(abs, x[span:])))
    if gain <= 1:
        return
    for i, sample in enumerate(x[span:]):
        weight = _ease(min(i, span-1-i)/(RATE//1000))
        struct.pack_into("<h", audio, 2*(start+i), round(sample*(1+(gain-1)*weight)))


def _brief_z_gain(midi, frames):
    """Support a high departing fundamental between /z/ resonances."""
    hz = 440 * 2 ** ((midi-69)/12)
    room = _ease((.070*RATE-frames)/(.020*RATE))
    band = _ease((hz-1.5*Z_TRACT[0])/110)*_ease((Z_TRACT[1]/2-hz)/160)
    return 2.0*band*room


def _z_entry_weight(cents, duration):
    # The same offset is available before the boundary and on resume.
    return (_ease((cents-300)/300)*_ease((1200-cents)/300)
            *_ease((duration-.060*RATE)/(.012*RATE)))


def _ease_z_release(audio, end, span):
    """Spread a concentrated vowel opening over the final voiced friction."""
    window = RATE*8//1000
    if span <= 2*window:
        return
    x = struct.unpack_from(f"<{span}h", audio, 2*(end-span))
    power = [0]
    for v in x:
        power.append(power[-1]+v*v)
    levels = [10*math.log10(max(1, power[i+window]-power[i]))
              for i in range(span-window+1)]
    rise = levels[-1]-levels[0]
    lag = (levels[0]+levels[-1])/2-levels[len(levels)//2]
    amount = _ease((rise-6.5)/2)*_ease(lag/.5)*_ease((span-2*window)/window)
    if not amount:
        return
    # Fit a gradual rise in dB, averaging over several cycles before
    # applying the correction. Leave both endpoint samples untouched.
    cuts = [0.]
    for i, level in enumerate(levels):
        target = levels[0]+rise*i/(span-window)
        cuts.append(cuts[-1]+max(-2., min(2., target-level)))
    for i, sample in enumerate(x):
        lo, hi = max(0, i-window), min(len(levels), i+1)
        edge = _ease(min(i, span-1-i)/window)
        gain = amount*edge*(cuts[hi]-cuts[lo])/(hi-lo)
        struct.pack_into("<h", audio, 2*(end-span+i), round(sample*10**(gain/20)))


def _tap_approach(audio, edge, duration, tap_frames, *, linked=False):
    """Return the cut at the boundary in hundredths of a dB."""
    ms = RATE//1000
    weight = (_ease((duration-32*ms)/(12*ms))*_ease((tap_frames-6*ms)/(6*ms))
              * _ease((44*ms-tap_frames)/((8 if linked else 16)*ms)))
    if not weight:
        return 0
    x = struct.unpack_from(f"<{32*ms}h", audio, 2*(edge-32*ms))
    body = sum(v*v for v in x[:16*ms])/(16*ms)
    ending = sum(v*v for v in x[-8*ms:])/(8*ms)
    if body < 100**2 or ending <= body:
        return 0
    excess = 10*math.log10(ending/body)-1.
    return round(100*weight*min(2.5, max(0., excess))*_ease(excess))


def _tap_cut(audio, first, length, cut, opening=False, *, hold=0):
    for i in range(length):
        at = 2*(first+i)
        value, = struct.unpack_from("<h", audio, at)
        phase = max(0, i-hold)/max(1, length-1-hold)
        envelope = _ease(1-phase if opening else phase)
        struct.pack_into("<h", audio, at, round(value*10**(-cut*envelope/2000)))


def _settle_tap_arrival(audio, edge, duration, strength, lead):
    _settle_voiced_arrival(audio, edge, duration, strength, lead, nasal=False)


def _settle_voiced_arrival(audio, edge, duration, strength, lead, *, nasal, vowel=None):
    """Measure only the vowel so a restart needs no preceding PCM."""
    ms = RATE//1000
    room = strength*_ease((duration-64*ms)/(20*ms))
    if not room:
        return
    def energy(offset, width):
        x = struct.unpack_from(f"<{width*ms}h", audio, 2*(edge+offset*ms))
        return sum(v*v for v in x)/len(x)
    attack = energy(0, 10)
    body = energy(44, 20) if nasal else energy(40, 24)
    if vowel in ("a", "o"):
        # The crest often straddles the boundary. Taper each estimate
        # to suppress incomplete pitch cycles without reading preceding PCM.
        def weighted(offset, width):
            n = width*ms
            x = struct.unpack_from(f"<{n}h", audio, 2*(edge+offset*ms))
            return sum((1-math.cos(math.tau*i/n))*v*v for i, v in enumerate(x))/n
        attack, body = weighted(0, 12), weighted(44, 20)
    if min(attack, body) < 100**2:
        return
    margin, limit, knee = (.35, 2., .35) if nasal else (.8, 2.5, .6)
    if vowel == "a":
        margin, limit, knee = .35, 1.25, .25
    elif vowel == "o":
        margin, limit, knee = .6, 1.25, .3
    excess = 10*math.log10(attack/body)-margin
    cut = room*min(limit, max(0., excess))*_ease(excess/knee)
    if not cut:
        return
    # A lip opening builds earlier than the release of a tongue tap.
    before, rise, after, fall = (24, 18, 30, 30) if nasal else (10, 7, 36, 32)
    for i in range(-lead, after*ms):
        pos = 2*(edge+i)
        value, = struct.unpack_from("<h", audio, pos)
        weight = _ease((i+before*ms)/(rise*ms))*_ease((after*ms-1-i)/(fall*ms))
        struct.pack_into("<h", audio, pos, round(value*10**(-cut*weight/20)))


def _tap_opening(audio, edge, duration, tap_frames, *, short=False):
    """Ease a shared release crest. Derive gain from the resumable vowel alone."""
    ms = RATE//1000
    # On a short gate the final fade can dominate a fixed 20–50 ms
    # reference. Crossfade powers, keeping the same maximum lookahead.
    blend = _ease((duration-65*ms)/(35*ms)) if short else 1.
    weight = (_ease((duration-38*ms)/(14*ms)) if short else _ease((duration-50*ms)/(20*ms)))
    weight *= _ease((tap_frames-28*ms)/(14*ms)) if short else _ease((tap_frames-34*ms)/(10*ms))
    if not weight:
        return
    span = (50 if blend else 30)*ms
    x = struct.unpack_from(f"<{span}h", audio, 2*edge)
    attack = sum(v*v for v in x[:6*ms])/(6*ms)
    body = blend*sum(v*v for v in x[20*ms:])/(30*ms)
    if blend < 1.:
        body += (1.-blend)*sum(v*v for v in x[20*ms:30*ms])/(10*ms)
    if body < 100**2 or attack <= body:
        return
    cut = weight*min(2.5, 10*math.log10(attack/body)-.8)
    if cut <= 0:
        return
    # On resume the host already owns all samples before the vowel.
    for i in range(max(-9*ms,-edge),20*ms):
        envelope = _ease((i+9*ms)/(8*ms))*_ease((20*ms-i)/(17*ms))
        at = 2*(edge+i)
        value, = struct.unpack_from("<h", audio, at)
        struct.pack_into("<h", audio, at, round(value*10**(-cut*envelope/20)))


def _settle_tap_fall(audio, edge, duration, strength, *, decay=False):
    """Trim only a measured onset excess on a sustained vowel after a fall."""
    ms = RATE//1000
    if duration <= 90*ms or not strength:
        return
    def power(offset, width):
        values = struct.unpack_from(f"<{width*ms}h", audio, 2*(edge+offset*ms))
        return sum(x*x for x in values)/len(values)
    body = power(50, 40)
    onset = power(0, 20)
    if body < 100**2 or onset <= body:
        return
    excess = 10*math.log10(onset/body)-.2
    if excess <= 0:
        return
    amount = strength*_ease((duration-90*ms)/(30*ms))
    depth = min(1.2, excess)*amount
    blend = 0.
    if decay:
        # A fast release can already be near the sustained level at 20 ms.
        # Crossfade in dB so the slower envelope cannot carve a second dip.
        peak = 10*math.log10(max(1.,power(0,10))/body)
        middle = 10*math.log10(max(1.,power(20,20))/body)
        blend = _ease((peak-middle-.8)/.6)*_ease((peak-.8)/.6)
        # The fast envelope averages about 0.62 over the first 20 ms.
        fast = min(2.4,excess/.62)*amount
    for i in range(64*ms):
        at = 2*(edge+i)
        value, = struct.unpack_from("<h", audio, at)
        weight = _ease(i/(4*ms))*_ease((64*ms-1-i)/(48*ms))
        cut = depth*weight
        if blend:
            envelope = _ease(i/(2*ms))*math.exp(-max(0,i-4*ms)/(13*ms))
            envelope *= _ease((64*ms-1-i)/(12*ms))
            cut += blend*(fast*envelope-cut)
        struct.pack_into("<h", audio, at, round(value*10**(-cut/20)))


def _ease_tap_release(audio, edge, duration, tap_frames, *, isolated=False):
    """Tame a voiced release only when it exceeds both vowel onset and body."""
    ms = RATE//1000
    weight = _ease((duration-50*ms)/(20*ms))
    if isolated:
        weight *= _ease((tap_frames-22*ms)/(8*ms))*_ease((150*ms-tap_frames)/(30*ms))
    else:
        weight *= _ease((tap_frames-34*ms)/(10*ms))
    if not weight:
        return

    def power(offset, length):
        x = struct.unpack_from(f"<{length*ms}h", audio, 2*(edge+offset*ms))
        return sum(v*v for v in x)/len(x)

    release = power(-6, 6)
    reference = max(power(0, 12), power(20, 30))
    if reference < 100**2:
        return
    if isolated and tap_frames > 40*ms:
        # Before a fresh tongue contact there is no preceding vowel to
        # sustain. Ease down only a loud voiced lead-in, preserving closure.
        lead = tap_frames-28*ms
        start = edge-tap_frames
        values = struct.unpack_from(f"<{lead}h", audio, 2*start)
        level = sum(x*x for x in values)/lead
        excess = 10*math.log10(max(1., level)/reference)+6.
        depth = weight*_ease((lead-12*ms)/(24*ms))*min(9., max(0., excess))
        if depth:
            for i in range(lead+6*ms):
                at = 2*(start+i)
                value, = struct.unpack_from("<h", audio, at)
                gain = depth*(1-.4*_ease(i/lead))*_ease((lead+6*ms-1-i)/(6*ms))
                struct.pack_into("<h", audio, at, round(value*10**(-gain/20)))
    if release <= reference:
        return
    excess = 10*math.log10(release/reference)-.55
    if excess <= 0:
        return
    cut = weight*min(2.5, excess)*_ease(excess/.6)
    for i in range(10*ms):
        at = 2*(edge-10*ms+i)
        value, = struct.unpack_from("<h", audio, at)
        envelope = _ease(min(i/(4*ms), (10*ms-1-i)/(2*ms)))
        struct.pack_into("<h", audio, at, round(value*10**(-cut*envelope/20)))


def _linked_i_reference(audio, edge, duration):
    """Encode the previous vowel's RMS in 0.1 dB steps, or keep marker 3."""
    ms = RATE//1000
    if duration<60*ms:
        return 3
    x = struct.unpack_from(f"<{40*ms}h",audio,2*(edge-60*ms))
    power = sum(v*v for v in x)/(len(x)*32768**2)
    if power<.001:
        return 3
    return min(255,4+round(10*(30+10*math.log10(power))))


def _step_vowel_entry(audio, start, duration, weight):
    """Ease only the post-attack swell. Leave the first 10 ms and release intact."""
    ms = RATE//1000
    if duration <= 100*ms or duration >= 260*ms:
        return
    span = min(duration-10*ms, 98*ms)
    x = struct.unpack_from(f"<{span}h",audio,2*start)
    def power(a,b):
        return sum(v*v for v in x[a*ms:b*ms])/((b-a)*ms)
    early, body = power(10,25), power(50,90)
    if min(early,body) < .001*32768**2:
        return
    # A naturally soft attack already sits below the sustained vowel.
    depth = 1.85*_ease((10*math.log10(early/body)+1.5)/1.5)*weight/255
    depth *= _ease((duration-100*ms)/(25*ms))*_ease((260*ms-duration)/(60*ms))
    if not depth:
        return
    for k in range(10*ms,span):
        shape = _ease((k-10*ms)/(5*ms))*_ease((span-1-k)/(span-20*ms))
        struct.pack_into("<h",audio,2*(start+k),round(x[k]*10**(-depth*shape/20)))


def _gap_i_reference(audio, origin, left, right, notes, curves, gap, *, steps=False, falls=False):
    """Keep the previous vowel level, never pitch or phase, across a brief rest."""
    ms = RATE//1000
    a, b = notes[left["resolvedNoteId"]], notes[right["resolvedNoteId"]]
    length = left["endFrame"]-left["startFrame"]
    rise = b["midi"]-a["midi"]
    step = steps and rise == 2
    pair = left["symbol"], right["symbol"]
    falling = (falls and rise == -2 and pair[0] != pair[1]
               and all(v in ("a","e","i","o","u","ɯ") for v in pair))
    if (gap >= 30*ms or length <= 50*ms
            or (not falling and ((rise <= 3 and not step) or pair != ("ɯ", "i")))
            or left["unit_id"] == right["unit_id"]
            or any(e["alphabet"] != "ipa" or e.get("namespace") is not None for e in (left,right))
            or b["id"] in curves
            or left["endFrame"] != a["endFrame"] or right["startFrame"] != b["startFrame"]):
        return 0, 0
    # A bend may already be flat at the cut, with a redundant zero point later.
    if a["id"] in curves:
        points = curves[a["id"]]["points"]
        settled = [p for p in points if p["frame"] <= left["endFrame"]]
        if not settled or settled[-1]["value"] != 0 or any(
                p["value"] != 0 for p in points[len(settled):]):
            return 0, 0
    # Stay clear of the release even when the rest shortens the first vowel.
    offset = left["startFrame"]-origin+10*ms
    x = struct.unpack_from(f"<{35*ms}h", audio, 2*offset)
    power = sum(v*v for v in x)/(len(x)*32768**2)
    amount = 1. if step else _ease((rise-3)/4)
    if falling:
        # The restarted source is less prominent after open/front vowels.
        # At high pitches the restart can already be softer than the join.
        amount = (.85 if pair[0] in ("ɯ","u") else .25)*_ease((69-b["midi"])/4)
    strength = _ease((30*ms-gap)/(20*ms))*_ease((length-50*ms)/(20*ms))*amount
    weight = round(255*strength)
    if power < .001 or not weight:
        return 0, 0
    if falling:
        return 2, weight
    # Code 1 in nasal-core/6 selects a local envelope, not a stored RMS.
    if step:
        return 1, weight
    return min(255,4+round(10*(30+10*math.log10(power)))), weight


def _balance_linked_i(audio, start, duration, code, *, rest_weight=None):
    """Ease a sustained loss without lifting a rest, breath or final closure."""
    ms = RATE//1000
    if code<4 or duration<=90*ms or duration>=260*ms:
        return
    span = duration-10*ms
    x = struct.unpack_from(f"<{span}h",audio,2*start)
    body = x[15*ms:75*ms]
    power = sum(v*v for v in body)/(len(body)*32768**2)
    if power<.001:
        return
    deficit = (code-4)/10-30-10*math.log10(power)
    if rest_weight is None:
        lift = min(3.5,max(0.,deficit-2.5))
    else:
        # The restarted glottal source can be louder or softer than a join.
        lift = max(-1.25,min(1.25,deficit-2.0))*rest_weight/255
    lift *= _ease((duration-90*ms)/(20*ms))
    lift *= _ease((260*ms-duration)/(60*ms))
    if not lift:
        return
    weights = [lift*_ease(i/(15*ms))*_ease((span-1-i)/(25*ms)) for i in range(span)]
    _limit_entry_gain(x,weights,ceiling_pcm=24000)
    for i,(v,w) in enumerate(zip(x,weights)):
        struct.pack_into("<h",audio,2*(start+i),round(v*10**(w/20)))


def _lift_linked_i(audio, start, length):
    """Support a weak /i/ entry without altering its pitch or next gate."""
    ms = RATE//1000
    if length <= 70*ms:
        return
    # Leave room for consonant closure. The late reference must not
    # include the release, even for a vowel shorter than 100 ms.
    span = min(90*ms, length-15*ms)
    body_end = min(85*ms, length-20*ms)
    x = struct.unpack_from(f"<{span}h", audio, start*2)
    early = sum(v*v for v in x[10*ms:30*ms])
    body = sum(v*v for v in x[body_end-20*ms:body_end])
    if early < 20*ms*100**2 or body <= early:
        return
    deficit = 10*math.log10(body/early)-.75
    if deficit <= 0:
        return
    limit = 20*math.log10(32000/max(map(abs, x)))
    gain = min(3.5, deficit, limit)*_ease(deficit)*_ease((length-70*ms)/(40*ms))
    if gain <= 0:
        return
    for i, value in enumerate(x):
        weight = _ease(i/(10*ms))*_ease((span-1-i)/(span-15*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(value*10**(gain*weight/20)))


def _bridge_tap(audio, start, length, body, support, *, brief=False):
    """Check the approach against the preceding vowel, even after a resume."""
    ms = RATE//1000
    # A short approach may have fewer than eight milliseconds of open
    # cycles. Stay inside this phone even when restarting at its boundary.
    rise = _ease((length-4*ms)/(6*ms)) if brief else _ease((length-8*ms)/(8*ms))
    weight = rise*_ease((60*ms-length)/(20*ms))
    if not (0 < support <= 1 and math.isfinite(body) and body >= 100**2 and weight):
        return
    width = min(length,8*ms)
    x = struct.unpack_from(f"<{length+6*ms}h", audio, 2*start)
    # The last open cycles may already be loud at the tap's first frame.
    power = sum(v*v for v in x[length-width:length])/width
    excess = 10*math.log10(max(1., power)/body)-1.5
    if excess <= 0:
        return
    cut = support*weight*min(3., excess)*_ease(excess)
    ramp = min(length, 12*ms)
    if brief:
        # Reach the measured attenuation before contact. Rejoin the
        # original ramp continuously by 16 ms of open voicing.
        ramp *= .45+.55*_ease((length-10*ms)/(6*ms))
    for i, value in enumerate(x):
        shape = _ease(min(i/ramp, (len(x)-1-i)/(6*ms)))
        struct.pack_into("<h", audio, 2*(start+i), round(value*10**(-cut*shape/20)))


def _recover_brief_vowel(audio, start, length, reference_power):
    """Fit a smooth bounded gain to the missing energy without editing the release."""
    samples = struct.unpack_from(f"<{length}h", audio, 2*start)
    energy = sum(x*x for x in samples)
    if energy >= reference_power or not energy:
        return
    # Leave both ends unchanged. Solve sum(x*(1+gain*w))² for gain.
    margin = RATE//1000
    width = length-2*margin
    weights = [math.sin(math.pi*i/(width-1))**2 for i in range(width)]
    body = samples[margin:length-margin]
    linear = sum(w*x*x for x,w in zip(body,weights))
    square = sum((w*x)**2 for x,w in zip(body,weights))
    peak = max(map(abs,body))
    if not linear or peak>=30000:
        return
    missing = reference_power-energy
    lift = missing/(linear+math.sqrt(linear*linear+square*missing))
    amount = _ease((length-.003*RATE)/(.002*RATE))*_ease((.012*RATE-length)/(.004*RATE))
    lift = amount*min(lift, .55, 30000/peak-1)
    for i,(x,w) in enumerate(zip(body,weights)):
        struct.pack_into("<h",audio,2*(start+margin+i),round(x*(1+lift*w)))


def _support_short_join_body(audio, start, length, ahead):
    """Recover short vowel body within the declared lookahead, leaving both edges intact."""
    ms = RATE//1000
    weight = _ease((length-8*ms)/(10*ms))*_ease((58*ms-length)/(26*ms))
    if not weight:
        return
    lo = max(ms, length-ahead)
    hi = length-min(4*ms, length//5)
    if hi <= lo:
        return
    ramp = max(1, min(5*ms, (hi-lo)//4))
    body = struct.unpack_from(f"<{hi-lo}h", audio, 2*(start+lo))
    peak = max(map(abs,body))
    if not peak or peak >= 30000:
        return
    lift = min(.30*weight, 30000/peak-1)
    for i,value in enumerate(body):
        window = _ease(min(i,len(body)-1-i)/ramp)
        struct.pack_into("<h",audio,2*(start+lo+i),round(value*(1+lift*window)))


def _balance_trill(audio, start, frames):
    """Limit excess energy at either of two closures without lifting the opening."""
    half = RATE*3//1000
    def power(center):
        window = struct.unpack_from(f"<{2*half}h", audio, 2*(start+center-half))
        return sum(x*x for x in window)

    opening = power(frames//2)
    if not opening:
        return
    ramp = min(RATE*5//1000, frames//8)
    for center in (frames//4, 3*frames//4):
        energy = power(center)
        if energy <= .44**2 * opening:
            continue
        depth = min(.36, 1-.44*math.sqrt(opening/energy))
        for i in range(-half-ramp, half+ramp):
            offset = 2*(start+center+i)
            value, = struct.unpack_from("<h", audio, offset)
            gain = 1-depth*_ease((half+ramp-abs(i+.5))/ramp)
            struct.pack_into("<h", audio, offset, round(value*gain))


def _ease_tap_rise(audio, start, length):
    """Limit resonance buildup while the tongue approaches a voiced tap."""
    window = RATE*8//1000
    if length <= window:
        return
    # Use only the lead-in, so neither a silent contact nor the following
    # vowel can drive the gain. Limit memory even on a long authored gate.
    size = min(length, RATE*32//1000)
    start += length-size
    x = struct.unpack_from(f"<{size}h", audio, start*2)
    energy = [0]
    for v in x:
        energy.append(energy[-1]+v*v)
    reference = energy[window]
    if not reference:
        return
    amount = _ease((size-window)/window)
    cuts = [0.]
    for i in range(size):
        left = min(size-window, max(0, i-window//2))
        power = energy[left+window]-energy[left]
        excess = max(0., 10*math.log10(max(1, power)/reference)-1.5)
        cuts.append(cuts[-1]+min(4., .85*excess)*_ease(excess))
    # Smooth the correction across glottal cycles before tapering both edges.
    radius = window//4
    for i in range(size):
        lo, hi = max(0, i-radius), min(size, i+radius)
        cut = (cuts[hi]-cuts[lo])/(hi-lo)
        if cut:
            weight = amount*_ease(min(i, size-1-i)/(window*.65))
            struct.pack_into("<h", audio, (start+i)*2, round(x[i]*10**(-weight*cut/20)))


def _mix_voiced_burst(audio, start, frames):
    """Match the first 4 ms by scaling only the new noise, never the voice."""
    # Solve ||voice + gain*noise||² = ||voice + original||² before
    # saturation. Include the cross term for low bursts near a harmonic.
    energy = cross = delta = 0.
    for voice, noise, original, _ in frames[:RATE//250]:
        energy += noise*noise
        cross += voice*noise
        delta += original*(2*voice+original)
    gain = (math.sqrt(max(0., cross*cross+energy*delta))-cross)/energy if energy > 1e-12 else 1.
    gain = max(.3, min(1.6, gain))
    for i, (voice, noise, _, fade) in enumerate(frames):
        value = round(24000*math.tanh(voice+gain*noise)*fade)
        struct.pack_into("<h", audio, 2*(start+i), value)


def _match_stop_power(audio, start, reference):
    """Ease local level differences without carrying new state into the vowel."""
    length = len(reference)
    if length < 96:
        return
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    # Match energy over 5 ms, then smooth the gain over 2 ms.
    dry, wet = [0.], [0.]
    for a, b in zip(reference, x):
        dry.append(dry[-1]+a*a)
        wet.append(wet[-1]+b*b)
    gains = [0.]
    for i in range(length):
        lo, hi = max(0, i-120), min(length, i+120)
        ratio = (1+dry[hi]-dry[lo])/(1+wet[hi]-wet[lo])
        gains.append(gains[-1]+max(-5., min(5., 10*math.log10(ratio))))
    ceiling = 32767/max(1, max(map(abs, x)))
    for i, value in enumerate(x):
        lo, hi = max(0, i-48), min(length, i+48)
        weight = _ease(min(i/24., (length-1-i)/48., (length-96)/96.))
        gain = min(ceiling, 10**(weight*(gains[hi]-gains[lo])/(20*(hi-lo))))
        struct.pack_into("<h", audio, 2*(start+i), round(value*gain))


def _balance_t_burst(audio, end, length):
    """Redistribute an oversized /t/ attack within its 22 ms release."""
    ms = RATE//1000
    strength = _ease((length-20*ms)/(2*ms))
    if not strength:
        return
    start = end-length
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    attack = sum(v*v for v in x[:2*ms])/(2*ms)
    air = sum(v*v for v in x[5*ms:16*ms])/(11*ms)
    if air < 100**2 or attack <= air:
        return
    excess = 10*math.log10(attack/air)-7.5
    if excess <= 0:
        return
    depth = strength*min(2., .65*excess)*_ease(excess/1.5)
    _spread_burst(audio, start, x, depth, 4*ms, length-2*ms, 10**.15)


def _balance_k_burst(audio, end, length):
    """Keep the initial velar release distinct from the following air."""
    ms = RATE//1000
    strength = _ease((length-20*ms)/(8*ms))
    if not strength:
        return
    start = end-length
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    attack = sum(v*v for v in x[:3*ms])/(3*ms)
    air = sum(v*v for v in x[6*ms:18*ms])/(12*ms)
    if air < 100**2 or attack <= air:
        return
    excess = 10*math.log10(attack/air)-8.
    if excess > 0:
        depth = strength*min(2., .55*excess)*_ease(excess/1.5)
        _spread_burst(audio, start, x, depth, 5*ms, length-5*ms, 10**.25)


def _spread_burst(audio, start, x, depth, split, stop, limit):
    """Return removed burst energy to the air within the available peak headroom."""
    ms = RATE//1000
    lost = 0.
    for i in range(split):
        weight = _ease(min(i/(ms*.25), (split-1-i)/(2*ms)))
        value = round(x[i]*10**(-depth*weight/20))
        lost += x[i]**2-value**2
        struct.pack_into("<h", audio, 2*(start+i), value)
    weights = [_ease(min(i-split, stop-1-i)/(3*ms)) for i in range(split, stop)]
    body = x[split:stop]
    power = sum(w*v*v for w, v in zip(weights, body))
    if not power:
        return
    boost = min(limit, 1+lost/power, (32767/max(map(abs, body)))**2)
    if boost > 1:
        for i, (w, v) in enumerate(zip(weights, body), split):
            struct.pack_into("<h", audio, 2*(start+i), round(v*math.sqrt(1+w*(boost-1))))


def _bridge_release(audio, end, length):
    """Fill a dip after the burst, leaving its first 5 ms and both gates intact."""
    span = RATE//200
    if length <= 3*span:
        return
    start = end-length
    x = struct.unpack_from(f"<{length}h", audio, 2*start)

    def power(i):
        return sum(v*v for v in x[i:i+span])/span

    # Use the quieter endpoint as the ceiling. Do not turn a quiet release
    # into a second burst or increase the level of the following vowel.
    floor = min(power(0), power(length-span))
    peak = max(map(abs, x))
    if not peak or not floor:
        return
    ceiling = min(3., 20*math.log10(32767/peak))
    if ceiling <= 0:
        return
    # A centered 5 ms energy estimate follows the local dip. Smooth the
    # correction over 2 ms so individual noise samples cannot modulate it.
    half = span//2
    sums = [0]
    for v in x:
        sums.append(sums[-1]+v*v)
    gains = [0.]
    for i in range(length):
        if span <= i < length-span:
            local = (sums[i+half]-sums[i-half])/span
            gain = min(ceiling, max(0., 10*math.log10((floor+1)/(local+1))))
        else:
            gain = 0.
        gains.append(gains[-1]+gain)
    radius = RATE//1000
    amount = _ease((length-3*span)/span)
    for i in range(span, length-span):
        weight = _ease(min(i-span, length-span-1-i)/(span*.6))
        boost = (gains[i+radius]-gains[i-radius])/(2*radius)
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(amount*boost*weight/20)))


# Nominal noise levels after tract filtering, before phrase dynamics.
# Keep the diffuse and lip jets quieter than the aspirated onset.
JET_RMS = {"h": .110, "ç": .100, "ɸ": .086}


def _balance_jet(audio, start, length, power, reference):
    """Apply a bounded correction within a fresh consonant, never to its vowel."""
    if not power or not reference:
        return
    strength = _ease((length-RATE*.030)/(RATE*.025))
    db = strength*max(-2., min(2., 10*math.log10(reference/power)))
    if abs(db) < .01:
        return
    # Ease out in the final 18 ms, and limit the correction to the attack.
    count = min(length, RATE//10)
    x = struct.unpack_from(f"<{count}h", audio, 2*start)
    peak = max(map(abs, x))
    if not peak:
        return
    db = min(db, 20*math.log10(32767/peak))
    for i, v in enumerate(x):
        weight = _ease(min(i, count-1-i)/(RATE*.005)) * _ease((count-1-i)/(RATE*.018))
        struct.pack_into("<h", audio, 2*(start+i), round(v*10**(db*weight/20)))


def _smooth_s_body(audio, start, duration):
    """Moderate brief friction peaks while retaining slower changes of breath."""
    ms = RATE//1000
    amount = _ease((duration-20*ms)/(12*ms))
    if not amount:
        return
    # Keep the initial articulation and the entire release out of both meters.
    left, right = 8*ms, duration-6*ms
    offset = 2*(start+left)
    count = right-left
    # All meter edges except the final partial block lie on a half-ms grid.
    block = ms//2
    energy = [0]
    for i in range(0, count, block):
        values = struct.unpack_from(f"<{min(block, count-i)}h", audio, offset+2*i)
        energy.append(energy[-1]+sum(v*v for v in values))

    def power(center, radius):
        a, b = max(0, center-radius), min(count, center+radius)
        return (energy[(b+block-1)//block]-energy[a//block])/(b-a)

    gains = []
    for center in range(0, count+ms, ms):
        slow, fast = power(center, 10*ms), power(center, 5*ms//2)
        delta = 10*math.log10((slow+100**2)/(fast+100**2))
        gains.append(1.5*math.tanh(.65*delta/1.5))
    # The s path writes at most 24000 before the bounded 1.5 dB lift.
    for i in range(count):
        value, = struct.unpack_from("<h", audio, offset+2*i)
        k, r = divmod(i, ms)
        gain = gains[k]+(gains[k+1]-gains[k])*_ease(r/ms)
        edge = _ease(min(i, count-1-i)/(4*ms))
        y = round(value*10**(amount*edge*gain/20))
        struct.pack_into("<h", audio, offset+2*i, y)


def _air_curve_weight(curve, start, stop):
    """Limit level correction to small linear bends within the vowel."""
    if curve["interpolation"] != "linear":
        return 0.
    points = curve["points"]
    if (not points or points[0]["frame"] != start or points[-1]["frame"] > stop
            or points[0]["value"] != 0 or points[-1]["value"] != 0):
        return 0.
    values = [p["value"] for p in points]
    return _ease((60-(max(values)-min(values)))/25.)


def _settle_voicing(audio, start, steady, air_weight):
    """Ease the first voiced crest without changing the breath or sustain."""
    ms = RATE//1000
    strength = air_weight*_ease((steady-105*ms)/(20*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{105*ms}h", audio, 2*start)
    # The 42 ms aspiration crosses into voicing at about 30–35 ms.
    early = sum(v*v for v in x[26*ms:48*ms])/(22*ms)
    body = sum(v*v for v in x[70*ms:])/(35*ms)
    if body < 100**2 or early <= body:
        return
    excess = 10*math.log10(early/body)-.4
    if excess <= 0:
        return
    depth = strength*min(1.5, excess)*_ease(excess/.3)
    for i in range(14*ms, 70*ms):
        weight = _ease(min((i-14*ms)/(14*ms), (70*ms-1-i)/(28*ms)))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*weight/20)))


def _settle_short_air(audio, start, duration, steady, bend_weight=1.):
    """Ease a second peak after the initial jet, before the next closure."""
    ms = RATE//1000
    weight = bend_weight*_ease((steady-105*ms)/(25*ms))*_ease((320*ms-duration)/(60*ms))
    if not weight:
        return
    x = struct.unpack_from(f"<{105*ms}h", audio, 2*start)
    early = sum(v*v for v in x[15*ms:40*ms])/(25*ms)
    body = sum(v*v for v in x[70*ms:])/(35*ms)
    if body < 100**2 or early <= body:
        return
    depth = weight*min(2., 10*math.log10(early/body)-.7)
    if depth <= 0:
        return
    for i in range(12*ms, 70*ms):
        gain = _ease((i-12*ms)/(9*ms))*_ease((70*ms-1-i)/(34*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*gain/20)))


def _sustain_curve_weight(curve, start, window_ms=160, *, allow_offset=False):
    """Limit curve motion to the leveler's reference window."""
    points = curve["points"]
    if (curve["interpolation"] != "linear" or not points
            or points[0]["frame"] != start or (not allow_offset and points[0]["value"] != 0)):
        return 0.
    # Preserve large pitch gestures. Fade the gain correction, never the bend.
    entry = _ease((60.-abs(points[0]["value"]))/30.)
    end = start+RATE*window_ms//1000
    up = down = fastest = 0.
    for left, right in zip(points, points[1:]):
        if left["frame"] >= end:
            break
        length = right["frame"]-left["frame"]
        delta = right["value"]-left["value"]
        if length <= 0:
            return 0.
        # A turn near the window edge should contribute only the motion
        # inside the reference, independent of how a line is subdivided.
        used = min(end, right["frame"])-left["frame"]
        travel = delta*used/length
        up += max(0., travel)
        down += max(0., -travel)
        # Limit the influence of a new steep segment in the last 10 ms.
        edge = _ease((end-left["frame"])/(RATE*.010))
        fastest = max(fastest, RATE*abs(delta)/length*edge)
    # Fade over 15 cents of opposing motion, keeping the speed limit.
    return entry*_ease((800-fastest)/400)*_ease(1.-min(up, down)/15.)


def _support_s_i(audio, start, duration):
    """Lift a weak voiced /i/ after /s/ without raising the preceding hiss."""
    ms = RATE//1000
    room = _ease((duration-56*ms)/(20*ms))
    if not room:
        return
    # A following consonant can already be closing a short /i/ at 60 ms.
    # Blend bounded gains so a loud reference cannot dominate a quiet one.
    blend = _ease((duration-80*ms)/(20*ms))
    release = _ease((duration-100*ms)/(40*ms))
    span = (80 if blend else 48)*ms
    x = struct.unpack_from(f"<{span}h", audio, 2*start)
    early = sum(v*v for v in x[8*ms:20*ms])/(12*ms)
    if early <= 100**2:
        return

    def correction(samples):
        body = sum(v*v for v in samples)/len(samples)
        if body <= early:
            return 0.
        return min(2.5, .7*max(0., 10*math.log10(body/early)-2.))

    requested = (1.-blend)*correction(x[32*ms:48*ms])
    if blend:
        requested += blend*correction(x[48*ms:])
    # Keep the original attack contour. Use one headroom limit for the
    # whole gain envelope instead of clipping individual waveform peaks.
    room *= _ease((10*math.log10(early/32768**2)+36)/10)
    peak = max(map(abs,x[4*ms:44*ms]))
    boost = min(requested, 20*math.log10(32767/peak))
    if boost <= 0:
        return
    # Only extend the envelope once the early reference is out of use.
    end = 32*ms+round(12*ms*release)
    for i in range(4*ms,end):
        shape = _ease((i-4*ms)/(8*ms))*_ease((end-1-i)/(end-18*ms))
        struct.pack_into("<h",audio,2*(start+i),round(x[i]*10**(boost*room*shape/20)))


def _flat_s_weight(curve, start, duration):
    """Fade the plain onset treatment out over the first ten cents of motion."""
    if not curve or curve["interpolation"] != "linear":
        return 0.
    points = curve["points"]
    if not points or points[0]["frame"] != start:
        return 0.
    end = start + min(duration, RATE*80//1000)
    peak = abs(points[0]["value"])
    for left, right in zip(points, points[1:]):
        if left["frame"] >= end:
            break
        span = right["frame"]-left["frame"]
        if span <= 0:
            return 0.
        part = min(1., (end-left["frame"])/span)
        peak = max(peak, abs(left["value"]+part*(right["value"]-left["value"])))
    return _ease(1.-peak/10.)


def _flat_s_i_mix(audio, start, duration, midi, friction, phase, strength, flat):
    """Crossfade only the onset gains on the same pitched waveform."""
    count = min(duration, RATE*80//1000)
    plain = audio[2*start:2*(start+count)]
    _spread_s_i_attack(plain, 0, duration, friction)
    _ease_s_i_crest(plain, 0, duration, midi)
    if flat == 1.:
        audio[2*start:2*(start+count)] = plain
        return
    if phase is not None:
        windows = _s_i_bend_windows(phase)
        if windows:
            _ease_s_i_crest(audio, start, duration, midi, windows=windows, strength=strength)
    for i, (sample,) in enumerate(struct.iter_unpack("<h", plain)):
        pos = 2*(start+i)
        current, = struct.unpack_from("<h", audio, pos)
        if current != sample:
            struct.pack_into("<h", audio, pos, round(current+flat*(sample-current)))


def _s_i_bend_windows(phase):
    """Return sample counts for two onset cycles and whole body cycles."""
    from bisect import bisect_left
    ms = RATE // 1000
    if len(phase) != 80*ms+1:
        return None
    def width(offset, cycles):
        target = phase[offset]+cycles
        end = bisect_left(phase, target, offset)
        if end == len(phase):
            return 0
        return end-offset-int(phase[end]-target > target-phase[end-1])
    attack = width(12*ms, 2)
    turns = int(phase[-1]-phase[40*ms])
    body = width(40*ms, turns) if turns >= 4 else 0
    if not 0 < attack <= 18*ms or not body:
        return None
    return attack, body


def _ease_s_i_crest(audio, start, duration, midi, *, windows=None, strength=1.):
    """Limit a delayed /i/ crest using complete nominal cycles inside 80 ms."""
    ms = RATE // 1000
    if duration <= 80*ms or not 48 <= midi <= 84:
        return
    period = round(RATE / (440 * 2**((midi-69)/12)))
    x = struct.unpack_from(f"<{80*ms}h", audio, 2*start)
    def power(offset, count):
        return sum(v*v for v in x[offset:offset+count]) / count

    # Preserve the release and first 6 ms. Keep the reference inside the
    # lookahead already negotiated by sIEntry, even at low fundamentals.
    attack_width, body_width = windows or (2*period, (40*ms//period)*period)
    crest = power(12*ms, attack_width)
    body = power(40*ms, body_width)
    if body < 100**2 or crest <= body:
        return
    excess = 10*math.log10(crest/body) - 1.
    if excess <= 0:
        return
    depth = min(2., .8*excess) * _ease((duration-80*ms)/(30*ms))
    depth *= strength
    end = 12*ms + attack_width
    for i in range(6*ms, end+10*ms):
        weight = _ease((i-6*ms)/(6*ms)) * _ease((end+10*ms-i)/(10*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*weight/20)))


def _spread_s_i_attack(audio, start, duration, friction):
    """Spread a steep initial rise after sustained /s/ over the first 18 ms."""
    ms = RATE//1000
    room = _ease((duration-60*ms)/(40*ms))*_ease((friction-30*ms)/(30*ms))
    if not room:
        return
    x = struct.unpack_from(f"<{18*ms}h", audio, 2*start)
    head = sum(v*v for v in x[:2*ms])
    pulse = sum(v*v for v in x[4*ms:6*ms])
    body = sum(v*v for v in x[6*ms:10*ms])/2
    if head < 2*ms*100**2 or min(pulse, body) <= head:
        return
    # Keep the air at the boundary. Attenuate only if several cycles
    # confirm the rise, and ease back to unity before the vowel settles.
    rise = 10*math.log10(min(pulse, body)/head)
    depth = room*min(3., .65*max(0.,rise-8.))
    if not depth:
        return
    for i in range(ms, len(x)):
        weight = _ease((i-ms)/(4*ms))*_ease((len(x)-1-i)/(12*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*weight/20)))


def _ease_s_vowel_crest(audio, start, duration):
    """Reduce a delayed voiced crest without masking the initial /s/ release."""
    ms = RATE//1000
    weight = _ease((duration-100*ms)/(40*ms))
    if not weight:
        return
    x = struct.unpack_from(f"<{80*ms}h", audio, 2*start)
    attack = sum(v*v for v in x[6*ms:18*ms])/(12*ms)
    body = sum(v*v for v in x[40*ms:])/(40*ms)
    if body <= 100**2 or attack <= body:
        return
    excess = 10*math.log10(attack/body)-1.4
    if excess <= 0:
        return
    # A quiet body can reflect a deliberately soft articulation.
    weight *= _ease((10*math.log10(body/32768**2)+24)/8)
    # 4:1 compression above a 0.4 dB soft knee. Its slope never reverses
    # the order of accents, and the maximum reduction is 2 dB.
    over = excess**2/.8 if excess < .4 else excess-.2
    cut = weight*min(2.,.75*over)
    for i in range(3*ms,40*ms):
        shape = _ease((i-3*ms)/(5*ms))*_ease((40*ms-1-i)/(24*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-cut*shape/20)))


def _settle_s_sustain(audio, start, duration, bend_weight=1.):
    """Preserve the initial air and soften excess level before a sustained vowel."""
    ms = RATE//1000
    weight = bend_weight*_ease((duration-320*ms)/(80*ms))
    if not weight:
        return
    # The reference ends before the release on holds longer than 320 ms.
    x = struct.unpack_from(f"<{160*ms}h", audio, 2*start)
    early = sum(v*v for v in x[10*ms:40*ms])/(30*ms)
    body = sum(v*v for v in x[80*ms:])/(80*ms)
    if body < 100**2 or early <= body:
        return
    excess = 10*math.log10(early/body)-.6
    if excess <= 0:
        return
    depth = weight*min(2., excess)*_ease(excess/.5)
    for i in range(10*ms, 80*ms):
        envelope = _ease((i-10*ms)/(8*ms))*_ease((80*ms-1-i)/(48*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*envelope/20)))


def _ni_resonance(pitch, f2, upper):
    """Match the oral resonance on both sides of a nasal checkpoint."""
    depth = _ease((210-abs(3*pitch-f2))/155)
    if upper:
        # H2 receives stronger excitation than H3 as it crosses F2.
        depth = max(depth, 1.45*_ease((250-abs(2*pitch-f2))/170)*_ease((pitch-985)/65))
    return depth


def _shape_nasal_closure(audio, start, duration, *, fundamental=None, mu_pole=False):
    """Support the m pole or an obscured high n fundamental before opening."""
    ms = RATE//1000
    strength = _ease((duration-48*ms)/(16*ms))*_ease((160*ms-duration)/(40*ms))
    if not strength:
        return
    # Leave the opening and the neighbouring vowel's arrival window intact.
    count = duration-24*ms
    dry = struct.unpack_from(f"<{count}h", audio, 2*start)
    if fundamental is not None:
        strength *= _ease((fundamental-740)/85)*_ease((1150-fundamental)/100)
        if not strength:
            return
    a, b, c = _friction_band(fundamental or NASALS["m"][0][1], 280.)

    def band(values):
        x1 = x2 = y1 = y2 = 0.
        out = []
        for x in values:
            y1, y2 = a*y1-b*y2+c*(x-x2), y1
            x1, x2 = x, x1
            out.append(y1)
        return out

    # Two directions preserve harmonic phase. Taper both filter boundaries.
    pole = band(reversed(band(dry)))[::-1]
    weights = [_ease((min(i, count-1-i)-3*ms)/(11*ms)) for i in range(count)]
    power = sum(w*x*x for w, x in zip(weights, dry))
    if power < sum(weights)*100**2:
        return
    ratio = math.sqrt(sum(w*y*y for w, y in zip(weights, pole))/power)
    if fundamental is None:
        amount = .72*strength*_ease((.18-ratio)/.10)
        if mu_pole:
            # Give a weak labial resonance room before the close back vowel.
            # Taper back to the original response at either extreme.
            amount += .74*strength*_ease((ratio-.025)/.035)*_ease((.14-ratio)/.065)
    else:
        # H2 can coincide with the 1740 Hz nasal resonance. Recover the
        # existing F0 without generating a subharmonic or changing the clock.
        amount = strength*_ease((.83-ratio)/.22)*min(5., max(0., 1.48/max(.1, ratio)-1))
    if not amount:
        return
    wet = [x+amount*y for x, y in zip(dry, pole)]
    gain = math.sqrt(power/sum(w*y*y for w, y in zip(weights, wet)))
    gain = min(gain, 32767/max(map(abs, wet)))
    for i, (w, x, y) in enumerate(zip(weights, dry, wet)):
        struct.pack_into("<h", audio, 2*(start+i), round(x+w*(gain*y-x)))


def _ease_rising_n_attack(audio, start, duration, rise):
    """Ease a slow restart without extending voicing into the gap."""
    ms = RATE//1000
    room = _ease((duration-20*ms)/(12*ms))*_ease((rise-100)/300)
    if not room:
        return
    width = 8*ms
    x = struct.unpack_from(f"<{2*width}h", audio, 2*start)
    first = sum(v*v for v in x[:width])
    second = sum(v*v for v in x[width:])
    if first < width*100**2 or second <= first:
        return
    step = 10*math.log10(second/first)
    # Shorten the attack only where the first two windows differ strongly.
    # Keep the first millisecond, the peak and the entire second window.
    lift = room*min(4.,max(0.,step-3.))*_ease((step-3.)/2.)
    if not lift:
        return
    peak = min(32767,max(map(abs,x)))
    shape = []
    for k,v in enumerate(x[:width]):
        weight = _ease((k-ms)/(2*ms))*_ease((width-1-k)/(3*ms))
        if weight and v:
            lift = min(lift,max(0.,20*math.log10(peak/abs(v))/weight))
        shape.append(weight)
    for k,(v,w) in enumerate(zip(x[:width],shape)):
        struct.pack_into("<h",audio,2*(start+k),round(v*10**(lift*w/20)))


def _bend_i_body(audio, offset, start, stop, curve, midi, f1):
    """Support a local level dip at a single linear pitch reversal."""
    ms = RATE//1000
    points = curve["points"]
    if len(points)!=3 or curve["interpolation"]!="linear":
        return
    left,turn,right = points
    if left["frame"]!=start or right["frame"]!=stop:
        return
    at = turn["frame"]-start
    duration = stop-start
    a,b,c = [p["value"] for p in points]
    if (b-a)*(b-c)<=0 or min(at,duration-at)<=70*ms:
        return
    low,high = [440*2**((midi-69+v/100)/12) for v in (min(a,b,c),max(a,b,c))]
    room = _ease((high/f1-.75)/.18)*_ease((1.17-low/f1)/.18)
    room *= _ease((min(at,duration-at)-70*ms)/(25*ms))
    if not room:
        return
    # Follow the slope between two shoulders. A decrescendo alone should
    # not produce a lift. Read only this vowel, with no cross-gate state.
    begin,end = 35*ms,duration-35*ms
    def energy(center):
        x = struct.unpack_from(f"<{30*ms}h",audio,2*(offset+center-15*ms))
        return sum(v*v for v in x)
    l,m,r = map(energy,(begin,at,end))
    if min(l,m,r)<30*ms*100**2:
        return
    t = (at-begin)/(end-begin)
    dip = 10*((1-t)*math.log10(l/m)+t*math.log10(r/m))
    depth = room*min(.75,max(0.,dip-.2))*_ease((dip-.2)/.35)
    if not depth:
        return
    x = struct.unpack_from(f"<{end-begin}h",audio,2*(offset+begin))
    depth = min(depth,20*math.log10(32767/max(1,max(map(abs,x)))))
    if depth<=0:
        return
    for k,v in enumerate(x,begin):
        w = _ease((k-begin)/(at-begin))*_ease((end-k)/(end-at))
        struct.pack_into("<h",audio,2*(offset+k),round(v*10**(depth*w/20)))


def _brief_mi_closure(audio, offset, duration, midi, vowel, extend, slide=0):
    """Keep both joins intact while softening the core of short upper /m/."""
    ms = RATE//1000
    # For a glide, use the midpoint in semitones. Above C5 the nasal
    # resonance already weakens. Ease off rather than deepen that dip.
    center = midi + slide/200
    register = _ease((midi-64)/8)
    if slide:
        weight = _ease(abs(slide)/200)*_ease((1200-abs(slide))/500)
        weight *= _ease((min(midi, midi+slide/100)-64)/3)
        moving = _ease((center-65)/5)*(1-_ease((center-72)/2))
        moving *= 1 + .8*_ease((72-center)/2)
        moving += .5*_ease(-slide/200)*_ease(72-center)*_ease((midi-70)/2)
        register += weight*(moving-register)
    short_i = _ease((90*ms-vowel)/(30*ms))
    strength = short_i*register*_ease((65*ms-duration)/(41*ms))
    if extend:
        # Use the stronger envelope, never sum the two attenuations.
        medium = _ease((duration-35*ms)/(15*ms))*_ease((90*ms-duration)/(25*ms))
        medium *= _ease((115*ms-vowel)/(30*ms))*register
        strength = max(strength, (1.65/3.1)*medium)
    strength = min(1., strength)*_ease((duration-12*ms)/(12*ms))
    if not strength:
        return
    edge = 2*ms
    ramp = (duration-2*edge)/3
    for k in range(edge,duration-edge):
        w = _ease((min(k,duration-1-k)-edge)/ramp)
        at = 2*(offset+k)
        value, = struct.unpack_from("<h",audio,at)
        struct.pack_into("<h",audio,at,round(value*10**(-3.1*strength*w/20)))


def _upper_mi_body(audio, start, duration, midi, weight):
    """Support a weak high nasal while leaving its release and the vowel alone."""
    ms = RATE//1000
    weight *= _ease((midi-71)/4)*_ease((85-midi)/4)
    weight *= _ease((duration-45*ms)/(10*ms))
    if weight <= 0:
        return
    span = min(duration-2*ms, 56*ms)
    x = struct.unpack_from(f"<{span}h", audio, 2*start)
    rms = math.sqrt(sum(v*v for v in x[10*ms:25*ms])/(15*ms))
    if rms < 100:
        return
    # Keep the consonant below the vowel. Never normalize a silent attack.
    deficit = 20*math.log10(3276.8/rms)
    lift = min(weight*min(3., deficit), 20*math.log10(32767/max(map(abs,x))))
    if lift <= 0:
        return
    for i,value in enumerate(x):
        envelope = _ease((i-3*ms)/(9*ms))*_ease((span-i)/(span-22*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(value*10**(lift*envelope/20)))


def _recover_mi(audio, start, duration, attenuation, rest_weight):
    """Soften steep rises without reading across the /m/ boundary."""
    ms = RATE//1000
    if duration <= 45*ms:
        return
    span = min(duration, 55*ms)
    x = struct.unpack_from(f"<{span}h", audio, 2*start)
    early = sum(v*v for v in x[10*ms:25*ms])
    late = sum(v*v for v in x[-15*ms:])
    if early < 15*ms*100**2 or late <= early:
        return
    rise = 10*math.log10(late/early)
    # The attack dip itself fades out for short nasals. Preserve its rest
    # weighting while allowing at most 1.2 dB of short-onset support.
    short = 1.-_ease((duration-50*ms)/(10*ms))
    ceiling = max(attenuation, 1.2*short*rest_weight)
    lift = min(ceiling, 2., max(0., rise-3.))*_ease((duration-45*ms)/(5*ms))
    # Reuse the attack envelope and cap its gain by the available headroom.
    peak = max(map(abs, x[:45*ms]))
    lift = min(lift, 20*math.log10(32767/peak))
    if lift <= 0:
        return
    for i, value in enumerate(x[:45*ms]):
        elapsed = i/ms
        weight = _ease((elapsed-3)/11)*_ease((45-elapsed)/28)
        struct.pack_into("<h", audio, 2*(start+i), round(value*10**(lift*weight/20)))


def _release_steps(signal, widths):
    ms = RATE//1000
    energy = [0]
    for value in signal:
        energy.append(energy[-1]+value*value)
    for width in widths:
        worst = 1.
        for t in range(width, len(signal)-width+1, ms//2):
            left = energy[t]-energy[t-width]
            right = energy[t+width]-energy[t]
            worst = max(worst, max(left, right)/max(1, min(left, right)))
        yield worst


def _long_falling_no(audio, start, duration, cents, midi):
    """Spread an abrupt late opening over the interior of descending /n/."""
    ms = RATE//1000
    depth = _ease((duration-48*ms)/(10*ms))*_ease((90*ms-duration)/(15*ms))
    depth *= _ease((cents-50)/150)*_ease((midi-59)/5)
    if not depth:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*start)
    width = 10*ms
    low = sum(v*v for v in x[:width])
    high = sum(v*v for v in x[-width:])
    if low < width*100**2 or high<=low:
        return
    depth *= _ease((10*math.log10(high/low)-3)/3)
    if not depth:
        return
    lo,hi = duration*2//5,duration-2*ms
    y = list(x)
    for i in range(lo,hi):
        t = (i-lo)/(hi-lo)
        gain = depth*1.25*math.sin(2*math.pi*t)*math.sin(math.pi*t)**2
        y[i] = round(x[i]*10**(gain/20))
    if max(map(abs,y))>max(map(abs,x)):
        return
    windows = (5*ms,8*ms,10*ms)
    if all(a<b for a,b in zip(_release_steps(y,windows),_release_steps(x,windows))):
        struct.pack_into(f"<{duration}h",audio,2*start,*y)


def _falling_no(audio, start, duration, cents):
    """Redistribute a steep release inside a short descending /n/ before /o/."""
    ms = RATE//1000
    strength = (_ease((cents-100.)/300.)*_ease((duration-20*ms)/(8*ms))
                *_ease((48*ms-duration)/(10*ms)))
    if not strength:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*start)
    head, end = 5*ms, duration-3*ms
    early = sum(v*v for v in x[:head])
    late = sum(v*v for v in x[-head:])
    if early < head*100**2 or late <= early:
        return
    strength *= _ease((10*math.log10(late/early)-4.)/4.)
    if not strength:
        return
    # A small lift before the center and a deeper dip afterwards. Both
    # slopes go to zero at the unchanged entry and release.
    y = list(x)
    for i in range(head, end):
        angle = math.pi*(i-head)/(end-head)
        gain = (1.4*math.cos(angle)-.5)*math.sin(angle)**2
        y[i] = round(x[i]*10**(strength*gain/20))
    if max(map(abs, y)) > max(map(abs, x)):
        return

    def changes(signal):
        return _release_steps(signal, (4*ms, 5*ms, 7*ms, 8*ms))

    # Reject a new abrupt drop as well as a displaced rise.
    if all(wet < dry for wet, dry in zip(changes(y), changes(x))):
        struct.pack_into(f"<{duration}h", audio, 2*start, *y)


def _linked_no(audio, start, duration, rise):
    """Ease a steep nasal opening using only the completed consonant."""
    ms = RATE//1000
    strength = rise*_ease((duration-20*ms)/(8*ms))*_ease((60*ms-duration)/(16*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*start)
    power = [0]
    for v in x:
        power.append(power[-1]+v*v)
    half = 4*ms
    first, last = power[2*half], power[-1]-power[-1-2*half]
    if first < 2*half*100**2 or last <= first:
        return
    delta = 10*math.log10(last/first)
    strength *= _ease((delta-5.)/5.)
    if not strength:
        return
    # Estimate the envelope in overlapping 8 ms windows. Smooth the correction
    # itself over several cycles so it cannot follow individual glottal pulses.
    begin, end = half, duration-half
    gains = []
    for i in range(begin, end+1, ms):
        actual = power[i+half]-power[i-half]
        target = delta*_ease((i-begin)/(end-begin))
        error = target-10*math.log10(max(1, actual)/first)
        gains.append(2.5*math.tanh(error/2.5))
    smooth = [sum(gains[max(0,k-2):k+3])/5 for k in range(len(gains))]
    smooth.append(0.)
    # A common scale preserves the envelope and prevents new peaks.
    peak = max(map(abs, x))
    envelope = []
    for i in range(begin, end):
        k, part = divmod(i-begin, ms)
        gain = smooth[k]+(smooth[k+1]-smooth[k])*part/ms
        gain *= _ease(min(i-begin, end-i)/(4*ms))
        if gain > 0 and x[i]:
            strength = min(strength, 20*math.log10(peak/abs(x[i]))/gain)
        envelope.append(gain)
    for i, gain in enumerate(envelope, begin):
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(strength*gain/20)))


def _ease_upper_no(audio, end, duration, midi, rise):
    """Move energy from a late /n/ crest into the dip before high /o/."""
    ms = RATE//1000
    room = _ease((duration-18*ms)/(9*ms))*_ease((60*ms-duration)/(15*ms))
    room *= _ease((midi-72)/4)*_ease((82-midi)/4)*_ease((rise-100)/300)
    if not room:
        return
    span = 18*ms
    x = struct.unpack_from(f"<{span}h", audio, 2*(end-span))
    block = 6*ms
    before = sum(v*v for v in x[block:2*block])
    after = sum(v*v for v in x[2*block:])
    if after < block*100**2 or before <= after:
        return
    loss = 10*math.log10(before/after)
    depth = room*_ease((loss-1.)/3.)*.45
    if not depth:
        return
    # Complementary smooth ramps, flat at the vowel checkpoint. No lookahead.
    early, late = [], []
    for k in range(span):
        t = k/ms
        cross = _ease((t-10)/4)
        early.append(_ease(t/6)*(1-cross))
        late.append(cross*_ease((span-1-k)/(2*ms)))
    donor = sum(v*v*w for v,w in zip(x,early))
    receiver = sum(v*v*w for v,w in zip(x,late))
    if not donor or not receiver:
        return
    boost = min(1.6,depth*(before/after-1))
    boost = min(boost,.48*donor/receiver)
    weights = [b-a*receiver/donor for a,b in zip(early,late)]
    for v,w in zip(x,weights):
        if w>0 and v:
            boost = min(boost,max(0.,(32767/v)**2-1)/w)
    for k,(v,w) in enumerate(zip(x,weights)):
        struct.pack_into("<h",audio,2*(end-span+k),round(v*math.sqrt(1+boost*w)))


def _balance_low_no(audio, start, duration, midi, rise):
    """Redistribute a late /n/ swell without changing total nasal energy."""
    ms = RATE//1000
    room = _ease((duration-24*ms)/(6*ms))*_ease((55*ms-duration)/(10*ms))
    room *= _ease((midi-52)/5)*_ease((65-midi)/4)*_ease((rise-100)/200)
    if not room:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*start)
    width = duration//3
    early = sum(v*v for v in x[2*ms:2*ms+width])
    late = sum(v*v for v in x[-2*ms-width:-2*ms])
    if early<width*100**2 or late<=early:
        return
    depth = .36*room*_ease((10*math.log10(late/early)-1.5)/2.5)
    if not depth:
        return
    # Center the tilt in the power domain. Both ends are flat at unity.
    shape = []
    power = moment = 0.
    for i,v in enumerate(x):
        taper = _ease((min(i,duration-1-i)-ms)/(5*ms))
        tilt = 1-2*_ease((i/duration-.32)/.4)
        shape.append((taper,tilt))
        power += v*v*taper
        moment += v*v*taper*tilt
    if not power:
        return
    weights = [taper*(tilt-moment/power) for taper,tilt in shape]
    peak = min(32767,max(map(abs,x)))
    for v,w in zip(x,weights):
        if w>0 and v:
            depth = min(depth,max(0.,(peak/v)**2-1)/w)
    for i,(v,w) in enumerate(zip(x,weights)):
        struct.pack_into("<h",audio,2*(start+i),round(v*math.sqrt(1+depth*w)))


def _ease_nasal_release(audio, end, duration, *, close_back=False):
    """Redistribute a steep nasal opening without touching the vowel checkpoint."""
    ms = RATE//1000
    strength = _ease((duration-44*ms)/(12*ms))
    if not strength:
        return
    span = 44*ms
    x = struct.unpack_from(f"<{span}h", audio, 2*(end-span))
    width = 12*ms
    weights = [math.sin(math.pi*i/(width-1))**2 for i in range(width)]
    powers = [sum(w*y*y for w, y in zip(weights, x[i:i+width]))
              for i in range(0, span-width+1, ms)]
    if min(powers) < width*100**2:
        return
    levels = [10*math.log10(p/powers[0]) for p in powers]
    strength *= _ease((levels[-1]-4.)/2.)
    if close_back:
        # A gradual crescendo into /u/ or /ɯ/ can already span several dB.
        # Only ease a steep local rise before the final 10 ms of the nasal.
        left = x[-30*ms:-20*ms]
        right = x[-20*ms:-10*ms]
        step = 10*math.log10((1+sum(y*y for y in right))/(1+sum(y*y for y in left)))
        strength *= _ease((step-3.)/1.25)
    if not strength:
        return
    gains = []
    for k, level in enumerate(levels):
        t = k/(len(levels)-1)
        target = levels[-1]*(.65*t+.35*_ease(t))
        gains.append(1.6*math.tanh((target-level)/1.6))
    # Limit the entire correction together to preserve the smooth envelope.
    peak = max(map(abs, x))
    strength = min(strength, max(0., 20*math.log10(32767/peak)/1.6))
    for i in range(width//2, span-width//2):
        k, f = divmod(i-width//2, ms)
        gain = gains[k]+(gains[k+1]-gains[k])*f/ms
        weight = _ease(min(i-width//2, span-width//2-i)/(5*ms))
        value = round(x[i]*10**(gain*weight*strength/20))
        struct.pack_into("<h", audio, 2*(end-span+i), value)


def _ma_contrast(audio, start, duration):
    """Restore a shallow closure only where /m/ already approaches the opening level."""
    ms = RATE//1000
    amount = _ease((duration-20*ms)/(8*ms))*_ease((80*ms-duration)/(20*ms))
    if not amount:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*start)
    width = min(8*ms, duration//4)
    middle = (duration-width)//2
    core = sum(v*v for v in x[middle:middle+width])
    release = sum(v*v for v in x[-width:])
    if min(core, release) < width*100**2:
        return
    # Keep part of the singer and pitch-dependent difference between repetitions.
    depth = amount*min(4., .8*max(0., 3.5-10*math.log10(release/core)))
    if not depth:
        return
    # Leave both edges and the entire measured release unchanged. No state or
    # lookahead outside the phone is needed for incremental rendering.
    left = 2*ms
    right = duration-width
    for i in range(left, right):
        weight = _ease((i-left)/(middle-left))*_ease((right-i)/(right-middle-width))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*weight/20)))


def _level_voiced_onset(audio, start, duration, amount=1., *, curved_s=False):
    """Lift a weak voiced entry without changing the consonant or tract state."""
    ms = RATE//1000
    strength = amount*_ease((duration-20*ms)/(20*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{10*ms}h", audio, 2*start)
    early, late = (sum(v*v for v in part) for part in (x[:5*ms], x[5*ms:]))
    if early < 5*ms*100**2 or late <= early:
        return
    rise = 10*math.log10(late/early)
    if curved_s:
        # Leave room for the preceding hiss on shallow ramps. Use only
        # vowel samples so resuming at the vowel gives the same gain.
        strength *= .25+.75*_ease((rise-7.)/4.)
    lift = strength*min(6., .85*max(0., rise-3.))
    if not lift:
        return
    # Limit the entire smooth ramp together so no new peak or hard clip appears.
    peak = max(map(abs, x))
    if peak > 32767:
        return
    span = 6*ms
    weights = [_ease(i/(.75*ms))*_ease((span-1-i)/(2.5*ms)) for i in range(span)]
    for value, weight in zip(x, weights):
        if value and weight:
            lift = min(lift, 20*math.log10(peak/abs(value))/weight)
    candidate = [round(x[i]*10**(lift*weight/20)) for i, weight in enumerate(weights)]
    # A transient concentrated in the taper can otherwise steepen the rise.
    head = sum(v*v for v in candidate[:5*ms])
    body = late + sum(v*v-u*u for v, u in zip(candidate[5*ms:], x[5*ms:]))
    if head <= body and body*early < late*head:
        struct.pack_into(f"<{span}h", audio, 2*start, *candidate)


def _shape_air_entry(audio, start, strength):
    """Balance the first voiced cycles using only this vowel's PCM."""
    ms = RATE//1000
    x = struct.unpack_from(f"<{50*ms}h", audio, 2*start)
    first, second, body = (sum(v*v for v in part)/len(part)
                           for part in (x[:10*ms], x[10*ms:20*ms], x[30*ms:]))
    if min(first, second, body) < 100**2:
        return
    # Leave room for the vowel to grow from the softer aspirated lead-in.
    early = strength*max(-2.5, min(3., 10*math.log10(body/first)-4.6))
    late = strength*max(-1.8, min(0., 10*math.log10(body/second)-1.2))
    span = 30*ms
    peak = max(map(abs, x[:span]))
    early = min(early, 20*math.log10(32767/peak))
    for i, value in enumerate(x[:span]):
        db = early+(late-early)*_ease((i-8*ms)/(4*ms))
        db *= _ease(i/(3*ms))*_ease((span-1-i)/(12*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(value*10**(db/20)))


def _rest_e_curve_weight(curve, start, stop):
    """Bound the actual cents heard on [start, stop), including clipped ramps."""
    if curve is None:
        return 1.
    points = curve["points"]
    step = curve["interpolation"] == "step"
    # Each segment is monotone. Its extrema occur on the first and last
    # audible frames. Hold the outer points as in the pitch oscillator.
    depth = 0.
    for i, p in enumerate(points):
        if i and p["frame"] >= stop:
            break
        q = points[i+1] if i+1 < len(points) else None
        left = max(start, p["frame"]) if i else start
        right = min(stop, q["frame"]) if q else stop
        if left >= right:
            continue
        for frame in (left, right-1):
            value = p["value"]
            if not step and q and frame > p["frame"]:
                value += (q["value"]-value)*(frame-p["frame"])/(q["frame"]-p["frame"])
            depth = max(depth, abs(value))
    return _ease(((35 if step else 65)-depth)/30.)


def _support_upper_e(audio, offset, duration, midi, air):
    """Keep the breath dry and lift only a weak voiced /e/ after a rest."""
    ms = RATE//1000
    weight = air*_ease((midi-74)/5)*_ease((duration-100*ms)/(50*ms))
    if weight <= 0:
        return
    core = struct.unpack_from(f"<{40*ms}h", audio, 2*(offset+50*ms))
    power = sum(v*v for v in core)/len(core)
    # Reject near-silence. Do not normalize different singers to the same RMS.
    if power <= 100**2:
        return
    level = 10*math.log10(power/32768**2)
    gain = 3.5*weight*_ease((level+42)/10)*_ease((-16-level)/7)
    if gain <= 0:
        return
    for i in range(12*ms, duration):
        envelope = _ease((i-12*ms)/(36*ms))*_ease((duration-i)/(40*ms))
        at = 2*(offset+i)
        sample, = struct.unpack_from("<h", audio, at)
        # Leave full-scale peaks untouched, with a monotone soft knee.
        scale = 10**(gain*envelope/20)
        value = sample*scale
        if abs(value) > 22000:
            ceiling = 32767 if sample >= 0 else 32768
            excess = (abs(value)-22000)/(ceiling*scale-22000)
            value = math.copysign(22000+(ceiling-22000)*excess, sample)
        struct.pack_into("<h", audio, at, round(value))


def _clarify_e(audio, start, duration, f2, hz=None):
    """Support the lower harmonics and the mid-front vowel's upper resonance."""
    room = _ease((duration-.060*RATE)/(.060*RATE))
    if not room:
        return
    # Two local band-pass sections. Never feed this colour back into
    # the tract or the power state inherited by the following phone.
    def band(center, q):
        omega = 2*math.pi*center/RATE
        alpha = math.sin(omega)/(2*q)
        return 2*math.cos(omega)/(1+alpha), (1-alpha)/(1+alpha), alpha/(1+alpha)

    center = .445*f2
    focus = 0.
    if hz is not None:
        room_for_context = _ease((.320*RATE-duration)/(.040*RATE))
        # Follow H3 or H2 only where it sits above F1 and well below F2.
        # Return smoothly to the profile between registers and on bends.
        for harmonic in (3*hz, 2*hz):
            amount = room_for_context*_ease((harmonic-680)/100)*_ease((1140-harmonic)/90)
            center += amount*(harmonic-center)
            focus = max(focus, amount)
    a, b, c = band(center, 5.)
    upper = 1.25-.8*focus
    d, e, f = band(f2, 3.5)
    x1 = x2 = y1 = y2 = z1 = z2 = dry = wet = 0.
    for i in range(duration):
        pos = 2*(start+i)
        x = struct.unpack_from("<h", audio, pos)[0]
        diff = x-x2
        x2, x1 = x1, x
        y1, y2 = a*y1-b*y2+c*diff, y1
        z1, z2 = d*z1-e*z2+f*diff, z1
        shaped = x+2.5*y1+upper*z1
        dry += (x*x-dry)/(.012*RATE)
        wet += (shaped*shaped-wet)/(.012*RATE)
        gain = math.sqrt((dry+1.)/(wet+1.))
        edge = min(i, duration-1-i)
        blend = room*_ease((edge-.012*RATE)/(.032*RATE))
        value = round(x+blend*(gain*shaped-x))
        struct.pack_into("<h", audio, pos, max(-32768, min(32767, value)))


def _support_bent_nasal(audio, start, length):
    """Ease a measured late rise without moving either edge of the phone."""
    ms = RATE//1000
    weight = _ease((length-16*ms)/(6*ms))*_ease((36*ms-length)/(6*ms))
    if not weight:
        return
    samples = struct.unpack_from(f"<{length}h", audio, 2*start)
    q = length//4
    first, middle, late, release = [
        sum(v*v for v in samples[i:i+q])/q for i in (0, q, 2*q, length-q)]
    if min(first, middle, late, release) < 100**2:
        return
    # Only support a sustained trough. Leave a steady or fading nasal alone.
    rise = 10*math.log10(release/late)
    depth = 10*math.log10(release/middle)
    boost = 5*weight*_ease((rise-5)/8)*_ease((depth-8)/8)
    if not boost:
        return
    trial = []
    for i, value in enumerate(samples):
        envelope = _ease(i/(1.5*q))*_ease((length-1-i)/(1.5*q))
        trial.append(_limited_lift(value, boost*envelope))

    def steepest(values):
        # Compare adjacent 4 ms powers at 1 ms hops, entirely inside the nasal.
        energy = [0]
        for value in values:
            energy.append(energy[-1]+value*value)
        w = 4*ms
        return max((energy[i+2*w]-energy[i+w]+1)/(energy[i+w]-energy[i]+1)
                   for i in range(0, length-2*w+1, ms))

    if steepest(trial) < steepest(samples):
        struct.pack_into(f"<{length}h", audio, 2*start, *trial)


def _settle_delayed_nasal(audio, edge, duration, delay):
    """Measure only this nasal, so a restart at the vowel needs no history."""
    ms = RATE//1000
    strength = _ease((duration-35*ms)/(15*ms))
    if not strength or delay <= 0:
        return
    # Skip the onset ramp. On shorter phones move the end of the reference
    # towards the release, leaving at least 25 ms before the vowel.
    span = min(duration-8*ms,60*ms)
    margin = 25*ms+round(5*ms*_ease((duration-45*ms)/(23*ms)))
    x = struct.unpack_from(f"<{span}h", audio, 2*(edge-span))
    body = sum(v*v for v in x[:-margin])/(span-margin)
    peak = sum(v*v for v in x[-15*ms:-5*ms])/(10*ms)
    if min(body, peak) < 100**2:
        return
    if duration < 50*ms:
        # A compressed release may rise within the peak window itself.
        # Retain the gentler duration ramp for flat or fading phones.
        early = sum(v*v for v in x[-15*ms:-10*ms])
        crest = sum(v*v for v in x[-10*ms:-5*ms])
        if crest > early:
            surge = _ease((10*math.log10(crest/max(1,early))-4.5)/1.5)
            fast = _ease((duration-35*ms)/(4*ms))
            strength += (fast-strength)*surge
    strength *= _ease(delay/(20*ms))
    # A late crest can still be growing in the last 5 ms. Require both a
    # strong rise and sustained energy so a fading release is left alone.
    tail = sum(v*v for v in x[-10*ms:])/(10*ms)
    rise = _ease((10*math.log10(peak/body)-8)/3)
    if tail > 0:
        late = _ease((10*math.log10(tail/body)-7.5)/1.25)
        sustained = _ease(10*math.log10(tail/peak)+1.25)
        rise = max(rise, late*sustained)
    cut = strength*2.5*rise
    if not cut:
        return
    for d in range(2, 24*ms):
        w = _ease((24*ms-d)/(10*ms))*_ease((d-1)/(5*ms))
        struct.pack_into("<h", audio, 2*(edge-d), round(x[-d]*10**(-cut*w/20)))


def _pitch_holds(points,start,stop):
    """Integrate near-flat motion over 25 ms without sampling every frame."""
    from bisect import bisect_right
    span = RATE//40
    edges, slopes, totals = [], [], [0.]
    for a,b in zip(points,points[1:]):
        frames = b["frame"]-a["frame"]
        if frames <= 0:
            raise ValueError("pitch frames must increase")
        left,right = max(start,a["frame"]),min(stop,b["frame"])
        if left>=right:
            continue
        speed = abs(b["value"]-a["value"])*RATE/frames
        quiet = _ease((30-speed)/20)
        if not edges:
            edges.append(left)
        edges.append(right)
        slopes.append(quiet)
        totals.append(totals[-1]+(right-left)*quiet)
    if not any(slopes):
        return

    def integral(t):
        if t<=edges[0]:
            return 0.
        if t>=edges[-1]:
            return totals[-1]
        i = bisect_right(edges,t)-1
        return totals[i]+(t-edges[i])*slopes[i]

    # The sliding integral is piecewise linear. Its peaks can only occur
    # when one of the window boundaries coincides with a curve knot.
    for right in sorted(set(edges).union(t+span for t in edges)):
        left = right-span
        duration = integral(right)-integral(left)
        if duration>RATE*.015:
            yield left,right,_ease((span-duration)/(RATE*.010))


def _vibrato_windows(curve, start, stop):
    """Weight each three-half-cycle window by its longest intervening hold."""
    if curve["interpolation"] != "linear":
        return
    points = curve["points"]
    pauses = list(_pitch_holds(points,start,stop))
    index = 0
    turns = []
    direction = 0
    for a,b in zip(points,points[1:]):
        if a["value"] == b["value"]:
            continue
        sign = 1 if b["value"] > a["value"] else -1
        if direction and sign != direction and start <= a["frame"] < stop:
            if turns:
                dt = a["frame"]-turns[-1]["frame"]
                depth = abs(a["value"]-turns[-1]["value"])
                if not (RATE*.055 <= dt <= RATE*.175 and 12 <= depth <= 110):
                    turns.clear()
            turns.append(a)
            if len(turns)==4:
                first,last = turns[0]["frame"],turns[-1]["frame"]
                while index<len(pauses) and pauses[index][1]<first:
                    index += 1
                # Scan only nearby holds. Each turn belongs to at most four windows.
                weight = 1.
                for j in range(index,len(pauses)):
                    left,right,attenuation = pauses[j]
                    if left>last:
                        break
                    if right>=first:
                        weight = min(weight,attenuation)
                if weight:
                    yield first-start,last-start,weight
                turns.pop(0)
        direction = sign


def _vibrato_spans(curve, start, stop):
    """Union of windows with nonzero support, for receiver diagnostics."""
    left = right = None
    for a,b,_ in _vibrato_windows(curve,start,stop):
        if right is None or a>right:
            if right is not None:
                yield left,right
            left = a
        right = b
    if right is not None:
        yield left,right


def _level_score_vibrato(audio, offset, start, stop, curve):
    """Use one vowel-relative gain grid, independent of hold segmentation."""
    ms = RATE//1000
    hop = 10*ms
    weights = {}
    end = (stop-start-100*ms)//hop*hop
    for first,last,amount in _vibrato_windows(curve,start,stop):
        left = max(first,100*ms)
        right = min(last,end)
        if right-left < 80*ms:
            continue
        # Keep interpolation entirely inside the analysis window. Overlapping
        # windows contribute a single gain, never repeated processing.
        for pos in range((left//hop+1)*hop,right,hop):
            # Vowel edges already fall on grid knots. Only the unaligned
            # pitch turns need an extra hop to protect their outside samples.
            gate = _ease(min(pos-100*ms,end-pos)/(60*ms))
            edge = min(gate,_ease((min(pos-first,last-pos)-hop)/(50*ms)))
            if edge:
                weights[pos] = max(weights.get(pos,0.),amount*edge)
    if not weights:
        return
    gains = {}
    for pos,edge in weights.items():
        block = struct.unpack_from(f"<{200*ms}h",audio,2*(offset+pos-100*ms))
        local = sum(v*v for v in block[85*ms:115*ms])/(30*ms)
        body = sum(v*v for v in block)/(200*ms)
        db = 10*math.log10(body/local) if min(local,body)>100**2 else 0.
        excess = max(0.,abs(db)-.35)
        correction = math.copysign(min(1.5,.65*excess)*_ease(excess/.25),db)
        peak = max(map(abs,block[90*ms:110*ms]))
        ceiling = max(1.,32767/max(1,peak))
        gains[pos] = min(ceiling,10**(correction*edge/20))
    for a in gains.keys() | {pos-hop for pos in gains}:
        g,h = gains.get(a,1.),gains.get(a+hop,1.)
        if g==h==1.:
            continue
        data = struct.unpack_from(f"<{hop}h",audio,2*(offset+a))
        values = [round(v*(g+(h-g)*i/hop)) for i,v in enumerate(data)]
        struct.pack_into(f"<{hop}h",audio,2*(offset+a),*values)


def _s_bend_weight(curve, onset):
    """Inspect only the motion overlapping the first 80 ms of the vowel."""
    points = curve["points"]
    if curve["interpolation"] != "linear" or not points or points[0]["frame"] > onset:
        return 0.
    limit = onset+RATE*80//1000
    up = down = fastest = 0.
    for a,b in zip(points,points[1:]):
        length = b["frame"]-a["frame"]
        if length <= 0:
            return 0.
        first = max(onset,a["frame"])
        last = min(limit,b["frame"])
        used = last-first
        if used <= 0:
            continue
        slope = (b["value"]-a["value"])/length
        up += max(0.,slope)*used
        down += max(0.,-slope)*used
        # Take the maximum of a tapered speed envelope over this segment.
        # Splitting a straight line at a tempo marker must not change its
        # influence. One frame at either window edge cannot veto the gain.
        edge = min(last-onset,limit-first)
        fastest = max(fastest,abs(slope)*RATE*_ease(edge/(RATE*.010)))
    # A reversal entering the window by one frame is not a full vibrato.
    # Sum travel in each direction so collinear subdivisions have no effect
    # and opposing slopes cannot cancel the excursion limit.
    turn = _ease(1-min(up,down)/24)
    return turn*_ease((120-up-down)/40)*_ease((1600-fastest)/600)


def _level_s_vowel(audio, start, duration, weight, *, bent=False):
    """Limit opening level outliers relative to this vowel's sustained tone."""
    ms = RATE//1000
    amount = weight*_ease((duration-80*ms)/(40*ms))
    if not amount:
        return
    x = struct.unpack_from(f"<{80*ms}h", audio, 2*start)
    early = sum(v*v for v in x[4*ms:24*ms])/(20*ms)
    body = sum(v*v for v in x[50*ms:])/(30*ms)
    if min(early,body) < 100**2:
        return
    db = 10*math.log10(early/body)
    # Leave modest attack dynamics and the entire turbulent overlap intact.
    correction = max(-1.25,min(0.,1.-db)) + min(1.75,max(0.,-1.5-db))
    if bent:
        # A formant crossing may change the body level even at constant drive.
        # Only correct the excess also present against the nearer reference.
        middle = sum(v*v for v in x[28*ms:48*ms])/(20*ms)
        if middle < 100**2:
            return
        local = 10*math.log10(early/middle)
        room = local-.5 if correction < 0 else -local-.75
        correction = math.copysign(min(abs(correction),max(0.,room),1.25),correction)
    if not correction:
        return
    correction *= amount*_ease(abs(correction)/.35)
    peak = max(map(abs,x[3*ms:44*ms]))
    correction = min(correction,20*math.log10(32767/peak))
    for i in range(3*ms,44*ms):
        gain = _ease((i-3*ms)/(5*ms))*_ease((44*ms-1-i)/(22*ms))
        struct.pack_into("<h",audio,2*(start+i),round(x[i]*10**(correction*gain/20)))


def _balance_delayed_vowel(audio, start, duration, delay):
    """Tame a loud second attack window without reading the preceding phone."""
    ms = RATE//1000
    strength = _ease((duration-120*ms)/(40*ms))*_ease(delay/(20*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{100*ms}h", audio, 2*start)
    attack = sum(v*v for v in x[10*ms:20*ms])/(10*ms)
    body = sum(v*v for v in x[60*ms:])/(40*ms)
    if min(attack, body) < 100**2:
        return
    excess = 10*math.log10(attack/body)-1.5
    if excess <= 0:
        return
    cut = strength*min(1.5, excess)*_ease(excess/.35)
    for i in range(5*ms, 40*ms):
        weight = _ease((i-5*ms)/(7*ms))*_ease((40*ms-1-i)/(22*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-cut*weight/20)))


def _balance_s_attack(audio, start, duration, weight=1.):
    """Ease a strong first voiced pulse, keeping the s and first air intact."""
    ms = RATE//1000
    strength = weight*_ease((duration-40*ms)/(20*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{40*ms}h", audio, 2*start)
    first = sum(v*v for v in x[:10*ms])
    body = sum(v*v for v in x[30*ms:])
    if min(first, body) < 10*ms*100**2:
        return
    # Do not suppress a soft vowel whose body is near the friction level.
    body_db = 10*math.log10(body/(10*ms*32768**2))
    strength *= _ease((body_db+24.)/8.)
    depth = strength*min(5., max(0., 5.+10*math.log10(first/body)))
    if not depth:
        return
    span = 30*ms
    for i in range(ms, span):
        w = _ease((i-ms)/(2*ms))*_ease((span-1-i)/(22*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*w/20)))


def _nasal_link_gain(audio, edge, duration, nasal_frames, descent, *, upper=0., phone="m"):
    """Keep a natural closure but soften a deep loss before an anticipated nasal."""
    ms = RATE//1000
    room = _ease((duration-60*ms)/(20*ms))*_ease((nasal_frames-16*ms)/(8*ms))
    legacy = _ease((descent-7)/5) if phone=="m" else 0.
    room *= max(legacy,upper)
    if not room:
        return 0
    x = struct.unpack_from(f"<{60*ms}h",audio,2*(edge-60*ms))
    body = sum(v*v for v in x[:30*ms])/(30*ms)
    end = sum(v*v for v in x[-12*ms:])/(12*ms)
    if min(body,end)<100**2:
        return 0
    depth = room*min(4.,max(0.,10*math.log10(body/end)-2.25))
    return round(255*depth/4)


def _nasal_phase_lead(audio, start, phase, weight):
    """Blend a small quadrature component into H1 on very fast descents."""
    import bisect
    import cmath
    if not weight or phase[-1]-phase[0]<6:
        return
    x = struct.unpack_from(f"<{len(phase)}h",audio,2*start)
    # Project onto the oscillator using a two-cycle Hann window. Resample
    # only the analysis grid, never the phone or its host clock.
    grid = []
    for j in range(int((phase[-1]-phase[0])*32)+1):
        t = phase[0]+j/32
        k = bisect.bisect_right(phase,t)-1
        v = x[k]
        if k+1<len(x):
            v += (x[k+1]-v)*(t-phase[k])/(phase[k+1]-phase[k])
        grid.append(v*cmath.exp(-1j*math.tau*j/32))
    window = [(1+math.cos(math.pi*j/32))/32 for j in range(-32,32)]
    h1 = [sum(w*v for w,v in zip(window,grid[j:j+64])) for j in range(len(grid)-63)]
    delta = []
    scale = 1.
    for i,p in enumerate(phase):
        t = p-phase[0]
        edge = min(t,phase[-1]-p)
        if edge<=1.1:
            continue
        u = 32*t-32
        k = int(u)
        h = h1[k]+(u-k)*(h1[k+1]-h1[k])
        mix = .10*weight*_ease((edge-1.1)/1.5)
        change = mix*(h*cmath.exp(1j*math.tau*t)*(-1+1j)).real
        if change:
            scale = min(scale,max(0.,(24000-abs(x[i]))/abs(change)))
            delta.append((i,change))
    for i,change in delta:
        struct.pack_into("<h",audio,2*(start+i),round(x[i]+scale*change))


def _steady_nasal(audio, start, phase, weight, *, wide=0.):
    """Average adjacent cycles on the actual oscillator clock within one phone."""
    import bisect
    if not weight or phase[-1]<=2:
        return
    x = struct.unpack_from(f"<{len(phase)}h",audio,2*start)
    def at(t):
        k = bisect.bisect_left(phase,t)
        return x[k-1]+(x[k]-x[k-1])*(t-phase[k-1])/(phase[k]-phase[k-1])
    for i,t in enumerate(phase):
        edge = min(t-phase[0],phase[-1]-t)
        if edge<=1:
            continue
        # Keep at least one full cycle at each join. Read only the dry signal.
        mix = .30*weight*_ease((edge-1)/.75)
        v = x[i]+mix*(at(t+1)+at(t-1)-2*x[i])
        if wide and edge>2:
            # For rapid falls use two more dry cycles. At full strength
            # the five nonnegative weights are .20, .18, .24, .18, .20.
            outer = .40*weight*wide*_ease(edge-2)
            v += outer*(.5*(at(t+2)+at(t-2))-v)
        struct.pack_into("<h",audio,2*(start+i),round(v))


def _i_nasal_gain(audio, edge, duration, nasal_frames, midi, f2):
    """Retain some closure as the strong third harmonic leaves F2."""
    ms = RATE//1000
    f0 = 440*2**((midi-69)/12)
    room = _ease((155-abs(f2-3*f0))/85)*_ease((f0-600)/55)
    room *= _ease((duration-50*ms)/(20*ms))*_ease((nasal_frames-16*ms)/(8*ms))
    if not room:
        return 0
    x = struct.unpack_from(f"<{50*ms}h",audio,2*(edge-50*ms))
    body = sum(v*v for v in x[:20*ms])/(20*ms)
    tail = sum(v*v for v in x[-10*ms:])/(10*ms)
    if min(body,tail)<100**2:
        return 0
    depth = room*min(3.,max(0.,10*math.log10(body/tail)-4.5))
    return round(depth*255/4)


def _nasal_release(audio, start, frames, code):
    """Ease a second dip after the initial 16 ms link, entirely inside the nasal."""
    ms = RATE//1000
    if not code or frames<=20*ms:
        return
    span = min(frames,30*ms)
    x = struct.unpack_from(f"<{span}h",audio,2*start)
    early = sum(v*v for v in x[:6*ms])/(6*ms)
    middle = sum(v*v for v in x[12*ms:18*ms])/(6*ms)
    if min(early,middle)<100**2:
        return
    peak = code*4/255
    lift = min(peak*.75,10*math.log10(early/middle)-1.)
    if lift<=0:
        return
    lift *= _ease((span-20*ms)/(10*ms))
    weights = []
    for i in range(span):
        # Leave the attack alone and share the original gain budget.
        room = peak*(1-_ease(1-i/(16*ms-1)))
        shape = _ease((i-4*ms)/(11*ms))*_ease((span-1-i)/(span-1-15*ms))
        weights.append(min(room,lift*shape))
    _limit_entry_gain(x,weights,ceiling_pcm=32767)
    for i,(v,w) in enumerate(zip(x,weights)):
        struct.pack_into("<h",audio,2*(start+i),round(v*10**(w/20)))


def _shape_nasal_link(audio, edge, code, before, *, upper=0.):
    if not code:
        return
    ms = RATE//1000
    span = (20 if before else 16)*ms
    start = edge-span if before else edge
    x = struct.unpack_from(f"<{span}h",audio,2*start)
    # Reach the same bounded peak earlier when the high vowel loses energy.
    ramp = (span-1)*(1.-.45*upper) if before else span-1
    weights = [code*4/255*_ease((i if before else span-1-i)/ramp) for i in range(span)]
    _limit_entry_gain(x,weights,ceiling_pcm=32767)
    for i,(v,w) in enumerate(zip(x,weights)):
        struct.pack_into("<h",audio,2*(start+i),round(v*10**(w/20)))


def _limit_entry_gain(x, weights, *, ceiling_pcm=None):
    ms = RATE//1000
    peak = ceiling_pcm if ceiling_pcm is not None else min(32767,max(map(abs,x)))
    # A peak entering the last sample of the lift must not cancel
    # the entire attack. Limit gain in dB near each loud sample,
    # relaxing quadratically with distance (4 dB at one ms).
    ceiling = max(0.,max(weights))
    radius = math.ceil(ms*math.sqrt(ceiling/4))
    for j,v in enumerate(x[:len(weights)+radius]):
        if not v:
            continue
        room_db = max(0.,20*math.log10(peak/abs(v)))
        if room_db>=ceiling:
            continue
        for i in range(max(0,j-radius),min(len(weights),j+radius+1)):
            weights[i] = min(weights[i],room_db+4*((i-j)/ms)**2)


def _steady_s_entry(audio, start, duration, friction, period):
    """Reduce gain variation from pulse alignment while preserving a soft attack."""
    ms = RATE//1000
    weight = _ease((duration-45*ms)/(20*ms))*_ease((friction-10*ms)/(2*ms))
    weight *= _ease((24*ms-friction)/(6*ms))
    weight *= _ease((period-3*ms)/ms)*_ease((8*ms-period)/ms)
    if not weight:
        return
    x = struct.unpack_from(f"<{45*ms}h",audio,2*start)
    def power(a,b):
        return sum(v*v for v in x[a*ms:b*ms])/((b-a)*ms)
    head, attack, sustain, body = power(0,3),power(0,10),power(0,20),power(25,45)
    if min(head,attack,sustain,body)<100**2:
        return
    # Work outwards. A pulse crossing a window boundary changes the
    # power already delivered, so measure it before shaping the next span.
    gains = [0.]*(24*ms)
    for begin,end,tail,offset,limit in ((0,3,5,14.,4.),(3,10,13,5.8,2.),
                                        (10,15,18,3.6,2.),(15,20,24,2.3,2.)):
        power_now = sum(x[i]**2*10**(gains[i]/10) for i in range(end*ms))/(end*ms)
        error = 10*math.log10(body/power_now)-offset
        amount = weight*max(-limit,min(limit,error))
        for i in range(begin*ms,tail*ms):
            gains[i] += amount*_ease((i-begin*ms)/ms)*_ease((tail*ms-1-i)/((tail-end)*ms))
    _limit_entry_gain(x,gains)
    for i,gain in enumerate(gains):
        struct.pack_into("<h",audio,2*(start+i),round(x[i]*10**(gain/20)))


def _ease_s_voicing(audio, start, duration, friction, period=None, cycle_end=None):
    """Redistribute a steep first pulse after a short /s/ without moving it."""
    ms = RATE//1000
    room = _ease((duration-12*ms)/(8*ms))*_ease((friction-6*ms)/(2*ms))
    room *= _ease((16*ms-friction)/(4*ms))
    if not room:
        return
    block = 3*ms
    x = struct.unpack_from(f"<{3*block}h", audio, 2*start)
    head, pulse, body = (sum(v*v for v in x[k:k+block]) for k in (0,block,2*block))
    if min(head,pulse,body)<block*100**2:
        return
    # Ignore a single strong pulse followed by a weak vowel.
    depth = room*min(4.,max(0.,10*math.log10(min(pulse,body)/head)-12.))
    blend = target = 0.
    if period:
        # Use a pitch-relative window only where a 3 ms block misses
        # part of the opening cycle. Bends may have unequal periods.
        end = cycle_end if cycle_end is not None else 2*period
        blend = _ease((period-3*ms)/ms)*_ease((7*ms-period)/ms)
        blend *= _ease((duration-end)/(4*ms))
        if cycle_end is not None:
            second_period = end-period
            blend = min(blend,_ease((second_period-3*ms)/ms)*_ease((7*ms-second_period)/ms))
        if blend:
            cycles = struct.unpack_from(f"<{end}h",audio,2*start)
            first = sum(v*v for v in cycles[:period])
            second = sum(v*v for v in cycles[period:])
            if cycle_end is not None:
                second = second*period/(end-period)
            if first>=period*100**2 and second>first:
                target = room*min(3.,max(0.,10*math.log10(second/first)-8.))
    # When the next pulse changes width, carry a little more of the
    # displaced energy into the first pulse, bounded for large bends.
    stretch = min(.1,abs(cycle_end/period-2)) if cycle_end and period else 0.
    if not (depth or target):
        return
    peak = min(32767,max(map(abs,x)))
    scale = 1.
    weights = []
    for i,v in enumerate(x[:2*block]):
        lift = _ease(i/ms)*_ease((4*ms-i)/(1.5*ms))
        trim = _ease((i-3*ms)/ms)*_ease((6*ms-i)/(2*ms))
        # Removing the old trim alone can steepen the first 3 ms step.
        # Distribute part of its level change over the earlier samples.
        weight = depth*((1.+(.35+stretch)*blend)*lift-.45*(1.-blend)*trim)
        if target:
            broad = _ease(i/ms)*_ease((min(period,6*ms)-i)/(2*ms))
            weight = max(weight,blend*target*broad)
        if v and weight>0 and cycle_end is None:
            scale = min(scale,max(0.,20*math.log10(peak/abs(v)))/weight)
        weights.append(weight)
    if cycle_end is not None:
        _limit_entry_gain(x,weights)
    for i,(v,w) in enumerate(zip(x,weights)):
        gain = 10**(scale*w/20)
        struct.pack_into("<h",audio,2*(start+i),round(v*gain))


def _smooth_s_rise(audio, start, duration, *, curved=False, amount=1.):
    """Spread a remaining steep rise over the first 20 ms of voicing."""
    ms = RATE//1000
    strength = _ease((duration-20*ms)/(20*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{20*ms}h", audio, 2*start)
    early = sum(v*v for v in x[:5*ms])
    late = sum(v*v for v in x[5*ms:10*ms])
    if early < 5*ms*100**2 or late <= early:
        return
    rise = 10*math.log10(late/early)
    depth = strength*min(4., 1.3*max(0., rise-6.))
    if curved:
        # Keep the first breath intact and distribute the remaining rise
        # across the following cycles. Do not change oscillator phase.
        depth = strength*min(6., 1.15*max(0., rise-4.5))
    if not depth:
        return
    depth *= amount
    # Preserve initial air and let the existing level return before sustain.
    for i in range(5*ms//2, len(x)):
        attack = (i-4*ms)/(2.5*ms) if curved else (i-2.5*ms)/(4*ms)
        weight = _ease(attack)*_ease((len(x)-1-i)/(12*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*weight/20)))


def _resonance_ratio(hz, original, wider):
    """Match the magnitude of two pole pairs at the current fundamental."""
    angle = math.tau*hz/RATE
    cosine, sine = math.cos(angle), math.sin(angle)
    # Divide the denominator by exp(-j*angle) before taking its modulus.
    def response(pair):
        a,b,c = pair
        return c/math.hypot((1+b)*cosine-a, (1-b)*sine)
    return response(original)/response(wider)


def _short_s_curve(audio, start, duration):
    """Redistribute a short vowel's rise without touching the next closure."""
    ms = RATE//1000
    strength = _ease((duration-20*ms)/(5*ms))*_ease((40*ms-duration)/(6*ms))
    if not strength:
        return
    span = 15*ms
    x = struct.unpack_from(f"<{span}h", audio, 2*start)
    block = 5*ms
    head, mid, body = (sum(v*v for v in x[j:j+block]) for j in range(0,span,block))
    if min(head,mid,body)<block*100**2 or mid<=head:
        return
    # A strong early vowel needs a quieter entry. A weak one needs
    # support before its second block. Use only checkpoint-local PCM.
    lift = strength*max(-4.,min(2.5,10*math.log10(body/head)-10.))
    # When the first cycles are attenuated, keep the following cycles
    # from simply moving the same jump five milliseconds later.
    trim = strength*max(0.,min(3.5,10*math.log10(mid/head)-5.5-.65*min(0.,lift)))
    peak = max(map(abs,x))
    if peak>32767:
        return
    gains = []
    for i,v in enumerate(x):
        attack = _ease(i/ms)*_ease((7*ms-i)/(3*ms))
        center = _ease((i-4*ms)/(2*ms))*_ease((span-1-i)/(6*ms))
        if v and attack and lift>0:
            lift = min(lift,20*math.log10(peak/abs(v))/attack)
        gains.append((attack,center))
    for i,(attack,center) in enumerate(gains):
        gain = 10**((lift*attack-trim*center)/20)
        struct.pack_into("<h",audio,2*(start+i),round(x[i]*gain))


def _quick_dip(audio, edge, room):
    """Return a bounded centi-dB correction from the outgoing vowel only."""
    ms = RATE//1000
    strength = _ease((60*ms-room)/(10*ms))
    if not strength:
        return 0
    x = struct.unpack_from(f"<{20*ms}h",audio,2*(edge-20*ms))
    body = sum(v*v for v in x[:8*ms])/(8*ms)
    end = sum(v*v for v in x[-3*ms:])/(3*ms)
    if end < 100**2 or body <= end:
        return 0
    excess = max(0.,10*math.log10(body/end)-5.)
    return round(100*strength*min(2.5,.85*excess))


def _quick_gain(audio, start, code, *, arriving):
    """Meet at equal gain, with a soft ceiling for large samples."""
    if not code:
        return
    span = RATE*9//1000
    for i in range(span):
        pos = 2*(start+i)
        v, = struct.unpack_from("<h",audio,pos)
        t = (span-1-i if arriving else i)/(span-1)
        gain = 10**(code*_ease(t)/2000)
        value = v*gain/math.sqrt(1+(gain*gain-1)*(v/32768)**2)
        struct.pack_into("<h",audio,pos,round(value))


def _sweep_cut(audio, edge):
    """Centi-dB attenuation for a rising boundary, measured before the gate."""
    ms = RATE//1000
    def power(start,n):
        x = struct.unpack_from(f"<{n}h",audio,2*start)
        return sum(v*v for v in x)/n
    body = power(edge-72*ms,20*ms)
    end = power(edge-5*ms,5*ms)
    if body < 100**2 or end <= body:
        return 0
    return round(100*min(2.5,max(0.,10*math.log10(end/body)-1.75)))


def _sweep_lift(audio, edge):
    """Return a negative cut in centi-dB only for a deep voiced dip."""
    ms = RATE//1000
    samples = struct.unpack_from(f"<{90*ms}h",audio,2*(edge-90*ms))
    body = sum(x*x for x in samples[:20*ms])/(20*ms)
    end = sum(x*x for x in samples[-5*ms:])/(5*ms)
    if end < 100**2 or body <= end:
        return 0
    return -round(100*min(3.,max(0.,10*math.log10(body/end)-2.5)))


def _sweep_sample(v,gain):
    if gain<=1:
        return round(v*gain)
    return round(v*gain/math.sqrt(1+(gain*gain-1)*(v/32768)**2))


def _bridge_sweep_dip(audio, edge, interval):
    """Fill a local trough only if the rising vowel has recovered by the gate."""
    hop = RATE*2//1000
    samples = struct.unpack_from(f"<{16*hop}h",audio,2*(edge-16*hop))
    power = [sum(v*v for v in samples[k:k+2*hop])/(2*hop)
             for k in range(0,15*hop,hop)]
    left = sum(power[:5])/5
    right = power[-1]
    floor = min(left,right)
    if min(power)<100**2:
        return
    depth = _ease((interval-800)/400)
    boosts = [0.]*17
    for k in range(5,15):
        if power[k-1]<floor:
            loss = 10*math.log10(floor/power[k-1])
            boosts[k] = depth*min(3.,max(0.,loss-1.))
    # Smooth the measured envelope before interpolating between window centers.
    gain_db = [0.]+[(boosts[k-1]+2*boosts[k]+boosts[k+1])/4 for k in range(1,16)]+[0.]
    for k in range(3,16):
        a,b = gain_db[k:k+2]
        if a or b:
            for i in range(hop):
                j = k*hop+i
                gain = 10**((a+(b-a)*_ease(i/hop))/20)
                v = _sweep_sample(samples[j],gain)
                struct.pack_into("<h",audio,2*(edge-16*hop+j),v)


def _sweep_hops(interval,glide,duration):
    """Extend the 40 ms window into a long descent, in 2 ms steps."""
    hop = RATE*2//1000
    room = min(36,glide//hop,(duration-32*(RATE//1000))//hop)
    return 20+round(max(0,room-20)*_ease((-interval-400)/800))


def _ease_swept_peak(audio, edge, code=0, *, hops=20):
    """Reduce excess power inside a connected vowel sweep, before the new gate."""
    ms = RATE//1000
    hop = 2*ms
    span = hops*hop
    # Place the reference 12 ms before the start of the correction.
    count = span+32*ms
    samples = struct.unpack_from(f"<{count}h",audio,2*(edge-count))
    body = sum(x*x for x in samples[:20*ms])/(20*ms)
    if body < 100**2:
        return
    cuts = [0.]*(hops+1)
    for k in range(2,hops-1):
        start = (14+k)*hop
        power = sum(x*x for x in samples[start:start+4*hop])/(4*hop)
        if power>body:
            cuts[k] = min(4.,max(0.,10*math.log10(power/body)-1.75))
    for i in range(span):
        k,j = divmod(i,hop)
        cut = cuts[k]+(cuts[k+1]-cuts[k])*_ease(j/hop)
        if cut or code:
            mix = _ease((span-i-1)/(6*ms))
            gain = 10**(-(cut*mix+code*.01*(1-mix))/20)
            struct.pack_into("<h",audio,2*(edge-span+i),_sweep_sample(samples[32*ms+i],gain))


def _balance_gap_end(audio, edge, strength):
    """Keep short pre-rest vowel decays near the measured 10 ms release level."""
    ms = RATE//1000
    # The final 5 ms alone can contain less than a cycle in the low register.
    x = struct.unpack_from(f"<{60*ms}h", audio, 2*(edge-60*ms))
    body = sum(v*v for v in x[:40*ms])/(40*ms)
    tail = sum(v*v for v in x[-10*ms:])/(10*ms)
    if body < 100**2 or tail < 16**2 or tail >= body:
        return
    delta = 10*math.log10(body/tail)-8.75
    db = strength*math.copysign(min(1.5, max(0., abs(delta)-.35)), delta)
    if not db:
        return
    # Reach the target at the beginning of the measured interval. The
    # existing taper and its final zero sample remain inside the vowel gate.
    for i in range(20*ms):
        gain = 10**(db*_ease(i/(10*ms))/20)
        value = x[40*ms+i]
        value *= gain/math.sqrt(1+max(0.,gain*gain-1)*(value/32768)**2)
        struct.pack_into("<h", audio, 2*(edge-20*ms+i), round(value))


def _shape_gap_tail(audio, edge, strength, hz):
    """Redistribute energy within the last 10 ms, keeping the taper endpoints."""
    half = RATE//200
    # Avoid tracking individual cycles. Fade in from two to 2.5 cycles per bin.
    depth = strength * _ease((hz-400)/100)
    if not depth:
        return
    offset = 2*(edge-2*half)
    x = struct.unpack_from(f"<{2*half}h", audio, offset)
    a, b = (sum(v*v for v in part) for part in (x[:half], x[half:]))
    if b < half*16**2 or a <= b:
        return
    # A quarter of the preceding RMS is a listening-test target, with a
    # 0.75 dB tolerance. Transfer equal energy between the two halves.
    ratio = b/a
    tolerance = 10**(.75/10)
    target = min(max(ratio, 1/(16*tolerance)), tolerance/16)
    if ratio == target:
        return
    # A smooth dB limit gives similar corrections at similar decay ratios,
    # even when individual harmonics peak at different points of the taper.
    correction = .70*math.tanh(10*math.log10(target/ratio)/.70)
    desired = ratio*10**(depth*correction/10)
    transfer = (desired*a-b)/(1+desired)
    ramp = RATE//1600
    shape = [_ease(min(i,half-1-i)/ramp) for i in range(half)]
    wa, wb = (sum(v*v*w for v,w in zip(part,shape)) for part in (x[:half],x[half:]))
    # Bound peak gain and attenuation to 1.5 dB, including sparse waveforms.
    if not wa or not wb:
        return
    limit = 10**.15
    transfer = min(transfer, wa*(1-1/limit), wb*(limit-1))
    transfer = max(transfer, -wa*(limit-1), -wb*(1-1/limit))
    out = [round(v*math.sqrt(1+scale*w))
           for part,scale in ((x[:half],-transfer/wa),(x[half:],transfer/wb))
           for v,w in zip(part,shape)]
    if min(out) >= -32768 and max(out) <= 32767:
        struct.pack_into(f"<{2*half}h", audio, offset, *out)


def _quiet_closure(audio, edge, tail):
    """Limit strong residual ringing relative to this vowel, never lift quiet endings."""
    ms = RATE//1000
    def energy(at, count):
        samples = struct.unpack_from(f"<{count}h", audio, 2*at)
        return sum(x*x for x in samples)/count
    body = energy(edge-48*ms, 24*ms)
    ring = energy(edge, 2*ms)
    if body < 100**2 or ring < 16**2:
        return
    # A smooth knee avoids a gain step as a held note changes length.
    excess = 10*math.log10(ring/body)+28
    if excess <= 0:
        return
    depth = min(4., excess)*_ease(excess/2)
    for frame in range(edge-10*ms, edge+tail):
        gain = 10**(-depth*_ease((frame-edge+10*ms)/(10*ms))/20)
        value, = struct.unpack_from("<h", audio, 2*frame)
        struct.pack_into("<h", audio, 2*frame, round(value*gain))


def _balance_vowel_end(audio, edge, tail, depth):
    """Bound extreme changes in the last 5 ms relative to the same vowel."""
    ms = RATE//1000
    def power(at):
        samples = struct.unpack_from(f"<{5*ms}h",audio,2*at)
        return sum(x*x for x in samples)/(5*ms)
    body,end = power(edge-50*ms),power(edge-5*ms)
    if body < 100**2 or end < 16**2 or end >= body:
        return
    delta = 10*math.log10(body/end)-23
    db = depth*math.copysign(min(2.5,max(0.,abs(delta)-.75)),delta)
    if not db:
        return
    for frame in range(edge-14*ms,edge+tail):
        gain = 10**(db*_ease((frame-edge+14*ms)/(10*ms))/20)
        v, = struct.unpack_from("<h",audio,2*frame)
        value = v*gain/math.sqrt(1+(max(1.,gain*gain)-1)*(v/32768)**2)
        struct.pack_into("<h",audio,2*frame,round(value))


def _quick_recovery(audio, start, room, duration):
    """Ease a local overshoot after a short vowel, without lifting quiet PCM."""
    ms = RATE//1000
    strength = _ease((60*ms-room)/(10*ms))*_ease((duration-60*ms)/(10*ms))
    if not strength:
        return
    hop = 2*ms
    samples = struct.unpack_from(f"<{16*hop}h",audio,2*start)
    energy = [sum(v*v for v in samples[k:k+2*hop])/(2*hop)
              for k in range(0,15*hop,hop)]
    cuts = [0.]*16
    for i in range(3,12):
        floor = min(energy[i+1:i+5])
        if floor >= 100**2 and energy[i] > floor:
            drop = 10*math.log10(energy[i]/floor)
            cuts[i+1] = strength*min(1.6,.8*max(0.,drop-.25))
    # Ease the gain in dB between window centers. Never extend into the release.
    for k in range(1,14):
        a,b = [(cuts[j-1]+2*cuts[j]+cuts[j+1])/4 for j in (k,k+1)]
        if a or b:
            for i in range(hop):
                frame = k*hop+i
                gain = 10**(-(a+(b-a)*_ease(i/hop))/20)
                struct.pack_into("<h",audio,2*(start+frame),round(samples[frame]*gain))


def _support_before_s(audio, edge, duration, consonant_frames, *, front=False, brief=False, open_vowel=False):
    """Ease a steep loss of voicing before a separate /s/ without moving it."""
    ms = RATE//1000
    room = _ease((duration-20*ms)/(5*ms))*_ease((50*ms-duration)/(10*ms))
    if front:
        room += _ease((duration-50*ms)/(25*ms))
    if open_vowel:
        room += _ease((duration-100*ms)/(40*ms))
    # Read only the first 3 ms of hiss. A longer /i/ can bridge a
    # short anticipation without changing the noise or the next vowel.
    minimum = 6 if brief and front and duration>50*ms else 9
    room *= _ease((consonant_frames-minimum*ms)/(3*ms))
    if not room:
        return
    block = 3*ms
    x = struct.unpack_from(f"<{3*block}h",audio,2*(edge-3*block))
    early,mid,late = (sum(v*v for v in x[i:i+block]) for i in range(0,len(x),block))
    if not early>mid>late or late<block*80**2:
        return
    # Use the release's own slope, leaving already gentle tails alone.
    onset = struct.unpack_from(f"<{block}h",audio,2*edge)
    hiss = sum(v*v for v in onset)
    if hiss<=late:
        return
    slope = 10*math.log10(mid/late)-5.
    if open_vowel and duration>100*ms:
        # A long open vowel can lose most of its energy one window
        # earlier. Leave small differences at the noise boundary alone.
        slope = max(slope,10*math.log10(early/late)-9.)
        room *= _ease((10*math.log10(hiss/late)-.5)/1.5)
    depth = room*min(5.,10*math.log10(hiss/late),max(0.,slope))
    if not depth:
        return
    weights = [_ease(i/(4*ms))*_ease((2*block-1-i)/ms) for i in range(2*block)]
    peak = min(32767,max(map(abs,x)))
    for v,w in zip(x[block:],weights):
        if v and w:
            depth = min(depth,max(0.,20*math.log10(peak/abs(v)))/w)
    for i,(v,w) in enumerate(zip(x[block:],weights)):
        struct.pack_into("<h",audio,2*(edge-2*block+i),round(v*10**(depth*w/20)))


def _balance_s_release(audio, edge, span, duration):
    """Soften excess friction over a quiet vowel onset, without changing the vowel."""
    window = RATE//1000
    weight = _ease((duration-window)/(2*window))*_ease((span-window)/(2*window))
    if not weight:
        return
    left, right = (struct.unpack_from(f"<{window}h", audio, 2*i) for i in (edge-window, edge))
    excess = 10*math.log10((1+sum(v*v for v in left))/(1+sum(v*v for v in right)))-3.
    if excess <= 0:
        return
    # Cap attenuation and leave the final sample unchanged at the checkpoint.
    depth = weight*10*math.tanh(excess/10)
    for i in range(span-1):
        gain = _ease(i/(span-window))*_ease((span-1-i)/6)
        offset = 2*(edge-span+i)
        value, = struct.unpack_from("<h", audio, offset)
        struct.pack_into("<h", audio, offset, round(value*10**(-depth*gain/20)))


def _voiced_period(body, lag):
    mean = sum(body)/len(body)
    centered = [v-mean for v in body]
    a, b = centered[:-lag], centered[lag:]
    norm = math.sqrt(sum(v*v for v in a)*sum(v*v for v in b))
    corr = sum(v*w for v, w in zip(a, b))/norm if norm else 0.
    return centered, corr


def _trim_air_i(audio, start, duration, phrase_gain, hz):
    """Keep short periodic /i/ after an air release from masking adjacent notes."""
    ms = RATE//1000
    weight = (_ease((duration-20*ms)/(10*ms))*_ease((70*ms-duration)/(20*ms))
              *_ease((420.-hz)/85.))
    if not weight:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*start)
    # Leave the incoming noise and the next closure out of the estimate.
    body = x[6*ms:min(duration-6*ms, 36*ms)]
    lag = round(RATE/hz)
    if len(body) < 3*lag:
        return
    centered, correlation = _voiced_period(body, lag)
    weight *= _ease((correlation-.45)/.35)*_ease((len(body)-3*lag)/lag)
    if not weight:
        return
    level = math.sqrt(sum(v*v for v in centered)/len(centered))
    excess = 20*math.log10(level/(32768*phrase_gain))+13.5
    if excess <= 0:
        return
    cut = min(3., excess)*weight*_ease(excess/.6)
    for i, v in enumerate(x):
        envelope = _ease(min(i, duration-1-i)/(6*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(v*10**(-cut*envelope/20)))


def _support_brief_i(audio, start, duration, phrase_gain, *, hz=None, after_b=True):
    """Lift a weak /i/ before a voiceless gate without retuning it."""
    ms = RATE//1000
    room = _ease((duration-16*ms)/(14*ms))*_ease((80*ms-duration)/(30*ms))
    if not room:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*start)
    # Measure the vowel before the excitation tapers into the closure.
    body = x[2*ms:min(duration//2, 30*ms)]
    power = sum(v*v for v in body)/len(body)

    def lift(energy, limit):
        if energy < 100**2:
            return 0.
        deficit = 20*math.log10(32768*phrase_gain/math.sqrt(energy))-13.5
        return min(limit, max(0., deficit))*room*_ease((deficit-.25)/.75)

    gain = lift(power, 5.) if after_b else 0.
    if hz is not None and hz > 440:
        # Skip consonant noise. Require at least three periods in the
        # measurement and a stable waveform one fundamental period apart.
        lag = max(1, round(RATE/hz))
        core = x[8*ms:min(duration*3//5, 30*ms)]
        if len(core) >= 3*lag:
            centered, corr = _voiced_period(core, lag)
            # A single overtone also repeats at the note period. Require
            # a measurable fundamental before lifting a high harmonic alone.
            step = math.tau*hz/RATE
            fundamental = math.hypot(sum(v*math.cos(step*k) for k, v in enumerate(centered)),
                                     sum(v*math.sin(step*k) for k, v in enumerate(centered)))
            share = 2*fundamental**2/max(1., len(core)*sum(v*v for v in centered))
            confidence = (_ease((corr-.70)/.23)*_ease((len(core)-3*lag)/lag)
                          *_ease((share-.02)/.06))
            # Interpolate the two gains rather than applying them in series.
            strength = confidence*_ease((hz-440.)/80.)
            extra = lift(sum(v*v for v in core)/len(core), 8.5)
            gain += strength*max(0., extra-gain)
    if not gain:
        return
    gain = min(gain, 20*math.log10(32767/max(map(abs, x))))
    if gain <= 0:
        return
    for k, value in enumerate(x):
        weight = _ease(min(k, duration-1-k)/(5*ms))
        struct.pack_into("<h", audio, 2*(start+k), round(value*10**(gain*weight/20)))


def _settle_entry(audio, start, duration, *, brief=False, after_b=False):
    """Ease only an early excess above the following vowel body."""
    ms = RATE//1000
    weight = _ease((duration-100*ms)/(25*ms))
    # Move the reference window clear of the next closure on short nuclei.
    # At 125 ms this is exactly the original 50–80 ms measurement.
    if after_b:
        # Voicing continues through /b/. The opening peak comes earlier
        # than after a breathy consonant, before the regular 8–28 ms probe.
        weight = _ease((duration-80*ms)/(30*ms))
        body_start, body_end, end = 24*ms, 60*ms, 22*ms
    elif brief and duration < 125*ms:
        blend = _ease((duration-90*ms)/(35*ms))
        weight = _ease((duration-70*ms)/(20*ms))
        body_start = 40*ms+round(10*ms*blend)
        body_end = 62*ms+round(18*ms*blend)
        end = 40*ms+round(20*ms*blend)
    else:
        body_start, body_end, end = 50*ms, 80*ms, 60*ms
    if not weight:
        return
    x = struct.unpack_from(f"<{body_end}h", audio, 2*start)
    attack = x[:10*ms] if after_b else x[8*ms:28*ms]
    early = sum(v*v for v in attack)/len(attack)
    body = sum(v*v for v in x[body_start:])/(body_end-body_start)
    if not body or early <= body:
        return
    excess = 10*math.log10(early/body)-(.6 if after_b else 1.)
    if excess <= 0:
        return
    depth = weight*min(2.25, .85*excess)*_ease(excess/.5)
    rise, hold = (2*ms, 8*ms) if after_b else (10*ms, 20*ms)
    for i in range(end):
        envelope = _ease(min(i/rise, (end-1-i)/(end-hold)))
        value = round(x[i]*10**(-depth*envelope/20))
        struct.pack_into("<h", audio, 2*(start+i), value)


def _ease_air_handoff(audio, start, air_frames):
    """Fill a dip between residual air and the first voiced cycles."""
    ms = RATE//1000
    strength = _ease((air_frames-9*ms)/(3*ms))
    if not strength:
        return
    span = 3*ms
    x = struct.unpack_from(f"<{3*span}h", audio, 2*start)
    first, middle, last = [sum(v*v for v in x[i:i+span])/span for i in range(0, len(x), span)]
    floor = min(first, last)
    if middle < 100**2 or middle >= floor:
        return
    dip = 10*math.log10(floor/middle)
    gain = strength*_ease(dip-1.)*min(2.5, .85*dip, 20*math.log10(32767/max(map(abs, x))))
    if gain <= 0:
        return
    # The vowel owns the whole envelope, including when resumed without
    # the preceding consonant. Do not feed the gain back into the tract.
    for i, v in enumerate(x):
        weight = _ease((min(i, len(x)-1-i)-1.5*ms)/(2*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(v*10**(weight*gain/20)))


def _balance_air_valley(audio, start, air_frames, cycles=2.):
    """Support sustained dips across the second and third 3 ms windows."""
    ms = RATE//1000
    strength = _ease((air_frames-9*ms)/(3*ms))
    # The 6 ms centre can fall between two pulses. Require one complete
    # cycle and fade in until each 3 ms bin spans a cycle on average.
    strength *= _ease(cycles-1.)
    if not strength:
        return
    span = 3*ms
    x = struct.unpack_from(f"<{4*span}h", audio, 2*start)
    first, left, right, last = [sum(v*v for v in x[i:i+span])/span
                                for i in range(0, len(x), span)]
    # Require both windows below both shoulders. A single low phase of
    # a glottal cycle or a quiet gate must not trigger a level boost.
    floor = min(first, last)
    if min(left, right) < 100**2 or max(left, right) >= floor:
        return
    dip = 10*math.log10(floor/max(left, right))
    gain = strength*_ease((dip-.5)/1.5)*min(2., .8*dip, 20*math.log10(32767/max(map(abs, x))))
    if gain <= 0:
        return
    for i, v in enumerate(x):
        weight = _ease((min(i, len(x)-1-i)-ms)/(2.5*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(v*10**(weight*gain/20)))


def _palatal_i_level(audio, start, duration, steady):
    """Lower a measured peak inside /i/ without moving the initial air release."""
    ms = RATE//1000
    span = min(75*ms, steady)
    strength = _ease((duration-75*ms)/(15*ms))*_ease((span-60*ms)/(15*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{span}h", audio, 2*start)
    early = sum(v*v for v in x[12*ms:30*ms])/(18*ms)
    body = sum(v*v for v in x[45*ms:])/(span-45*ms)
    if body < 100**2 or early <= body:
        return
    depth = strength*min(2.5, 10*math.log10(early/body)-.6)
    if depth <= 0:
        return
    for i in range(9*ms, 45*ms):
        weight = _ease((i-9*ms)/(6*ms))*_ease((45*ms-1-i)/(18*ms))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*weight/20)))


def _palatal_rise(audio, start, duration):
    """Tame an early peak as the front resonance opens into a close vowel."""
    ms = RATE//1000
    weight = _ease((duration-100*ms)/(25*ms))
    if not weight:
        return
    x = struct.unpack_from(f"<{48*ms}h", audio, 2*start)
    peak = sum(v*v for v in x[10*ms:22*ms])/(12*ms)
    body = sum(v*v for v in x[32*ms:])/(16*ms)
    if body <= 100**2 or peak <= body:
        return
    excess = 10*math.log10(peak/body)-.45
    if excess <= 0:
        return
    depth = weight*min(3., excess)*_ease(excess/.6)
    for i in range(32*ms):
        shape = _ease(min(i/(10*ms), (32*ms-1-i)/(15*ms)))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*shape/20)))


def _balance_syllable(audio, start, edge, end, symbol):
    """Match the breath to 30–80 ms of the vowel without feeding gain into state."""
    length = edge-start
    weight = _ease((RATE*.100-length)/(RATE*.020))*_ease((end-edge-RATE*.080)/(RATE*.020))
    if not weight:
        return
    def power(offset, count):
        values = struct.unpack_from(f"<{count}h", audio, 2*offset)
        return sum(v*v for v in values)/count

    jet = power(start, min(RATE*45//1000, length-RATE*15//1000))
    body = power(edge+RATE*30//1000, RATE*50//1000)
    if not jet or not body:
        return
    target = {"h": -12.8, "ç": -13., "ɸ": -14.7}[symbol]
    correction = 1.5*math.tanh((target-10*math.log10(jet/body))/1.5)
    _balance_jet(audio, start, length, 1., 10**(.8*weight*correction/10))


def _carry_lift(audio, end, midi, interval, first, *, upper=False, deep=False, length=LEGATO_FRAMES):
    """Compare three cycles at each end of the actual marked glide."""
    left = 440*2**((midi-69)/12)
    right = left*2**(interval/1200)
    if upper:
        # The fundamental leaves the first resonance of a close vowel.
        weight = (_ease((430-first)/50)*_ease((right-first-25)/40)
                  * _ease((first*1.65-right)/70)*_ease((right-left)/50)
                  * _ease((left-first*.68)/70))
    else:
        weight = _ease((first*.82-max(left, right))/60)*_ease((min(left, right)-100)/40)
    if not weight:
        return 0.

    def energy(at, hz):
        n = round(3*RATE/hz)
        x = struct.unpack_from(f"<{n}h", audio, 2*at)
        return sum(v*v*(1-math.cos(math.tau*i/n)) for i, v in enumerate(x))/n

    before = energy(end-length, left)
    after = energy(end-round(3*RATE/right), right)
    if min(before, after) < 100**2:
        return 0.
    drop = 10*math.log10(before/after)
    if upper:
        base = weight*min(2.75, .85*max(0., drop-.35))*_ease((drop-.8)/.8)
        if deep and drop > 4:
            # Restrict the extra support to crossings of the first resonance.
            crossing = _ease((first*1.85-right)/80)*_ease((first*1.25-left)/60)
            crossing *= _ease((left-first*.72)/70)*_ease((right-first-40)/50)
            extra = .9*(drop-4)*_ease((drop-4)/1.5)
            return min(8.5, base+crossing*extra*_ease(weight/.55))
        return base
    return weight*min(1.25, .85*max(0., drop-.25))*_ease((drop-.4)/.5)


def _apply_lift(audio, start, length, gain, rising):
    if not gain or length < 2:
        return
    knee = 5200 if gain <= 1.25 else gain*4200
    for i in range(length):
        t = i/(length-1)
        offset = 2*(start+i)
        value, = struct.unpack_from("<h", audio, offset)
        # Leave headroom at peaks without changing the oscillator or its follower.
        headroom = _ease((32767-abs(value))/knee)
        scale = 10**(gain*headroom*_ease(t if rising else 1-t)/20)
        struct.pack_into("<h", audio, offset, round(value*scale))


def _deep_lift(audio, start, length, gain, rising, *, sustain=0.):
    """Hold extra support through the arrival and follow the slower recovery."""
    if length < 2:
        return
    amount = _ease((gain-2.75)/2.5)
    fade = min(length//3, RATE*35//1000)
    sustained = _ease((length-RATE*.075)/(RATE*.075))
    for i in range(length):
        if rising:
            plain = _ease(i/(length-1))
            # Keep the gain envelope aligned with the pitch trajectory.
            position = i if length == LEGATO_FRAMES else i*LEGATO_FRAMES/length
            shaped = _ease((position-384)/1728)
        else:
            plain = 1-_ease(i/max(1, min(length*4//5, RATE*66//1000)-1))
            shaped = (1-.35*_ease(i/(RATE*.060)))*_ease((length-1-i)/max(1, fade))
            # A held note has no imminent closure to mask a fast gain return.
            shaped += sustained*(1-_ease(i/(length-1))-shaped)
        offset = 2*(start+i)
        value, = struct.unpack_from("<h", audio, offset)
        boost = gain*(plain+amount*(shaped-plain))
        if sustain:
            # Keep the arrival supported while the tract is still on /i/.
            # Return to unity before the next vowel or checkpoint.
            held = (1-.22*_ease(i/(length-1)))*_ease((.90*(length-1)-i)/(.32*length))
            if length > RATE*.110:
                # A long /i/ already gains power as the follower recovers.
                # Relax support throughout that recovery, not in one late dip.
                mix = _ease((length-.110*RATE)/(.050*RATE))
                t = i/(length-1)
                relaxed = (1-t)**2*(1+2*t)*_ease((1-t)/.25)
                held += mix*(relaxed-held)
            boost += sustain*(gain*held-boost)
        struct.pack_into("<h", audio, offset, _limited_lift(value, boost))


def _limited_lift(value, boost):
    """Limit only the added signal, preserving the unmodified sample."""
    extra = abs(value)*(10**(boost/20)-1)
    room = max(0, 32767-abs(value))
    if room and extra > .7*room:
        extra = room*(.7+.3*math.tanh((extra/room-.7)/.3))
    delta = round(extra) if room else 0
    return value+(delta if value > 0 else -delta)


def _balance_carry(audio, end, length):
    """Reduce short excursions inside a marked glide, preserving its level trend."""
    span = RATE*8//1000
    if length < 3*span:
        return
    start = end-length
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    energy = [0]
    for v in x:
        energy.append(energy[-1]+v*v)

    def level(i):
        return 10*math.log10(1+(energy[i+span]-energy[i])/span)

    # Match the trend between the two ends in dB. Keep quiet gates quiet.
    left, right = level(0), level(length-span)
    if min(left, right) < 40:
        return
    ceiling = min(2., 20*math.log10(32767/max(map(abs, x))))
    steps = length-span
    gains = [0.]
    excursion = 0.
    for i in range(steps+1):
        deviation = left+(right-left)*i/steps-level(i)
        excursion = max(excursion, abs(deviation))
        amount = math.copysign(max(0., abs(deviation)-.2), deviation)
        gains.append(gains[-1]+max(-2., min(ceiling, amount)))
    # Ignore sub-dB ripple and ease into correction for larger excursions.
    strength = _ease((excursion-1.)/.6)
    if not strength:
        return
    # Smooth the gain itself over 4 ms and return to unity before the checkpoint.
    radius = span//4
    for i in range(1, length-1):
        center = i-span//2
        lo, hi = max(0, center-radius), min(steps+1, center+radius+1)
        if hi > lo:
            weight = _ease(min(i, length-1-i)/span)
            gain = strength*weight*(gains[hi]-gains[lo])/(hi-lo)
            struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(gain/20)))


def _smooth_rise(audio, end, length, strength, *, support=False, crest=False, minimum_ms=32):
    """Ease residual short peaks and dips without flattening the overall crescendo."""
    ms = RATE//1000
    if length < minimum_ms*ms or strength <= 0:
        return
    start = end-length
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    # Sample a tapered energy envelope every millisecond. A rectangular
    # window counts partial cycles differently as the pitch moves.
    width = 10*ms
    window = [1-math.cos(math.tau*k/width) for k in range(width)]
    steps = (length-width)//ms
    def level(i):
        at = round(i*(length-width)/steps)
        return 10*math.log10(1+sum(v*v*w for v,w in zip(x[at:at+width], window))/width)
    levels = [level(i) for i in range(steps+1)]
    if min(levels) < 40:
        return
    ceiling = min(4. if support else 1., 20*math.log10(32767/max(map(abs, x))))
    if support and ceiling <= 0:
        return
    gains = []
    # The quieter endpoint can be far below the other one on high vowels.
    # Only trim a crest that also exceeds the louder endpoint.
    reference = max(levels[0],levels[-1])
    for i, value in enumerate(levels):
        trend = levels[0]+(levels[-1]-levels[0])*i/steps
        if support:
            lift = max(0., min(ceiling, trend-value-.75))
            cut = min(4., max(0., value-reference-1.25)) if crest else 0.
            gains.append(lift-cut)
        else:
            gains.append(max(-1., min(ceiling, trend-value)))
    if support:
        gains = [sum(gains[max(0,i-3):i+4])/7 for i in range(steps+1)]
    for i in range(width//2, length-width//2):
        t = (i-width//2)*steps/(length-width)
        k = int(t)
        gain = gains[k]+(gains[k+1]-gains[k])*(t-k)
        if support:
            gain *= _ease(min(t,steps-t)/4)
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(strength*gain/20)))


def _settle_short_fall(audio, start, duration, cents, gap):
    """Tame a brief landing peak before the final vowel fades."""
    ms = RATE//1000
    strength = (_ease((-cents-200)/300)*_ease((duration/ms-72)/14)
                *_ease((200-duration/ms)/48)*_ease(gap/(12*ms)))
    if not strength:
        return
    # The phrase release can start halfway through this gate. Measure
    # a 12 ms reference just inside it, never in the fading tail.
    end = min(duration//2, 56*ms)
    x = struct.unpack_from(f"<{end}h", audio, 2*start)
    width = 12*ms

    def db(center):
        window = x[center-width//2:center+width//2]
        return 10*math.log10(1+sum(v*v for v in window)/width)

    ref = end-width//2
    peak, at = max((db(i), i) for i in range(14*ms, ref-6*ms, 2*ms))
    cut = strength*min(1.5, max(0., peak-db(ref)-.25))
    if not cut:
        return
    # Keep the marked onset, the reference center and the release intact.
    for i in range(6*ms, ref):
        weight = _ease(min((i-6*ms)/(at-6*ms), (ref-i)/(ref-at)))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-cut*weight/20)))


def _settle_slide(audio, start, duration, cents):
    """Limit excess energy on landing without flattening the reattack dip."""
    ms = RATE//1000
    if duration < 200*ms or abs(cents) <= 200:
        return
    x = struct.unpack_from(f"<{144*ms}h", audio, 2*start)

    def level(t):
        window = x[(t-6)*ms:(t+6)*ms]
        return 10*math.log10(1+sum(v*v for v in window)/len(window))

    # The late reference lies past the longest pitch ramp and before
    # vibrato onset. Reject an isolated weak cycle with a median.
    body = sorted(level(t) for t in (90, 102, 114, 126, 138))[2]
    strength = _ease((duration/ms-200)/80)*_ease((abs(cents)-200)/400)
    excess = [min(2.25, max(0., level(t)-body-.4)) for t in range(16, 85, 4)]
    if not any(excess):
        return
    gains = [0.]+[(a+2*b+c)/4 for a, b, c in zip(excess, excess[1:], excess[2:])]+[0.]
    for i in range(16*ms, 84*ms):
        k, offset = divmod(i-16*ms, 4*ms)
        depth = gains[k]+(gains[k+1]-gains[k])*_ease(offset/(4*ms))
        sample = round(x[i]*10**(-strength*depth/20))
        struct.pack_into("<h", audio, 2*(start+i), sample)


def _ease_voiced_rise(audio, start, duration, air, *, gradual=False):
    """Spread a steep first voiced step without lifting aspiration."""
    ms = RATE//1000
    strength = _ease((duration-50*ms)/(30*ms))*_ease((air-6*ms)/(2*ms))*_ease((15*ms-air)/(3*ms))
    if not strength:
        return
    # Let voicing settle over several more cycles on sustained vowels.
    # Reserve the final 24 ms for a possible pre-stop closure.
    span = min(64*ms, duration-24*ms) if gradual else 36*ms
    # The reference can extend beyond the gain envelope on short notes.
    x = struct.unpack_from(f"<{max(span, 32*ms)}h", audio, 2*start)
    first, second, body = (sum(v*v for v in x[i*ms:(i+8)*ms]) for i in (0, 8, 24))
    if min(first, second, body) < 8*ms*100**2:
        return
    rise = 10*math.log10(second/first)
    # Keep growing entries intact when the second window is still soft.
    room = 10*math.log10(second/body)+2.5
    depth = strength*min(2.5, .75*(rise-4.5), room)
    if depth <= 0:
        return
    for i in range(6*ms, span):
        weight = _ease(min((i-6*ms)/(4*ms), (span-1-i)/(span-15*ms)))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(-depth*weight/20)))


def _prepare_stop_closure(audio, end):
    """Spread a late vowel cutoff over the approach to an unvoiced stop."""
    ms = RATE//1000
    span = 24*ms
    offset = 2*(end-span)
    x = struct.unpack_from(f"<{span}h", audio, offset)
    # Compare equal windows. A vowel already fading by 5 dB needs no help.
    body = sum(v*v for v in x[:8*ms])
    late = sum(v*v for v in x[12*ms:20*ms])
    drop = 10*math.log10(max(1, body)/max(1, late))
    depth = 3.0*_ease((5.-drop)/4.)
    if not depth:
        return
    # Peak attenuation 7 ms before closure. Ease back to unity at the
    # boundary to preserve the filter tail and the following burst exactly.
    for i, v in enumerate(x):
        weight = _ease(min(i/(17*ms), (span-1-i)/(7*ms)))
        struct.pack_into("<h", audio, offset+2*i, round(v*10**(-depth*weight/20.)))


def _level_phrase_vowel(audio, start, length):
    """Moderate outlying vowel bodies without moving attacks or releases."""
    ms = RATE//1000
    # Fit the entire measurement inside the existing phrase lookahead.
    strength = _ease((length-45*ms)/(45*ms))*_ease((PHRASE_END-length)/(60*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    quarter = length//4
    body = x[quarter:length-quarter]
    power = sum(v*v for v in body)/len(body)
    # The example's 24k tanh output has a nominal sung body near -13 dBFS.
    # Leave soft material, ordinary accents and long swells alone.
    level = 10*math.log10(max(1., power)/32768**2)
    error = -13.-level
    amount = strength*_ease((level+24)/6.)*min(1.1, .55*max(0., abs(error)-.75))
    if not amount:
        return
    gain = math.copysign(amount, error)
    if gain > 0:
        gain = min(gain, max(0., 20*math.log10(32767/max(map(abs, x)))))
    guard = 8*ms
    for i in range(guard, length-guard):
        envelope = _ease((min(i, length-1-i)-guard)/(quarter-guard))
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(gain*envelope/20)))


def _level_brief_nasal(audio, start, length, interval, cycles=0.):
    """Soften a steep level change inside a short voiced pitch sweep."""
    ms = RATE//1000
    onset = _ease((length-5*ms)/(4*ms))
    # A high descent can fit two pulses in just 5 ms. Avoid inferring
    # a crescendo from fractions of one pulse at lower pitches.
    cycle_weight = _ease((cycles-1.25)/1.)*_ease((length-3*ms)/(2*ms))
    strength = _ease((18*ms-length)/(4*ms))*_ease((abs(interval)-700)/500)
    if not onset and not cycle_weight:
        return
    if not strength:
        return
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    half = length//2
    left, right = (sum(v*v for v in part)/half for part in (x[:half], x[-half:]))
    if min(left, right) < 1e4:
        return
    delta = 10*math.log10(right/left)
    strength *= max(onset, cycle_weight) if delta > 0 else onset
    amount = strength*min(1.8, max(0., abs(delta)-4)*.42)
    if not amount:
        return
    # Keep the glottal phase, boundary samples and saved filter state intact.
    lift = min(amount, 20*math.log10(32767/max(map(abs, x))))
    # Periods stretch during a descent. Let the boost cover more of the
    # middle cycle, returning to the symmetric taper by 9 ms.
    split = .5+.2*(1-onset) if cycles and delta > 0 else .5
    for i in range(1, length-1):
        t = i/(length-1)
        turn = t/split if t < split else 1+(t-split)/(1-split)
        wave = math.copysign(1., delta)*math.sin(math.pi*turn)
        gain = wave*abs(wave)*(lift if wave > 0 else amount*.5)
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(gain/20)))


def _level_vowel_slide(audio, end, duration, glide):
    """Reduce level reversals along the pitch approach, within this vowel."""
    ms = RATE//1000
    strength = _ease((duration-120*ms)/(60*ms))
    if not strength or glide < 32*ms:
        return
    start = end-glide
    x = struct.unpack_from(f"<{glide+24*ms}h", audio, 2*(start-24*ms))

    def db(at):
        center = at+24*ms
        window = x[center-7*ms:center+7*ms]
        return 10*math.log10(1+sum(v*v for v in window)/len(window))

    left, right = db(-10*ms), db(glide-7*ms)
    if min(left, right) < 40:
        return
    # Follow the change between vowels in dB. Taper both ends so the
    # saved tract and the first cycle after the boundary remain intact.
    lift = min(1.2, 20*math.log10(32767/max(map(abs, x))))
    steps = round(glide/(5*ms))
    gains = [0.]
    for k in range(1, steps):
        t = k/steps
        level = db(min(round(t*glide), glide-7*ms))
        delta = left+(right-left)*_ease(t)-level
        gain = math.copysign(max(0., abs(delta)-.35), delta)
        gains.append(strength*max(-1.8, min(lift, gain)))
    gains.append(0.)
    for i in range(glide-1):
        k, rem = divmod(i*steps, glide-1)
        gain = gains[k]+(gains[k+1]-gains[k])*_ease(rem/(glide-1))
        sample = x[24*ms+i]
        value = round(sample*10**(gain/20))
        struct.pack_into("<h", audio, 2*(start+i), max(-32768, min(32767, value)))


def _ease_rising_o(audio, end, midi, strength):
    """Distribute a late rise across the approach without reading into /o/."""
    ms = RATE//1000
    period = round(RATE/(440*2**((midi-69)/12)))
    if not 1 <= period <= 10*ms:
        return
    x = struct.unpack_from(f"<{50*ms}h", audio, 2*(end-50*ms))

    def level(window):
        return 10*math.log10(1+sum(y*y for y in window)/len(window))

    # The fixed Hann window can miss the last cycle at a low pitch.
    # Ignore a rebound if the overall envelope is still falling.
    last = level(x[-period:])
    # Leave near-level joins alone even if one cycle happens to be weak.
    contrast = last-level(x[:30*ms])
    rise = (last-level(x[-2*period:-period])-.04)*_ease((contrast-.2)/.15)
    if rise <= 0 or last < 40:
        return
    gain = strength*min(.5, rise, 20*math.log10(32767/max(map(abs, x))))
    if gain <= 0:
        return
    span = 40*ms
    for i in range(1, span-1):
        t = i/(span-1)
        amount = gain*_ease(t/.75)*_ease((1-t)/.25)
        value = round(x[i-span]*10**(amount/20))
        struct.pack_into("<h", audio, 2*(end-span+i), value)


def _opening_loss(audio, end):
    """Compare the last 10 ms with the local body of an outgoing vowel."""
    ms = RATE//1000
    def power(offset, width):
        n = width*ms
        x = struct.unpack_from(f"<{n}h", audio, 2*(end-offset*ms-n//2))
        return sum((1-math.cos(math.tau*i/n))*v*v for i, v in enumerate(x))/n
    body = sorted(power(t, 16) for t in (56, 64, 72))[1]
    tail = power(5, 10)
    if min(body, tail) < 100**2:
        return 0
    return 10*math.log10(body/tail)


def _opening_support(audio, end, strength, receiving):
    """Derive a bounded gain from the outgoing vowel alone, in hundredths of a dB."""
    ms = RATE//1000
    room = strength*_ease((receiving-90*ms)/(40*ms))
    if not room:
        return 0
    loss = _opening_loss(audio, end)
    return round(100*room*min(1.35, max(0., .5*(loss-2.))))


def _bridge_opening(audio, start, frames, amount, rising, *, front=False):
    plateau = RATE*8//1000 if front and rising else 0
    for i in range(frames):
        t = i/(frames-1-plateau)
        weight = _ease(t if rising else 1-t)
        pos = 2*(start+i)
        x, = struct.unpack_from("<h", audio, pos)
        value = _limited_lift(x, amount*weight/100) if front else round(x*10**(amount*weight/2000))
        struct.pack_into("<h", audio, pos, max(-32768, min(32767, value)))


def _balance_slide_entry(audio, start, duration, previous, strength):
    """Ease the first cycles toward the levels on either side of the join."""
    span = RATE//100
    if duration <= 3*span or not previous or not strength:
        return
    strength *= _ease((duration-3*span)/span)
    x = struct.unpack_from(f"<{3*span}h", audio, 2*start)
    onset = sum(v*v for v in x[:span])/span
    body = sum(v*v for v in x[span:])/(2*span)
    if min(previous, onset, body) < 100**2:
        return
    delta = 10*math.log10(previous/onset)
    # Do not pull a deliberate crescendo back below the departing vowel.
    target = .55*delta+.45*10*math.log10(body/onset)
    if delta*target <= 0:
        return
    limit = min(1.8, abs(delta), abs(target)*1.15)
    if delta > 0:
        limit = min(limit, 20*math.log10(32767/max(map(abs, x))))
    gain = math.copysign(max(0., limit), delta)*strength*_ease((abs(delta)-.25)/.6)
    for i in range(1, 2*span):
        taper = _ease(min(i/(.2*span), (2*span-i)/(1.2*span)))
        value = round(x[i]*10**(gain*taper/20))
        struct.pack_into("<h", audio, 2*(start+i), value)


def _ease_slide_crest(audio, end, strength):
    """Taper a late rise in the outgoing vowel without changing either edge."""
    span = RATE//100
    x = struct.unpack_from(f"<{2*span}h", audio, 2*(end-2*span))
    body = sum(v*v for v in x[:span])
    tail = sum(v*v for v in x[span:])
    if body < span*100**2 or tail <= body:
        return
    cut = strength*min(3., max(0., 10*math.log10(tail/body)-1.))
    if cut:
        for i in range(1, span*3//2):
            taper = _ease(min(i/(.25*span), (1.5*span-i)/(.75*span)))
            value = round(x[-1-i]*10**(-cut*taper/20))
            struct.pack_into("<h", audio, 2*(end-1-i), value)


def _ease_opening_crest(audio, end, strength):
    """Soften a late crest only if the departing vowel also falls away."""
    ms = RATE//1000
    x = struct.unpack_from(f"<{80*ms}h", audio, 2*(end-80*ms))
    weights = [1-math.cos(math.tau*i/(16*ms)) for i in range(16*ms)]

    def power(at):
        start = (72-at)*ms
        return sum(w*v*v for w, v in zip(weights, x[start:start+16*ms]))/len(weights)

    body = sorted(power(t) for t in (56, 64, 72))[1]
    crest = max(power(t) for t in range(22, 39, 2))
    tail = power(8)
    if min(body, tail) < 100**2 or crest <= body:
        return
    drop = 10*math.log10(crest/tail)
    strength *= _ease((drop-1)/2)
    if not strength:
        return
    # Follow only the part above the sustained level. A single broad
    # envelope can create a second dip just before a narrow crest.
    cuts = [min(1., max(0., 10*math.log10(max(1., power(t))/body)-.10))
            for t in range(8, 61, 2)]
    gains = [0.]+[(a+2*b+c)/4 for a, b, c in zip(cuts, cuts[1:], cuts[2:])]+[0.]
    for i in range(8*ms, 60*ms):
        k, rem = divmod(i-8*ms, 2*ms)
        cut = gains[k]+(gains[k+1]-gains[k])*rem/(2*ms)
        taper = _ease((60*ms-i)/(12*ms))*_ease((i-8*ms)/(12*ms))
        value = round(x[-1-i]*10**(-strength*cut*taper/20))
        struct.pack_into("<h", audio, 2*(end-1-i), value)


def _level_e_to_o(audio, end, duration, glide, interval, destination):
    """Ease level reversals as /e/ rounds into /o/ without reading past the join."""
    ms = RATE//1000
    strength = _ease((duration-120*ms)/(60*ms))*_ease((glide-32*ms)/(12*ms))
    if not strength:
        return
    # Reserve the first 8 ms for the left half of the initial Hann window.
    span = 60*ms
    start = end-span
    x = struct.unpack_from(f"<{span+8*ms}h", audio, 2*(start-8*ms))
    weights = [math.sin(math.pi*i/(16*ms-1))**2 for i in range(16*ms)]
    norm = sum(weights)

    def level(offset):
        window = x[offset:offset+len(weights)]
        return 10*math.log10(1+sum(w*y*y for w, y in zip(weights, window))/norm)

    left, right = level(0), level(span-8*ms)
    if min(left, right) < 40:
        return
    lift = min(.65, 20*math.log10(32767/max(map(abs, x))))
    gains = [0.]
    for k in range(1, 12):
        t = k/12
        # Retain part of the natural contrast and taper the correction
        # over the final 15 ms. The last sample and tract state stay intact.
        target = left+.82*t*(right-left)
        delta = (target-level(min(k*5*ms, span-8*ms)))*min(1., 4*(1-t))
        gains.append(strength*max(-.8, min(lift, delta)))
    gains.append(0.)
    for i in range(1, span-1):
        k, rem = divmod(i*12, span-1)
        gain = gains[k]+(gains[k+1]-gains[k])*_ease(rem/(span-1))
        value = round(x[8*ms+i]*10**(gain/20))
        struct.pack_into("<h", audio, 2*(start+i), max(-32768, min(32767, value)))
    if interval > 0:
        _ease_rising_o(audio, end, destination, strength)


def _curved_oi_lift(audio, end, duration, incoming, *, longer=False, local=False):
    """Measure the drop into /i/ without reading beyond the checkpoint."""
    ms = RATE//1000
    strength = _ease((min(duration, incoming)-24*ms)/(16*ms))
    if not local:
        strength *= _ease((140*ms-duration)/(40*ms)) if longer else _ease((80*ms-duration)/(20*ms))
    if not strength:
        return 0.
    width = min(duration//3, 15*ms)
    def power(at, size=width):
        return sum(v*v for v in struct.unpack_from(f"<{size}h", audio, 2*at))
    # Compare only the local handoff on sustained vowels. The attack can
    # be arbitrarily far away and have a different dynamic marking.
    distance = duration-duration//8
    body = power(end-min(distance, 88*ms) if local else end-distance)
    tail = power(end-width)
    if longer and duration > 50*ms:
        # The final few cycles can be much weaker than the start of the
        # transition. Crossfade the estimates to avoid a gate threshold.
        late = power(end-10*ms, 10*ms)*width/(10*ms)
        tail += _ease((duration-50*ms)/(12*ms))*(late-tail)
    if not tail or body <= tail:
        return 0.
    return strength*min(5., max(0., .7*(10*math.log10(body/tail)-1.5)))


def _support_curved_o(audio, end, duration):
    """Soften a late level surge into /i/ using only this /o/ gate."""
    ms = RATE//1000
    strength = _ease((duration-30*ms)/(10*ms))*_ease((60*ms-duration)/(20*ms))
    if not strength:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*(end-duration))
    half = duration//2
    early = sum(y*y for y in x[:half])
    late = sum(y*y for y in x[-half:])
    if not early or late <= early:
        return
    # Leave a small rise intact. Avoid boosting a quiet attack into clipping.
    lift = strength*min(1., max(0., .6*(10*math.log10(late/early)-.5)))
    gain = min(10**(lift/20)-1, 32767/max(map(abs, x))-1)
    if gain <= 0:
        return
    for i in range(1, half):
        w = _ease(4*i/half)*_ease(2*(half-i)/half)
        struct.pack_into("<h", audio, 2*(end-duration+i), round(x[i]*(1+gain*w)))


def _balance_short_oi(audio, end, duration, lost, mixed):
    """Restore part of a measured mixing loss inside the second half of /o/."""
    half = duration//2
    if half < 3 or lost <= 0 or mixed <= 0:
        return
    x = struct.unpack_from(f"<{duration}h", audio, 2*(end-duration))
    tail = x[-half:]
    before = sum(y*y for y in x[:half])
    after = sum(y*y for y in tail)
    if after >= before or not after:
        return
    # Limit recovery to half the smaller of the observed drop and the
    # estimated cancellation. Solve the energy of (1 + gain*w) * tail.
    recovery = .5*min(before-after, after*lost/mixed)
    # Preserve the nucleus and the exact sample at the handoff to /i/.
    span = duration//3
    tail = tail[-span:]
    weights = [math.sin(math.pi*i/(span-1))**2 for i in range(span)]
    linear = sum(w*y*y for w, y in zip(weights, tail))
    square = sum((w*y)**2 for w, y in zip(weights, tail))
    if not linear:
        return
    gain = recovery/(linear+math.sqrt(linear*linear+square*recovery))
    gain = min(gain, 10**(1.5/20)-1, 32767/max(map(abs, tail))-1)
    if gain <= 0:
        return
    for i in range(1, span-1):
        struct.pack_into("<h", audio, 2*(end-span+i), round(tail[i]*(1+gain*weights[i])))


def _ease_vowel_rise(audio, end, duration):
    """Spread a late rise within the outgoing vowel, preserving both edges."""
    hop = RATE//200
    if duration < 24*hop:
        return
    start = end-12*hop
    x = struct.unpack_from(f"<{12*hop}h", audio, 2*start)

    def level(i):
        window = x[(i-1)*hop:(i+1)*hop]
        return 10*math.log10(1+sum(v*v for v in window)/len(window))

    left, right = level(1), level(11)
    weight = _ease((right-left-.6)/1.2)*_ease((duration-24*hop)/(6*hop))
    if not weight or left < 40:
        return
    ceiling = min(1.2, 20*math.log10(32767/max(map(abs, x))))
    if ceiling <= 0:
        return
    gains = [0., 0.]
    for i in range(2, 11):
        target = left+(right-left)*_ease((i-1)/10)
        gains.append(weight*min(ceiling, max(0., target-level(i)-.15)))
    gains.append(0.)
    for i in range(hop, 11*hop):
        k, rem = divmod(i, hop)
        gain = gains[k]+(gains[k+1]-gains[k])*_ease(rem/hop)
        struct.pack_into("<h", audio, 2*(start+i), round(x[i]*10**(gain/20)))


def _tame_overlap(audio, end, length, amount):
    """Attenuate a local swell inside the rendered overlap, preserving both endpoints."""
    start = end-length
    x = struct.unpack_from(f"<{length}h", audio, 2*start)
    span = length//4

    def db(i):
        return 10*math.log10(1+sum(v*v for v in x[i:i+span])/span)

    # Compare the two interior quarters against a straight line in dB.
    # Allow 0.3 dB of ripple, and never remove more than 3 dB.
    first, last = db(0), db(length-span)
    early = min(3., max(0., db(span)-(2*first+last)/3-.3))
    late = min(3., max(0., db(2*span)-(first+2*last)/3-.3))
    if not early and not late:
        return
    for i, sample in enumerate(x):
        t = i/(length-1)
        depth = max(early*_ease(min(t/.375, (1-t)/.625)),
                    late*_ease(min(t/.625, (1-t)/.375)))
        struct.pack_into("<h", audio, 2*(start+i), round(sample*10**(-amount*depth/20)))


def _level_curve_pair(left, right, curves):
    """Use only the outgoing interpolation and the incoming onset, never later targets."""
    a, b = curves.get(left["id"]), curves.get(right["id"])
    if not a and not b:
        return False
    if b and b["points"][0]["frame"] != right["startFrame"]:
        return False
    if not a:
        return True
    return (a["points"][0]["frame"] == left["startFrame"]
            and (len(a["points"]) == 1 or a["interpolation"] == "linear"))


def _add_local_core(audio, changes):
    """Limit the whole added component uniformly if the s16 mix lacks headroom."""
    scale = 1.
    for offset,delta in changes:
        value, = struct.unpack_from("<h",audio,offset)
        if value+delta > 32767:
            scale = min(scale,(32767-value)/delta)
        elif value+delta < -32768:
            scale = min(scale,(-32768-value)/delta)
    for offset,delta in changes:
        value, = struct.unpack_from("<h",audio,offset)
        struct.pack_into("<h",audio,offset,value+round(scale*delta))


def _spread_vowel_level(audio, end, length, amount, *, guard=False, ramp=1.):
    """Distribute a steep level change inside the outgoing vowel only."""
    if ramp <= 0 or (guard and end-length < RATE//50):
        return
    ms = RATE//1000
    if length < 24*ms or amount <= 0:
        return
    start = 2*(end-length)
    x = struct.unpack_from(f"<{length}h",audio,start)

    def levels(values):
        power = [0]
        for sample in values:
            power.append(power[-1]+sample*sample)
        width = 10*ms
        return [10*math.log10(1+(power[i+width]-power[i])/width)
                for i in range(0,len(values)-width+1,ms)]

    def steepness(db):
        return max(abs(a-b) for a,b in zip(db,db[5:]))

    db = levels(x)
    n = len(db)-1
    strength = amount*_ease((abs(db[-1]-db[0])-.5)/1.5)
    if strength <= 0 or min(db)<45:
        return
    # Smooth a few neighbouring windows so the gain does not track individual cycles.
    error = [db[0]+(db[-1]-db[0])*i/n-y for i,y in enumerate(db)]
    gain = [0.]
    for i in range(1,n):
        region = error[max(0,i-2):i+3]
        gain.append(strength*max(-1.25,min(1.25,sum(region)/len(region))))
    gain.append(0.)
    trial = list(x)
    for i in range(n):
        for j in range(ms):
            pos = (5+i)*ms+j
            db_gain = gain[i]+(gain[i+1]-gain[i])*j/ms
            if guard:
                db_gain *= _ease((length-pos-10*ms)/(5*ms))
            trial[pos] = round(x[pos]*10**(db_gain/20))
    # Retain the energy of the final 20 ms, without moving either endpoint.
    begin = length-20*ms
    span = (10 if guard else 15)*ms
    weights = [math.sin(math.pi*j/span)**2 for j in range(span)]
    power = sum(v*v for v in x[begin:])-sum(v*v for v in trial[begin:])
    linear = 2*sum(w*v*v for w,v in zip(weights,trial[begin:]))
    square = sum(w*w*v*v for w,v in zip(weights,trial[begin:]))
    disc = linear*linear+4*square*power
    if linear<=0 or disc<0:
        return
    scale = 2*power/(linear+math.sqrt(disc))
    if abs(scale)>.12:
        return
    for i,w in enumerate(weights,begin):
        trial[i] = round(trial[i]*(1+scale*w))
    if max(map(abs,trial)) > 32767 or steepness(levels(trial)) >= steepness(db):
        return
    if guard:
        # Never read the next vowel. The caller guarantees this history belongs
        # to the same event, including after a checkpoint restart.
        prefix = struct.unpack_from(f"<{20*ms}h",audio,start-40*ms)
        before,after = levels(prefix+x),levels(prefix+tuple(trial))
        if (steepness(after) > steepness(before)
                or min(after) < min(before) or max(after) > max(before)):
            return
        if ramp < 1:
            # Fade an already accepted correction. Never introduce one that the
            # full-strength guard rejected, and recheck after s16 quantization.
            trial = [round(v+ramp*(w-v)) for v,w in zip(x,trial)]
            after = levels(prefix+tuple(trial))
            if (steepness(levels(trial)) >= steepness(db) or steepness(after) > steepness(before)
                    or min(after) < min(before) or max(after) > max(before)):
                return
    struct.pack_into(f"<{length}h",audio,start,*trial)


def _tame_tuned_overlap(audio, end, length, amount, *, bend=0.):
    """Keep a crest correction only when it also reduces short-window level variation."""
    ms = RATE//1000
    width = 10*ms
    if length < 2*width or amount <= 0:
        return
    start = 2*(end-length)
    source = audio[start:2*end]

    def deviation(raw):
        x = struct.unpack(f"<{length}h", raw)
        power = [0]
        for v in x:
            power.append(power[-1]+v*v)
        count = (length-width)//ms
        levels = []
        for i in range(count+1):
            at = round(i*(length-width)/count)
            levels.append(10*math.log10(1+(power[at+width]-power[at])/width))
        return max(abs(v-levels[0]-(levels[-1]-levels[0])*i/count)
                   for i,v in enumerate(levels))

    trial = bytearray(source)
    _tame_overlap(trial, length, length, amount)
    if trial == source and not bend:
        return
    original = deviation(source)
    weight = _ease((original-deviation(trial))/.15)
    if weight <= 0:
        trial[:] = source
    elif weight < 1:
        trial[:] = source
        _tame_overlap(trial, length, length, amount*weight)
        if deviation(trial) >= original:
            trial[:] = source
    if bend:
        # Limit lift to 1.5 dB of the 4 dB support range. Retain the first pass
        # if lifting a dip would increase the measured excursion.
        supported = bytearray(trial)
        _smooth_rise(supported, length, length, .375*amount*bend, support=True, minimum_ms=20)
        if deviation(supported) < deviation(trial):
            trial = supported
    audio[start:2*end] = trial


def _balance_breath(audio, gate, tail, strength):
    """Ease an unusually prominent release relative to the same sustained vowel."""
    ms = RATE//1000

    def power(first, count):
        values = struct.unpack_from(f"<{count}h", audio, 2*first)
        return sum(v*v for v in values)/count

    # Use a fixed window before the phrase decay, irrespective of note duration.
    body = power(gate-300*ms, 100*ms)
    if not body:
        return
    level = power(gate-10*ms, 10*ms)
    excess = 10*math.log10(max(1., level)/body)+26
    if excess <= 0:
        return
    # One gain for the ending and its filter tail avoids tracking individual
    # glottal cycles or raising the noise floor of a quiet release.
    trim = strength*min(3., .85*excess)*_ease(excess)
    for offset in range(-35*ms, tail):
        gain = 10**(-trim*_ease((offset+35*ms)/(30*ms))/20)
        index = 2*(gate+offset)
        value = struct.unpack_from("<h", audio, index)[0]
        struct.pack_into("<h", audio, index, round(value*gain))


def render(job, caps=CAPS, vowels=VOWELS):
    matched_gates = set()
    if "endPitch" in job and job["endPitch"] not in caps["endPitchModes"]:
        raise ValueError("unsupported end pitch mode")
    shape = job["pcm"]
    origin = shape["startFrame"]
    end = origin + shape["frameCount"]
    tail = caps["timing"]["tailFrames"]
    audio = bytearray(2 * (shape["frameCount"] + tail))
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
    diagnostics, checkpoints = [], []
    attack_limit = caps.get("postSAttackFrames", 0)
    codec = ONSET_STATE if attack_limit else STATE
    glottal = caps["engineId"].startswith("glottal-")
    vibrato = "-vibrato-" in caps["engineId"] or caps["engineId"].endswith("-vibrato/1")
    high_vowels = "-highvowels" in caps["engineId"]
    level_vibrato = "-viblevel" in caps["engineId"]
    shaped_s = caps.get("shapedS", caps["engineId"].endswith("-sibilant/1"))
    nasals = {s: NASALS[s] for s in caps["supportedIPA"] if s in NASALS}
    nasal_register = caps.get("nasalRegister", False)
    high_n = caps.get("upperNasalN", False)
    high_m = caps.get("upperNasalM", False)
    supported_nasals = {s for s, flag in (("m", "nasalSupport"), ("n", "nasalNSupport"))
                        if s in nasals and caps.get(flag)}
    pulse_phase = caps.get("pulsePhaseCycles", 0.)
    soft_voice = caps.get("softVoice", 0.)
    swell_voice = caps.get("swellVoice", False)
    curve_swell = caps.get("curveSwell", False)
    initial_seed = zlib.crc32(job["voice"]["id"].encode("utf8")) if glottal else 1977
    air_phones = {"h", "ç", "ɸ", "p", "k", "kʲ", "t", "t͡s", "t͡ɕ", "ɕ"}.intersection(caps["supportedIPA"])
    repeat_ids = set(caps.get("reattackEvents", ()))
    light_ids = set(caps.get("lightReattackEvents", ()))
    long_vowels = {tuple(pair) for pair in caps.get("longVowelPairs", ())}
    state_format = caps["range"].get("stateFormat", "")
    lip_join = state_format.endswith("+lip-join/1")
    state_format = state_format.removesuffix("+lip-join/1")
    supported_sweep = state_format.endswith("+sweep-join/2")
    joined_sweep = supported_sweep or state_format.endswith("+sweep-join/1")
    state_format = state_format.removesuffix("+sweep-join/2")
    state_format = state_format.removesuffix("+sweep-join/1")
    tap_fall = state_format.endswith("+tap-fall/1")
    state_format = state_format.removesuffix("+tap-fall/1")
    tap_opening = state_format.endswith("+tap-opening/1")
    state_format = state_format.removesuffix("+tap-opening/1")
    nasal_link = state_format.endswith("+nasal-link/1")
    state_format = state_format.removesuffix("+nasal-link/1")
    slide_level = state_format.endswith("+portamento-level/1")
    state_format = state_format.removesuffix("+portamento-level/1")
    ei_bridge = state_format.endswith("+ei-bridge/1")
    state_format = state_format.removesuffix("+ei-bridge/1")
    open_bridge = state_format.endswith("+open-bridge/1")
    state_format = state_format.removesuffix("+open-bridge/1")
    no_arrival = state_format.endswith("+no-arrival/1")
    state_format = state_format.removesuffix("+no-arrival/1")
    ma_arrival = state_format.endswith("+ma-arrival/1")
    state_format = state_format.removesuffix("+ma-arrival/1")
    mi_arrival = state_format.endswith("+mi-arrival/1")
    state_format = state_format.removesuffix("+mi-arrival/1")
    tap_arrival = state_format.endswith("+tap-arrival/1")
    state_format = state_format.removesuffix("+tap-arrival/1")
    state_format = state_format.removesuffix("+nbody/1")
    state_format = state_format.removesuffix("+oilevel/1")
    falling_entry = state_format.endswith("+nasal-core/7")
    state_format = state_format.removesuffix("+nasal-core/7")
    step_i = falling_entry or state_format.endswith("+nasal-core/6")
    state_format = state_format.removesuffix("+nasal-core/6")
    gap_i = step_i or state_format.endswith("+nasal-core/5")
    state_format = state_format.removesuffix("+nasal-core/5")
    linked_body = gap_i or state_format.endswith("+nasal-core/4")
    unrounded = linked_body or state_format.endswith("+nasal-core/3")
    state_format = state_format.removesuffix("+nasal-core/4")
    nu_onset = unrounded or state_format.endswith("+nasal-core/2")
    state_format = state_format.removesuffix("+nasal-core/3")
    nasal_core = nu_onset or state_format.endswith("+nasal-core/1")
    state_format = state_format.removesuffix("+nasal-core/2")
    state_format = state_format.removesuffix("+nasal-core/1")
    carry_detail = caps.get("carryDetail", False)
    deep_carry = state_format.endswith("+upper-carry/2")
    state_format = state_format.removesuffix("+upper-carry/2")
    upper_carry = deep_carry or state_format.endswith("+upper-carry/1")
    state_format = state_format.removesuffix("+upper-carry/1")
    low_carry = state_format.endswith("+low-carry/1")
    state_format = state_format.removesuffix("+low-carry/1")
    tune_carry = state_format.endswith("+carry-resonance/1")
    state_format = state_format.removesuffix("+carry-resonance/1")
    mora_link = state_format.endswith("+mora-stop/1")
    state_format = state_format.removesuffix("+mora-stop/1")
    glide_balance = state_format.endswith("+glide-balance/1")
    state_format = state_format.removesuffix("+glide-balance/1")
    state_format = state_format.removesuffix("+semivowels/1")
    b_opening = state_format.endswith("+b-opening/1")
    state_format = state_format.removesuffix("+b-opening/1")
    bilabial_b = state_format.endswith("+bilabial-b/1")
    state_format = state_format.removesuffix("+bilabial-b/1")
    velar_g = state_format.endswith("+velar-g/1")
    state_format = state_format.removesuffix("+velar-g/1")
    alveolar_d = state_format.endswith("+alveolar-d/1")
    state_format = state_format.removesuffix("+alveolar-d/1")
    short_vowels = state_format.endswith("+short-vowels/1")
    state_format = state_format.removesuffix("+short-vowels/1")
    vowel_blend = state_format.endswith("+vowel-blend/1")
    state_format = state_format.removesuffix("+vowel-blend/1")
    wide_slide = caps.get("wideReentrySlide", False)
    quick_level = state_format.endswith("+brief-reattack/3")
    quick_light = quick_level or state_format.endswith("+brief-reattack/2")
    repeat_suffix = "+brief-reattack/2" if quick_light else "+brief-reattack/1"
    if quick_level:
        repeat_suffix = "+brief-reattack/3"
    brief_repeat = state_format.endswith(repeat_suffix)
    state_format = state_format.removesuffix(repeat_suffix)
    reentry_slide = state_format.endswith("+reentry-slide/1")
    state_format = state_format.removesuffix("+reentry-slide/1")
    breath_variation = state_format.endswith("+breath-variation/1")
    state_format = state_format.removesuffix("+breath-variation/1")
    friction_clock = state_format.endswith("+friction-clock/1")
    state_format = state_format.removesuffix("+friction-clock/1")
    voiced_smooth = state_format.endswith("+voiced-smooth/1")
    state_format = state_format.removesuffix("+voiced-smooth/1")
    plain_z = state_format.endswith("+z-curve/3")
    state_format = state_format.removesuffix("+z-curve/3")
    anticipate_z = plain_z or state_format.endswith("+z-curve/2")
    state_format = state_format.removesuffix("+z-curve/2")
    z_curve = anticipate_z or state_format.endswith("+z-curve/1")
    state_format = state_format.removesuffix("+z-curve/1")
    short_nasals = state_format.endswith("+nasal-curve/2")
    state_format = state_format.removesuffix("+nasal-curve/2")
    nasal_curve = short_nasals or state_format.endswith("+nasal-curve/1")
    state_format = state_format.removesuffix("+nasal-curve/1")
    tap_ending = state_format.endswith("+tap-ending/1")
    state_format = state_format.removesuffix("+tap-ending/1")
    tap_bridge = state_format.endswith("+tap-bridge/1")
    state_format = state_format.removesuffix("+tap-bridge/1")
    tap_approach = state_format.endswith("+tap-approach/1")
    state_format = state_format.removesuffix("+tap-approach/1")
    tap_curve = state_format.endswith("+tap-curve/1")
    state_format = state_format.removesuffix("+tap-curve/1")
    tap_smooth = state_format.endswith("+tap-smooth/1")
    state_format = state_format.removesuffix("+tap-smooth/1")
    tap_carry = tap_smooth or state_format.endswith("+tap-carry/1")
    state_format = state_format.removesuffix("+tap-carry/1")
    gap_s_rise = state_format.endswith("+gap-s-rise/1")
    state_format = state_format.removesuffix("+gap-s-rise/1")
    trill_curve = state_format.endswith("+trill-curve/1")
    state_format = state_format.removesuffix("+trill-curve/1")
    trill_r = state_format.endswith("+trill-r/1")
    state_format = state_format.removesuffix("+trill-r/1")
    tap_r = state_format.endswith("+tap-r/1")
    state_format = state_format.removesuffix("+tap-r/1")
    breath_limit = LONG_BREATH_LIMIT if caps.get("longBreath") else BREATH_LIMIT
    rest_dynamics = state_format.endswith("+rest-dynamics/1")
    state_format = state_format.removesuffix("+rest-dynamics/1")
    phrase_phases = caps.get("phraseVibratoDegrees", {})
    def per_unit(key, label):
        values = caps.get(key)
        if not values:
            return {}
        unknown = set(values) - {u.get("phraseId") for u in job["units"]}
        if unknown:
            raise ValueError(f"unknown vibrato {label} phrase for voice: " + ", ".join(sorted(unknown)))
        return {u["id"]: values[u["phraseId"]] for u in job["units"] if u.get("phraseId") in values}

    unit_rates = per_unit("phraseVibratoRateHz", "rate")
    unit_depths = per_unit("phraseVibratoDepthPercent", "depth")
    unit_onsets = per_unit("phraseVibratoOnsetMs", "onset")
    default_depth = caps.get("vibratoDepthPercent", 100.)
    phrase_ids = {u["id"]: u.get("phraseId") for u in job["units"]} if rest_dynamics or phrase_phases else {}
    rest_air_span = state_format.endswith("+rest-entry/2")
    rest_suffix = "+rest-entry/2" if rest_air_span else "+rest-entry/1"
    rest_entry = state_format.endswith(rest_suffix)
    state_format = state_format.removesuffix(rest_suffix)
    entry_limit = FULL_REST if rest_air_span else ENTRY_AIR
    phrase_join = state_format.endswith("+phrase-join/1")
    state_format = state_format.removesuffix("+phrase-join/1")
    vibrato_join = state_format.endswith("+vibrato-join/1")
    state_format = state_format.removesuffix("+vibrato-join/1")
    ni_balance = state_format.endswith("+close-join/3")
    close_join = ni_balance or state_format.endswith("+close-join/2")
    state_format = state_format.removesuffix("+close-join/3" if ni_balance else "+close-join/2")
    high_join = state_format.endswith("+high-join/1")
    state_format = state_format.removesuffix("+high-join/1")
    z_blend = state_format.endswith("+z-blend/1")
    state_format = state_format.removesuffix("+z-blend/1")
    z_slide = state_format.endswith("+z-slide/1")
    state_format = state_format.removesuffix("+z-slide/1")
    nasal_slide = state_format.endswith("+nasal-slide/1")
    sung_phones = set(vowels) | ({"ɴ"} & nasals.keys())
    slide_phones = set(nasals) if nasal_slide else set()
    if z_slide:
        slide_phones.add("z")
    if tap_r:
        slide_phones.add("ɾ")
    if trill_r:
        slide_phones.add("r")
    voiced_tracts = {}
    if alveolar_d:
        voiced_tracts["d"] = D_TRACT
    if velar_g:
        voiced_tracts["ɡ"] = G_TRACT
    if bilabial_b:
        voiced_tracts["b"] = B_TRACT
    slide_phones.update(voiced_tracts)
    # Narrower than the singer's corresponding sustained vowel. Keep IPA y
    # (a rounded front vowel) independent of the palatal approximant j.
    semivowels = {}
    if "j" in caps["supportedIPA"]:
        f1, f2, f3 = vowels["i"]
        semivowels["j"] = (.90*f1, 1.07*f2, f3)
    if "w" in caps["supportedIPA"]:
        f1, f2, f3 = vowels["u"]
        semivowels["w"] = (.86*f1, .82*f2, .95*f3)
    slide_phones.update(semivowels)
    base_format = state_format.removesuffix("+nasal-slide/1")
    sh_entry = base_format.endswith("+palatal/2")
    palatal = sh_entry or base_format.endswith("+palatal/1")
    base_format = base_format.removesuffix("+palatal/2" if sh_entry else "+palatal/1")
    hold_ids = set(caps.get("holdAttackEvents", ()))
    even_hold = caps.get("evenHoldAttack", False)
    entry = base_format in ("glottal-entry-state-le/1", "glottal-repeat-state-le/1",
                            "glottal-hold-attack-state-le/1", "glottal-short-hold-state-le/1")
    dynamics = entry or base_format == "glottal-phrase-state-le/1"
    soft_end = "-softend" in caps["engineId"]
    short_rest = "-shortrest" in caps["engineId"]
    if entry:
        codec = ENTRY_STATE
        initial = codec.pack(*([0.0]*9), initial_seed, 0, .06, 0, 0, 1)
        # A short gap or an unsupported event resets the filters, but should
        # not introduce a new aspirated attack. Preserve this across resumes.
        reset = codec.pack(*([0.0]*9), initial_seed, 0, .06, 0, 0, 0)
    elif dynamics:
        codec = PHRASE_STATE
        initial = codec.pack(*([0.0]*9), initial_seed, 0, .06, 0, 0)
    elif air_phones:
        codec = AIR_STATE
        initial = codec.pack(*([0.0]*9), initial_seed, 0, .06, 0)
    elif glottal:
        codec = GLOTTAL_STATE
        initial = codec.pack(*([0.0]*9), initial_seed, 0, .06)
    else:
        initial = codec.pack(*([0.0]*9), initial_seed, *([0] if attack_limit else []))
    if palatal:
        # Store whether the vowel starts from a palatal constriction.
        palatal_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if nasal_core:
        # The next gate may be the first event of a resumed request.
        core_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if z_blend:
        # Carry the onset attenuation across a resume at the z boundary.
        z_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if high_join or close_join:
        high_index = len(codec.unpack(initial)) - 10
        fields = "Hdd" if close_join else "Bdd"
        if ni_balance:
            fields += "B"  # Whether the incoming low resonance began in /n/.
        codec = struct.Struct(codec.format + fields)
        empty = bytes(struct.calcsize("<"+fields))
        initial += empty
        if entry:
            reset += empty
    if vibrato_join:
        motion_index = len(codec.unpack(initial)) - 10
        # Active, onset frame, rate, phase, and the three level followers.
        fields = "Bq5d"
        codec = struct.Struct(codec.format + fields)
        empty = bytes(struct.calcsize("<"+fields))
        initial += empty
        if entry:
            reset += empty
    if phrase_join:
        # Elapsed vowel frames are independent of phrase age and vibrato.
        swell_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "Q")
        initial += bytes(8)
        if entry:
            reset += bytes(8)
    if lip_join:
        lip_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        reset += bytes(1)
    if rest_entry:
        # The prior gate is absent when resuming directly at a vowel.
        gap_index = len(codec.unpack(initial)) - 10
        gap_offset = codec.size
        codec = struct.Struct(codec.format + "H")
        initial += struct.pack("<H", entry_limit)
        reset += bytes(2)
    if tap_fall:
        fall_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if tap_opening:
        tap_length_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "H")
        initial += bytes(2)
        if entry:
            reset += bytes(2)
    if tap_carry:
        # Preserve the singer's actual vowel across a resume at the tap.
        tap_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
        tap_vowels = tuple(sorted(vowels))
    if tap_arrival:
        arrival_weight_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    arrival_pairs = {(c, v) for c, v, enabled in (("m", "i", mi_arrival), ("m", "a", ma_arrival),
                                                   ("n", "o", no_arrival)) if enabled}
    arrival_vowels = {v for _, v in arrival_pairs}
    if arrival_pairs:
        nasal_arrival_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if open_bridge:
        opening_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if tap_approach:
        cut_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if tap_bridge:
        body_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "ff")
        initial += bytes(8)
        if entry:
            reset += bytes(8)
    if tap_ending:
        tail_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    curved_phones = ({"ɾ"} if tap_curve else set()) | ({"m", "n"} if nasal_curve else set())
    if trill_curve:
        curved_phones.add("r")
    if z_curve:
        curved_phones.add("z")
    if curved_phones:
        arrival_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "d")
        initial += bytes(8)
        if entry:
            reset += bytes(8)
    if anticipate_z:
        # Elapsed pitch transition at the /z/ checkpoint, in frames.
        z_elapsed_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "H")
        initial += bytes(2)
        if entry:
            reset += bytes(2)
    if reentry_slide:
        # Signed cents spanning the marked boundary, including a suffix resume.
        reentry_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "h")
        initial += bytes(2)
        reset += bytes(2)
    if brief_repeat:
        if quick_level:
            dip_index = len(codec.unpack(initial)) - 10
            codec = struct.Struct(codec.format + "B")
            initial += bytes(1)
            reset += bytes(1)
        # Store the shorter vowel duration for symmetric pitch ramps after resume.
        repeat_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "H")
        initial += bytes(2)
        reset += bytes(2)
    if mora_link:
        # Restore nasal damping even if the request starts at the stop.
        mora_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if tune_carry:
        # The selected pair's first event may be absent from a suffix request.
        tune_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if low_carry or upper_carry:
        lift_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "d")
        initial += bytes(8)
        if entry:
            reset += bytes(8)
    if b_opening:
        b_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if caps.get("curvedOILevel"):
        oi_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "d")
        initial += bytes(8)
        if entry:
            reset += bytes(8)
    if caps.get("nasalBody"):
        nasal_body_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "d")
        initial += bytes(8)
        if entry:
            reset += bytes(8)
    if slide_level:
        slide_level_index = len(codec.unpack(initial)) - 10
        codec = struct.Struct(codec.format + "IB")
        initial += bytes(5)
        if entry:
            reset += bytes(5)
    if nasal_link:
        # One byte of gain shared by the two sides of the phone boundary.
        link_index = len(codec.unpack(initial))-10
        codec = struct.Struct(codec.format+"B")
        initial += bytes(1)
        if entry:
            reset += bytes(1)
    if gap_i:
        rest_i_index = len(codec.unpack(initial))-10
        codec = struct.Struct(codec.format+"BB")
        initial += bytes(2)
        if entry:
            reset += bytes(2)
    if joined_sweep:
        sweep_index = len(codec.unpack(initial))-10
        width = 2 if supported_sweep else 1
        codec = struct.Struct(codec.format+("h" if supported_sweep else "B"))
        initial += bytes(width)
        if entry:
            reset += bytes(width)
    if gap_s_rise:
        s_pause_index = len(codec.unpack(initial))-10
        codec = struct.Struct(codec.format+"H")
        initial += bytes(2)
        if entry:
            reset += bytes(2)
    if slide_phones:
        # The preceding vowel may be absent from a resumed request.
        codec = struct.Struct(codec.format + "d")
        initial += struct.pack("<d", 0.)
        if entry:
            reset += struct.pack("<d", 0.)
    state = initial
    breath_mix = ()
    if "resume" in job:
        resume = job["resume"]
        if resume["frame"] != origin or resume["eventId"] != job["phonemes"][0]["id"]:
            raise ValueError("wrong resume point")
        state = base64.b64decode(resume["state"], validate=True)
        if brief_repeat or joined_sweep:
            extra_bytes = len(state)-codec.size
            if extra_bytes<0 or (extra_bytes and (not rest_dynamics or extra_bytes % BREATH_POINT.size)):
                raise ValueError("incompatible sweep checkpoint length" if joined_sweep
                                 else "incompatible reattack checkpoint length")
        if rest_dynamics:
            state, extra = state[:codec.size], state[codec.size:]
            breath_mix = tuple(BREATH_POINT.iter_unpack(extra))
            if (len(breath_mix) > 1+breath_limit//ENTRY_DRY
                    or any(not 0 < t <= breath_limit or not 0 <= w <= 1 for t, w in breath_mix)
                    or sum(w for _, w in breath_mix) > 1.0000001):
                raise ValueError("invalid breath checkpoint")
    previous = origin
    ahead = caps["timing"]["lookaheadFrames"]
    vowel_ahead = caps.get("vowelLookaheadFrames", ahead)
    events = job["phonemes"]
    # Use identical eligibility for the glide, vibrato clock and level followers.
    wide_ids = set()
    if caps.get("wideHeldSlide"):
        wide_ids = {right["id"] for left,right in zip(events, events[1:])
                    if left["alphabet"] == "ipa" and left["symbol"] in vowels
                    and right["id"] not in repeat_ids and right["id"] not in hold_ids
                    and _held_pair(left, right, notes)}
    pending_jet = None
    pending_tap = None
    pending_s = None
    pending_release = None
    for ordinal, event in enumerate(events):
        preceding_jet, pending_jet = pending_jet, None
        preceding_tap, pending_tap = pending_tap, None
        preceding_s, pending_s = pending_s, None
        start, stop = event["startFrame"], event["endFrame"]
        prior = None
        fresh_onset = start > previous or (not ordinal and "resume" not in job)
        if start > previous:
            gap = start-previous
            if rest_dynamics and ordinal and gap < FULL_REST:
                phrase = phrase_ids.get(event["unit_id"])
                if phrase and phrase == phrase_ids.get(events[ordinal-1]["unit_id"]):
                    prior = codec.unpack(state)[10:]
            if prior is None:
                breath_mix = ()
            if rest_entry and ordinal and ENTRY_DRY < gap < entry_limit:
                state = bytearray(initial)
                struct.pack_into("<H", state, gap_offset, gap)
            else:
                direct = ENTRY_DRY+1 if rest_entry else RATE//20
                state = reset if entry and ordinal and gap < direct else initial
        previous = stop
        phase, gain, noise, y1, y2, z1, z2, w1, w2, seed, *history = codec.unpack(state)
        pickup_slide = (caps.get("pickupSlide") and prior is None and ordinal > 0
                        and fresh_onset and 0 < gap < RATE*.060 and nasal_slide
                        and phrase_ids.get(event["unit_id"]) and phrase_ids.get(events[ordinal-1]["unit_id"])
                        and event["symbol"] in ("m", "n"))
        if prior is not None:
            history[3], breath_mix = _carry_breath(prior[3], gap, breath_mix, breath_limit)
            if gap_i:
                history[rest_i_index:rest_i_index+2] = _gap_i_reference(
                    audio, origin, events[ordinal-1], event, notes, curves, gap,
                    steps=step_i, falls=falling_entry)
            if (caps.get("gapNasalPower") and gap < RATE*.040
                    and event["symbol"] in ("m", "n") and event["symbol"] in nasals
                    and events[ordinal-1]["symbol"] in vowels
                    and all(p["alphabet"]=="ipa" and p.get("namespace") is None
                            for p in (events[ordinal-1],event))):
                # Carry only the gain follower across a brief silence.
                # Save it before the nasal checkpoint for sample-exact resume.
                weight = _ease(1-gap/(RATE*.040))
                history[1] += weight*(prior[1]-history[1])
            if caps.get("restNasalSlide") and nasal_slide:
                # Persist the incoming offset in the existing slide slot so
                # a resume at the nasal needs no preceding audio or event.
                history[-1] = _rest_nasal_offset(events[ordinal-1], event, notes, curves, vowels, nasals,
                                                 glide=caps.get("gapNasalGlide", False),
                                                 rise=caps.get("gapNasalRise", False))
        elif pickup_slide:
            # A phrase boundary resets the breath. Retain just a fraction
            # of the preceding pitch, tapering to dry and fully separated gates.
            link = _ease(gap/(RATE*.005))*_ease((RATE*.060-gap)/(RATE*.040))
            history[-1] = link*_rest_nasal_offset(events[ordinal-1], event, notes, curves, vowels, nasals)
        # Silence clears the departing pitch, but the receiving note still
        # owns its pre-note nasal. Store the target before the checkpoint.
        if (fresh_onset and short_nasals and caps.get("nasalRestPitch")
                and event["symbol"] in ("m", "n") and event["symbol"] in nasals
                and event["alphabet"] == "ipa" and event.get("namespace") is None):
            receiving = notes[event["resolvedNoteId"]]
            incoming = curves.get(receiving["id"])
            if (incoming and stop == receiving["startFrame"] and 0 < stop-start <= RATE//4
                    and incoming["points"][0]["frame"] == stop
                    and incoming["points"][-1]["frame"] <= receiving["endFrame"]):
                history[arrival_index] = incoming["points"][0]["value"]
        # A seek to s cannot see the preceding vowel. Store only a short
        # internal gap, leaving initial pre-roll and longer resets unmarked.
        mark_s_pause = (gap_s_rise and ordinal and fresh_onset and gap < RATE*30//1000
                        and event["symbol"] == "s" and events[ordinal-1]["alphabet"] == "ipa"
                        and events[ordinal-1]["symbol"] in vowels)
        if mark_s_pause:
            history[s_pause_index] = gap
        if mark_s_pause or prior is not None or pickup_slide or (fresh_onset and caps.get("nasalRestPitch")):
            state = codec.pack(phase, gain, noise, y1, y2, z1, z2, w1, w2, seed, *history)
        checkpoint = state
        if breath_mix:
            checkpoint = bytes(state)+b"".join(BREATH_POINT.pack(*p) for p in breath_mix)
        checkpoints.append(dict(eventId=event["id"], frame=start, state=base64.b64encode(checkpoint).decode()))
        if rest_air_span:
            # Keep the full gap in the checkpoint, but preserve the old
            # 100 ms saturation for every other articulation and consonant.
            air_gap = history[gap_index]
            history[gap_index] = min(air_gap, ENTRY_AIR)
        s_pause = history[s_pause_index] if gap_s_rise else 0
        if gap_s_rise:
            history[s_pause_index] = 0
        symbol = event["symbol"]
        if event["alphabet"] != "ipa" or symbol not in caps["supportedIPA"]:
            diagnostics.append(dict(eventId=event["id"], code="unsupported-phoneme", action="silence",
                                    symbol=symbol, alphabet=event["alphabet"]))
            state = reset if entry else initial
            breath_mix = ()
            continue
        note = notes[event["resolvedNoteId"]]
        # Use the checkpoint, not event order. Keep the jet, glottal phase
        # and following vowel unchanged. Never occupy more than a quarter gate.
        isolated_rise = 0
        if s_pause:
            # Interpolate attenuation in dB. Never lift the underlying noise.
            s_rise_weight = _ease(s_pause/(RATE*.030))
        if (caps.get("isolatedSRise") and symbol == "s" and event.get("namespace") is None
                and not any((phase, gain, noise, y1, y2, z1, z2, w1, w2))):
            isolated_rise = min(RATE*12//1000, (stop-start)//4)
            if caps.get("shortSRise"):
                # Retain the first 3 ms of ramp length for 12 ms gates.
                # Add 1 ms per extra 10 ms, reaching the long rise at 102 ms.
                budget = RATE*3//1000 + max(0, stop-start-RATE*12//1000)//10
                isolated_rise = min(isolated_rise, budget)
        # The preceding s may be outside a resumed request. Its duration is in the checkpoint.
        # The plain file-backed glottal route reserves history[0] for this join.
        # Copy the s noise clock so the vowel's own source remains sample-exact.
        s_air_out = 0
        s_air_in = 0
        if caps.get("sAirOverlap"):
            short_air = caps.get("shortSAir")
            if symbol == "s" and ordinal+1 < len(events):
                right = events[ordinal+1]
                if (right["symbol"] in vowels and right["startFrame"] == stop
                        and right["unit_id"] == event["unit_id"]
                        and right["resolvedNoteId"] == note["id"]
                        and all(p["alphabet"] == "ipa" and p.get("namespace") is None
                                for p in (event,right))):
                    gate = min(stop-start,right["endFrame"]-stop)
                    # Store an integer frame count so a vowel-only resume
                    # recovers exactly the weight used on the consonant.
                    s_air_out = (max(0,min(192,gate-288)) if short_air else int(gate>=RATE//100))
            air_out_weight = _ease(s_air_out/192) if short_air else s_air_out
            if symbol in vowels and history[0]:
                if short_air and history[0] > 192:
                    raise ValueError("invalid short s air checkpoint")
                air_in_weight = _ease(history[0]/192) if short_air else 1.
                s_air_in = RATE*3//1000
                s_air_seed, s_air_noise = seed, noise
        attack = 0
        if attack_limit and symbol in vowels and start == note["startFrame"]:
            attack = min(attack_limit, history[0] // 2, (stop - start) // 2)
        breath = 0
        if shaped_s and symbol in vowels:
            breath = min(576, history[0] // 2, (stop - start) // 2)
        sh = symbol == "ɕ"
        voiced_z = symbol == "z"
        # A rest resets the vocal tract, but repeated vowels must not replay
        # the same turbulence. Seek a separate stream at the absolute frame.
        timed_air = caps.get("glottalAirClock") and symbol in vowels
        if timed_air:
            flow_seed = _friction_seed(initial_seed ^ 0x7183BA25, start)
        timed_sh = sh and caps.get("shFrictionClock")
        if timed_sh:
            friction_seed = _friction_seed(initial_seed ^ 0x59C3BD17, start)
        elif friction_clock and (voiced_z or symbol == "s"):
            friction_seed = _friction_seed(initial_seed, start)
        trill = symbol == "r" and trill_r
        tap = symbol == "ɾ" or trill
        if trill:
            if stop-start < RATE*48//1000:
                raise ValueError("trill needs at least 48 ms: "+event["id"])
            # Fit whole cycles to this event. Restarting at its onset requires no
            # additional oscillator state. Keep the voiced source continuous.
            trill_cycles = max(2, round((stop-start)*29/RATE))
            trill_period = (stop-start)/trill_cycles
            trill_span = min(.54*trill_period, .018*RATE)
        # The checkpoint, unlike the request boundary, distinguishes a
        # fresh tract from an uninterrupted vowel-to-tap transition.
        isolated_tap = (tap and caps.get("tapEntry") and
                        not any((phase, gain, noise, y1, y2, z1, z2, w1, w2)))
        tap_from = None
        tap_out = 0
        next_tap_frames = 0
        bend_arrival = 0.
        into_z = False
        if sh or voiced_z or (shaped_s and symbol == "s"):
            # Local filters start and end inside the consonant. Checkpoints
            # always resume on a phoneme boundary, never within this filter.
            low1 = low2 = high1 = high2 = white1 = white2 = 0.
            (la, lb, lc), (ha, hb, hc) = PALATAL_BANDS if sh else S_BANDS
            rise = min(480 if sh else 336, (stop - start) / 2)
            fall = min(576 if sh else 288, (stop - start) / 2)
            if symbol == "s" and caps.get("linkedS"):
                # The incoming filter state is also present on a resumed s.
                # Keep the isolated attack after a reset or a silent tail.
                residual = math.hypot(y1, y2, z1, z2, w1, w2)
                rise -= _ease(residual/.004)*max(0., rise-RATE*.0025)
        if symbol == "s" and shaped_s and caps.get("briefS"):
            # Leave a steady jet between the ramps even on a short gate.
            # Fade in the adjustment above 6 ms to avoid hard micro-attacks.
            length_s = stop-start
            room_s = _ease((length_s-.006*RATE)/(.006*RATE))
            rise -= room_s*max(0., rise-.18*length_s)
            fall -= room_s*max(0., fall-.18*length_s)
        s_release = 0
        reset_s_phase = False
        # A sustained voiceless pickup separates two voiced sources. Use
        # only incoming checkpoint data and this phone, including on resume.
        anchor_pickup = (caps.get("anchorPickupS") and symbol=="s" and
                         event["alphabet"]=="ipa" and event.get("namespace") is None and
                         gain>.9 and stop==note["startFrame"] and
                         (caps.get("smoothPickupS") or stop-start>=RATE*80//1000))
        if (symbol == "s" and caps.get("sRelease") and ordinal+1 < len(events)
                and event.get("namespace") is None):
            right = events[ordinal+1]
            if (right["startFrame"] == stop and right["alphabet"] == "ipa"
                    and right.get("namespace") is None and right["symbol"] in vowels):
                # A local breath through the opening tract. The vowel itself
                # resumes from the same filter state and random clocks.
                s_release = min(RATE*6//1000, (stop-start)//2)
                # After a reset the unvoiced gate has no incoming pulse to
                # preserve. Keep the hiss and noise clock independent of F0.
                reset_s_phase = (caps.get("restSPhase") and event["alphabet"] == "ipa"
                                 and right["resolvedNoteId"] == note["id"]
                                 and stop == note["startFrame"]
                                 and not any((phase, gain, noise, y1, y2, z1, z2, w1, w2)))
                release_fall = min(fall, 128)
                # Open the vowel resonances under the receding hiss. Keep
                # short releases unchanged. The turbulence filter uses the
                # vowel tract only, independently of the pitched oscillator.
                tract_amount = 0.
                if caps.get("sTractBridge") and (caps.get("sCurveTract") or (
                        right["resolvedNoteId"] not in curves and event["resolvedNoteId"] not in curves)):
                    tract_amount = (3.8*_ease((stop-start-.012*RATE)/(.012*RATE))
                                    *_ease((right["endFrame"]-stop-.020*RATE)/(.020*RATE)))
                (sa1, sb1, sc1), (sa2, sb2, sc2), (sa3, sb3, sc3) = coefficients(vowels[right["symbol"]])
                ry1 = ry2 = rz1 = rz2 = rw1 = rw2 = 0.
        air_in = min(history[2], (stop-start)//2) if air_phones and symbol in vowels else 0
        incoming_air = air_in
        air_balance = 0.
        if caps.get("quickVoicing") and (air_in or breath):
            # Shorten only the incoming air as the gate narrows. Keep a soft
            # release and leave the consonant, pulse clock and long vowels alone.
            duration = stop-start
            amount = _ease((duration-.012*RATE)/(.012*RATE))*_ease((.090*RATE-duration)/(.040*RATE))
            limit = max(.004*RATE, duration*.15)
            removed = round(amount*max(0., air_in-limit))
            if caps.get("airLevel") and removed:
                # Offset the earlier periodic energy without delaying voicing.
                # Only the air carried across the checkpoint is relevant here.
                air_balance = min(3., 6*removed/air_in)
                balance_span = min(RATE//50, duration//2)
            air_in -= removed
            breath -= round(amount*max(0., breath-limit))
            attack -= round(amount*max(0., attack-.65*limit))
        air_out = 0
        onset = 0
        air_weight = 1.
        # Entry byte: 0 connected, 1 after silence, 2 selected rearticulation.
        repeat_in = entry and history[4] == 2
        repeat_out = False
        out_room = RATE//10
        in_room = history[repeat_index] if brief_repeat and repeat_in else RATE//10
        # The incoming marker is available even when resuming on the
        # second phone. Only v2 light markers admit a sub-50 ms gate.
        minimum_room = RATE//25 if quick_light and event["id"] in light_ids else RATE//20
        if not minimum_room <= in_room <= RATE//10:
            raise ValueError("invalid reattack duration")
        hold_in = entry and history[4] >= 3
        if hold_in:
            _, rise_frames, rise_depth = _hold_shape(history[4], even_hold)
        hold_out = 0
        incoming_cents = history[reentry_index] if reentry_slide and repeat_in else 0
        outgoing = 0
        if entry and history[4] == 1 and symbol in vowels:
            if rest_entry:
                # Very short vowels need a voiced core. Ease both the gap and
                # the available vowel duration, keeping the same pulse clock.
                air_weight = _ease((history[gap_index]-ENTRY_DRY)/(ENTRY_AIR-ENTRY_DRY))
                if rest_air_span:
                    air_weight *= .55+.45*_ease((air_gap-ENTRY_DRY)/(FULL_REST-ENTRY_DRY))
                air_weight *= _ease((stop-start-VOWEL_DRY)/(VOWEL_AIR-VOWEL_DRY))
            if (rest_entry and air_weight) or (not rest_entry and stop-start >= RATE//10):
                onset = min(RATE*42//1000, (stop-start)//3)
        onset_level, crossover = .17, .78
        if onset and breath_variation:
            air_seed, onset_level, crossover = _breath_onset(job["voice"]["id"], event["id"])
        entry_gain = gain
        curve = curves.get(note["id"])
        motion = None
        rate_override = unit_rates.get(event["unit_id"], caps.get("vibratoRateHz"))
        motion_depth = 1.
        continue_motion = False
        fast_power = smooth_power = mean_power = 0.
        sustained = symbol in sung_phones
        if vibrato and sustained:
            if vibrato_join:
                saved = history[motion_index:motion_index+7]
                motion, continue_motion = _held_vibrato(
                    events, ordinal, notes, curves, repeat_ids, job["voice"]["id"], saved,
                    curve_exit=caps.get("curveVibratoExit", False),
                    ramp=caps.get("heldVibratoRamp", False), wide_ids=wide_ids)
                # A connected bend already supplied part of the vowel attack.
                # Start the depth ramp no earlier than the first unscored frame.
                if (motion and not saved[0] and caps.get("curveVibratoEntry")
                        and "vibratoOnsetMs" not in caps):
                    vibrato_onset = max(start, motion[0]-history[swell_index])
                    motion = (vibrato_onset, *motion[1:])
                if motion and (caps.get("curveVibratoExit") or caps.get("heldVibratoRamp")):
                    # The stored clock stays at 260 ms across split notes.
                    # Count usable time from the requested envelope onset.
                    # Reach full depth by 600 ms even for a late entrance,
                    # within the existing held-note lookahead.
                    shift = (caps.get("vibratoOnsetMs", 260)-260)*RATE//1000
                    available = motion[1]-motion[0]-shift
                    ramp = RATE*.20-max(0, shift)
                    motion_depth = _ease((available-RATE*.14)/ramp)
                    if not motion_depth:
                        motion, continue_motion = None, False
                fast_power, smooth_power, mean_power = saved[4:]
            else:
                motion = _vibrato_window(event, note, curve, job["voice"]["id"])
            if motion and rate_override is not None:
                motion = (motion[0], motion[1], rate_override, motion[3])
        balance = level_vibrato and motion is not None
        index = 0
        nasal = symbol in nasals
        nasal_attack = 0.
        # The saved gap also represents a fully rested song start.
        pickup_mi = 0.
        if caps.get("pickupMi"):
            pause = history[gap_index]
            if caps.get("smoothPickupMi"):
                # Crossfade from short-rest handling over the last 25 ms.
                pickup_mi = _ease(1.-(ENTRY_AIR-pause)/(.025*RATE))
            else:
                pickup_mi = float(pause == ENTRY_AIR)
        if (caps.get("nasalReentry") and nasal and symbol in ("m", "n")
                and event.get("namespace") is None and curve is None):
            # Reuse the rest-entry checkpoint. Zero means connected or dry,
            # ENTRY_AIR means song start or a fully recovered attack.
            pause = history[gap_index]
            ms = RATE//1000
            rest_weight = _ease((pause-ENTRY_DRY)/(35*ms))*_ease((ENTRY_AIR-pause)/(35*ms))
            nasal_attack = 3.*rest_weight*_ease((stop-start-45*ms)/(25*ms))
        # A fresh nasal begins without the previous vowel's closure loss.
        # Scale only the extra register shift, using the saved rest envelope.
        register_weight = nasal_register
        if caps.get("nasalRestBalance") and nasal_attack:
            register_weight *= 1.-.5*(nasal_attack/3.)
        carry = 0.
        z_advance = 0
        z_elapsed = history[z_elapsed_index] if anticipate_z and voiced_z else 0
        nasal_out = False
        approach = min(stop-start, RATE*90//1000) if symbol in slide_phones and history[-1] else 0
        if (caps.get("crossNoteBend") and approach and symbol in ("m","n")
                and start < note["startFrame"] < stop and curve is not None):
            approach = note["startFrame"]-start
        if (caps.get("crossNoteNasal") and approach and symbol in ("m","n")
                and start < note["startFrame"] < stop and curve is None):
            # Settle before the strongest part of the vowel transition.
            approach -= min(approach//4, RATE*10//1000)
        cycle_weight = 0.
        if (caps.get("nasalPeriod") and symbol=="n" and approach and approach==stop-start
                and stop==note["startFrame"] and curve is None and event["alphabet"]=="ipa"
                and event.get("namespace") is None and history[-1]>300):
            departure = note["midi"]+history[-1]/100
            cycle_weight = (_ease((history[-1]-300)/400)*_ease((departure-70)/6)
                            *_ease((approach-.020*RATE)/(.010*RATE))
                            *_ease((.050*RATE-approach)/(.015*RATE)))
            cycle_phase = []
        slope = None
        nasal_crossing = 0.
        if (caps.get("nasalSlope") and approach and symbol in ("n", "m")
                and event["alphabet"] == "ipa" and event.get("namespace") is None
                and curve is None and stop == note["startFrame"] and abs(history[-1]) <= 1200):
            slope = _nasal_slope(history[-1], approach)
            if caps.get("nasalCrossing") and symbol == "n" and history[-1] > 300:
                # Both endpoints must straddle the low resonance. Do not
                # change the filter for slides confined to one register.
                nasal_center = NASALS[symbol][0][0]
                arrival_hz = 440*2**((note["midi"]-69)/12)
                departure_hz = arrival_hz*2**(history[-1]/1200)
                nasal_crossing = (slope[0]*_ease((departure_hz-nasal_center)/60)
                                  *_ease((nasal_center-arrival_hz)/35))
                # Above A4 the nasal begins well away from the pole. Defer
                # part of the damping until the pitch approaches it.
                late_share = .45*_ease((departure_hz-440)/60)
                long_descent = 0.
                if caps.get("longNasalCrossing"):
                    # Give a high, long approach time to close before
                    # widening the pole near the descending fundamental.
                    clearance = nasal_center-arrival_hz
                    long_descent = (_ease((approach-.055*RATE)/(.0075*RATE))
                                    *_ease((departure_hz-440)/30)*_ease((clearance-8)/27))
                    late_share += long_descent*(.65-late_share)*_ease(clearance/35)**2
        source = nasals[symbol][0] if nasal else vowels.get(symbol, vowels["a"])
        mid_gain = 0.
        track_mid = False
        step_balance = False
        # Open vowels can end before the gate when a consonant leads
        # into the next syllable. Use only the actual vowel duration.
        open_vowel = caps.get("openVowelBalance") and symbol in ("a","ɑ")
        if (caps.get("midVowelBalance") and symbol in vowels
                and (open_vowel or symbol in ("e","o") or (symbol=="ɛ" and caps.get("openMidBalance")))
                and event.get("namespace") is None and start == note["startFrame"]
                and (stop == note["endFrame"] or (open_vowel and stop < note["endFrame"]))):
            if curve is None:
                mid_gain = _mid_vowel_balance(source, 440*2**((note["midi"]-69)/12), stop-start)
            elif caps.get("midVowelCurve") and stop-start > .100*RATE:
                track_mid = True
                relative_mid = open_vowel and caps.get("openRelative")
                if relative_mid:
                    # Reserve headroom for large boosts. Use the note's
                    # authored points only, never another phone's audio.
                    peak = max((_mid_vowel_balance(
                        source, 440*2**((note["midi"]-69+p["value"]/100)/12), stop-start)
                        for p in curve["points"] if start <= p["frame"] < stop), default=0.)
                    anchor_weight = _ease((1.5-peak)/1.5)
                step_balance = caps.get("midVowelStep") and curve["interpolation"] == "step"
                if step_balance:
                    step_fast = step_slow = step_mean = step_mix = 0.
                    step_edge = None
                mid_alpha = 1-math.exp(-1/(.008*RATE))
        attenuation = nasals[symbol][1] if nasal else (0., 0., 0.)
        reduction = attenuation
        transition = vowel_ahead
        # Above F1, keep the fundamental audible between the two /o/
        # resonances. This bank is local to one nucleus, including resume.
        upper_o = caps.get("upperO") and symbol == "o" and symbol in vowels and stop-start < .080*RATE
        if upper_o:
            o1 = o2 = 0.
            o_room = _ease((stop-start-.006*RATE)/(.009*RATE))
            o_room *= _ease((.080*RATE-(stop-start))/(.030*RATE))
        # A low /i/ can become nearly sinusoidal where F0 meets F1.
        i_body = 0.
        if (caps.get("lowIBody") and symbol == "i" and event.get("namespace") is None
                and event["alphabet"] == "ipa"):
            i_body = _ease((stop-start-.065*RATE)/(.070*RATE))
        curved_core = 0.
        core_changes = None
        core_power = tract_power = 0.
        rounded_core = 0.
        rounded_loss = rounded_mix = 0.
        resonance_ramp = RATE*.030
        next_attenuation = None
        blend_vowels = False
        blend_amount = 1.
        target = None
        next_symbol = None
        release = 0
        glide, interval = 0, 0
        offset_pair = False
        slide_crest = 0.
        extended_fall = False
        lift_out = False
        tune_out = False
        palatal_stop = symbol == "t͡ɕ"
        fronted = symbol == "kʲ" or palatal_stop
        affricate = symbol == "t͡s" or palatal_stop
        voiced_stop = symbol in voiced_tracts
        alveolar = symbol in ("t", "d") or affricate
        lip_stop = symbol in ("p", "b")
        plosive = symbol == "k" or fronted or alveolar or voiced_stop or lip_stop
        opening_frames = 0
        if palatal and history[palatal_index] and symbol in vowels and symbol != "i":
            opening_frames = min(RATE*56//1000, (stop-start)//2)
            if caps.get("palatalOpening"):
                # Leave at least two thirds of a short nucleus at its own resonances.
                opening_frames = min(RATE*36//1000, (stop-start)//3)
            (pa, pb, pc), (pd, pe, pf), (pg, ph, pk) = coefficients(vowels["i"])
            py1, py2, pz1, pz2, pw1, pw2 = y1, y2, z1, z2, w1, w2
            y1 = y2 = z1 = z2 = w1 = w2 = 0.
        lip = symbol == "ɸ"
        if lip:
            lip1 = lip2 = input1 = input2 = 0.
            la, lb, lc = LIP_BAND
            lip_rise = 0.
            if caps.get("briefLip") and event.get("namespace") is None:
                # Accelerate only the lip jet. The air exciting the tract,
                # release and checkpoint history keep their original clocks.
                length = stop-start
                weight = _ease((length-.008*RATE)/(.006*RATE))*_ease((.030*RATE-length)/(.006*RATE))
                if weight:
                    lip_rise = length*(.5-.18*weight)
        palatal_h = symbol == "ç"
        if palatal_h:
            # A diffuse jet near the hard palate, shaped by this singer's front vowel.
            # A resumed event retains the tract tail even after the voiced gate closes.
            # Use only the current gate and saved tail. The next vowel can
            # lie beyond the declared lookahead of a long fricative.
            linked_h = caps.get("linkedPalatal") and any((y1, y2, z1, z2, w1, w2))
            jet_rise = 720 - 528*_ease((stop-start-1440)/480) if linked_h else 720
            ch1 = ch2 = 0.
            ca, cb, cc = _friction_band(vowels["i"][2]+700, 2700)
        phrase_air = caps.get("phraseAir") and symbol in ("h", "ç", "ɸ")
        # A connected onset can contain the prior vowel's filter tail.
        balance_jet = (phrase_air and caps.get("jetBalance") and stop-start > RATE*.030
                       and not (y1 or y2 or z1 or z2 or w1 or w2))
        if balance_jet:
            jet_power = jet_reference = 0.
            measure_until = min(start+RATE*80//1000, stop-864)
        if phrase_air:
            # Use a separate timeline clock, including on re-entry after a reset.
            jet_seed = _friction_seed(initial_seed ^ 0x3D6958AB, start)
            gap = history[gap_index]
            # Keep connected attacks and fully recovered breaths at full level.
            lightness = _ease((gap-ENTRY_DRY)/(.025*RATE))*_ease((ENTRY_AIR-gap)/(.045*RATE))
        if symbol in air_phones:
            air_rise = min(720., (stop-start)/2)
            if caps.get("briefH") and symbol == "h" and event.get("namespace") is None:
                # Let a brief /h/ reach full pressure before the tract turns
                # toward its vowel. The rise uses only this event's duration.
                length = stop-start
                amount = _ease((length-.010*RATE)/(.010*RATE))*_ease((.045*RATE-length)/(.020*RATE))
                air_rise -= amount*(air_rise-.25*length)
            # Only the last 18 ms depend on the next event.
            source = vowels["i"] if palatal_h else (550, 1450, 2600)
            transition = min(864, (stop-start)//2)
            if ordinal + 1 < len(events):
                following = events[ordinal+1]
                if following["startFrame"] == stop and following["alphabet"] == "ipa":
                    target = vowels.get(following["symbol"])
                    if target:
                        air_out = transition
        semivowel = symbol in semivowels
        if semivowel:
            source = semivowels[symbol]
            transition = min(SEMIVOWEL_FRAMES, max(1, (stop-start)*3//4))
            if ordinal+1 < len(events):
                right = events[ordinal+1]
                if (right["startFrame"] == stop and right["alphabet"] == "ipa"
                        and event.get("namespace") is None and right.get("namespace") is None):
                    target = vowels.get(right["symbol"])
                    if glide_balance and target:
                        # Retain the sweep for very short openings. Bring in the
                        # two fixed resonances only when both have time to settle.
                        room = min(transition, right["endFrame"]-stop)
                        blend_amount = _ease((room-.008*RATE)/(.020*RATE))
                        if blend_amount:
                            blend_vowels = True
                            next_attenuation = (0., 0., 0.)
                            left_power = right_power = cross_power = 0.
        if tap or voiced_z or voiced_stop:
            # Retain glottal phase through the constriction. Open the tract
            # only for an adjacent vowel inside the existing 18 ms lookahead.
            source = voiced_tracts[symbol] if voiced_stop else (TAP_TRACT if tap else Z_TRACT)
            transition = min(864, (stop-start)//2)
            if ordinal + 1 < len(events):
                following = events[ordinal+1]
                if following["startFrame"] == stop and following["alphabet"] == "ipa":
                    target = vowels.get(following["symbol"])
            if tap:
                # One tongue contact near the following vowel. Compress both
                # sides together on short gates, leaving the pulse clock intact.
                contact_span = min(RATE*22//1000, stop-start)
                contact_end = stop-min(RATE*6//1000, (stop-start-contact_span)//2)
                if tap_carry and history[tap_index]:
                    tap_from = vowels[tap_vowels[history[tap_index]-1]]
                    if tap_smooth:
                        tap_from = _tap_boundary(tap_from, stop-start)
                    contact_start = contact_end-contact_span
                    closing_span = min(RATE*32//1000, contact_start-start)
            elif voiced_z and z_blend:
                attack_level = .27/.66 * history[z_index] / (255 if voiced_smooth else 1)
                z_ramp = min(RATE*22//1000, (stop-start)/2)
                opening_span = min(RATE*32//1000, (stop-start)/2) if target else fall
        open_h = palatal_h and target is not None and caps.get("palatalOpening") and following["symbol"] != "i"
        if open_h:
            # The next vowel already starts at i. Avoid i -> nucleus -> i at the join.
            target = source
            air_out = min(air_out, RATE*6//1000)
        if sh and target:
            target = vowels["i"]
            air_out = min(air_out, RATE*12//1000)
        timed_stop = symbol in ("p", "t", "k") and caps.get("stopClock")
        timed_voiced = voiced_stop and caps.get("voicedBurstClock")
        voiced_air = timed_voiced and caps.get("voicedAirClock")
        if plosive:
            # Keep closure, burst and friction inside the authored gate.
            if affricate:
                span = min(TS_RELEASE, max(1, (stop-start)*2//3))
                (la, lb, lc), (ha, hb, hc) = PALATAL_BANDS if palatal_stop else S_BANDS
                low1 = low2 = high1 = high2 = 0.
            elif voiced_stop:
                duration = B_RELEASE if lip_stop else (D_RELEASE if alveolar else G_RELEASE)
                span = min(duration, max(1, (stop-start)//2))
                transition = span
                close_frames = min(RATE*14//1000, max(1, (stop-start)//2))
            else:
                duration = P_RELEASE if lip_stop else (T_RELEASE if alveolar else K_RELEASE)
                span = min(duration, max(1, (stop-start)//2))
            burst_span = span
            burst_at = stop-span
            # At the end of a sung note there is no following vowel to
            # sustain the air jet. Leave the initial burst alone, including
            # the clocked stop's centered energy-matching window.
            final_air = 0
            if (caps.get("stopAir") and symbol in ("p", "t", "k")
                    and event.get("namespace") is None and note["startFrame"] < start
                    and stop == note["endFrame"] == end and ordinal+1 == len(events)):
                final_air = max(0, min(RATE*16//1000, span-RATE*14//1000))
            velar_lift = 0.
            if symbol == "ɡ" and caps.get("velarSupport"):
                velar_lift = .75*_ease((burst_at-start-RATE*.010)/(RATE*.014))
            timed_affricate = affricate and caps.get("affricateClock")
            if timed_voiced:
                voiced_frames = []
                if voiced_air:
                    air_y1 = air_y2 = air_z1 = air_z2 = air_w1 = air_w2 = 0.
                salt = {"b": 0xEB4A3679, "d": 0x6F3C1905, "ɡ": 0x8A476B13}[symbol]
                burst_seed = _friction_seed(initial_seed ^ salt, burst_at)
                if voiced_air:
                    plume_seed = _friction_seed(initial_seed ^ salt ^ 0xF771A4C3, burst_at)
                dry_k1 = dry_k2 = dry_in1 = dry_in2 = 0.
            elif timed_stop:
                salt = {"p": 0x5A1CE39B, "t": 0x2684AF71, "k": 0xCE713B45}[symbol]
                burst_seed = _friction_seed(initial_seed ^ salt, burst_at)
                jet_y1 = jet_y2 = jet_z1 = jet_z2 = jet_w1 = jet_w2 = 0.
                dry_k1 = dry_k2 = dry_in1 = dry_in2 = 0.
                stop_reference = []
            elif timed_affricate:
                salt = 0x5D93A087 if palatal_stop else 0xAC613F25
                burst_seed = _friction_seed(initial_seed ^ salt, burst_at)
            center = 2100 if not target else min(3400, 950 + target[1])
            if fronted:
                # Keep the constriction near this singer's i until voicing.
                center = vowels["i"][1] + 1650
                if target:
                    target = vowels["i"]
            elif alveolar:
                # A shorter, broader high-frequency burst at the tongue tip.
                center = 5500 if not target else 4900 + .4*target[1]
            width = 2150 if palatal_stop else (3400 if alveolar else 1550)
            if lip_stop:
                # A diffuse low burst as the lips open toward the next vowel.
                center = 1000 if not target else 660 + .25*target[1]
                width = 1150
            elif voiced_stop and not alveolar:
                width = 1050
            ka, kb, kc = _friction_band(center, width)
            burst_decay = min(108. if alveolar else 165., span*.22)
            if lip_stop:
                burst_level = .29 if voiced_stop else .48
                burst_decay = min(126., span*.22)
            elif voiced_stop:
                # Keep the back release near the vowel-dependent k band, with
                # a weaker burst and shorter air flow than the unvoiced stop.
                burst_level = .88 if alveolar else 1.15
            else:
                burst_level = 1.7 if alveolar else 2.1
            k1 = k2 = in1 = in2 = 0.
            air_out = min(air_out, RATE*(8 if alveolar else 12)//1000)
        small_step = False
        if ahead and (symbol in vowels or nasal) and ordinal + 1 < len(events):
            following = events[ordinal+1]
            # A sung nasal can carry pitch into a voiced stop just like a
            # vowel. The existing offset checkpoint also covers this pair.
            mora_stop = (mora_link and symbol == "ɴ" and nasal
                         and following["symbol"] in voiced_tracts)
            if slide_phones and (not nasal or mora_stop):
                phone = following["symbol"]
                smooth = tap_smooth if phone == "ɾ" else (
                    voiced_smooth or phone in voiced_tracts or phone in semivowels)
                carry = _consonant_offset(event, following, notes, curves, slide_phones, smooth,
                                          wide_z=caps.get("wideZSlide"))
                short_nasal = short_nasals and phone in ("m", "n")
                full_tap = (phone == "ɾ" and caps.get("fullTapSlide")
                            and following["endFrame"]-stop < RATE*12//1000)
                wide_tap = phone == "ɾ" and caps.get("wideTapSlide")
                if phone in curved_phones and (full_tap or wide_tap or short_nasal or curve
                                               or following["resolvedNoteId"] in curves):
                    carry, bend_arrival = _pre_note_bend(
                        event, following, notes, curves, slide_phones, short_nasal,
                        wide_nasal=caps.get("wideNasalSlide", False),
                        full_short_slide=caps.get("fullShortNasalSlide", False),
                        full_tap=full_tap, wide_tap=wide_tap)
                if (caps.get("crossNoteNasal") and symbol in vowels
                        and phone in ("m","n") and phone in slide_phones):
                    if following["startFrame"] < note["endFrame"] < following["endFrame"]:
                        if caps.get("crossNoteBend") and following["resolvedNoteId"] in curves:
                            carry,bend_arrival = _cross_note_bend(
                                event, following, notes, curves, gate_line=caps.get("nasalGateLine", False))
                        else:
                            carry = _cross_note_nasal(event,following,notes,curves)
                if (anticipate_z and phone == "z" and curve is None
                        and symbol in vowels and event["alphabet"] == "ipa"):
                    z_duration = following["endFrame"]-stop
                    if (plain_z and following["resolvedNoteId"] not in curves
                            and z_duration < RATE*52//1000
                            and _consonant_weight(event, following, notes, slide_phones,
                                                 True, curved_z=True) is not None):
                        # The legacy 20–52 ms fade leaves the missing interval
                        # as an onset jump. Preserve existing wide-slide rules.
                        delta = note["midi"]-notes[following["resolvedNoteId"]]["midi"]
                        if abs(delta) <= 12:
                            carry = 100*delta
                    if carry and abs(carry) <= 1200:
                        # One smoothstep spans both phones without moving gates.
                        z_advance = max(0, min(RATE*24//1000-z_duration, (stop-start)//2, ahead))
            if not nasal and following["id"] in hold_ids:
                hold_out = _hold_code(event, following, notes, curves, caps.get("shortHoldAttack"))
                if hold_out:
                    fall_frames, _, fall_depth = _hold_shape(hold_out, even_hold)
            if not nasal and following["id"] in repeat_ids:
                # A marked syllable can keep its own close vowel after a
                # singer switch. Do not replace either tract or its IPA.
                close_pair = (caps.get("closeReattack") and symbol in vowels
                              and following["symbol"] in vowels and source[0] < 400
                              and vowels[following["symbol"]][0] < 400
                              and event["alphabet"] == "ipa")
                minimum = RATE//20 if brief_repeat and close_pair else RATE//10
                if quick_light and close_pair and following["id"] in light_ids:
                    minimum = RATE//25
                repeat_out = _can_repeat(event, following, notes, close_pair=close_pair, minimum=minimum)
                if brief_repeat and repeat_out:
                    out_room = min(out_room, stop-start, following["endFrame"]-stop)
                if reentry_slide and repeat_out and curve is None:
                    right_note = notes[following["resolvedNoteId"]]
                    delta = right_note["midi"]-note["midi"]
                    half = min(out_room//2, _slide_half(100*delta, wide_slide))
                    if (right_note["id"] not in curves and 0 < abs(delta) <= 12
                            and note["startFrame"] <= stop-half
                            and right_note["endFrame"] >= stop+half):
                        outgoing = 100*delta
            if not nasal and caps["engineId"].startswith("glottal-legato-"):
                marked = ((event["id"], following["id"]) in long_vowels
                          and following["id"] not in repeat_ids and event["unit_id"] != following["unit_id"])
                offset_pair = (caps.get("heldOffsetSlide", False) and not marked
                               and following["id"] not in repeat_ids and following["id"] not in hold_ids
                               and _held_pair(event, following, notes)
                               and _gate_offsets(note, notes[following["resolvedNoteId"]], curves))
                glide, interval = _legato(event, following, notes, curves, carry=marked,
                                           arrival=caps.get("carryArrival", False), wide=following["id"] in wide_ids,
                                           offsets=offset_pair)
                if caps.get("fallingCarry") and marked and glide and interval < -400:
                    # Reserve at least half the sung gate at the written pitch.
                    available = stop-max(start, note["startFrame"])
                    depth = _ease((-interval-400)/600)*_ease((note["midi"]-67)/5)
                    glide = min(available//2, glide+round((SLIDE_FRAMES-LEGATO_FRAMES)*depth))
                    extended_fall = glide > LEGATO_FRAMES
                if caps.get("risingCarry") and marked and glide and interval > 800:
                    available = stop-max(start, note["startFrame"])
                    depth = _ease((interval-800)/400)
                    glide = min(available//2, glide+round((SLIDE_FRAMES-LEGATO_FRAMES)*depth))
                tune_out = tune_carry and marked and bool(glide)
                lift_out = ((low_carry or upper_carry) and marked and not extended_fall
                            and glide >= LEGATO_FRAMES)
            if caps.get("syllableSlide") and sustained and not (glide or repeat_out):
                brief = ((caps.get("briefSlide") or caps.get("shortVowelSlide"))
                         and symbol in vowels and following["symbol"] in vowels
                         and following["id"] not in repeat_ids)
                pair = {symbol, following["symbol"]}
                if brief and ((caps.get("briefFrontSlide") and pair == {"i", "y"})
                              or (caps.get("briefBackSlide") and pair == {"i", "u"})):
                    pitch = notes[following["resolvedNoteId"]]["midi"]
                    small_step = min(note["midi"], pitch) >= 73 and 0 < abs(pitch-note["midi"]) <= 3
                arrival = (caps.get("vowelArrival") and symbol in vowels and following["symbol"] in vowels
                           and following["id"] not in repeat_ids and following["id"] not in hold_ids)
                portamento = (caps.get("vowelPortamento") and symbol in vowels
                              and following["symbol"] in vowels and not (hold_in or repeat_in)
                              and following["id"] not in hold_ids and following["id"] not in repeat_ids
                              and following["resolvedNoteId"] not in curves)
                glide, interval = _syllable_slide(event, following, notes, curves, sung_phones,
                                                  brief=brief or portamento, front=small_step or caps.get("quickVowelSlide"),
                                                  arrival=arrival, portamento=portamento)
                if portamento and glide and stop-start >= RATE//50:
                    prior, _ = _syllable_slide(event, following, notes, curves, sung_phones,
                                                brief=brief, front=small_step or caps.get("quickVowelSlide"),
                                                arrival=arrival)
                    slide_crest = _ease((glide-prior)/(.004*RATE))*_ease((glide-.008*RATE)/(.005*RATE))
            if following["startFrame"] == stop and following["alphabet"] == "ipa":
                next_symbol = following["symbol"]
                if next_symbol == "z" and "z" in caps["supportedIPA"]:
                    transition = min(864, (stop-start)//2)
                    target = Z_TRACT
                    if z_blend and not nasal and transition >= RATE//100:
                        duration = following["endFrame"]-stop
                        if voiced_smooth:
                            # Quantize once so the onset uses the same gain after a resume.
                            into_z = round(255*_ease((duration-.020*RATE)/(.032*RATE)))/255
                        else:
                            into_z = duration >= RATE*36//1000
                        if caps.get("wideZSlide") and carry > 1200 and symbol == "u":
                            # Do not sweep the low second resonance of /u/
                            # across a harmonic on the way to the /z/ tract.
                            blend_vowels = True
                            next_attenuation = (0., 0., 0.)
                            left_power = right_power = cross_power = 0.
                            blend_amount = _ease((carry-1200)/100.)
                elif (next_symbol in semivowels and event.get("namespace") is None
                      and following.get("namespace") is None):
                    transition = min(RATE*25//1000, (stop-start)//2)
                    target = semivowels[next_symbol]
                elif next_symbol in voiced_tracts:
                    transition = min(864, (stop-start)//2)
                    target = voiced_tracts[next_symbol]
                    if (caps.get("stopVowelCore") and symbol in vowels and curve is None
                            and following["resolvedNoteId"] not in curves
                            and event.get("namespace") is None and following.get("namespace") is None):
                        duration = stop-start
                        hz = 440*2**((note["midi"]-69)/12)
                        # Reserve the central vowel before the lip or tongue
                        # closure. Never shorten the sweep below 2.5 cycles
                        # or 9 ms, and keep gates of 60 ms and up unchanged.
                        floor = max(.009*RATE, 2.5*RATE/hz)
                        transition -= round(max(0., transition-max(floor, .30*duration)))
                    if (mora_stop and transition >= RATE//100
                            and following["endFrame"]-stop >= RATE//50
                            and event.get("namespace") is None and following.get("namespace") is None):
                        nasal_out = True
                elif next_symbol == "ɾ" and tap_r:
                    transition = min(864, (stop-start)//2)
                    duration = following["endFrame"]-stop
                    if (tap_approach and symbol in vowels and curve is None
                            and event.get("namespace") is None and following.get("namespace") is None
                            and following["resolvedNoteId"] not in curves):
                        next_tap_frames = duration
                    eligible = duration > RATE*28//1000 if tap_smooth else duration >= RATE*46//1000
                    if (tap_carry and not nasal and eligible
                            and event.get("namespace") is None and following.get("namespace") is None):
                        tap_out = tap_vowels.index(symbol)+1
                        if tap_smooth:
                            target = _tap_boundary(source, duration)
                    else:
                        target = TAP_TRACT
                elif next_symbol in air_phones:
                    release = min(720, (stop-start)//2)
                elif next_symbol in nasals or (nasal and next_symbol in vowels):
                    # Coarticulate only with a supported, contiguous voiced segment.
                    transition = min(NASAL_FRAMES, (stop - start)//2)
                    if (short_nasals and symbol in ("m", "n") and stop == note["startFrame"]
                            and next_symbol in vowels and caps.get("nasalBlend")):
                        # Give the oral resonances more time to settle on brief releases.
                        transition = min(NASAL_FRAMES, 3*(stop-start)//5)
                    if next_symbol in nasals:
                        target, next_attenuation = nasals[next_symbol]
                    else:
                        target, next_attenuation = vowels[next_symbol], (0., 0., 0.)
                elif vowel_ahead and not nasal:
                    target = vowels.get(following["symbol"])
                    if caps.get("adaptiveVowelOverlap") and target and target != source:
                        # Keep half the outgoing vowel steady when possible. The
                        # incoming duration matters only inside the 48 ms bound.
                        room_frames = min((stop-start)//2, following["endFrame"]-stop)
                        transition = min(transition, max(RATE*30//1000, room_frames))
                    if (caps.get("reattackVowelCore") and repeat_in and repeat_out
                            and target and target != source):
                        # Keep the central third on its own vowel tract. Move
                        # both the oral and low support resonances together.
                        transition = min(transition, (stop-start)//3)
                        resonance_ramp = min(resonance_ramp, transition)
                    if (vowel_blend and target and target != source and transition >= RATE//100
                            and event.get("namespace") is None and following.get("namespace") is None):
                        room = min((stop-start)/(2*transition), (following["endFrame"]-stop)/transition)
                        # Keep the tract blend continuous where short close vowels
                        # first have room for two parallel resonators.
                        graded = (caps.get("gradedCloseBlend") and source[0] < 400 and target[0] < 400)
                        blend_amount = _ease(2*room-1) if short_vowels or graded else float(room >= 1)
                        if (caps.get("briefOverlap") and .5 < room < 1 and curve is None
                                and following["resolvedNoteId"] not in curves):
                            # Leave a longer steady nucleus on brief gates. Ease back to
                            # the original path if half the overlap has too few cycles.
                            midi = min(note["midi"], notes[following["resolvedNoteId"]]["midi"])
                            cycles = .5*transition*440*2**((midi-69)/12)/RATE
                            strength = _ease((cycles-3.5)/.5)
                            fast = _ease(3*room-1.5)
                            blend_amount += strength*(fast-blend_amount)
                            transition -= round(.5*transition*strength*fast*_ease(6*(1-room)))
                        quick_core = (caps.get("quickVowelCore") and symbol in vowels
                                      and event["unit_id"] != following["unit_id"]
                                      and event["id"] not in repeat_ids and following["id"] not in repeat_ids
                                      and event["id"] not in hold_ids and following["id"] not in hold_ids
                                      and stop == note["endFrame"]
                                      and stop == notes[following["resolvedNoteId"]]["startFrame"])
                        if ((caps.get("vowelCore") or quick_core) and curve is None
                                and following["resolvedNoteId"] not in curves):
                            duration = stop-start
                            nucleus = (caps.get("briefNucleus") and event["unit_id"] != following["unit_id"]
                                       and not (hold_in or hold_out or repeat_in or repeat_out)
                                       and stop == following["startFrame"] == note["endFrame"]
                                       and stop == notes[following["resolvedNoteId"]]["startFrame"])
                            receiving = following["endFrame"]-stop
                            room_weight = _ease((receiving-.010*RATE)/(.010*RATE))
                            if nucleus and caps.get("linkedNuclei"):
                                # The outgoing tract reaches its target inside its own
                                # gate. A short next note need not erase this nucleus.
                                room_weight = _ease((receiving-.004*RATE)/(.006*RATE))
                            if quick_core:
                                # Keep a steady nucleus after the consonant. Fade
                                # back to the normal overlap over 40–60 ms.
                                blend_amount = _ease(2*room-1)
                                strength = (_ease((duration-.020*RATE)/(.005*RATE))
                                            * _ease((.060*RATE-duration)/(.020*RATE))
                                            * room_weight)
                            else:
                                strength = (_ease((duration-.010*RATE)/(.010*RATE))
                                            * _ease((.050*RATE-duration)/(.010*RATE))
                                            * room_weight)
                            transition -= round(strength*max(0., transition-.45*duration))
                            if nucleus:
                                # Leave the first half on its own vowel. Ease in
                                # over 6–10 ms and rejoin the normal 20 ms core.
                                protect = (_ease((duration-.006*RATE)/(.004*RATE))
                                           * _ease((.020*RATE-duration)/(.002*RATE))
                                           * room_weight)
                                if protect:
                                    span = min(duration, transition)
                                    transition = span-round(protect*max(0, span-duration//2))
                            if quick_core and caps.get("earlyVowelCore"):
                                # The swept tract also needs a nucleus when
                                # parallel blending is still at zero. Reduce
                                # the active sweep before the blend fades in.
                                protect = _ease((duration-.012*RATE)/(.004*RATE))
                                if protect:
                                    limit = duration-round(protect*(duration-duration//2))
                                    transition = min(limit, transition)
                                if caps.get("shortOI") and symbol == "o" and next_symbol == "i":
                                    # Keep the original sweep running for the /i/
                                    # checkpoint. A second bank retains the /o/
                                    # resonance only in this short gate.
                                    rounded_core = (_ease((duration-.005*RATE)/(.003*RATE))
                                                    * (1-protect))
                                    if rounded_core:
                                        oy1, oy2, oz1, oz2, ow1, ow2 = y1, y2, z1, z2, w1, w2
                                        (oa1, ob1, oc1), (oa2, ob2, oc2), (oa3, ob3, oc3) = coefficients(source)
                            elif quick_core and strength:
                                transition = min(duration//2, transition)
                            blend_amount += strength*(1-blend_amount)
                        linked_core = (caps.get("linkedVowelCore") and target != source
                                       and event["unit_id"] == following["unit_id"]
                                       and event["alphabet"] == following["alphabet"] == "ipa"
                                       # A resumed vowel may be the first event in the suffix.
                                       # Use its own gate, never infer the preceding consonant.
                                       and (start == note["startFrame"] or (
                                           caps.get("lateLinkedCore") and note["startFrame"] < start < stop
                                           and event.get("note_id") == note["id"]
                                           and event["start_tick"] > note["startTick"]))
                                       and following["startFrame"] == stop
                                       and curve and curve["interpolation"] == "linear"
                                       and curves.get(following["resolvedNoteId"],{}).get("interpolation") == "linear"
                                       and _matching_pitch(note, notes[following["resolvedNoteId"]], curves))
                        if (caps.get("curvedVowelCore") and (event["unit_id"] != following["unit_id"] or linked_core)
                                and stop == note["endFrame"] == notes[following["resolvedNoteId"]]["startFrame"]
                                and not (hold_in or hold_out or repeat_in or repeat_out)
                                and _level_curve_pair(note, notes[following["resolvedNoteId"]], curves)):
                            # Preserve the original transition and its checkpoint.
                            # Run the outgoing tract in parallel only for the nucleus.
                            duration = stop-start
                            ms = RATE//1000
                            curved_core = (_ease((duration-12*ms)/(8*ms))
                                           * _ease((60*ms-duration)/(24*ms))
                                           * _ease((following["endFrame"]-stop-8*ms)/(8*ms)))
                            if curved_core:
                                if linked_core and start > note["startFrame"] and caps.get("localLateCore"):
                                    core_changes = []
                                oy1, oy2, oz1, oz2, ow1, ow2 = y1, y2, z1, z2, w1, w2
                                (oa1, ob1, oc1), (oa2, ob2, oc2), (oa3, ob3, oc3) = coefficients(source)
                        if blend_amount:
                            # A partial blend seeds its swept bank at stop-transition.
                            # It must never start before this phone, even on resume.
                            transition = min(transition, stop-start)
                            blend_vowels = True
                            next_attenuation = (0., 0., 0.)
                            left_power = right_power = cross_power = 0.
                if (caps.get("preSReleaseFrames") and following["symbol"] == "s"
                        and following["resolvedNoteId"] != note["id"]
                        and following["unit_id"] != event["unit_id"]
                        and stop < notes[following["resolvedNoteId"]]["startFrame"]):
                    # Never borrow from an earlier phone or attenuate the whole vowel.
                    release = min(ahead, caps["preSReleaseFrames"], (stop-start)//2)
        swell_start, swell_end, last_gate = start, stop, ordinal
        shape_hold = (phrase_join and symbol in vowels and (curve is None or curve_swell)
                      and event.get("namespace") is None and stop <= note["endFrame"])
        if shape_hold:
            swell_start -= history[swell_index]
            # Only the first 1.5 s and the last 750 ms affect the swell.
            limit = max(swell_start+SWELL_FRAMES, stop+SWELL_FRAMES//2)
            swell_end, last_gate = _held_end(events, ordinal, notes, curves, repeat_ids, limit,
                                             curve_swell, caps.get("plainHold", False), wide_ids=wide_ids)
        close_support = (caps.get("closeSupport") and symbol in vowels and source[0] < 400
                         and not (tune_carry or high_vowels))
        close_elapsed = 0
        close_target = None
        carry_fraction = 1.
        close_start, close_end = start, stop
        join_curves = caps.get("curveJoin", False)
        if close_join and close_support and (curve is None or join_curves) and stop <= note["endFrame"]:
            # A run needs only its first 100 ms for depth and its last 30 ms
            # for release. Preserve filter memory even through very short gates.
            close_elapsed = history[high_index]
            close_start -= close_elapsed
            limit = max(close_start+RATE//10, stop+RATE*30//1000)
            close_end, close_last = _held_end(events, ordinal, notes, curves, repeat_ids, limit,
                                              join_curves, caps.get("plainHold", False), wide_ids=wide_ids)
            if not dynamics and not phrase_join:
                swell_start, swell_end, last_gate = close_start, close_end, close_last
            # A separate lyric with a marked reattack has its own voiced dip.
            # Keep the resonator running underneath it, without carrying the
            # syllable envelope, pitch motion or vibrato into the next lyric.
            plain_vowel = caps.get("plainVowel", False)
            plain_pair = caps.get("plainPair") and curve is None
            if (plain_pair or (join_curves and (curve is not None or plain_vowel))) and ordinal+1 < len(events):
                right = events[ordinal+1]
                incoming = vowels.get(right["symbol"])
                # For a low second formant, move the support ceiling with
                # the parallel vowel banks to avoid an abrupt retuning.
                # Ease into the full handoff as both vowels gain room. The
                # old 100 ms gate remains available for earlier engine IDs.
                room = min(stop-start, right["endFrame"]-stop)
                graded = (caps.get("shortHandoff") or (caps.get("briefSlide") and glide)
                          or (brief_repeat and repeat_out))
                handoff = _brief_fraction(room) if graded else float(room >= RATE//10)
                if (caps.get("briefCoreJoin") and note["midi"] >= 73 and curve is None
                        and right["resolvedNoteId"] not in curves
                        and right["id"] not in repeat_ids and {symbol, right["symbol"]} == {"i", "y"}
                        and (note["midi"] == notes[right["resolvedNoteId"]]["midi"]
                             or (small_step and glide))):
                    # Keep the high front vowels on one support envelope.
                    # Back vowels can retune its ceiling across the fundamental.
                    # Once the normal pitch slide spans 10 ms, return to
                    # its regular filter handoff. Unisons have no slide.
                    amount = _ease((RATE/16-room)/(RATE/80)) if small_step else 1.
                    handoff += amount*(_front_fraction(room)-handoff)
                if (caps.get("backVowelJoin") and incoming and note["midi"] >= 73 and curve is None
                        and right["resolvedNoteId"] not in curves and right["id"] not in repeat_ids
                        and {symbol, right["symbol"]} == {"i", "u"}
                        and (note["midi"] == notes[right["resolvedNoteId"]]["midi"]
                             or (small_step and glide))):
                    back_pitch = note["midi"] if symbol == "u" else notes[right["resolvedNoteId"]]["midi"]
                    hz_at_join = 440*2**((back_pitch-69)/12)
                    # As F0 crosses the support ceiling of /u/, moving the
                    # resonator through it can accent the very peak we want
                    # to avoid. On return, fade back in from the /i/ bank.
                    f2 = min(source[1], incoming[1])
                    margin = .8*f2-hz_at_join
                    amount = _ease(margin/100.)
                    if (symbol == "i" and small_step and -200 <= interval < 0
                            and caps.get("backArrival")):
                        # A descending glide can land just below the /u/ ceiling.
                        # Retain some support through the approach, then
                        # fade it out as the fundamental reaches the ceiling.
                        amount = max(amount, .62*_ease(margin/5.))
                    if symbol == "u" and small_step:
                        # Follow the departing glide into the higher /i/ bank.
                        amount = 1.
                        if caps.get("exitRamp") and blend_vowels:
                            # Keep the /u/ support stationary until the oral
                            # tract or the pitch starts moving. A rapid rise
                            # above the ceiling still needs an earlier lead.
                            align = _ease((RATE/16-room)/(RATE/80))
                            if interval > 0:
                                align *= 1-_ease(-margin/10.)*_ease((.040*RATE-room)/(.015*RATE))
                            width = max(transition, glide)
                            resonance_ramp -= align*max(0., resonance_ramp-width)
                    elif symbol == "u":
                        amount = (_ease((margin+40)/40.)
                                  + _ease((-margin-90)/45.)*_ease((f2+110-hz_at_join)/110.))
                    if small_step:
                        amount *= _ease((RATE/16-room)/(RATE/80))
                    handoff += amount*(_front_fraction(room)-handoff)
                distinct = (incoming and incoming != source and incoming[0] < 400
                            and (blend_vowels or min(source[1], incoming[1])*.8 >= 820)
                            and right["alphabet"] == "ipa"
                            and (right["id"] not in repeat_ids or (repeat_out and caps.get("closeReattack")))
                            and event.get("namespace") is None and right.get("namespace") is None
                            and right["startFrame"] == stop == note["endFrame"]
                            and handoff > 0)
                if repeat_out or distinct:
                    next_note = notes[right["resolvedNoteId"]]
                    # Plain notes can share resonance across a change of vowel,
                    # but never infer a held lyric from a repeated IPA symbol.
                    match = (plain_pair and distinct and next_note["id"] not in curves
                             and (note["midi"] == next_note["midi"] or (
                                 caps.get("slideHandoff") and glide)))
                    # A marked repeated vowel has a separate amplitude dip.
                    # Share only its support filter when absolute pitch meets.
                    repeat_support = repeat_out and caps.get("reattackSupport")
                    if repeat_support and curve is None and next_note["id"] not in curves:
                        # The explicit slide shares a continuous pitch across
                        # the attack. A plain interval still resets the filter.
                        match = note["midi"] == next_note["midi"] or (
                            outgoing != 0 and caps.get("reattackSlideSupport"))
                    if (next_note["startFrame"] == stop and right["endFrame"] <= next_note["endFrame"]
                            and (match or (join_curves and _matching_pitch(
                                note, next_note, curves, plain_vowel and (distinct or repeat_support))))):
                        close_end = right["endFrame"]
                        if distinct:
                            carry_fraction = handoff
                            close_target = incoming
                            if handoff < 1:
                                # Extend only the support envelope, never the
                                # note, the phoneme gate or the PCM interval.
                                close_end = stop+round(handoff*min(RATE//10, close_end-stop))
        ending = 0
        end_weight = 1.
        rest_blend = 0.
        if glottal and (symbol in vowels or nasal or voiced_z or voiced_stop or tap or semivowel) and (
                last_gate + 1 == len(events) or events[last_gate+1]["startFrame"] > swell_end):
            # The final breath can start before a short last note.
            release = min(864, (swell_end-swell_start)//2)
            if dynamics:
                span = PHRASE_END
                if short_rest and last_gate+1 < len(events):
                    upcoming = events[last_gate+1]
                    if upcoming["alphabet"] == "ipa" and upcoming["symbol"] in caps["supportedIPA"]:
                        # A brief articulation gap need not sound like a full breath.
                        gap = upcoming["startFrame"] - swell_end
                        rest_blend = 1 - _ease(gap/FULL_REST)
                        span -= round(rest_blend*(PHRASE_END-RATE*55//1000))
                        end_weight -= .78*rest_blend
                ending = min(span, (swell_end-swell_start)//2)
        gap_balance = 0.
        balance_end = 0.
        if (caps.get("cycleRelease") and release and ending and symbol in vowels
                and event.get("namespace") is None and curve is None
                and stop == end == swell_end == note["endFrame"] and not caps.get("finalBreath")):
            # Reserve up to seven cycles for the last voiced decay at low pitches.
            # Leave the oscillator, the resonance tail and authored bends alone.
            hz = 440*2**((note["midi"]-69)/12)
            span = min(.036*RATE,7*RATE/hz)
            if caps.get("balancedCycles"):
                # A time floor keeps the decay from collapsing near G4.
                # Return to the original high-register envelope over one octave.
                floor = .028-.010*_ease((note["midi"]-69)/12)
                span = max(span,floor*RATE)
            weight = _ease((stop-start-.300*RATE)/(.200*RATE))
            release += round(weight*max(0,span-release))
            if caps.get("vowelRelease"):
                # Avoid sub-cycle windows in the bass and leave high notes alone.
                balance_end = weight*_ease((hz-250)/100)*_ease((600-hz)/120)
        # Let the resonators decay before the hiss. Retain the first half
        # of the vowel and do not alter the oscillator or friction clocks.
        settle_s = 0
        if (caps.get("gapSJoin") and symbol in vowels and stop == swell_end
                and event.get("namespace") is None and ordinal+1 < len(events)):
            right = events[ordinal+1]
            if (right["symbol"] == "s" and right["alphabet"] == "ipa"
                    and right.get("namespace") is None and right["startFrame"] == stop
                    and right["unit_id"] != event["unit_id"]
                    and right["resolvedNoteId"] != note["id"]
                    and right["endFrame"] == notes[right["resolvedNoteId"]]["startFrame"]):
                release = min(ahead, RATE*16//1000, (stop-start)//2)
                settle_s = min(RATE*4//1000, release//4)
        gate_s = 0.
        if (caps.get("gateSRelease") and symbol in vowels and not release
                and ordinal+1 < len(events) and stop == note["endFrame"] == swell_end
                and event["alphabet"] == "ipa" and event.get("namespace") is None):
            right = events[ordinal+1]
            if (right["symbol"] == "s" and right["alphabet"] == "ipa"
                    and right.get("namespace") is None and right["unit_id"] == event["unit_id"]
                    and right["resolvedNoteId"] != note["id"]
                    and right["startFrame"] == stop == notes[right["resolvedNoteId"]]["startFrame"]):
                # Reserve the first half of the vowel and leave room for the
                # unvoiced onset inside the declared lookahead.
                ms = RATE//1000
                gate_span = min(18*ms,(stop-start)//2,ahead-18*ms)
                gate_settle = 0
                mode = caps.get("sGatePlan",{}).get(right["id"],
                                                    "cycle" if caps.get("cycleSRelease") else "gate")
                if mode == "cycle":
                    hz = 440*2**((note["midi"]-69)/12)
                    gate_settle = min(gate_span//3,round(RATE/hz))
                gate_s = (.42*_ease((stop-start-16*ms)/(8*ms))
                          *_ease((right["endFrame"]-stop-8*ms)/(10*ms)))
                if mode == "off":
                    gate_s = 0.
                matched_gates.add(right["id"])
        coda_span = 0
        if (soft_end and caps.get("stopEnding") and symbol in vowels and ordinal+2 == len(events)
                and event.get("namespace") is None and swell_end == stop and swell_start == start):
            # A final unvoiced stop closes the same syllable. Reserve room
            # for its entire gate inside the existing phrase lookahead.
            coda = events[ordinal+1]
            length = coda["endFrame"]-stop
            if (coda["startFrame"] == stop and coda["endFrame"] == note["endFrame"] == end
                    and coda["alphabet"] == "ipa" and coda.get("namespace") is None
                    and coda["symbol"] in ("p", "t", "k") and coda["symbol"] in caps["supportedIPA"]
                    and coda["unit_id"] == event["unit_id"] and coda["resolvedNoteId"] == note["id"]):
                room = min((stop-start)//2, PHRASE_END-length, RATE*160//1000)
                strength = _ease((room-.050*RATE)/(.060*RATE))*_ease(length/(.030*RATE))
                if strength:
                    coda_span = room
                    coda_strength = strength
                    release = max(release, round(RATE*.024*strength))
        rest_taper = min(144, (swell_end-swell_start)//2) if rest_blend else 0
        taper_depth = _ease(2*rest_blend)
        # A bounded excerpt may end in the gap before the next onset is
        # visible. The PCM body still establishes silence after this gate.
        gap_after = (events[last_gate+1]["startFrame"] > swell_end
                     if last_gate+1 < len(events) else
                     caps.get("restEdgeOnly") and swell_end < end)
        if caps.get("restEdge") and symbol in vowels and gap_after:
            # The vocal tract resets at silence even when the phrase fade
            # is already deep. Keep its residual from ending on a step.
            rest_taper = min(RATE*3//1000, max(1, (swell_end-swell_start)//2))
            taper_depth = 1.
        soften = soft_end and ending and symbol in vowels and ending >= RATE//20
        release_weight = 1. if soften else 0.
        exhale = 0
        breath_tail = 0.
        terminal_depth = 0.
        breath_fade = 0.
        close_tail = 0.
        rest_support = 0.
        if (caps.get("closeTail") and close_support and ending and ordinal+1 == len(events)
                and symbol in ("i", "u", "ɯ") and curve is None and event.get("namespace") is None
                and start == swell_start == note["startFrame"] and stop == close_end == note["endFrame"]):
            fundamental = 440*2**((note["midi"]-69)/12)
            close_tail = _ease((fundamental-440)/130)*_ease((stop-start-.450*RATE)/(.250*RATE))
            # Bring the resonance fade closer to the final glottal decay.
            release -= round(close_tail*max(0, release-RATE*.014))
        if (caps.get("finalBreath") and symbol in vowels and ending and ordinal+1 == len(events)
                and event.get("namespace") is None and stop == swell_end == note["endFrame"]):
            # There is no following rest event to start a terminal exhalation.
            # Keep its source inside the last vowel and let the existing tract
            # decay into the declared tail, if one is available.
            terminal_depth = _ease((stop-start-.060*RATE)/(.080*RATE))
            if terminal_depth:
                if stop < end:
                    # A padded voice has silence here instead of the filter tail.
                    rest_taper = RATE//200
                    taper_depth = terminal_depth
                exhale = min(RATE*60//1000, ending, (stop-start)//2)
                air_share = .78*terminal_depth
                release_seed = _friction_seed(initial_seed, stop-exhale)
                if (caps.get("breathFade") and curve is None and start == swell_start == note["startFrame"]
                        and not (hold_in or repeat_in or close_tail)):
                    breath_fade = _ease((stop-start-.400*RATE)/(.300*RATE))
        if (caps.get("breathRelease") and symbol in vowels and ending and last_gate == ordinal
                and stop == swell_end and ordinal+1 < len(events)):
            gap = events[ordinal+1]["startFrame"]-stop
            if gap > 0:
                # The rest resets the tract. Bring the residual oscillation to
                # zero inside this vowel, without adding samples in the gap.
                rest_taper = min(RATE//200, max(1, (stop-start)//2))
                taper_depth = 1.
                if caps.get("briefGapRelease") and gap < RATE*.040 and swell_start == start:
                    following = events[ordinal+1]
                    phrase = phrase_ids.get(event["unit_id"])
                    next_id = following["resolvedNoteId"]
                    # A written release may precede the note end. Match the
                    # same audible gap when the next note is not overlapped.
                    early_vowel = (caps.get("gapVowelBalance") and start == note["startFrame"]
                                   and stop < note["endFrame"] <= following["startFrame"]
                                   and not (hold_in or hold_out or repeat_in or repeat_out))
                    # Respect active bends. Reintroduce short-gap shaping
                    # gradually after a linear bend has returned to zero.
                    gap_weight = 1. if curve is None else 0.
                    if (caps.get("gapVowelBalance") and caps.get("settledRelease")
                            and curve is not None and event["alphabet"] == "ipa"
                            and start == note["startFrame"] and stop <= note["endFrame"]
                            and not (hold_in or hold_out or repeat_in or repeat_out)):
                        gap_weight = _settled_release(curve, stop)
                    direct_vowel = (following["symbol"] in vowels and next_id not in curves
                                    and (stop == note["endFrame"] or early_vowel)
                                    and following["startFrame"] == notes[next_id]["startFrame"]
                                    and event["unit_id"] != following["unit_id"])
                    pickup = (following["symbol"] in ("m", "n", "s")
                              and following["endFrame"] == notes[next_id]["startFrame"])
                    if (phrase and phrase == phrase_ids.get(following["unit_id"])
                            and event.get("namespace") is None and following.get("namespace") is None
                            and following["alphabet"] == "ipa" and (pickup or direct_vowel)
                            and following["symbol"] in caps["supportedIPA"] and gap_weight
                            and next_id != note["id"]):
                        if (caps.get("gapVowelBalance") and start == note["startFrame"]
                                and stop <= note["endFrame"] and not (hold_in or repeat_in)):
                            gap_balance = (gap_weight * _ease((stop-start-.060*RATE)/(.040*RATE))
                                           * _ease((.040*RATE-gap)/(.010*RATE)))
                        # Keep two periods for the final voiced decay and leave
                        # the existing five-ms residual taper inside this gate.
                        hz = 440*2**((note["midi"]-69)/12)
                        floor = .007 if direct_vowel else .010
                        short = min(release, max(RATE*floor, 2*RATE/hz))
                        release -= round(gap_weight*(release-short)*(1-_ease(gap/(RATE*.040))))
                if (caps.get("closePhrases") and gap < RATE*.060 and curve is None
                        and swell_start == start == note["startFrame"] and stop == note["endFrame"]
                        and not (hold_in or hold_out or repeat_in or repeat_out)
                        and event.get("namespace") is None):
                    upcoming = events[ordinal+1]
                    if (upcoming["alphabet"] == "ipa" and upcoming.get("namespace") is None
                            and upcoming["symbol"] in caps["supportedIPA"]):
                        # A tiny written separation must remain silent. Scale
                        # the breath and pitch fall without moving either gate.
                        room = _ease((stop-start-.400*RATE)/(.200*RATE))
                        link = room*(1-_ease(gap/(RATE*.060)))
                        end_weight *= 1-link
                        hz = 440*2**((note["midi"]-69)/12)
                        floor = max(RATE*.007, 2*RATE/hz)
                        release -= round(link*max(0., release-floor))
                if caps.get("gradualRelease") and swell_start == start:
                    # Use the vowel duration, independent of any short-rest
                    # adjustment to the length of the phrase envelope.
                    release_weight = _ease((stop-start-RATE*.060)/(RATE*.080))
                if release_weight:
                    exhale = min(RATE*60//1000, ending, (stop-start)//2)
                    air_share = release_weight*_ease((gap-ENTRY_DRY)/(RATE*.13))*_ease(exhale/(RATE*.05))
                    settled = 1. if curve is None else 0.
                    if (caps.get("settledRelease") and curve is not None and event["alphabet"] == "ipa"
                            and start == note["startFrame"] and not (hold_in or repeat_in)):
                        settled = _settled_release(curve, stop)
                    # An explicitly shortened vowel may release before its note ends.
                    # Keep the air source inside the authored gate, never in the rest.
                    early = (caps.get("earlyBreathTail") and start == note["startFrame"]
                             and stop < note["endFrame"] and not (hold_in or repeat_in)
                             and events[ordinal+1]["resolvedNoteId"] != note["id"])
                    if (caps.get("breathTail") and swell_start == start and settled
                            and event.get("namespace") is None and (stop == note["endFrame"] or early)):
                        tail_weight = _ease((stop-start-.45*RATE)/(.25*RATE))
                        breath_tail = air_share*tail_weight
                        if caps.get("mediumBreathTail"):
                            # Let the periodic drive subside earlier, keeping the
                            # pressure of the existing air source inside the gate.
                            medium = _ease((stop-start-.16*RATE)/(.12*RATE))
                            breath_tail += min(.45, air_share)*medium*(1-tail_weight)
                        breath_tail *= settled
                        if (caps.get("restCloseTail") and close_support and symbol in ("i","u","ɯ")
                                and start == note["startFrame"] and stop == close_end):
                            # Keep the upper vowel resonance through the last pulses,
                            # with no change to the air source or the gate.
                            hz_tail = 440*2**((note["midi"]-69)/12)
                            rest_support = (settled*_ease((hz_tail-440)/90)*_ease((gap-ENTRY_DRY)/(.060*RATE))
                                          *_ease((stop-start-.16*RATE)/(.10*RATE)))
                        release -= round(breath_tail*max(0, release-RATE*.011))
                    release_seed = _friction_seed(initial_seed, stop-exhale)
        (a, b, c), (d, e, f), (g, h, k) = coefficients(tap_from or source)
        opening = caps.get("nasalBlend") and nasal and target is not None and next_symbol in vowels
        nasal_damping = 0.
        if (caps.get("wideM") and opening and symbol == "m" and approach and history[-1] > 1200
                and event["alphabet"] == "ipa" and event.get("namespace") is None
                and following.get("namespace") is None and following["unit_id"] == event["unit_id"]
                and following["resolvedNoteId"] == note["id"] and following["startFrame"] == stop
                and curve is None and stop == note["startFrame"] and approach == stop-start):
            # A high descent into an open vowel sweeps through the oral low
            # resonance. Close vowels already retain a stable fundamental.
            departure = note["midi"]+history[-1]/100
            nasal_damping = (_ease((history[-1]-1200)/250)*_ease((2500-history[-1])/400)
                      *_ease((departure-79)/4)*_ease((note["midi"]-61)/5)
                      *_ease((target[0]-550)/150)
                      *_ease((approach-.035*RATE)/(.020*RATE))*_ease((.090*RATE-approach)/(.010*RATE)))
        elif (caps.get("descendingNo") and opening and symbol == "n" and next_symbol == "o"
              and approach and history[-1] > 600 and approach == stop-start and curve is None
              and event["alphabet"] == following["alphabet"] == "ipa"
              and event.get("namespace") is None and following.get("namespace") is None
              and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]
              and following["startFrame"] == stop == note["startFrame"]):
            # Keep the nasal closure audible when the fundamental crosses
            # the low resonance on its way down to the rounded vowel.
            departure = note["midi"]+history[-1]/100
            nasal_damping = (_ease((history[-1]-600)/300)*_ease((1400-history[-1])/300)
                             *_ease((departure-65)/4)*_ease((65-note["midi"])/4)
                             *_ease((approach-.048*RATE)/(.012*RATE))
                             *_ease((.090*RATE-approach)/(.012*RATE)))
        # Allow the oral tract to open earlier while keeping at least 16 ms
        # of closed articulation and preserving the authored vowel boundary.
        open_pair = opening and (
            (caps.get("oralOpening") and symbol in ("m", "n") and next_symbol in ("a", "o"))
            or (caps.get("midFrontOpening") and symbol in ("m", "n") and next_symbol == "e")
            or (caps.get("miOpening") and symbol == "m" and next_symbol == "i")
            or (caps.get("niOpening") and symbol == "n" and next_symbol == "i"))
        gradual_opening = (open_pair and stop == note["startFrame"]
                           and event.get("namespace") is None and following.get("namespace") is None
                           and event["resolvedNoteId"] == following["resolvedNoteId"]
                           and stop-start > NASAL_FRAMES+RATE*16//1000)
        if gradual_opening:
            ni = symbol == "n" and next_symbol == "i"
            opening_max = NI_OPENING if ni else ORAL_OPENING
            room = 1.
            if ni:
                # Above the first vowel resonance the nasal can already dominate.
                # Retain the original release in that register and on bent notes.
                hz_at_note = 440*2**((note["midi"]-69)/12)
                room = 0. if curve else _ease((1.5*target[0]-hz_at_note)/(.5*target[0]))
                if caps.get("lowNiOpening") and not curve:
                    opening_max = _ni_span(hz_at_note, source[0])
            available = min(opening_max, stop-start-RATE*16//1000)
            transition = NASAL_FRAMES + round(room*(available-NASAL_FRAMES))
            rest_open = ((caps.get("restMOpening") and symbol=="m")
                         or (caps.get("restNOpening") and symbol=="n"))
            if (rest_open and next_symbol in ("e","o")
                    and curve is None and following["unit_id"]==event["unit_id"]):
                # A fresh closure has room for a slower opening. The saved
                # pause is also available on a resume at the nasal itself.
                span = min(RATE*46//1000,stop-start-RATE*30//1000)
                amount = _ease((history[gap_index]-ENTRY_DRY)/(ENTRY_AIR-ENTRY_DRY))
                transition += round(amount*max(0,span-transition))
        closing = (caps.get("nasalClosure") and symbol in vowels and next_attenuation is not None
                   and next_symbol in nasals)
        # Sweep nearby first resonances. For a larger opening, estimate
        # their shared energy locally so no new checkpoint fields are needed.
        if (caps.get("moraRelease") and symbol == "ɴ" and nasal and target is not None
                and next_symbol in vowels and target[0] > 1.5*source[0]
                and transition >= RATE//100
                and event.get("namespace") is None and following.get("namespace") is None
                and following["endFrame"]-stop >= transition):
            blend_vowels = True
            left_power = right_power = cross_power = 0.
        parallel = blend_vowels or ((opening or closing) and transition >= RATE//100)
        # Avoid switching tracts in one frame at the 10 ms release boundary.
        # Preserve the swept bank and its nasal damping for the shortest joins.
        nasal_mix = opening and symbol in ("m", "n") and caps.get("nasalFlow")
        nasal_mix = nasal_mix or (closing and next_symbol in ("m", "n") and caps.get("nasalEntry"))
        support_nasal = symbol in supported_nasals
        into_nasal = target is not None and next_symbol in supported_nasals
        # Reduce overlap between the nasal attack dip and the rise in
        # resonance as /m/ opens into /e/. Keep the register blend intact.
        if (nasal_attack and caps.get("meRecovery") and nasal_mix and opening
                and symbol == "m" and next_symbol == "e"):
            nasal_attack *= .45
        # Shape a fresh /na/ after the power follower. Use the same saved
        # rest duration for a full render and a resumed phrase.
        na_depth = 0.
        if (caps.get("naAttack") and nasal_mix and opening and symbol == "n"
                and next_symbol == "a" and curve is None and event.get("namespace") is None):
            # The short-rest envelope fades from 65 to 100 ms. Fill only
            # its remaining headroom, including for a short /n/ where
            # nasal_attack is already zero.
            recovery = _ease((history[gap_index]-RATE*.040)/(RATE*.060))
            na_depth = (2.5*recovery*(1.-nasal_attack/3.)
                        *_ease((stop-start-RATE*.030)/(RATE*.020)))
        balance_release = nasal_mix and opening and caps.get("nasalBalance")
        closure_balance = 0.
        long_closure = 0.
        if (nasal_mix and closing and caps.get("briefNasalClosure")
                and (caps.get("curvedClosure")
                     or (curve is None and following["resolvedNoteId"] not in curves))
                and event.get("namespace") is None and following.get("namespace") is None
                and event["unit_id"] != following["unit_id"]
                and stop < following["endFrame"] == notes[following["resolvedNoteId"]]["startFrame"]):
            # The same pulse drives both banks. Fade out correlation
            # compensation as the vowel approaches a full 50 ms gate.
            closure_balance = _ease((.050*RATE-(stop-start))/(.020*RATE))
            if caps.get("longClosure") and symbol == "a" and next_symbol == "m":
                # A strong first resonance can leave a steep drop into /m/.
                # Extend the short-gate blend gradually above A4.
                departure = notes[following["resolvedNoteId"]]["midi"]+(carry+bend_arrival)/100
                long_closure = ((1-closure_balance)*_ease((carry-95.)/105.)
                                *_ease((departure-69)/5.))
                closure_balance += long_closure
        # Use the same interval on either side of the checkpoint. The
        # stored approach includes the departure and arrival curve values.
        # Leave the small residual offsets after rests (at most 95 cents)
        # alone. Reach full strength at a two-semitone descent.
        falling_m = high_m*_ease((history[-1]-95.)/105.) if symbol == "m" and approach else 0.
        into_m = high_m*_ease((carry-95.)/105.) if next_symbol == "m" else 0.
        fall_n = caps.get("fallingN", False)
        falling_n = fall_n*_ease((history[-1]-95.)/105.) if symbol == "n" and approach else 0.
        into_n = fall_n*_ease((carry-95.)/105.) if next_symbol == "n" else 0.
        descent_in = descent_out = 0.
        if caps.get("wideNDescent"):
            # The stored interval is the same one used for the preceding blend.
            if symbol == "n" and approach:
                descent_in = _ease((history[-1]-400.)/300.)
            if next_symbol == "n":
                descent_out = _ease((carry-400.)/300.)
        if (caps.get("highRestN") and symbol=="n" and not approach and opening
                and next_symbol in ("e","o") and curve is None
                and event.get("namespace") is None and following.get("namespace") is None
                and following["unit_id"]==event["unit_id"]
                and following["resolvedNoteId"]==note["id"]
                and stop==following["startFrame"]==note["startFrame"]):
            # After silence there is no departing pitch to carry. Reuse the
            # high nasal resonance without inserting any pitch bend.
            descent_in = (_ease((history[gap_index]-ENTRY_DRY)/(ENTRY_AIR-ENTRY_DRY))
                          *_ease((stop-start-.048*RATE)/(.024*RATE)))
        focus_in = focus_out = 0.
        body_in = body_out = 0.
        if caps.get("nasalFocus"):
            # Use the same departure height on both sides of a checkpoint.
            # The nasal can already exceed the vowel above this register.
            if symbol == "n" and approach:
                departure = note["midi"]+(history[-1]+history[arrival_index])/100
                focus_in = _ease(departure-67)*_ease((74-departure)/2)
            if next_symbol == "n" and carry:
                departure = notes[following["resolvedNoteId"]]["midi"]+(carry+bend_arrival)/100
                focus_out = _ease(departure-67)*_ease((74-departure)/2)
                if caps.get("nasalBody") and symbol in vowels:
                    # Retain closure contrast after close vowels. The receiving
                    # consonant cannot inspect its predecessor after a resume.
                    body_out = _nasal_body(departure, carry)*_ease((source[0]-400)/300)
        if caps.get("nasalBody"):
            body_in = history[nasal_body_index]
            if not 0 <= body_in <= 1 or (body_in and symbol != "n"):
                raise ValueError("invalid nasal body checkpoint")
            history[nasal_body_index] = body_out
        upper_nasal = (high_n and symbol == "n") or falling_m
        nasal_return = min(RATE*32//1000, stop-start) if upper_nasal and opening else 0
        if balance_release or closure_balance:
            # Track the two banks only over this overlap. No envelope or
            # covariance state crosses the next phoneme checkpoint.
            left_power = right_power = cross_power = 0.
        if nasal_mix:
            blend_amount = _ease((transition-.005*RATE)/(.005*RATE))
            parallel = blend_amount > 0
        if parallel:
            # Drive two fixed tracts with one source. Retune neither bank
            # across the harmonics of the departing phone.
            (va, vb, vc), (vd, ve, vf), (vg, vh, vk) = coefficients(target)
            vy1 = vy2 = vz1 = vz2 = vw1 = vw2 = 0.
        match_frames = 0
        # Above the first resonance, the upper harmonics can mask the
        # fundamental. Mix a second low resonance from the same glottal pulse.
        # Share the low resonance across a linked n → ɯ transition, including
        # a request starting on the vowel. The existing core byte carries n=2.
        back_out = (unrounded and nasal_mix and opening and symbol == "n" and next_symbol == "ɯ"
                    and event.get("namespace") is None and following.get("namespace") is None
                    and stop == note["startFrame"] == following["startFrame"]
                    and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]
                    and following["endFrame"]-stop >= .060*RATE)
        back_in = unrounded and symbol == "ɯ" and history[core_index] == 2
        # Follow a fast rise near F1 without changing the excitation phase.
        # Tempo knots subdivide a linear segment but are not authored turns.
        turn_lift = 0.
        turn_power = history[1] if glottal else 0.
        if (caps.get("vowelTurn") and back_in and curve and curve["interpolation"] == "linear"
                and start == note["startFrame"] and event.get("namespace") is None):
            knots = [p for p in curve["points"] if not p.get("derived")]
            if len(knots) >= 3 and knots[0]["frame"] == start:
                first, peak, after = knots[:3]
                turn_span = peak["frame"]-start
                rise = peak["value"]-first["value"]
                fall = peak["value"]-after["value"]
                if (rise > 100 and fall > 0 and .008*RATE < turn_span < .040*RATE
                        and stop-peak["frame"] >= .040*RATE):
                    top = 440*2**((note["midi"]-69+peak["value"]/100)/12)
                    # Restore F1 over the authored descent. Finish before
                    # the next pitch target and leave the vowel edge clear.
                    turn_return, strength = _turn_release(after["frame"]-peak["frame"],
                                                          stop-peak["frame"])
                    # When F0 climbs above F1, continue the resonance rise
                    # briefly into the turn. The glottal clock stays untouched.
                    over = _ease((top-source[0])/35.)*strength
                    turn_ramp = turn_span+over*(.003*RATE)
                    turn_lift = ((32.+10.*over)*strength*_ease((rise-100)/200.)*_ease(fall/80.)
                                 *_ease((90.-abs(top-source[0]))/50.)
                                 *_ease((turn_span-.008*RATE)/(.006*RATE))
                                 *_ease((.040*RATE-turn_span)/(.012*RATE)))
        crossing_n = 0.
        if (caps.get("backCrossing") and back_out and descent_in
                and approach > .025*RATE and not nasal_damping):
            # A falling second harmonic can leave F2 ringing after it passes.
            # Use the sounding endpoints, including the authored arrival bend.
            arrival_hz = 440*2**((note["midi"]-69+history[arrival_index]/100)/12)
            departure_hz = arrival_hz*2**(history[-1]/1200)
            # Scale in across short slides. A longer nasal can sustain after
            # the 90 ms glide, so taper at the glide boundary in both cases.
            # A start just above F2 already excites the nasal resonance.
            # Keep the departure ramp narrower than the arrival ramp.
            crossing_n = (_ease((approach-.025*RATE)/(.015*RATE))*descent_in
                          *_ease((2*departure_hz-source[1])/110.)
                          *_ease((source[1]-2*arrival_hz)/300.))
        ni_lead = 0
        ni_in = ni_balance and history[high_index+3]
        if ni_in and (ni_in != 1 or symbol != "i" or not close_elapsed):
            raise ValueError("invalid ni resonance checkpoint")
        ni_depth = 0.
        ni_ceiling = 1050.
        ni_rise = 0.
        ni_span = 48*RATE//1000
        if (caps.get("niBridge") and close_join and nasal_mix and opening and symbol == "n"
                and next_symbol == "i" and target[0] < 400 and curve is None
                and event.get("namespace") is None and following.get("namespace") is None
                and stop == note["startFrame"] == following["startFrame"]
                and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]
                and following["endFrame"] <= note["endFrame"]
                and (not approach or abs(history[-1]) <= 100)):
            pitch = 440*2**((note["midi"]-69)/12)
            if ni_balance:
                ni_depth = _ni_resonance(pitch, target[1], caps.get("niRange"))
            # Withdraw support as F0 exceeds the 1050 Hz resonance ceiling.
            register = _ease((pitch-700)/110)*_ease((1100-pitch)/50)
            if caps.get("niRange"):
                # Leave space below F2 and ease out before the bank loses F0.
                register = _ease((pitch-700)/110)*_ease((.65*target[1]-pitch)/170)
            # Warm the low pole before H3 reaches the upper front-vowel band.
            if ni_balance:
                register = max(register, _ease((pitch-610)/120)*_ease((860-pitch)/65))
            amount = (register*_ease((stop-start-.048*RATE)/(.016*RATE))
                      *_ease((.160*RATE-stop+start)/(.040*RATE))
                      *_ease((following["endFrame"]-stop-.100*RATE)/(.030*RATE)))
            lead_time = .019
            if ni_balance:
                lead_time += .004*_ease((810-pitch)/85)
            ni_lead = round(lead_time*RATE*amount)
            ni_depth *= _ease(ni_lead/(.010*RATE))
            if caps.get("niRange"):
                ni_ceiling += (.65*target[1]-1050.)*_ease(ni_lead/(.006*RATE))
                ni_rise = _ease((pitch-990)/120)
                ni_span += round(ni_rise*min(30*RATE//1000, max(0, stop-start-52*RATE//1000)))
            ms = RATE//1000
            close_low1 = close_low2 = 0.
        if close_support:
            if ni_in:
                ni_depth = _ni_resonance(440*2**((note["midi"]-69)/12), source[1], caps.get("niRange"))
                if caps.get("niRange"):
                    ni_ceiling += (.65*source[1]-1050.)*_ease(close_elapsed/(.006*RATE))
                ni_depth *= _ease(close_elapsed/(.010*RATE))
            close_low1, close_low2 = history[high_index+1:high_index+3] if close_elapsed else (0., 0.)
            run_frames = close_end-close_start
            i_weight = 0.
            if (caps.get("iResonance") and not caps.get("upperI") and symbol=="i" and curve is None
                    and not (air_in or breath or hold_in or repeat_in)
                    and start == close_start == note["startFrame"] and stop == close_end
                    and event["alphabet"]=="ipa" and event.get("namespace") is None):
                # A nearby harmonic already supplies energy at the second formant.
                f0 = 440*2**((note["midi"]-69)/12)
                distance = abs(source[1]-round(source[1]/f0)*f0)
                # The short-vowel ramp already scales with duration. Let its
                # low component meet the long-vowel attack time continuously.
                i_duration_weight = _ease((run_frames-.080*RATE)/(.030*RATE))
                if caps.get("briefIResonance"):
                    i_duration_weight = _ease((run_frames-.030*RATE)/(.015*RATE))
                i_weight = (_ease((f0-600)/55)*_ease((920-f0)/70)
                            *_ease((distance-70)/85)*i_duration_weight)
            core_advance = 0.
            core_mix = 1.
            core_dry = core_wet = 0.
            if (nasal_core and history[core_index] and symbol in ("ɯ", "u")
                    and start == close_start == note["startFrame"]
                    and event.get("namespace") is None):
                # Fix the ramp length at the authored arrival pitch. The resonator
                # and its lift still track each frame, even across a later bend.
                arrival = note["midi"]+(curve["points"][0]["value"]/100 if curve else 0.)
                length = (stop-start)/RATE
                amount = (_ease((length-.024)/.036) if caps.get("shortCloseSupport")
                          else _ease((length-.060)/.040))
                if nu_onset and history[core_index] == 2:
                    # Advance F0 only where neither F0 nor H2 is close to F2.
                    # Keep the normal attack on bends and short gates.
                    hz_in = 440*2**((arrival-69)/12)
                    room = min(source[1]-hz_in, 2*hz_in-source[1])
                    if curve is None and symbol == "u":
                        # Blend the completed attack, not the time constant of the
                        # power follower. Small advances can steepen the second pulse.
                        core_advance = .56
                        core_mix = (_ease((room-160)/100)*_ease((arrival-71)/3)
                                        *_ease((length-.080)/.060))
                else:
                    core_advance = .48*_ease((arrival-69)/5.)*amount
            entry_support = (air_weight*_ease((source[1]-1200)/500.)
                             if onset and caps.get("voicedEntry") else 0.)
            after_sh = sh_entry and history[palatal_index] == 2 and symbol == "i"
            if after_sh:
                entry_support = .70*_ease(air_in/576.)
            elif breath and caps.get("sEntry"):
                # The saved /s/ duration also drives the incoming noise.
                # Keep the release intact and bring the vowel forward gradually.
                entry_support = .70*_ease(breath/576.)*_ease((source[1]-1200)/500.)
            if caps.get("fricativeLevel") and symbol == "i" and (after_sh or breath):
                # A longer unvoiced lead-in lets the power follower decay
                # further. Crossfade a reference follower for the attack only.
                match_frames = min(stop-start, RATE*75//1000)
                reference_power = .06*math.exp(-.050/.065)
            normal_depth = _ease((run_frames-RATE*.060)/(RATE*.040))
            # Bring the first resonance in sooner on a short high /i/.
            # Stay clear of air attacks, held runs and the high-register
            # harmonics that already carry the vowel near F2.
            front_i = 0.
            upper_i = 0.
            if (caps.get("frontI") and symbol == "i" and curve is None and not (air_in or breath)
                    and start == close_start == note["startFrame"] and stop == close_end
                    and not (hold_in or repeat_in) and event.get("namespace") is None):
                fundamental_i = 440*2**((note["midi"]-69)/12)
                ceiling = 790. if caps.get("upperI") else 665.
                if caps.get("upperI"):
                    # Spread the opening over more cycles in the upper
                    # register to avoid moving the step to the boundary.
                    upper_i = _ease((fundamental_i-580.)/45.)
                front_i = (_ease((fundamental_i-425.)/65.)*_ease((ceiling-fundamental_i)/85.)
                           *_ease((run_frames-RATE*.050)/(RATE*.030))
                           *_ease((RATE*.240-run_frames)/(RATE*.080)))
            short_close = caps.get("shortCloseSupport") and run_frames < RATE//10
            if short_close:
                # Fit both edges inside the vowel and meet the long-vowel
                # response at 100 ms, even when a held run spans notes.
                brief_depth = _ease((run_frames-RATE*.012)/(RATE*.038))
                brief_ramp = run_frames*.30
                high_extra = 0.
                if caps.get("briefCoreSupport") and run_frames < RATE*.050:
                    # At high pitch a brief vowel can lose its fundamental
                    # before its tract reaches the next vowel.
                    high_extra = _ease((run_frames-RATE*.012)/(RATE*.016))-brief_depth
            dual = (close_target is not None and blend_vowels
                    and (blend_amount == 1 or caps.get("gradedCloseBlend"))
                    and min(source[1], close_target[1])*.8 < 820)
            if dual:
                # Spread the phase rotation over more cycles at high pitches.
                right_curve = curves.get(next_note["id"])
                # Pitch offsets are cents. The current breath onset above
                # is a frame count and must survive until the pulse loop.
                arrival_cents = right_curve["points"][0]["value"] if right_curve else 0
                boundary_hz = 440*2**((next_note["midi"]-69+arrival_cents/100)/12)
                width = min(RATE*60//1000, (stop-start)//2)
                transition += round(carry_fraction*blend_amount*max(0, width-transition)*_ease((boundary_hz-900)/80.))
        support = 0.
        join_out = False
        recover_mid = (caps.get("highMidRecovery") and symbol in ("e","o")
                       and curve is None and event.get("namespace") is None)
        if high_vowels and symbol in vowels and stop-start >= RATE//10:
            fundamental, support = _high_support(note["midi"], source)
            if support:
                (ra, rb, rc), = coefficients((fundamental+40,))
                r1 = r2 = 0.
                ramp = min(RATE*55//1000, (stop-start)//2)
                join_in = high_join and history[high_index]
                if join_in:
                    r1, r2 = history[high_index+1:high_index+3]
                if high_join and curve is None and ordinal+1 < len(events):
                    right = events[ordinal+1]
                    if (_held_pair(event, right, notes) and right["resolvedNoteId"] not in curves
                            and right["endFrame"]-stop >= RATE//10 and right["id"] not in repeat_ids):
                        midi = notes[right["resolvedNoteId"]]["midi"]
                        next_hz, next_support = _high_support(midi, source)
                        join_out = bool(next_support and (glide or midi == note["midi"]))
        tune_in = tune_carry and history[tune_index] and symbol in vowels
        if tune_in or tune_out:
            ramp_frames = min(RATE*35//1000, (stop-start)//2)
            tune_stop = stop if tune_out or not target else stop-transition
            ramp_frames = max(1, min(ramp_frames, (tune_stop-start)//2))
            return_frames = min(ramp_frames, RATE*18//1000)
            base_low = coefficients((source[0],))[0]
            ceiling = min(2.25*source[0], .8*source[1], 760.)
            original_ceiling = ceiling
            # Avoid losing the fundamental above the old F1 ceiling, while
            # keeping separation from F2 on both sides of a checkpoint.
            if caps.get("riseLevel") and symbol in ("ɯ", "u"):
                ceiling = min(2.65*source[0], .8*source[1], 900.)
            focus = carry_detail and caps.get("carryFocus")
            if focus:
                # A rising slide may pass through F2/2 and settle well above it.
                arrival = note["midi"]+(interval/100 if tune_out else 0.)
                above = 880*2**((arrival-69)/12)-source[1]
                arrival_weight = _ease((160-above)/80.)
                if tune_in and tune_out:
                    initial_above = 880*2**((note["midi"]-69)/12)-source[1]
                    initial_weight = _ease((160-initial_above)/80.)
        hold = job.get("endPitch") == "hold-last-frame/1" and start < note["endFrame"] < stop
        cents = 0
        out_half = min(out_room//2, _slide_half(outgoing, wide_slide))
        in_half = min(in_room//2, _slide_half(incoming_cents, wide_slide))
        core_ratio = 1.
        if repeat_in and repeat_out and caps.get("reattackCore"):
            # A level neighbour still marks a syllable boundary. Keep
            # the moving side out of the middle third in that case too.
            if incoming_cents and outgoing:
                core_ratio = min(1., (stop-start)*2/(3*(in_half+out_half)))
            elif incoming_cents or outgoing:
                moving_half = in_half if incoming_cents else out_half
                core_ratio = min(1., (stop-start)/(3*moving_half))
        # Both sides identify the arriving phone, including a resume
        # at the boundary. Keep the gate and pitch trajectory unchanged.
        light_out = repeat_out and following["id"] in light_ids
        light_in = repeat_in and event["id"] in light_ids
        # For brief light articulations both sides use the same duration
        # saved by briefReattack. Preserve the central vowel and timing.
        light_fall = .42
        light_lift = 0.
        if caps.get("briefLight"):
            light_fall -= .11*_ease((.100*RATE-out_room)/(.040*RATE))
            light_lift = .11*_ease((.100*RATE-in_room)/(.040*RATE))
        fall_repeat = out_room*24//100
        rise_repeat = in_room*32//100
        # Measure the dry vowel after glottal normalization. Keep phrase
        # dynamics, breaths and authored attacks outside this local follower.
        rounded_level = (caps.get("roundedLevel") and symbol in ("y", "u")
                         and event.get("namespace") is None and not (repeat_in or repeat_out)
                         and stop-start > RATE*.050)
        if rounded_level:
            rounded_power = rounded_mean = .09
            rounded_room = _ease((stop-start-RATE*.050)/(RATE*.040))
        inflection = 0.
        if (caps.get("sInflection") and breath and attack and curve is None
                and start == note["startFrame"] and stop <= note["endFrame"]
                and not (hold_in or repeat_in or event.get("namespace"))):
            # Use the same breath history on a resumed vowel. Settle before
            # mid-vowel, leaving the second half for a slide or a release.
            pressure = _phrase_level(history[3], 0, stop-start, False, 0,
                                     prior=breath_mix, limit=breath_limit)
            fresh = _ease((1.08-pressure)/.36)
            extent = min(stop-start, note["endFrame"]-start)
            inflection = _ease((extent-.050*RATE)/(.055*RATE))*_ease(history[0]/(.025*RATE))
            # Give each attack its own settling time without shifting either
            # the phoneme clock or the note. Stable on a checkpoint restart.
            voice_key = zlib.crc32(job["voice"]["id"].encode("utf8"))
            settle_fraction = (zlib.crc32(event["id"].encode("utf8"), voice_key) & 65535)/65535
            settle = min(.090*RATE, extent/2)*(.82+.18*settle_fraction)
            scoop = inflection*(7+11*fresh)
            soften_s = inflection*(1.3-.6*fresh)
        # Apply the same duration ramp inside a phrase. Only release
        # pitch depends on a following rest, never the early swell.
        graded = (caps.get("phraseArc") and not vibrato_join and curve is None
                  and symbol in vowels and event.get("namespace") is None
                  and start == note["startFrame"] == swell_start
                  and stop == note["endFrame"] == swell_end
                  and not (hold_in or hold_out or repeat_in or repeat_out)
                  and stop-start > .400*RATE)
        # An isolated final vowel can grow into vibrato over 400–600 ms.
        # Do not reinterpret authored bends or a checkpointed tied-note run.
        cadence = (caps.get("smoothCadence") and not vibrato_join and ending and curve is None
                   and symbol in vowels and event.get("namespace") is None
                   and ordinal+1 == len(events) and start == note["startFrame"] == swell_start
                   and stop == note["endFrame"] == swell_end and not (hold_in or repeat_in)
                   and stop-start > .400*RATE)
        cadence = cadence or graded
        release_mix = 1.
        if graded:
            # A brief rest calls for less pitch relaxation than the end
            # of the song. Longer sustains have room for a deeper descent.
            release_mix = 0.
            if ending:
                length_mix = _ease((stop-start-.55*RATE)/(.50*RATE))
                pause_mix = .8 if ordinal+1 < len(events) else 1.
                release_mix = end_weight*pause_mix*(.5+.5*length_mix)
        if cadence:
            motion_depth = _ease((stop-start-.400*RATE)/(.200*RATE))
            if motion is None:
                motion = _vibrato_window(event, note, None, job["voice"]["id"], short_exit=True)
                if rate_override is not None:
                    motion = (motion[0], motion[1], rate_override, motion[3])
                balance = level_vibrato
        # A following consonant shortens the nucleus without shortening the
        # note. Use the vowel clock and the same ramp as full-note cadences.
        nucleus = 0.
        if (vibrato and not vibrato_join and caps.get("nucleusVibrato") and motion is None and symbol in vowels
                and not (hold_in or hold_out or repeat_in or repeat_out)):
            nucleus = _nucleus_depth(event, note, curve)
            if nucleus:
                motion_depth = nucleus
                motion = _vibrato_window(event, note, None, job["voice"]["id"], short_exit=True)
                if rate_override is not None:
                    motion = (motion[0], motion[1], rate_override, motion[3])
                balance = level_vibrato
        air_pitch = fall_pitch = 0.
        if (caps.get("phraseContour") and symbol in vowels and curve is None
                and event.get("namespace") is None and start == note["startFrame"]
                and stop <= note["endFrame"] and not (hold_in or repeat_in) and (not motion or cadence or nucleus)):
            # Keep scored curves, legato slides and sustained vibrato independent.
            # The incoming air span and breath age are checkpointed.
            length = stop-start
            room = _ease((length-.060*RATE)/(.060*RATE))
            if air_in and not (approach or incoming_cents or inflection):
                pressure = _phrase_level(history[3], 0, length, False, 0,
                                         prior=breath_mix, limit=breath_limit)
                air_pitch = room*_ease(air_in/(.010*RATE))*(8+8*_ease((pressure-.72)/.36))
                air_settle = min(length/2, .080*RATE)
            if ending and swell_end == stop and swell_start == start and not (outgoing or glide):
                fall_span = min(ending, .120*RATE)
                fall_pitch = 24*room*end_weight*_ease((fall_span-.030*RATE)/(.060*RATE))
        if nucleus:
            air_pitch *= 1-nucleus
            fall_pitch *= 1-nucleus
        held_release = 0.
        if cadence:
            # Blend from the short-note contour without doubling its pitch fall.
            air_pitch *= 1-motion_depth
            fall_pitch *= 1-motion_depth
            relax_span = max(.220*RATE, RATE/motion[2])
        if (caps.get("heldRelease") and motion and ending and curve is None
                and symbol in vowels and event.get("namespace") is None
                and ordinal+1 == len(events) and start == note["startFrame"]
                and stop == note["endFrame"] == motion[1] and swell_start == start
                and not (hold_in or repeat_in or continue_motion)):
            # Reserve at least 220 ms even when a fast final cycle is
            # shorter. An isolated final note has a 260 ms phrase release.
            held_release = _ease((stop-start-.600*RATE)/(.250*RATE))
            relax_span = max(.220*RATE, RATE/motion[2])
        # Limit closure lengthening on sustained /e/. The upper vowel
        # harmonics otherwise fade early and reappear in the last breath.
        clear_e = held_release if caps.get("clearFinalE") and symbol == "e" else 0.
        rest_e = 0.
        rest_trim = 0.
        rest_air = 0.
        if (caps.get("clearRestE") and breath_tail and symbol == "e" and motion
                and ordinal+1 < len(events) and start == note["startFrame"]
                and stop == motion[1] and not (hold_in or repeat_in or continue_motion)):
            # Retain some periodic upper harmonics as the pre-rest breath
            # grows. Crossfade by duration and rest depth, leaving F0 alone.
            rest_e = breath_tail*_rest_e_depth(note["midi"], stop-start)
            regular = breath_tail*_ease((stop-start-.600*RATE)/(.200*RATE))
            rest_trim = .128*(rest_e-regular)
            # Filter only the turbulent component. The memory belongs to
            # this vowel, so a resumed event needs no preceding noise history.
            rest_air = _rest_e_air(note["midi"], rest_e)
            rest_memory = 0.
        if clear_e:
            upper_e = _ease((note["midi"]-50)/12)
            # Preserve the previous response at the edges of the register.
            mid_e = _ease((6-abs(note["midi"]-56))/4)
            # In the middle register, bring breath and closure in together
            # over 125 ms of note length. Keep the full release ramp.
            early_e = _ease((stop-start-.600*RATE)/(.125*RATE))
            depth_e = clear_e+mid_e*(early_e-clear_e)
            closure_scale = (1-depth_e*(.80-.25*upper_e))*(1-.55*depth_e*mid_e)
            level_trim = depth_e*(.105-.075*upper_e)
            # Round off the continuous breath where the periodic upper
            # harmonics have already receded. Preserve the pressure envelope.
            air_blend = depth_e*(1-_ease((note["midi"]-57)/5))
            air_memory = 0.
        open_release = 0.
        # The slide planner already rejects unsupported incoming curves.
        # A linear arrival may start at a nonzero offset on the next note.
        if (caps.get("openRelease") and symbol == "o" and next_symbol == "a"
                and glide and interval < 0 and curve is None
                and event["unit_id"] and following["unit_id"] and event["unit_id"] != following["unit_id"]
                and event.get("namespace") is None and following.get("namespace") is None):
            open_release = (_ease((stop-start-.120*RATE)/(.060*RATE))
                            *_ease((glide-.030*RATE)/(.016*RATE)))
        z_entry = 0.
        z_lead = transition
        if caps.get("zEntry") and z_blend:
            if into_z:
                z_entry = _z_entry_weight(carry, following["endFrame"]-stop)
                z_lead += round(z_entry*(min(RATE*26//1000, (stop-start)//2)-transition))
            elif voiced_z and approach and history[z_index]:
                z_entry = _z_entry_weight(history[-1], stop-start)
                z_ramp += z_entry*(RATE*28//1000-z_ramp)
        if (voiced_z and z_blend and caps.get("zOpening") and target and following["symbol"] == "i"
                and approach == stop-start and history[z_index] and curve is None
                and event["alphabet"] == following["alphabet"] == "ipa"
                and event.get("namespace") is None and following.get("namespace") is None
                and event["unit_id"] == following["unit_id"] and following["resolvedNoteId"] == note["id"]
                and stop == note["startFrame"] == following["startFrame"]):
            # Restore voicing gradually on the descent, leaving the first
            # third of the fricative and the independent noise clock intact.
            weight = _z_entry_weight(history[-1], approach)
            opening_span += weight*(min(.042*RATE, approach*2/3)-opening_span)
        balance_z = voiced_z and caps.get("zBalance") and stop-start >= .030*RATE
        if balance_z:
            z_room = _ease((stop-start-.030*RATE)/(.012*RATE))
            z_voice = z_air = z_adjust = 0.
        brief_gain = 0.
        if z_blend and caps.get("wideZSlide") and caps.get("briefZLevel"):
            if into_z and carry > 1200:
                brief_gain = _brief_z_gain(note["midi"], following["endFrame"]-stop)
            elif voiced_z and approach and history[-1] > 1200 and history[z_index]:
                brief_gain = _brief_z_gain(note["midi"]+history[-1]/100, stop-start)
        # Use only the air span stored at the boundary, including on resume.
        # Short stop releases and marked palatal openings retain their timing.
        long_air = air_shape = 0.
        if (caps.get("longAirBlend") and incoming_air > .012*RATE and not opening_frames
                and curve is None and event.get("namespace") is None
                and start == note["startFrame"] and stop <= note["endFrame"]):
            long_air = _ease((air_in-.012*RATE)/(.006*RATE))*_ease((stop-start-.060*RATE)/(.030*RATE))
            # Quick voicing shortens the air crossfade. Use the original
            # incoming span for level control without moving the crossover.
            air_shape = _ease((incoming_air-.012*RATE)/(.003*RATE))*_ease((stop-start-.050*RATE)/(.020*RATE))
        count_cycles = (caps.get("nasalCycleLevel") and symbol in ("m", "n") and approach
                        and history[-1] > 700 and stop-start < RATE*.009)
        lip_noise = ()
        if lip_join:
            if history[lip_index] not in (0, 1):
                raise ValueError("invalid lip join checkpoint")
            outgoing_lip = (symbol in vowels and stop-start >= 24*(RATE//1000)
                            and event.get("namespace") is None)
            if outgoing_lip and next_symbol == "ɸ" and following.get("namespace") is None:
                lip_noise = _lip_overlap(initial_seed, stop, following["endFrame"]-stop, False)
                lip_start = stop-len(lip_noise)
            elif lip and history[lip_index] and event.get("namespace") is None:
                lip_noise = _lip_overlap(initial_seed, start, stop-start, True)
                lip_start = start
        nasal_cycles = 0.
        valley_cycles = 0.
        valley_end = 0
        if (caps.get("airValley") and air_in > 9*(RATE//1000) and not opening_frames
                and event.get("namespace") is None and start == note["startFrame"]
                and stop <= note["endFrame"]):
            # air_in is capped at half the vowel. No previous event is
            # needed, even when resuming directly on this curved attack.
            valley_start = start + 3*(RATE//1000)
            valley_end = start + 9*(RATE//1000)
        # Align the vibrato entrance with the duration of the unbent
        # vowel. Keep the original LFO clock and the 480 ms full-depth point.
        delay = entry_phase = onset_shift = 0.
        phase_degrees = phrase_phases.get(phrase_ids.get(event["unit_id"]), caps.get("vibratoPhaseDegrees", 0.))
        vibrato_offset = math.radians(phase_degrees)
        vibrato_scale = unit_depths.get(event["unit_id"], default_depth)/100.
        onset_ms = unit_onsets.get(event["unit_id"], caps.get("vibratoOnsetMs"))
        if motion and onset_ms is not None:
            # Retain the original phase clock across ties. An explicit ramp
            # starts relative to the first uncurved vowel, overriding automatic
            # timing; the depth envelope still reaches its plateau at 480 ms.
            onset_shift = (onset_ms-260)/1000.
        elif graded and motion and caps.get("timedVibrato") and rate_override is None:
            seconds = (stop-start)/RATE
            delay = _ease((seconds-.80)/.10)*(.14*_ease((seconds-.88)/.32)-.060)
        # A short rising /u/ can end before its low resonance has settled.
        # Drive a wider parallel pole pair from the same pulse, keeping the
        # original filter memory for the next phone and every checkpoint.
        brief_u = 0.
        if (caps.get("shortUResonance") and symbol=="u" and attack and curve
                and event.get("namespace") is None and stop<=note["endFrame"]
                and curve["interpolation"]=="linear"):
            length = (stop-start)/(.001*RATE)
            brief_u = _ease((length-20)/5)*_ease((40-length)/10)
            if brief_u:
                low_u = vowels["u"][0]
                angle_u = math.tau*low_u/RATE
                radius_u = math.exp(-math.pi*260/RATE)
                ua,ub,uc = 2*radius_u*math.cos(angle_u),radius_u**2,(1-radius_u)*math.sin(angle_u)
                original_u = coefficients((low_u,))[0]
                wide_u = (ua,ub,uc)
                u_balance = [] if caps.get("shortUBalance") else None
                uy1,uy2 = y1,y2
        track_attack = (caps.get("sCycleBend") and curve is not None
                        and symbol=="a" and attack and breath)
        turns = 0.
        first_end = second_end = None
        crest_phase = None
        if (caps.get("sIBendCrest") and curve is not None and symbol == "i"
                and attack and breath and event["alphabet"] == "ipa"
                and event.get("namespace") is None and stop <= note["endFrame"]
                and stop-start > RATE*80//1000 and 48 <= note["midi"] <= 84):
            crest_weight = _sustain_curve_weight(
                curve, start, 80, allow_offset=caps.get("sIOffsetCrest", False))
            if crest_weight:
                crest_phase = [0.]
        # A parallel dry tract estimates only the missing vowel energy. Its
        # state never enters the oscillator, the hiss or a resume checkpoint.
        brief_reference = (settle_s and caps.get("briefVowelS") and not dynamics
                           and .003*RATE < stop-start < .012*RATE and stop-start <= ahead
                           and not (entry_gain or onset or air_in or breath or turn_lift)
                           and not any((y1,y2,z1,z2,w1,w2)))
        if brief_reference:
            dry_gain = dry_power = 0.
            dry_level = history[1]
            dy1 = dy2 = dz1 = dz2 = dw1 = dw2 = 0.
        for frame in range(start, stop + (tail if stop == end else 0)):
            core_delta = 0.
            if tap_from and contact_start-closing_span <= frame < contact_start:
                # Close once, ending at tongue contact rather than at the IPA onset.
                t = _ease((frame-contact_start+closing_span+1)/closing_span)
                centers = [x+t*(y-x) for x, y in zip(tap_from, source)]
                (a, b, c), (d, e, f), (g, h, k) = coefficients(centers)
            if not parallel and transition and target and target != source and frame >= stop - transition:
                # Move the three resonances without resetting the glottal phase.
                t = (frame - max(start, stop-transition) + 1) / min(stop-start, transition)
                blend = t*t*(3-2*t)
                if next_attenuation is not None:
                    reduction = tuple(x + blend*(y-x) for x, y in zip(attenuation, next_attenuation))
                frequencies = [x + blend*(y-x) for x, y in zip(source, target)]
                (a, b, c), (d, e, f), (g, h, k) = coefficients(frequencies)
            if not hold or frame >= stop:
                cents = 0
            if curve and note["startFrame"] <= frame < note["endFrame"]:
                points = curve["points"]
                while index+1 < len(points) and points[index+1]["frame"] <= frame:
                    index += 1
                p = points[index]
                cents = p["value"]
                if curve["interpolation"] == "linear" and index+1 < len(points) and frame > p["frame"]:
                    q = points[index+1]
                    cents += (q["value"] - cents) * (frame-p["frame"]) / (q["frame"]-p["frame"])
            if track_mid and frame < stop:
                # Use the authored cents before automatic gestures. Sample
                # the response every millisecond and smooth even step curves.
                # A checkpoint always resumes at the phone boundary.
                if step_balance:
                    if frame > start and cents != step_previous:
                        # Do not reset the envelope on closely spaced changes.
                        depth = _ease((abs(cents-step_previous)-50.)/100.)
                        depth *= _ease((frame-start-.020*RATE)/(.025*RATE))
                        depth *= _ease((note["midi"]-69)/7)
                        if depth:
                            step_edge = frame
                            step_depth = depth
                    step_previous = cents
                if (frame-start) % (RATE//1000) == 0:
                    mid_pitch = 440*2**((note["midi"]-69+cents/100)/12)
                    mid_target = _mid_vowel_balance(source, mid_pitch, stop-start)
                    if frame == start:
                        mid_gain = mid_anchor = mid_target
                        mid_initial = cents
                    # Avoid turning small inflections into a volume wobble.
                    # Crossfade from fixed balance over the second semitone.
                    follow = _ease((abs(cents-mid_initial)-100.)/100.)
                    mid_target = mid_anchor + follow*(mid_target-mid_anchor)
                    if relative_mid and mid_anchor < 0.:
                        # A constant negative offset changes the transfer slope
                        # of the output limiter even on a stable vowel. Keep
                        # only the excursion from the starting attenuation.
                        offset = mid_target-mid_anchor
                        offset *= _ease((abs(offset)-.20)/.30)
                        mid_target = min(3.,mid_anchor+offset-anchor_weight*min(0.,mid_anchor))
                        if frame == start:
                            mid_gain = mid_target
                mid_gain += mid_alpha*(mid_target-mid_gain)
            if glide and stop - glide <= frame < stop:
                # Smoothstep in cents, ending at the next pitch with zero slope.
                progress = (frame - (stop - glide)) / glide
                cents += interval * progress**2 * (3 - 2 * progress)
            # One smooth cents trajectory through the voiced amplitude minimum.
            if outgoing and stop-out_half <= frame < stop:
                progress = (_slide_progress(stop-frame, out_half, core_ratio)
                            if core_ratio < 1 else (stop-frame)/out_half)
                cents += outgoing*_ease(.5-.5*progress)
            if incoming_cents and frame < start+in_half:
                progress = (_slide_progress(frame-start, in_half, core_ratio)
                            if core_ratio < 1 else (frame-start)/in_half)
                cents -= incoming_cents*(1-_ease(.5+.5*progress))
            if z_advance and stop-z_advance <= frame < stop:
                cents -= carry*_ease((frame-stop+z_advance)/(z_duration+z_advance))
            if symbol in curved_phones and frame < note["startFrame"]:
                cents += history[arrival_index]
            if approach and frame < start + approach:
                t = (frame-start+z_elapsed)/(approach+z_elapsed)
                cents += history[-1] * (1 - (_nasal_progress(t, *slope) if slope else _ease(t)))
            if inflection and frame < start+settle:
                cents -= scoop*(1-_ease((frame-start)/settle))
            if air_pitch and frame < start+air_settle:
                cents += air_pitch*(1-_ease((frame-start)/air_settle))
            if fall_pitch:
                cents -= fall_pitch*_ease(1-(stop-frame)/fall_span)
            if motion:
                oscillation = _vibrato_cents(frame, *motion, evolving=caps.get("evolvingVibrato", False),
                                             offset=vibrato_offset, delay=onset_shift)
                # Scale the pitch oscillator before adding the separate
                # phrase-end descent. Leave dynamics and score bends alone.
                oscillation *= vibrato_scale
                if cadence:
                    oscillation = motion_depth*_release_cents(oscillation, stop-frame, relax_span, release_mix)
                else:
                    oscillation *= motion_depth
                    if held_release:
                        oscillation = _release_cents(oscillation, stop-frame, relax_span, held_release)
                cents += oscillation
            hz = 440 * 2 ** ((note["midi"] - 69 + cents / 100) / 12)
            if cycle_weight and frame<stop:
                cycle_phase.append((cycle_phase[-1] if cycle_phase else 0.)+hz/RATE)
            if support_nasal or into_nasal:
                # Compute both endpoints independently for direct m/n joins.
                fade = _ease((stop-frame-1)/nasal_return) if nasal_return > 0 else 1.
                left_low = (_nasal_resonance(symbol, hz, register_weight, high_n*fade, falling_m*fade,
                                             falling_n*fade, focus_in, body_in*fade, descent_in*fade)
                            if support_nasal else source[0])
                if support_nasal:
                    a, b, c = coefficients((left_low,))[0]
                    if nasal_crossing and frame < start+approach:
                        if caps.get("timedNasalCrossing"):
                            # A fast descent through 405–340 Hz compresses a
                            # pitch-driven ramp. Ease in time on both sides.
                            elapsed = (frame-start)/RATE
                            attack_weight = ((1-late_share)*_ease(elapsed/.016)
                                             + late_share*_ease((elapsed-.020)/.020))
                            taper = attack_weight*_ease((start+approach-1-frame)/(.020*RATE))
                            if long_descent:
                                taper *= 1+long_descent*_ease((395-hz)/65)
                        else:
                            taper = (_ease(min(frame-start, start+approach-1-frame)/(.020*RATE))
                                     *_ease((405-hz)/65))
                        a, b, c = _damp_crossing((a, b, c), hz, nasal_crossing*taper)
                if target and transition and frame >= stop-transition:
                    right_low = (_nasal_resonance(next_symbol, hz, nasal_register, high_n, into_m, into_n,
                                                  focus_out, body_out, descent_out)
                                 if into_nasal else target[0])
                    if parallel and into_nasal:
                        va, vb, vc = coefficients((right_low,))[0]
                    if not parallel or blend_amount < 1:
                        u = _ease((frame-stop+transition+1)/transition)
                        swept_low = left_low + u*(right_low-left_low)
                        if not parallel:
                            a, b, c = coefficients((swept_low,))[0]
            detail = 0.
            if (tune_in or tune_out) and frame < tune_stop:
                # Let F1 rise toward high fundamentals while keeping the upper
                # resonances and the singer's lower-register vowels unchanged.
                rise = max(0., min(ceiling, hz-35)-source[0])
                weight = _ease(min(1. if tune_in else (frame-start)/ramp_frames,
                                   1. if tune_out else (tune_stop-frame-1)/return_frames))
                a, b, c = coefficients((source[0]+weight*rise,))[0] if rise else base_low
                if carry_detail:
                    # Preserve upper vowel resonances as F1 approaches the fundamental.
                    detail = _ease(weight*rise/230.)
                    if focus:
                        # Ease the extra upper-band gain when H2 is already
                        # reinforced by the second vowel resonance.
                        proximity = _ease(1-abs(2*hz-source[1])/240.)
                        crossing = min(hz, source[1]/2)
                        strength = arrival_weight
                        if tune_in and tune_out:
                            # Join consecutive marked slides without a gain step.
                            move = _ease((frame-stop+glide)/glide)
                            strength = initial_weight+(arrival_weight-initial_weight)*move
                        detail *= 1-.78*proximity*_ease((crossing-500)/110.)*strength
                    if caps.get("riseDetail") and ceiling > original_ceiling:
                        # Restore part of the upper resonance lost as the stronger
                        # fundamental drives the level follower. Fade past F1 tracking.
                        extension = max(0., min(ceiling, hz-35)-original_ceiling)
                        tracking = _ease((ceiling+85-hz)/50.)
                        detail *= 1+.30*_ease(weight*extension/85.)*tracking
            step = hz / RATE
            if crest_phase is not None and frame-start < RATE*80//1000:
                crest_phase.append(crest_phase[-1]+step)
            # Integrate the same phase increments as the oscillator. No
            # checkpoint state is needed because resumes start at a phone.
            if track_attack and frame < stop:
                turns += step
                elapsed = frame-start+1
                if first_end is None and turns>=1:
                    first_end = elapsed-int(turns-1>step/2)
                if turns>=2:
                    second_end = elapsed-int(turns-2>step/2)
                    track_attack = False
                elif elapsed>=RATE*14//1000:
                    track_attack = False
            if back_in and frame-start <= .025*RATE:
                a, b, c = _back_pole(source, hz, frame-start)
            if count_cycles and frame < stop:
                nasal_cycles += step
            if valley_end and valley_start <= frame < valley_end:
                valley_cycles += step
            phase = (phase + step) % 1
            gain += ((0 if symbol == "s" or symbol in air_phones or frame >= end else 1) - gain) * (.004 if glottal else .012)
            if gate_s and frame >= stop-gate_span:
                progress = ((frame+1-stop+gate_span)/(gate_span-gate_settle) if gate_settle
                            else 1-(stop-1-frame)/gate_span)
                gain = min(gain,1-gate_s*_ease(progress))
            if release and frame >= swell_end - release:
                # Ease the voiced excitation down. Leave the resonators and noise clock running.
                remaining = (swell_end - frame - 1) / release
                if settle_s:
                    remaining = max(0, swell_end-frame-1-settle_s)/(release-settle_s)
                gain = min(gain, remaining * remaining * (3 - 2 * remaining))
            if glottal:
                seed = (1664525*seed + 1013904223) & 0xffffffff
                softness = 0.
                if coda_span:
                    coda_fade = coda_strength*_ease(1-(stop-frame)/coda_span)
                    softness = .5*coda_fade
                if release_weight and frame > swell_end-ending:
                    softness = release_weight*end_weight*_ease(1 - (swell_end-frame)/ending)
                    if rest_e:
                        softness *= 1-.32*rest_e
                    if clear_e:
                        # Keep the whole closure transition gradual, with less
                        # lengthening where a rapid change darkens the vowel.
                        softness *= closure_scale
                if frame < start + onset:
                    softness = .85 * air_weight * (1 - _ease((frame-start+1)/onset))
                if soft_voice and symbol in vowels and event.get("namespace") is None:
                    # Ease the extra closure time over 20 ms at both ends.
                    # Joined holds share shoulders. Retain any softer onset or release.
                    edge = min(frame-swell_start, swell_end-1-frame)
                    amount = .42*soft_voice*_ease(edge/(RATE*.020))
                    if swell_voice and shape_hold and swell_end-swell_start >= RATE//3:
                        # Restore firmer closure as the held vowel grows louder.
                        depth, crest = _swell(frame-swell_start, swell_end-swell_start, True)
                        amount *= 1-depth*crest
                    softness += (1-softness)*amount
                if open_release and 0 < stop-frame <= .060*RATE:
                    # Keep the same airflow clock and ease the glottal closure
                    # back to its original shape before the next checkpoint.
                    remaining_ms = (stop-frame)*1000/RATE
                    envelope_air = _ease((60-remaining_ms)/30)*_ease((remaining_ms-3)/23)
                    softness += (1-softness)*.10*open_release*envelope_air
                if timed_air:
                    flow_seed = (22695477*flow_seed + 1) & 0xffffffff
                # Offset only the pulse readout. Checkpoint phase, rest detection,
                # consonant clocks and the note's frequency remain independent.
                position = (phase+pulse_phase) % 1 if pulse_phase else phase
                if delay and .20*RATE < frame-start < .66*RATE:
                    # Integrate only the difference in pulse frequency. Return
                    # the offset smoothly to zero before the release, without
                    # detuning subsequent notes or changing checkpoint phase.
                    if frame-start < .48*RATE:
                        varied = _vibrato_cents(frame, *motion, evolving=True, delay=delay, offset=vibrato_offset)
                        varied *= vibrato_scale
                        entry_phase += step*(2**((varied-oscillation)/1200.)-1)
                    weight = _ease((start+.66*RATE-frame)/(.18*RATE))
                    position = (position+entry_phase*weight) % 1
                drive = glottal_pulse(position, (flow_seed if timed_air else seed) / 2**31 - 1, softness)
                if clear_e and release_weight and frame > swell_end-ending:
                    drive *= 1-level_trim*release_weight*end_weight*_ease(1-(swell_end-frame)/ending)
                if rest_trim and release_weight and frame > swell_end-ending:
                    drive *= 1-rest_trim*release_weight*end_weight*_ease(1-(swell_end-frame)/ending)
            else:
                drive = 2*phase - 1
                if phase < step:
                    drive += (1 - phase/step)**2
                elif phase > 1 - step:
                    drive -= (1 + (phase-1)/step)**2
            excitation = gain
            if frame < start + attack:
                # Ease only the new voiced component, preserving residual energy and phase.
                t = (frame - start + 1) / attack
                excitation = entry_gain + (gain - entry_gain) * t*t*(3 - 2*t)
            if brief_reference:
                dry_gain += (1-dry_gain)*.004
                dry_pulse = drive*dry_gain
                if frame < start+attack:
                    dry_pulse *= t*t*(3-2*t)
                dy1,dy2 = a*dy1-b*dy2+c*dry_pulse,dy1
                dz1,dz2 = d*dz1-e*dz2+f*dry_pulse,dz1
                dw1,dw2 = g*dw1-h*dw2+k*dry_pulse,dw1
                dry_sample = 3.4*(dy1+.7*dz1+.4*dw1)
                dry_tau = .018 if dry_sample**2 > dry_level else .065
                dry_level += (dry_sample**2-dry_level)/(dry_tau*RATE)
                dry_power += round(24000*math.tanh(dry_sample*.48/math.sqrt(.0225+dry_level)))**2
            pulse = drive * excitation if frame < end else 0
            if frame < start + onset:
                # Air and periodic flow use the same vowel resonators and clock.
                t = (frame-start+1)/onset
                voiced = _ease(t/crossover)
                if breath_variation:
                    air_seed = (1664525*air_seed + 1013904223) & 0xffffffff
                    air = air_seed / 2**31 - 1
                else:
                    air = seed / 2**31 - 1
                if air_weight < 1:
                    voiced += (1-voiced)*(1-air_weight)
                pulse = voiced*pulse + onset_level*_ease(t/.21)*(1-voiced)*air
            if exhale and stop-exhale <= frame < stop:
                # As closure weakens, a small continuous air component remains
                # through the closed phase. It follows the vowel's own tract.
                release_seed = (1664525*release_seed + 1013904223) & 0xffffffff
                amount = air_share*_ease((frame-stop+exhale+1)/exhale)
                air_drive = excitation
                if terminal_depth:
                    # Breath pressure can outlast the last periodic pulse.
                    pressure_span = (.013-.008*close_tail)*RATE
                    air_drive += (.55+.25*close_tail)*(1-excitation)*_ease((stop-1-frame)/pressure_span)
                    if breath_fade:
                        # Let the periodic source recede before the air pressure.
                        # Both still use the original tract, noise and gate.
                        relax = breath_fade*_ease((frame-stop+exhale)/exhale)
                        pulse *= 1-.54*relax
                        air_drive += relax*(.24*excitation+.34*(1-excitation)*_ease((stop-1-frame)/(.008*RATE)))
                if breath_tail:
                    # Let periodic drive recede before the last breath. Keep the
                    # existing noise clock and taper pressure inside the gate.
                    pulse *= 1-.52*breath_tail*_ease((frame-stop+exhale)/exhale)
                    if frame >= stop-release:
                        air_drive += .7*breath_tail*(1-excitation)*_ease((stop-1-frame)/(.009*RATE))
                noise_sample = release_seed/2**31-1
                if rest_air:
                    rest_memory += .085*(noise_sample-rest_memory)
                    noise_sample += rest_air*(rest_memory-noise_sample)
                if clear_e and air_blend:
                    air_memory += .13*(noise_sample-air_memory)
                    noise_sample += air_blend*(air_memory-noise_sample)
                pulse = (1-.42*amount)*pulse + _release_air(amount, air_drive, noise_sample)
            friction = 0.
            if plosive and frame < stop:
                if not voiced_stop:
                    pulse = 0.
                if frame >= burst_at:
                    elapsed = frame-burst_at
                    release_air = seed / 2**31 - 1
                    if timed_affricate or timed_stop or timed_voiced:
                        burst_seed = (22695477*burst_seed + 1) & 0xffffffff
                        white = burst_seed / 2**31 - 1
                    else:
                        white = release_air
                    # Avoid the high-frequency emphasis of tongue releases.
                    difference = .5*(white+in1) if lip_stop else white-in2
                    k1, k2 = ka*k1 - kb*k2 + kc*difference, k1
                    in2, in1 = in1, white
                    burst_attack = _ease((elapsed+1)/min(24., burst_span*.12))
                    decay = math.exp(-elapsed/burst_decay)
                    burst_tail = _ease((stop-frame)/min(96., burst_span*.25))
                    friction = burst_level*k1*burst_attack*decay*burst_tail
                    # A short turbulent release then feeds the vowel tract.
                    flow = _ease((elapsed+1)/min(240., burst_span*.5))
                    air_level = .29 + .19*_ease((elapsed+1)/burst_span)
                    if final_air and stop-frame < final_air:
                        strength = _ease(final_air/(RATE*.008))
                        air_level *= 1-.65*strength*_ease(1-(stop-frame)/final_air)
                    if affricate:
                        # Burst and hiss share the same excitation. Keep the
                        # vowel release on its original airflow clock.
                        low1, low2 = la*low1 - lb*low2 + lc*difference, low1
                        high1, high2 = ha*high1 - hb*high2 + hc*difference, high1
                        hiss = _ease((elapsed+1)/min(192., burst_span*.23))
                        hiss *= _ease((stop-frame)/min(576., burst_span*.35))
                        if palatal_stop:
                            friction += .46 * (low1 + .54*high1) * hiss
                        else:
                            friction += .36 * (low1 + .72*high1) * hiss
                        flow *= _ease(1 - (stop-frame-1)/min(720., burst_span*.45))
                    pulse += (.22 if voiced_stop else 1.)*air_level*release_air*flow*(1. if air_out else burst_tail)
                    if voiced_air:
                        # Run only the airflow difference through a parallel tract.
                        # The original excitation still feeds the checkpoint state.
                        plume_seed = (22695477*plume_seed + 1) & 0xffffffff
                        delta_air = .22*air_level*((plume_seed/2**31-1)-release_air)*flow
                        if not air_out:
                            delta_air *= burst_tail
                        air_y1, air_y2 = a*air_y1-b*air_y2+c*delta_air, air_y1
                        air_z1, air_z2 = d*air_z1-e*air_z2+f*delta_air, air_z1
                        air_w1, air_w2 = g*air_w1-h*air_w2+k*delta_air, air_w1
                    if timed_stop or timed_voiced:
                        # Keep an unmodified reference for the closure and vowel edges.
                        dry_diff = .5*(release_air+dry_in1) if lip_stop else release_air-dry_in2
                        dry_k1, dry_k2 = ka*dry_k1-kb*dry_k2+kc*dry_diff, dry_k1
                        dry_in2, dry_in1 = dry_in1, release_air
                        dry_burst = burst_level*dry_k1*burst_attack*decay*burst_tail
                        # An abbreviated release may still have burst energy
                        # on its last sample. Return to the original boundary.
                        burst_mix = _ease(min((stop-1-frame)/48., burst_span/96.))
                        if timed_voiced:
                            # The untouched edge is part of the fixed signal.
                            new_noise = burst_mix*friction
                            old_noise = burst_mix*dry_burst
                            friction = dry_burst-old_noise
                        else:
                            friction = dry_burst+burst_mix*(friction-dry_burst)
                    if timed_stop:
                        # Only voiceless stops replace the turbulent airflow.
                        jet = air_level*white*flow*(1. if air_out else burst_tail)
                        jet_y1, jet_y2 = a*jet_y1-b*jet_y2+c*jet, jet_y1
                        jet_z1, jet_z2 = d*jet_z1-e*jet_z2+f*jet, jet_z1
                        jet_w1, jet_w2 = g*jet_w1-h*jet_w2+k*jet, jet_w1
            elif sh and frame < stop:
                # Only the hiss follows the absolute clock. The release into
                # the vowel keeps its original glottal noise and filter state.
                if timed_sh:
                    friction_seed = (22695477*friction_seed + 1) & 0xffffffff
                white = (friction_seed if timed_sh else seed) / 2**31 - 1
                difference = white - white2
                white2, white1 = white1, white
                low1, low2 = la*low1 - lb*low2 + lc*difference, low1
                high1, high2 = ha*high1 - hb*high2 + hc*difference, high1
                envelope = _ease(min((frame-start+1)/rise, (stop-frame)/fall))
                friction = .42*(low1 + .54*high1)*envelope
                flow = _ease(1 - (stop-frame-1)/fall) if air_out else 0.
                pulse = .48*(seed / 2**31 - 1)*flow
            elif symbol in air_phones and frame < stop:
                t = min(1., (frame-start+1) / air_rise)
                if not air_out:
                    t = min(t, (stop-frame-1) / min(576., (stop-start)/2))
                if phrase_air:
                    jet_seed = (22695477*jet_seed + 1) & 0xffffffff
                    white = jet_seed / 2**31 - 1
                    # Recover full airflow before the vowel handoff.
                    white *= 1-.20*lightness*_ease((stop-frame-1)/min(864., (stop-start)/2))
                else:
                    white = seed / 2**31 - 1
                pulse = .48 * white * t*t*(3-2*t)
                if lip:
                    # Turbulence at the lips bypasses the vocal tract. As the
                    # lips open, transfer excitation to the vowel resonances.
                    lip1, lip2 = la*lip1 - lb*lip2 + lc*(white-input2), lip1
                    input2, input1 = input1, white
                    u = min(1., (stop-frame-1) / min(864., (stop-start)/2))
                    closure = u*u*(3-2*u)
                    if lip_rise and frame-start < air_rise:
                        t = min(1., (frame-start+1)/lip_rise)
                    friction = .32 * lip1 * closure * t*t*(3-2*t)
                    pulse *= 1 - .67*closure
                elif palatal_h:
                    ch1, ch2 = ca*ch1 - cb*ch2 + cc*white, ch1
                    u = min(1., (stop-frame-1) / min(864., (stop-start)/2))
                    closure = u*u*(3-2*u)
                    # Shorten only the jet rise from 15 to 4 ms across
                    # 30–40 ms gates. Leave aspiration and decay unchanged.
                    if jet_rise < 720 and frame-start < 720:
                        t = min(1., (frame-start+1)/jet_rise)
                    friction = .20 * ch1 * closure * t*t*(3-2*t)
                    pulse *= 1 - .35*closure
                    if open_h:
                        # Support the last breath without crossing the checkpoint.
                        span = min(RATE//200, stop-start)
                        pulse *= 1 + .55*_ease(min(stop-1-frame, frame-stop+span)/(span*.35))
            elif frame < start + air_in:
                t = (frame-start+1) / air_in
                if long_air:
                    t += .30*long_air*t*(1-t)
                voiced = t*t*(3-2*t)
                pulse = voiced*pulse + (1-voiced)*.48*(seed / 2**31 - 1)
                if opening_frames and caps.get("palatalFlow"):
                    # Turbulence and periodic excitation are largely uncorrelated.
                    pulse /= math.hypot(voiced, 1-voiced)
                elif ((long_air or caps.get("lowAirFlow")) and not opening_frames and curve is None
                      and event.get("namespace") is None and stop <= note["endFrame"]):
                    # At low F0 the first glottal cycle can span most of the
                    # crossfade. Compensate power before the tract responds.
                    depth = _ease((300.-hz)/80.)*_ease((air_in-432)/144.)
                    weight = depth*_ease((.55-t)/.30) if caps.get("lowAirFlow") else 0.
                    weight += long_air*(.80-weight)
                    pulse *= 1 + weight*(1/math.hypot(voiced, 1-voiced)-1)
            if frame < start + breath:
                # Excite the incoming vowel resonances as voicing builds.
                t = (frame - start + 1) / breath
                rise_in = min(1., (frame - start) / min(24., breath / 2))
                envelope = rise_in**2 * (3 - 2*rise_in) * (1 - t*t*(3 - 2*t))
                pulse += .15 * (seed / 2**31 - 1) * envelope
            if parallel and blend_amount < 1 and frame == stop-transition:
                sy1, sy2, sz1, sz2, sw1, sw2 = y1, y2, z1, z2, w1, w2
            if nasal_damping:
                # Shorten the memory of both low resonances as harmonics sweep
                # across them. Use the same pressure and decay for the oral bank.
                damp = nasal_damping*_ease((frame-start)/(.014*RATE))*_ease((stop-1-frame)/(.016*RATE))
                decay = math.exp(-math.pi*160*damp/RATE)
                # Shift a little pressure towards closure, so the release
                # does not reinforce the rising oral resonance.
                nasal_pressure = .16
                if symbol == "n" and caps.get("noPressure"):
                    nasal_pressure += .10*math.sin(math.tau*((frame-start)/(stop-start)-.04))
                pulse *= 1+nasal_pressure*damp
                y1, y2 = decay*(a*y1 - decay*b*y2) + c*pulse, y1
                z1, z2 = decay*(d*z1 - decay*e*z2) + f*pulse, z1
            else:
                if turn_lift and frame-start < turn_span+turn_return:
                    elapsed = frame-start
                    lift = turn_lift*_ease(elapsed/turn_ramp)*_ease(1-(elapsed-turn_span)/turn_return)
                    ta, tb, tc = coefficients((source[0]+lift,))[0]
                    y1, y2 = ta*y1 - tb*y2 + tc*pulse, y1
                else:
                    y1, y2 = a*y1 - b*y2 + c*pulse, y1
                if crossing_n:
                    # Shorten just the second pole memory and return to the
                    # original filter at both edges of the nasal.
                    weight = (crossing_n*_ease((550.-abs(2*hz-source[1]))/300.)
                              *_ease((frame-start)/(.010*RATE))*_ease((start+approach-1-frame)/(.010*RATE)))
                    # Retain low-pole excitation as F2 loses energy.
                    y1 += .08*weight*c*pulse
                    decay = math.exp(-math.pi*350*weight/RATE)
                    z1, z2 = decay*(d*z1-decay*e*z2)+f*(1+.70*weight)*pulse, z1
                else:
                    z1, z2 = d*z1 - e*z2 + f*pulse, z1
            w1, w2 = g*w1 - h*w2 + k*pulse, w1
            if voiced_stop and frame < stop:
                # Preserve a low periodic voice bar through the closure.
                seal = _ease(min((frame-start+1)/close_frames, (stop-frame)/burst_span))
                if mora_link and history[mora_index] and frame < start+close_frames:
                    # Open the nasal damping only as the oral closure takes over.
                    x, y, z = NASALS["ɴ"][1]
                    sample = 3.4*((1-x*(1-seal))*y1 + (1-.95*seal)*(
                        (.7-y*(1-seal))*z1 + (.4-z*(1-seal))*w1))
                else:
                    sample = 3.4*(y1 + (1-.95*seal)*(.7*z1 + .4*w1))
            elif trill:
                offset = abs((frame-start+.5) % trill_period - .5*trill_period)
                contact = _ease((.5*trill_span-offset)/(.38*trill_span))
                sample = 3.4*((1-.74*contact)*y1 + (1-.96*contact)*(.7*z1 + .4*w1))
            elif tap and contact_end-contact_span <= frame < contact_end:
                distance = min(contact_end-frame-.5, frame+.5-contact_end+contact_span)
                contact = _ease(3*distance/contact_span)
                # Tongue contact damps upper resonances more than the low voice bar.
                sample = 3.4*((1-.74*contact)*y1 + (1-.96*contact)*(.7*z1 + .4*w1))
            elif nasal or next_attenuation is not None:
                sample = 3.4 * ((1 - reduction[0])*y1 + (.7 - reduction[1])*z1
                                + (.4 - reduction[2])*w1)
            else:
                sample = 3.4 * (y1 + .7*z1 + .4*w1)
            if ni_in and ni_depth:
                sample -= 3.4*.7*.34*ni_depth*z1*_ease((stop-1-frame)/(.012*RATE))
            if (rounded_core or curved_core) and frame < stop:
                oy1, oy2 = oa1*oy1-ob1*oy2+oc1*pulse, oy1
                oz1, oz2 = oa2*oz1-ob2*oz2+oc2*pulse, oz1
                ow1, ow2 = oa3*ow1-ob3*ow2+oc3*pulse, ow1
                steady = 3.4*(oy1+.7*oz1+.4*ow1)
                share = rounded_core*_ease((stop-1-frame)/(.5*(stop-start)))
                rounded_delta = share*(steady-sample)
                if caps.get("shortOIBalance") and frame >= stop-(stop-start)//2:
                    # Weighted input power minus the power of the mixture.
                    rounded_loss += share*(1-share)*(steady-sample)**2
                    rounded_mix += (sample+rounded_delta)**2
            if detail:
                sample = (sample + 3.4*1.8*detail*(.7*z1 + .4*w1))/(1+.12*detail)
            if frame < start + opening_frames:
                py1, py2 = pa*py1 - pb*py2 + pc*pulse, py1
                pz1, pz2 = pd*pz1 - pe*pz2 + pf*pulse, pz1
                pw1, pw2 = pg*pw1 - ph*pw2 + pk*pulse, pw1
                front = 3.4 * (py1 + .7*pz1 + .4*pw1)
                t = _ease((frame-start+1)/opening_frames)
                sample = ((1-t)*front + t*sample) / math.hypot(1-t, t)
            if parallel and frame >= stop-transition:
                if blend_amount < 1:
                    # Keep a swept copy only in the overlap region. Both paths
                    # reach the target coefficients before the checkpoint.
                    t = _ease((frame-stop+transition+1)/transition)
                    centers = [x+t*(y-x) for x, y in zip(source, target)]
                    if support_nasal or into_nasal:
                        centers[0] = swept_low
                    (sa, sb, sc), (sd, se, sf), (sg, sh_coef, sk) = coefficients(centers)
                    sy1, sy2 = sa*sy1 - sb*sy2 + sc*pulse, sy1
                    sz1, sz2 = sd*sz1 - se*sz2 + sf*pulse, sz1
                    sw1, sw2 = sg*sw1 - sh_coef*sw2 + sk*pulse, sw1
                if back_out and stop-1-frame <= .025*RATE:
                    va, vb, vc = _back_pole(target, hz, stop-1-frame)
                if nasal_damping:
                    vy1, vy2 = decay*(va*vy1 - decay*vb*vy2) + vc*pulse, vy1
                    vz1, vz2 = decay*(vd*vz1 - decay*ve*vz2) + vf*pulse, vz1
                else:
                    vy1, vy2 = va*vy1 - vb*vy2 + vc*pulse, vy1
                    vz1, vz2 = vd*vz1 - ve*vz2 + vf*pulse, vz1
                vw1, vw2 = vg*vw1 - vh*vw2 + vk*pulse, vw1
                weight = _ease((frame-stop+transition+1)/transition)
                incoming = 3.4 * ((1 - next_attenuation[0])*vy1 + (.7 - next_attenuation[1])*vz1
                                  + (.4 - next_attenuation[2])*vw1)
                if ni_lead and ni_depth:
                    incoming -= 3.4*.7*.34*ni_depth*vz1
                if blend_vowels or balance_release or closure_balance:
                    # Both banks share one pulse. Account for correlated harmonics
                    # instead of assuming an equal-power mix of independent signals.
                    alpha = 1/(RATE*(.002 if balance_release or closure_balance else .004))
                    left_power += alpha*(sample*sample-left_power)
                    right_power += alpha*(incoming*incoming-right_power)
                    cross_power += alpha*(sample*incoming-cross_power)
                    goal = (1-weight)*left_power + weight*right_power
                    actual = goal-weight*(1-weight)*(left_power+right_power-2*cross_power)
                    # Crossfade a louder /a/ into the quieter nasal in dB.
                    if long_closure and left_power > right_power > 0:
                        goal += long_closure*(left_power*(right_power/left_power)**weight-goal)
                    if gradual_opening:
                        # Approach a louder vowel in dB. Retain the measured
                        # covariance of both banks in the denominator.
                        if right_power > left_power > 0:
                            smooth_goal = left_power*(right_power/left_power)**weight
                            if next_symbol in ("i", "e"):
                                # Keep the original dB ramp at short gates even when
                                # more cycles are requested than the nasal can fit.
                                nominal = NI_OPENING if ni else ORAL_OPENING
                                amount = _ease((transition-NASAL_FRAMES)/(nominal-NASAL_FRAMES))
                                goal += amount*(smooth_goal-goal)
                            else:
                                goal = smooth_goal
                    limit = 2.25 if balance_release else 1.65
                    scale = min(limit, math.sqrt((goal+1e-8)/(max(0., actual)+1e-8)))
                    if closure_balance:
                        original = 1/math.hypot(1-weight, weight)
                        scale = original+closure_balance*(scale-original)
                    sample = ((1-weight)*sample + weight*incoming)*scale
                else:
                    sample = ((1-weight)*sample + weight*incoming) / math.hypot(1-weight, weight)
                if blend_amount < 1:
                    if nasal_mix:
                        # Restore oral energy on release and damp it in the
                        # opposite direction when the lips or tongue close.
                        x, y, z = attenuation if opening else next_attenuation
                        amount = 1-t if opening else t
                        swept = 3.4*((1-amount*x)*sy1 + (.7-amount*y)*sz1 + (.4-amount*z)*sw1)
                    else:
                        swept = 3.4*(sy1 + .7*sz1 + .4*sw1)
                    sample = swept + blend_amount*(sample-swept)
                    if frame == stop-1:
                        y1, y2, z1, z2, w1, w2 = (
                            x+blend_amount*(y-x) for x, y in zip(
                                (sy1, sy2, sz1, sz2, sw1, sw2), (vy1, vy2, vz1, vz2, vw1, vw2)))
                elif frame == stop-1:
                    y1, y2, z1, z2, w1, w2 = vy1, vy2, vz1, vz2, vw1, vw2
            if ni_lead and frame >= stop-ni_span:
                # Warm the same support bank used by /i/ before the nasal opens.
                # Only the support envelope advances, never the phoneme clock.
                ceiling = min(ni_ceiling, 820.+max(0., hz-790.)*_ease((hz-790.)/70.))
                center = min(hz+50, .8*target[1], ceiling)
                (la, lb, lc), = coefficients((center,))
                close_low1, close_low2 = la*close_low1-lb*close_low2+lc*pulse, close_low1
                rise = _ease((frame-stop+48*ms)/(27*ms))
                if ni_rise:
                    # Spread a large gain change over the available closure.
                    # Ease in log amplitude so the quiet first cycles do not jump.
                    t = _ease((frame-stop+ni_span)/(ni_span-14*ms))
                    rise += ni_rise*(math.expm1(2.5*t)/math.expm1(2.5)-rise)
                lift = _ease((center-hz+90)/140.)
                opening_weight = _ease((frame-stop+12*ms)/(12*ms))
                upper = .7*z1 + .4*w1
                if parallel and frame >= stop-transition and frame < stop-1:
                    upper = .7*vz1 + .4*vw1
                sample += 3.4*lift*_ease(ni_lead/(30*ms))*(rise*(.42+.12*ni_depth)*close_low1 + opening_weight*.30*upper)
            if close_support and frame < stop:
                # Follow the actual glottal frequency, including bends and vibrato.
                ramp = RATE*.030
                f1 = source[0]
                # Above G5, follow the fundamental where F2 leaves room.
                # Preserve the previous low-register response and ease in
                # before the fixed 820 Hz resonance would lose the fundamental.
                rise = max(0., hz-790.)
                limit = ni_ceiling
                if ni_in and close_end > stop and frame > stop-ramp:
                    limit += (1050.-limit)*_ease(1-(stop-1-frame)/ramp)
                ceiling = min(limit, 820.+rise*_ease(rise/70.))
                center = min(hz+50, .8*source[1], ceiling)
                # Sweeping a single support resonance past a high F0 can
                # suppress it midway. Run both banks only during the overlap.
                overlap = dual and frame >= stop-transition
                if overlap:
                    if frame == max(start, stop-transition):
                        outgoing1, outgoing2 = close_low1, close_low2
                        arriving1 = arriving2 = 0.
                    out_center = center
                    (oa, ob, oc), = coefficients((out_center,))
                    outgoing1, outgoing2 = oa*outgoing1-ob*outgoing2+oc*pulse, outgoing1
                    in_center = min(hz+50, .8*close_target[1], ceiling)
                    (ia, ib, ic), = coefficients((in_center,))
                    arriving1, arriving2 = ia*arriving1-ib*arriving2+ic*pulse, arriving1
                if close_target is not None:
                    t = carry_fraction*_ease(1-(stop-1-frame)/resonance_ramp)
                    f1 += (close_target[0]-f1)*t
                    destination = min(hz+50, .8*close_target[1], ceiling)
                    center += (destination-center)*t
                (close_la, close_lb, close_lc), = coefficients((center,))
                close_low1, close_low2 = close_la*close_low1-close_lb*close_low2+close_lc*pulse, close_low1
                lift = _ease((hz-f1-35)/220.)*_ease((center-hz+90)/140.)
                depth, support_ramp = normal_depth, ramp
                if short_close and hz > 440:
                    # Follow bends without changing the response at or below A4.
                    strength = _ease((hz-440.)/140.)
                    target_depth = brief_depth
                    if high_extra:
                        target_depth += _ease((hz-540.)/100.)*high_extra
                    depth += strength*(target_depth-depth)
                    support_ramp += strength*(brief_ramp-ramp)
                attack_ramp = support_ramp
                if front_i:
                    attack_ramp *= 1-(.72-.45*upper_i)*front_i
                    support_ramp *= 1-.38*front_i
                    depth *= 1-(.18+.09*upper_i)*front_i
                if entry_support and frame-close_start < support_ramp:
                    # Let the high fundamental emerge through the onset air.
                    # Preserve the breath clock and the release slope.
                    advance = .60*entry_support*_ease((hz-600.)/200.)
                    if after_sh or (breath and caps.get("sResonance")):
                        # A harmonic already near F2 supplies a strong attack.
                        # Track the sounding pitch throughout a bend.
                        distance = min(abs(2*hz-source[1]), abs(3*hz-source[1]))
                        advance *= _ease((distance-35.)/100.)
                    attack_ramp *= 1-advance
                if close_tail:
                    support_ramp -= close_tail*(support_ramp-.021*RATE)
                envelope = _ease(min((frame-close_start)/attack_ramp, (close_end-1-frame)/support_ramp))
                if rest_support and support_ramp > .011*RATE and frame >= close_end-support_ramp:
                    fast = _ease((close_end-1-frame)/(.011*RATE))
                    envelope += rest_support*(fast-envelope)
                if upper_i and frame-close_start < attack_ramp:
                    envelope += front_i*upper_i*(math.sqrt(envelope)-envelope)
                # Retain the upper resonances as the power follower reacts to F0.
                upper = .7*z1 + .4*w1
                if close_target is not None and blend_vowels and frame >= stop-transition:
                    # Match the two-bank crossfade instead of switching the extra
                    # upper harmonics on the last sample of the outgoing gate.
                    if frame < stop-1:
                        mixed = ((1-weight)*upper + weight*(.7*vz1 + .4*vw1))*scale
                        if blend_amount < 1:
                            swept_upper = .7*sz1 + .4*sw1
                            mixed = swept_upper + blend_amount*(mixed-swept_upper)
                        upper = mixed if carry_fraction == 1 else upper+carry_fraction*(mixed-upper)
                correction = 3.4*depth*lift*envelope*(.42*close_low1 + .30*upper)
                if ni_in and ni_depth:
                    correction += 3.4*depth*lift*envelope*.12*ni_depth*close_low1*_ease((stop-1-frame)/(.012*RATE))
                if core_advance and core_mix and frame-start < attack_ramp:
                    # Bring in F0 earlier without advancing the upper formants.
                    early = _ease((frame-start)/(attack_ramp*(1-core_advance)))
                    extra = 3.4*depth*lift*(early-envelope)*.42*close_low1
                    # Compare the same tract with and without the early fundamental.
                    # Both followers start at the vowel, including on checkpoint resume.
                    dry = sample+correction
                    wet = dry+extra
                    core_dry += (dry*dry-core_dry)/192
                    core_wet += (wet*wet-core_wet)/192
                    trim = min(.35, max(0., 1-math.sqrt((core_dry+1e-9)/(core_wet+1e-9))))
                    edge = _ease(min(frame-start, attack_ramp-(frame-start))/(.005*RATE))
                    correction += core_mix*(extra-.8*edge*trim*wet)
                if overlap and hz > 900:
                    mix = carry_fraction*blend_amount*_ease((hz-900)/80.)
                    left = _ease((out_center-hz+90)/140.)*(.42*outgoing1 + .30*upper)
                    right = _ease((in_center-hz+90)/140.)*(.42*arriving1 + .30*upper)
                    correction += mix*(3.4*depth*envelope*((1-weight)*left+weight*right)-correction)
                    if frame == stop-1:
                        close_low1 += mix*(arriving1-close_low1)
                        close_low2 += mix*(arriving2-close_low2)
                sample += correction
            if support and frame < stop:
                strength = support
                if join_out and glide and frame >= stop-glide:
                    change = _ease((frame-stop+glide+1)/glide)
                    center = fundamental + change*(next_hz-fundamental)
                    (ra, rb, rc), = coefficients((center+40,))
                    strength += change*(next_support-support)
                r1, r2 = ra*r1 - rb*r2 + rc*pulse, r1
                weight = _ease(min(ramp if join_in else frame-start,
                                   ramp if join_out else stop-1-frame)/ramp)
                sample += 3.4*strength*weight*(r1-y1)
            if glottal:
                # Track vocal energy smoothly without boosting a quiet release indefinitely.
                power = history[1]
                tau = .018 if sample*sample > power else .065
                if recover_mid and tau == .065:
                    # Above the first resonance, the previous loud glide can
                    # suppress the new vowel. Release on the actual pitch clock
                    # so splitting a held vowel never restarts an attack.
                    tau -= .045*_ease((hz/source[0]-1.08)/.32)*_ease((hz-560.)/160.)
                power += (sample*sample - power) / (tau * RATE)
                history[1] = power
                if close_support and i_weight and frame < stop and frame-start < attack_ramp:
                    # Advance only the low resonance, leaving the follower and
                    # upper formants on their original clocks.
                    t = (frame-start)/attack_ramp
                    i_attack_fraction = .37
                    if caps.get("briefIResonance") and short_close:
                        # Normalize only the duration term. Preserve front_i's
                        # pitch-dependent attack and the entire long-note path.
                        i_attack_fraction = min(1.,.37*(.100*RATE/run_frames))
                    advance = _ease(t/i_attack_fraction)-_ease(t)
                    sample += i_weight*3.4*depth*lift*.42*close_low1*advance
                if turn_lift and caps.get("turnBalance") and frame < stop:
                    # Keep the unbalanced gain follower in the checkpoint.
                    # The compensated envelope belongs to this vowel alone.
                    if frame-start < turn_span+turn_return:
                        ratio = _resonance_ratio(hz, (a,b,c), (ta,tb,tc))
                        sample += 3.4*y1*(ratio-1.)
                    decay = .018 if sample*sample > turn_power else .065
                    turn_power += (sample*sample-turn_power)/(decay*RATE)
                    mix = _ease((stop-1-frame)/(.028*RATE))
                    power += mix*(turn_power-power)
                if upper_o and frame < stop:
                    center = min(hz-25., .8*source[1])
                    (oa, ob, oc), = coefficients((center,))
                    o1, o2 = oa*o1-ob*o2+oc*pulse, o1
                    lift = _ease((hz-source[0]-20.)/120.)*_ease((.86*source[1]-hz)/130.)
                    edge = _ease(min(frame-start, stop-1-frame)/(.004*RATE))
                    sample += 1.05*o_room*edge*lift*o1
                if brief_u and frame < stop:
                    # Leave the gain follower on the original tract, so the
                    # following consonant inherits exactly the same pressure.
                    uy1,uy2 = ua*uy1-ub*uy2+uc*pulse,uy1
                    weight = brief_u*_ease((80-abs(hz-low_u))/40)
                    # The first millisecond sets the preceding /s/ release.
                    weight *= _ease((frame-start-.001*RATE)/(.006*RATE))*_ease((stop-1-frame)/(.006*RATE))
                    if u_balance is not None:
                        # Apply compensation only after the attack measurement,
                        # so stronger sustain cannot also lift the first cycles.
                        recovery = _ease((frame-start-.010*RATE)/(.005*RATE))
                        ratio = _resonance_ratio(hz, original_u, wide_u)/.78
                        u_balance.append(.85*weight*recovery*(ratio-1))
                    sample += 3.4*weight*(.78*uy1-y1)
                if timed_stop and burst_at <= frame < stop:
                    # Leave both ends and the checkpoint's gain follower intact.
                    dry_stop = sample*.48/math.sqrt(.0225+power)+dry_burst
                    mix_air = _ease(min((frame-burst_at)/48., (stop-1-frame)/168.))
                    plume = 3.4*(jet_y1+.7*jet_z1+.4*jet_w1)
                    sample = ((1-mix_air)*sample+mix_air*plume)/math.hypot(1-mix_air, mix_air)
                if match_frames and frame-start < match_frames:
                    instantaneous = sample*sample
                    decay = .018 if instantaneous > reference_power else .065
                    reference_power += (instantaneous-reference_power)/(decay*RATE)
                    extent = min((frame-start)/384., (start+match_frames-1-frame)/2400.)
                    blend_power = _ease(extent)*_ease((hz-600.)/200.)
                    # Bound the correction to ±1.5 dB even after a loud legato note.
                    ratio = (.0225+reference_power)/(.0225+power)
                    ratio = max(10**(-.15), min(10**.15, ratio))
                    power += blend_power*(.0225+power)*(ratio-1)
                if rounded_core and frame < stop:
                    # The next vowel inherits the unmodified power follower.
                    sample += rounded_delta
                if curved_core and frame < stop:
                    # Return to the unmodified path at least six ms before the gate.
                    span = .5*(stop-start)-6*(RATE//1000)
                    share = curved_core*_ease((stop-1-frame-6*(RATE//1000))/span)
                    if caps.get("keepVowelAttack"):
                        # Use gate-local time so a checkpoint needs no preceding phone.
                        share *= _ease((frame-start-6*(RATE//1000))/min(span, .004*RATE))
                    # Compensate for the steady tract's different output energy
                    # without changing the power follower restored by the next note.
                    core_power += (steady*steady-core_power)/(RATE*.004)
                    tract_power += (sample*sample-tract_power)/(RATE*.004)
                    core_gain = math.sqrt((.0025+tract_power)/(.0025+core_power))
                    core_gain = min(1.58,max(.63,core_gain))
                    if core_changes is None:
                        sample += share*(steady*core_gain-sample)
                    else:
                        # Keep the original signal in every level detector. Carry only
                        # the change in the normalized tract to the output stage.
                        core_delta = share*(steady*core_gain-sample)*.48/math.sqrt(.0225+power)
                if i_body and frame < stop:
                    # Keep the original power history and both gate edges.
                    ratio = hz/source[0]
                    room = _ease((ratio-.64)/.24)*_ease((1.17-ratio)/.19)
                    ramp = _ease((min(frame-start,stop-1-frame)-.004*RATE)/(.018*RATE))
                    amount = i_body*room*ramp
                    sample += amount*(3.4*.90*(.7*z1+.4*w1)-.255*sample)
                sample *= .48 / math.sqrt(.0225 + power)
            if rounded_level and frame < stop:
                rounded_power += (sample*sample-rounded_power)/(RATE*.004)
                rounded_mean += (rounded_power-rounded_mean)/(RATE*.009)
                if hz > 440 and rounded_mean < .09:
                    # A scalar lift keeps the relative formant strengths.
                    # Start and end at unity to preserve checkpoint boundaries.
                    edge = min(frame-start, stop-1-frame)
                    room = _ease((edge-RATE*.016)/(RATE*.026))
                    depth = min(4., 8*math.log10(.09/max(.0001, rounded_mean)))
                    sample *= 10**(depth*room*rounded_room*_ease((hz-440)/150.)/20)
            if balance and frame < motion[1]:
                # Track the envelope before phrase dynamics. Two cascaded poles
                # reject glottal cycles while following the slower vibrato.
                fast_power += (sample*sample-fast_power) / (.005*RATE)
                smooth_power += (fast_power-smooth_power) / (.005*RATE)
                mean_power += (smooth_power-mean_power) / (.060*RATE)
                if frame > motion[0]:
                    db = 10*math.log10((mean_power+.0001)/(smooth_power+.0001))
                    correction = math.copysign(min(1.4, .72*max(0., abs(db)-.22)), db)
                    weight = _ease(min((frame-motion[0])/(.18*RATE),
                                       (motion[1]-1-frame)/(.11*RATE)))
                    sample *= 10**(motion_depth*weight*correction/20)
            if semivowel and frame < stop:
                # Keep the narrowing voiced, opening smoothly into the nucleus.
                narrow = _ease(min((frame-start+1)/min(576, max(1, stop-start-transition)),
                                   (stop-frame)/transition))
                sample *= 1-.30*narrow
            if voiced_stop and frame < stop:
                if voiced_air and frame >= burst_at+RATE//250:
                    # Preserve the matched 4 ms attack and the vowel boundary.
                    mix = _ease(min((frame-burst_at-RATE//250)/96., (stop-1-frame)/120.))
                    air = air_y1+(1-.95*seal)*(.7*air_z1+.4*air_w1)
                    sample += 3.4*mix*air*.48/math.sqrt(.0225+power)
                sample *= 1-.81*seal
                if velar_lift:
                    # Above the low velar resonance, keep the voice audible
                    # through the seal. Ease out before the vowel. The burst
                    # is mixed separately and keeps its authored clock.
                    sample *= 1+velar_lift*_ease((hz-G_TRACT[0]-40.)/120.)*seal**3
            if lip or palatal_h or plosive or sh:
                sample += friction
            if lip_noise and lip_start <= frame < lip_start+len(lip_noise):
                sample += lip_noise[frame-lip_start]
            if balance_jet and frame < measure_until:
                # Match the intended pressure envelope before any phrase gain.
                level = JET_RMS[symbol]*(1-.27*lightness)*_ease((frame-start+1)/air_rise)
                jet_reference += level*level
                jet_power += sample*sample
            if into_z and frame >= stop-z_lead:
                # Start closing the tract during the final vowel resonance change.
                depth = .27
                if caps.get("wideZSlide") and carry > 1200:
                    depth -= .18*_ease((carry-1200)/100.)
                # Complementary Hermite slopes keep the gain moving through
                # the join without changing its value or the tract timing.
                u = (frame-stop+z_lead+1)/z_lead
                sample *= 1 - depth*into_z*(_ease(u)-.8*z_entry*u*u*(1-u))
            if voiced_z and frame < stop:
                # Ease only the periodic component. Friction keeps its own clock.
                if z_blend:
                    u = min(1., (frame-start+1)/z_ramp)
                    close = attack_level + (1-attack_level)*(_ease(u)+.6*z_entry*u*(1-u)**2)
                    opening = _ease((stop-frame)/opening_span)
                    # Interpolate attenuation in dB as vowel resonances return.
                    closure = min(close, (1 - .34**opening)/.66 if opening < 1 else 1.)
                else:
                    closure = _ease(min((frame-start+1)/rise, (stop-frame)/fall))
                if caps.get("wideZSlide") and approach and history[-1] > 1200:
                    # Retain voicing through the dip while the fundamental
                    # travels towards the low resonance. Leave friction alone.
                    support_z = _ease((history[-1]-1200)/100.)*_ease((stop-1-frame)/(RATE*.022))
                    attack = 1-_ease((frame-start)/(RATE*.018))
                    lift_z = .18*attack+.21*(1-attack)*_ease((hz-330.)/135.)
                    closure = max(0., closure-support_z*lift_z/.66)
                sample *= 1 - .66*closure
            if (symbol == "s" or voiced_z) and frame < end:
                if friction_clock:
                    friction_seed = (22695477*friction_seed + 1) & 0xffffffff
                    white = friction_seed / 2**31 - 1
                else:
                    seed = (1664525*seed + 1013904223) & 0xffffffff
                    white = seed / 2**31 - 1
                if shaped_s or voiced_z:
                    difference = white - white2
                    white2, white1 = white1, white
                    low1, low2 = la*low1 - lb*low2 + lc*difference, low1
                    high1, high2 = ha*high1 - hb*high2 + hc*difference, high1
                    t = min(1., (frame-start+1)/rise, (stop-frame)/fall)
                    if s_release and frame >= stop-s_release:
                        # Open later but land on the original last sample.
                        t = max(t, min(1., (frame-start+1)/rise, (stop-frame-1)/release_fall))
                    level = .21 * (1 + .25*drive) if voiced_z else .31
                    hiss = level * (low1 + .72*high1) * t*t*(3 - 2*t)
                    if balance_z and frame < stop:
                        # Follow both sources before the common gain. Smooth the
                        # ratio over two filter stages, with no state across phones.
                        z_voice += (sample*sample-z_voice)/(.0016*RATE)
                        z_air += (hiss*hiss-z_air)/(.0016*RATE)
                        db = 10*math.log10((.095*z_voice+.0001)/(z_air+.0001))
                        z_adjust += (max(-2.5, min(2.5, db))-z_adjust)/(.0016*RATE)
                        z_window = min((frame-start-.006*RATE)/(.010*RATE), (stop-1-frame)/(.012*RATE))
                        z_gain = 10**(z_room*_ease(z_window)*z_adjust/20)
                        # Keep the expected combined power when shifting the mix.
                        z_scale = math.sqrt((z_voice+z_air+.0001)/(z_voice+z_gain*z_gain*z_air+.0001))
                        sample *= z_scale
                        hiss *= z_gain*z_scale
                    sample += hiss
                    if (voiced_z and caps.get("wideZSlide") and caps.get("wideZSupport")
                            and approach and history[-1] > 1200 and frame < stop):
                        # Lift voice and turbulence together as the descending
                        # source crosses the weak region above the low resonance.
                        weight = _ease(min((frame-start-.006*RATE)/(RATE*.015), (stop-1-frame)/(RATE*.030)))
                        sample *= 1 + .38*weight*_ease((hz-315.)/155.)*_ease((history[-1]-1200)/100.)
                    if s_release and frame >= stop-s_release:
                        ry1, ry2 = sa1*ry1-sb1*ry2+sc1*white, ry1
                        rz1, rz2 = sa2*rz1-sb2*rz2+sc2*white, rz1
                        rw1, rw2 = sa3*rw1-sb3*rw2+sc3*white, rw1
                        opening = _ease((frame-stop+s_release+1)/s_release)
                        taper = _ease((stop-1-frame)/24)
                        tract_gain = .51
                        if tract_amount:
                            # Keep the final millisecond used by _balance_s_release exact.
                            tract_gain += tract_amount*_ease((stop-1-frame-.001*RATE)/(.0015*RATE))
                        sample += tract_gain*opening*taper*(ry1+.7*rz1+.4*rw1)
                else:
                    fall = (stop-frame)/96
                    if s_air_out and fall < 1:
                        full = .72 + .28*_ease(fall)
                        fall = full if air_out_weight == 1 else fall+(full-fall)*air_out_weight
                    sample += .12 * (white-noise) * min(1, (frame-start+1)/96, fall)
                    noise = white
            if s_air_in and frame-start < s_air_in:
                s_air_seed = (1664525*s_air_seed + 1013904223) & 0xffffffff
                jet = s_air_seed / 2**31 - 1
                sample += .12*.72*air_in_weight*(jet-s_air_noise)*_ease(1-(frame-start)/(s_air_in-1))
                s_air_noise = jet
            if brief_gain and frame < stop:
                # The two checkpoint sides agree at the phoneme boundary.
                if voiced_z:
                    brief_weight = 1-_ease((frame-start-.004*RATE)/(.016*RATE))
                else:
                    brief_fade = min(.020*RATE, (stop-start-1)/2)
                    brief_weight = _ease((frame-(stop-1)+1.6*brief_fade)/brief_fade)
                sample *= 10**(brief_gain*brief_weight/20)
            if coda_span:
                # Ease the level after the power follower. Hand back the
                # residual resonance as the glottal drive falls to zero.
                sample *= 10**(-.225*coda_fade*_ease((stop-1-frame)/192.))
            if dynamics:
                phrase_gain = _phrase_level(history[3]+frame-start, frame-swell_start, swell_end-swell_start,
                                            sustained, ending, shape_hold, end_weight, breath_mix, breath_limit)
                if graded and frame < stop:
                    # Lean into the first part of the sustain. Leave the
                    # attack and last 100 ms to the existing breath ramps.
                    width = min(stop-start, RATE*3//2)
                    progress = (frame-start-.100*RATE)/(width-.200*RATE)
                    if 0 < progress < 1:
                        rise = _ease(progress/.38)
                        relax = _ease((1-progress)/.62)
                        phrase_gain *= 10**(.85*motion_depth*rise*relax/20)
                if inflection and frame < start+settle:
                    # Ease the first crest without moving the consonant boundary.
                    t = (frame-start)/settle
                    phrase_gain *= 10**(-soften_s*math.sin(math.pi*t)**2/20)
                sample *= phrase_gain
            # Ease the sound down and back without restarting the oscillator,
            # resonators or power follower. The low point is still voiced.
            # Shorten both ramps together, including when resuming on the rising side.
            if hold_out and frame >= stop-fall_frames:
                sample *= 1 - fall_depth*_ease((frame-stop+fall_frames)/fall_frames)
            if hold_in and frame < start+rise_frames:
                sample *= (1-rise_depth) + rise_depth*_ease((frame-start)/rise_frames)
            if repeat_out and frame >= stop-fall_repeat:
                sample *= 1 - (light_fall if light_out else .66)*_ease((frame-stop+fall_repeat)/fall_repeat)
            if repeat_in and frame < start+rise_repeat:
                progress = _ease((frame-start)/rise_repeat)
                sample *= (.58 + light_lift + (.42-light_lift)*progress) if light_in else (.34 + .66*progress)
            if rest_taper and frame >= swell_end-rest_taper:
                # Taper residual filter energy inside the gate, never into the rest.
                sample *= 1 - taper_depth*_ease(1 - (swell_end-1-frame)/rest_taper)
            fade = min(1, (end+tail-1-frame)/tail)
            if mid_gain and frame < stop:
                window = _ease(min((frame-start)/(.045*RATE), (stop-1-frame)/(.055*RATE)))
                sample *= 10**(mid_gain*window/20)
            if step_balance and frame < stop:
                # Track the uncorrected signal after vowel and phrase shaping. A pair
                # of short filters suppresses individual glottal cycles.
                step_fast += (sample*sample-step_fast)/(.003*RATE)
                step_slow += (step_fast-step_slow)/(.003*RATE)
                step_mean += (step_slow-step_mean)/(.045*RATE)
                if step_edge is not None:
                    elapsed = (frame-step_edge)/RATE
                    target_mix = step_depth*_ease((.100-elapsed)/.045)
                    step_mix += (target_mix-step_mix)/(.002*RATE)
                    error_db = 10*math.log10((step_mean+.001)/(step_slow+.001))
                    gain_db = max(-3., min(3., .65*error_db))*_ease((abs(error_db)-1.5)/1.5)
                    taper = _ease((stop-1-frame)/(.025*RATE))
                    sample *= 10**(gain_db*step_mix*taper/20)
            if na_depth:
                position = (frame-start)/(stop-start-1)
                fade *= 10**(-na_depth*_ease((position-.06)/.22)*_ease((1-position)/.58)/20)
            if nasal_attack and frame < start+45*ms:
                # Leave the first cycles and the transition to the vowel intact.
                elapsed = (frame-start)/ms
                fade *= 10**(-nasal_attack*_ease((elapsed-3)/11)*_ease((45-elapsed)/28)/20)
            if air_balance and frame < start+balance_span:
                # Work after the power follower to keep the following body exact.
                t = (frame-start)/(balance_span-1)
                fade *= 10**(-air_balance*_ease(min(4*t, 2*(1-t)))/20)
            if isolated_rise and frame < start+isolated_rise:
                envelope = _ease((frame-start+.5)/isolated_rise)
                fade *= envelope**s_rise_weight if s_pause else envelope
            if timed_voiced and burst_at <= frame < stop:
                scale = phrase_gain if dynamics else 1.
                voiced_frames.append((sample, scale*new_noise, scale*old_noise, fade))
                continue
            if timed_stop and burst_at <= frame < stop:
                stop_reference.append(24000*math.tanh(dry_stop*(phrase_gain if dynamics else 1.))*fade)
            value = round(24000*math.tanh(sample)*fade)
            if core_changes is not None and frame < stop and core_delta:
                alternate = round(24000*math.tanh(sample+core_delta)*fade)
                core_changes.append((2*(frame-origin),alternate-value))
            struct.pack_into("<h", audio, 2*(frame-origin), value)
        if trill and trill_cycles == 2 and caps.get("trillContrast"):
            _balance_trill(audio, start-origin, stop-start)
        if incoming_cents and caps.get("slideLanding") and curve is None and stop <= note["endFrame"]:
            _settle_slide(audio, start-origin, stop-start, incoming_cents)
            # A gap ends this vowel even when another phrase follows.
            # Do not reshape a contiguous transition or a held group.
            if caps.get("shortFallLanding") and start == swell_start and stop == swell_end:
                room = events[ordinal+1]["startFrame"]-stop if ordinal+1 < len(events) else FULL_REST
                if room > 0:
                    _settle_short_fall(audio, start-origin, stop-start, incoming_cents, room)
        if voiced_z and z_blend and target and caps.get("zReleaseLevel"):
            _ease_z_release(audio, stop-origin, int(opening_span))
        if tap_from and caps.get("tapLevel"):
            _ease_tap_rise(audio, start-origin, contact_start-start)
            if (tap_bridge and target and following.get("namespace") is None
                    and following["resolvedNoteId"] not in curves):
                _bridge_tap(audio, start-origin, contact_start-start, *history[body_index:body_index+2],
                            brief=caps.get("briefTapBridge",False))
        if ((tap_from or isolated_tap) and caps.get("tapRelease") and target
                and event.get("namespace") is None and curve is None):
            pending_tap = (stop, stop-start, isolated_tap)
        if timed_voiced:
            _mix_voiced_burst(audio, burst_at-origin, voiced_frames)
        if timed_stop:
            _match_stop_power(audio, burst_at-origin, stop_reference)
        if balance_jet:
            _balance_jet(audio, start-origin, stop-start, jet_power, jet_reference)
            if caps.get("syllableBalance") and stop-start < RATE//10:
                pending_jet = (start-origin, stop, symbol, event["resolvedNoteId"])
        if low_carry or upper_carry:
            # A negative checkpoint tags an upper-register lift, never attenuation.
            lift = history[lift_index]
            maximum = 8.5 if deep_carry else 2.75
            if not (-maximum if upper_carry else 0.) <= lift <= (1.25 if low_carry else 0.):
                raise ValueError("invalid carry gain")
            decay = min(RATE*40//1000, (stop-start)//2)
            if lift < 0:
                decay = min(RATE*66//1000, (stop-start)*4//5)
                if lift_out or extended_fall:
                    decay = min(decay, stop-start-glide)
            if lift < -2.75:
                span = min(RATE*180//1000, stop-start-(glide if lift_out or extended_fall else 0))
                _deep_lift(audio, start-origin, span, -lift, False)
            else:
                _apply_lift(audio, start-origin, decay, abs(lift), False)
            gain_db = 0.
            if lift_out:
                params = (audio, stop-origin, note["midi"], interval, source[0])
                if upper_carry:
                    gain_db = -_carry_lift(*params, upper=True, deep=deep_carry, length=glide)
                if low_carry and not gain_db:
                    gain_db = _carry_lift(*params, length=glide)
                if gain_db > 0:
                    rise = RATE*26//1000
                    _apply_lift(audio, stop-origin-rise, rise, gain_db, True)
            # Store inactive lifts as positive zero in every mode.
            history[lift_index] = gain_db or 0.
        # A short gate limits the slide to half its duration. Use the actual
        # span for the 32–48 ms fade, including on tuned notes.
        if (caps.get("heldSlideLevel") and glide and abs(interval)>600 and following
                and (offset_pair or (following["id"] in wide_ids and curve is None
                                     and following["resolvedNoteId"] not in curves))):
            strength = _ease((abs(interval)-600)/600)*_ease((glide-.032*RATE)/(.016*RATE))
            _smooth_rise(audio, stop-origin, glide, strength, support=True,
                         crest=caps.get("heldSlideCrest", False))
        if tune_out and caps.get("carryBalance"):
            peak_hz = 440*2**((note["midi"]-69+max(0., interval)/100)/12)
            if peak_hz > source[0]+35:
                _balance_carry(audio, stop-origin, glide)
                if (caps.get("riseLevel") and symbol in ("ɯ", "u")
                        and interval > 800 and glide > LEGATO_FRAMES):
                    strength = _ease((peak_hz-680)/90)*_ease((interval-800)/200)
                    _smooth_rise(audio, stop-origin, glide, strength)
        if open_h and caps.get("palatalFlow"):
            _support_air_tail(audio, stop-origin, stop-start)
        if (caps.get("kBurstBalance") and symbol == "k" and air_out
                and event.get("namespace") is None and following.get("namespace") is None):
            _balance_k_burst(audio, stop-origin, burst_span)
        if caps.get("releaseBridge") and symbol in ("t", "p") and air_out:
            _bridge_release(audio, stop-origin, burst_span)
            if symbol == "t" and caps.get("tBurstBalance"):
                _balance_t_burst(audio, stop-origin, burst_span)
        if rounded_loss:
            _balance_short_oi(audio, stop-origin, stop-start, rounded_loss, rounded_mix)
        if caps.get("curvedOILevel"):
            incoming_lift = history[oi_index]
            if not 0 <= incoming_lift <= 5 or (incoming_lift and symbol != "i"):
                raise ValueError("invalid curved vowel level checkpoint")
            if incoming_lift:
                limit = RATE*240//1000 if caps.get("longOIRecovery") else (
                    RATE*110//1000 if caps.get("longOILevel") else RATE//20)
                span = min(stop-start, limit)
                _deep_lift(audio, start-origin, span, incoming_lift, False,
                           sustain=_ease((span-.050*RATE)/(.012*RATE)))
            history[oi_index] = 0.
        if (caps.get("vowelArrival") and caps.get("shortOI") and symbol == "o" and next_symbol == "i"
                and curve and curve["interpolation"] == "linear" and curve["points"][0]["frame"] == start
                and start == note["startFrame"] and stop == note["endFrame"]
                and event.get("namespace") is None and following.get("namespace") is None
                and stop == notes[following["resolvedNoteId"]]["startFrame"]
                and following["resolvedNoteId"] not in curves and event["unit_id"] != following["unit_id"]
                and not (repeat_in or hold_in or air_in)):
            _support_curved_o(audio, stop-origin, stop-start)
            if (caps.get("curvedOILevel") and note["midi"] == notes[following["resolvedNoteId"]]["midi"]
                    and following["id"] not in hold_ids and following["id"] not in repeat_ids):
                # Below the first /i/ resonance a temporary loss in the
                # outgoing tract can recover on its own at the boundary.
                fundamental = 440*2**((note["midi"]-69)/12)
                above = _ease((fundamental-vowels["i"][0]-30)/65)
                lift = above*_curved_oi_lift(audio, stop-origin, stop-start, following["endFrame"]-stop,
                                             longer=caps.get("longOILevel", False),
                                             local=caps.get("longOIRecovery", False))
                if lift:
                    span = min((stop-start)*2//3, RATE*30//1000)
                    _deep_lift(audio, stop-origin-span, span, lift, True)
                    history[oi_index] = lift
        if joined_sweep:
            code = history[sweep_index]
            if code:
                if (not -300<=code<=250 or symbol not in vowels or stop-start<RATE//10
                        or curve is not None or (code<0 and stop-start<RATE//4)):
                    raise ValueError("invalid sweep checkpoint")
                span = RATE*(90 if code<0 else 30)//1000
                for i in range(span):
                    pos = 2*(start-origin+i)
                    v, = struct.unpack_from("<h",audio,pos)
                    gain = 10**(-code*_ease(1-i/(span-1))/2000)
                    struct.pack_into("<h",audio,pos,_sweep_sample(v,gain))
            history[sweep_index] = 0
        if (caps.get("sweepLevel") and not blend_vowels and glide and transition
                and symbol in vowels and next_symbol in vowels and symbol!=next_symbol
                and stop-start>=RATE//10 and following["endFrame"]-stop>=RATE//10
                and curve is None and following["resolvedNoteId"] not in curves
                and stop==note["endFrame"]==following["startFrame"]
                and event["unit_id"]!=following["unit_id"]
                and not (hold_in or hold_out or repeat_in or repeat_out)):
            cut = 0
            if joined_sweep and interval>0:
                cut = _sweep_cut(audio,stop-origin)
                if (supported_sweep and not cut and interval>=500 and stop-start>=RATE//4
                        and following["endFrame"]-stop>=RATE//4):
                    cut = _sweep_lift(audio,stop-origin)
                history[sweep_index] = cut
            hops = _sweep_hops(interval,glide,stop-start) if caps.get("sweepFall") else 20
            _ease_swept_peak(audio,stop-origin,cut,hops=hops)
            if (caps.get("sweepBridge") and interval>800 and not cut
                    and min(stop-start,following["endFrame"]-stop)>=RATE//4):
                _bridge_sweep_dip(audio,stop-origin,interval)
        if (caps.get("tunedVowelLevel") and blend_vowels and symbol in vowels
                and next_symbol in vowels and symbol != next_symbol
                and stop == note["endFrame"] == notes[following["resolvedNoteId"]]["startFrame"]
                and stop == following["startFrame"] and not (hold_in or hold_out or repeat_in or repeat_out)):
            eligible = _level_curve_pair if caps.get("curvedVowelLevel") else _gate_offsets
            if eligible(note, notes[following["resolvedNoteId"]], curves):
                bend = 0.
                if caps.get("curvedVowelLevel") and curve and curve["interpolation"] == "linear":
                    # Only count authored motion in the window being corrected.
                    motion = 0.
                    for a, b in zip(curve["points"], curve["points"][1:]):
                        span = min(stop,b["frame"])-max(stop-transition,a["frame"])
                        if span > 0:
                            motion += abs(b["value"]-a["value"])*span/(b["frame"]-a["frame"])
                    bend = _ease(motion/40)
                _tame_tuned_overlap(audio, stop-origin, transition, blend_amount, bend=bend)
                if caps.get("spreadVowelLevel") and curve and curve["interpolation"] == "linear":
                    incoming_curve = curves.get(following["resolvedNoteId"])
                    if (incoming_curve and incoming_curve["interpolation"] == "linear"
                            and _matching_pitch(note, notes[following["resolvedNoteId"]], curves)):
                        guard = caps.get("guardVowelLevel",False)
                        if not guard or stop-start >= transition+RATE//50:
                            ramp = 1.
                            if guard and caps.get("shortGuardRamp"):
                                spare = stop-start-transition-RATE//50
                                ramp = _ease(spare/(RATE//100))
                            _spread_vowel_level(audio, stop-origin, transition, blend_amount,
                                                guard=guard, ramp=ramp)
        if (caps.get("vowelLevel") and blend_vowels and symbol in vowels
                and next_symbol in vowels and curve is None and following["resolvedNoteId"] not in curves):
            # Only touch samples owned by this event. No additional lookahead
            # or state is needed when the next vowel starts a resumed request.
            _tame_overlap(audio, stop-origin, transition, blend_amount)
            if (caps.get("vowelRise") and event["unit_id"] != following["unit_id"]
                    and symbol != next_symbol and stop == following["startFrame"]
                    and stop == note["endFrame"] == notes[following["resolvedNoteId"]]["startFrame"]
                    and not (hold_in or hold_out or repeat_in or repeat_out)):
                _ease_vowel_rise(audio, stop-origin, stop-start)
            if caps.get("vowelSlideLevel") and glide and event["unit_id"] != following["unit_id"]:
                _level_vowel_slide(audio, stop-origin, stop-start, glide)
                if symbol == "e" and next_symbol == "o":
                    _level_e_to_o(audio, stop-origin, stop-start, glide, interval,
                                  notes[following["resolvedNoteId"]]["midi"])
        if slide_crest:
            _ease_slide_crest(audio, stop-origin, slide_crest)
        if symbol == "s" and caps.get("sFlow") and event.get("namespace") is None:
            _smooth_s_body(audio, start-origin, stop-start)
        if s_release and caps.get("sReleaseBalance"):
            pending_s = (stop, s_release)
        if preceding_s and symbol in vowels and preceding_s[0] == start:
            _balance_s_release(audio, start-origin, preceding_s[1], stop-start)
        if (air_in and caps.get("settleEntry") and curve is None
                and event.get("namespace") is None and stop <= note["endFrame"]):
            _settle_entry(audio, start-origin, stop-start, brief=caps.get("briefEntry", False))
            if caps.get("airHandoff") and not opening_frames:
                _ease_air_handoff(audio, start-origin, air_in)
            if caps.get("airOnsetLevel") and start == note["startFrame"] and not opening_frames:
                # The checkpoint carries the incoming air span. Use only the
                # vowel's own samples, within the existing 80 ms lookahead.
                amount = .75*_ease((air_in-.004*RATE)/(.004*RATE))
                if amount:
                    _level_voiced_onset(audio, start-origin, stop-start, amount)
                if air_shape:
                    steady = min(stop-glide, swell_end-max(ending, release, rest_taper))-start
                    if steady >= .050*RATE:
                        _shape_air_entry(audio, start-origin, air_shape*_ease((steady-.050*RATE)/(.010*RATE)))
            if (caps.get("palatalILevel") and palatal and history[palatal_index] in (1, 2)
                    and symbol == "i" and start == note["startFrame"]):
                # Both the generic palatal marker and the dedicated /ɕ/
                # marker carry a release. Exclude the planned phrase taper
                # so a quiet ending cannot be mistaken for a loud attack.
                steady_end = min(stop, swell_end-max(ending, release, rest_taper))
                _palatal_i_level(audio, start-origin, stop-start, steady_end-start)
            if opening_frames and caps.get("palatalRise") and symbol in ("ɯ", "u"):
                _palatal_rise(audio, start-origin, stop-start)
        if valley_end:
            _balance_air_valley(audio, start-origin, air_in, valley_cycles)
        if upper_carry and gain_db < 0:
            # Do not feed the lift back into the preceding onset measurement.
            apply = _deep_lift if gain_db < -2.75 else _apply_lift
            apply(audio, stop-origin-glide, glide, -gain_db, True)
        if (preceding_tap and preceding_tap[0] == start and symbol in vowels and curve is None
                and event.get("namespace") is None):
            _ease_tap_release(audio, start-origin, stop-start, preceding_tap[1], isolated=preceding_tap[2])
        after_b = b_opening and history[b_index] and caps.get("briefBSupport")
        periodic_i = caps.get("periodicI")
        if ((after_b or periodic_i) and symbol == "i" and next_symbol in air_phones
                and curve is None and event.get("namespace") is None
                and following.get("namespace") is None and following["resolvedNoteId"] not in curves):
            level = _phrase_level(history[3], 0, stop-start, True, 0,
                                  prior=breath_mix, limit=breath_limit) if dynamics else 1.
            fundamental = 440*2**((note["midi"]-69)/12) if periodic_i else None
            if air_in and caps.get("airIBalance"):
                _trim_air_i(audio, start-origin, stop-start, level, fundamental)
            _support_brief_i(audio, start-origin, stop-start, level, hz=fundamental, after_b=after_b)
        if b_opening:
            if history[b_index] and symbol in vowels and curve is None and event.get("namespace") is None:
                _settle_entry(audio, start-origin, stop-start, after_b=True)
            history[b_index] = int(bool(symbol == "b" and target and curve is None
                                        and event.get("namespace") is None and following.get("namespace") is None
                                        and following["resolvedNoteId"] == note["id"]
                                        and following["unit_id"] == event["unit_id"]))
        if preceding_jet and symbol in vowels:
            offset, boundary, jet_symbol, owner = preceding_jet
            if start == boundary and event["resolvedNoteId"] == owner:
                _balance_syllable(audio, offset, start-origin, stop-origin, jet_symbol)
        if (caps.get("briefNasalLevel") and opening and symbol in ("m", "n") and approach
                and stop == note["startFrame"] == following["startFrame"]
                and following["resolvedNoteId"] == note["id"] and following["unit_id"] == event["unit_id"]
                and following.get("namespace") is None):
            _level_brief_nasal(audio, start-origin, stop-start, history[-1], nasal_cycles)
        if (caps.get("upperNo") and opening and approach and history[-1] < 0
                and symbol == "n" and next_symbol == "o" and stop == note["startFrame"]
                and event.get("namespace") is None and following.get("namespace") is None
                and event["unit_id"] == following["unit_id"] and following["resolvedNoteId"] == note["id"]
                and following["startFrame"] == stop):
            _ease_upper_no(audio, stop-origin, stop-start, note["midi"], -history[-1])
        if ((caps.get("linkedNo") or caps.get("fallingNo")) and opening
                and symbol == "n" and next_symbol == "o"
                and approach and stop == note["startFrame"] and curve is None
                and event.get("namespace") is None and following.get("namespace") is None
                and event["unit_id"] == following["unit_id"] and following["resolvedNoteId"] == note["id"]
                and following["startFrame"] == stop):
            if caps.get("linkedNo") and history[-1] < 0:
                _linked_no(audio, start-origin, stop-start, _ease((-history[-1]-95.)/205.))
                if caps.get("lowNoBalance"):
                    _balance_low_no(audio, start-origin, stop-start, note["midi"], -history[-1])
            if caps.get("fallingNo") and history[-1] > 0:
                _falling_no(audio, start-origin, stop-start, history[-1])
                if caps.get("longFallingNo"):
                    _long_falling_no(audio, start-origin, stop-start, history[-1], note["midi"])
        if (caps.get("maContrast") and nasal_mix and opening and symbol == "m" and next_symbol == "a"
                and curve is None and event.get("namespace") is None and following.get("namespace") is None
                and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]
                and stop == note["startFrame"] and following["startFrame"] == stop):
            _ma_contrast(audio, start-origin, stop-start)
            if caps.get("maRelease"):
                _ease_nasal_release(audio, stop-origin, stop-start)
        if (caps.get("gapNasalOnset") and symbol == "n" and approach and entry_gain == 0
                and history[-1] < -100 and stop == note["startFrame"]):
            _ease_rising_n_attack(audio, start-origin, stop-start, -history[-1])
        if (caps.get("miRecovery") and nasal_attack and nasal_mix
                and symbol == "m" and next_symbol == "i"
                and following["unit_id"] == event["unit_id"]
                and following["resolvedNoteId"] == note["id"] and stop == note["startFrame"]):
            _recover_mi(audio, start-origin, stop-start, nasal_attack, rest_weight)
        if (nasal_mix and opening and ((symbol == "m" and caps.get("mClosure"))
                or (symbol == "n" and caps.get("nFundamental") and (not approach or abs(history[-1]) <= 100)))
                and curve is None and event.get("namespace") is None and following.get("namespace") is None
                and stop == note["startFrame"] == following["startFrame"]
                and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]):
            fundamental = 440*2**((note["midi"]-69)/12) if symbol == "n" else None
            mu_pole = caps.get("muPole") and symbol == "m" and next_symbol in ("u", "ɯ")
            _shape_nasal_closure(audio, start-origin, stop-start, fundamental=fundamental, mu_pole=mu_pole)
            if mu_pole and caps.get("muRelease"):
                _ease_nasal_release(audio, stop-origin, stop-start, close_back=True)
        if (caps.get("nuRelease") and nasal_mix and opening and symbol == "n"
                and next_symbol in ("u", "ɯ") and curve is None
                and event.get("namespace") is None and following.get("namespace") is None
                and stop == note["startFrame"] == following["startFrame"]
                and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]):
            _ease_nasal_release(audio, stop-origin, stop-start, close_back=True)
        if (caps.get("clarifyE") and symbol == "e" and event.get("namespace") is None
                and symbol in vowels and start >= note["startFrame"] and stop <= note["endFrame"]):
            # The reverse e-i sequence can lose contrast with extra H2/H3.
            hz_e = None
            if (caps.get("eHarmonics") and curve is None and stop-start < .320*RATE
                    and next_symbol != "i"):
                hz_e = 440*2**((note["midi"]-69)/12)
            _clarify_e(audio, start-origin, stop-start, vowels[symbol][1], hz_e)
        if arrival_pairs:
            strength = history[nasal_arrival_index]/255.
            history[nasal_arrival_index] = 0
            if (strength and symbol in arrival_vowels
                    and curve is None and event.get("namespace") is None
                    and start == note["startFrame"] and stop <= note["endFrame"]):
                lead = RATE*24//1000 if ordinal else 0
                _settle_voiced_arrival(audio, start-origin, stop-start, strength, lead,
                                       nasal=True, vowel=symbol)
            if (opening and curve is None and (symbol, next_symbol) in arrival_pairs
                    and (next_symbol == "i" or (following["startFrame"] == stop and event["unit_id"]
                         and event["alphabet"] == following["alphabet"] == "ipa"))
                    and event.get("namespace") is None and following.get("namespace") is None
                    and stop == note["startFrame"] and following["resolvedNoteId"] == note["id"]
                    and following["unit_id"] == event["unit_id"]):
                history[nasal_arrival_index] = round(255*_ease((stop-start-.035*RATE)/(.020*RATE)))
        if tap_arrival:
            strength = history[arrival_weight_index]/255.
            history[arrival_weight_index] = 0
            if (strength and symbol in vowels and curve is None and event.get("namespace") is None
                    and start == note["startFrame"] and stop <= note["endFrame"]):
                # At a vowel checkpoint the preceding ten milliseconds
                # already belong to the cached prefix.
                lead = RATE//100 if ordinal else 0
                _settle_tap_arrival(audio, start-origin, stop-start, strength, lead)
            if (tap_from and target and curve is None and event.get("namespace") is None
                    and following.get("namespace") is None and stop == note["startFrame"]
                    and following["resolvedNoteId"] == note["id"] and following["unit_id"] == event["unit_id"]):
                # The outgoing tract becomes available just above 28 ms.
                # Start at zero there so a one-frame edit cannot switch
                # on a partially developed release.
                history[arrival_weight_index] = round(255*_ease((stop-start-.028*RATE)/(.006*RATE)))
        ei_support = 0
        if (caps.get("eiLevel") and symbol == "e" and next_symbol == "i" and curve is None
                and event.get("namespace") is None and following.get("namespace") is None
                and start == note["startFrame"] and stop == note["endFrame"]
                and event["unit_id"] != following["unit_id"] and not (repeat_in or hold_in or air_in)
                and following["resolvedNoteId"] not in curves and following["id"] not in hold_ids
                and following["id"] not in repeat_ids and "i" in vowels):
            destination = notes[following["resolvedNoteId"]]
            if (stop == destination["startFrame"] and following["endFrame"] <= destination["endFrame"]
                    and destination["midi"] > note["midi"]):
                # Use the existing incoming /i/ gain slot. Only the outgoing
                # vowel's PCM is needed, even when resuming exactly at /i/.
                hz_i = 440*2**((destination["midi"]-69)/12)
                strength = _ease((hz_i-vowels["i"][0]-30)/65)
                # Near F2 the third harmonic can restore the incoming
                # vowel on its own, well before the gain envelope decays.
                detuning = abs(3*hz_i-vowels["i"][1])
                strength *= .45+.55*_ease((detuning-75)/100)
                lift = strength*_curved_oi_lift(audio, stop-origin, stop-start,
                                                following["endFrame"]-stop, longer=True, local=True)
                if lift:
                    span = min((stop-start)*2//3, RATE*30//1000)
                    _deep_lift(audio, stop-origin-span, span, lift, True)
                    history[oi_index] = lift
                    if ei_bridge and stop-start >= RATE*80//1000:
                        # Measure after the ordinary e/i gain. Only bridge a
                        # residual dip, using no samples beyond this gate.
                        ms = RATE//1000
                        room = _ease((stop-start-80*ms)/(30*ms))
                        room *= _ease((following["endFrame"]-stop-60*ms)/(30*ms))
                        room *= _ease((hz_i-580.)/45.)*_ease((790.-hz_i)/85.)
                        loss = _opening_loss(audio, stop-origin)
                        ei_support = round(120*room*_ease((loss-3.2)/1.4))
        if (caps.get("sOnsetLevel") and attack and breath
                and event.get("namespace") is None and stop <= note["endFrame"]):
            full_attack = attack == RATE*6//1000
            level_entry = curve is None or (full_attack and caps.get("sCurveTract"))
            flat = 0.
            if (caps.get("sFlatEntry") and (full_attack or caps.get("sShortFlatEntry"))
                    and not level_entry
                    and event["alphabet"] == "ipa" and symbol in ("a","e","i","o","u")):
                flat = _flat_s_weight(curve, start, stop-start)
            # The attack itself saturates at 6 ms. Use the uncapped /s/
            # length from the checkpoint to cross that threshold gradually.
            transition = (caps.get("sCycleBend") and curve is not None
                          and symbol=="a" and event["alphabet"]=="ipa"
                          and caps.get("sCurveTract"))
            if transition:
                amount = _ease((history[0]-.010*RATE)/(.004*RATE))
                amount *= _ease((attack-.004*RATE)/(.001*RATE))
                _level_voiced_onset(audio,start-origin,stop-start,amount,curved_s=True)
            elif (level_entry or flat) and (full_attack or caps.get("briefSOnset")):
                # A horizontal lane must follow the same short-consonant ramp
                # as an unmarked note, including the final sample before 6 ms.
                amount = 1. if full_attack else _ease((attack-.001*RATE)/(.003*RATE))
                _level_voiced_onset(audio, start-origin, stop-start,
                                    amount if level_entry else amount*flat,
                                    curved_s=level_entry and curve is not None)
            if full_attack and caps.get("sSustain") and (curve is None or caps.get("bentSustain")):
                weight = _sustain_curve_weight(curve, start) if curve else 1.
                _settle_s_sustain(audio, start-origin, stop-start, weight)
            if caps.get("sRiseControl") and (transition or (full_attack and level_entry)):
                _smooth_s_rise(audio, start-origin, stop-start,
                               curved=curve is not None and caps.get("sCurveEase"),
                               amount=amount if transition else 1.)
            # Quick voicing shortens the attack on these very syllables.
            if curve is not None and caps.get("shortSCurve"):
                _short_s_curve(audio, start-origin, stop-start)
                if brief_u and u_balance is not None:
                    offset = 2*(start-origin)
                    body = struct.unpack_from(f"<{len(u_balance)}h",audio,offset)
                    room = 1.
                    for v,delta in zip(body,u_balance):
                        if delta>0 and v:
                            room = min(room,max(0.,32767/abs(v)-1)/delta)
                    for i,(v,delta) in enumerate(zip(body,u_balance)):
                        struct.pack_into("<h",audio,offset+2*i,round(v*(1+room*delta)))
            if caps.get("sAttackBalance") and full_attack and (curve is None or caps.get("bentSAttack")):
                weight = _sustain_curve_weight(curve, start, 40, allow_offset=True) if curve else 1.
                _balance_s_attack(audio, start-origin, stop-start, weight)
            if caps.get("sVoicingEase") and symbol=="a" and event["alphabet"]=="ipa":
                period = None
                if caps.get("sCycleRise") and curve is None:
                    period = round(RATE/(440*2**((note["midi"]-69)/12)))
                elif second_end is not None:
                    period = first_end
                _ease_s_voicing(audio,start-origin,stop-start,history[0],period,second_end)
                if caps.get("sEntryEnvelope") and second_end is not None:
                    _steady_s_entry(audio,start-origin,stop-start,history[0],period)
            if caps.get("sIEntry") and event["alphabet"] == "ipa" and symbol == "i":
                _support_s_i(audio,start-origin,stop-start)
                if caps.get("sIRise") and curve is None:
                    _spread_s_i_attack(audio,start-origin,stop-start,history[0])
                    if caps.get("sICycleCrest"):
                        _ease_s_i_crest(audio, start-origin, stop-start, note["midi"])
                elif flat:
                    _flat_s_i_mix(audio, start-origin, stop-start, note["midi"], history[0],
                                  crest_phase, crest_weight if crest_phase is not None else 0., flat)
                elif crest_phase is not None:
                    windows = _s_i_bend_windows(crest_phase)
                    if windows:
                        _ease_s_i_crest(audio, start-origin, stop-start, note["midi"],
                                        windows=windows, strength=crest_weight)
            if caps.get("sVowelCrest") and event["alphabet"] == "ipa" and symbol in ("a","o"):
                _ease_s_vowel_crest(audio,start-origin,stop-start)
        if (onset and caps.get("upperRestE") and symbol == "e"
                and event.get("namespace") is None and start == note["startFrame"]
                and stop <= note["endFrame"]):
            _support_upper_e(audio, start-origin, stop-start, note["midi"],
                             air_weight*_rest_e_curve_weight(curve, start, stop))
        if (onset and caps.get("restEntryLevel") and curve is None
                and event.get("namespace") is None and start == note["startFrame"]
                and stop <= note["endFrame"]):
            steady_end = min(stop-glide, swell_end-max(ending, release, rest_taper))
            _settle_voicing(audio, start-origin, steady_end-start, air_weight)
        if (caps.get("shortAirLevel") and (air_in or breath) and symbol in ("a", "o")
                and event.get("namespace") is None and start == note["startFrame"]
                and stop <= note["endFrame"] and (curve is None or caps.get("bentAirLevel"))):
            steady_end = min(stop-glide, swell_end-max(ending, release, rest_taper))
            bend_weight = _air_curve_weight(curve, start, stop) if curve else 1.
            _settle_short_air(audio, start-origin, stop-start, steady_end-start, bend_weight)
        if (caps.get("phraseLevel") and symbol in vowels and not ending
                and start == swell_start == note["startFrame"] and stop == swell_end <= note["endFrame"]
                and not (hold_in or hold_out or repeat_in or repeat_out)
                and event.get("namespace") is None):
            _level_phrase_vowel(audio, start-origin, stop-start)
        if (caps.get("voicedRise") and air_in and not opening_frames
                and start == note["startFrame"] and stop <= note["endFrame"]
                and event.get("namespace") is None):
            _ease_voiced_rise(audio, start-origin, stop-start, air_in, gradual=caps.get("gradualRise"))
        # Only revise a vowel rendered in this request. A resume on the
        # consonant has no preceding PCM to patch. Read 3 ms into /s/.
        if pending_release:
            boundary,duration,front,open_tail = pending_release
            if symbol=="s" and start==boundary and stop-start>=RATE*6//1000:
                _support_before_s(audio,start-origin,duration,stop-start,
                                  front=front,brief=caps.get("briefSJoin"),open_vowel=open_tail)
            pending_release = None
        if (caps.get("linkedSRelease") and symbol in vowels and release
                and event.get("namespace") is None and ordinal+1<len(events)):
            consonant = events[ordinal+1]
            if (consonant["symbol"]=="s" and consonant["alphabet"]=="ipa"
                    and consonant.get("namespace") is None and consonant["unit_id"]!=event["unit_id"]
                    and consonant["startFrame"]==stop<consonant["endFrame"]==note["endFrame"]
                    and note["endFrame"]==notes[consonant["resolvedNoteId"]]["startFrame"]):
                front = symbol=="i" and event["alphabet"]=="ipa" and caps.get("linkedI")
                open_tail = (caps.get("openSRelease") and symbol in ("a","ɑ")
                             and event["alphabet"]=="ipa")
                pending_release = (stop,stop-start,front,open_tail)
        if (caps.get("stopClosure") and symbol in vowels and stop-start >= RATE*50//1000
                and ordinal+1 < len(events) and event.get("namespace") is None):
            consonant = events[ordinal+1]
            if (consonant["symbol"] in ("p", "t", "k") and consonant["symbol"] in caps["supportedIPA"]
                    and consonant.get("namespace") is None and consonant["unit_id"] != event["unit_id"]
                    and consonant["startFrame"] == stop < consonant["endFrame"] == note["endFrame"]
                    and note["endFrame"] == notes[consonant["resolvedNoteId"]]["startFrame"]):
                _prepare_stop_closure(audio, stop-origin)
        if open_release:
            _ease_opening_crest(audio, stop-origin, open_release)
        if open_bridge:
            support = history[opening_index]
            history[opening_index] = 0
            # The two arrivals are exclusive. Codes 1..135 retain the
            # original /a/ meaning, 136..255 encode /i/ in 0.02 dB steps.
            if ei_bridge and support > 135:
                if symbol != "i" or start != note["startFrame"] or stop-start <= RATE*60//1000:
                    raise ValueError("invalid high i bridge checkpoint")
                _bridge_opening(audio, start-origin, RATE*16//1000, 2*(support-135), False, front=True)
            elif support:
                if support > 135 or symbol != "a" or start != note["startFrame"] or stop-start <= .090*RATE:
                    raise ValueError("invalid open vowel bridge checkpoint")
                _bridge_opening(audio, start-origin, min(stop-start, RATE*105//1000), support, False)
            if open_release and following["startFrame"] == stop == notes[following["resolvedNoteId"]]["startFrame"]:
                support = _opening_support(audio, stop-origin, open_release, following["endFrame"]-stop)
                if support:
                    span = RATE*24//1000
                    _bridge_opening(audio, stop-origin-span, span, support, True)
                    history[opening_index] = support
            if ei_support:
                span = RATE*30//1000
                _bridge_opening(audio, stop-origin-span, span, 2*ei_support, True, front=True)
                history[opening_index] = 135+ei_support
        if breath_fade and caps.get("balancedBreath"):
            _balance_breath(audio, stop-origin, tail if stop == end else 0, breath_fade)
        if caps.get("scoreVibratoLevel") and symbol in vowels and curve:
            _level_score_vibrato(audio,start-origin,start,stop,curve)
        if caps.get("sVowelLevel") and s_air_in:
            if curve is None:
                _level_s_vowel(audio, start-origin, stop-start, air_in_weight)
            elif caps.get("sBendLevel"):
                _level_s_vowel(audio, start-origin, stop-start,
                               air_in_weight*_s_bend_weight(curve,start), bent=True)
        if reset_s_phase:
            phase = 0.
            if caps.get("restSAirClock"):
                # The unvoiced pre-roll has its own duration and hiss. Anchor
                # the next excitation to the absolute vowel frame, leaving
                # history[0] available for the length-dependent release.
                seed = _friction_seed(initial_seed ^ 0x7183BA25, stop)
                history[1] = .06  # same initial power as a fresh voiced gate
        if caps.get("sAirOverlap"):
            history[0] = int(s_air_out)
        elif attack_limit or shaped_s:
            history[0] = stop - start if symbol == "s" and (shaped_s or stop == note["startFrame"]) else 0
        if lip_join:
            history[lip_index] = int(outgoing_lip)
        if air_phones:
            history[2] = air_out
        if entry:
            history[4] = 2 if repeat_out else hold_out
        if dynamics:
            history[3] += stop-start
        if palatal:
            history[palatal_index] = int((fronted or sh or palatal_h) and air_out > 0)
            if sh_entry and sh and air_out:
                # Version 2 distinguishes /ɕ/ from other palatal releases.
                history[palatal_index] = 2
        if z_blend:
            history[z_index] = round(into_z*(255 if voiced_smooth else 1))
        if rest_entry:
            history[gap_index] = 0
        if phrase_join:
            history[swell_index] = stop-swell_start if swell_end > stop else 0
        if vibrato_join:
            history[motion_index:motion_index+7] = (
                (1, motion[0], motion[2], motion[3], fast_power, smooth_power, mean_power)
                if continue_motion else (0, 0, 0., 0., 0., 0., 0.))
        if close_join:
            if ni_balance:
                history[high_index+3] = int(bool(ni_lead))
            if ni_lead:
                history[high_index:high_index+3] = (ni_lead, close_low1, close_low2)
            elif close_end > stop:
                carried = round(carry_fraction*min(RATE//10, stop-close_start))
                history[high_index:high_index+3] = (carried, carry_fraction*close_low1, carry_fraction*close_low2)
            else:
                history[high_index:high_index+3] = (0, 0., 0.)
        if high_join:
            history[high_index:high_index+3] = (1, r1, r2) if join_out else (0, 0., 0.)
        if tap_approach:
            # Complete the taper before the deepest tongue contact. Restore
            # just this gain on a resume, leaving the glottal clock intact.
            if tap and history[cut_index]:
                span = min(RATE//250, (stop-start)//3)
                hold = 0
                if tap_arrival:
                    # Keep support through the open cycles. Restore the
                    # original envelope before the centre of tongue contact.
                    hold = max(0, stop-start-RATE*30//1000)
                    span = max(span, stop-start-RATE*19//1000)
                _tap_cut(audio, start-origin, span, history[cut_index], opening=True, hold=hold)
            cut = _tap_approach(audio, stop-origin, stop-start, next_tap_frames, linked=tap_arrival)
            if cut:
                _tap_cut(audio, stop-origin-RATE*16//1000, RATE*16//1000, cut)
            history[cut_index] = cut
        if tap_bridge:
            history[body_index:body_index+2] = (0., 0.)
            if next_tap_frames and stop-start > RATE*32//1000:
                size = RATE*16//1000
                body = struct.unpack_from(f"<{size}h", audio, 2*(stop-origin-2*size))
                history[body_index] = sum(v*v for v in body)/size
                history[body_index+1] = _ease((stop-start-2*size)/size)
        if tap_ending:
            # Share the decrescendo across the vowel and the tongue approach.
            # Restore gain during contact, keeping the release audible.
            if tap_from and history[tail_index]:
                depth = history[tail_index]
                for i in range(start-origin, contact_start-origin):
                    value, = struct.unpack_from("<h", audio, 2*i)
                    struct.pack_into("<h", audio, 2*i, round(value*10**(-depth/2000)))
                _tap_cut(audio, contact_start-origin, contact_span, depth, opening=True)
            history[tail_index] = 0
            if (next_tap_frames and tap_out and ordinal+2 == len(events)
                    and following["endFrame"] == note["endFrame"] == end
                    and following["unit_id"] == event["unit_id"]
                    and following["resolvedNoteId"] == note["id"]):
                room = min((stop-start)//2, PHRASE_END-next_tap_frames, RATE*180//1000)
                depth = round(250*_ease((room-.060*RATE)/(.100*RATE))
                              *_ease((next_tap_frames-.028*RATE)/(.012*RATE)))
                if depth:
                    _tap_cut(audio, stop-origin-room, room, depth)
                    history[tail_index] = depth
        if nasal_core:
            if gap_i:
                code, weight = history[rest_i_index:rest_i_index+2]
                if weight and not (air_in or breath or hold_in or repeat_in):
                    if ((step_i and code == 1 and symbol == "i")
                            or (falling_entry and code == 2 and symbol in vowels)):
                        _step_vowel_entry(audio,start-origin,stop-start,weight)
                    elif symbol == "i":
                        _balance_linked_i(audio,start-origin,stop-start,code,rest_weight=weight)
                history[rest_i_index:rest_i_index+2] = (0, 0)
            marker = history[core_index]
            if caps.get("linkedI") and symbol=="i" and (marker==3 or (linked_body and marker>3)):
                _lift_linked_i(audio, start-origin, stop-start)
                if linked_body and not (air_in or breath or hold_in or repeat_in):
                    _balance_linked_i(audio,start-origin,stop-start,marker)
            # Version 2 distinguishes the preceding nasal on a vowel-only resume.
            nu = back_out or (nu_onset and symbol == "n" and next_symbol == "u")
            history[core_index] = (2 if nu else 1)*int(nasal_mix and opening and (symbol == "m" or nu)
                                      and next_symbol in ("ɯ", "u")
                                      and event.get("namespace") is None and stop == note["startFrame"]
                                      and following["startFrame"] == stop and following["unit_id"] == event["unit_id"]
                                      and following["resolvedNoteId"] == note["id"])
            # Marker 3 identifies an adjacent rising /ɯ/ → /i/ pair even
            # when a resumed request starts on the second vowel.
            if (caps.get("linkedI") and symbol == "ɯ" and ordinal+1 < len(events)
                    and stop == note["endFrame"] and event.get("namespace") is None
                    and (curve is None or (curve["points"][-1]["frame"] == stop
                                           and curve["points"][-1]["value"] == 0))):
                right = events[ordinal+1]
                target_note = notes[right["resolvedNoteId"]]
                if (right["symbol"] == "i" and right.get("namespace") is None
                        and right["startFrame"] == stop == target_note["startFrame"]
                        and event["alphabet"] == right["alphabet"] == "ipa"
                        and right["unit_id"] != event["unit_id"]
                        and target_note["id"] not in curves and target_note["midi"] > note["midi"]):
                    history[core_index] = (_linked_i_reference(audio,stop-origin,stop-start)
                                           if linked_body else 3)
        if tap_opening:
            if history[tap_length_index] and symbol in vowels and curve is None and event.get("namespace") is None:
                _tap_opening(audio, start-origin, stop-start, history[tap_length_index],
                             short=caps.get("shortTapOpening", False))
            history[tap_length_index] = 0
            if (tap_from and target and curve is None and event.get("namespace") is None
                    and following.get("namespace") is None and stop == following["startFrame"]
                    and following["resolvedNoteId"] == note["id"] and following["unit_id"] == event["unit_id"]):
                history[tap_length_index] = min(stop-start, RATE)
        if tap_fall:
            if symbol in vowels and event.get("namespace") is None:
                _settle_tap_fall(audio, start-origin, stop-start, history[fall_index]/255.,
                                 decay=caps.get("tapFallDecay",False))
            history[fall_index] = 0
            if (tap_from and target and approach and event.get("namespace") is None
                    and following.get("namespace") is None and stop == following["startFrame"]
                    and following["resolvedNoteId"] == note["id"] and following["unit_id"] == event["unit_id"]):
                history[fall_index] = round(255*_ease((history[-1]-900.)/300.))
        if tap_carry:
            history[tap_index] = tap_out
        if curved_phones:
            history[arrival_index] = bend_arrival
        if anticipate_z:
            history[z_elapsed_index] = z_advance
        if reentry_slide:
            history[reentry_index] = outgoing
        if (pickup_mi and entry_gain == 0 and nasal_mix and opening
                and symbol == "m" and next_symbol == "i" and curve is None
                and event.get("namespace") is None and following.get("namespace") is None
                and stop == note["startFrame"] == following["startFrame"]
                and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]):
            # Leave short vowels and sustained hums to their own envelopes.
            ms = RATE//1000
            amount = _ease((following["endFrame"]-stop-80*ms)/(40*ms))
            amount *= _ease((90*ms-(stop-start))/(25*ms))
            if amount:
                _recover_mi(audio, start-origin, stop-start, 2.*amount*pickup_mi, 0.)
                if caps.get("upperMiBody"):
                    _upper_mi_body(audio, start-origin, stop-start, note["midi"], amount*pickup_mi)
        if (caps.get("briefMiClosure") and entry_gain > 0 and nasal_mix and opening
                and symbol == "m" and next_symbol == "i" and curve is None
                and event.get("namespace") is None and following.get("namespace") is None
                and stop == note["startFrame"] == following["startFrame"]
                and following["unit_id"] == event["unit_id"] and following["resolvedNoteId"] == note["id"]):
            _brief_mi_closure(audio, start-origin, stop-start, note["midi"],
                              following["endFrame"]-stop, caps.get("extendMiClosure"),
                              history[-1] if approach and caps.get("slideMiClosure") else 0)
        if i_body and curve and caps.get("bendIBody"):
            _bend_i_body(audio, start-origin, start, stop, curve, note["midi"], source[0])
        if brief_repeat:
            history[repeat_index] = out_room if repeat_out else 0
        if mora_link:
            history[mora_index] = int(nasal_out)
        if tune_carry:
            history[tune_index] = int(tune_out)
        if slide_level:
            prior_power, slide_depth = history[slide_level_index:slide_level_index+2]
            if slide_depth and symbol in vowels and curve is None and start == note["startFrame"]:
                _balance_slide_entry(audio, start-origin, stop-start, prior_power, slide_depth/255.)
            slide_power = 0
            if slide_crest:
                span = RATE//100
                slide_samples = struct.unpack_from(f"<{span}h", audio, 2*(stop-origin-span))
                slide_power = round(sum(v*v for v in slide_samples)/span)
            history[slide_level_index:slide_level_index+2] = (slide_power, round(255*slide_crest))
        if nasal_link:
            code = history[link_index]
            upper_link = caps.get("upperNasalLink",False)
            phones = ("m","n") if upper_link else ("m",)
            if code and symbol in phones and stop-start>=RATE*16//1000:
                _shape_nasal_link(audio,start-origin,code,False)
                if caps.get("nasalRelease"):
                    _nasal_release(audio,start-origin,stop-start,code)
            history[link_index] = 0
            link_i = (caps.get("iNasalLink") and symbol=="i" and curve is None
                      and not (hold_in or repeat_in or air_in or breath)
                      and start==note["startFrame"] and "i" in vowels)
            if (symbol=="a" or link_i) and ordinal+1<len(events):
                link = events[ordinal+1]
                if (link["symbol"] in (("n",) if link_i else phones)
                        and event["alphabet"]==link["alphabet"]=="ipa"
                        and event.get("namespace") is None and link.get("namespace") is None
                        and link["unit_id"]!=event["unit_id"] and link["startFrame"]==stop
                        and link["endFrame"]==note["endFrame"]==notes[link["resolvedNoteId"]]["startFrame"]):
                    if link_i:
                        upper = .65
                        code = _i_nasal_gain(audio,stop-origin,stop-start,link["endFrame"]-stop,
                                             note["midi"],vowels["i"][1])
                    else:
                        descent = note["midi"]-notes[link["resolvedNoteId"]]["midi"]
                        upper = _ease((note["midi"]-70)/6)*_ease((descent+4)/4) if upper_link else 0.
                        code = _nasal_link_gain(audio,stop-origin,stop-start,link["endFrame"]-stop,
                                                descent,upper=upper,phone=link["symbol"])
                    _shape_nasal_link(audio,stop-origin,code,True,upper=upper)
                    history[link_index] = code
        if cycle_weight:
            wide = _ease((history[-1]-1200)/600) if caps.get("wideNasalPeriod") else 0.
            _steady_nasal(audio,start-origin,cycle_phase,cycle_weight,wide=wide)
            if caps.get("nasalPhaseLead") and history[-1]>2400:
                _nasal_phase_lead(audio,start-origin,cycle_phase,
                                  cycle_weight*_ease((history[-1]-2400)/600))
        if quick_level:
            code = history[dip_index]
            if code > 250 or (code and (not light_in or in_room >= RATE*60//1000 or stop-start < in_room)):
                raise ValueError("invalid light reattack gain")
            if code:
                _quick_gain(audio,start-origin,code,arriving=True)
            if light_in and caps.get("quickRecovery"):
                _quick_recovery(audio,start-origin,in_room,stop-start)
            code = _quick_dip(audio,stop-origin,out_room) if light_out else 0
            if code:
                _quick_gain(audio,stop-origin-RATE*9//1000,code,arriving=False)
            history[dip_index] = code
        if (caps.get("bentNasalBody") and symbol in ("m", "n") and nasal
                and curve and curve["interpolation"] == "linear"
                and event["alphabet"] == "ipa" and event.get("namespace") is None
                and start < note["startFrame"] < stop < note["endFrame"]
                and ordinal+1 < len(events)):
            right = events[ordinal+1]
            if (right["symbol"] in vowels and right["startFrame"] == stop
                    and right["alphabet"] == "ipa" and right.get("namespace") is None
                    and right["unit_id"] == event["unit_id"] and right["resolvedNoteId"] == note["id"]):
                _support_bent_nasal(audio, start-origin, stop-start)
        if (caps.get("delayedNasalRelease") and symbol in ("m","n") and curve is None
                and event["alphabet"] == "ipa" and event.get("namespace") is None
                and start < note["startFrame"] < stop < note["endFrame"]
                and ordinal+1 < len(events)):
            right = events[ordinal+1]
            if (right["symbol"] == "a" and right["startFrame"] == stop
                    and right["alphabet"] == "ipa" and right.get("namespace") is None
                    and right["unit_id"] == event["unit_id"] and right["resolvedNoteId"] == note["id"]):
                _settle_delayed_nasal(audio, stop-origin, stop-start, stop-note["startFrame"])
        if (caps.get("delayedVowelBalance") and symbol in vowels and curve is None
                and event["alphabet"] == "ipa" and event.get("namespace") is None
                and note["startFrame"] < start < stop <= note["endFrame"]
                and not (hold_in or hold_out or repeat_in or repeat_out)):
            _balance_delayed_vowel(audio, start-origin, stop-start, start-note["startFrame"])
        if gap_balance:
            _balance_gap_end(audio, stop-origin, gap_balance)
            if caps.get("gapTailShape"):
                _shape_gap_tail(audio, stop-origin, gap_balance, 440*2**((note["midi"]-69)/12))
        if balance_end:
            _balance_vowel_end(audio,stop-origin,tail,balance_end)
        if core_changes:
            # Apply after gate-local level processing. The original and alternate
            # signals coincide in both six-ms margins, including on resume.
            _add_local_core(audio, core_changes)
        if settle_s and caps.get("shortVowelS"):
            _support_short_join_body(audio, start-origin, stop-start, ahead)
            if brief_reference:
                _recover_brief_vowel(audio, start-origin, stop-start, dry_power)
        if (caps.get("quietClosure") and glottal and stop == end == note["endFrame"]
                and event["alphabet"] == "ipa" and event.get("namespace") is None
                and symbol in vowels and stop-start >= RATE*80//1000
                and not (caps.get("finalBreath") or balance_end)
                and tail >= RATE*2//1000 and ahead >= RATE*12//1000):
            _quiet_closure(audio, stop-origin, tail)
        if slide_phones:
            history[-1] = carry
        if anchor_pickup:
            # Keep the excitation clock independent of the pickup duration.
            # A brief closure still carries residual voicing and tract energy.
            phase = 0.
            seed = _friction_seed(initial_seed ^ 0x7183BA25, stop)
            power_ref = .06 * (1 - 1/(.065*RATE))**(RATE*80//1000)
            if caps.get("smoothPickupS") and stop-start < RATE*40//1000:
                keep = 1-_ease((stop-start)/(RATE*.040))
                gain *= keep
                noise *= keep
                y1, y2, z1, z2, w1, w2 = (v*keep for v in (y1,y2,z1,z2,w1,w2))
                history[1] = power_ref + keep*(history[1]-power_ref)
            else:
                gain = noise = y1 = y2 = z1 = z2 = w1 = w2 = 0.
                history[1] = power_ref
        state = codec.pack(phase, gain, noise, y1, y2, z1, z2, w1, w2, seed, *history)
    if caps.get("sGatePlan"):
        required = set(caps["sGatePlan"])
        if "resume" in job:
            # The first phone's incoming release is already in the saved state.
            required.intersection_update(e["id"] for e in events[1:])
        if not required <= matched_gates:
            raise ValueError("unmatched s gate: " + ", ".join(sorted(required-matched_gates)))
    if caps.get("smoothTailEnd"):
        # Only attenuate the declared release, after event processing and checkpointing.
        span = min(tail, RATE*6//1000, len(audio)//2)
        for i in range(span-1):
            offset = len(audio)-2*(i+1)
            sample, = struct.unpack_from("<h", audio, offset)
            struct.pack_into("<h", audio, offset, round(sample*_ease(i/(span-1))))
    # Keep all gate offsets, release processing and checkpoints in project time.
    # Only the transport buffer includes the simulated engine delay.
    if caps["timing"]["latencyFrames"]:
        audio[:0] = bytes(2*caps["timing"]["latencyFrames"])
    return dict(**({"endPitch": job["endPitch"]} if "endPitch" in job else {}),
                protocol=caps["protocol"], engineId=caps["engineId"], timing=caps["timing"],
                supportedIPA=caps["supportedIPA"], voiceId=job["voice"]["id"], requestId=job["requestId"],
                pcm=shape, audio=base64.b64encode(audio).decode(), diagnostics=diagnostics,
                checkpoints=checkpoints)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(allow_abbrev=False)
    profile = parser.add_mutually_exclusive_group()
    profile.add_argument("--singer", choices=PROFILES)
    profile.add_argument("--voicebank", help="trusted local formant-bank/1 JSON file")
    parser.add_argument("--voicebank-sha256", help="expected digest of the exact local bank bytes")
    parser.add_argument("--s-air-overlap", action="store_true", help="carry s airflow into a file-backed vowel")
    parser.add_argument("--short-s-air", action="store_true", help="ease --s-air-overlap over 6–10 ms gates")
    parser.add_argument("--s-vowel-level", action="store_true", help="balance unbent vowels after --short-s-air")
    parser.add_argument("--s-bend-level", action="store_true", help="extend --s-vowel-level to gentle piecewise-linear bends")
    parser.add_argument("--score-vibrato-level", action="store_true", help="limit sustained level ripple on authored vibrato")
    parser.add_argument("--singer-binding", action="store_true",
                        help="advertise the selected built-in vowel profile and its digest")
    profile.add_argument("--anticipate", action="store_true")
    parser.add_argument("--brief-vowel-s", action="store_true", help="estimate lost excitation on reset vowels before s")
    parser.add_argument("--short-vowel-s", action="store_true", help="support brief vowel bodies before a pre-note s")
    parser.add_argument("--gap-s-join", action="store_true", help="settle the voiced source before a contiguous pre-note s")
    parser.add_argument("--gap-s-rise", action="store_true", help="scale the isolated s ramp after a short vowel gap")
    parser.add_argument("--short-s-rise", action="store_true", help="limit the isolated rise on short s gates")
    parser.add_argument("--isolated-s-rise", action="store_true", help="ease isolated IPA s attacks after a voice reset")
    parser.add_argument("--soft-s", action="store_true",
                        help="ease voiced excitation before the next lyric's leading IPA s")
    parser.add_argument("--soft-onset", action="store_true",
                        help="ease vowel excitation at note-on immediately after an anticipatory IPA s")
    parser.add_argument("--curve-vibrato-exit", action="store_true",
                        help="scale short vibrato by time available before a matching bend")
    parser.add_argument("--curve-vibrato-entry", action="store_true",
                        help="count connected vowel time toward vibrato onset after an authored bend")
    parser.add_argument("--curve-swell", action="store_true",
                        help="share phrase dynamics across pitch-matched authored curves")
    parser.add_argument("--swell-voice", action="store_true",
                        help="firm the soft voice at the crest of a joined phrase swell")
    parser.add_argument("--soft-voice", type=float, metavar="AMOUNT", default=0.,
                        help="lengthen vowel pulse closure with --glottal (0 to 1)")
    parser.add_argument("--pulse-phase", type=float, metavar="CYCLES",
                        help="offset glottal excitation by a fixed fraction of a cycle in [0, 1)")
    parser.add_argument("--glottal", action="store_true",
                        help="use asymmetric glottal pulses, airflow noise and eased phrase edges")
    parser.add_argument("--legato", action="store_true",
                        help="ease pitch between contiguous notes on the same vowel with --glottal")
    parser.add_argument("--sibilant", action="store_true",
                        help="shape s friction and blend airflow into the next vowel with --glottal")
    parser.add_argument("--brief-s", action="store_true",
                        help="preserve the friction core on brief IPA s with --sibilant")
    parser.add_argument("--clear-final-e", action="store_true",
                        help="retain upper harmonics on a held final IPA e")
    parser.add_argument("--held-release", action="store_true",
                        help="ease vibrato before completing a falling phrase ending")
    parser.add_argument("--phrase-contour", action="store_true",
                        help="settle pitch after airflow and relax unscored phrase endings")
    parser.add_argument("--s-inflection", action="store_true",
                        help="settle into uncurved vowels after s according to phrase breath")
    parser.add_argument("--s-flow", action="store_true",
                        help="smooth brief fluctuations inside frame-anchored IPA s")
    parser.add_argument("--bent-sustain", action="store_true",
                        help="ease post-s vowel peaks under gentle rising or falling bends")
    parser.add_argument("--bent-air-level", action="store_true",
                        help="allow short vowel leveling on small returning linear pitch bends")
    parser.add_argument("--short-air-level", action="store_true",
                        help="ease short /a/ and /o/ peaks following aspiration or /s/")
    parser.add_argument("--s-sustain", action="store_true",
                        help="settle excess energy after the initial attack of a sustained vowel after s")
    parser.add_argument("--tap-arrival", action="store_true",
                        help="ease excess level across the release of a voiced tap into a vowel")
    parser.add_argument("--ei-level", action="store_true",
                        help="support falling energy into a higher i after e")
    parser.add_argument("--clarify-e", action="store_true",
                        help="strengthen mid-front e resonances inside sustained vowels")
    parser.add_argument("--bent-s-attack", action="store_true",
                        help="extend post-s attack balancing to gentle linear pitch curves")
    parser.add_argument("--quiet-closure", action="store_true",
                        help="limit strong ringing at the final IPA vowel with --glottal")
    parser.add_argument("--smooth-tail-end", action="store_true",
                        help="Taper the last 6 ms of the declared release to zero")
    parser.add_argument("--rest-s-air-clock", action="store_true",
                        help="anchor post-rest /s/ breath noise to the vowel onset")
    parser.add_argument("--smooth-pickup-s", action="store_true",
                        help="anchor linked pre-note /s/ with gradual residual decay up to 40 ms")
    parser.add_argument("--anchor-pickup-s", action="store_true",
                        help="restart voicing after long linked pre-note /s/ at the note clock")
    parser.add_argument("--rest-s-phase", action="store_true",
                        help="start voicing at a stable phase after isolated pre-note /s/")
    parser.add_argument("--s-flat-entry", action="store_true",
                        help="match post-s onset gains on plain and near-flat IPA notes")
    parser.add_argument("--s-i-offset-crest", action="store_true",
                        help="allow /si/ pitch offsets, tapering crest control from 30 to 60 cents")
    parser.add_argument("--s-i-bend-crest", action="store_true",
                        help="follow gentle linear pitch bends when leveling /si/ crests")
    parser.add_argument("--s-i-cycle-crest", action="store_true",
                        help="tame delayed /i/ crests after /s/ over two pitch cycles")
    parser.add_argument("--s-i-rise", action="store_true",
                        help="spread steep /i/ onsets after sustained /s/")
    parser.add_argument("--s-i-entry", action="store_true",
                        help="support weak voicing in /si/ after the consonant release")
    parser.add_argument("--s-vowel-crest", action="store_true",
                        help="ease a delayed voiced peak on /sa/ and /so/")
    parser.add_argument("--s-attack-balance", action="store_true",
                        help="ease strong vowel entries after s relative to the following voiced body")
    parser.add_argument("--s-rise-control", action="store_true",
                        help="ease a remaining rapid rise during the first 20 ms after s")
    parser.add_argument("--s-onset-level", action="store_true",
                        help="ease a steep first voiced rise after s without modifying the s")
    parser.add_argument("--falling-vowel-entry",action="store_true",
                        help="ease a restarted vowel after a descending whole tone")
    parser.add_argument("--step-i-entry",action="store_true",
                        help="ease the post-rest /i/ swell on a whole-tone rise from /ɯ/")
    parser.add_argument("--gap-i-body",action="store_true",
                        help="balance rising /ɯ/ to /i/ over a brief same-phrase rest")
    parser.add_argument("--linked-i-body",action="store_true",
                        help="balance a weak sustained /i/ after contiguous rising /ɯ/ with --linked-i")
    parser.add_argument("--nasal-phase-lead",action="store_true",
                        help="blend H1 quadrature on drops above two octaves with --wide-nasal-period")
    parser.add_argument("--wide-nasal-period",action="store_true",
                        help="extend --nasal-period to two neighbors per side on drops over an octave")
    parser.add_argument("--nasal-period",action="store_true",
                        help="blend adjacent cycles inside short descending /n/ with --nasal-slide and --nasal-n")
    parser.add_argument("--i-nasal-link",action="store_true",
                        help="ease high /i/ into anticipated /n/ near F2 with --nasal-release")
    parser.add_argument("--nasal-release",action="store_true",
                        help="ease a second level dip inside a linked nasal with --upper-nasal-link")
    parser.add_argument("--upper-nasal-link",action="store_true",
                        help="support high /a/ into /m/ and /n/ with --nasal-link-level and --nasal-n")
    parser.add_argument("--nasal-link-level",action="store_true",
                        help="support a fading /a/ across a descending /m/ with --nasal-m and --nasal-slide")
    parser.add_argument("--s-entry-envelope", action="store_true",
                        help="steady low curved /a/ attacks after /s/ with --s-cycle-bend")
    parser.add_argument("--s-cycle-bend", action="store_true",
                        help="track the first two pitch cycles of bent /a/ with --s-cycle-rise")
    parser.add_argument("--s-cycle-rise", action="store_true",
                        help="use nominal pitch periods for low straight /a/ entries with --s-voicing-ease")
    parser.add_argument("--s-voicing-ease", action="store_true",
                        help="ease steep IPA /a/ entries after short /s/ with --s-rise-control")
    parser.add_argument("--brief-s-join", action="store_true",
                        help="ease longer IPA /i/ before a brief anticipated /s/ with --linked-i and --linked-s-release")
    parser.add_argument("--open-s-release", action="store_true",
                        help="support the final six milliseconds of sustained /a/ or /ɑ/ before /s/")
    parser.add_argument("--linked-s-release", action="store_true",
                        help="support short vowels and, with --linked-i, longer IPA /i/ before the next syllable's /s/ (requires --soft-s)")
    parser.add_argument("--short-u-balance", action="store_true",
                        help="match fundamental gain with --short-u-resonance")
    parser.add_argument("--short-u-resonance", action="store_true",
                        help="shorten low resonance memory in brief curved /su/ with --short-s-curve")
    parser.add_argument("--short-s-curve", action="store_true",
                        help="balance a 20-40 ms curved vowel after s with --s-curve-ease")
    parser.add_argument("--s-curve-ease", action="store_true",
                        help="spread the voiced rise on pitch curves with --s-curve-tract and --s-rise-control")
    parser.add_argument("--s-curve-tract", action="store_true",
                        help="retain s tract opening and enabled full-onset controls on pitch curves with --s-tract-bridge")
    parser.add_argument("--s-tract-bridge", action="store_true",
                        help="strengthen the opening vowel resonances under fading s")
    parser.add_argument("--s-release", action="store_true",
                        help="open shaped s into an adjacent IPA vowel over the final 6 ms")
    parser.add_argument("--nasal-m", action="store_true",
                        help="support voiced IPA m with eased lip closure and opening")
    parser.add_argument("--mora-nasal", action="store_true",
                        help="sing explicitly timed IPA ɴ with nasal resonance and optional sustained dynamics")
    parser.add_argument("--nasal-n", action="store_true",
                        help="support voiced IPA n with distinct nasal resonance")
    parser.add_argument("--high-mid-recovery", action="store_true",
                        help="let high /e/ and /o/ recover sooner after a loud glide")
    parser.add_argument("--held-slide-crest", action="store_true",
                        help="ease peaks above both endpoints of a wide held slide")
    parser.add_argument("--held-slide-level", action="store_true",
                        help="support level dips during wide held vowel slides")
    parser.add_argument("--held-offset-slide", action="store_true",
                        help="connect held vowels with single gate tuning offsets up to 18 semitones")
    parser.add_argument("--wide-held-slide", action="store_true",
                        help="connect unscored held vowels up to 18 semitones")
    parser.add_argument("--held-vibrato-ramp", action="store_true",
                        help="grade vibrato over the total connected vowel duration")
    parser.add_argument("--nucleus-vibrato", action="store_true",
                        help="grade vibrato by vowel duration before a note ends")
    parser.add_argument("--vibrato", action="store_true",
                        help="gradually introduce vibrato on long vowels without a pitch curve")
    parser.add_argument("--aspirate", action="store_true",
                        help="blend timed IPA h into the next vowel with --glottal")
    parser.add_argument("--bilabial", action="store_true",
                        help="add timed IPA ɸ with lip friction and breath release")
    parser.add_argument("--phrase-dynamics", action="store_true",
                        help="shape contiguous singing, held vowels and phrase endings")
    parser.add_argument("--gradual-release", action="store_true",
                        help="ease pre-rest softening and aspiration over 60 to 140 ms vowels")
    parser.add_argument("--balanced-breath", action="store_true",
                        help="soften prominent vowel endings relative to their sustained level")
    parser.add_argument("--breath-fade", action="store_true",
                        help="let voicing recede before the final breath on sustained vowels")
    parser.add_argument("--final-breath", action="store_true",
                        help="ease the last vowel of the voice into aspiration inside its gate")
    parser.add_argument("--breath-release", action="store_true",
                        help="let phrase-final vowels turn to air inside the gate before rests")
    parser.add_argument("--soft-ending", action="store_true",
                        help="soften vocal fold closure and add air on phrase-final vowels")
    parser.add_argument("--vowel-entry", action="store_true",
                        help="ease into a bare vowel at phrase start or after a rest")
    parser.add_argument("--short-vowels", action="store_true", help="scale vowel blending by available duration")
    parser.add_argument("--k-burst-balance", action="store_true",
                        help="spread an oversized velar burst into the following air")
    parser.add_argument("--t-burst-balance", action="store_true",
                        help="ease excessive initial t bursts into the following air")
    parser.add_argument("--release-bridge", action="store_true",
                        help="reduce dips between timed t or p bursts and a contiguous vowel")
    parser.add_argument("--low-air-flow", action="store_true",
                        help="balance low-register breath and periodic excitation")
    parser.add_argument("--lip-join", action="store_true",
                        help="overlap a contiguous vowel and short bilabial fricative")
    parser.add_argument("--brief-lip", action="store_true",
                        help="bring forward lip turbulence inside short bilabial fricatives")
    parser.add_argument("--brief-h", action="store_true",
                        help="shorten the airflow rise inside short IPA h events")
    parser.add_argument("--long-air-blend", action="store_true",
                        help="blend voiced pulses into long incoming aspiration at vowel onset")
    parser.add_argument("--air-onset-level", action="store_true",
                        help="ease a weak vowel onset after consonant airflow with --settle-entry")
    parser.add_argument("--air-valley", action="store_true",
                        help="ease sustained level dips 3-9 ms into an aspirated vowel")
    parser.add_argument("--air-handoff", action="store_true",
                        help="ease a brief dip as residual air gives way to voicing")
    parser.add_argument("--brief-entry", action="store_true",
                        help="adapt the attack reference to short vowels after residual air")
    parser.add_argument("--settle-entry", action="store_true",
                        help="ease early level peaks in longer vowels after aspirated consonants")
    parser.add_argument("--air-level", action="store_true",
                        help="soften the start of a vowel when residual air is shortened")
    parser.add_argument("--quick-voicing", action="store_true",
                        help="shorten residual air after unvoiced consonants on brief vowels")
    parser.add_argument("--stop-vowel-core", action="store_true",
                        help="retain the center of short vowels before voiced stops")
    parser.add_argument("--brief-nucleus", action="store_true",
                        help="retain the nucleus before a short uncurved vowel transition")
    parser.add_argument("--vowel-core", action="store_true",
                        help="retain the central resonance of a short timed vowel")
    parser.add_argument("--brief-overlap", action="store_true",
                        help="shorten vowel overlap when the gate leaves enough voiced cycles")
    parser.add_argument("--gap-nasal-onset", action="store_true",
                        help="ease a weak first 8 ms of n on a rising restart")
    parser.add_argument("--gap-nasal-rise", action="store_true",
                        help="retain ascending pitch through very short rests before n")
    parser.add_argument("--gap-nasal-glide", action="store_true",
                        help="retain wide descents through very short rests before nasal consonants")
    parser.add_argument("--gap-nasal-power", action="store_true",
                        help="retain vocal level across sub-40 ms rests before m or n")
    parser.add_argument("--upper-no", action="store_true",
                        help="ease a late nasal dip on rising high no with --linked-no and --upper-o")
    parser.add_argument("--long-falling-no", action="store_true",
                        help="spread a steep late opening within sustained descending n before o")
    parser.add_argument("--slide-mi-closure", action="store_true",
                        help="adapt connected upper mi closure to pitch movement")
    parser.add_argument("--extend-mi-closure", action="store_true",
                        help="extend upper mi closure to slower connected syllables")
    parser.add_argument("--brief-mi-closure", action="store_true",
                        help="soften the center of short connected upper m before i")
    parser.add_argument("--bend-i-body", action="store_true",
                        help="ease a level dip at a single pitch reversal on i")
    parser.add_argument("--low-i-body", action="store_true",
                        help="rebalance sustained i where the fundamental meets the first formant")
    parser.add_argument("--upper-o", action="store_true",
                        help="support brief sung o between its first two resonances with --glottal")
    parser.add_argument("--rounded-level", action="store_true",
                        help="recover weak high IPA y and u before phrase dynamics")
    parser.add_argument("--vowel-rise", action="store_true",
                        help="spread a late level rise before a connected vowel")
    parser.add_argument("--sweep-level", nargs="?", const="out", choices=("out","joined","supported","bridge","adaptive"),
                        help="ease peaks before a connected vowel change on the swept tract")
    parser.add_argument("--s-gate", action="append", metavar="EVENT=MODE",
                        help="Override a gate s by event ID with off, gate or cycle")
    parser.add_argument("--cycle-s-release", action="store_true",
                        help="Settle the release up to one note period before a gate s")
    parser.add_argument("--gate-s-release", action="store_true",
                        help="Ease voicing into a same-unit IPA s at the next note onset")
    parser.add_argument("--local-late-core", action="store_true",
                        help="Keep the short late vowel correction out of level detectors")
    parser.add_argument("--late-linked-core", action="store_true",
                        help="Allow linked vowel support after a note-internal onset")
    parser.add_argument("--linked-vowel-core", action="store_true",
                        help="Support short distinct IPA vowels in a single unit with joined pitch bends")
    parser.add_argument("--keep-vowel-attack", action="store_true",
                        help="retain the first 6 ms before blending a curved vowel nucleus")
    parser.add_argument("--curved-vowel-core", action="store_true",
                        help="preserve the nucleus of a short tuned vowel before a different one")
    parser.add_argument("--short-guard-ramp", action="store_true",
                        help="Fade guarded corrections in over 10 ms of spare vowel duration")
    parser.add_argument("--guard-vowel-level", action="store_true",
                        help="Check preceding dynamics and keep the final 10 ms unchanged")
    parser.add_argument("--spread-vowel-level", action="store_true",
                        help="Ease steep changes across pitch-matched linear vowel bends")
    parser.add_argument("--curved-vowel-level", action="store_true",
                        help="extend --tuned-vowel-level to onset-anchored linear pitch bends")
    parser.add_argument("--tuned-vowel-level", action="store_true",
                        help="ease short overlap peaks on different vowels with gate tuning points")
    parser.add_argument("--vowel-level", action="store_true",
                        help="tame excess level within an uncurved vowel overlap")
    parser.add_argument("--vowel-blend", action="store_true", help="crossfade neighboring vowel resonances")
    parser.add_argument("--slide-landing", action="store_true",
                        help="ease excess vowel level after wide marked slides")
    parser.add_argument("--wide-reentry-slide", action="store_true",
                        help="lengthen marked slides from 48 to 96 ms as intervals widen")
    parser.add_argument("--reentry-slide", action="store_true", help="glide through marked repeated vowels")
    parser.add_argument("--deep-carry", action="store_true",
                        help="extend upper vowel support across deep resonance dips")
    parser.add_argument("--upper-carry", action="store_true",
                        help="support rising close vowels without retuning their resonances")
    parser.add_argument("--low-carry", action="store_true", help="ease low-register dips across marked long vowels")
    parser.add_argument("--carry-balance", action="store_true",
                        help="smooth short level excursions within a detailed vowel carry")
    parser.add_argument("--carry-arrival", action="store_true",
                        help="join marked vowels to an explicit linear pitch at the next gate")
    parser.add_argument("--high-vowel-level", action="store_true",
                        help="balance high marked ɯ and u glides and extend F1 tracking")
    parser.add_argument("--rising-carry", action="store_true",
                        help="lengthen marked vowel rises above eight semitones")
    parser.add_argument("--falling-carry", action="store_true",
                        help="lengthen wide descents on marked upper-register vowels")
    parser.add_argument("--carry-focus", action="store_true",
                        help="ease added high harmonics when H2 crosses the second resonance")
    parser.add_argument("--carry-detail", action="store_true",
                        help="retain upper resonances as F1 rises during a marked carry")
    parser.add_argument("--carry-resonance", action="store_true",
                        help="raise the first resonance on high marked vowel carries")
    parser.add_argument("--carry-vowel", action="append", nargs=2, default=[], metavar=("LEFT", "RIGHT"),
                        help="connect a timed vowel across two specified lyric units by event ID")
    parser.add_argument("--even-hold-attack", action="store_true",
                        help="keep a moderate pulse depth across changing short note lengths")
    parser.add_argument("--short-hold-attack", action="store_true",
                        help="scale a marked hold pulse down between 100 and 50 ms")
    parser.add_argument("--hold-attack", action="append", default=[], metavar="EVENT_ID",
                        help="lightly rearticulate an incoming same-pitch vowel within a held lyric")
    parser.add_argument("--reattack-core", action="store_true",
                        help="reserve the middle third of a vowel between two marked slides")
    parser.add_argument("--brief-reattack", action="store_true",
                        help="fit a marked close-vowel attack to gates of at least 50 ms")
    parser.add_argument("--close-reattack", action="store_true",
                        help="retain marked rearticulation across distinct close vowels")
    parser.add_argument("--reattack-support", action="store_true",
                        help="retain close-vowel resonance under a pitch-matched marked reattack")
    parser.add_argument("--cycle-release", nargs="?", const="low", choices=("low","balanced","vowel"),
                        help="extend final decay in low or middle registers, optionally balance vowel levels")
    parser.add_argument("--quick-recovery", action="store_true",
                        help="ease early level peaks after short marked vowels")
    parser.add_argument("--quick-level", action="store_true",
                        help="ease deep level dips across short marked light reattacks")
    parser.add_argument("--quick-light", action="store_true",
                        help="allow selected light close-vowel boundaries down to 40 ms")
    parser.add_argument("--brief-light", action="store_true",
                        help="ease selected light reattacks on close vowels shorter than 100 ms")
    parser.add_argument("--light-reattack", action="append", default=[], metavar="EVENT_ID",
                        help="use a shallower dip at a selected --reattack event")
    parser.add_argument("--reattack", action="append", default=[], metavar="EVENT_ID",
                        help="mark an incoming repeated vowel on a separate lyric and note")
    parser.add_argument("--syllable-slide", action="store_true",
                        help="ease pitch between distinct adjacent uncurved vowels or sung nasals")
    parser.add_argument("--vowel-portamento", action="store_true",
                        help="allow up to 20 ms of approach on short adjacent uncurved vowels")
    parser.add_argument("--portamento-balance", action="store_true",
                        help="balance the receiving vowel against the preceding slide")
    parser.add_argument("--vowel-arrival", action="store_true",
                        help="approach the explicit first point of a linear pitch curve on the next vowel")
    parser.add_argument("--curved-oi-level", action="store_true",
                        help="carry measured level support across a short curved o into same-note-height i")
    parser.add_argument("--nasal-curve", action="store_true", help="join authored pitches through pre-note m or n")
    parser.add_argument("--final-rest-pitch", action="store_true",
                        help="Allow final vowel resizing with note-local cents curves")
    parser.add_argument("--final-rest-resize", action="store_true",
                        help="Allow checkpoint reuse for a resized final isolated vowel")
    parser.add_argument("--rest-boundary-resume", action="store_true",
                        help="also rerender the release before a resized internal rest")
    parser.add_argument("--shared-boundary-resume", action="store_true",
                        help="allow checkpoint reuse before retimed contiguous phoneme pairs")
    parser.add_argument("--nasal-gate-line", action="store_true",
                        help="start a crossing nasal glide at the outgoing two-point gate ramp")
    parser.add_argument("--cross-note-bend", action="store_true",
                        help="reach the receiving pitch curve at the gate inside an IPA nasal")
    parser.add_argument("--cross-note-nasal", action="store_true",
                        help="glide across a note boundary inside an uncurved IPA m or n")
    parser.add_argument("--nasal-slide", action="store_true",
                        help="move from the preceding pitch to the next note during IPA m or n")
    parser.add_argument("--mora-stop", action="store_true",
                        help="connect a sung nasal to a voiced stop before the next note")
    parser.add_argument("--mora-release", action="store_true",
                        help="balance shared energy as a sung nasal opens into a vowel")
    parser.add_argument("--nasal-n-support", action="store_true", help="support high sung n with a pitch-dependent low resonance")
    parser.add_argument("--falling-n", action="store_true",
                        help="retain the low resonance of n during upper-register descents")
    parser.add_argument("--nasal-register", action="store_true",
                        help="adjust m near A4, descending high m with nasal curves and supported high n")
    parser.add_argument("--nasal-support", action="store_true", help="support high sung m with a pitch-dependent low resonance")
    parser.add_argument("--low-ni-opening", action="store_true",
                        help="give low pre-note n to i releases more source periods")
    parser.add_argument("--ni-opening", action="store_true",
                        help="open a supported pre-note IPA n gradually into i")
    parser.add_argument("--mi-opening", action="store_true",
                        help="open a supported pre-note IPA m gradually into i")
    parser.add_argument("--mid-front-opening", action="store_true",
                        help="open pre-note IPA m/n gradually into e")
    parser.add_argument("--oral-opening", action="store_true",
                        help="open pre-note IPA m/n gradually into a/o")
    parser.add_argument("--nasal-balance", action="store_true", help="balance shared energy as m or n opens into a vowel")
    parser.add_argument("--nasal-blend", action="store_true",
                        help="crossfade fixed nasal and vowel resonances on release")
    parser.add_argument("--nasal-closure", action="store_true",
                        help="crossfade into fixed nasal resonances before m, n or ɴ")
    parser.add_argument("--velar-k", action="store_true",
                        help="add timed IPA k with closure, burst and vowel-conditioned release")
    parser.add_argument("--palatal-k", action="store_true",
                        help="support explicit IPA kʲ with a fronted release")
    parser.add_argument("--glide-balance", action="store_true", help="balance j and w openings into vowels")
    parser.add_argument("--glide-j", action="store_true", help="render timed IPA j toward an adjacent vowel")
    parser.add_argument("--glide-w", action="store_true", help="render timed IPA w toward an adjacent vowel")
    parser.add_argument("--bilabial-p", action="store_true", help="render timed IPA p with lip closure")
    parser.add_argument("--periodic-i", action="store_true",
                        help="support weak periodic short i above A4 before voiceless consonants")
    parser.add_argument("--brief-b-support", action="store_true",
                        help="lift weak short i after b before voiceless consonants")
    parser.add_argument("--b-opening", action="store_true", help="ease excess early vowel energy after voiced b")
    parser.add_argument("--bilabial-b", action="store_true", help="voice timed IPA b through lip closure")
    parser.add_argument("--velar-g", action="store_true", help="voice timed IPA ɡ through velar closure")
    parser.add_argument("--alveolar-d", action="store_true", help="voice timed IPA d through tongue closure")
    parser.add_argument("--alveolar-t", action="store_true",
                        help="add timed IPA t with a short high-frequency release")
    parser.add_argument("--affricate-ts", action="store_true",
                        help="render a single timed IPA t͡s with closure and sustained friction")
    parser.add_argument("--affricate-tch", action="store_true",
                        help="render a single timed IPA t͡ɕ with palatal release")
    parser.add_argument("--linked-palatal", action="store_true",
                        help="start palatal friction sooner after a resonating vowel")
    parser.add_argument("--palatal-i-level", action="store_true",
                        help="ease an early /i/ peak after a palatal air release")
    parser.add_argument("--palatal-rise", action="store_true",
                        help="ease excess attack as a palatal onset opens into ɯ or u")
    parser.add_argument("--palatal-flow", action="store_true",
                        help="balance aspiration and voicing during a palatal opening")
    parser.add_argument("--palatal-opening", action="store_true",
                        help="shorten the palatal glide and keep ç fronted until voicing")
    parser.add_argument("--palatal-h", action="store_true", help="render explicitly timed IPA ç")
    parser.add_argument("--fricative-sh", action="store_true",
                        help="render timed IPA ɕ with continuous palatal friction")
    parser.add_argument("--fricative-z", action="store_true",
                        help="render timed IPA z with voiced alveolar friction")
    tap_mode = parser.add_mutually_exclusive_group()
    parser.add_argument("--tap-ending", action="store_true",
                        help="start the final tap decrescendo on its vowel")
    parser.add_argument("--brief-tap-bridge", action="store_true",
                        help="control pre-contact peaks on short voiced taps")
    parser.add_argument("--tap-bridge", action="store_true",
                        help="compare a voiced tap with the preceding vowel across a checkpoint")
    parser.add_argument("--tap-approach", action="store_true",
                        help="limit a short vowel resonance peak before tongue contact")
    parser.add_argument("--tap-entry", action="store_true",
                        help="balance isolated tap lead-ins and releases against the incoming vowel")
    parser.add_argument("--tap-release", action="store_true",
                        help="ease out of a voiced tap into the adjacent vowel")
    parser.add_argument("--tap-fall-decay", action="store_true",
                        help="release gain early when a descending tap onset fades rapidly")
    parser.add_argument("--tap-fall", action="store_true",
                        help="balance a sustained vowel after a descending tap slide")
    parser.add_argument("--wide-tap-slide", action="store_true",
                        help="allow voiced tap slides through 1800 cents including bends")
    parser.add_argument("--full-tap-slide", action="store_true",
                        help="retain both pitch endpoints on short pre-note IPA taps")
    parser.add_argument("--tap-curve", action="store_true", help="join authored pitches through a pre-note tap")
    tap_mode.add_argument("--tap-smooth", action="store_true", help="scale tap resonance and glide by duration")
    tap_mode.add_argument("--tap-carry", action="store_true", help="keep the preceding vowel into long taps")
    parser.add_argument("--trill-curve", action="store_true", help="join authored pitch offsets through a pre-note trill")
    parser.add_argument("--trill-contrast", action="store_true", help="limit excess energy at short trill closures")
    parser.add_argument("--trill-r", action="store_true", help="voice IPA r with at least two contacts (48 ms minimum)")
    parser.add_argument("--tap-r", action="store_true", help="voice a timed IPA alveolar tap ɾ")
    parser.add_argument("--syllable-balance", action="store_true",
                        help="adjust a fresh h, ç or ɸ against its own vowel with --jet-balance")
    parser.add_argument("--jet-balance", action="store_true",
                        help="limit noise level variation on fresh h, ç and ɸ attacks")
    parser.add_argument("--phrase-air", action="store_true",
                        help="vary h, ç and ɸ turbulence by voice and time, easing short-rest attacks")
    parser.add_argument("--breath-variation", action="store_true", help="vary vowel aspiration by voice and event")
    parser.add_argument("--friction-clock", action="store_true", help="anchor fricative, affricate and stop noise to voice and frame")
    parser.add_argument("--voiced-smooth", action="store_true", help="scale nasal and z slides by duration")
    parser.add_argument("--z-anticipation", action="store_true",
                        help="begin short z pitch transitions in the preceding uncurved vowel")
    parser.add_argument("--z-curve", action="store_true",
                        help="connect a leading voiced z to authored pitch bends within an octave")
    parser.add_argument("--z-entry", action="store_true",
                        help="connect vowel and voiced z attenuation on long descending approaches")
    parser.add_argument("--z-opening", action="store_true",
                        help="ease the return of voicing on a descending pre-note z into i")
    parser.add_argument("--z-balance", action="store_true",
                        help="balance z friction against the voiced component with --fricative-z")
    parser.add_argument("--wide-z-slide", action="store_true",
                        help="extend plain descending z approaches through 18 semitones")
    parser.add_argument("--z-slide", action="store_true",
                        help="connect uncurved pitches across a leading voiced z")
    parser.add_argument("--z-blend", action="store_true",
                        help="smooth voiced level through vowel and z transitions")
    parser.add_argument("--vibrato-onset-ms", type=int, metavar="MS",
                        help="start the automatic pitch vibrato ramp 100 to 360 ms into an uncurved vowel")
    parser.add_argument("--vibrato-depth", type=float, metavar="PERCENT",
                        help="scale automatic pitch vibrato from 0 to 100 percent (default 100)")
    parser.add_argument("--vibrato-phase", type=float, metavar="DEGREES",
                        help="offset this voice's automatic pitch vibrato by -180 to 180 degrees")
    parser.add_argument("--phrase-vibrato-onset-ms", nargs=2, action="append", default=[],
                        metavar=("PHRASE_ID", "MS"), help="start automatic vibrato after 100 to 360 ms in this phrase")
    parser.add_argument("--phrase-vibrato-rate", nargs=2, action="append", default=[],
                        metavar=("PHRASE_ID", "HZ"), help="override automatic rate for one lyric phrase (4 to 7 Hz)")
    parser.add_argument("--phrase-vibrato-depth", nargs=2, action="append", default=[],
                        metavar=("PHRASE_ID", "PERCENT"),
                        help="override automatic vibrato depth for a lyric phrase (0 to 100 percent)")
    parser.add_argument("--phrase-vibrato-phase", nargs=2, action="append", default=[],
                        metavar=("PHRASE_ID", "DEGREES"), help="set independent automatic vibrato phases by lyric phrase")
    parser.add_argument("--vibrato-rate", type=float, metavar="HZ",
                        help="nominal automatic vibrato rate for this voice, 4 to 7 Hz")
    parser.add_argument("--timed-vibrato", action="store_true",
                        help="vary vibrato entrance with sustained vowel duration in --phrase-v5 or v6")
    parser.add_argument("--evolving-vibrato", action="store_true",
                        help="vary vibrato depth and rate over a held vowel")
    parser.add_argument("--vibrato-level", action="store_true",
                        help="reduce excess amplitude modulation on sustained vibrato")
    parser.add_argument("--curve-join", action="store_true",
                        help="carry --close-join resonance at matching bend and note pitches")
    parser.add_argument("--close-join", action="store_true",
                        help="carry --close-support through held vowels and equal-pitch close vowel changes")
    parser.add_argument("--short-close-support", action="store_true",
                        help="scale high close-vowel support to short sung vowel runs")
    parser.add_argument("--fricative-level", action="store_true",
                        help="reduce high i attack level changes caused by the length of s or ɕ")
    parser.add_argument("--ei-bridge", action="store_true",
                        help="support deep e/i transitions with --phrase-v6 and --upper-i")
    parser.add_argument("--upper-i", action="store_true",
                        help="extend --front-i resonance timing into the upper register")
    parser.add_argument("--brief-i-resonance",action="store_true",
                        help="match short /i/ low-resonance timing with --i-resonance and --short-close-support")
    parser.add_argument("--i-resonance",action="store_true",
                        help="advance high /i/ F0 away from F2 harmonics with --front-i, without --upper-i")
    parser.add_argument("--front-i", action="store_true",
                        help="bring high short i resonance forward with --close-support")
    parser.add_argument("--close-support", action="store_true",
                        help="reinforce high notes on close vowels with a pitch-following resonance")
    parser.add_argument("--high-vowels", action="store_true",
                        help="support the fundamental above the first vowel resonance")
    parser.add_argument("--high-join", action="store_true",
                        help="carry high vowel resonance across uncurved notes in one lyric unit")
    parser.add_argument("--vibrato-join", action="store_true",
                        help="continue vibrato across uncurved held notes of one lyric unit")
    parser.add_argument("--phrase-join", action="store_true",
                        help="shape a held vowel as one swell across connected notes")
    parser.add_argument("--bent-nasal-body", action="store_true",
                        help="support short m/n across note onset before a linearly tuned vowel")
    parser.add_argument("--delayed-nasal-release", action="store_true",
                        help="limit strong nasal releases into a delayed IPA a")
    parser.add_argument("--delayed-vowel-balance", action="store_true",
                        help="limit strong attacks on sustained vowels starting inside a note")
    parser.add_argument("--gap-tail-shape", action="store_true",
                        help="smooth high-register decay inside the last 10 ms of a short-gap vowel")
    parser.add_argument("--gap-vowel-balance", action="store_true",
                        help="limit vowel level variation at short rests before a pickup or vowel")
    parser.add_argument("--brief-gap-release", action="store_true",
                        help="retain voicing before short in-phrase rests leading to a vowel, m, n or s")
    parser.add_argument("--rest-edge", action="store_true",
                        help="taper residual vowel energy in the last 3 ms before silence")
    parser.add_argument("--short-rest", action="store_true",
                        help="scale the phrase release before gaps shorter than 250 ms")
    parser.add_argument("--ni-range", action="store_true",
                        help="follow the singer's second formant above the high ni support ceiling")
    parser.add_argument("--ni-balance", action="store_true",
                        help="balance strong third harmonics near the singer's second resonance in ni")
    parser.add_argument("--ni-bridge", action="store_true",
                        help="start upper i support during a high pre-note n")
    parser.add_argument("--n-fundamental", action="store_true",
                        help="support masked fundamentals inside high pre-note n closures")
    parser.add_argument("--wide-m", action="store_true",
                        help="damp high pre-note m descents beyond an octave into open vowels")
    parser.add_argument("--descending-no", action="store_true",
                        help="damp low resonances on steep descending pre-note n into o")
    parser.add_argument("--wide-n-descent", action="store_true",
                        help="follow high F0 into n on wide descending intervals")
    parser.add_argument("--nu-release", action="store_true",
                        help="ease steep n openings into u and ɯ")
    parser.add_argument("--mu-release", action="store_true",
                        help="ease steep m openings into u and ɯ")
    parser.add_argument("--mu-pole", action="store_true",
                        help="support a weak m resonance before linked u or ɯ")
    parser.add_argument("--m-closure", action="store_true",
                        help="support weak nasal resonance inside pre-note m closures")
    parser.add_argument("--mi-recovery", action="store_true",
                        help="ease steep /mi/ attacks after a short rest using measured nasal levels")
    parser.add_argument("--me-recovery", action="store_true",
                        help="reduce a second level dip before /e/ after a short rest")
    parser.add_argument("--rest-nasal-slide", action="store_true",
                        help="ease a short same-phrase rest into a pre-note m or n")
    parser.add_argument("--phrase-level", action="store_true",
                        help="moderate strong and weak vowel bodies inside a phrase")
    parser.add_argument("--linked-i", action="store_true",
                        help="support a weak rising /i/ immediately after /ɯ/")
    parser.add_argument("--turn-balance", action="store_true",
                        help="compensate the F0 gain change during linked /ɯ/ pitch turns")
    parser.add_argument("--vowel-turn", action="store_true",
                        help="follow a fast rising bend into a turn on linked /nɯ/")
    parser.add_argument("--back-crossing", action="store_true",
                        help="damp the high n resonance during a falling harmonic crossing before ɯ")
    parser.add_argument("--unrounded-join", action="store_true",
                        help="retain the fundamental across a linked n to ɯ")
    parser.add_argument("--nu-onset", action="store_true",
                        help="advance the upper /u/ fundamental after a linked /n/")
    parser.add_argument("--nasal-core", action="store_true",
                        help="bring in high ɯ/u fundamentals earlier after m")
    parser.add_argument("--close-tail", action="store_true",
                        help="coordinate high final i/u/ɯ resonance and breath decay")
    parser.add_argument("--smooth-cadence", action="store_true",
                        help="graduate vibrato depth and relax the pitch of the last separate vowel")
    parser.add_argument("--rest-close-tail", action="store_true",
                        help="retain high close vowel resonance during a pre-rest breath")
    parser.add_argument("--medium-breath-tail", action="store_true",
                        help="retain air during medium vowel releases before rests")
    parser.add_argument("--upper-rest-e", action="store_true",
                        help="support a quiet high /e/ after a breath")
    parser.add_argument("--short-tap-opening", action="store_true",
                        help="exclude the final fade from short post-tap vowel measurements")
    parser.add_argument("--tap-opening", action="store_true",
                        help="ease a strong vowel opening across a connected IPA tap")
    parser.add_argument("--upper-mi-body", action="store_true",
                        help="support weak high /m/ before /i/ after a rest")
    parser.add_argument("--smooth-pickup-mi", action="store_true",
                        help="fade in rested /mi/ support across 75 to 100 ms of silence")
    parser.add_argument("--pickup-mi", action="store_true",
                        help="ease steep /mi/ attacks at song start or after a full rest")
    parser.add_argument("--settled-release", action="store_true",
                        help="restore breath tails once a linear bend has returned to zero cents")
    parser.add_argument("--early-breath-tail", action="store_true",
                        help="allow breath tails on vowels released before note end ahead of a rest")
    parser.add_argument("--breath-tail", action="store_true",
                        help="ease sustained vowels into breath before a rest")
    parser.add_argument("--clear-rest-e", action="store_true",
                        help="retain upper harmonics on sustained /e/ before rests")
    parser.add_argument("--falling-no", action="store_true",
                        help="ease steep level changes within short descending n before o")
    parser.add_argument("--low-no-balance", action="store_true",
                        help="redistribute late low-register nasal energy with --linked-no")
    parser.add_argument("--linked-no", action="store_true",
                        help="ease a steep rise from a short pre-note n into o")
    parser.add_argument("--ma-contrast", action="store_true",
                        help="ease a flat pre-note m into a within the same syllable")
    parser.add_argument("--na-attack", action="store_true",
                        help="soften the nasal body of /na/ at a fresh phrase entry")
    parser.add_argument("--nasal-reentry", action="store_true",
                        help="soften the early m/n rise after a short rest")
    parser.add_argument("--rest-entry-level", action="store_true",
                        help="ease early voiced peaks on aspirated vowel entries")
    parser.add_argument("--open-mid-balance", action="store_true",
                        help="use the singer's native /ɛ/ resonances for mid-vowel balance")
    parser.add_argument("--open-relative", action="store_true",
                        help="anchor curved open vowel balance to the initial attenuation")
    parser.add_argument("--open-vowel-balance", action="store_true",
                        help="use the singer's /ɑ/ and /a/ resonances for mid-vowel balance")
    parser.add_argument("--mid-vowel-step", action="store_true",
                        help="ease sudden level changes at stepped /e/ and /o/ pitch points")
    parser.add_argument("--mid-vowel-curve", action="store_true",
                        help="track explicit pitch curves in sustained /e/ and /o/ balance")
    parser.add_argument("--mid-vowel-balance", action="store_true",
                        help="balance sustained high /e/ and /o/ against the singer's harmonic response")
    parser.add_argument("--high-rest-n", action="store_true",
                        help="support high pre-note /n/ after a rest before /e/ or /o/")
    parser.add_argument("--rest-n-opening", action="store_true",
                        help="open pre-note /n/ gradually into /e/ and /o/ after silence")
    parser.add_argument("--rest-m-opening", action="store_true",
                        help="open pre-note /m/ gradually on a fresh vowel attack")
    parser.add_argument("--rest-air-span", action="store_true",
                        help="grade vowel breath through 250 ms of preceding silence")
    parser.add_argument("--rest-entry", action="store_true",
                        help="blend direct and aspirated vowel attacks across 20–100 ms rests")
    parser.add_argument("--long-breath", action="store_true",
                        help="ease breath level through eight seconds with --rest-dynamics")
    parser.add_argument("--rest-dynamics", action="store_true",
                        help="carry phrase dynamics across short rests in the same lyric phrase")
    parser.add_argument("--ma-release", action="store_true",
                        help="spread steep level rises within the final 44 ms of m before a")
    parser.add_argument("--nasal-body", action="store_true",
                        help="support the low resonance through mid-register n pitch transitions")
    bundles = parser.add_mutually_exclusive_group()
    parser.add_argument("--mi-arrival", action="store_true",
                        help="ease excess level at the lip opening from m to i")
    parser.add_argument("--ma-arrival", action="store_true",
                        help="ease excess level at the lip opening from m to a")
    parser.add_argument("--no-arrival", action="store_true",
                        help="ease excess level at the voiced transition from n to o")
    parser.add_argument("--open-release", action="store_true",
                        help="soften voiced closure and tame late crests on descending o to a")
    parser.add_argument("--voiced-rise", action="store_true",
                        help="ease abrupt voicing after short aspiration with --phrase-v5")
    parser.add_argument("--stop-closure", action="store_true",
                        help="ease vowel cutoffs before pre-note p/t/k with --phrase-v5")
    parser.add_argument("--open-bridge", action="store_true",
                        help="carry gentle level support through a deep o to a dip")
    parser.add_argument("--nasal-slope", action="store_true",
                        help="spread the pitch change across wide m/n approaches")
    crossing_modes = parser.add_mutually_exclusive_group()
    crossing_modes.add_argument("--nasal-crossing", action="store_true",
                        help="reduce low resonance lag on descending n across 300 Hz")
    crossing_modes.add_argument("--nasal-crossing-v2", action="store_true",
                        help="ease descending nasal damping over time instead of pitch")
    crossing_modes.add_argument("--nasal-crossing-v3", action="store_true",
                        help="delay damping on long high descents and broaden it near the low pole")
    parser.add_argument("--pickup-slide", action="store_true",
                        help="let a short rest retain a gentle pitch approach on a cross-phrase nasal")
    parser.add_argument("--close-phrases", action="store_true",
                        help="scale the release of a sustained vowel to short written rests")
    bundles.add_argument("--phrase-v8", action="store_true",
                         help="combine phrase-v7 with short vowel, level and voiced z transitions")
    bundles.add_argument("--phrase-v7", action="store_true",
                         help="combine phrase-v6 with timed vibrato, breath and nasal transitions")
    bundles.add_argument("--phrase-v6", action="store_true",
                         help="combine phrase-v5 with nasal, open vowel and stop transitions")
    bundles.add_argument("--phrase-v5", action="store_true",
                         help="combine phrase-v4 articulation with graded vibrato and sustained vowel dynamics")
    bundles.add_argument("--phrase-v4", action="store_true",
                         help="combine phrase-v3 with vowel arrivals, curved o/i support and descending n")
    bundles.add_argument("--phrase-v3", action="store_true",
                         help="combine phrase-v2 with connected vowel pitch slides, blending and level control")
    bundles.add_argument("--phrase-v2", action="store_true",
                         help="combine phrase-v1 with short nasal glides, ma/no dynamics, j and tap r")
    bundles.add_argument("--phrase-v1", action="store_true",
                        help="enable the version 1 phrase, nasal, sibilant and vibrato controls together")
    parser.add_argument("--latency-frames", type=int, default=0,
                        help="simulate a silent transport prefix at 48 kHz (0 to 96000)")
    parser.add_argument("--tail-frames", type=int, default=480,
                        help="render 240 to 1440 frames of filter release at 48 kHz")
    args = parser.parse_args()
    if not 0 <= args.latency_frames <= 96000 or not 240 <= args.tail_frames <= 1440:
        parser.error("invalid latency or tail frame count")
    if args.phrase_v8:
        parser.parse_args("""
            --phrase-v7 --short-vowels --brief-overlap --vowel-core --brief-nucleus
            --vowel-rise --vowel-portamento --portamento-balance --fricative-z
            --z-blend --z-slide --z-entry --z-opening --z-curve --z-anticipation
        """.split(), namespace=args)
    if args.phrase_v7:
        parser.parse_args("""
            --phrase-v6 --timed-vibrato --final-breath --breath-fade --balanced-breath
            --m-closure --n-fundamental --close-support --close-join --ni-bridge
            --ni-balance --ni-range --wide-m --descending-no
        """.split(), namespace=args)
    if args.phrase_v6:
        if args.nasal_crossing or args.nasal_crossing_v2:
            parser.error("--phrase-v6 uses --nasal-crossing-v3")
        parser.parse_args("""
            --phrase-v5 --close-phrases --pickup-slide --mi-arrival --ma-arrival --no-arrival
            --nasal-slope --nasal-crossing-v3 --open-release --open-bridge --stop-closure --voiced-rise
            --alveolar-t --bilabial-p --velar-k
        """.split(), namespace=args)
    if args.mi_arrival and not args.phrase_v5:
        parser.error("--mi-arrival requires --phrase-v5")
    if args.ma_arrival and not args.phrase_v5:
        parser.error("--ma-arrival requires --phrase-v5")
    if args.no_arrival and not (args.phrase_v5 or args.long_falling_no):
        parser.error("--no-arrival requires --phrase-v5 or --long-falling-no")
    if args.open_release and not args.phrase_v5:
        parser.error("--open-release requires --phrase-v5")
    if args.voiced_rise and not args.phrase_v5:
        parser.error("--voiced-rise requires --phrase-v5")
    if args.stop_closure and not args.phrase_v5:
        parser.error("--stop-closure requires --phrase-v5")
    if args.open_bridge and not args.open_release:
        parser.error("--open-bridge requires --open-release")
    if args.nasal_slope and not args.phrase_v5:
        parser.error("--nasal-slope requires --phrase-v5")
    if args.nasal_crossing and not args.nasal_slope:
        parser.error("--nasal-crossing requires --nasal-slope")
    if args.nasal_crossing_v2 and not args.nasal_slope:
        parser.error("--nasal-crossing-v2 requires --nasal-slope")
    if args.nasal_crossing_v3 and not args.nasal_slope:
        parser.error("--nasal-crossing-v3 requires --nasal-slope")
    if args.pickup_slide and not args.close_phrases:
        parser.error("--pickup-slide requires --close-phrases")
    if args.close_phrases and not args.phrase_v5:
        parser.error("--close-phrases requires --phrase-v5")
    if args.phrase_v5:
        parser.parse_args("""
            --phrase-v4 --nasal-body --ma-release --s-attack-balance --bent-s-attack
            --clarify-e --ei-level --tap-arrival --tap-approach --evolving-vibrato --smooth-cadence
        """.split(), namespace=args)
    if args.nasal_body and not args.phrase_v4:
        parser.error("--nasal-body requires --phrase-v4")
    if args.phrase_v4:
        parser.parse_args("--phrase-v3 --vowel-arrival --curved-oi-level --falling-n".split(), namespace=args)
    if args.phrase_v1 or args.phrase_v2 or args.phrase_v3:
        # Expand through the same parser and validation as individual flags.
        # Preserve explicit singer selection, phase and other independent controls.
        parser.parse_args("""
            --glottal --legato --phrase-dynamics --vowel-entry
            --nasal-m --nasal-n --nasal-blend --nasal-balance --nasal-closure
            --nasal-support --nasal-register --nasal-n-support --nasal-slide
            --voiced-smooth --oral-opening --mi-opening --ni-opening --low-ni-opening
            --soft-s --soft-onset --sibilant --s-release --mid-front-opening
            --s-onset-level --friction-clock --s-flow --short-rest --rest-entry
            --rest-dynamics --soft-ending --breath-release --gradual-release
            --nasal-reentry --brief-gap-release --long-breath --vibrato --vibrato-level
            --na-attack --rest-nasal-slide --me-recovery --mi-recovery --s-sustain
        """.split(), namespace=args)
    if args.phrase_v2 or args.phrase_v3:
        parser.parse_args("""
            --nasal-curve --ma-contrast --linked-no --glide-j --glide-balance
            --tap-r --tap-smooth
        """.split(), namespace=args)
    if args.phrase_v3:
        parser.parse_args("--syllable-slide --vowel-blend --vowel-level".split(), namespace=args)
    if args.long_breath and not args.rest_dynamics:
        parser.error("--long-breath requires --rest-dynamics")
    if args.gap_nasal_onset and not args.gap_nasal_rise:
        parser.error("--gap-nasal-onset requires --gap-nasal-rise")
    if args.gap_nasal_rise and not (args.gap_nasal_power and args.rest_nasal_slide and args.nasal_n):
        parser.error("--gap-nasal-rise requires --gap-nasal-power, --rest-nasal-slide and --nasal-n")
    if args.gap_nasal_glide and not (args.gap_nasal_power and args.rest_nasal_slide):
        parser.error("--gap-nasal-glide requires --gap-nasal-power and --rest-nasal-slide")
    if args.gap_nasal_power and not (args.glottal and args.rest_dynamics and (args.nasal_m or args.nasal_n)):
        parser.error("--gap-nasal-power requires --glottal, --rest-dynamics and --nasal-m or --nasal-n")
    if args.rest_dynamics and not args.phrase_dynamics:
        parser.error("--rest-dynamics requires --phrase-dynamics")
    if args.ni_range and not args.ni_balance:
        parser.error("--ni-range requires --ni-balance")
    if args.ni_balance and not args.ni_bridge:
        parser.error("--ni-balance requires --ni-bridge")
    if args.ni_bridge and not (args.n_fundamental and args.close_join):
        parser.error("--ni-bridge requires --n-fundamental and --close-join")
    if args.n_fundamental and not (args.nasal_n_support and args.nasal_blend):
        parser.error("--n-fundamental requires --nasal-n-support and --nasal-blend")
    if args.wide_m and not (args.phrase_v6 and args.nasal_m and args.nasal_blend):
        parser.error("--wide-m requires --phrase-v6")
    if args.descending_no and not (args.phrase_v6 and args.nasal_blend):
        parser.error("--descending-no requires --phrase-v6")
    if args.wide_n_descent and not (args.nasal_register and args.nasal_n_support and args.nasal_slide):
        parser.error("--wide-n-descent requires --nasal-register, --nasal-n-support and --nasal-slide")
    if args.nu_release and not args.nasal_n_support:
        parser.error("--nu-release requires --nasal-n-support")
    if args.mu_release and not args.mu_pole:
        parser.error("--mu-release requires --mu-pole")
    if args.mu_pole and not args.m_closure:
        parser.error("--mu-pole requires --m-closure")
    if args.m_closure and not (args.nasal_m and args.nasal_blend):
        parser.error("--m-closure requires --nasal-m and --nasal-blend")
    if args.mi_recovery and not (args.nasal_m and args.nasal_reentry and args.mi_opening):
        parser.error("--mi-recovery requires --nasal-m, --nasal-reentry and --mi-opening")
    if args.me_recovery and not (args.nasal_m and args.nasal_reentry and args.mid_front_opening):
        parser.error("--me-recovery requires --nasal-m, --nasal-reentry and --mid-front-opening")
    if args.rest_nasal_slide and not (args.nasal_slide and args.rest_dynamics):
        parser.error("--rest-nasal-slide requires --nasal-slide and --rest-dynamics")
    if args.phrase_level and not args.phrase_dynamics:
        parser.error("--phrase-level requires --phrase-dynamics")
    if args.linked_i and not (args.unrounded_join and args.front_i):
        parser.error("--linked-i requires --unrounded-join and --front-i")
    if args.turn_balance and not args.vowel_turn:
        parser.error("--turn-balance requires --vowel-turn")
    if args.vowel_turn and not args.unrounded_join:
        parser.error("--vowel-turn requires --unrounded-join")
    if args.back_crossing and not (args.unrounded_join and args.wide_n_descent and args.nasal_curve):
        parser.error("--back-crossing requires --unrounded-join, --wide-n-descent and --nasal-curve")
    if args.unrounded_join and not args.nu_onset:
        parser.error("--unrounded-join requires --nu-onset")
    if args.nu_onset and not (args.nasal_core and args.nasal_n_support):
        parser.error("--nu-onset requires --nasal-core and --nasal-n-support")
    if args.nasal_core and not (args.close_support and args.nasal_m and args.nasal_blend):
        parser.error("--nasal-core requires --close-support, --nasal-m and --nasal-blend")
    if args.close_tail and not (args.close_support and args.final_breath):
        parser.error("--close-tail requires --close-support and --final-breath")
    if args.smooth_cadence and args.vibrato_join:
        parser.error("--smooth-cadence is for separate vowels and cannot use --vibrato-join")
    if args.smooth_cadence and not (args.vibrato and args.phrase_dynamics):
        parser.error("--smooth-cadence requires --vibrato and --phrase-dynamics")
    if args.rest_close_tail and not (args.medium_breath_tail and args.close_support):
        parser.error("--rest-close-tail requires --medium-breath-tail and --close-support")
    if args.medium_breath_tail and not args.breath_tail:
        parser.error("--medium-breath-tail requires --breath-tail")
    if args.short_tap_opening and not args.tap_opening:
        parser.error("--short-tap-opening requires --tap-opening")
    if args.upper_rest_e and not args.rest_entry:
        parser.error("--upper-rest-e requires --rest-entry")
    if args.tap_opening and not args.tap_smooth:
        parser.error("--tap-opening requires --tap-smooth")
    if args.upper_mi_body and not args.smooth_pickup_mi:
        parser.error("--upper-mi-body requires --smooth-pickup-mi")
    if args.smooth_pickup_mi and not args.pickup_mi:
        parser.error("--smooth-pickup-mi requires --pickup-mi")
    if args.pickup_mi and not (args.rest_entry and args.nasal_m and args.nasal_blend):
        parser.error("--pickup-mi requires --rest-entry --nasal-m --nasal-blend")
    if args.settled_release and not args.breath_tail:
        parser.error("--settled-release requires --breath-tail")
    if args.early_breath_tail and not args.breath_tail:
        parser.error("--early-breath-tail requires --breath-tail")
    if args.breath_tail and not (args.gradual_release and args.soft_ending):
        parser.error("--breath-tail requires --gradual-release and --soft-ending")
    if args.clear_rest_e and not (args.breath_tail and args.vibrato):
        parser.error("--clear-rest-e requires --breath-tail and --vibrato")
    if args.falling_no and not (args.nasal_curve and args.nasal_n_support and args.nasal_balance):
        parser.error("--falling-no requires --nasal-curve, --nasal-n-support and --nasal-balance")
    if args.low_no_balance and not args.linked_no:
        parser.error("--low-no-balance requires --linked-no")
    if args.linked_no and not (args.nasal_curve and args.nasal_n_support and args.nasal_balance):
        parser.error("--linked-no requires --nasal-curve, --nasal-n-support and --nasal-balance")
    if args.ma_contrast and not (args.nasal_m and args.nasal_balance):
        parser.error("--ma-contrast requires --nasal-m and --nasal-balance")
    if args.ma_release and not args.ma_contrast:
        parser.error("--ma-release requires --ma-contrast")
    if args.na_attack and not (args.nasal_n and args.rest_entry and args.nasal_blend):
        parser.error("--na-attack requires --nasal-n, --rest-entry and --nasal-blend")
    if args.nasal_reentry and not (args.rest_entry and (args.nasal_m or args.nasal_n)):
        parser.error("--nasal-reentry requires --rest-entry and --nasal-m or --nasal-n")
    if args.rest_entry_level and not args.rest_entry:
        parser.error("--rest-entry-level requires --rest-entry")
    if args.open_mid_balance and not args.mid_vowel_balance:
        parser.error("--open-mid-balance requires --mid-vowel-balance")
    if args.open_relative and not (args.open_vowel_balance and args.mid_vowel_curve):
        parser.error("--open-relative requires --open-vowel-balance and --mid-vowel-curve")
    if args.open_vowel_balance and not args.mid_vowel_balance:
        parser.error("--open-vowel-balance requires --mid-vowel-balance")
    if args.mid_vowel_step and not args.mid_vowel_curve:
        parser.error("--mid-vowel-step requires --mid-vowel-curve")
    if args.mid_vowel_curve and not args.mid_vowel_balance:
        parser.error("--mid-vowel-curve requires --mid-vowel-balance")
    if args.high_rest_n and not (args.rest_n_opening and args.nasal_register and args.n_fundamental):
        parser.error("--high-rest-n requires --rest-n-opening, --nasal-register and --n-fundamental")
    if args.rest_n_opening and not (args.rest_entry and args.nasal_n and args.oral_opening and args.mid_front_opening):
        parser.error("--rest-n-opening requires --rest-entry, --nasal-n, --oral-opening and --mid-front-opening")
    if args.rest_m_opening and not (args.rest_entry and args.nasal_m and args.oral_opening and args.mid_front_opening):
        parser.error("--rest-m-opening requires --rest-entry, --nasal-m, --oral-opening and --mid-front-opening")
    if args.rest_air_span and not args.rest_entry:
        parser.error("--rest-air-span requires --rest-entry")
    if args.rest_entry and not args.vowel_entry:
        parser.error("--rest-entry requires --vowel-entry")
    if args.bent_nasal_body and not (args.glottal and (args.nasal_m or args.nasal_n)):
        parser.error("--bent-nasal-body requires --glottal and --nasal-m or --nasal-n")
    if args.delayed_nasal_release and not (args.glottal and (args.nasal_m or args.nasal_n)):
        parser.error("--delayed-nasal-release requires --glottal and --nasal-m or --nasal-n")
    if args.delayed_vowel_balance and not args.glottal:
        parser.error("--delayed-vowel-balance requires --glottal")
    if args.gap_tail_shape and not args.gap_vowel_balance:
        parser.error("--gap-tail-shape requires --gap-vowel-balance")
    if args.gap_vowel_balance and not args.brief_gap_release:
        parser.error("--gap-vowel-balance requires --brief-gap-release")
    if args.brief_gap_release and not (args.short_rest and args.breath_release and args.rest_dynamics):
        parser.error("--brief-gap-release requires --short-rest, --breath-release and --rest-dynamics")
    if args.rest_edge and not args.legato:
        parser.error("--rest-edge requires --legato")
    if args.short_rest and not args.phrase_dynamics:
        parser.error("--short-rest requires --phrase-dynamics")
    if args.phrase_join and not (args.phrase_dynamics and args.legato):
        parser.error("--phrase-join requires --phrase-dynamics and --legato")
    if args.vibrato_join and not (args.vibrato and args.legato):
        parser.error("--vibrato-join requires --vibrato and --legato")
    if args.curve_join and not args.close_join:
        parser.error("--curve-join requires --close-join")
    if args.close_join and not (args.close_support and args.legato):
        parser.error("--close-join requires --close-support and --legato")
    if args.high_join and not (args.high_vowels and args.legato):
        parser.error("--high-join requires --high-vowels and --legato")
    if args.fricative_level and not (args.close_support and (args.sibilant or args.fricative_sh)):
        parser.error("--fricative-level requires --close-support and either --sibilant or --fricative-sh")
    if args.ei_bridge and not (args.open_bridge and args.ei_level and args.upper_i):
        parser.error("--ei-bridge requires --open-bridge, --ei-level and --upper-i")
    if args.brief_i_resonance and not (args.i_resonance and args.short_close_support):
        parser.error("--brief-i-resonance requires --i-resonance and --short-close-support")
    if args.i_resonance and (not args.front_i or args.upper_i):
        parser.error("--i-resonance requires --front-i and excludes --upper-i")
    if args.upper_i and not args.front_i:
        parser.error("--upper-i requires --front-i")
    if args.front_i and not args.close_support:
        parser.error("--front-i requires --close-support")
    if args.short_close_support and not args.close_support:
        parser.error("--short-close-support requires --close-support")
    if args.close_support and (not args.glottal or args.high_vowels or args.carry_resonance):
        parser.error("--close-support requires --glottal without --high-vowels or --carry-resonance")
    if args.high_vowels and not args.glottal:
        parser.error("--high-vowels requires --glottal")
    if args.curve_vibrato_exit and not args.curve_vibrato_entry:
        parser.error("--curve-vibrato-exit requires --curve-vibrato-entry")
    if args.curve_vibrato_entry and not (args.curve_swell and args.vibrato_join):
        parser.error("--curve-vibrato-entry requires --curve-swell and --vibrato-join")
    if args.curve_swell and not (args.phrase_join and args.curve_join):
        parser.error("--curve-swell requires --phrase-join and --curve-join")
    if args.swell_voice and not (args.phrase_join and args.soft_voice):
        parser.error("--swell-voice requires --phrase-join and a nonzero --soft-voice")
    if not 0 <= args.soft_voice <= 1 or (args.soft_voice and not args.glottal):
        parser.error("--soft-voice requires --glottal when nonzero and a finite value in [0, 1]")
    if args.pulse_phase is not None and not (args.glottal and 0 <= args.pulse_phase < 1):
        parser.error("--pulse-phase requires --glottal and a finite value in [0, 1)")
    if args.vibrato_onset_ms is not None and (not args.vibrato or not 100 <= args.vibrato_onset_ms <= 360):
        parser.error("--vibrato-onset-ms requires --vibrato and an integer from 100 to 360 ms")
    if args.vibrato_depth is not None and (not args.vibrato or not 0 <= args.vibrato_depth <= 100):
        parser.error("--vibrato-depth requires --vibrato and a percentage from 0 to 100")
    if args.vibrato_phase is not None and (not args.vibrato or not -180 <= args.vibrato_phase <= 180):
        parser.error("--vibrato-phase requires --vibrato and an offset from -180 to 180 degrees")
    def phrase_values(rows, name, low, high, parse=float):
        values = {}
        for phrase_id, value in rows:
            if not args.vibrato or args.vibrato_join:
                parser.error(f"--phrase-vibrato-{name} requires --vibrato without --vibrato-join")
            try:
                number = parse(value)
            except ValueError:
                parser.error(f"invalid phrase vibrato {name}")
            if not phrase_id.strip() or phrase_id in values or not low <= number <= high:
                parser.error(f"expected unique phrase IDs and {name} from {low} to {high}")
            values[phrase_id] = number or 0.
        return values

    phrase_depths = phrase_values(args.phrase_vibrato_depth, "depth", 0, 100)
    phrase_onsets = phrase_values(args.phrase_vibrato_onset_ms, "onset-ms", 100, 360, int)
    phrase_rates = phrase_values(args.phrase_vibrato_rate, "rate", 4, 7)
    phrase_phases = {}
    for phrase_id, value in args.phrase_vibrato_phase:
        if not args.vibrato or args.vibrato_join or args.vibrato_phase is not None:
            parser.error("--phrase-vibrato-phase requires --vibrato without --vibrato-join or --vibrato-phase")
        try:
            degrees = float(value)
        except ValueError:
            parser.error("expected numeric phrase vibrato phase")
        if not phrase_id.strip() or phrase_id in phrase_phases or not -180 <= degrees <= 180:
            parser.error("expected unique phrase IDs and offsets from -180 to 180 degrees")
        phrase_phases[phrase_id] = degrees
    if args.vibrato_rate is not None and (not args.vibrato or not 4 <= args.vibrato_rate <= 7):
        parser.error("--vibrato-rate requires --vibrato and a rate from 4 to 7 Hz")
    if args.timed_vibrato and not args.phrase_v5:
        parser.error("--timed-vibrato requires --phrase-v5 or --phrase-v6")
    if args.high_mid_recovery and not args.held_slide_crest:
        parser.error("--high-mid-recovery requires --held-slide-crest")
    if args.held_slide_crest and not args.held_slide_level:
        parser.error("--held-slide-crest requires --held-slide-level")
    if args.held_offset_slide and not args.legato:
        parser.error("--held-offset-slide requires --legato")
    if args.held_slide_level and not (args.wide_held_slide or args.held_offset_slide):
        parser.error("--held-slide-level requires --wide-held-slide or --held-offset-slide")
    if args.wide_held_slide and not args.held_vibrato_ramp:
        parser.error("--wide-held-slide requires --held-vibrato-ramp")
    if args.held_vibrato_ramp and not args.vibrato_join:
        parser.error("--held-vibrato-ramp requires --vibrato-join")
    if args.nucleus_vibrato and (not args.vibrato or args.vibrato_join):
        parser.error("--nucleus-vibrato requires --vibrato without --vibrato-join")
    if args.evolving_vibrato and not args.vibrato:
        parser.error("--evolving-vibrato requires --vibrato")
    if args.vibrato_level and not args.vibrato:
        parser.error("--vibrato-level requires --vibrato")
    if args.nasal_curve and not (args.nasal_slide and (args.nasal_m or args.nasal_n)):
        parser.error("--nasal-curve requires --nasal-slide and --nasal-m or --nasal-n")
    if args.tap_ending and not (args.tap_approach and args.phrase_dynamics):
        parser.error("--tap-ending requires --tap-approach and --phrase-dynamics")
    if args.brief_tap_bridge and not args.tap_bridge:
        parser.error("--brief-tap-bridge requires --tap-bridge")
    if args.tap_bridge and not args.tap_approach:
        parser.error("--tap-bridge requires --tap-approach")
    if args.tap_arrival and not args.tap_smooth:
        parser.error("--tap-arrival requires --tap-smooth")
    if args.tap_approach and not args.tap_smooth:
        parser.error("--tap-approach requires --tap-smooth")
    if args.tap_entry and not args.tap_release:
        parser.error("--tap-entry requires --tap-release")
    if args.tap_release and not args.tap_smooth:
        parser.error("--tap-release requires --tap-smooth")
    if args.tap_fall_decay and not args.tap_fall:
        parser.error("--tap-fall-decay requires --tap-fall")
    if args.tap_fall and not args.wide_tap_slide:
        parser.error("--tap-fall requires --wide-tap-slide")
    if args.wide_tap_slide and not args.full_tap_slide:
        parser.error("--wide-tap-slide requires --full-tap-slide")
    if args.full_tap_slide and not args.tap_curve:
        parser.error("--full-tap-slide requires --tap-curve")
    if args.tap_curve and not args.tap_smooth:
        parser.error("--tap-curve requires --tap-smooth")
    if args.tap_smooth and not args.tap_r:
        parser.error("--tap-smooth requires --tap-r")
    if args.tap_carry and not args.tap_r:
        parser.error("--tap-carry requires --tap-r")
    if args.trill_curve and not args.trill_r:
        parser.error("--trill-curve requires --trill-r")
    if args.trill_contrast and not args.trill_r:
        parser.error("--trill-contrast requires --trill-r")
    if args.trill_r and not args.tap_r:
        parser.error("--trill-r requires --tap-r")
    if args.tap_r and not args.glottal:
        parser.error("--tap-r requires --glottal")
    if args.z_anticipation and not args.z_curve:
        parser.error("--z-anticipation requires --z-curve")
    if args.z_curve and not args.z_slide:
        parser.error("--z-curve requires --z-slide")
    if args.z_entry and not (args.z_blend and args.z_slide):
        parser.error("--z-entry requires --z-blend and --z-slide")
    if args.z_opening and not (args.z_blend and args.z_slide):
        parser.error("--z-opening requires --z-blend and --z-slide")
    if args.z_blend and not args.fricative_z:
        parser.error("--z-blend requires --fricative-z")
    if args.syllable_balance and not args.jet_balance:
        parser.error("--syllable-balance requires --jet-balance")
    if args.jet_balance and not args.phrase_air:
        parser.error("--jet-balance requires --phrase-air")
    if args.phrase_air and not (args.rest_entry and (args.aspirate or args.palatal_h or args.bilabial)):
        parser.error("--phrase-air requires --rest-entry and --aspirate, --palatal-h or --bilabial")
    if args.breath_variation and not args.rest_entry:
        parser.error("--breath-variation requires --rest-entry")
    if args.friction_clock and not args.glottal:
        parser.error("--friction-clock requires --glottal")
    if args.voiced_smooth and not (args.nasal_slide or args.z_slide):
        parser.error("--voiced-smooth requires --nasal-slide or --z-slide")
    if args.wide_z_slide and not (args.z_slide and args.z_blend and args.glottal):
        parser.error("--wide-z-slide requires --z-slide, --z-blend and --glottal")
    if args.z_balance and not args.fricative_z:
        parser.error("--z-balance requires --fricative-z")
    if args.z_slide and not args.fricative_z:
        parser.error("--z-slide requires --fricative-z")
    if args.fricative_z and not args.glottal:
        parser.error("--fricative-z requires --glottal")
    if args.linked_palatal and not (args.palatal_flow and args.palatal_h):
        parser.error("--linked-palatal requires --palatal-flow and --palatal-h")
    if args.palatal_i_level and not (args.palatal_opening and args.settle_entry):
        parser.error("--palatal-i-level requires --palatal-opening and --settle-entry")
    if args.palatal_rise and not (args.palatal_flow and args.settle_entry):
        parser.error("--palatal-rise requires --palatal-flow and --settle-entry")
    if args.palatal_flow and not args.palatal_opening:
        parser.error("--palatal-flow requires --palatal-opening")
    if args.palatal_opening and not (args.palatal_h or args.palatal_k or args.affricate_tch or args.fricative_sh):
        parser.error("--palatal-opening requires a palatal consonant")
    if args.palatal_h and not args.glottal:
        parser.error("--palatal-h requires --glottal")
    if args.fricative_sh and not args.glottal:
        parser.error("--fricative-sh requires --glottal")
    if args.affricate_tch and not args.glottal:
        parser.error("--affricate-tch requires --glottal")
    if args.affricate_ts and not args.glottal:
        parser.error("--affricate-ts requires --glottal")
    if args.glide_balance and not (args.glide_j or args.glide_w):
        parser.error("--glide-balance requires --glide-j or --glide-w")
    if (args.glide_j or args.glide_w) and not args.glottal:
        parser.error("--glide-j and --glide-w require --glottal")
    if args.periodic_i and not args.glottal:
        parser.error("--periodic-i requires --glottal")
    if args.brief_b_support and not args.b_opening:
        parser.error("--brief-b-support requires --b-opening")
    if args.b_opening and not args.bilabial_b:
        parser.error("--b-opening requires --bilabial-b")
    if (args.bilabial_p or args.bilabial_b) and not args.glottal:
        parser.error("--bilabial-p and --bilabial-b require --glottal")
    if args.velar_g and not args.glottal:
        parser.error("--velar-g requires --glottal")
    if args.alveolar_d and not args.glottal:
        parser.error("--alveolar-d requires --glottal")
    if args.alveolar_t and not args.glottal:
        parser.error("--alveolar-t requires --glottal")
    if args.palatal_k and not args.velar_k:
        parser.error("--palatal-k requires --velar-k")
    if args.velar_k and not args.glottal:
        parser.error("--velar-k requires --glottal")
    if args.nasal_closure and not (args.nasal_m or args.nasal_n or args.mora_nasal):
        parser.error("--nasal-closure requires --nasal-m, --nasal-n or --mora-nasal")
    if args.nasal_n_support and not (args.nasal_n and args.nasal_blend and args.nasal_closure):
        parser.error("--nasal-n-support requires --nasal-n, --nasal-blend and --nasal-closure")
    if args.falling_n and not (args.nasal_register and args.nasal_n_support and args.nasal_slide):
        parser.error("--falling-n requires --nasal-register, --nasal-n-support and --nasal-slide")
    if args.nasal_register and not args.nasal_support:
        parser.error("--nasal-register requires --nasal-support")
    if args.nasal_support and not (args.nasal_m and args.nasal_blend and args.nasal_closure):
        parser.error("--nasal-support requires --nasal-m, --nasal-blend and --nasal-closure")
    if args.low_ni_opening and not args.ni_opening:
        parser.error("--low-ni-opening requires --ni-opening")
    if args.ni_opening and not (args.nasal_balance and args.nasal_n_support):
        parser.error("--ni-opening requires --nasal-balance and --nasal-n-support")
    if args.mi_opening and not (args.nasal_balance and args.nasal_register):
        parser.error("--mi-opening requires --nasal-balance and --nasal-register")
    if args.mid_front_opening and not args.nasal_balance:
        parser.error("--mid-front-opening requires --nasal-balance")
    if args.oral_opening and not args.nasal_balance:
        parser.error("--oral-opening requires --nasal-balance")
    if args.nasal_balance and not (args.nasal_blend and (args.nasal_m or args.nasal_n)):
        parser.error("--nasal-balance requires --nasal-blend and --nasal-m or --nasal-n")
    if args.nasal_blend and not (args.nasal_m or args.nasal_n or args.mora_nasal):
        parser.error("--nasal-blend requires --nasal-m, --nasal-n or --mora-nasal")
    if args.nasal_gate_line and not args.cross_note_bend:
        parser.error("--nasal-gate-line requires --cross-note-bend")
    if args.cross_note_bend and not (args.cross_note_nasal and args.nasal_curve):
        parser.error("--cross-note-bend requires --cross-note-nasal and --nasal-curve")
    if args.cross_note_nasal and not (args.nasal_slide and (args.nasal_m or args.nasal_n)):
        parser.error("--cross-note-nasal requires --nasal-slide and --nasal-m or --nasal-n")
    if args.nasal_slide and not (args.nasal_m or args.nasal_n or args.mora_nasal):
        parser.error("--nasal-slide requires --nasal-m, --nasal-n or --mora-nasal")
    if args.portamento_balance and not args.vowel_portamento:
        parser.error("--portamento-balance requires --vowel-portamento")
    if args.vowel_portamento and not args.syllable_slide:
        parser.error("--vowel-portamento requires --syllable-slide")
    if args.syllable_slide and not args.glottal:
        parser.error("--syllable-slide requires --glottal")
    if args.vowel_arrival and not args.syllable_slide:
        parser.error("--vowel-arrival requires --syllable-slide")
    if args.ei_level and not args.curved_oi_level:
        parser.error("--ei-level requires --curved-oi-level")
    if args.curved_oi_level and not (args.vowel_arrival and args.phrase_v3):
        parser.error("--curved-oi-level requires --phrase-v3 and --vowel-arrival")
    if args.k_burst_balance and not args.velar_k:
        parser.error("--k-burst-balance requires --velar-k")
    if args.t_burst_balance and not (args.release_bridge and args.alveolar_t):
        parser.error("--t-burst-balance requires --release-bridge and --alveolar-t")
    if args.release_bridge and not (args.alveolar_t or args.bilabial_p):
        parser.error("--release-bridge requires --alveolar-t or --bilabial-p")
    if args.low_air_flow and not args.air_handoff:
        parser.error("--low-air-flow requires --air-handoff")
    if args.lip_join and not (args.brief_lip and args.phrase_air):
        parser.error("--lip-join requires --brief-lip and --phrase-air")
    if args.brief_lip and not args.bilabial:
        parser.error("--brief-lip requires --bilabial")
    if args.brief_h and not args.aspirate:
        parser.error("--brief-h requires --aspirate")
    if args.long_air_blend and not args.air_onset_level:
        parser.error("--long-air-blend requires --air-onset-level")
    if args.air_onset_level and not args.settle_entry:
        parser.error("--air-onset-level requires --settle-entry")
    if args.air_valley and not (args.air_handoff and args.air_onset_level):
        parser.error("--air-valley requires --air-handoff and --air-onset-level")
    if args.air_handoff and not args.settle_entry:
        parser.error("--air-handoff requires --settle-entry")
    if args.brief_entry and not args.settle_entry:
        parser.error("--brief-entry requires --settle-entry")
    if args.settle_entry and not args.air_level:
        parser.error("--settle-entry requires --air-level")
    if args.air_level and not args.quick_voicing:
        parser.error("--air-level requires --quick-voicing")
    if args.quick_voicing and not args.glottal:
        parser.error("--quick-voicing requires --glottal")
    if args.stop_vowel_core and not (args.bilabial_b or args.alveolar_d or args.velar_g):
        parser.error("--stop-vowel-core requires --bilabial-b, --alveolar-d or --velar-g")
    if args.brief_nucleus and not args.vowel_core:
        parser.error("--brief-nucleus requires --vowel-core")
    if args.vowel_core and not args.brief_overlap:
        parser.error("--vowel-core requires --brief-overlap")
    if args.brief_overlap and not args.short_vowels:
        parser.error("--brief-overlap requires --short-vowels")
    if args.upper_no and not (args.upper_o and args.linked_no):
        parser.error("--upper-no requires --upper-o and --linked-no")
    if args.long_falling_no and not args.falling_no:
        parser.error("--long-falling-no requires --falling-no")
    if args.slide_mi_closure and not (args.extend_mi_closure and args.nasal_slide):
        parser.error("--slide-mi-closure requires --extend-mi-closure and --nasal-slide")
    if args.extend_mi_closure and not args.brief_mi_closure:
        parser.error("--extend-mi-closure requires --brief-mi-closure")
    if args.brief_mi_closure and not (args.nasal_m and args.nasal_blend):
        parser.error("--brief-mi-closure requires --nasal-m and --nasal-blend")
    if args.bend_i_body and not args.low_i_body:
        parser.error("--bend-i-body requires --low-i-body")
    if args.low_i_body and not args.glottal:
        parser.error("--low-i-body requires --glottal")
    if args.upper_o and not args.glottal:
        parser.error("--upper-o requires --glottal")
    if args.rounded_level and not args.glottal:
        parser.error("--rounded-level requires --glottal")
    if args.vowel_rise and not args.vowel_level:
        parser.error("--vowel-rise requires --vowel-level")
    if args.sweep_level and (not args.legato or not args.syllable_slide or args.vowel_blend):
        parser.error("--sweep-level requires --legato and --syllable-slide without --vowel-blend")
    if args.keep_vowel_attack and not args.curved_vowel_core:
        parser.error("--keep-vowel-attack requires --curved-vowel-core")
    if args.curved_vowel_core and not args.curved_vowel_level:
        parser.error("--curved-vowel-core requires --curved-vowel-level")
    if args.spread_vowel_level and not (args.curved_vowel_level and args.curve_join):
        parser.error("--spread-vowel-level requires --curved-vowel-level and --curve-join")
    if args.curved_vowel_level and not args.tuned_vowel_level:
        parser.error("--curved-vowel-level requires --tuned-vowel-level")
    if args.tuned_vowel_level and not args.vowel_level:
        parser.error("--tuned-vowel-level requires --vowel-level")
    if args.vowel_level and not args.vowel_blend:
        parser.error("--vowel-level requires --vowel-blend")
    if args.short_vowels and not args.vowel_blend:
        parser.error("--short-vowels requires --vowel-blend")
    if args.vowel_blend and not args.glottal:
        parser.error("--vowel-blend requires --glottal")
    if args.even_hold_attack and not args.short_hold_attack:
        parser.error("--even-hold-attack requires --short-hold-attack")
    if args.short_hold_attack and not args.hold_attack:
        parser.error("--short-hold-attack requires --hold-attack")
    if args.hold_attack and (not args.vowel_entry or not all(args.hold_attack)
                             or set(args.hold_attack).intersection(args.reattack)):
        parser.error("--hold-attack requires --vowel-entry and nonempty IDs distinct from --reattack")
    if args.cycle_release and (not args.phrase_dynamics or args.final_breath):
        parser.error("--cycle-release requires --phrase-dynamics without --final-breath")
    if args.quick_recovery and not args.quick_level:
        parser.error("--quick-recovery requires --quick-level")
    if args.quick_level and not args.quick_light:
        parser.error("--quick-level requires --quick-light")
    if args.quick_light and not (args.brief_light and args.reattack_core):
        parser.error("--quick-light requires --brief-light and --reattack-core")
    if args.brief_light and not (args.brief_reattack and args.light_reattack):
        parser.error("--brief-light requires --brief-reattack and --light-reattack")
    if not set(args.light_reattack).issubset(args.reattack):
        parser.error("--light-reattack requires the same EVENT_ID in --reattack")
    if args.reattack_core and not args.brief_reattack:
        parser.error("--reattack-core requires --brief-reattack")
    if args.brief_reattack and not (args.close_reattack and args.reentry_slide):
        parser.error("--brief-reattack requires --close-reattack and --reentry-slide")
    if args.close_reattack and not args.reattack_support:
        parser.error("--close-reattack requires --reattack-support")
    if args.reattack_support and not (args.curve_join and args.reattack):
        parser.error("--reattack-support requires --curve-join and --reattack")
    if args.slide_landing and not args.wide_reentry_slide:
        parser.error("--slide-landing requires --wide-reentry-slide")
    if args.wide_reentry_slide and not args.reentry_slide:
        parser.error("--wide-reentry-slide requires --reentry-slide")
    if args.reentry_slide and not args.reattack:
        parser.error("--reentry-slide requires --reattack")
    if args.reattack and (not args.vowel_entry or not all(args.reattack)):
        parser.error("--reattack needs a nonempty event ID and --vowel-entry")
    if args.vowel_entry and not args.phrase_dynamics:
        parser.error("--vowel-entry requires --phrase-dynamics")
    if args.gradual_release and not args.breath_release:
        parser.error("--gradual-release requires --breath-release")
    if args.balanced_breath and not args.breath_fade:
        parser.error("--balanced-breath requires --breath-fade")
    if args.breath_fade and not args.final_breath:
        parser.error("--breath-fade requires --final-breath")
    if args.final_breath and not args.breath_release:
        parser.error("--final-breath requires --breath-release")
    if args.breath_release and not args.soft_ending:
        parser.error("--breath-release requires --soft-ending")
    if args.soft_ending and not args.phrase_dynamics:
        parser.error("--soft-ending requires --phrase-dynamics")
    if args.phrase_dynamics and not args.glottal:
        parser.error("--phrase-dynamics requires --glottal")
    if args.bilabial and not args.glottal:
        parser.error("--bilabial requires --glottal")
    if args.aspirate and not args.glottal:
        parser.error("--aspirate requires --glottal")
    if args.vibrato and not args.glottal:
        parser.error("--vibrato requires --glottal")
    if args.mora_stop and not (args.mora_nasal and (args.velar_g or args.alveolar_d or args.bilabial_b)):
        parser.error("--mora-stop requires --mora-nasal and a voiced stop inventory")
    if args.mora_release and not args.mora_nasal:
        parser.error("--mora-release requires --mora-nasal")
    if args.mora_nasal and not args.glottal:
        parser.error("--mora-nasal requires --glottal")
    if args.nasal_n and not args.glottal:
        parser.error("--nasal-n requires --glottal")
    if args.nasal_m and not args.glottal:
        parser.error("--nasal-m requires --glottal")
    if args.clear_final_e and not (args.held_release and args.soft_ending):
        parser.error("--clear-final-e requires --held-release and --soft-ending")
    if args.held_release and not (args.phrase_contour and args.vibrato):
        parser.error("--held-release requires --phrase-contour and --vibrato")
    if args.phrase_contour and not (args.rest_dynamics and args.settle_entry):
        parser.error("--phrase-contour requires --rest-dynamics and --settle-entry")
    if args.s_inflection and not (args.sibilant and args.soft_onset and args.rest_dynamics):
        parser.error("--s-inflection requires --sibilant, --soft-onset and --rest-dynamics")
    if args.s_flow and not (args.friction_clock and args.sibilant):
        parser.error("--s-flow requires --friction-clock and --sibilant")
    if args.bent_sustain and not args.s_sustain:
        parser.error("--bent-sustain requires --s-sustain")
    if args.bent_air_level and not args.short_air_level:
        parser.error("--bent-air-level requires --short-air-level")
    if args.short_air_level and not (args.settle_entry or args.s_onset_level):
        parser.error("--short-air-level requires --settle-entry or --s-onset-level")
    if args.s_sustain and not args.s_onset_level:
        parser.error("--s-sustain requires --s-onset-level")
    if args.s_rise_control and not args.s_onset_level:
        parser.error("--s-rise-control requires --s-onset-level")
    if args.bent_s_attack and not args.s_attack_balance:
        parser.error("--bent-s-attack requires --s-attack-balance")
    if args.rest_s_air_clock and not args.rest_s_phase:
        parser.error("--rest-s-air-clock requires --rest-s-phase")
    if args.rest_s_phase and not args.s_release:
        parser.error("--rest-s-phase requires --s-release")
    if args.s_flat_entry and (not args.s_i_offset_crest or args.s_curve_tract):
        parser.error("--s-flat-entry requires --s-i-offset-crest without --s-curve-tract")
    if args.s_i_offset_crest and not args.s_i_bend_crest:
        parser.error("--s-i-offset-crest requires --s-i-bend-crest")
    if args.s_i_bend_crest and not args.s_i_cycle_crest:
        parser.error("--s-i-bend-crest requires --s-i-cycle-crest")
    if args.s_i_cycle_crest and not args.s_i_rise:
        parser.error("--s-i-cycle-crest requires --s-i-rise")
    if args.s_i_rise and not args.s_i_entry:
        parser.error("--s-i-rise requires --s-i-entry")
    if args.s_i_entry and not args.s_onset_level:
        parser.error("--s-i-entry requires --s-onset-level")
    if args.s_vowel_crest and not args.s_onset_level:
        parser.error("--s-vowel-crest requires --s-onset-level")
    if args.s_attack_balance and not args.s_onset_level:
        parser.error("--s-attack-balance requires --s-onset-level")
    if args.s_onset_level and not (args.s_release and args.soft_onset):
        parser.error("--s-onset-level requires --s-release and --soft-onset")
    if args.falling_vowel_entry and not args.step_i_entry:
        parser.error("--falling-vowel-entry requires --step-i-entry")
    if args.step_i_entry and not args.gap_i_body:
        parser.error("--step-i-entry requires --gap-i-body")
    if args.gap_i_body and not (args.linked_i_body and args.rest_dynamics):
        parser.error("--gap-i-body requires --linked-i-body and --rest-dynamics")
    if args.linked_i_body and not args.linked_i:
        parser.error("--linked-i-body requires --linked-i")
    if args.nasal_phase_lead and not args.wide_nasal_period:
        parser.error("--nasal-phase-lead requires --wide-nasal-period")
    if args.wide_nasal_period and not args.nasal_period:
        parser.error("--wide-nasal-period requires --nasal-period")
    if args.nasal_period and not (args.nasal_slide and args.nasal_n):
        parser.error("--nasal-period requires --nasal-slide and --nasal-n")
    if args.i_nasal_link and not args.nasal_release:
        parser.error("--i-nasal-link requires --nasal-release")
    if args.nasal_release and not args.upper_nasal_link:
        parser.error("--nasal-release requires --upper-nasal-link")
    if args.upper_nasal_link and not (args.nasal_link_level and args.nasal_n):
        parser.error("--upper-nasal-link requires --nasal-link-level and --nasal-n")
    if args.nasal_link_level and not (args.nasal_m and args.nasal_slide):
        parser.error("--nasal-link-level requires --nasal-m and --nasal-slide")
    if args.s_entry_envelope and not args.s_cycle_bend:
        parser.error("--s-entry-envelope requires --s-cycle-bend")
    if args.s_cycle_bend and not args.s_cycle_rise:
        parser.error("--s-cycle-bend requires --s-cycle-rise")
    if args.s_cycle_rise and not args.s_voicing_ease:
        parser.error("--s-cycle-rise requires --s-voicing-ease")
    if args.s_voicing_ease and not args.s_rise_control:
        parser.error("--s-voicing-ease requires --s-rise-control")
    if args.brief_s_join and not (args.linked_s_release and args.linked_i):
        parser.error("--brief-s-join requires --linked-s-release and --linked-i")
    if args.open_s_release and not args.linked_s_release:
        parser.error("--open-s-release requires --linked-s-release")
    if args.linked_s_release and not args.soft_s:
        parser.error("--linked-s-release requires --soft-s")
    if args.short_u_balance and not args.short_u_resonance:
        parser.error("--short-u-balance requires --short-u-resonance")
    if args.short_u_resonance and not args.short_s_curve:
        parser.error("--short-u-resonance requires --short-s-curve")
    if args.short_s_curve and not args.s_curve_ease:
        parser.error("--short-s-curve requires --s-curve-ease")
    if args.s_curve_ease and not (args.s_curve_tract and args.s_rise_control):
        parser.error("--s-curve-ease requires --s-curve-tract and --s-rise-control")
    if args.s_curve_tract and not args.s_tract_bridge:
        parser.error("--s-curve-tract requires --s-tract-bridge")
    if args.s_tract_bridge and not args.s_release:
        parser.error("--s-tract-bridge requires --s-release")
    if args.s_release and not args.sibilant:
        parser.error("--s-release requires --sibilant")
    if args.brief_s and not args.sibilant:
        parser.error("--brief-s requires --sibilant")
    if args.sibilant and not args.glottal:
        parser.error("--sibilant requires --glottal")
    if args.deep_carry and not args.upper_carry:
        parser.error("--deep-carry requires --upper-carry")
    if args.upper_carry and not args.carry_vowel:
        parser.error("--upper-carry requires --carry-vowel")
    if args.low_carry and not args.carry_vowel:
        parser.error("--low-carry requires --carry-vowel")
    if args.carry_balance and not args.carry_detail:
        parser.error("--carry-balance requires --carry-detail")
    if args.carry_arrival and not args.carry_vowel:
        parser.error("--carry-arrival requires --carry-vowel")
    if args.high_vowel_level and not (args.rising_carry and args.carry_balance):
        parser.error("--high-vowel-level requires --rising-carry and --carry-balance")
    if args.rising_carry and not args.carry_vowel:
        parser.error("--rising-carry requires --carry-vowel")
    if args.falling_carry and not args.carry_vowel:
        parser.error("--falling-carry requires --carry-vowel")
    if args.carry_focus and not args.carry_detail:
        parser.error("--carry-focus requires --carry-detail")
    if args.carry_detail and not args.carry_resonance:
        parser.error("--carry-detail requires --carry-resonance")
    if args.carry_resonance and not args.carry_vowel:
        parser.error("--carry-resonance requires --carry-vowel")
    if args.carry_vowel and (not args.legato or any(
            not a or not b or a == b or b in args.reattack for a, b in args.carry_vowel)):
        parser.error("--carry-vowel requires --legato and distinct IDs without a conflicting reattack")
    if args.legato and not args.glottal:
        parser.error("--legato requires --glottal")
    vowels = VOWELS
    if (args.voicebank is None) != (args.voicebank_sha256 is None):
        parser.error("--voicebank and --voicebank-sha256 must be supplied together")
    if args.voicebank is not None:
        from formant_bank import load_bank
        try:
            vowels,binding = load_bank(args.voicebank,args.voicebank_sha256)
        except ValueError as exc:
            parser.error(str(exc))
        caps = dict(ANTICIPATE, engineId="formants-file/1", supportedIPA=[*vowels,"s"],
                    singerBinding=binding)
    elif args.singer:
        vowels = PROFILES[args.singer]
        caps = dict(ANTICIPATE, engineId=f"formants-{args.singer}/1", supportedIPA=[*vowels, "s"])
    else:
        caps = ANTICIPATE if args.anticipate else CAPS
    if args.soft_s:
        frames = RATE * 12 // 1000
        caps = dict(caps, preSReleaseFrames=frames, vowelLookaheadFrames=caps["timing"]["lookaheadFrames"],
                    timing=dict(caps["timing"], lookaheadFrames=max(frames, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], mode="bounded-lookahead/1"))
    if args.soft_onset:
        caps = dict(caps, postSAttackFrames=RATE * 6 // 1000,
                    range=dict(caps["range"], stateFormat="formant-onset-state-le/1"))
    if args.glottal:
        caps = dict(caps, engineId="glottal-" + caps["engineId"],
                    vowelLookaheadFrames=caps.get("vowelLookaheadFrames", caps["timing"]["lookaheadFrames"]),
                    timing=dict(caps["timing"], lookaheadFrames=max(864, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], mode="bounded-lookahead/1", stateFormat="glottal-state-le/1"))
    if args.legato:
        caps = dict(caps, engineId="glottal-legato-" + caps["engineId"].removeprefix("glottal-"),
                    timing=dict(caps["timing"], lookaheadFrames=LEGATO_FRAMES))
    if args.fricative_z:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-fricative-z/1",
                    supportedIPA=[*caps["supportedIPA"], "z"])
    enabled = [s for s in ("m", "n") if getattr(args, "nasal_" + s)]
    if args.mora_nasal:
        enabled.append("ɴ")
    if enabled:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasal-" + "".join(enabled).replace("ɴ", "N") + "/1",
                    supportedIPA=[*caps["supportedIPA"], *enabled],
                    timing=dict(caps["timing"], lookaheadFrames=max(NASAL_FRAMES, caps["timing"]["lookaheadFrames"])))
    for enabled, name, phone in ((args.aspirate, "aspirate", "h"), (args.bilabial, "bilabial", "ɸ"),
                                 (args.fricative_sh, "fricative-sh", "ɕ"), (args.palatal_h, "palatal-h", "ç")):
        if not enabled:
            continue
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + f"-{name}/1",
                    supportedIPA=[*caps["supportedIPA"], phone],
                    range=dict(caps["range"], stateFormat="glottal-air-state-le/1"))
    for enabled, name, phone, span in ((args.velar_k, "velar-k", "k", K_RELEASE),
                                       (args.bilabial_p, "bilabial-p", "p", P_RELEASE),
                                       (args.alveolar_t, "alveolar-t", "t", T_RELEASE),
                                       (args.affricate_ts, "affricate-ts", "t͡s", TS_RELEASE),
                                       (args.affricate_tch, "affricate-tch", "t͡ɕ", TS_RELEASE)):
        if not enabled:
            continue
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + f"-{name}/1",
                    supportedIPA=[*caps["supportedIPA"], phone],
                    timing=dict(caps["timing"], lookaheadFrames=max(span, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], stateFormat="glottal-air-state-le/1"))
    if args.phrase_dynamics:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-phrase/1",
                    timing=dict(caps["timing"], lookaheadFrames=max(PHRASE_END, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], stateFormat="glottal-phrase-state-le/1"))
    if args.vowel_entry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-entry/1",
                    range=dict(caps["range"], stateFormat="glottal-entry-state-le/1"))
    if args.carry_vowel:
        pairs = [list(pair) for pair in sorted(set(map(tuple, args.carry_vowel)))]
        digest = hashlib.sha256(json.dumps(pairs).encode()).hexdigest()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + f"-carry-{digest}/1",
                    longVowelPairs=pairs)
    if args.reattack:
        ids = sorted(set(args.reattack))
        digest = hashlib.sha256(json.dumps(ids).encode()).hexdigest()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + f"-repeat-{digest}/1",
                    reattackEvents=ids, range=dict(caps["range"], stateFormat="glottal-repeat-state-le/1"))
        if args.light_reattack:
            light = sorted(set(args.light_reattack))
            digest = hashlib.sha256(json.dumps(light).encode()).hexdigest()
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + f"-light-{digest}/1",
                        lightReattackEvents=light)
    if args.hold_attack:
        ids = sorted(set(args.hold_attack))
        digest = hashlib.sha256(json.dumps(ids).encode()).hexdigest()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + f"-hold-attack-{digest}/1",
                    holdAttackEvents=ids, range=dict(caps["range"], stateFormat="glottal-hold-attack-state-le/1"))
    if args.short_hold_attack:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-short-hold/1",
                    shortHoldAttack=True, range=dict(caps["range"], stateFormat="glottal-short-hold-state-le/1"))
    if args.even_hold_attack:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-even-hold/1",
                    evenHoldAttack=True)
    if args.rest_edge:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-restedge/1",
                    restEdge=True, restEdgeOnly=True)
    if args.short_rest:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-shortrest2/1", restEdge=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(
                        PHRASE_END+FULL_REST, caps["timing"]["lookaheadFrames"])))
    if args.brief_gap_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-briefgap2/1",
                    briefGapRelease=True)
    if args.gap_vowel_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-gapbalance2/1",
                    gapVowelBalance=True)
    if args.bent_nasal_body:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-bentnasalbody/1",
                    bentNasalBody=True, timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*36//1000))
    if args.delayed_nasal_release:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-delayednasal4/1",
                    delayedNasalRelease=True, timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*24//1000))
    if args.delayed_vowel_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-delayedvowel/1",
                    delayedVowelBalance=True)
    if args.gap_tail_shape:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-gaptail2/1",
                    gapTailShape=True)
    if args.gradual_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-gradualrelease/1",
                    gradualRelease=True)
    if args.final_breath:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-finalair/1", finalBreath=True)
    if args.breath_fade:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-breathfade/1", breathFade=True)
    if args.balanced_breath:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-balancedair/1", balancedBreath=True)
    if args.breath_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-breathrelease/1",
                    breathRelease=True)
    if args.soft_ending:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-softend3/1", stopEnding=True, stopAir=True)
    if args.syllable_slide:
        suffix = "-slide/1"
        if args.close_join and args.vowel_blend:
            suffix = "-slide3/1"
            caps = dict(caps, slideHandoff=True, briefSlide=True, gradedCloseBlend=True)
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix,
                    syllableSlide=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(SLIDE_FRAMES, caps["timing"]["lookaheadFrames"])))
    if args.vowel_portamento:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-vowelportamento/1",
                    vowelPortamento=True)
    if args.palatal_k:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-palatal/1",
                    supportedIPA=[*caps["supportedIPA"], "kʲ"])
    if args.palatal_k or args.affricate_tch or args.fricative_sh or args.palatal_h:
        suffix = "+palatal/2" if args.fricative_sh and args.close_support else "+palatal/1"
        caps = dict(caps, range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + suffix))
    if args.nasal_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasalslide/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+nasal-slide/1"))
    if args.cross_note_nasal:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-crossnasal/1",
                    crossNoteNasal=True)
    if args.nasal_gate_line:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalgateline/1",
                    nasalGateLine=True)
    if args.cross_note_bend:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-crossbend/1",
                    crossNoteBend=True)
    if args.z_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-zslide/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+z-slide/1"))
    if args.z_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-zbalance/1", zBalance=True)
    if args.z_entry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-zentry/1", zEntry=True)
    if args.z_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-zopening/1", zOpening=True)
    if args.wide_z_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-widez4/1",
                    wideZSlide=True, wideZSupport=True, briefZLevel=True)
    if args.z_blend:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-zblend2/1", zReleaseLevel=True,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+z-blend/1"))
    if args.close_join:
        join_id = "-closejoin5/1" if args.ni_balance else "-closejoin4/1"
        join_state = "+close-join/3" if args.ni_balance else "+close-join/2"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + join_id, plainPair=True,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + join_state))
    if args.high_join:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-highjoin/1",
                    timing=dict(caps["timing"], lookaheadFrames=max(RATE*55//1000, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+high-join/1"))
    if args.mora_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-morarelease/1",
                    moraRelease=True)
    if args.ni_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-niopening/1",
                    niOpening=True, timing=dict(caps["timing"], lookaheadFrames=max(
                        NI_OPENING, caps["timing"]["lookaheadFrames"])))
    if args.low_ni_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-lowniopening/1",
                    lowNiOpening=True, timing=dict(caps["timing"], lookaheadFrames=max(
                        LOW_NI_OPENING, caps["timing"]["lookaheadFrames"])))
    if args.mi_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-miopening/1",
                    miOpening=True, timing=dict(caps["timing"], lookaheadFrames=max(
                        ORAL_OPENING, caps["timing"]["lookaheadFrames"])))
    if args.mid_front_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-midfrontopening/1",
                    midFrontOpening=True, timing=dict(caps["timing"], lookaheadFrames=max(
                        ORAL_OPENING, caps["timing"]["lookaheadFrames"])))
    if args.oral_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-oralopening/1",
                    oralOpening=True, timing=dict(caps["timing"], lookaheadFrames=max(
                        ORAL_OPENING, caps["timing"]["lookaheadFrames"])))
    if args.nasal_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasalbalance/1",
                    nasalBalance=True)
    if args.nasal_blend:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasalblend2/1",
                    nasalBlend=True, nasalFlow=True)
    if args.nasal_n_support:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasalnsupport/1",
                    nasalNSupport=True)
    if args.nasal_support:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasalsupport/1",
                    nasalSupport=True)
    if args.falling_n:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-falln/1", fallingN=True)
    if args.phrase_v4:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nfocus/1", nasalFocus=True)
    if args.nasal_register:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalregister/1",
                    nasalRegister=True)
        if args.nasal_curve:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-fallm/1",
                        upperNasalM=True)
        if args.nasal_n_support:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-uppern/1",
                        upperNasalN=True)
        if args.nasal_reentry:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalrestbalance/1",
                        nasalRestBalance=True)
    if args.nasal_closure:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasalclose2/1",
                    nasalClosure=True, nasalEntry=True)
        if args.nasal_balance:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefclosure/1",
                        briefNasalClosure=True)
            if args.nasal_curve:
                # Balance the actual two signals, including authored bends.
                caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-bendclosure/1",
                            curvedClosure=True)
                if args.nasal_register:
                    caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-longclosure/1",
                                longClosure=True)
    if args.high_vowels:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-highvowels/1")
    if args.vibrato:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-vibrato/1")
    if args.nucleus_vibrato:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nucleusvib/1", nucleusVibrato=True)
    if args.soft_voice:
        amount_id = struct.pack(">d", args.soft_voice).hex()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-soft{amount_id}/1",
                    softVoice=args.soft_voice)
    if args.curve_vibrato_exit:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-curvevibexit/1",
                    curveVibratoExit=True)
    if args.curve_vibrato_entry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-curvevibentry/1",
                    curveVibratoEntry=True)
    if args.curve_swell:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-curveswell/1", curveSwell=True)
    if args.swell_voice:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-swellvoice/1", swellVoice=True)
    if args.pulse_phase:
        phase_id = struct.pack(">d", args.pulse_phase).hex()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-pulse{phase_id}/1",
                    pulsePhaseCycles=args.pulse_phase)
    if args.vibrato_onset_ms is not None:
        revision = "b" if args.curve_vibrato_exit and args.vibrato_onset_ms != 260 else ""
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-vibonset{args.vibrato_onset_ms}{revision}/1",
                    vibratoOnsetMs=args.vibrato_onset_ms)
    if args.vibrato_depth not in (None, 100.):
        depth_id = str(args.vibrato_depth).replace(".", "p")
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-vibdepth{depth_id}/1",
                    vibratoDepthPercent=args.vibrato_depth)
    if phrase_depths:
        digest = hashlib.sha256(json.dumps(phrase_depths, sort_keys=True).encode()).hexdigest()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-phrasedepth{digest}/1",
                    phraseVibratoDepthPercent=phrase_depths)
    if phrase_onsets:
        digest = hashlib.sha256(json.dumps(phrase_onsets, sort_keys=True).encode()).hexdigest()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-phraseonset{digest}/1",
                    phraseVibratoOnsetMs=phrase_onsets)
    if phrase_rates:
        digest = hashlib.sha256(json.dumps(phrase_rates, sort_keys=True).encode()).hexdigest()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-phraserate{digest}/1",
                    phraseVibratoRateHz=phrase_rates)
    if phrase_phases:
        digest = hashlib.sha256(json.dumps(phrase_phases, sort_keys=True).encode()).hexdigest()
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-phrasephase{digest}/1",
                    phraseVibratoDegrees=phrase_phases)
    if args.vibrato_phase:
        phase_id = str(args.vibrato_phase).replace(".", "p")
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-vibphase{phase_id}/1",
                    vibratoPhaseDegrees=args.vibrato_phase)
    if args.vibrato_rate is not None:
        rate_id = str(args.vibrato_rate).replace(".", "p")
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+f"-vibrate{rate_id}/1",
                    vibratoRateHz=args.vibrato_rate)
    if args.evolving_vibrato:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-evolvingvib/1",
                    evolvingVibrato=True)
    if args.vibrato_join:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-vibjoin/1",
                    timing=dict(caps["timing"], lookaheadFrames=max(RATE*600//1000, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+vibrato-join/1"))
    if args.high_mid_recovery:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-highmidrecovery/1",
                    highMidRecovery=True)
    if args.held_slide_crest:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-heldslidecrest/1",
                    heldSlideCrest=True)
    if args.held_slide_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-heldslidelevel/1",
                    heldSlideLevel=True)
    if args.held_offset_slide:
        suffix = "-heldoffsetfade/1" if args.held_slide_level else "-heldoffsetslide/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+suffix,
                    heldOffsetSlide=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(SLIDE_FRAMES, caps["timing"]["lookaheadFrames"])))
    if args.wide_held_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-wideheldslide/1",
                    wideHeldSlide=True)
    if args.held_vibrato_ramp:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-heldvibramp/1",
                    heldVibratoRamp=True)
    if args.phrase_join:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-phrasejoin/1",
                    timing=dict(caps["timing"], lookaheadFrames=max(SWELL_FRAMES, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+phrase-join/1"))
    if args.rest_entry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-restentry/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+rest-entry/1"))
    if args.open_mid_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-openmidbalance/1",
                    openMidBalance=True)
    if args.open_relative:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-openrelative/1",
                    openRelative=True)
    if args.open_vowel_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-openvowelbalance/1",
                    openVowelBalance=True)
    if args.mid_vowel_step:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-midvowelstep/1",
                    midVowelStep=True)
    if args.mid_vowel_curve:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-midvowelcurve/1",
                    midVowelCurve=True)
    if args.mid_vowel_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-midvowelbalance/1",
                    midVowelBalance=True)
    if args.high_rest_n:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-highrestn/1",
                    highRestN=True)
    if args.rest_n_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-restnopening/1",
                    restNOpening=True, timing=dict(caps["timing"],lookaheadFrames=max(
                        RATE*46//1000,caps["timing"]["lookaheadFrames"])))
    if args.rest_m_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-restmopening/1",
                    restMOpening=True, timing=dict(caps["timing"],lookaheadFrames=max(
                        RATE*46//1000,caps["timing"]["lookaheadFrames"])))
    if args.rest_air_span:
        fmt = caps["range"]["stateFormat"].removesuffix("+rest-entry/1")
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-restairspan/1",
                    range=dict(caps["range"], stateFormat=fmt+"+rest-entry/2"))
    if args.ni_range:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nirange/1", niRange=True)
    if args.ni_bridge:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nibridge/1", niBridge=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(RATE*290//1000, caps["timing"]["lookaheadFrames"])))
    if args.n_fundamental:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nfundamental/1", nFundamental=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(RATE*160//1000, caps["timing"]["lookaheadFrames"])))
    if args.wide_m:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-widem/1", wideM=True)
    if args.descending_no:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-descno2/1",
                    descendingNo=True, noPressure=True)
    if args.m_closure:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-mclosure/1", mClosure=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(RATE*160//1000, caps["timing"]["lookaheadFrames"])))
    if args.linked_i:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-linkedi2/1", linkedI=True)
    if args.turn_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-turnbalance2/1", turnBalance=True)
    if args.vowel_turn:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-vowelturn3/1", vowelTurn=True)
    if args.back_crossing:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-backcrossing4/1", backCrossing=True)
    if args.wide_n_descent:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-widendescent/1", wideNDescent=True)
    if args.nu_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nurelease/1", nuRelease=True)
    if args.mu_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-murelease/1", muRelease=True)
    if args.mu_pole:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-mupole/1", muPole=True)
    if args.mi_recovery:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-mirecovery2/1",
                    miRecovery=True)
    if args.me_recovery:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-merecovery/1",
                    meRecovery=True)
    if args.rest_nasal_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-restnasalslide/1",
                    restNasalSlide=True)
    if args.close_tail:
        tail_id = "-closetail-ja/1" if "ɯ" in caps["supportedIPA"] else "-closetail/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+tail_id, closeTail=True)
    if args.smooth_cadence:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-smoothcadence/1", smoothCadence=True)
    if args.breath_tail:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-breathtail2/1", breathTail=True)
    if args.early_breath_tail:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-earlybreath/1",
                    earlyBreathTail=True)
    if args.medium_breath_tail:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-mediumtail/1",
                    mediumBreathTail=True)
    if args.rest_close_tail:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-restclosetail/1",
                    restCloseTail=True)
    if args.clear_rest_e:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-clearreste3/1", clearRestE=True)
    if args.falling_no:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-fallingno/1", fallingNo=True)
    if args.linked_no:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-linkedno/1", linkedNo=True)
    if args.ma_contrast:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-macontrast/1",
                    maContrast=True)
    if args.ma_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-marelease/1", maRelease=True)
    if args.na_attack:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-naattack2/1",
                    naAttack=True)
    if args.nasal_reentry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalreentry/1",
                    nasalReentry=True)
    if args.long_breath:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-longbreath/1", longBreath=True)
    if args.rest_dynamics:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-restdynamics/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+rest-dynamics/1"))
    if args.tap_r:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-tap-r/1",
                    supportedIPA=[*caps["supportedIPA"], "ɾ"],
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+tap-r/1"))
    if args.trill_r:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-trill-r/1",
                    supportedIPA=[*caps["supportedIPA"], "r"], trillMinimumFrames=RATE*48//1000,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+trill-r/1"))
    if args.trill_curve:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-trillcurve/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+trill-curve/1"))
    if args.brief_vowel_s and not args.short_vowel_s:
        parser.error("--brief-vowel-s requires --short-vowel-s")
    if args.short_vowel_s and not args.gap_s_join:
        parser.error("--short-vowel-s requires --gap-s-join")
    if args.gap_s_join and not args.gap_s_rise:
        parser.error("--gap-s-join requires --gap-s-rise")
    if args.gap_s_rise and not args.short_s_rise:
        parser.error("--gap-s-rise requires --short-s-rise")
    if args.short_s_rise and not args.isolated_s_rise:
        parser.error("--short-s-rise requires --isolated-s-rise")
    if args.isolated_s_rise:
        if not args.glottal:
            parser.error("--isolated-s-rise requires --glottal")
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-isolatedsrise/1",
                    isolatedSRise=True)
        if args.short_s_rise:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-shortrise/1",
                        shortSRise=True)
        if args.gap_s_rise:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-gaprise/1",
                        range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+gap-s-rise/1"))
    if args.gap_s_join:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-gapjoin/1",
                    gapSJoin=True)
        if args.short_vowel_s:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-shortvs/1",
                        shortVowelS=True)
            if args.brief_vowel_s:
                caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefvs/1",
                            briefVowelS=True)
    if args.trill_contrast:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-contrast/1",
                    trillContrast=True)
    if args.tap_smooth:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-tapsmooth3/1", tapLevel=True,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+tap-smooth/1"))
    if args.tap_curve:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-tapcurve/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+tap-curve/1"))
    if args.tap_approach:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-tapapproach/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+tap-approach/1"))
    if args.tap_bridge:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-tapbridge/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+tap-bridge/1"))
    if args.tap_ending:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-tapending/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+tap-ending/1"))
    if args.tap_carry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-tapcarry/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+tap-carry/1"))
    if args.nasal_curve:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-nasalcurve5-restpitch/1",
                    nasalCycleLevel=True,
                    nasalRestPitch=True, wideNasalSlide=True, fullShortNasalSlide=True, briefNasalLevel=True,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+nasal-curve/2"))
    if args.z_curve:
        version = 3 if args.z_anticipation else 1
        engine = "-zanticipation2/1" if args.z_anticipation else "-zcurve2/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+engine,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + f"+z-curve/{version}"))
    if args.voiced_smooth:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-voicedsmooth/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+voiced-smooth/1"))
    if args.friction_clock:
        suffix = "-frictionclock2/1" if args.fricative_sh else "-frictionclock/1"
        if args.fricative_sh:
            caps = dict(caps, shFrictionClock=True)
        if args.affricate_ts or args.affricate_tch:
            caps = dict(caps, affricateClock=True)
            suffix = suffix.removesuffix("/1") + "-affclock/1"
        if args.bilabial_p or args.alveolar_t or args.velar_k:
            caps = dict(caps, stopClock=True)
            suffix = suffix.removesuffix("/1") + "-stopclock/1"
        if args.bilabial_b or args.alveolar_d or args.velar_g:
            caps = dict(caps, voicedBurstClock=True, voicedAirClock=True)
            suffix = suffix.removesuffix("/1") + "-vburst2/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+friction-clock/1"))
    if args.jet_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-jetbalance/1", jetBalance=True)
    if args.phrase_air:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-phraseair/1", phraseAir=True)
    if args.breath_variation:
        suffix = "-breathvariation2/1" if args.long_breath else "-breathvariation/1"
        if args.long_breath:
            caps = dict(caps, glottalAirClock=True)
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+breath-variation/1"))
    if args.reentry_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-reentryslide/1",
                    timing=dict(caps["timing"], lookaheadFrames=max(REENTRY_HALF, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+reentry-slide/1"))
    if args.reattack_core:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-repeatcore6/1",
                    reattackCore=True, reattackVowelCore=True, shortFallLanding=True)
    if args.brief_light:
        caps = dict(caps, engineId=caps["engineId"]+"-brieflight/1", briefLight=True)
    if args.brief_reattack:
        version = "3" if args.quick_level else ("2" if args.quick_light else "1")
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefrepeat/"+version,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+brief-reattack/"+version))
        if args.quick_light:
            caps = dict(caps, engineId=caps["engineId"]+"-quicklight/1",quickLight=True)
    if args.quick_level:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"]+"-quicklevel/1",quickLevel=True,
                    timing=dict(caps["timing"],lookaheadFrames=ahead+RATE*9//1000))
    if args.cycle_release:
        caps = dict(caps, engineId=caps["engineId"]+"-cycles/1",cycleRelease=True)
        if args.cycle_release in ("balanced","vowel"):
            caps = dict(caps, engineId=caps["engineId"][:-1]+"2",balancedCycles=True)
            if args.cycle_release=="vowel":
                caps = dict(caps,engineId=caps["engineId"][:-1]+"3",vowelRelease=True)
    if args.quick_recovery:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"]+"-recovery/1",quickRecovery=True,
                    timing=dict(caps["timing"],lookaheadFrames=ahead+RATE*32//1000))
    if args.slide_landing:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-slidelanding/1", slideLanding=True)
    if args.wide_reentry_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-wideslide/1",
                    wideReentrySlide=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(2*REENTRY_HALF, caps["timing"]["lookaheadFrames"])))
    if args.vowel_blend:
        suffix = "-vowelblend2/1" if args.close_join else "-vowelblend/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+vowel-blend/1"))
    if args.palatal_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-opening/1",
                    palatalOpening=True)
    if args.palatal_flow:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-flow/1",
                    palatalFlow=True)
    if args.palatal_i_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-palatalilevel2/1",
                    palatalILevel=True)
    if args.palatal_rise:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-palatalrise/1",
                    palatalRise=True)
    if args.linked_palatal:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-linkedpalatal/1",
                    linkedPalatal=True)
    if args.k_burst_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-kburstbalance/1",
                    kBurstBalance=True)
    if args.t_burst_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-tburstbalance/1",
                    tBurstBalance=True)
    if args.release_bridge:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-releasebridge/1",
                    releaseBridge=True)
    if args.air_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-airlevel/1",
                    airLevel=True)
    if args.quick_voicing:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-quickvoice/1",
                    quickVoicing=True)
    if args.stop_vowel_core:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-stopvowelcore/1",
                    stopVowelCore=True)
    if args.vowel_core:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-vowelcore2/1",
                    vowelCore=True)
    if args.brief_nucleus:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefnucleus2/1",
                    briefNucleus=True, linkedNuclei=True)
    if args.brief_overlap:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-briefoverlap/1",
                    briefOverlap=True)
    if args.rounded_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-roundedlevel/1",
                    roundedLevel=True)
    if args.vowel_rise:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-vowelrise/1", vowelRise=True)
    if args.sweep_level:
        ahead=max(40*RATE//1000,caps["timing"]["lookaheadFrames"])
        caps=dict(caps,engineId=caps["engineId"].removesuffix("/1")+"-sweeplevel/1",
                  timing=dict(caps["timing"],lookaheadFrames=ahead),sweepLevel=True)
    if args.curved_vowel_core:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-curvedvowelcore/1",
                    curvedVowelCore=True)
    if args.keep_vowel_attack:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-keepattack/1",
                    keepVowelAttack=True)
    if args.curved_vowel_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-curvedvowellevel/1",
                    curvedVowelLevel=True)
    if args.tuned_vowel_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-tunedvowellevel/1",
                    tunedVowelLevel=True)
    if args.vowel_level:
        suffix = "-vowellevel4/1" if args.syllable_slide else "-vowellevel/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+suffix, vowelLevel=True)
        if args.syllable_slide:
            caps["vowelSlideLevel"] = True
            if not args.close_join:
                # Keep the existing close-vowel handoff independent. Plain
                # vowels can use the same duration ramp without that filter.
                caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-shortslide2/1",
                            shortVowelSlide=True, quickVowelSlide=True)
                if not (args.vowel_core or args.short_vowels):
                    caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-quickcore2-shortoi2/1",
                                quickVowelCore=True, earlyVowelCore=True, shortOI=True, shortOIBalance=True)
    if args.short_vowels:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-shortvowels/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+short-vowels/1"))
    if args.alveolar_d:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-alveolar-d/1",
                    supportedIPA=[*caps["supportedIPA"], "d"],
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+alveolar-d/1"))
    if args.velar_g:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-velar-g2/1", velarSupport=True,
                    supportedIPA=[*caps["supportedIPA"], "ɡ"],
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+velar-g/1"))
    if args.bilabial_b:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-bilabial-b/1",
                    supportedIPA=[*caps["supportedIPA"], "b"],
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+bilabial-b/1"))
    if args.b_opening:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-bopening/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+b-opening/1"))
    if args.glide_j or args.glide_w:
        phones = [s for s in "jw" if getattr(args, "glide_"+s)]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-glide-" + "".join(phones) + "/1",
                    supportedIPA=[*caps["supportedIPA"], *phones],
                    timing=dict(caps["timing"], lookaheadFrames=max(SEMIVOWEL_FRAMES, caps["timing"]["lookaheadFrames"])),
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+semivowels/1"))
    if args.glide_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-glidebalance/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+glide-balance/1"))
    if args.mora_stop:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-morastop/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+mora-stop/1"))
    if args.carry_resonance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-carryres/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+carry-resonance/1"))
    if args.low_carry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-lowcarry/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+low-carry/1"))
    if args.upper_carry:
        version = "2" if args.deep_carry else "1"
        suffix = "-uppercarry2/1" if args.deep_carry else "-uppercarry/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"] + "+upper-carry/"+version))
    if args.carry_detail:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-detail/1", carryDetail=True)
    if args.carry_focus:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-carryfocus/1",
                    carryFocus=True)
    if args.carry_balance:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-carrybalance/1",
                    carryBalance=True)
    if args.vibrato_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-viblevel/1")
    if args.s_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-srelease2/1",
                    sRelease=True, sReleaseBalance=True)
    if args.s_tract_bridge:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-stract/1",
                    sTractBridge=True)
    if args.held_release:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-heldrelease2/1",
                    heldRelease=True)
    if args.clear_final_e:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-cleare4/1",
                    clearFinalE=True)
    if args.phrase_contour:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-contour/1",
                    phraseContour=True)
    if args.s_inflection:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-sinflection/1", sInflection=True)
    if args.brief_s:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefs/1", briefS=True)
    if args.sibilant and args.soft_s:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-linked/1", linkedS=True)
    if args.sibilant:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-sibilant/1")
    if args.close_support:
        suffix = "-closesupport3/1" if args.rest_entry else "-closesupport2/1"
        if args.rest_entry:
            caps = dict(caps, voicedEntry=True)
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix, closeSupport=True)
    if args.front_i:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-fronti/1", frontI=True)
    if args.upper_i:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-upperi/1", upperI=True)
    if args.short_close_support:
        suffix = "-shortclose2/1" if args.close_join else "-shortclose/1"
        if args.close_join and args.vowel_blend:
            suffix = "-shortclose3/1"
            caps = dict(caps, gradedCloseBlend=True)
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix,
                    shortCloseSupport=True)
        if args.close_join:
            caps["shortHandoff"] = True
        if args.vowel_core:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefcore/1",
                        briefCoreSupport=True)
            if args.close_join:
                caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefjoin/1",
                            briefCoreJoin=True)
                if args.syllable_slide:
                    caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-frontslide/1",
                                briefFrontSlide=True)
                caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-backjoin/1",
                            backVowelJoin=True)
                if args.syllable_slide:
                    caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-backslide/1",
                                briefBackSlide=True)
                    caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-arrival/1",
                                backArrival=True)
                    caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-exitramp/1",
                                exitRamp=True)
    if args.close_reattack:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-closereattack/1",
                    closeReattack=True)
    if args.reattack_support:
        suffix = "-repeatresslide/1" if args.reentry_slide else "-repeatres/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+suffix, reattackSupport=True)
        if args.reentry_slide:
            caps["reattackSlideSupport"] = True
    if args.curve_join:
        suffix = "-curveblend5/1" if args.vowel_blend else "-curvejoin5/1"
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + suffix,
                    curveJoin=True, plainHold=True, plainVowel=True)
    if args.close_join:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=max(RATE//10, ahead)))
    if args.vowel_arrival:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-vowelarrival3/1",
                    vowelArrival=True)
    if args.carry_arrival:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-carryarrival/1",
                    carryArrival=True)
    if args.high_vowel_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-highvowellevel2/1",
                    riseLevel=True, riseDetail=True)
    if args.rising_carry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-risingcarry/1",
                    risingCarry=True)
    if args.falling_carry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-fallingcarry/1",
                    fallingCarry=True)
    if args.rising_carry or args.falling_carry:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=max(SLIDE_FRAMES, ahead)))
    if args.low_air_flow:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-lowairflow/1",
                    lowAirFlow=True)
    if args.air_onset_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-aironset/1",
                    airOnsetLevel=True)
    if args.brief_lip:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-brieflip/1", briefLip=True)
    if args.brief_h:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefh/1", briefH=True)
    if args.long_air_blend:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-longair3/1",
                    longAirBlend=True)
    if args.air_handoff:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-airhandoff/1",
                    airHandoff=True)
    if args.air_valley:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-airvalley2/1",
                    airValley=True)
    if args.brief_entry:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefentry/1",
                    briefEntry=True)
    if args.settle_entry:
        # The last body sample has its own forward dependencies.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-settleentry/1",
                    settleEntry=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*80//1000))
    if args.syllable_balance:
        # Include the vowel's own dependencies without lengthening its glide.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-syllablelevel/1",
                    syllableBalance=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*200//1000))
    if args.s_flow:
        # Allow 1 ms to the next anchor, 10 ms for energy and 6 ms for the release guard.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-sflow/1",
                    sFlow=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*17//1000))
    if args.bent_air_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-bentairlevel/1",
                    bentAirLevel=True)
    if args.bent_sustain:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-bentsustain2/1",
                    bentSustain=True)
    if args.short_air_level:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-shortairlevel/1",
                    shortAirLevel=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*105//1000))
    if args.s_sustain:
        # Measure up to 160 ms into the same vowel. Preserve its blend horizon.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-ssustain/1",
                    sSustain=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*160//1000))
    if args.s_onset_level and args.brief_s:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefsonset/1",
                    briefSOnset=True)
    if args.s_onset_level:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-sonsetlevel/1",
                    sOnsetLevel=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*10//1000))
    if args.s_attack_balance:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-sattack/1",
                    sAttackBalance=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=max(ahead+RATE*40//1000, RATE*60//1000)))
    if args.clarify_e:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-clarifye2/1",
                    clarifyE=True, eHarmonics=True)
    if args.bent_s_attack:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-bentsattack2/1",
                    bentSAttack=True)
    if args.s_rise_control:
        # Duration weighting saturates at 40 ms. The signal measurement
        # itself uses the same first 10 ms as s-onset-level.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-srise/1",
                    sRiseControl=True, timing=dict(caps["timing"], lookaheadFrames=max(ahead, RATE*40//1000)))
    if args.s_release:
        # The last 6 ms of s can depend on the next 3 ms and the incoming
        # vowel's own lookahead. Keep the actual vowel blend length fixed.
        ahead = caps["timing"]["lookaheadFrames"]
        # The opening strength also reads up to 40 ms of vowel duration.
        horizon = max(ahead+RATE*9//1000, RATE*46//1000 if args.s_tract_bridge else 0)
        caps = dict(caps, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=horizon))
    if args.tap_release:
        # The earliest corrected sample precedes the body reference end by 60 ms.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-taprelease/1",
                    tapRelease=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*60//1000))
    if args.tap_entry:
        # Extend the 60 ms tap release dependency to at most 150 + 50 ms.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-tapentry/1",
                    tapEntry=True, timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*140//1000))
    if args.tap_approach:
        # The last sample of the outgoing vowel contributes to the cut
        # applied 16 ms earlier. Preserve its original blend duration.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*16//1000))
    if args.tap_bridge:
        # Allow the first corrected frame to depend on up to 60 ms of
        # pre-contact PCM, without changing the tract blend.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*60//1000))
    if args.b_opening:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*60//1000))
    if args.brief_b_support:
        # The peak guard reads up to 80 ms, 20 ms past the /b/ opening probe.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-briefbsupport/1",
                    briefBSupport=True, timing=dict(caps["timing"], lookaheadFrames=ahead+RATE//50))
    if args.periodic_i:
        ahead = caps["timing"]["lookaheadFrames"]
        reserved = 80 if args.brief_b_support else 60 if args.b_opening else 0
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-periodici/1",
                    periodicI=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*(80-reserved)//1000))
        if args.air_level:
            caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-airibalance/1",
                        airIBalance=True)
    if args.rest_entry_level:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-restlevel/1",
                    restEntryLevel=True, vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*105//1000))
    # Earlier combined engines lost the s filter whenever another option
    # followed its ID suffix. Keep their cached PCM distinct and preserve
    # the legacy standalone identifier and checkpoint layout.
    if args.sibilant and not caps["engineId"].endswith("-sibilant/1"):
        caps = dict(caps, shapedS=True, engineId=caps["engineId"].replace("-sibilant-", "-sibilant2-"))
    if args.sibilant and args.close_support:
        caps = dict(caps, sEntry=True, sResonance=True,
                    engineId=caps["engineId"].removesuffix("/1") + "-sentry2/1")
    if args.fricative_sh and args.close_support:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1") + "-shentry/1")
    if args.fricative_level:
        caps = dict(caps, fricativeLevel=True,
                    engineId=caps["engineId"].removesuffix("/1") + "-friclevel/1")
    if args.nasal_core:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalcore3/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+nasal-core/1"))
    if args.nu_onset:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nuonset/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"].removesuffix(
                        "+nasal-core/1")+"+nasal-core/2"))
    if args.unrounded_join:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-unroundedjoin/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"].removesuffix(
                        "+nasal-core/2")+"+nasal-core/3"))
    if args.phrase_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-phraselevel/1",
                    phraseLevel=True)
    if args.curved_oi_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-oilevel3/1",
                    curvedOILevel=True, longOILevel=True, longOIRecovery=True,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+oilevel/1"))
    if args.ei_level:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-eilevel/1", eiLevel=True)
    if args.nasal_body:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nbody/1", nasalBody=True,
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+nbody/1"))
    if args.clarify_e:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, timing=dict(caps["timing"], lookaheadFrames=max(ahead, RATE*320//1000)))
    if args.tap_arrival:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-taparrival2/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+tap-arrival/1"),
                    vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*74//1000))
    if args.phrase_v5:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-phrasearc/1", phraseArc=True)
    if args.close_phrases:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-closephrases/1",
                    closePhrases=True)
    if args.pickup_slide:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-pickupslide/1", pickupSlide=True)
    # The three transitions share one checkpoint byte and one lookahead.
    arrivals = [name for name, enabled in (("mi", args.mi_arrival), ("ma", args.ma_arrival),
                                           ("no", args.no_arrival)) if enabled]
    if arrivals:
        engine = "".join(f"-{name}arrival" for name in arrivals)
        state = "".join(f"+{name}-arrival/1" for name in arrivals)
        ahead = caps["timing"]["lookaheadFrames"]+RATE*88//1000
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+engine+"/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+state),
                    timing=dict(caps["timing"], lookaheadFrames=ahead))
    if args.nasal_slope:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalslope/1", nasalSlope=True)
    if args.nasal_crossing:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalcrossing/1", nasalCrossing=True)
    if args.nasal_crossing_v2:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalcrossing/2",
                    nasalCrossing=True, timedNasalCrossing=True)
    if args.nasal_crossing_v3:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-nasalcrossing/3",
                    nasalCrossing=True, timedNasalCrossing=True, longNasalCrossing=True)
    if args.open_release:
        caps = dict(caps, engineId=caps["engineId"]+"-openrelease/1", openRelease=True)
    if args.open_bridge:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-openbridge/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+open-bridge/1"))
    if args.stop_closure:
        caps = dict(caps, engineId=caps["engineId"]+"-stopclosure/1", stopClosure=True)
    if args.voiced_rise:
        caps = dict(caps, engineId=caps["engineId"]+"-voicedrise/2", voicedRise=True, gradualRise=True)
    if args.ei_bridge:
        caps = dict(caps, engineId=caps["engineId"]+"-eibridge/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+ei-bridge/1"))
    if args.timed_vibrato:
        caps = dict(caps, engineId=caps["engineId"]+"-timedvib/1", timedVibrato=True,
                    timing=dict(caps["timing"], lookaheadFrames=max(caps["timing"]["lookaheadFrames"],
                                                                     RATE*1200//1000)))
    if args.portamento_balance:
        caps = dict(caps, engineId=caps["engineId"]+"-portamentolevel/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+portamento-level/1"))
    if args.s_curve_tract:
        caps = dict(caps, engineId=caps["engineId"]+"-scurvetract/1", sCurveTract=True)
    if args.s_curve_ease:
        caps = dict(caps, engineId=caps["engineId"]+"-scurveease/1", sCurveEase=True)
    if args.short_s_curve:
        caps = dict(caps, engineId=caps["engineId"]+"-shortscurve/1", shortSCurve=True)
    if args.short_u_resonance:
        caps = dict(caps, engineId=caps["engineId"]+"-shortures/1", shortUResonance=True)
    if args.short_u_balance:
        caps = dict(caps, engineId=caps["engineId"]+"-shortubalance/1", shortUBalance=True)
    if args.s_cycle_bend:
        caps = dict(caps, engineId=caps["engineId"]+"-scyclebend3/1", sCycleBend=True)
    if args.s_cycle_rise:
        caps = dict(caps, engineId=caps["engineId"]+"-scyclerise/1", sCycleRise=True)
    if args.s_voicing_ease:
        caps = dict(caps, engineId=caps["engineId"]+"-svoicing/1", sVoicingEase=True)
    if args.brief_s_join:
        caps = dict(caps, engineId=caps["engineId"]+"-briefsjoin/1", briefSJoin=True)
    if args.open_s_release:
        caps = dict(caps, engineId=caps["engineId"]+"-opensrelease/1", openSRelease=True)
    if args.linked_s_release:
        # The earliest changed sample is 6 ms before the consonant. Its
        # duration gate reads 12 ms, and its first 3 ms may have lookahead.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"]+"-linkedsrelease2/1", linkedSRelease=True,
                    timing=dict(caps["timing"],lookaheadFrames=max(RATE*18//1000,ahead+RATE*9//1000)))
    if args.low_i_body:
        caps = dict(caps, engineId=caps["engineId"]+"-lowibody/1", lowIBody=True)
    if args.bend_i_body:
        caps = dict(caps, engineId=caps["engineId"]+"-bendibody/1", bendIBody=True)
    if args.brief_mi_closure:
        # A closure under 65 ms depends on up to 90 ms of the next vowel.
        ahead = max(caps["timing"]["lookaheadFrames"], RATE*155//1000)
        caps = dict(caps, engineId=caps["engineId"]+"-briefmi/1", briefMiClosure=True,
                    timing=dict(caps["timing"], lookaheadFrames=ahead))
    if args.extend_mi_closure:
        ahead = max(caps["timing"]["lookaheadFrames"], RATE*205//1000)
        caps = dict(caps, engineId=caps["engineId"]+"-extendmi/1", extendMiClosure=True,
                    timing=dict(caps["timing"], lookaheadFrames=ahead))
    if args.slide_mi_closure:
        caps = dict(caps, engineId=caps["engineId"]+"-slidemi/1", slideMiClosure=True)
    if args.long_falling_no:
        caps = dict(caps, engineId=caps["engineId"]+"-longfallingno/1", longFallingNo=True)
    if args.upper_o:
        caps = dict(caps, engineId=caps["engineId"]+"-uppero/1", upperO=True)
    if args.gap_nasal_power:
        caps = dict(caps, engineId=caps["engineId"]+"-gapnasalpower/1", gapNasalPower=True)
    if args.gap_nasal_glide:
        caps = dict(caps, engineId=caps["engineId"]+"-gapnasalglide/1", gapNasalGlide=True)
    if args.gap_nasal_rise:
        caps = dict(caps, engineId=caps["engineId"]+"-gapnasalrise/1", gapNasalRise=True)
    if args.gap_nasal_onset:
        caps = dict(caps, engineId=caps["engineId"]+"-gapnasalonset/1", gapNasalOnset=True)
    if args.upper_no:
        caps = dict(caps, engineId=caps["engineId"]+"-upperno/1", upperNo=True)
    if args.low_no_balance:
        caps = dict(caps, engineId=caps["engineId"]+"-lownobalance/1", lowNoBalance=True)
    if args.s_entry_envelope:
        # The reference window reads 45 ms of already shaped PCM. Preserve
        # the tract transition time and include its input dependencies.
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps,engineId=caps["engineId"]+"-sentryenvelope/1", sEntryEnvelope=True,
                    vowelLookaheadFrames=caps.get("vowelLookaheadFrames",ahead),
                    timing=dict(caps["timing"],lookaheadFrames=max(RATE*65//1000,ahead+RATE*45//1000)))
    if args.nasal_link_level:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps,engineId=caps["engineId"]+"-nasallink/1", nasalLinkLevel=True,
                    vowelLookaheadFrames=caps.get("vowelLookaheadFrames",ahead),
                    range=dict(caps["range"],stateFormat=caps["range"]["stateFormat"]+"+nasal-link/1"),
                    timing=dict(caps["timing"],lookaheadFrames=ahead+RATE*44//1000))
    if args.upper_nasal_link:
        caps = dict(caps,engineId=caps["engineId"]+"-uppernasal/1",upperNasalLink=True)
    if args.nasal_release:
        caps = dict(caps,engineId=caps["engineId"]+"-nasalrelease/1",nasalRelease=True)
    if args.i_resonance:
        caps = dict(caps,engineId=caps["engineId"]+"-iresonance/1",iResonance=True)
    if args.brief_i_resonance:
        caps = dict(caps,engineId=caps["engineId"]+"-briefiresonance/1",briefIResonance=True)
    if args.i_nasal_link:
        caps = dict(caps,engineId=caps["engineId"]+"-inasallink/1",iNasalLink=True)
    if args.nasal_period:
        caps = dict(caps,engineId=caps["engineId"]+"-nasalperiod/1",nasalPeriod=True)
    if args.wide_nasal_period:
        caps = dict(caps,engineId=caps["engineId"]+"-widenasalperiod/1",wideNasalPeriod=True)
    if args.nasal_phase_lead:
        caps = dict(caps,engineId=caps["engineId"]+"-nasalphaselead/1",nasalPhaseLead=True)
    if args.linked_i_body:
        fmt = caps["range"]["stateFormat"]
        if fmt.count("+nasal-core/3")!=1:
            parser.error("--linked-i-body requires nasal-core/3")
        caps = dict(caps,engineId=caps["engineId"]+"-linkedibody/1",linkedIBody=True,
                    range=dict(caps["range"],stateFormat=fmt.replace("+nasal-core/3","+nasal-core/4")))
    if args.gap_i_body:
        fmt = caps["range"]["stateFormat"].replace("+nasal-core/4","+nasal-core/5")
        caps = dict(caps,engineId=caps["engineId"]+"-gapibody/1",gapIBody=True,
                    range=dict(caps["range"],stateFormat=fmt))
    if args.step_i_entry:
        fmt = caps["range"]["stateFormat"].replace("+nasal-core/5","+nasal-core/6")
        caps = dict(caps,engineId=caps["engineId"]+"-stepientry/1",stepIEntry=True,
                    range=dict(caps["range"],stateFormat=fmt))
    if args.falling_vowel_entry:
        fmt = caps["range"]["stateFormat"].replace("+nasal-core/6","+nasal-core/7")
        caps = dict(caps,engineId=caps["engineId"]+"-fallingvowel/1",fallingVowelEntry=True,
                    range=dict(caps["range"],stateFormat=fmt))
    if args.settled_release:
        caps = dict(caps,engineId=caps["engineId"]+"-settledrelease/1",settledRelease=True)
    if args.pickup_mi:
        caps = dict(caps, engineId=caps["engineId"]+"-pickupmi/1", pickupMi=True)
    if args.smooth_pickup_mi:
        caps = dict(caps, engineId=caps["engineId"]+"-smoothpickupmi/1", smoothPickupMi=True)
    if args.upper_mi_body:
        caps = dict(caps, engineId=caps["engineId"]+"-uppermibody/1", upperMiBody=True)
    if args.tap_opening:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"]+"-tapopening/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+tap-opening/1"),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*59//1000))
    if args.short_tap_opening:
        caps = dict(caps, engineId=caps["engineId"]+"-shorttapopening/1", shortTapOpening=True)
    if args.upper_rest_e:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"]+"-upperreste/3", upperRestE=True,
                    vowelLookaheadFrames=caps.get("vowelLookaheadFrames", ahead),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*90//1000))
    if args.s_vowel_crest:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps,engineId=caps["engineId"]+"-svowelcrest/1",sVowelCrest=True,
                    vowelLookaheadFrames=caps.get("vowelLookaheadFrames",ahead),
                    timing=dict(caps["timing"],lookaheadFrames=ahead+RATE*80//1000))
    if args.s_i_rise:
        caps = dict(caps,engineId=caps["engineId"]+"-sirise/1",sIRise=True)
    if args.s_i_entry:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps,engineId=caps["engineId"]+"-sientry/2",sIEntry=True,
                    vowelLookaheadFrames=caps.get("vowelLookaheadFrames",ahead),
                    timing=dict(caps["timing"],lookaheadFrames=ahead+RATE*80//1000))
    if args.brief_tap_bridge:
        caps = dict(caps,engineId=caps["engineId"]+"-brieftapbridge/1",briefTapBridge=True)
    if args.full_tap_slide:
        caps = dict(caps,engineId=caps["engineId"]+"-fulltapslide/1",fullTapSlide=True)
    if args.wide_tap_slide:
        caps = dict(caps,engineId=caps["engineId"]+"-widetapslide/1",wideTapSlide=True)
    if args.tap_fall:
        ahead = caps["timing"]["lookaheadFrames"]
        caps = dict(caps, engineId=caps["engineId"]+"-tapfall/1",
                    range=dict(caps["range"], stateFormat=caps["range"]["stateFormat"]+"+tap-fall/1"),
                    timing=dict(caps["timing"], lookaheadFrames=ahead+RATE*120//1000))
    if args.tap_fall_decay:
        caps = dict(caps, engineId=caps["engineId"]+"-tapfalldecay/1", tapFallDecay=True)
    if args.sweep_level in ("joined","supported","bridge","adaptive"):
        version = "1" if args.sweep_level=="joined" else "2"
        caps=dict(caps,engineId=caps["engineId"]+"-sweepjoin/"+version,
                  range=dict(caps["range"],stateFormat=caps["range"]["stateFormat"]+"+sweep-join/"+version))
    if args.sweep_level in ("bridge","adaptive"):
        caps=dict(caps,engineId=caps["engineId"]+"-sweepbridge/1",sweepBridge=True)
    if args.sweep_level=="adaptive":
        caps=dict(caps,engineId=caps["engineId"]+"-sweepfall/1",sweepFall=True)
    if args.singer_binding and args.voicebank is None:
        if not args.singer:
            parser.error("--singer-binding requires --singer")
        profile_bytes = json.dumps(vowels,sort_keys=True,ensure_ascii=False,
                                   separators=(",",":"),allow_nan=False).encode()
        identity = dict(id=args.singer,version="1",sha256=hashlib.sha256(profile_bytes).hexdigest())
        caps = dict(caps,singerBinding=dict(format="offline-singer/1",singer=identity,
                                            model=None,voicebank=None))
    if args.s_bend_level and not args.s_vowel_level:
        parser.error("--s-bend-level requires --s-vowel-level")
    if args.score_vibrato_level and caps["engineId"] != "glottal-formants-file/1":
        parser.error("--score-vibrato-level requires the plain glottal voicebank route")
    if args.s_vowel_level and not args.short_s_air:
        parser.error("--s-vowel-level requires --short-s-air")
    if args.short_s_air and not args.s_air_overlap:
        parser.error("--short-s-air requires --s-air-overlap")
    if args.s_air_overlap:
        if caps["engineId"] != "glottal-formants-file/1":
            parser.error("--s-air-overlap requires the plain glottal voicebank route")
        caps = dict(caps, engineId="glottal-formants-file-sair/1", sAirOverlap=True,
                    range=dict(caps["range"],stateFormat="glottal-state-le+sair/1"))
        if args.short_s_air:
            caps = dict(caps, engineId="glottal-formants-file-sair/2", shortSAir=True,
                        range=dict(caps["range"],stateFormat="glottal-state-le+sair/2"))
            if args.s_vowel_level:
                caps = dict(caps, engineId="glottal-formants-file-sair-level/1", sVowelLevel=True)
                if args.s_bend_level:
                    caps = dict(caps, engineId="glottal-formants-file-sair-bend/3", sBendLevel=True)
    if args.score_vibrato_level:
        caps = dict(caps,engineId=caps["engineId"]+"+score-vib/4",scoreVibratoLevel=True)
    if args.lip_join:
        caps = dict(caps, engineId=caps["engineId"].removesuffix("/1")+"-lipjoin/1",
                    range=dict(caps["range"],stateFormat=caps["range"]["stateFormat"]+"+lip-join/1"))
    if args.s_i_cycle_crest:
        caps = dict(caps, engineId=caps["engineId"]+"-sicyclecrest/1", sICycleCrest=True)
    if args.s_i_bend_crest:
        caps = dict(caps, engineId=caps["engineId"]+"-sibendcrest/1", sIBendCrest=True)
    if args.s_i_offset_crest:
        caps = dict(caps, engineId=caps["engineId"]+"-sioffsetcrest/1", sIOffsetCrest=True)
    if args.s_flat_entry:
        caps = dict(caps, engineId=caps["engineId"]+"-sflatentry/2",
                    sFlatEntry=True, sShortFlatEntry=True)
    if args.rest_s_phase:
        caps = dict(caps, engineId=caps["engineId"]+"-restsphase/1", restSPhase=True)
    if args.rest_s_air_clock:
        caps = dict(caps, engineId=caps["engineId"]+"-restsairclock/1", restSAirClock=True)
    if args.quiet_closure:
        if not args.glottal:
            parser.error("--quiet-closure requires --glottal")
        caps = dict(caps, quietClosure=True, engineId=caps["engineId"]+"-quietclosure/1")
    if args.smooth_tail_end:
        caps = dict(caps, smoothTailEnd=True, engineId=caps["engineId"]+"-smoothtailend/1")
    if args.final_rest_resize:
        if not args.rest_boundary_resume:
            parser.error("--final-rest-resize requires --rest-boundary-resume")
        caps = dict(caps, finalRestResize="isolated-vowel/1", engineId=caps["engineId"]+"-restresize/1")
    if args.spread_vowel_level:
        caps = dict(caps, spreadVowelLevel=True, engineId=caps["engineId"]+"-spreadlevel/1")
    if args.guard_vowel_level:
        if not args.spread_vowel_level:
            parser.error("--guard-vowel-level requires --spread-vowel-level")
        caps = dict(caps, guardVowelLevel=True, engineId=caps["engineId"]+"-guardlevel/1")
    if args.short_guard_ramp:
        if not (args.guard_vowel_level and args.short_vowels):
            parser.error("--short-guard-ramp requires --guard-vowel-level and --short-vowels")
        caps = dict(caps, shortGuardRamp=True, engineId=caps["engineId"]+"-shortguard/1")
    if args.linked_vowel_core:
        if not (args.keep_vowel_attack and args.curve_join):
            parser.error("--linked-vowel-core requires --keep-vowel-attack and --curve-join")
        caps = dict(caps, linkedVowelCore=True, engineId=caps["engineId"]+"-linkedcore/1")
    if args.late_linked_core:
        if not args.linked_vowel_core:
            parser.error("--late-linked-core requires --linked-vowel-core")
        caps = dict(caps, lateLinkedCore=True, engineId=caps["engineId"]+"-latecore/1")
    if args.local_late_core:
        if not args.late_linked_core:
            parser.error("--local-late-core requires --late-linked-core")
        caps = dict(caps, localLateCore=True, engineId=caps["engineId"]+"-localcore/1")
    if args.gate_s_release:
        if not args.glottal or caps["timing"]["lookaheadFrames"] < RATE*30//1000:
            parser.error("--gate-s-release requires --glottal with at least 30 ms lookahead")
        caps = dict(caps, gateSRelease=True, engineId=caps["engineId"]+"-gatesrelease/1")
    if args.cycle_s_release:
        if not args.gate_s_release:
            parser.error("--cycle-s-release requires --gate-s-release")
        caps = dict(caps, cycleSRelease=True, engineId=caps["engineId"]+"-cyclesrelease/1")
    if args.s_gate:
        if not args.gate_s_release or args.cycle_s_release:
            parser.error("--s-gate requires --gate-s-release without --cycle-s-release")
        plan = {}
        for entry in args.s_gate:
            key,sep,mode = entry.rpartition("=")
            if not key or key in plan or mode not in ("off","gate","cycle"):
                parser.error("expected distinct --s-gate EVENT=off|gate|cycle")
            plan[key] = mode
        tag = hashlib.sha256(json.dumps(plan,sort_keys=True).encode()).hexdigest()
        caps = dict(caps, sGatePlan=plan, engineId=caps["engineId"]+"-sgate/1-"+tag)
    if args.final_rest_pitch:
        if not args.final_rest_resize:
            parser.error("--final-rest-pitch requires --final-rest-resize")
        caps = dict(caps, finalRestPitch="note-cents/1", engineId=caps["engineId"]+"-restpitch/1")
    if args.smooth_pickup_s and args.anchor_pickup_s:
        parser.error("select one pickup clock")
    if args.smooth_pickup_s:
        if not args.glottal:
            parser.error("--smooth-pickup-s requires --glottal")
        caps = dict(caps, engineId=caps["engineId"]+"-smooths/1", anchorPickupS=True, smoothPickupS=True)
    if args.anchor_pickup_s:
        if not args.glottal:
            parser.error("--anchor-pickup-s requires --glottal")
        caps = dict(caps, engineId=caps["engineId"]+"-anchors/1", anchorPickupS=True)
    if args.rest_boundary_resume and not args.shared_boundary_resume:
        parser.error("--rest-boundary-resume requires --shared-boundary-resume")
    if args.shared_boundary_resume:
        if caps["range"]["mode"] != "bounded-lookahead/1" or not caps["timing"]["lookaheadFrames"]:
            parser.error("--shared-boundary-resume requires bounded lookahead")
        policy = "rest-edge/1" if args.rest_boundary_resume else "shared-edge/1"
        caps = dict(caps, range=dict(caps["range"],boundaryReuse=policy))
    if args.latency_frames or args.tail_frames != 480:
        caps = dict(caps, timing=dict(caps["timing"], latencyFrames=args.latency_frames,
                                     tailFrames=args.tail_frames),
                    engineId=caps["engineId"]+f"-timing-{args.latency_frames}-{args.tail_frames}/1")
    job = json.load(sys.stdin)
    if job["protocol"] != caps["protocol"]:
        raise ValueError("protocol")
    if job["operation"] == "capabilities":
        print(json.dumps(caps))
    elif job["operation"] == "render" and job["capabilities"] == caps:
        print(json.dumps(render(job, caps, vowels)))
    else:
        raise ValueError("unsupported operation or capabilities")
