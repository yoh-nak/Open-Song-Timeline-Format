"""Public entry point for score-based generation and candidate materialization."""

from . import (
    BassCandidate, BassCoreOutput, BassGeneratedNote, BassGenerationContext,
    BassGenerationRequest, BassProvider, BassProviderResult,
    HarmonyCandidate, HarmonyCoreOutput, HarmonyGeneratedChord, HarmonyGenerationContext,
    HarmonyGenerationRequest, HarmonyProvider, HarmonyProviderResult,
    MelodyCandidate, MelodyCoreOutput, MelodyGeneratedNote, MelodyGenerationContext,
    MelodyGenerationRequest, MelodyProvider, MelodyProviderResult,
    PhraseCandidate, PhraseCoreOutput, PhraseGenerationRequest, PhraseProviders,
    RhythmCandidate, RhythmCoreOutput, RhythmGeneratedNote, RhythmGenerationContext,
    RhythmGenerationRequest, RhythmHit, RhythmProvider, RhythmProviderResult,
    generate_bass, generate_harmony, generate_melody, generate_phrase, generate_rhythm,
    materialize_bass_candidate, materialize_harmony_candidate, materialize_melody_candidate,
    materialize_ostfp_harmony_candidate, materialize_ostfp_melody_candidate,
    materialize_ostfp_phrase_candidate, materialize_phrase_candidate, materialize_rhythm_candidate,
)

__all__ = [
    "BassCandidate", "BassCoreOutput", "BassGeneratedNote", "BassGenerationContext",
    "BassGenerationRequest", "BassProvider", "BassProviderResult",
    "HarmonyCandidate", "HarmonyCoreOutput", "HarmonyGeneratedChord", "HarmonyGenerationContext",
    "HarmonyGenerationRequest", "HarmonyProvider", "HarmonyProviderResult",
    "MelodyCandidate", "MelodyCoreOutput", "MelodyGeneratedNote", "MelodyGenerationContext",
    "MelodyGenerationRequest", "MelodyProvider", "MelodyProviderResult",
    "PhraseCandidate", "PhraseCoreOutput", "PhraseGenerationRequest", "PhraseProviders",
    "RhythmCandidate", "RhythmCoreOutput", "RhythmGeneratedNote", "RhythmGenerationContext",
    "RhythmGenerationRequest", "RhythmHit", "RhythmProvider", "RhythmProviderResult",
    "generate_bass", "generate_harmony", "generate_melody", "generate_phrase", "generate_rhythm",
    "materialize_bass_candidate", "materialize_harmony_candidate", "materialize_melody_candidate",
    "materialize_ostfp_harmony_candidate", "materialize_ostfp_melody_candidate",
    "materialize_ostfp_phrase_candidate", "materialize_phrase_candidate", "materialize_rhythm_candidate",
]
