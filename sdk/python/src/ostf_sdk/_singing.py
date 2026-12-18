"""Experimental offline preview. No public SDK declarations."""
import math
from fractions import Fraction
import json
from array import array

from ._validation import read_core_lyric_window

_RATE = 24000
# Resonance frequencies in Hz, shared across timbres. These are synthesis settings.
_VOWELS = {"a": (770, 1230, 2650), "i": (300, 2250, 3050),
           "u": (330, 860, 2300), "e": (490, 1960, 2800),
           "o": (500, 940, 2490), "ə": (510, 1500, 2480),
           "ɯ": (350, 1300, 2350), "ɑ": (720, 1080, 2470)}
_TIMBRES = {"warm": (0.94, 1.23), "bright": (1.09, 1.02)}
_KANA = dict(zip("あいうえおアイウエオ", "aiɯeoaiɯeo"))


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
        symbols = [_KANA.get(reading, reading)]
        language = None
    # Never interpret a token from a different alphabet as IPA.
    if (variants and not ipa) or not symbols or any(
            s not in _VOWELS and s not in ("m", "n", "s", "h", "l") for s in symbols
    ) or symbols[-1] not in _VOWELS or len(symbols) > 2 or (
            len(symbols) == 2 and symbols[0] in _VOWELS):
        return ["ə"], language, "unsupported syllable replaced with schwa"
    return symbols, language, None


def _plan(source, tracks):
    if len(source) > 2**20 or not 1 <= len(tracks) <= 8 or len(set(tracks)) != len(tracks):
        raise ValueError("preview requires 1–8 distinct tracks and at most 1 MiB")
    score = json.loads(source)
    timeline = score["timeline"]
    tempos = timeline["tempoChanges"]
    if len(tempos) != 1 or tempos[0]["at"] != 0 or set(tempos[0]) != {"at", "bpm"}:
        raise ValueError("preview requires one constant tempo")
    bpm = Fraction(str(tempos[0]["bpm"]))
    ppq = score["ppq"]
    if not 1 <= bpm <= 1000 or not 1 <= ppq <= 32767:
        raise ValueError("unsupported tempo or PPQ")
    tick = Fraction(60 * _RATE, ppq) / bpm
    duration = timeline["duration"]
    frames = round(tick * duration)
    if not 1 <= frames <= 60 * _RATE:
        raise ValueError("preview limit is 60 seconds")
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
        seen = set()
        if not window.notes:
            raise ValueError("empty vocal track")
        for note in sorted(window.notes, key=lambda n: n.start_tick):
            start, end = round(tick * note.start_tick), round(tick * note.end_tick)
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
            rows.append(dict(track=track, note=note.id, unit=unit["id"], text=unit["text"],
                             language=language, phones=phones, warning=warning,
                             continuation=continuation, pitch=note.pitch, start=start, end=end,
                             beginTick=note.start_tick, endTick=note.end_tick))
            seen.add(group.id)
            previous = end
    return dict(rate=_RATE, frames=frames, events=rows)


def _spectrum(phone, hz, singer):
    scale, slope = _TIMBRES[singer]
    peaks = _VOWELS.get(phone, (270, 1050, 2150))
    weights = []
    for k in range(1, min(48, int(10000 / hz)) + 1):
        gain = sum(level * math.exp(-0.5 * ((k * hz - f * scale) / width) ** 2)
                   for f, width, level in zip(peaks, (110, 155, 210), (1, .67, .4)))
        weights.append((.14 + gain) / k ** slope)
    total = sum(weights)
    return [w / total for w in weights]


def _render(plan, singers):
    """Bounded harmonic source with interpolated single-cycle tables."""
    mix = array("d", [0]) * plan["frames"]
    cache = {}
    phases = {}
    seed = 1
    size = 512
    for row in plan["events"]:
        track = row["track"]
        singer = singers[track]
        hz = 440 * 2 ** ((row["pitch"] - 69) / 12)
        phase = phases.get(track, 0.)
        length = row["end"] - row["start"]
        phones = row["phones"]
        onset = min(1680, length // 3) if len(phones) > 1 else 0
        tables = []
        for phone in phones:
            key = singer, hz, phone
            if key not in cache:
                weights = _spectrum(phone, hz, singer)
                cache[key] = [sum(w * math.sin(math.tau * k * j / size)
                                  for k, w in enumerate(weights, 1)) for j in range(size)]
            tables.append(cache[key])
        def sample(table, pos, frac):
            return table[pos] * (1 - frac) + table[(pos + 1) % size] * frac

        for i in range(length):
            pos = int(phase)
            frac = phase - pos
            value = sample(tables[-1], pos, frac)
            if i < onset:
                blend = min(1., (onset - i) / max(1, onset * .35))
                seed = (1664525 * seed + 1013904223) & 0xffffffff
                consonant = ((seed / 2**31 - 1) * .19 if phones[0] in ("s", "h")
                             else sample(tables[0], pos, frac) * .52)
                value += (consonant - value) * blend
            envelope = math.sin(math.pi / 2 * min(1, i / 192, (length - 1 - i) / 288)) ** 2
            mix[row["start"] + i] += value * envelope
            phase = (phase + size * hz / _RATE) % size
        phases[track] = phase
    return array("h", (round(x * 30000 / len(phases)) for x in mix))
