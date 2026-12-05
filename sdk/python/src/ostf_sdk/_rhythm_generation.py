"""Bounded offline Rhythm generation for one Drum Kit and existing Core Clip."""

from collections.abc import Callable
from dataclasses import asdict, dataclass
import json
from typing import Literal

from . import ArtifactIdentity, ByteSequence, SdkError
from ._core import CoreInspection
from ._json import _append_validated_array_members
from ._melody_generation import _ID, _prepare_clip_scope, _rows
from ._validation import _inspect_edition_core


@dataclass(frozen=True, slots=True)
class RhythmGenerationRequest:
    id: str
    track_id: str
    clip_id: str
    start_tick: int
    kit_id: str
    kick_slot_id: str
    snare_slot_id: str
    hat_slot_id: str
    velocity: int | None = None
    protected_ranges: tuple[tuple[int, int], ...] = ()


@dataclass(frozen=True, slots=True)
class RhythmGenerationContext:
    base_identity: ArtifactIdentity
    track_id: str
    clip_id: str
    start_tick: int
    clip_start_tick: int
    ppq: int
    kit_id: str
    slot_ids: tuple[str, str, str]
    beats_per_bar: int | None = None
    meter: Literal["6/8"] | None = None


@dataclass(frozen=True, slots=True)
class RhythmHit:
    """Select one eighth-note step and a slot index within the three role assignments."""
    step: int
    slot_index: int


@dataclass(frozen=True, slots=True)
class RhythmProviderResult:
    engine_id: str
    engine_version: str
    hits: tuple[RhythmHit, ...]


RhythmProvider = Callable[[RhythmGenerationContext], RhythmProviderResult]


@dataclass(frozen=True, slots=True)
class RhythmGeneratedNote:
    id: str
    start: int
    duration: int
    sound_slot_id: str
    velocity: int | None = None

    def as_dict(self) -> dict[str, object]:
        result = dict(id=self.id, start=self.start, duration=self.duration, soundSlotId=self.sound_slot_id)
        if self.velocity is not None:
            result["velocity"] = self.velocity
        return result


@dataclass(frozen=True, slots=True)
class RhythmCandidate:
    request_id: str
    context: RhythmGenerationContext
    provider: RhythmProviderResult
    notes: tuple[RhythmGeneratedNote, ...]


@dataclass(frozen=True, slots=True)
class RhythmCoreOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection
    candidate: RhythmCandidate


_PATTERN = tuple(RhythmHit(step, slot) for step, slot in
                 ((0, 0), (0, 2), (1, 2), (2, 1), (2, 2), (3, 2), (4, 0), (4, 2), (5, 2), (6, 1), (6, 2), (7, 2)))
_COMPOUND_PATTERN = tuple(RhythmHit(step, slot) for step, slot in
                          ((0, 0), (0, 2), (1, 2), (2, 2), (3, 1), (3, 2), (4, 2), (5, 2)))


def _valid_id(value):
    return isinstance(value, str) and _ID.fullmatch(value) is not None


def _prepare(source, request, limit, expected=None):
    if not isinstance(request, RhythmGenerationRequest):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Rhythm request.")
    slots = (request.kick_slot_id, request.snare_slot_id, request.hat_slot_id)
    if not all(map(_valid_id, (request.kit_id, *slots))) or len(set(slots)) != 3:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Kit ID and three distinct Sound Slot IDs.")
    scope = _prepare_clip_scope(source, request, limit, request_class=RhythmGenerationRequest,
                                 part="Rhythm", notes_in_bar=lambda _beats, _compound: 0, expected=expected)
    if scope.ppq % 4:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Rhythm requires exact sixteenth-note ticks.")
    track = scope.root["tracks"][scope.path[1]]
    if track.get("drumKitId") != request.kit_id:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The requested Drum Kit is not assigned to the Track.")
    kits = scope.root.get("drumKits", [])
    if not isinstance(kits, list) or any(not isinstance(kit, dict) for kit in kits):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a list of Drum Kits.")
    matched = [kit for kit in kits if kit.get("id") == request.kit_id]
    if not matched:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The Track's Drum Kit does not resolve.")
    if len(matched) > 1:
        raise SdkError("SDK.INVALID_STRUCTURE", "The assigned Drum Kit ID is duplicated.")
    members = matched[0].get("soundSlotIds")
    if (not isinstance(matched[0].get("name"), str) or not isinstance(members, list)
            or not all(map(_valid_id, members)) or len(set(members)) != len(members)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Drum Kit membership.")
    declared = {value["id"] for value in _rows(scope.root["soundSlots"])}
    if any(member not in declared for member in members) or any(slot not in members for slot in slots):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The Rhythm slots must belong to the selected Drum Kit.")
    if any(note.get("soundSlotId") not in members for clip in track["clips"] for note in clip["notes"]):
        raise SdkError("SDK.INVALID_STRUCTURE", "An authored Drum Track Note is outside its Drum Kit.")
    meter = "6/8" if scope.compound_meter else None
    beats = 3 if scope.beats == 3 and not scope.compound_meter else None
    context = RhythmGenerationContext(scope.identity, request.track_id, request.clip_id, request.start_tick,
                                       scope.clip_start, scope.ppq, request.kit_id, slots, beats, meter)
    return scope, context


def _candidate_from(request, scope, context, value):
    steps = scope.beats * 2
    if (not isinstance(value, RhythmProviderResult) or not _valid_id(value.engine_id) or not _valid_id(value.engine_version)
            or not isinstance(value.hits, (list, tuple)) or not 1 <= len(value.hits) <= steps * 3):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Rhythm provider result.")
    pairs = set()
    for hit in value.hits:
        if (not isinstance(hit, RhythmHit) or type(hit.step) is not int or not 0 <= hit.step < steps
                or type(hit.slot_index) is not int or not 0 <= hit.slot_index < 3 or (hit.step, hit.slot_index) in pairs):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected distinct Rhythm hits on the selected bar grid and slots.")
        pairs.add((hit.step, hit.slot_index))
    hits = tuple(RhythmHit(step, slot) for step, slot in sorted(pairs))
    provider = RhythmProviderResult(value.engine_id, value.engine_version, hits)
    offset = context.start_tick - context.clip_start_tick
    notes = []
    for index, hit in enumerate(hits, 1):
        note_id = f"{request.id}.note.{index}"
        if note_id in scope.authored_ids:
            raise SdkError("SDK.INVALID_ARGUMENT", "A generated Note ID already exists.")
        notes.append(RhythmGeneratedNote(note_id, offset + hit.step * (context.ppq // 2), context.ppq // 4,
                                         context.slot_ids[hit.slot_index], request.velocity))
    return RhythmCandidate(request.id, context, provider, tuple(notes))


def generate_rhythm(source: bytes, request: RhythmGenerationRequest, max_byte_length: int,
                    provider: RhythmProvider | None = None) -> RhythmCandidate:
    """Propose a one-bar Rhythm for three explicit Drum Kit slots."""
    scope, context = _prepare(source, request, max_byte_length)
    engine_id = "org.ostf.rhythm.compound" if scope.compound_meter else "org.ostf.rhythm.backbeat"
    hits = _COMPOUND_PATTERN if scope.compound_meter else tuple(hit for hit in _PATTERN if hit.step < scope.beats * 2)
    choice = provider(context) if provider is not None else RhythmProviderResult(engine_id, "1", hits)
    return _candidate_from(request, scope, context, choice)


def _verify_rhythm_candidate(source, request, candidate, max_byte_length):
    if (not isinstance(candidate, RhythmCandidate) or not isinstance(candidate.context, RhythmGenerationContext)
            or not isinstance(candidate.context.base_identity, ArtifactIdentity)):
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Rhythm generation.")
    scope, context = _prepare(source, request, max_byte_length, candidate.context.base_identity)
    expected = _candidate_from(request, scope, context, candidate.provider)
    if candidate != expected or json.dumps(asdict(candidate)) != json.dumps(asdict(expected)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Rhythm candidate exceeds its authorized change.")
    return scope.original, scope.path, expected


def materialize_rhythm_candidate(source: bytes, request: RhythmGenerationRequest, candidate: RhythmCandidate,
                                 max_byte_length: int) -> RhythmCoreOutput:
    """Verify the Rhythm candidate and return a separate Core with its selected Clip edited."""
    original, path, expected = _verify_rhythm_candidate(source, request, candidate, max_byte_length)
    output = _append_validated_array_members(original.copy_bytes(), path,
                                             tuple(note.as_dict() for note in expected.notes), max_byte_length)
    return RhythmCoreOutput(original, output, _inspect_edition_core(output), expected)
