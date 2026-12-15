"""Public entry point for scoped Core and OSTFP validation."""

from ._edition_ostfp_validation import EditionOstfpValidationReport, preflight_edition_ostfp, validate_edition_ostfp
from ._package import (
    validate_ostfp,
    validate_ostfp_manifest_structure,
    validate_ostfp_resource_structure,
)
from ._validation import (
    validate_candidate_core_take_groups,
    validate_core_resource_structure,
    validate_core_song_references,
    validate_core_take_groups,
    validate_core_vocal_references,
)
from ._zip import OstfpLimits

__all__ = [
    "EditionOstfpValidationReport",
    "OstfpLimits",
    "preflight_edition_ostfp",
    "validate_candidate_core_take_groups",
    "validate_core_resource_structure",
    "validate_core_song_references",
    "validate_core_take_groups",
    "validate_core_vocal_references",
    "validate_edition_ostfp",
    "validate_ostfp",
    "validate_ostfp_manifest_structure",
    "validate_ostfp_resource_structure",
]
