"""Bounded offline Bass generation for an existing Core 6.0 Clip."""

from collections.abc import Callable
from dataclasses import asdict, dataclass
import json
from typing import Literal

from . import ArtifactIdentity, ByteSequence, SdkError
from ._core import CoreInspection
from ._json import _append_validated_array_members
from ._melody_generation import MelodyGeneratedNote, _ID, _prepare_clip_note_generation
from ._validation import _inspect_edition_core


@dataclass(frozen=True, slots=True)
class BassGenerationRequest:
    id: str
    track_id: str
    clip_id: str
    start_tick: int
    root_pitch: int
    velocity: int | None = None
    protected_ranges: tuple[tuple[int, int], ...] = ()


@dataclass(frozen=True, slots=True)
class BassGenerationContext:
    base_identity: ArtifactIdentity
    track_id: str
    clip_id: str
    start_tick: int
    clip_start_tick: int
    ppq: int
    bass_pitches: tuple[int, int]
    beats_per_bar: int | None = None
    meter: Literal["6/8"] | None = None
    beat_ticks: int | None = None


@dataclass(frozen=True, slots=True)
class BassProviderResult:
    engine_id: str
    engine_version: str
    pitch_indices: tuple[int, ...]


BassProvider = Callable[[BassGenerationContext], BassProviderResult]


@dataclass(frozen=True, slots=True)
class BassGeneratedNote(MelodyGeneratedNote):
    """A Note with a Clip-local start and duration in ticks."""


@dataclass(frozen=True, slots=True)
class BassCandidate:
    request_id: str
    context: BassGenerationContext
    provider: BassProviderResult
    notes: tuple[BassGeneratedNote, ...]


@dataclass(frozen=True, slots=True)
class BassCoreOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection
    candidate: BassCandidate


_GATES = ((0, 2), (2, 1), (3, 1))
_COMPOUND_GATES = ((0, 1), (1, 1))


def _prepare(source, request, limit, expected=None):
    original, scope, path, note_ids = _prepare_clip_note_generation(
        source, request, limit, request_class=BassGenerationRequest,
        part="Bass", notes_in_bar=lambda beats, compound: 2 if compound else beats - 1, expected=expected)
    root, _, fifth = scope.chord_pitches
    context = BassGenerationContext(scope.base_identity, scope.track_id, scope.clip_id, scope.start_tick,
                                    scope.clip_start_tick, scope.ppq, (root, fifth), scope.beats_per_bar,
                                    scope.meter, scope.beat_ticks)
    return original, context, path, note_ids


def _candidate_from(request, context, note_ids, value):
    if (not isinstance(value, BassProviderResult) or not isinstance(value.engine_id, str)
            or not _ID.fullmatch(value.engine_id) or not isinstance(value.engine_version, str)
            or not _ID.fullmatch(value.engine_version) or not isinstance(value.pitch_indices, (tuple, list))
            or len(value.pitch_indices) != len(note_ids)
            or any(type(index) is not int or index not in (0, 1) for index in value.pitch_indices)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Bass provider result.")
    indices = tuple(value.pitch_indices)
    provider = BassProviderResult(value.engine_id, value.engine_version, indices)
    offset = context.start_tick - context.clip_start_tick
    beat_ticks = context.beat_ticks if context.beat_ticks is not None else context.ppq
    gates = _COMPOUND_GATES if context.meter == "6/8" else _GATES[:len(note_ids)]
    notes = tuple(
        BassGeneratedNote(note_id, offset + start * beat_ticks, duration * beat_ticks,
                          context.bass_pitches[choice], request.velocity)
        for note_id, (start, duration), choice in zip(note_ids, gates, indices, strict=True)
    )
    return BassCandidate(request.id, context, provider, notes)


def generate_bass(source: bytes, request: BassGenerationRequest, max_byte_length: int,
                  provider: BassProvider | None = None) -> BassCandidate:
    """Propose a root and fifth pattern in one empty Bass Clip in a 3/4, 4/4 or 6/8 bar."""
    _, context, _, note_ids = _prepare(source, request, max_byte_length)
    engine_id = "org.ostf.bass.compound" if context.meter == "6/8" else "org.ostf.bass.root-fifth"
    choices = provider(context) if provider is not None else BassProviderResult(engine_id, "1", (0, 1, 0)[:len(note_ids)])
    return _candidate_from(request, context, note_ids, choices)


def _verify_bass_candidate(source, request, candidate, max_byte_length):
    if (not isinstance(candidate, BassCandidate) or not isinstance(candidate.context, BassGenerationContext)
            or not isinstance(candidate.context.base_identity, ArtifactIdentity)):
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Bass generation.")
    original, context, path, note_ids = _prepare(source, request, max_byte_length, candidate.context.base_identity)
    expected = _candidate_from(request, context, note_ids, candidate.provider)
    if candidate != expected or json.dumps(asdict(candidate)) != json.dumps(asdict(expected)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Bass candidate exceeds its authorized change.")
    return original, path, expected


def materialize_bass_candidate(source: bytes, request: BassGenerationRequest, candidate: BassCandidate,
                               max_byte_length: int) -> BassCoreOutput:
    """Verify the candidate and return a separate Core with the selected Clip's Notes inserted."""
    original, path, expected = _verify_bass_candidate(source, request, candidate, max_byte_length)
    output = _append_validated_array_members(original.copy_bytes(), path, tuple(note.as_dict() for note in expected.notes),
                                             max_byte_length)
    return BassCoreOutput(original, output, _inspect_edition_core(output), expected)
