"""Compose three bounded Core generation candidates into one detached Phrase."""

from dataclasses import asdict, dataclass, replace
import json

from . import ArtifactIdentity, ByteSequence, SdkError
from ._bass_generation import BassCandidate, BassGenerationRequest, BassProvider, _verify_bass_candidate, generate_bass
from ._core import CoreInspection
from ._json import _append_validated_array_members
from ._melody_generation import (MelodyCandidate, MelodyGenerationRequest, MelodyProvider, _ID,
                                 _verify_melody_candidate, generate_melody)
from ._rhythm_generation import (RhythmCandidate, RhythmGenerationRequest, RhythmProvider,
                                 _verify_rhythm_candidate, generate_rhythm)
from ._validation import _inspect_edition_core


@dataclass(frozen=True, slots=True)
class PhraseGenerationRequest:
    id: str
    melody: MelodyGenerationRequest
    bass: BassGenerationRequest
    rhythm: RhythmGenerationRequest


@dataclass(frozen=True, slots=True)
class PhraseProviders:
    melody: MelodyProvider | None = None
    bass: BassProvider | None = None
    rhythm: RhythmProvider | None = None


@dataclass(frozen=True, slots=True)
class PhraseCandidate:
    request_id: str
    base_identity: ArtifactIdentity
    melody: MelodyCandidate
    bass: BassCandidate
    rhythm: RhythmCandidate


@dataclass(frozen=True, slots=True)
class PhraseCoreOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection
    candidate: PhraseCandidate


def _capture_part(part):
    if not isinstance(part.protected_ranges, (list, tuple)):
        return part
    protected = tuple(tuple(area) if isinstance(area, (list, tuple)) else area for area in part.protected_ranges)
    return replace(part, protected_ranges=protected)


def _capture_request(request):
    if (not isinstance(request, PhraseGenerationRequest) or not isinstance(request.id, str)
            or not _ID.fullmatch(request.id) or not isinstance(request.melody, MelodyGenerationRequest)
            or not isinstance(request.bass, BassGenerationRequest) or not isinstance(request.rhythm, RhythmGenerationRequest)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Phrase ID and all three part requests.")
    parts = tuple(_capture_part(part) for part in (request.melody, request.bass, request.rhythm))
    if (any(not isinstance(part.id, str) or not isinstance(part.track_id, str) or type(part.start_tick) is not int
            for part in parts) or len({part.id for part in parts}) != 3 or len({part.track_id for part in parts}) != 3
            or len({part.start_tick for part in parts}) != 1):
        raise SdkError("SDK.INVALID_ARGUMENT", "Phrase requires distinct Tracks and request IDs on the same bar.")
    return PhraseGenerationRequest(request.id, *parts)


def generate_phrase(source: bytes, request: PhraseGenerationRequest, max_byte_length: int,
                    providers: PhraseProviders | None = None) -> PhraseCandidate:
    """Generate Melody, Bass and Rhythm candidates over one shared authored bar."""
    proposed = _capture_request(request)
    if providers is None:
        providers = PhraseProviders()
    if not isinstance(providers, PhraseProviders) or any(
        value is not None and not callable(value) for value in (providers.melody, providers.bass, providers.rhythm)
    ):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected callable Phrase providers.")
    original = ByteSequence.capture(source, max_byte_length)
    input_bytes = original.copy_bytes()
    return PhraseCandidate(
        proposed.id, original.identify(),
        generate_melody(input_bytes, proposed.melody, max_byte_length, providers.melody),
        generate_bass(input_bytes, proposed.bass, max_byte_length, providers.bass),
        generate_rhythm(input_bytes, proposed.rhythm, max_byte_length, providers.rhythm),
    )


def materialize_phrase_candidate(source: bytes, request: PhraseGenerationRequest, candidate: PhraseCandidate,
                                 max_byte_length: int) -> PhraseCoreOutput:
    """Verify all three candidates against the original Core, then return one combined Core."""
    proposed = _capture_request(request)
    original = ByteSequence.capture(source, max_byte_length)
    input_bytes = original.copy_bytes()
    identity = original.identify()
    if (not isinstance(candidate, PhraseCandidate) or not isinstance(candidate.base_identity, ArtifactIdentity)
            or candidate.base_identity != identity):
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Phrase generation.")
    _, melody_path, melody = _verify_melody_candidate(input_bytes, proposed.melody, candidate.melody, max_byte_length)
    _, bass_path, bass = _verify_bass_candidate(input_bytes, proposed.bass, candidate.bass, max_byte_length)
    _, rhythm_path, rhythm = _verify_rhythm_candidate(input_bytes, proposed.rhythm, candidate.rhythm, max_byte_length)
    verified = PhraseCandidate(proposed.id, identity, melody, bass, rhythm)
    if candidate != verified or json.dumps(asdict(candidate)) != json.dumps(asdict(verified)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Phrase candidate exceeds its authorized change.")
    output = original
    for path, part in ((melody_path, melody), (bass_path, bass), (rhythm_path, rhythm)):
        output = _append_validated_array_members(output.copy_bytes(), path, tuple(note.as_dict() for note in part.notes),
                                                 max_byte_length)
    return PhraseCoreOutput(original, output, _inspect_edition_core(output), verified)
