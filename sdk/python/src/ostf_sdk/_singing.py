"""Experimental offline preview. No public SDK declarations."""
import math
import json
import zlib
from array import array

from ._offline_singing import _clock, _requests
from ._validation import read_core_lyric_window

_RATE = 24000
# Resonance frequencies in Hz, shared across timbres. These are synthesis settings.
_VOWELS = {"a": (770, 1230, 2650), "i": (300, 2250, 3050),
           "u": (330, 860, 2300), "e": (490, 1960, 2800),
           "o": (500, 940, 2490), "ə": (510, 1500, 2480),
           "ɯ": (350, 1300, 2350), "ɑ": (720, 1080, 2470),
           "y": (310, 1720, 2230), "ɛ": (600, 1820, 2660)}
_TIMBRES = {"warm": (0.94, 1.23), "bright": (1.09, 1.02)}
# A standalone mora, not a vowel or a drop-in replacement for onset /n/.
_NASAL_PEAKS = (285, 1190, 2310)
# Preview settings in Hz, not a phonetic conversion table. Each row holds
# resonances, a spectral dip (center, width, depth), onset gain and hold time.
_SONORANTS = {
    "m": ((255, 900, 2180), (760, 260, .91), .46, .46),
    "n": ((280, 1660, 2620), (1350, 240, .86), .50, .40),
    "l": ((420, 1190, 2920), (1880, 290, .66), .65, .29),
    "ɾ": ((470, 1550, 2600), (1950, 290, .35), .62, .52),
}
# Internal acoustic targets only. Keep the resolved mora and score unchanged.
_NASAL_TARGETS = {
    "ɴ": (_NASAL_PEAKS, (830, 260, .87)),
    "labial": _SONORANTS["m"][:2],
    "velar": ((290, 1580, 2180), (1050, 240, .85)),
}
_NASAL_CONTEXT = {"p": "labial", "b": "labial", "m": "labial",
                  "k": "velar", "ɡ": "velar"}
_KANA = dict(zip("あいうえおアイウエオ", "aiɯeoaiɯeo"))
# Preview tuning: maximum frames, peak drive, (center Hz, width Hz, gain)
# for the turbulent jet. Vowel resonances are added separately on release.
_FRICTION = {
    "ɕ": (2160, .205, ((4200, 1250, .83), (6500, 2050, .47))),
    "ç": (1728, .165, ((2950, 1050, .75), (4850, 1950, .33))),
    "ɸ": (1536, .145, ((1350, 1300, .58), (3200, 3050, .36))),
}
_AIR_PHONES = {"s", "h", *_FRICTION}
# One IPA token, one gate. Maximum frames, closure fraction, friction filter.
_AFFRICATES = {"t͡s": (2400, .20, "s"), "t͡ɕ": (2592, .22, "ɕ")}
# Closure, burst decay and voicing onset as fractions of the onset window,
# then burst center and bandwidth in Hz. Preview tuning only.
_STOPS = {"p": (.18, .066, .35, 1050, 1150),
          "t": (.15, .093, .45, 5800, 2050),
          "k": (.22, .115, .51, 2550, 920),
          "b": (.36, .045, .39, 1050, 1150),
          "d": (.33, .055, .36, 5800, 2050),
          "ɡ": (.39, .075, .43, 2550, 920)}
# Same closed-tract targets as the timed offline example. The 24 kHz
# preview keeps its own clock and a single oscillator through the release.
_VOICED_STOPS = {"b": (300, 880, 2450), "d": (340, 1650, 2700), "ɡ": (310, 1750, 2250)}
_CLOSURES = _STOPS.keys() | _AFFRICATES.keys()
_CV_KANA = {
    kana: (c, v)
    for c, chars, vowels in (("p", "ぱぴぷぺぽパピプペポ", "aiɯeo"),
                             ("t", "たてとタテト", "aeo"),
                             ("t͡ɕ", "ちチ", "i"),
                             ("t͡s", "つツ", "ɯ"),
                             ("k", "かきくけこカキクケコ", "aiɯeo"),
                             ("b", "ばびぶべぼバビブベボ", "aiɯeo"),
                             ("d", "だでどダデド", "aeo"),
                             ("ɡ", "がぎぐげごガギグゲゴ", "aiɯeo"),
                             ("ɾ", "らりるれろラリルレロ", "aiɯeo"),
                             ("s", "さすせそサスセソ", "aɯeo"),
                             ("ɕ", "しシ", "i"),
                             ("ç", "ひヒ", "i"),
                             ("ɸ", "ふフ", "ɯ"),
                             ("h", "はへほハヘホ", "aeo"),
                             ("m", "まみむめもマミムメモ", "aiɯeo"),
                             ("n", "なにぬねのナニヌネノ", "aiɯeo"))
    for kana, v in zip(chars, vowels * 2)
}


def _phones(unit):
    variants = unit.get("phonetics", [])
    ipa = [v for v in variants if v["alphabet"] == "ipa"]
    if ipa:
        if len({v.get("language") for v in ipa}) > 1:
            raise ValueError("choose one IPA language for " + unit["id"])
        choices = [v for v in ipa if v.get("preferred")] or ipa
        if len(choices) != 1:
            raise ValueError("ambiguous IPA for " + unit["id"])
        symbols = choices[0]["symbols"]
        language = choices[0].get("language")
    else:
        reading = unit.get("pronunciation", unit["text"])
        if not variants and reading in ("ん", "ン"):
            return ["ɴ"], "ja", None
        symbols = list(_CV_KANA.get(reading, (_KANA.get(reading, reading),)))
        language = None
    if ipa and symbols == ["ɴ"]:
        return symbols, language, None
    if not ipa and symbols in (["y"], ["ɛ"]):
        return ["ə"], language, "explicit IPA required for this vowel"
    # Never interpret a token from a different alphabet as IPA.
    if (variants and not ipa) or not symbols or any(
            s not in _VOWELS and s not in _SONORANTS and s not in _CLOSURES
            and s not in _AIR_PHONES for s in symbols
    ) or symbols[-1] not in _VOWELS or len(symbols) > 2 or (
            len(symbols) == 2 and symbols[0] in _VOWELS):
        return ["ə"], language, "unsupported syllable replaced with schwa"
    return symbols, language, None


def _timed_rows(source, score, tracks, frame, nasal_targets=()):
    """Read voice-local event timing using the same bindings as the 48 kHz host."""
    try:
        requests = _requests(source)
    except KeyError as error:
        raise ValueError(f"missing timed performance data: {error}") from error
    rows = []
    for track in tracks:
        matches = [r for r in requests if r["voice"]["trackId"] == track]
        if len(matches) != 1:
            raise ValueError("timed IPA requires one voice on " + track)
        request = matches[0]
        clip = next(t for t in score["tracks"] if t["id"] == track)["clips"][0]
        if len(clip["notes"]) != len(request["notes"]) or len(clip["vocalPerformances"]) != 1:
            raise ValueError("unresolved timed notes or performances on " + track)
        units = {u["id"]:u for u in request["units"]}
        bindings = {}
        for link in request["alignments"]:
            if len(link["note_ids"]) != 1 or len(link["unit_ids"]) != 1:
                raise ValueError("timed IPA requires one unit per note: " + link["id"])
            key = link["note_ids"][0]
            if key in bindings:
                raise ValueError("duplicate timed alignment: " + key)
            bindings[key] = link["unit_ids"][0]
        groups = {}
        for event in request["phonemes"]:
            groups.setdefault(event["resolvedNoteId"], []).append(event)
        curves = {}
        for curve in request["pitchCurves"]:
            key = curve["targetNoteId"]
            if key in curves:
                raise ValueError("duplicate pitch curve: " + key)
            points = []
            for p in curve["points"]:
                at = frame(request["clipStartTick"] + p["at"])
                if abs(p["value"]) > 100 or (points and at <= points[-1][0]):
                    raise ValueError("pitch outside ±100 cents or collapsed points: " + key)
                points.append([at, p["value"]])
            curves[key] = dict(id=curve["id"], mode=curve["interpolation"], points=points,
                               ticks=[request["clipStartTick"] + p["at"] for p in curve["points"]])
            derived = [i for i, point in enumerate(curve["points"]) if point.get("derived")]
            if derived:
                curves[key]["derivedIndices"] = derived
        previous = 0
        for note in request["notes"]:
            key = note["id"]
            group = groups[key]
            unit = units[bindings[key]]
            for e in group:
                if (e["alphabet"] != "ipa" or e["namespace"] is not None
                        or e["unit_id"] != unit["id"]):
                    raise ValueError("expected bound IPA event: " + e["id"])
            phones = [e["symbol"] for e in group]
            if (len(group) not in (1, 2) or phones[-1] not in _VOWELS
                    or (len(group) == 2 and phones[0] not in _SONORANTS
                        and phones[0] not in _AIR_PHONES and phones[0] not in _CLOSURES)):
                details = [(event["id"], event["symbol"]) for event in group]
                raise ValueError(f"unsupported timed IPA on {key}: {phones} (track {track}, events {details})")
            begin, finish = note["startTick"], note["endTick"]
            release = group[-1]["end_tick"]
            start, vowel, end = frame(group[0]["start_tick"]), frame(begin), frame(release)
            # Only a requested voiced link may use a shorter gate. _link_nasals
            # still verifies the preceding vowel and both tick and frame contact.
            linked = phones[0] in ("m", "n") and (track, key) in nasal_targets
            minimum = 150 if linked else 192
            if (group[-1]["start_tick"] != begin or release > finish
                    or group[0]["start_tick"] < previous or end - vowel < _RATE // 40
                    or not 36 <= note["midi"] <= 84
                    or (len(group) == 2 and (group[0]["end_tick"] != begin
                        or not minimum <= vowel - start <= 3600))):
                limit = "6.25" if linked else "8"
                raise ValueError(f"expected a vowel gate and optional {limit}–150 ms lead-in: {key}")
            row = dict(track=track, note=key, unit=unit["id"], text=unit["text"],
                       phones=phones, warning=None, continuation=False, pitch=note["midi"],
                       start=start, vowelFrame=vowel, end=end, beginTick=begin, endTick=finish,
                       voice=request["voice"]["id"], performance=request["performanceId"],
                       phonemeIds=[e["id"] for e in group], soundTick=group[0]["start_tick"],
                       soundEndTick=release, noteEndFrame=frame(finish))
            if key in curves:
                row["pitchCurve"] = curves[key]
            rows.append(row)
            previous = release
    return rows


def _vowel_levels(tracks, levels):
    if not isinstance(levels, dict) or any(
            track not in tracks or type(value) not in (int, float) or not 0 <= value <= 1
            for track, value in levels.items()):
        raise ValueError("vowel level requires selected tracks and amounts from 0 to 1")
    return {track:value for track,value in levels.items() if value}


def _plan(source, tracks, *, vowel_links=(), timed_ipa=False, vowel_level=None, nasal_links=()):
    if len(source) > 2**20 or not 1 <= len(tracks) <= 8 or len(set(tracks)) != len(tracks):
        raise ValueError("preview requires 1–8 distinct tracks and at most 1 MiB")
    score = json.loads(source)
    timeline = score["timeline"]
    tempos = timeline["tempoChanges"]
    frame = _clock(score, rate=_RATE)
    duration = timeline["duration"]
    frames = frame(duration)
    if score["ppq"] > 32767 or tempos[-1]["at"] >= duration:
        raise ValueError("unsupported PPQ or tempo outside preview timeline")
    if not 1 <= frames <= 60 * _RATE:
        raise ValueError("preview limit is 60 seconds")
    if type(timed_ipa) is not bool:
        raise ValueError("timed_ipa requires a boolean")
    if timed_ipa:
        nasal_links = tuple(nasal_links or ())
        targets = {(track, right) for track, _, right in nasal_links}
        rows = _timed_rows(source, score, tracks, frame, targets)
    else:
        rows = _lyric_rows(source, tracks, score, frame, duration, frames)
    if vowel_links:
        _link_vowels(rows, vowel_links)
    if nasal_links:
        _link_nasals(rows, nasal_links)
    plan = dict(rate=_RATE, frames=frames, events=rows)
    if vowel_level is not None:
        levels = _vowel_levels(tracks, vowel_level)
        if levels:
            plan["previewVowelLevel"] = levels
    if timed_ipa:
        used = {r["unit"] for r in rows}
        plan["timedIpa"] = True
        plan["scoreClock"] = dict(ppq=score["ppq"], tempoChanges=tempos, duration=duration)
        # Keep the source readings and their language tags separate from the
        # voice-specific events. A shared unit need not sound alike in each part.
        plan["timedUnits"] = [u for u in score["lyrics"]["units"] if u["id"] in used]
    if len(tempos) > 1:
        plan["tempoMap"] = [dict(item, startFrame=frame(item["at"])) for item in tempos]
    return plan


def _lyric_rows(source, tracks, score, frame, duration, frames):
    units = {u["id"]: u for u in score["lyrics"]["units"]}
    rows = []
    for track in tracks:
        part = next((t for t in score["tracks"] if t["id"] == track), None)
        if not part or any(c.get("vocalPerformances") for c in part["clips"]):
            raise ValueError("missing track or explicit vocal performance outside preview scope")
        window = read_core_lyric_window(source, track, 0, duration, 2**20, 200000)
        links = {}
        for group in window.alignments:
            if len(group.unit_ids) != 1:
                raise ValueError("resolve multi-unit alignment " + group.id)
            for key in group.note_ids:
                if key in links:
                    raise ValueError("ambiguous lyric for " + key)
                links[key] = group
        previous = 0
        previous_group = None
        seen = set()
        if not window.notes:
            raise ValueError("empty vocal track")
        for note in sorted(window.notes, key=lambda n: n.start_tick):
            start, end = frame(note.start_tick), frame(note.end_tick)
            group = links.get(note.id)
            if (start < previous or end > frames or end - start < _RATE // 40
                    or type(note.pitch) is not int or not 36 <= note.pitch <= 84
                    or note.probability != 1 or not group):
                raise ValueError("unsupported gate, pitch or missing lyrics for " + note.id)
            unit = units[group.unit_ids[0]]
            phones, language, warning = _phones(unit)
            continuation = group.id in seen
            if continuation:
                phones = phones[-1:]
            # Articulate a connected nasal without merging lyric alignments.
            # Never remove a following consonant attack or bridge a rest.
            join = False
            if previous_group is not None and rows[-1]["endTick"] == note.start_tick:
                left = rows[-1]
                if (left["phones"] == ["ɴ"] and not units[left["unit"]].get("phonetics")
                        and not warning and phones[0] in _NASAL_CONTEXT):
                    left["nasalTarget"] = _NASAL_CONTEXT[phones[0]]
                nasal_link = (phones == ["ɴ"] or
                              (left["phones"] == ["ɴ"] and len(phones) == 1))
                join = (not warning and not left["warning"]
                        and (group.id == previous_group or nasal_link))
            rows.append(dict(track=track, note=note.id, unit=unit["id"], text=unit["text"],
                             language=language, phones=phones, warning=warning,
                             continuation=continuation, pitch=note.pitch, start=start, end=end,
                             beginTick=note.start_tick, endTick=note.end_tick))
            seen.add(group.id)
            if join:
                rows[-1]["joinPrevious"] = True
                if group.id == previous_group and phones == ["ɴ"]:
                    rows[-1]["nasalContinuation"] = True
            previous_group = group.id
            previous = end
    return rows


def _sound_touches(a, b):
    """A notated tie in time can still contain an authored silent gap."""
    return (a["track"] == b["track"]
            and a.get("soundEndTick", a["endTick"]) == b.get("soundTick", b["beginTick"]))


def _link_vowels(rows, requests):
    """Resolve explicit host transitions on the validated note timeline."""
    boundaries = {(a["track"], a["note"], b["note"]): (a, b)
                  for a, b in zip(rows, rows[1:]) if a["track"] == b["track"]}
    for track, before, after, ms in requests:
        if type(ms) not in (int, float) or not 5 <= ms <= 120:
            raise ValueError("vowel link duration must be 5–120 ms")
        key = track, before, after
        if key not in boundaries:
            raise ValueError(f"vowel link requires adjacent notes: {key}")
        a, b = boundaries[key]
        if (not _sound_touches(a, b) or b.get("joinPrevious")
                or a["warning"] or b["warning"] or a["phones"][-1] not in _VOWELS
                or len(b["phones"]) != 1 or b["phones"][0] not in _VOWELS):
            raise ValueError(f"expected an unlinked, touching vowel boundary: {key}")
        half = min(round(ms * _RATE / 2000), (a["end"] - a.get("vowelFrame", a["start"])) // 3,
                   (b["end"] - b["start"]) // 3)
        b.update(joinPrevious=True, vowelLinkMs=ms, joinHalfFrames=half)
    _reserve_vowel_centers(rows)


def _link_nasals(rows, requests):
    """Anticipate the oral closure, keeping the scored nasal attack in place."""
    pairs = {(a["track"], a["note"], b["note"]): (a,b)
             for a,b in zip(rows, rows[1:]) if a["track"] == b["track"]}
    for track, before, after in requests:
        key = track, before, after
        if key not in pairs:
            raise ValueError(f"nasal link requires adjacent notes: {key}")
        a,b = pairs[key]
        if (not _sound_touches(a,b) or a["end"] != b["start"] or b.get("joinPrevious")
                or a["warning"] or b["warning"] or a["phones"][-1] not in _VOWELS
                or len(b["phones"]) != 2 or b["phones"][0] not in ("m","n")
                or b["phones"][-1] not in _VOWELS or not _onset_frames(b)):
            raise ValueError(f"expected a touching vowel to m/n onset: {key}")
        room = a["end"] - a["start"] - _onset_frames(a)
        length = min(24*_RATE//1000, room//3, (b["end"]-b["start"])//3)
        if length < 2:
            raise ValueError(f"insufficient vowel for nasal link: {key}")
        b.update(joinPrevious=True, nasalLink=True, joinHalfFrames=length)


def _reserve_vowel_centers(rows):
    """Protect short vowels covered by two requested glides, in score order."""
    for index, middle in enumerate(rows[:-1]):
        following = rows[index+1]
        if "vowelLinkMs" not in middle or "vowelLinkMs" not in following:
            continue
        left, right = middle["joinHalfFrames"], following["joinHalfFrames"]
        start, end = middle["start"], middle["end"]
        # Plan from the lowest authored pitch, before optional host vibrato.
        curve = middle.get("pitchCurve")
        cents = 0
        if curve:
            cents = min(_curve_cents(curve, start)[0], _curve_cents(curve, end-1)[0])
            for at, value in curve["points"]:
                if start <= at < end:
                    cents = min(cents, value)
        hz = 440 * 2 ** ((middle["pitch"] - 69 + cents/100) / 12)
        budget = end - start - math.ceil(3 * _RATE / hz)
        if left + right <= budget:
            continue
        # Keep up to 5 ms on each side for the glide. Never lengthen a
        # shorter request. Transfer unused space to the longer side.
        floor = _RATE // 200
        budget = max(budget, min(left, floor) + min(right, floor))
        keep_left = min(left, max(budget//2, budget-right))
        for row, keep in ((middle, keep_left), (following, budget-keep_left)):
            if keep < row["joinHalfFrames"]:
                row["joinHalfFrames"] = keep
                row["vowelCenterLimited"] = True


def _spectrum(phone, hz, singer):
    scale, slope = _TIMBRES[singer]
    dip = None
    if isinstance(phone, tuple):
        consonant, vowel, opening = phone
        if consonant in _VOICED_STOPS:
            closed = _VOICED_STOPS[consonant]
            slope += .85 * (1 - opening)
        else:
            closed, dip, _, _ = _SONORANTS[consonant]
        peaks = [a + opening * (b - a) for a, b in zip(closed, _VOWELS[vowel])]
    elif phone in _NASAL_TARGETS:
        peaks, dip = _NASAL_TARGETS[phone]
        slope += .38
        opening = 0.
    else:
        peaks = _VOWELS.get(phone, (270, 1050, 2150))
    weights = []
    for k in range(1, min(48, int(10000 / hz)) + 1):
        gain = sum(level * math.exp(-0.5 * ((k * hz - f * scale) / width) ** 2)
                   for f, width, level in zip(peaks, (110, 155, 210), (1, .67, .4)))
        weight = (.14 + gain) / k ** slope
        if dip:
            center, width, depth = dip
            weight *= 1 - depth * (1 - opening) * math.exp(-.5 * ((k*hz-center*scale)/width)**2)
        weights.append(weight)
    total = sum(weights)
    if phone in _NASAL_TARGETS:
        return [.67 * w / total for w in weights]
    return [w / total for w in weights]


def _air_filter(phone, vowel, singer, length=None):
    """Shape deterministic noise, with fresh state at each unvoiced onset."""
    if phone == "s":
        previous = older = 0.

        def hiss(x):
            nonlocal previous, older
            y = (x - 2 * previous + older) / math.sqrt(6)
            older, previous = previous, x
            return y * .18

        return hiss

    # Breath passes through the following vowel tract. Use wider bands than
    # the voiced spectrum and a zero at both DC and Nyquist.
    bands = []
    jet = _FRICTION.get(phone)
    if jet:
        _, drive, resonances = jet
        tract = _air_filter("h", vowel, singer)
        frame = 0
    else:
        peaks = _NASAL_PEAKS if vowel == "ɴ" else _VOWELS[vowel]
        resonances = zip(peaks, (300, 440, 580), (.65, .56, .34))
    for center, width, gain in resonances:
        radius = math.exp(-math.pi * width / _RATE)
        omega = math.tau * center * _TIMBRES[singer][0] / _RATE
        bands.append([2 * radius * math.cos(omega), radius ** 2,
                      gain * math.sqrt((1 - radius ** 4) / 2), 0., 0.])
    previous = older = 0.

    def breath(x):
        nonlocal previous, older, frame
        y = 0.
        for band in bands:
            a, b, scale, last, prior = band
            value = scale * (x - older) + a * last - b * prior
            band[4], band[3] = last, value
            y += value
        older, previous = previous, x
        if jet:
            # Use the same noise excitation for the constriction and tract.
            # Advance both filters even before the vowel becomes audible.
            t = frame / length
            frame += 1
            opening = max(0., (t - .38) / .62)
            mix = .12 + .65 * opening**2 * (3 - 2 * opening)
            return (1 - mix) * drive * math.tanh(y) + mix * tract(x)
        return .16 * math.tanh(y)

    return breath


def _affricate_onset(row, singer, length):
    """Open a single closure into sustained turbulence, then the vowel."""
    phone, vowel = row["phones"]
    _, fraction, jet = _AFFRICATES[phone]
    closed = round(fraction * length)
    span = length - closed
    friction = _air_filter(jet, vowel, singer, span)
    tract = _air_filter("h", vowel, singer)
    seed = zlib.crc32(row["track"].encode("utf8"), row["start"])

    def at(i):
        nonlocal seed
        if i < closed:
            return 0., 1.
        seed = (1664525 * seed + 1013904223) & 0xffffffff
        x = seed / 2**31 - 1
        age = (i - closed) / span
        # A brief pressure release and the sustained jet share excitation.
        rise = min(1., age / .025)
        drive = rise * rise * (3 - 2 * rise) * (.88 + .72 * math.exp(-age / .075))
        shade = .30 * age**2
        noise = drive * ((1 - shade) * friction(x) + shade * tract(x))
        opening = max(0., (age - .61) / .39)
        return noise, 1 - opening * opening * (3 - 2 * opening)

    return at


def _stop_onset(row, singer, length):
    """Return burst noise and the remaining share of the constricted tract."""
    phone, vowel = row["phones"]
    closure, decay, voice, center, width = _STOPS[phone]
    voiced = phone in _VOICED_STOPS
    if phone in ("k", "ɡ"):
        center += .55 * (_VOWELS[vowel][1] - 1500)
    r = math.exp(-math.pi * width / _RATE)
    a = 2 * r * math.cos(math.tau * center * _TIMBRES[singer][0] / _RATE)
    b = r * r
    gain = math.sqrt((1 - b*b) / 2)
    breath = _air_filter("h", vowel, singer)
    # Keep the stream for later fricatives independent of newly supported stops.
    seed = zlib.crc32(row["track"].encode("utf8"), row["start"])
    prev = older = last = prior = 0.

    def at(i):
        nonlocal seed, prev, older, last, prior
        t = i / length
        if t <= closure:
            return 0., 1.
        seed = (1664525 * seed + 1013904223) & 0xffffffff
        x = seed / 2**31 - 1
        burst = gain * (x - older) + a * last - b * prior
        older, prev = prev, x
        prior, last = last, burst
        age = t - closure
        rise = min(1., age / .02)
        transient = math.tanh(burst) * math.exp(-age / decay)
        if voiced:
            noise = rise * (.16 * transient + .19 * breath(x))
        else:
            noise = rise * (.26 * transient + .58 * breath(x))
        u = max(0., (t - voice) / (1 - voice))
        return noise, 1 - u*u*(3 - 2*u)

    return at


def _onset_frames(row):
    """Use one vowel boundary for excitation, pitch, dynamics and breath."""
    phones = row["phones"]
    if "vowelFrame" in row:
        return row["vowelFrame"] - row["start"]
    if len(phones) < 2:
        return 0
    maximum = 1008 if phones[0] == "ɾ" else 1680
    if phones[0] in _FRICTION:
        maximum = _FRICTION[phones[0]][0]
    elif phones[0] in _AFFRICATES:
        maximum = _AFFRICATES[phones[0]][0]
    return min(maximum, (row["end"] - row["start"]) // 3)


def _attack_frames(phone, onset):
    """Finish the fade near the release of a short closure or early in a jet."""
    if not onset:
        return 192
    if phone in _STOPS:
        fraction = _STOPS[phone][0] + .04
    elif phone in _AFFRICATES:
        fraction = _AFFRICATES[phone][1] + .05
    elif phone in _AIR_PHONES:
        fraction = .30
    else:
        fraction = .40
    return min(192, max(48, round(onset * fraction)))


def _tail_fade_frames(events, index, joins):
    """Limit the final fade to a quarter of the gate, up to 12 ms."""
    row = events[index]
    first = row
    maximum = 12 * _RATE // 1000
    # Do not shorten a held vowel's release just because the final note
    # was subdivided. A different pitch or vowel has its own ending.
    while index in joins and row["end"] - first["start"] < 4 * maximum:
        left = events[index-1]
        if left["pitch"] != row["pitch"] or left["phones"][-1] != row["phones"][-1]:
            break
        index -= 1
        first = left
    # Explicit pre-roll belongs to the consonant, outside the vowel gate.
    start = first.get("vowelFrame", first["start"])
    return max(1, min(maximum, (row["end"] - start) // 4))


def _vibrato_envelope(elapsed, remaining):
    """Combine the rise and fall without a slope jump on short voiced spans."""
    if elapsed >= 4320 and remaining >= 2640:
        return 1.
    rise = min(1., elapsed / 4320)
    fall = min(1., remaining / 2640)
    return (rise * (rise * (3 - 2 * rise))) * (fall * (fall * (3 - 2 * fall)))


def _vibrato_spans(events, joins, controls):
    """Assign one vowel clock to all notes in each continuous alignment."""
    spans = {}
    for track, control in controls.items():
        rate, depth = control["rateHz"], control["depthCents"]
        if (not any(row["track"] == track for row in events)
                or type(rate) not in (int, float) or not 3 <= rate <= 8
                or type(depth) not in (int, float) or not 0 <= depth <= 60):
            raise ValueError("expected a rendered track, 3–8 Hz and 0–60 cents")
    for first, row in enumerate(events):
        control = controls.get(row["track"])
        if first in joins or not control or not control["depthCents"] or row.get("warning"):
            continue
        last = first
        while last + 1 in joins:
            last += 1
        onset = _onset_frames(row)
        start = row["start"] + onset + round(.18 * _RATE)
        end = events[last]["end"] - 1
        if end <= start:
            continue
        span = start, end, math.tau * control["rateHz"] / _RATE, control["depthCents"] / 1200
        for i in range(first, last + 1):
            spans[i] = span
    return spans


def _phrase_dynamics(events, controls):
    """Group by exact score adjacency, independently of lyric boundaries."""
    spans = {}
    tracks = {row["track"] for row in events}
    for track, control in controls.items():
        if track not in tracks or any(type(x) not in (int, float) or not 0 <= x <= 12
                                     for x in (control["attackDb"], control["releaseDb"])):
            raise ValueError("expected a rendered track and 0–12 dB attenuation")
    first = 0
    while first < len(events):
        row = events[first]
        last = first
        while last + 1 < len(events) and _sound_touches(events[last], events[last + 1]):
            last += 1
        control = controls.get(row["track"])
        if control and (control["attackDb"] or control["releaseDb"]):
            end = events[last]["end"] - 1
            onset = _onset_frames(row)
            start = row["start"] + onset
            third = (end - start) / 3
            span = (start, end, min(.22 * _RATE, third), min(.35 * _RATE, third),
                    control["attackDb"], control["releaseDb"])
            for index in range(first, last + 1):
                spans[index] = span
        first = last + 1
    return spans


def _release_seed(track, start):
    """Seek the track's turbulence sequence to the absolute release frame."""
    seed = zlib.crc32(track.encode("utf8"), 0x414952)
    # Compose the affine sample update by repeated doubling. A late release
    # takes logarithmic work and never needs to render the preceding silence.
    scale, offset = 1664525, 1013904223
    while start > 0:
        if start & 1:
            seed = (scale * seed + offset) & 0xffffffff
        scale, offset = scale * scale & 0xffffffff, (scale + 1) * offset & 0xffffffff
        start >>= 1
    return seed


def _release_air(track, start, vowel, singer, amount):
    """Keep the excitation aligned through timing edits, with a fresh tract per release."""
    seed = _release_seed(track, start)
    tract = _air_filter("h", vowel, singer)

    def apply(value, phase, progress):
        nonlocal seed
        seed = (1664525 * seed + 1013904223) & 0xffffffff
        mix = amount * progress * progress * (3 - 2 * progress)
        # Pulsed leakage becomes less periodic as voicing subsides.
        pulse = 1 + .34 * (1 - mix) * math.sin(math.tau * phase)
        air = tract((seed / 2**31 - 1) * pulse)
        return value + mix * (air - value)

    return apply


def _release_strength(available):
    """Fade in the requested amount over 60–80 ms of continuous vowel."""
    # Use vowel time, not the capped effect length. A 20 ms request on a
    # longer sustain must still reach its full amount.
    minimum = _RATE // 50
    t = min(1., max(0., (available - 3*minimum) / minimum))
    return t*t*(3-2*t)


def _release_spans(events, joins, controls, singers):
    spans = {}
    tracks = {row["track"] for row in events}
    for track, control in controls.items():
        ms, amount = control["durationMs"], control["amount"]
        if (track not in tracks or type(ms) not in (int, float) or not 20 <= ms <= 400
                or type(amount) not in (int, float) or not 0 <= amount <= 1):
            raise ValueError("expected a rendered track, 20–400 ms and breath amount 0–1")
    for last, row in enumerate(events):
        track = row["track"]
        control = controls.get(track)
        if not control or not control["amount"] or row.get("warning"):
            continue
        if last + 1 < len(events):
            following = events[last + 1]
            if _sound_touches(row, following):
                continue
        first = last
        # A glide shares pitch, but release noise belongs to one vowel tract.
        # Walk back through splits of that vowel, never through a new onset.
        while (first in joins and not _onset_frames(events[first])
               and events[first-1]["phones"][-1] == row["phones"][-1]):
            first -= 1
        head = events[first]
        onset = _onset_frames(head)
        available = row["end"] - head["start"] - onset
        length = min(round(control["durationMs"] * _RATE / 1000), available // 3)
        if length < _RATE // 50:
            continue
        amount = control["amount"] * _release_strength(available)
        if not amount:
            continue
        start = row["end"] - length
        apply = _release_air(track, start, row["phones"][-1], singers[track], amount)
        for index in range(first, last + 1):
            if events[index]["end"] > start:
                spans[index] = start, length, apply
    return spans


def _render(plan, singers):
    """Render all frames unless the preview explicitly selects a PCM window."""
    window = plan.get("pcmWindow")
    if window is None:
        return _render_frames(plan, singers, 0, plan["frames"])
    return _render_frames(plan, singers, window["startFrame"], window["frameCount"])


def _nasal_runs(rows):
    """Keep the score intact. Only a tied mora shares an articulation clock."""
    events = []
    spans = {}
    for row in rows:
        tied = bool(events) and row.get("nasalContinuation") and row.get("joinPrevious")
        if tied:
            left = events[-1]
            tied = (left["track"] == row["track"] and left["endTick"] == row["beginTick"]
                    and left["unit"] == row["unit"] and left["phones"] == row["phones"] == ["ɴ"])
        if not tied:
            first = len(events)
        if tied and left["pitch"] == row["pitch"]:
            merged = dict(left, end=row["end"], endTick=row["endTick"])
            if row.get("nasalTarget"):
                merged["nasalTarget"] = row["nasalTarget"]
            events[-1] = merged
        else:
            events.append(row)
        if row.get("nasalTarget"):
            end = row["end"]
            start = end - min(_RATE * 80 // 1000, (end - events[first]["start"]) // 3)
            for i in range(first, len(events)):
                if events[i]["end"] > start:
                    spans[i] = start, end, row["nasalTarget"]
    return events, spans


def _curve_cents(curve, now, segment=0):
    """Evaluate at an absolute PCM frame, holding the first and last values."""
    if not curve:
        return 0, segment
    points = curve["points"]
    while segment+1 < len(points) and points[segment+1][0] <= now:
        segment += 1
    left, cents = points[segment]
    if curve["mode"] == "linear" and now > left and segment+1 < len(points):
        right, target = points[segment+1]
        cents += (target - cents) * (now - left) / (right - left)
    return cents, segment


def _nasal_pitch_entry(row, onset):
    """Approach the vowel's first pitch through the end of a linked voiced onset."""
    if not row.get("nasalLink") or not onset or not row.get("pitchCurve"):
        return 0, 0.
    target, _ = _curve_cents(row["pitchCurve"], row["vowelFrame"])
    return min(onset, _RATE * 24 // 1000), target


def _level_vowel(table, weights, singer, amount):
    # Rounded median harmonic RMS for each timbre, ten vowels at MIDI 36–84.
    # Scale a whole cycle uniformly, before dynamics or consonant mixing.
    reference = {"warm": .338, "bright": .296}[singer]
    rms = math.sqrt(sum(w*w for w in weights) / 2)
    db = min(4.5, max(-4.5, 20 * math.log10(reference / rms)))
    gain = min(10 ** (amount * db / 20), 1 / max(map(abs, table)))
    return [sample * gain for sample in table]


def _cycle_norm(table):
    return math.sqrt(sum(x*x for x in table))


def _join_balance(bands, targets, amount):
    """Precompute the energy of each phase-aligned mixture, before expression."""
    norms = [_cycle_norm(band) for band in bands]
    peaks = [max(map(abs, band)) for band in bands]
    result = []
    for j, (a, b) in enumerate(zip(bands, bands[1:])):
        # ||(1-t)a+tb||² = (1-t)||a||² + t||b||² - t(1-t)||a-b||².
        distance = sum((x-y)**2 for x,y in zip(a,b))
        result.append((norms[j]**2, norms[j+1]**2, distance,
                       targets[j] or norms[j], targets[j+1] or norms[j+1],
                       peaks[j], peaks[j+1], amount))
    return result


def _join_gain(bounds, t):
    left, right, distance, a, b, peak_a, peak_b, amount = bounds
    actual = math.sqrt((1-t)*left + t*right - t*(1-t)*distance)
    desired = (1-t)*a + t*b
    # Cap recovery at 2 dB and use a conservative upper bound on the peak.
    recovery = min(10 ** (2 / 20), max(1., desired/actual))
    return min(recovery**amount, 1/((1-t)*peak_a + t*peak_b))


def _brief_nasal_level(onset, level, closed, vowel, amount):
    """Support a brief closure relative to its own vowel, independent of oscillator phase."""
    # Full support through 8 ms, then taper to the unmodified level at 24 ms.
    t = min(1., max(0., (576-onset)/384))
    # Keep the consonant-specific attenuation on top of the cycle RMS ratio.
    # Strong resonances can also mask the opening. Limit attenuation more
    # tightly than recovery so that the short closure remains audible.
    recovery = min(10 ** (1.5/20), max(10 ** (-1/20), _cycle_norm(vowel) / _cycle_norm(closed)))
    return level * recovery ** (amount*t*t*(3-2*t))


def _nasal_opening_gains(tables, level, amount):
    """Level the actual two-stage consonant/vowel blend, retaining both endpoints."""
    vowel = tables[-1]
    closed = level * _cycle_norm(tables[0])
    opened = _cycle_norm(vowel)
    gains = [1.]
    for j in range(1, 32):
        t = j / 32
        k, part = divmod(j, 8)
        blend = [(1-t)*level*(a+(b-a)*(part/8)) + t*v
                 for a,b,v in zip(tables[k], tables[k+1], vowel)]
        desired = (1-t)*closed + t*opened
        recovery = min(10 ** .1, max(1., desired / _cycle_norm(blend)))
        gains.append(recovery ** amount)
    return gains + [1.]


def _render_frames(plan, singers, first, count):
    """Return exactly [first, first + count) on the original mix clock."""
    mix = _render_mix(plan, singers, first, count)
    return _mix_pcm16(mix, len({row["track"] for row in plan["events"]}))


def _mix_pcm16(mix, voices):
    return array("h", (round(x * 30000 / voices) for x in mix))


def _render_mix(plan, singers, first, count):
    """Accumulate on the original clock without quantizing individual voices."""
    if (type(first) is not int or type(count) is not int or first < 0
            or count < 1 or first + count > plan["frames"]):
        raise ValueError("PCM window outside preview")
    limit = first + count
    mix = array("d", [0]) * count
    cache = {}
    phases = {}
    seed = 1
    size = 512
    def table_for(track, hz, phone):
        singer = singers[track]
        amount = levels.get(track, 0) if phone in _VOWELS else 0
        key = singer, hz, phone, amount
        if key not in cache:
            weights = _spectrum(phone, hz, singer)
            cache[key] = [sum(w * math.sin(math.tau * k * j / size)
                              for k, w in enumerate(weights, 1)) for j in range(size)]
            if amount:
                cache[key] = _level_vowel(cache[key], weights, singer, amount)
        return cache[key]

    def sample(table, pos, frac):
        return table[pos] * (1 - frac) + table[(pos + 1) % size] * frac

    events, nasal_spans = _nasal_runs(plan["events"])
    tracks = {row["track"] for row in events}
    levels = _vowel_levels(tracks, plan.get("previewVowelLevel", {}))
    independent = plan.get("independentAttacks")
    # Replay state from the last independent attack, or from track start
    # for legacy phase carry. Keep all rows available to phrase planners.
    needed = set()
    carry = False
    for index in reversed(range(len(events))):
        row = events[index]
        if carry or (row["start"] < limit and row["end"] > first):
            needed.add(index)
        carry = (index in needed and index > 0 and events[index-1]["track"] == row["track"]
                 and (not independent or row.get("joinPrevious", False)))
    joins = {}
    balances = {}
    nasal_bands = {}
    brief_levels = {}
    curve_edges = {}
    for index, row in enumerate(events):
        if not index or not row.get("joinPrevious"):
            continue
        left = events[index - 1]
        if left["track"] != row["track"] or left["end"] != row["start"]:
            continue
        # Default 30 ms either side. Reserve room for neighboring transitions
        # and consonants even on the shortest accepted notes.
        half = min(row.get("joinHalfFrames", 720), (left["end"] - left["start"]) // 3,
                   (row["end"] - row["start"]) // 3)
        low, high = left["pitch"], row["pitch"]
        # Keep 10 kHz tables below Nyquist even with 60 cents of vibrato.
        spacing = 2
        if left.get("pitchCurve") or row.get("pitchCurve"):
            before, after = left.get("pitchCurve"), row.get("pitchCurve")
            # The note end is exclusive. A step exactly there is not audible.
            curve_edges[index] = (_curve_cents(before, left["end"] - 1)[0],
                                  0. if row.get("nasalLink") else _curve_cents(after, row["start"])[0])
            start, end = row["start"] - half, row["start"] + half
            if (max(*curve_edges[index], _curve_cents(before, start)[0],
                    _curve_cents(after, end - 1)[0]) > 50
                    or any(value > 50 for c, a, b in ((before, start, row["start"]),
                                                       (after, row["start"], end))
                           if c for at, value in c["points"] if a <= at < b)):
                spacing = 1
        steps = max(1, math.ceil(abs(high - low) / spacing))
        bands = None
        if index in needed or index - 1 in needed:
            bands = []
            track = row["track"]
            source, target = left["phones"][-1], row["phones"][-1]
            if row.get("nasalLink"):
                target = (row["phones"][0], target, 0.)
                onset = _onset_frames(row)
                if "vowelFrame" in row and track in levels and 0 < onset < 576:
                    hz = 440 * 2 ** ((high-69)/12)
                    # Use the same closure level on both sides of the note boundary.
                    brief_levels[index] = _brief_nasal_level(
                        onset, _SONORANTS[target[0]][2], table_for(track, hz, target),
                        table_for(track, hz, target[1]), levels[track])
            balance = (levels.get(track, 0) if source in _VOWELS and
                       (target in _VOWELS or row.get("nasalLink")) else 0)
            targets = [None] * (steps+1) if balance else None
            # The blend may start inside a glide, even before the right note.
            if index in nasal_spans and row.get("nasalContinuation"):
                nasal_bands[index] = []
            for j in range(steps + 1):
                frequency = 440 * 2 ** ((low + (high-low)*j/steps - 69)/12)
                if index in nasal_bands:
                    nasal_bands[index].append(table_for(track, frequency, nasal_spans[index][2]))
                if row.get("nasalLink"):
                    # Match the first nasal cycle at the new pitch, including its gain.
                    a = table_for(track, frequency, source)
                    b = table_for(track, frequency, target)
                    gain = brief_levels.get(index, _SONORANTS[target[0]][2])
                    bands.append([x + (y*gain-x)*(j/steps) for x,y in zip(a,b)])
                    if balance and 0 < j < steps:
                        # Preserve the lower closed-nasal level. Recover only the
                        # extra energy lost by mixing the two spectra.
                        targets[j] = (1-j/steps)*_cycle_norm(a) + (j/steps)*gain*_cycle_norm(b)
                elif source == target or j == steps:
                    bands.append(table_for(track, frequency, target))
                elif j == 0:
                    bands.append(table_for(track, frequency, source))
                else:
                    # Blend both tracts at the same pitch and oscillator phase.
                    a = table_for(track, frequency, source)
                    b = table_for(track, frequency, target)
                    bands.append([x + (y-x)*(j/steps) for x,y in zip(a,b)])
                    if balance:
                        targets[j] = (1-j/steps)*_cycle_norm(a) + (j/steps)*_cycle_norm(b)
            if balance and not (low == high and source == target):
                balances[index] = _join_balance(bands, targets, balance)
        joins[index] = half, low, high, bands

    spans = _vibrato_spans(events, joins, plan.get("previewVibrato", {}))
    dynamics = _phrase_dynamics(events, plan["previewDynamics"]) if plan.get("previewDynamics") else {}
    releases = (_release_spans(events, joins, plan["previewBreath"], singers)
                if plan.get("previewBreath") else {})
    for index, row in enumerate(events):
        track = row["track"]
        singer = singers[track]
        length = row["end"] - row["start"]
        phones = row["phones"]
        onset = _onset_frames(row)
        # The legacy noise stream crosses tracks. Even a note *after* the
        # window on an earlier track can affect a later track's fricatives.
        if index not in needed:
            if not independent and onset and phones[0] not in _CLOSURES:
                for _ in range(onset):
                    seed = (1664525 * seed + 1013904223) & 0xffffffff
            continue
        hz = 440 * 2 ** ((row["pitch"] - 69) / 12)
        incoming, outgoing = joins.get(index), joins.get(index + 1)
        nasal_in = row.get("nasalLink", False)
        nasal_out = outgoing and events[index+1].get("nasalLink", False)
        balance_in, balance_out = balances.get(index), balances.get(index+1)
        tail = releases.get(index)
        if tail:
            air_start, air_length, apply_air = tail
            air_start -= row["start"]
        shape = dynamics.get(index)
        if shape:
            begin, finish, rise, fall, attack, release = shape
            begin -= row["start"]
            finish -= row["start"]
            if not incoming:
                filtered = 0.
        motion = spans.get(index)
        if motion:
            start, end, speed, depth = motion
            start -= row["start"]
            end -= row["start"]
        if independent and not incoming:
            # The attack envelope starts at zero. Keep local pitch and noise
            # edits from changing the oscillator state of later syllables.
            phase = 0.
            seed = zlib.crc32(track.encode("utf8"), row["start"])
        else:
            phase = phases.get(track, 0.)
        air = (_air_filter(phones[0], phones[-1], singer, onset)
               if onset and phones[0] in _AIR_PHONES else None)
        vowel_table = table_for(track, hz, phones[-1])
        attack_frames = _attack_frames(phones[0], onset)
        fade_frames = _tail_fade_frames(events, index, joins) if not outgoing else None
        nasal_start = length
        if index in nasal_spans:
            begin_nasal, end_nasal, target = nasal_spans[index]
            nasal_start = begin_nasal - row["start"]
            nasal_length = end_nasal - begin_nasal
            nasal_table = table_for(track, hz, target)
        stop = None
        if onset and phones[0] in _CLOSURES:
            factory = _affricate_onset if phones[0] in _AFFRICATES else _stop_onset
            stop = factory(row, singer, onset)
        opening_gains = None
        voiced_stop = onset and phones[0] in _VOICED_STOPS
        if onset and not air and (not stop or voiced_stop):
            if not stop:
                _, _, level, hold = _SONORANTS[phones[0]]
                level = brief_levels.get(index, level)
            opening_tables = [table_for(track, hz, (phones[0], phones[-1], x))
                              for x in (0., .25, .5, .75)] + [vowel_table]
            if nasal_in and track in levels:
                opening_gains = _nasal_opening_gains(opening_tables, level, levels[track])

        curve = row.get("pitchCurve")
        lead_frames, lead_cents = _nasal_pitch_entry(row, onset)
        segment = 0
        entry = curve_edges.get(index)
        exit_edge = curve_edges.get(index + 1)
        render_length = min(length, limit - row["start"])
        offset_in_mix = row["start"] - first
        for i in range(render_length):
            pos = int(phase)
            frac = phase - pos
            frequency = hz
            transition = (incoming if incoming and not nasal_in and i < incoming[0] else
                          outgoing if outgoing and length - i <= outgoing[0] else None)
            if transition:
                half, low, high, bands = transition
                offset = i if transition is incoming else i - length
                # A nasal link ends at the boundary. Its onset retains the full gate.
                width = half if nasal_out and transition is outgoing else 2 * half
                t = (offset + half + .5) / width
                glide = t * t * (3 - 2 * t)
                frequency = 440 * 2 ** ((low + (high - low) * glide - 69) / 12)
                x = glide * (len(bands) - 1)
                k = int(x)
                a = sample(bands[k], pos, frac)
                value = a + (sample(bands[k + 1], pos, frac) - a) * (x - k)
                balance = balance_in if transition is incoming else balance_out
                if balance:
                    value *= _join_gain(balance[k], x-k)
            else:
                value = sample(vowel_table, pos, frac)
            if i >= nasal_start:
                t = (i - nasal_start + .5) / nasal_length
                if transition:
                    tables = nasal_bands[index if transition is incoming else index + 1]
                    a = sample(tables[k], pos, frac)
                    nasal = a + (sample(tables[k + 1], pos, frac) - a) * (x - k)
                else:
                    nasal = sample(nasal_table, pos, frac)
                value += (nasal - value) * t * t * (3 - 2 * t)
            if tail and i >= air_start:
                value = apply_air(value, phase / size, (i - air_start) / (air_length - 1))
            if shape:
                # Independent consonants retain their level. A linked nasal
                # shares the phrase filter after its voiced blend below.
                if i < begin + rise:
                    u = min(1., (begin + rise - i) / rise)
                    loss = attack * u * u * (3 - 2 * u)
                elif i > finish - fall:
                    u = (i - finish + fall) / fall
                    loss = release * u * u * (3 - 2 * u)
                else:
                    loss = 0.
                if not nasal_in:
                    filtered = value + (filtered - value) * (.045 * loss)
                    value = filtered * 10 ** (-loss / 20)
            if stop and i < onset:
                noise, blend = stop(i)
                if voiced_stop:
                    # Keep a quiet periodic component during closure, then
                    # move the resonances toward the vowel as pressure drops.
                    x = 4 * (1 - blend)
                    k = min(3, int(x))
                    a = sample(opening_tables[k], pos, frac)
                    b = sample(opening_tables[k+1], pos, frac)
                    noise += (.16 + .38 * (1 - blend)) * (a + (b-a) * (x-k))
                value = (1 - blend) * value + blend * noise
            elif i < onset:
                seed = (1664525 * seed + 1013904223) & 0xffffffff
                if air:
                    blend = min(1., (onset - i) / max(1, onset * .35))
                    if phones[0] in _FRICTION:
                        blend = blend * blend * (3 - 2 * blend)
                    consonant = air(seed / 2**31 - 1)
                else:
                    # Open the tract at a consonant-specific time. Interpolate
                    # at the same oscillator phase to avoid a second attack.
                    t = max(0., (i / onset - hold) / (1 - hold))
                    opening = t * t * (3 - 2 * t)
                    x = 4 * opening
                    k = int(x)
                    a = sample(opening_tables[k], pos, frac)
                    b = sample(opening_tables[k+1], pos, frac)
                    consonant = (a + (b-a) * (x-k)) * level
                    if phones[0] == "ɾ":
                        # One brief tongue contact. Keep voicing and phase
                        # through the constriction, unlike a stop closure.
                        contact = max(0., 1 - abs(i / onset - .42) / .19)
                        consonant *= 1 - .91 * contact**2 * (3 - 2*contact)
                    blend = 1 - opening
                value = consonant if shape and blend == 1 else value + (consonant - value) * blend
                if opening_gains and 0 < opening < 1:
                    u = 32 * opening
                    j = int(u)
                    gain = opening_gains[j] + (opening_gains[j+1]-opening_gains[j])*(u-j)
                    # Bound the peak by the convex mixture of normalized tables.
                    value *= min(gain, 1 / (opening + level * (1-opening)))
            if shape and nasal_in:
                filtered = value + (filtered - value) * (.045 * loss)
                value = filtered * 10 ** (-loss / 20)
            envelope = math.sin(math.pi / 2 * min(1 if incoming else i / attack_frames,
                                                   1 if outgoing else (length - 1 - i) / fade_frames,
                                                   1)) ** 2
            if offset_in_mix + i >= 0:
                mix[offset_in_mix + i] += value * envelope
            edge = (entry if transition is incoming else exit_edge) if transition else None
            if lead_cents and onset - lead_frames <= i < onset:
                # End at the authored vowel frame without advancing the curve cursor.
                u = (i - (onset - lead_frames)) / lead_frames
                frequency *= 2 ** (lead_cents * u*u*(3-2*u) / 1200)
            elif (curve or edge) and i >= onset:
                cents, segment = _curve_cents(curve, row["start"] + i, segment)
                if edge:
                    # Within each gate follow its own curve. Hold only the other
                    # side at its nearest sounding value during the crossfade.
                    a, b = (edge[0], cents) if transition is incoming else (cents, edge[1])
                    cents = a + (b - a) * glide
                frequency *= 2 ** (cents / 1200)
            if motion and start < i < end:
                elapsed = i - start
                amount = _vibrato_envelope(elapsed, end - i)
                frequency *= 2 ** (depth * amount * math.sin(speed * elapsed))
            phase = (phase + size * frequency / _RATE) % size
        if not independent and not stop:
            for _ in range(render_length, onset):
                seed = (1664525 * seed + 1013904223) & 0xffffffff
        phases[track] = phase
    return mix
