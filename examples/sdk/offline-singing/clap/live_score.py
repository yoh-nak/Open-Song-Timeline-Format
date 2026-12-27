# SPDX-License-Identifier: MIT
"""Bounded OSTF 6.0.0 projection for the LivePhrase example, off the audio thread."""
from decimal import Decimal
from fractions import Fraction
from itertools import groupby
import json
import re
from struct import pack

from ostf_sdk import read_core_lyric_window, read_core_phoneme_window


def project(raw: bytes, voice_id: str, clip_id: str, *, default_velocity: int):
    """Return a host-owned ID map and timed units. Never edit the original score."""
    size, checks, end = 4 << 20, 200000, (1 << 53)-1
    if type(default_velocity) is not int or not 1 <= default_velocity <= 127:
        raise ValueError("default velocity")
    phones = read_core_phoneme_window(raw, voice_id, clip_id, 0, end, size, checks)
    root = json.loads(raw, parse_float=Decimal)
    lyrics = root["lyrics"]
    voice, = [v for v in lyrics["voices"] if v["id"] == voice_id]
    track, = [t for t in root["tracks"] if t["id"] == voice["trackId"]]
    clip, = [c for c in track["clips"] if c["id"] == clip_id]
    perfs = [p for p in clip.get("vocalPerformances", ()) if p["voiceId"] == voice_id]
    if len(perfs) != 1 or not clip.get("enabled", True) or not 1 <= len(phones) <= 2048:
        raise ValueError("expected one active timed performance for "+voice_id)
    perf = perfs[0]
    window = read_core_lyric_window(raw, track["id"], 0, end, size, checks)
    notes = {n.id: n for n in window.notes if n.clip_id == clip_id}
    allowed = set(perf.get("noteIds", notes))
    if not allowed <= notes.keys():
        raise ValueError("performance references outside "+clip_id)
    units = {u["id"]: u for u in lyrics["units"]}
    links = {}
    for link in window.alignments:
        if link.voice_id != voice_id or not any(n in allowed for n in link.note_ids):
            continue
        for uid in link.unit_ids:
            if uid in links:
                raise ValueError("ambiguous alignment "+uid)
            links[uid] = link
    grouped = {}
    seen = set()
    for ph in phones:
        link = links.get(ph.unit_id)
        if not link or ph.alphabet != "ipa" or ph.namespace is not None:
            raise ValueError("unbound or unsupported phone "+ph.id)
        nid = ph.note_id
        if nid is None and len(link.note_ids) == 1:
            nid = link.note_ids[0]
        if nid not in allowed or nid not in link.note_ids:
            raise ValueError("ambiguous or conflicting note "+ph.id)
        grouped.setdefault(nid, []).append(ph)
        seen.add(ph.unit_id)
    if seen != links.keys() or set(grouped) != allowed:
        raise ValueError("incomplete timed coverage for "+voice_id)
    result = []
    for nid in sorted(grouped, key=lambda key: notes[key].start_tick):
        note = notes[nid]
        if note.pitch is None or not 36 <= note.pitch <= 96 or note.probability != 1 or note.velocity == 0:
            raise ValueError("unsupported note "+nid)
        rows = []
        consumed = set()
        for uid, events in groupby(grouped[nid], key=lambda ph: ph.unit_id):
            seq = list(events)
            if uid in consumed or len(seq) > 2 or (rows and seq[0].start_tick != rows[-1]["end"]):
                raise ValueError("noncontiguous unit "+uid)
            consumed.add(uid)
            if len(seq) == 2 and seq[0].end_tick != seq[1].start_tick:
                raise ValueError("gap or overlap "+uid)
            u = units[uid]
            langs = {r.get("language", "") for r in u.get("phonetics", ()) if r.get("alphabet") == "ipa"}
            if len(langs) > 1:
                raise ValueError("ambiguous IPA language "+uid)
            rows.append(dict(unit=uid, alignment=links[uid].id, events=[p.id for p in seq],
                             text=window.unit_text[uid], reading=u.get("pronunciation"),
                             language=next(iter(langs), ""), start=seq[0].start_tick,
                             vowel=seq[-1].start_tick, end=seq[-1].end_tick,
                             onset=seq[0].symbol if len(seq) == 2 else "", nucleus=seq[-1].symbol))
        if note.start_tick not in (rows[0]["start"], rows[0]["vowel"]) or note.end_tick != rows[-1]["end"]:
            raise ValueError("note boundaries "+nid)
        if result and result[-1]["end"] > rows[0]["start"]:
            raise ValueError("overlapping note "+nid)
        result.append(dict(id=nid, start=note.start_tick, end=note.end_tick, key=note.pitch,
                           velocity=note.velocity if note.velocity is not None else default_velocity, rows=rows))
    tempo = []
    for change in root["timeline"]["tempoChanges"]:
        value = change["bpm"]
        if not isinstance(value, (int, Decimal)) or not 1 <= value <= 1000:
            raise ValueError("unsupported tempo")
        bpm = Fraction(value)
        if max(bpm.numerator, bpm.denominator) > 0xffffffff:
            raise ValueError("unsupported tempo ratio")
        tempo.append((change["at"], bpm.numerator, bpm.denominator))
    if not 1 <= len(tempo) <= 256 or sum(len(n["rows"]) for n in result) > 1024:
        raise ValueError("phrase limits")
    by_id = {n["id"]: n for n in result}
    budget = 4096
    for curve in perf.get("pitchCurves", ()):
        note = by_id.get(curve["targetNoteId"])
        if (not note or "curve" in note or curve["unit"] != "cents"
                or curve["interpolation"] not in ("step", "linear") or not curve["points"]):
            raise ValueError("unsupported or duplicate pitch curve "+curve["id"])
        points = []
        for point in curve["points"]:
            tick = clip["start"] + point["at"]
            cents = point["value"]
            if (type(point["at"]) is not int or not note["start"] <= tick <= note["end"]
                    or (points and tick <= points[-1][0]) or type(cents) not in (int, Decimal)
                    or not -2400 <= cents <= 2400):
                raise ValueError("pitch point outside note or range "+curve["id"])
            if points and curve["interpolation"] == "linear":
                left, value = points[-1]
                for split, _, _ in tempo:
                    if left < split < tick:
                        points.append((split, value+(float(cents)-value)*(split-left)/(tick-left)))
            points.append((tick, float(cents)))
            if len(points) > budget:
                raise ValueError("pitch point limit")
        budget -= len(points)
        note["curve"] = dict(id=curve["id"], linear=curve["interpolation"] == "linear", points=points)
    techniques = perf.get("techniques", [])
    if not isinstance(techniques, list) or len(techniques) > 1024:
        raise ValueError("technique list")
    ids = set()
    kinds = ("scoop", "vibrato", "fall", "accent")
    for item in techniques:
        if not isinstance(item, dict) or set(item)-{"id","targetNoteId","start","duration","kind","intensity"}:
            raise ValueError("unsupported technique fields")
        uid = item.get("id")
        target = item.get("targetNoteId")
        strength = item.get("intensity", Decimal(".5"))
        if (not isinstance(uid, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", uid)
                or uid in ids or not isinstance(target, str) or target not in by_id
                or type(item.get("start")) is not int or type(item.get("duration")) is not int
                or type(strength) not in (int, Decimal) or not 0 <= strength <= 1
                or item.get("kind") not in kinds):
            raise ValueError("invalid or unsupported pitch technique "+str(uid))
        ids.add(uid)
        note = by_id[target]
        left = clip["start"] + item["start"]
        right = left + item["duration"]
        if not note["start"] <= left < right <= note["end"]:
            raise ValueError("technique outside target "+uid)
        if not strength:
            continue
        if item["kind"] == "accent":
            if "accent" in note:
                raise ValueError("multiple accents on note "+uid)
            note["accent"] = dict(id=uid, start=left, end=right, kind="accent", intensity=float(strength))
            continue
        if "curve" in note:
            raise ValueError("explicit pitch conflicts with technique "+uid)
        spans = note.setdefault("gestures", [])
        if any(item["kind"] == g["kind"] and left < g["end"] and right > g["start"] for g in spans):
            raise ValueError("overlapping pitch technique "+uid)
        spans.append(dict(id=uid, start=left, end=right, kind=item["kind"], intensity=float(strength)))
    for note in result:
        if "gestures" in note:
            note["gestures"].sort(key=lambda g: g["start"])
    return dict(voice=voice_id, clip=clip_id, performance=perf["id"], ppq=root["ppq"],
                tempo=tempo, notes=result, excluded=sorted(set(perf)-{"id","voiceId","noteIds","phonemeEvents","pitchCurves","techniques"}))


def encode(plan):
    """Private little-endian worker packet. Keep IDs and exclusions in the host plan."""
    pitched = any("curve" in n for n in plan["notes"])
    gestures = any(n.get("gestures") or "accent" in n for n in plan["notes"])
    out = bytearray(b"LSP3" if gestures else b"LSP2" if pitched else b"LSP1")
    out.extend(pack("<III", plan["ppq"], len(plan["tempo"]), len(plan["notes"])))
    for change in plan["tempo"]:
        out.extend(pack("<QII", *change))
    for n in plan["notes"]:
        out.extend(pack("<QQIII", n["start"], n["end"], n["key"], n["velocity"], len(n["rows"])))
        for r in n["rows"]:
            out.extend(pack("<QQQ", r["start"], r["vowel"], r["end"]))
            for key in ("text", "reading", "language", "onset", "nucleus"):
                value = (r[key] or "").encode("utf8")
                if len(value) > 4096 or b"\0" in value:
                    raise ValueError("invalid string "+r["unit"])
                out.extend(pack("<I", len(value)))
                out.extend(value)
        if pitched or gestures:
            curve = n.get("curve", {})
            points = curve.get("points", ())
            out.extend(pack("<II", len(points), curve.get("linear", False)))
            for tick, cents in points:
                out.extend(pack("<Qd", tick, cents))
        if gestures:
            spans = list(n.get("gestures", ()))
            if "accent" in n:
                spans.append(n["accent"])
            out.extend(pack("<I", len(spans)))
            for g in spans:
                kind = ("scoop", "vibrato", "fall", "accent").index(g["kind"])
                out.extend(pack("<IQQd", kind, g["start"], g["end"], g["intensity"]))
    return bytes(out)
