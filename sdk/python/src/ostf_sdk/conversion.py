"""Public entry point for Lite, Core, OSTFP, and bounded MusicXML conversions."""

from ._conversion import ScoreProjection, migrate_core_with_supplied_resources, project_ostfp_to_score
from ._lite import (
    ConversionResult,
    LiteCollapseError,
    LiteConversionLocations,
    LiteCoreConversion,
    LiteOmittedSongField,
    convert_core_to_lite,
    convert_core_to_lite_result,
    convert_lite_to_core,
    convert_ostfp_to_lite,
    convert_ostfp_to_lite_result,
)
from ._musicxml import MusicXmlTempoError
from ._musicxml_repeat import MusicXmlRepeatPreview, preview_musicxml_repeat, stage_musicxml_repeat
from ._musicxml_repeat_package import MusicXmlOstfpRepeatPreview, preview_musicxml_ostfp_repeat, stage_musicxml_ostfp_repeat
from ._musicxml_tempo import MusicXmlInitialTempoPreview, preview_musicxml_initial_tempo, stage_musicxml_initial_tempo

__all__ = [
    "ConversionResult",
    "LiteCollapseError",
    "LiteConversionLocations",
    "LiteCoreConversion",
    "LiteOmittedSongField",
    "MusicXmlInitialTempoPreview",
    "MusicXmlOstfpRepeatPreview",
    "MusicXmlRepeatPreview",
    "MusicXmlTempoError",
    "ScoreProjection",
    "convert_core_to_lite",
    "convert_core_to_lite_result",
    "convert_lite_to_core",
    "convert_ostfp_to_lite",
    "convert_ostfp_to_lite_result",
    "migrate_core_with_supplied_resources",
    "preview_musicxml_initial_tempo",
    "preview_musicxml_ostfp_repeat",
    "preview_musicxml_repeat",
    "project_ostfp_to_score",
    "stage_musicxml_initial_tempo",
    "stage_musicxml_ostfp_repeat",
    "stage_musicxml_repeat",
]
