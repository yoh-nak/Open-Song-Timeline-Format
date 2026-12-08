# SPDX-License-Identifier: MIT
"""Filter a PCM16 or packed PCM24 WAV using the installed Portable DSP C low-pass."""

from contextlib import contextmanager
from functools import partial
from hashlib import sha256
import json
import operator
from pathlib import Path

from pcm16_wav import (
    DEFAULT_BLOCK_FRAMES, _open_pcm_wav, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav,
    resolve_pcm_frame_range,
)
from portable_dsp_filter_wav import (
    CLIPPED_SAMPLES, INCLUDE_CLIPPING_OPTION, REJECT_CLIPPING_OPTION, describe_cutoff_wav,
    describe_fixed_cutoff_preview, preview_fixed_filter, render_fixed_filter, run_cutoff_wav_cli,
)
from portable_dsp_low_pass import OnePoleLowPass
from portable_dsp_native import ABI_VERSION
from portable_dsp_pcm_preview import describe_pcm_plan_preview, measure_pcm_plan
from portable_dsp_wav_identity import check_measurement_stamp, wav_snapshot


def _input_identity_schema():
    digest = {"type": "string", "pattern": "^[0-9a-f]{64}$"}
    frames = {"type": "integer", "minimum": 0}
    source = {"name": {"type": "string", "minLength": 1}, "byteLength": {"type": "integer", "minimum": 1},
              "sha256": digest}
    fields = {"source": {"type": "object", "properties": source, "required": list(source), "additionalProperties": False},
              "cutoffPlanSha256": digest, "startFrame": frames, "frameCount": frames}
    return {"type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}


def _input_identities(source, cutoff_hz, changes, first, count):
    plan = {"cutoffHz": cutoff_hz, "changes": changes}
    canonical = json.dumps(plan, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return {"source": source, "cutoffPlanSha256": sha256(canonical.encode("utf-8")).hexdigest(),
            "startFrame": first, "frameCount": count}


def describe_low_pass_wav():
    return describe_cutoff_wav(
        "portable_dsp_wav_low_pass", "Apply a one-pole low-pass to a PCM16 or packed PCM24 WAV.",
        "one-pole-low-pass",
    )


def process_low_pass_wav(library_path, source, destination, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES,
                         start_frame=None, frame_count=None, expected_input_identities=None, reject_clipping=False,
                         include_clipping=False):
    cutoff_hz = float(cutoff_hz)
    return render_fixed_filter(
        source, destination, prepare=partial(OnePoleLowPass, library_path, cutoff_hz=cutoff_hz),
        filter_name="one-pole-low-pass", parameters={"cutoffHz": cutoff_hz}, block_frames=block_frames,
        start_frame=start_frame, frame_count=frame_count, expected_input_identities=expected_input_identities,
        reject_clipping=reject_clipping, include_clipping=include_clipping,
    )


def describe_low_pass_preview():
    return describe_fixed_cutoff_preview(describe_low_pass_wav(), name="portable_dsp_wav_preview_low_pass",
                                         filter_name="low-pass")


def preview_low_pass_wav(library_path, source, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES,
                         frames_per_window=None, include_clipping=False, start_frame=None, frame_count=None,
                         include_input_identities=False):
    cutoff_hz = float(cutoff_hz)
    return preview_fixed_filter(
        source, prepare=partial(OnePoleLowPass, library_path, cutoff_hz=cutoff_hz),
        filter_name="one-pole-low-pass", parameters={"cutoffHz": cutoff_hz}, block_frames=block_frames,
        frames_per_window=frames_per_window, include_clipping=include_clipping,
        start_frame=start_frame, frame_count=frame_count, include_input_identities=include_input_identities,
    )


def describe_low_pass_retune_wav():
    settings = {
        "cutoffHz": {"type": "number", "exclusiveMinimum": 0, "description": "Initial cutoff below input Nyquist."},
        "changeFrame": {"type": "integer", "minimum": 0, "description": "Zero-based input frame that uses the new cutoff."},
        "targetCutoffHz": {"type": "number", "exclusiveMinimum": 0, "description": "New cutoff below input Nyquist."},
    }
    descriptor = describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_low_pass_retune", "Change the low-pass cutoff at a source frame, retaining filter history.",
        {"abiVersion": ABI_VERSION, "requires": "low-pass-retune"},
        required=settings, optional={"rejectClipping": REJECT_CLIPPING_OPTION,
                                     "includeClipping": INCLUDE_CLIPPING_OPTION}, output=settings,
    )
    descriptor["outputSchema"]["properties"]["clippedSamples"] = CLIPPED_SAMPLES
    return descriptor


def describe_low_pass_plan_wav():
    cutoff = {"type": "number", "exclusiveMinimum": 0, "description": "Cutoff in hertz, below input Nyquist."}
    settings = {
        "cutoffHz": cutoff,
        "changes": {
            "type": "array", "minItems": 1,
            "description": "Cutoff changes in strictly increasing source frame order.",
            "items": {
                "type": "object", "required": ["frame", "cutoffHz"], "additionalProperties": False,
                "properties": {"frame": {"type": "integer", "minimum": 0}, "cutoffHz": cutoff},
            },
        },
    }
    frames = {"type": "integer", "minimum": 0}
    descriptor = describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_low_pass_plan", "Apply ordered low-pass cutoff changes while retaining filter history.",
        {"abiVersion": ABI_VERSION, "requires": "low-pass-retune"},
        required=settings, optional={
            "rejectClipping": REJECT_CLIPPING_OPTION,
            "includeClipping": INCLUDE_CLIPPING_OPTION,
            "startFrame": frames | {"description": "First source frame to write. Defaults to frame zero."},
            "frameCount": frames | {"description": "Frames to write. Defaults to the remaining source frames."},
            "expectedInputIdentities": _input_identity_schema() | {
                "description": "Require the same WAV, cutoff plan and range that were previewed.",
            },
        }, output=settings,
    )
    descriptor["outputSchema"]["properties"].update(startFrame=frames, frameCount=frames, clippedSamples=CLIPPED_SAMPLES)
    descriptor["outputSchema"]["dependentRequired"] = {"startFrame": ["frameCount"], "frameCount": ["startFrame"]}
    return descriptor


def describe_low_pass_plan_preview():
    descriptor = describe_pcm_plan_preview(
        describe_low_pass_plan_wav(), name="portable_dsp_wav_preview_low_pass_plan",
        description="Measure quantized PCM before and after cutoff changes without writing a WAV.",
        plan_fields=("cutoffHz", "changes"),
    )
    descriptor["inputSchema"]["properties"]["includeInputIdentities"] = {"type": "boolean", "default": False}
    descriptor["outputSchema"]["properties"]["inputIdentities"] = _input_identity_schema()
    return descriptor


class _CutoffChanges:
    def __init__(self, processor, channels, changes):
        self.processor = processor
        self.channels = channels
        self.changes = changes
        self.position = 0
        self.next_change = 0

    def process(self, block):
        end = self.position + len(block) // self.channels
        samples = memoryview(block)
        written = 0
        while self.next_change < len(self.changes):
            frame, cutoff_hz = self.changes[self.next_change]
            if frame >= end:
                break
            offset = (frame - self.position) * self.channels
            if offset > written:
                self.processor.process(samples[written:offset])
            self.processor.set_cutoff(cutoff_hz)
            self.next_change += 1
            written = offset
        self.processor.process(samples[written:])
        self.position = end


def _change_frame(value):
    if isinstance(value, bool):
        raise ValueError("The change frame must be an integer.")
    try:
        frame = operator.index(value)
    except TypeError:
        raise ValueError("The change frame must be an integer.") from None
    if frame < 0:
        raise ValueError("The change frame must be nonnegative.")
    return frame


def _prepare_changes(library_path, cutoff_hz, changes):
    @contextmanager
    def prepare(**settings):
        with OnePoleLowPass(library_path, cutoff_hz=cutoff_hz, **settings) as low_pass:
            # Validate every cutoff against the actual source rate before processing.
            for _, target in changes:
                low_pass.set_cutoff(target)
            low_pass.set_cutoff(cutoff_hz)
            processor = _CutoffChanges(low_pass, settings["channels"], changes)
            yield processor
            if processor.next_change != len(changes):
                raise ValueError("The change frame must be inside the input WAV.")

    return prepare


def _process_changes(library_path, source, destination, *, cutoff_hz, changes, block_frames,
                     start_frame=None, frame_count=None, inspect_staged=None, reject_clipping=False, include_clipping=False):
    prepare = _prepare_changes(library_path, cutoff_hz, changes)
    return process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     start_frame=start_frame, frame_count=frame_count, inspect_staged=inspect_staged,
                                     reject_clipping=reject_clipping, include_clipping=include_clipping)


def process_low_pass_retune_wav(library_path, source, destination, *, cutoff_hz, change_frame, target_cutoff_hz,
                                block_frames=DEFAULT_BLOCK_FRAMES, reject_clipping=False, include_clipping=False):
    change_frame = _change_frame(change_frame)
    cutoff_hz, target_cutoff_hz = float(cutoff_hz), float(target_cutoff_hz)
    result = _process_changes(library_path, source, destination, cutoff_hz=cutoff_hz,
                              changes=((change_frame, target_cutoff_hz),), block_frames=block_frames,
                              reject_clipping=reject_clipping, include_clipping=include_clipping)
    return result | {"cutoffHz": cutoff_hz, "changeFrame": change_frame, "targetCutoffHz": target_cutoff_hz}


def _normalize_cutoff_changes(changes):
    if not isinstance(changes, (list, tuple)) or not changes:
        raise ValueError("Expected at least one cutoff change.")
    normalized = []
    for change in changes:
        if not isinstance(change, dict) or set(change) != {"frame", "cutoffHz"}:
            raise ValueError("Each cutoff change requires frame and cutoffHz.")
        position = change["frame"]
        # JSON Schema accepts an integral JSON number such as 1.0 for an integer.
        frame = _change_frame(int(position) if type(position) is float and position.is_integer() else position)
        if normalized and frame <= normalized[-1][0]:
            raise ValueError("Cutoff change frames must be strictly increasing.")
        target = change["cutoffHz"]
        if type(target) not in (int, float):
            raise ValueError("The target cutoff must be numeric.")
        try:
            normalized.append((frame, float(target)))
        except OverflowError:
            raise ValueError("The target cutoff must be finite.") from None
    return normalized


def process_low_pass_plan_wav(library_path, source, destination, *, cutoff_hz, changes,
                              block_frames=DEFAULT_BLOCK_FRAMES, start_frame=None, frame_count=None,
                              expected_input_identities=None, reject_clipping=False, include_clipping=False):
    """Apply a sequence of zero-based cutoff changes without resetting the filter."""
    normalized = _normalize_cutoff_changes(changes)
    cutoff_hz = float(cutoff_hz)
    inspect_staged = None
    if expected_input_identities is not None:
        source = Path(source)
        stamp, identity = wav_snapshot(source)
        with _open_pcm_wav(source, (2, 3, 4)) as (wav, _, _, _):
            first, count = resolve_pcm_frame_range(wav.getnframes(), start_frame, frame_count)
        if expected_input_identities != _input_identities(identity, cutoff_hz, normalized, first, count):
            raise ValueError("The WAV, cutoff plan or frame range does not match the preview input identities.")

        def inspect_staged(_output):
            check_measurement_stamp(source, stamp, operation="low-pass render")

    result = _process_changes(library_path, source, destination, cutoff_hz=cutoff_hz,
                              changes=normalized, block_frames=block_frames, start_frame=start_frame,
                              frame_count=frame_count, inspect_staged=inspect_staged, reject_clipping=reject_clipping,
                              include_clipping=include_clipping)
    return result | {"cutoffHz": cutoff_hz,
                     "changes": [{"frame": frame, "cutoffHz": target} for frame, target in normalized]}


def preview_low_pass_plan_wav(library_path, source, *, cutoff_hz, changes, block_frames=DEFAULT_BLOCK_FRAMES,
                              start_frame=None, frame_count=None, frames_per_window=None, include_clipping=False,
                              include_input_identities=False):
    """Measure the source and quantized low-pass output while retaining filter history."""
    normalized = _normalize_cutoff_changes(changes)
    cutoff_hz = float(cutoff_hz)
    source = Path(source)
    snapshot = wav_snapshot(source) if include_input_identities else None
    result = measure_pcm_plan(
        source, prepare=_prepare_changes(library_path, cutoff_hz, normalized),
        block_frames=operator.index(block_frames), frames_per_window=frames_per_window,
        include_clipping=include_clipping, start_frame=start_frame, frame_count=frame_count,
    )
    if snapshot is not None:
        stamp, identity = snapshot
        check_measurement_stamp(source, stamp, operation="low-pass preview")
        result["inputIdentities"] = _input_identities(
            identity, cutoff_hz, normalized, result.get("startFrame", 0), result.get("frameCount", result["sourceFrames"]),
        )
    return result


def main(argv=None):
    run_cutoff_wav_cli(__doc__, describe_low_pass_wav, process_low_pass_wav, argv,
                       fixed_preview=(describe_low_pass_preview, preview_low_pass_wav),
                       retune=(describe_low_pass_retune_wav, process_low_pass_retune_wav),
                       plan=(describe_low_pass_plan_wav, process_low_pass_plan_wav),
                       preview=(describe_low_pass_plan_preview, preview_low_pass_plan_wav))


if __name__ == "__main__":
    main()
