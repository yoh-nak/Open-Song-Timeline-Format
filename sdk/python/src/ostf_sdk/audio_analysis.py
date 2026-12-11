"""Public entry point for comparing bound WAVE samples and checking PCM audits."""

from . import (
    PCM_WAVE_S16LE_DECODER,
    PCM_WAVE_S24LE_DECODER,
    PcmComparisonUnavailableError,
    recompute_implementation_observation_pcm,
    verify_packaged_pcm_audit,
    verify_packaged_pcm_audit_origins,
    verify_pcm_audit_record,
    verify_pcm_audit_scope,
)

__all__ = [
    "PCM_WAVE_S16LE_DECODER",
    "PCM_WAVE_S24LE_DECODER",
    "PcmComparisonUnavailableError",
    "recompute_implementation_observation_pcm",
    "verify_packaged_pcm_audit",
    "verify_packaged_pcm_audit_origins",
    "verify_pcm_audit_record",
    "verify_pcm_audit_scope",
]
