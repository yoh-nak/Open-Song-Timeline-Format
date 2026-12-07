"""Bounded offline Harmony generation for standalone OSTF Core 6.0."""

from collections.abc import Callable
from dataclasses import dataclass, replace
import re
from typing import Literal

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._core import CoreInspection
from ._json import _append_validated_array_members, parse_json
from ._validation import _inspect_edition_core

_STEPS = "CDEFGAB"
_NATURAL_NOTES = (0, 2, 4, 5, 7, 9, 11)
_MINOR_KEYS = frozenset("Ab Eb Bb F C G D A E B F# C# G# D# A#".split())
_MODES = {
    "major": (frozenset("Cb Gb Db Ab Eb Bb F C G D A E B F# C#".split()), _NATURAL_NOTES),
    "minor": (_MINOR_KEYS, (0, 2, 3, 5, 7, 8, 10)),
    "harmonic-minor": (_MINOR_KEYS, (0, 2, 3, 5, 7, 8, 11)),
}
_RECIPES = {
    "tonic": ((1, 4, 5, 1), (1, 2, 5, 1), (1, 6, 5, 1), (1, 6, 4, 1)),
    "dominant": ((1, 6, 2, 5), (1, 4, 2, 5), (1, 6, 4, 5), (1, 2, 7, 5)),
    "plagal": ((1, 6, 4, 1), (1, 2, 4, 1), (1, 5, 4, 1), (1, 3, 4, 1)),
}
_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", re.ASCII)


@dataclass(frozen=True, slots=True)
class HarmonyGenerationRequest:
    id: str
    start_tick: int
    key: str
    protected_ranges: tuple[tuple[int, int], ...] = ()
    ending: Literal["tonic", "dominant", "plagal"] | None = None
    mode: Literal["major", "minor", "harmonic-minor"] | None = None
    seed: int | None = None


@dataclass(frozen=True, slots=True)
class HarmonyGenerationContext:
    base_identity: ArtifactIdentity
    key: str
    ppq: int
    start_tick: int
    ticks_per_bar: int
    ending: Literal["tonic", "dominant", "plagal"] | None = None
    mode: Literal["major", "minor", "harmonic-minor"] | None = None
    seed: int | None = None
    meter: Literal["3/4", "4/4", "6/8"] | None = None


@dataclass(frozen=True, slots=True)
class HarmonyProviderResult:
    engine_id: str
    engine_version: str
    degrees: tuple[int, ...]


HarmonyProvider = Callable[[HarmonyGenerationContext], HarmonyProviderResult]


@dataclass(frozen=True, slots=True)
class HarmonyGeneratedChord:
    id: str
    start: int
    duration: int
    label: str
    root: tuple[str, int]
    intervals: tuple[int, ...]

    def as_dict(self) -> dict[str, object]:
        """Return the Core Chord object with its existing JSON field names."""
        return dict(id=self.id, start=self.start, duration=self.duration, label=self.label,
                    root=dict(step=self.root[0], alter=self.root[1]), intervals=self.intervals)


@dataclass(frozen=True, slots=True)
class HarmonyCandidate:
    request_id: str
    context: HarmonyGenerationContext
    provider: HarmonyProviderResult
    chords: tuple[HarmonyGeneratedChord, ...]


@dataclass(frozen=True, slots=True)
class HarmonyCoreOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection
    candidate: HarmonyCandidate


def _row(value):
    if not isinstance(value, dict):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Score object.")
    return value


def _tick(value):
    return type(value) in (int, float) and 0 <= value <= MAX_SAFE_INTEGER and int(value) == value


def _harmony_bars(values, ppq, start):
    spans = []
    selected = 0
    for value in values:
        declaration = _row(value)
        at, numerator, denominator = (declaration.get(field) for field in ("at", "numerator", "denominator"))
        if (not _tick(at) or not _tick(numerator) or not 1 <= numerator <= 64 or not _tick(denominator)
                or denominator not in (1, 2, 4, 8, 16, 32, 64)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony meter declaration.")
        at, numerator, denominator = int(at), int(numerator), int(denominator)
        width, remainder = divmod(4 * ppq * numerator, denominator)
        increasing = at > spans[-1][0] if spans else at == 0
        if not increasing or (at <= start and (remainder or (spans and (at - spans[-1][0]) % spans[-1][1]))):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Harmony generation needs increasing meter changes on whole-bar boundaries.")
        if at <= start:
            selected = len(spans)
        spans.append((at, width, numerator, denominator))
    meter = None
    if spans:
        at, width, numerator, denominator = spans[selected]
        meter = {(3, 4): "3/4", (4, 4): "4/4", (6, 8): "6/8"}.get((numerator, denominator))
    if meter is None:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Harmony generation requires 3/4, 4/4 or 6/8 in the selection.")
    end = start + 4 * width
    if not _tick(end) or (start - at) % width:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected four complete bars within the Score timeline.")
    if selected + 1 < len(spans) and spans[selected + 1][0] < end:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The four Harmony bars must stay in one meter span.")
    return meter, width, end


def _identifier(value):
    return isinstance(value, str) and _ID.fullmatch(value) is not None


def _scale_pitch(key, degree, scale):
    tonic = _STEPS.index(key[0])
    alter = {"b": -1, "#": 1}.get(key[-1], 0)
    octave, step = divmod(tonic + degree - 1, 7)
    pitch = _NATURAL_NOTES[tonic] + alter + scale[degree - 1]
    return _STEPS[step], pitch - _NATURAL_NOTES[step] - 12 * octave


def _matches_pitch(value, tonic):
    pitch = _row(value)
    return pitch.get("step") == tonic[0] and type(pitch.get("alter")) in (int, float) and pitch["alter"] == tonic[1]


def _validate_key_context(root, timeline, tonic, mode, start, end):
    _, scale = _MODES[mode]
    key = _row(root["song"]).get("key")
    changes = timeline.get("keyChanges", [])
    if not isinstance(changes, list) or any(not _tick(_row(change).get("at")) or not change["at"] or change["at"] < end
                                             for change in changes):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The generation range and preceding context need a fixed key.")
    if "key" in _row(root["song"]) and _row(key).get("state") != "unspecified":
        key_mode = "minor" if mode == "harmonic-minor" else mode
        if (key.get("state") != "tonal" or key.get("mode") != key_mode
                or not _matches_pitch(key.get("tonic"), tonic)):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "The requested key conflicts with the Score key.")
    for value in _row(root["harmony"])["scales"]:
        entry = _row(value)
        at, duration = entry.get("start"), entry.get("duration")
        if not _tick(at) or not _tick(duration) or not duration or duration > MAX_SAFE_INTEGER - at:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Scale range.")
        if at >= end or at + duration <= start:
            continue
        intervals = entry.get("intervals")
        if ("targets" in entry or not _matches_pitch(entry.get("tonic"), tonic)
                or not isinstance(intervals, list) or len(intervals) != len(scale)
                or any(type(offset) not in (int, float) for offset in intervals)
                or any(offset not in intervals for offset in scale)):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "The requested key conflicts with an active Scale or its scope.")


def _read_context(source, request, max_byte_length):
    if (not isinstance(request, HarmonyGenerationRequest) or not _identifier(request.id) or len(request.id) > 120
            or type(request.start_tick) is not int or not _tick(request.start_tick)
            or not isinstance(request.key, str)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a request ID, start Tick and spelled tonic.")
    identifier, start, key = request.id, request.start_tick, request.key
    mode = "major" if request.mode is None else request.mode
    if mode not in ("major", "minor", "harmonic-minor") or key not in _MODES[mode][0]:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a supported tonic in major, natural minor or harmonic minor.")
    ending = request.ending
    if ending not in (None, "tonic", "dominant", "plagal"):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a tonic, dominant or plagal Harmony ending.")
    seed = request.seed
    if seed is not None and (type(seed) is not int or not 0 <= seed <= 0xffffffff):
        raise SdkError("SDK.INVALID_ARGUMENT", "Harmony seed must be an unsigned 32-bit integer.")
    protected = request.protected_ranges
    if not isinstance(protected, (list, tuple)) or len(protected) > 128:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected at most 128 protected Source Tick ranges.")
    original = ByteSequence.capture(source, max_byte_length)
    inspection = _inspect_edition_core(original)
    if inspection.version != "6.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Core 6.0.0.")
    ppq = inspection.ppq
    data = original.copy_bytes()
    root = _row(parse_json(data))
    timeline = _row(root["timeline"])
    meter_signature, ticks_per_bar, end = _harmony_bars(timeline["meterChanges"], ppq, start)
    if "duration" in timeline and (not _tick(timeline["duration"]) or end > timeline["duration"]):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected four complete bars within the Score timeline.")
    for value in protected:
        if (not isinstance(value, (list, tuple)) or len(value) != 2
                or any(type(edge) is not int or not _tick(edge) for edge in value) or value[1] <= value[0]):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid protected Source Tick range.")
        if value[0] < end and start < value[1]:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "The generation range intersects protected material.")
    _validate_key_context(root, timeline, _scale_pitch(key, 1, _MODES[mode][1]), mode, start, end)
    ids = set()
    for value in _row(root["harmony"])["chords"]:
        chord = _row(value)
        chord_id, at, duration = (chord.get(field) for field in ("id", "start", "duration"))
        if (not _identifier(chord_id) or chord_id in ids or not _tick(at) or not _tick(duration)
                or not duration or duration > MAX_SAFE_INTEGER - at):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Chord placement.")
        ids.add(chord_id)
        if at < end and start < at + duration:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "The generation range already contains Harmony Chords.")
    context = HarmonyGenerationContext(original.identify(), key, ppq, start, ticks_per_bar, ending, request.mode, seed,
                                       meter=meter_signature)
    return identifier, original, data, root, context, ids


def _candidate_from(prepared, result):
    identifier, _, _, _, context, ids = prepared
    if (not isinstance(result, HarmonyProviderResult) or not _identifier(result.engine_id)
            or not _identifier(result.engine_version) or not isinstance(result.degrees, (list, tuple))
            or len(result.degrees) != 4 or any(type(degree) is not int or not 1 <= degree <= 7 for degree in result.degrees)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected an identified Harmony provider with four diatonic degrees.")
    provider = HarmonyProviderResult(result.engine_id, result.engine_version, tuple(result.degrees))
    if context.ending is not None and provider.degrees[3] != (5 if context.ending == "dominant" else 1):
        raise SdkError("SDK.INVALID_STRUCTURE", "The Harmony candidate does not end on the requested degree.")
    if context.ending == "plagal" and provider.degrees[2] != 4:
        raise SdkError("SDK.INVALID_STRUCTURE", "A plagal Harmony ending requires degree four before the tonic.")
    _, scale = _MODES[context.mode or "major"]
    chords = []
    for bar, degree in enumerate(provider.degrees):
        chord_id = f"{identifier}.chord.{bar + 1}"
        if chord_id in ids:
            raise SdkError("SDK.INVALID_ARGUMENT", "A generated Chord ID already exists.")
        root = _scale_pitch(context.key, degree, scale)
        intervals = tuple(scale[index % 7] + 12 * (index // 7) - scale[degree - 1]
                          for index in (degree - 1, degree + 1, degree + 3))
        accidental = ("b" if root[1] < 0 else "#") * abs(root[1])
        suffix = "aug" if intervals[2] == 8 else "dim" if intervals[2] == 6 else "m" if intervals[1] == 3 else ""
        label = root[0] + accidental + suffix
        chords.append(HarmonyGeneratedChord(chord_id, context.start_tick + bar * context.ticks_per_bar,
                                            context.ticks_per_bar, label, root,
                                            intervals))
    return HarmonyCandidate(identifier, context, provider, tuple(chords))


def generate_harmony(source: bytes, request: HarmonyGenerationRequest, max_byte_length: int,
                     provider: HarmonyProvider | None = None) -> HarmonyCandidate:
    """Propose four Chords using the built-in offline recipe or a caller's provider."""
    prepared = _read_context(source, request, max_byte_length)
    context = prepared[4]
    seed = context.seed
    index = 0 if seed is None else (((seed ^ (seed >> 16)) * 0x9e3779b9) & 0xffffffff) >> 30
    degrees = _RECIPES[context.ending or "tonic"][index]
    version = "1" if seed is None else "2"
    result = provider(context) if provider is not None else HarmonyProviderResult("org.ostf.harmony.diatonic", version, degrees)
    return _candidate_from(prepared, result)


def materialize_harmony_candidate(source: bytes, request: HarmonyGenerationRequest, candidate: HarmonyCandidate,
                                  max_byte_length: int) -> HarmonyCoreOutput:
    """Revalidate an authorized candidate and return a new standalone Score for review."""
    prepared = _read_context(source, request, max_byte_length)
    _, original, data, root, context, _ = prepared
    if (not isinstance(candidate, HarmonyCandidate) or not isinstance(candidate.context, HarmonyGenerationContext)
            or candidate.context.base_identity != context.base_identity):
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Harmony generation.")
    expected = _candidate_from(prepared, candidate.provider)
    if candidate.context.meter is None:
        candidate = replace(candidate, context=replace(candidate.context, meter=context.meter))
    if candidate != expected:
        raise SdkError("SDK.INVALID_STRUCTURE", "Harmony candidate differs from the requested Score change.")
    if "generation" in root or "extensions" in root:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Harmony changes require review of the existing Score dependencies.")
    output = _append_validated_array_members(data, ("harmony", "chords"), tuple(chord.as_dict() for chord in expected.chords),
                                             max_byte_length)
    return HarmonyCoreOutput(original, output, _inspect_edition_core(output), expected)
