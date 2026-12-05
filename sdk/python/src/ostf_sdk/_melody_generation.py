"""Bounded offline Melody generation for an existing Core 6.0 Clip."""

from collections.abc import Callable
from dataclasses import asdict, dataclass
import json
import re
from typing import Literal

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._core import CoreInspection
from ._json import _append_validated_array_members, parse_json
from ._validation import _inspect_edition_core, read_core_note_window


_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", re.ASCII)
_NATURAL_PITCHES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
_TRIADS = {(0, 3, 6), (0, 3, 7), (0, 4, 7), (0, 4, 8)}


@dataclass(frozen=True, slots=True)
class MelodyGenerationRequest:
    id: str
    track_id: str
    clip_id: str
    start_tick: int
    root_pitch: int
    velocity: int | None = None
    protected_ranges: tuple[tuple[int, int], ...] = ()


@dataclass(frozen=True, slots=True)
class MelodyGenerationContext:
    base_identity: ArtifactIdentity
    track_id: str
    clip_id: str
    start_tick: int
    clip_start_tick: int
    ppq: int
    chord_pitches: tuple[int, ...]
    beats_per_bar: int | None = None
    meter: Literal["6/8"] | None = None
    beat_ticks: int | None = None


@dataclass(frozen=True, slots=True)
class MelodyProviderResult:
    engine_id: str
    engine_version: str
    pitch_indices: tuple[int, ...]


MelodyProvider = Callable[[MelodyGenerationContext], MelodyProviderResult]


@dataclass(frozen=True, slots=True)
class MelodyGeneratedNote:
    id: str
    start: int
    duration: int
    pitch: int
    velocity: int | None = None

    def as_dict(self) -> dict[str, object]:
        result = dict(id=self.id, start=self.start, duration=self.duration, pitch=self.pitch)
        if self.velocity is not None:
            result["velocity"] = self.velocity
        return result


@dataclass(frozen=True, slots=True)
class MelodyCandidate:
    request_id: str
    context: MelodyGenerationContext
    provider: MelodyProviderResult
    notes: tuple[MelodyGeneratedNote, ...]


@dataclass(frozen=True, slots=True)
class MelodyCoreOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection
    candidate: MelodyCandidate


def _rows(value):
    if not isinstance(value, list) or any(not isinstance(item, dict) for item in value):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected an object array in the Clip generation source.")
    return value


def _tick(value):
    return type(value) in (int, float) and 0 <= value <= MAX_SAFE_INTEGER and int(value) == value


def _range(row):
    at, duration = row.get("start"), row.get("duration")
    if not _tick(at) or not _tick(duration) or not duration or duration > MAX_SAFE_INTEGER - at:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Clip or Chord time range.")
    return int(at), int(at + duration)


def _resolve(rows, identifier, label, part):
    indices = [i for i, row in enumerate(rows) if row.get("id") == identifier]
    if not indices:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", f"{part} {label} does not resolve.")
    if len(indices) != 1:
        raise SdkError("SDK.INVALID_STRUCTURE", f"Duplicate {part} {label} ID.")
    return indices[0]


def _chord_pitches(harmony, start, end, root_pitch, part):
    active = []
    for chord in _rows(harmony["chords"]):
        chord_start, chord_end = _range(chord)
        if chord_start < end and start < chord_end:
            active.append((chord, chord_start, chord_end))
    if len(active) != 1:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"One Chord must cover the {part} bar.")
    chord, chord_start, chord_end = active[0]
    intervals, root = chord.get("intervals"), chord.get("root")
    if (chord_start > start or chord_end < end or not isinstance(root, dict)
            or not isinstance(intervals, list) or len(intervals) != 3
            or not all(_tick(value) for value in intervals) or tuple(intervals) not in _TRIADS):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"{part} requires one structured triad over the complete bar.")
    step, alter = root.get("step"), root.get("alter")
    if (not isinstance(step, str) or step not in _NATURAL_PITCHES or type(alter) not in (int, float)
            or not -2 <= alter <= 2 or int(alter) != alter
            or (_NATURAL_PITCHES[step] + alter) % 12 != root_pitch % 12 or root_pitch + intervals[2] > 127):
        raise SdkError("SDK.INVALID_ARGUMENT", "The MIDI root pitch must fit the Chord and leave room for its triad.")
    return tuple(root_pitch + int(offset) for offset in intervals)


def _validate_selection(input_bytes, root, request, start, end, limit, part, note_count):
    tracks = _rows(root["tracks"])
    track_index = _resolve(tracks, request.track_id, "Track", part)
    track = tracks[track_index]
    clips = _rows(track["clips"])
    clip_index = _resolve(clips, request.clip_id, "Clip", part)
    clip = clips[clip_index]
    clip_start, clip_end = _range(clip)
    track_type = "drum" if part == "Rhythm" else "melodic"
    if (track.get("trackType") != track_type or track.get("enabled") is False or clip.get("enabled") is False
            or clip_start > start or clip_end < end or _rows(clip["notes"])):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Expected an enabled empty Clip in an enabled {track_type} Track spanning the bar.")
    # Check all authored note gates, including temporarily disabled Notes.
    read_core_note_window(input_bytes, start, start, limit, len(input_bytes), track_id=request.track_id)
    note_ids = tuple(f"{request.id}.note.{i}" for i in range(1, note_count + 1))
    authored = set()
    for owner in tracks:
        for other in _rows(owner["clips"]):
            for note in _rows(other["notes"]):
                if note["id"] in note_ids:
                    raise SdkError("SDK.INVALID_ARGUMENT", "A generated Note ID already exists.")
                if part == "Rhythm" and isinstance(note["id"], str):
                    authored.add(note["id"])
                note_start = other["start"] + note["start"]
                if owner is track and note_start < end and start < note_start + note["duration"]:
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", f"The target Track has a Note in the {part} bar.")
    return track_index, clip_index, clip_start, note_ids, authored


@dataclass(frozen=True, slots=True)
class _ClipScope:
    original: ByteSequence
    identity: ArtifactIdentity
    ppq: int
    clip_start: int
    path: tuple[str | int, ...]
    note_ids: tuple[str, ...]
    authored_ids: set[str]
    root: dict
    beats: int
    end: int
    compound_meter: bool


def _prepare_clip_scope(source, request, limit, *, request_class, part, notes_in_bar, expected=None):
    if (not isinstance(request, request_class) or not isinstance(request.id, str)
            or len(request.id) > 120 or not _ID.fullmatch(request.id)
            or not isinstance(request.track_id, str) or not request.track_id
            or not isinstance(request.clip_id, str) or not request.clip_id
            or type(request.start_tick) is not int or not _tick(request.start_tick)
            or (request.velocity is not None and (type(request.velocity) is not int or not 1 <= request.velocity <= 127))):
        raise SdkError("SDK.INVALID_ARGUMENT", f"Invalid {part} request ID, target, timing, pitch or velocity.")
    original = ByteSequence.capture(source, limit)
    identity = original.identify()
    if expected is not None and expected != identity:
        raise SdkError("SDK.STALE_ARTIFACT", f"Core bytes changed since {part} generation.")
    input_bytes = original.copy_bytes()
    inspection = _inspect_edition_core(original)
    if inspection.version != "6.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Core 6.0.0.")
    ppq = inspection.ppq
    start = request.start_tick
    root = parse_json(input_bytes)
    timeline = root["timeline"]
    meters = _rows(timeline["meterChanges"])
    meter = meters[0] if len(meters) == 1 else {}
    compound_meter = part != "Bass" and meter.get("denominator") == 8 and meter.get("numerator") == 6
    beats = 3 if compound_meter else meter.get("numerator")
    if (meter.get("at") != 0 or (not compound_meter and meter.get("denominator") != 4) or beats not in (3, 4)):
        supported = "3/4 or 4/4" if part == "Bass" else "3/4, 4/4 or 6/8"
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"{part} generation requires fixed {supported}.")
    if part == "Melody" and compound_meter and ppq % 2:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "6/8 Melody requires integer dotted-quarter ticks.")
    beats = int(beats)
    ticks_per_bar = beats * ppq
    end = start + ticks_per_bar
    if (not _tick(end) or start % ticks_per_bar
            or ("duration" in timeline and (not _tick(timeline["duration"]) or end > timeline["duration"]))):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected one complete bar within the Score timeline.")
    protected = request.protected_ranges
    if not isinstance(protected, (tuple, list)) or len(protected) > 128:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected at most 128 protected Source Tick ranges.")
    for area in protected:
        if (not isinstance(area, (tuple, list)) or len(area) != 2
                or any(type(edge) is not int or not _tick(edge) for edge in area) or area[0] >= area[1]):
            raise SdkError("SDK.INVALID_ARGUMENT", f"Invalid protected {part} range.")
        if area[0] < end and start < area[1]:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", f"The {part} bar intersects protected material.")
    if any(field in root for field in ("clipChoices", "takeGroups", "generation", "extensions")):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"{part} generation requires separate review of Score dependencies.")
    track_index, clip_index, clip_start, note_ids, authored_ids = _validate_selection(
        input_bytes, root, request, start, end, limit, part, notes_in_bar(beats, compound_meter))
    path = ("tracks", track_index, "clips", clip_index, "notes")
    return _ClipScope(original, identity, ppq, clip_start, path, note_ids, authored_ids, root, beats, end, compound_meter)


def _prepare_clip_note_generation(source, request, limit, *, request_class, part, notes_in_bar, expected=None):
    if (not isinstance(request, request_class) or type(request.root_pitch) is not int or not 0 <= request.root_pitch <= 127):
        raise SdkError("SDK.INVALID_ARGUMENT", f"Invalid {part} request ID, target, timing, pitch or velocity.")
    scope = _prepare_clip_scope(source, request, limit, request_class=request_class, part=part,
                                 notes_in_bar=notes_in_bar, expected=expected)
    start = request.start_tick
    pitches = _chord_pitches(scope.root["harmony"], start, scope.end, request.root_pitch, part)
    context = MelodyGenerationContext(
        scope.identity, request.track_id, request.clip_id, start, scope.clip_start, scope.ppq, pitches,
        2 if scope.compound_meter else 3 if scope.beats == 3 else None,
        "6/8" if scope.compound_meter else None, scope.ppq * 3 // 2 if scope.compound_meter else None,
    )
    return scope.original, context, scope.path, scope.note_ids


def _prepare(source, request, limit, expected=None):
    return _prepare_clip_note_generation(source, request, limit, request_class=MelodyGenerationRequest,
                                         part="Melody", notes_in_bar=lambda beats, compound: 2 if compound else beats,
                                         expected=expected)


def _candidate_from(request, context, note_ids, value):
    if (not isinstance(value, MelodyProviderResult) or not isinstance(value.engine_id, str)
            or not _ID.fullmatch(value.engine_id) or not isinstance(value.engine_version, str)
            or not _ID.fullmatch(value.engine_version) or not isinstance(value.pitch_indices, (tuple, list))
            or len(value.pitch_indices) != len(note_ids)
            or any(type(index) is not int or not 0 <= index < 3 for index in value.pitch_indices)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Melody provider result.")
    choices = tuple(value.pitch_indices)
    provider = MelodyProviderResult(value.engine_id, value.engine_version, choices)
    offset = context.start_tick - context.clip_start_tick
    beat_ticks = context.beat_ticks if context.beat_ticks is not None else context.ppq
    notes = tuple(MelodyGeneratedNote(note_ids[beat], offset + beat * beat_ticks, beat_ticks,
                                      context.chord_pitches[choice], request.velocity)
                  for beat, choice in enumerate(choices))
    return MelodyCandidate(request.id, context, provider, notes)


def generate_melody(source: bytes, request: MelodyGenerationRequest, max_byte_length: int,
                    provider: MelodyProvider | None = None) -> MelodyCandidate:
    """Propose one Note per beat within one empty melodic Clip in fixed 3/4, 4/4 or 6/8."""
    _, context, _, note_ids = _prepare(source, request, max_byte_length)
    if provider is not None:
        choices = provider(context)
    elif context.meter == "6/8":
        choices = MelodyProviderResult("org.ostf.melody.compound", "1", (0, 2))
    else:
        choices = MelodyProviderResult("org.ostf.melody.triad", "1", (0, 1, 2, 1)[:len(note_ids)])
    return _candidate_from(request, context, note_ids, choices)


def _verify_melody_candidate(source, request, candidate, max_byte_length):
    if (not isinstance(candidate, MelodyCandidate) or not isinstance(candidate.context, MelodyGenerationContext)
            or not isinstance(candidate.context.base_identity, ArtifactIdentity)):
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Melody generation.")
    original, context, path, note_ids = _prepare(source, request, max_byte_length, candidate.context.base_identity)
    expected = _candidate_from(request, context, note_ids, candidate.provider)
    if candidate != expected or json.dumps(asdict(candidate)) != json.dumps(asdict(expected)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Melody candidate exceeds its authorized change.")
    return original, path, expected


def materialize_melody_candidate(source: bytes, request: MelodyGenerationRequest, candidate: MelodyCandidate,
                                 max_byte_length: int) -> MelodyCoreOutput:
    """Recheck the candidate and return a separate Core with only the scoped Notes inserted."""
    original, path, expected = _verify_melody_candidate(source, request, candidate, max_byte_length)
    output = _append_validated_array_members(original.copy_bytes(), path, tuple(note.as_dict() for note in expected.notes),
                                             max_byte_length)
    return MelodyCoreOutput(original, output, _inspect_edition_core(output), expected)
