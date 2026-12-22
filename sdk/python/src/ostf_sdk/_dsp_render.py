"""Render an explicitly selected serial Portable DSP graph from its reset state."""

import math
import re
import struct
from array import array
from dataclasses import dataclass
from sys import float_info

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._generation_exchange import _inspect_wave_samples, _signed_wave_pcm_samples
from ._json import parse_json
from ._ostfp_host_inventory import inspect_ostfp_host_inventory

_BUFFER_SAMPLES = 8 * 1024 * 1024


def _invalid(message, pointer=None):
    raise SdkError("SDK.INVALID_STRUCTURE", message, pointer=pointer)


def _unsupported(message, pointer=None):
    raise SdkError("SDK.UNSUPPORTED_FORMAT", message, pointer=pointer)


def _count(v):
    return type(v) in (int, float) and 0 <= v <= MAX_SAFE_INTEGER and int(v) == v


def _row(value, pointer=None):
    if not isinstance(value, dict):
        _invalid("Expected a Portable DSP object.", pointer)
    return value


def _list(value, pointer=None):
    if not isinstance(value, list):
        _invalid("Expected a Portable DSP array.", pointer)
    return [_row(item, None if pointer is None else f"{pointer}/{index}") for index, item in enumerate(value)]


def _id(value, pointer=None):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
        _invalid("Invalid Portable DSP ID.", pointer)
    return value


def _fields_only(value, allowed, pointer=None):
    extra = set(value).difference(allowed)
    if not extra:
        return
    if pointer is not None and len(extra) == 1:
        token = extra.pop().replace("~", "~0").replace("/", "~1")
        pointer = f"{pointer}/{token}"
    _unsupported("Unrecognized fields on an executed DSP object.", pointer)


def _coefficient_reader(project, path, resources):
    declarations = None

    def read_coefficients(resource_id, tap_count):
        nonlocal declarations
        data = project.resolve_resource(path, "dspResource", resource_id)
        if declarations is None:
            declarations = {row.get("id"): row for row in _list(resources)}
        declaration = declarations.get(resource_id, {})
        if (declaration.get("kind") != "coefficients" or declaration.get("byteLength") != tap_count * 8
                or data.byte_length != tap_count * 8):
            _invalid("FIR coefficient resource kind or byte length does not match the kernel.")
        return struct.unpack(f"<{tap_count}d", data.copy_bytes())

    return read_coefficients


def _audio_kernel_reader(project, production, production_sha256):
    audio_sources = None

    def read_audio_kernel(asset_id, start, tap_count, source_channels, rate):
        nonlocal audio_sources
        if production is None or production_sha256 is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Audio-asset FIR needs an explicitly pinned Production Session.")
        if production_sha256 != production["sha256"]:
            raise SdkError("SDK.STALE_ARTIFACT", "Audio-asset FIR Production Session digest differs from the DSP pin.")
        path = production["path"]
        if audio_sources is None:
            session = _row(parse_json(project.read_member(path).copy_bytes()))
            audio_sources = {row.get("id"): row for row in _list(session.get("assets"))}
        asset = audio_sources.get(asset_id, {})
        data = project.resolve_resource(path, "productionAsset", asset_id)
        wave = _inspect_wave_samples(data, allow_float=True)
        if not wave:
            _unsupported("Audio-asset FIR requires PCM8, PCM16, PCM24, PCM32 or IEEE Float32 WAV.")
        source_frames, wave_channels, wave_rate, bits, offset, floating_point = wave
        if (asset.get("purpose") != "audioSource" or asset.get("sampleRateHz") != rate or wave_rate != rate
                or asset.get("audioChannels") != source_channels or wave_channels != source_channels
                or asset.get("frameCount") != source_frames or tap_count > source_frames - start):
            _invalid("Audio-asset FIR range, sample rate or channel mapping differs from the bound source.")
        alignment = wave_channels * (bits // 8)
        size = tap_count * alignment
        payload = data.copy_range(offset + start * alignment, size, size)
        if floating_point:
            pcm = tuple(value for value, in struct.iter_unpack("<f", payload))
            if not all(map(math.isfinite, pcm)):
                _invalid("Audio-asset FIR coefficients must be finite.")
        elif bits == 8:
            pcm = tuple((value - 128) / 128 for value in payload)
        else:
            scale = 1 << (bits - 1)
            pcm = tuple(sample / scale for sample in _signed_wave_pcm_samples(payload, bits))
        return tuple(pcm[channel::wave_channels] for channel in range(wave_channels))

    return read_audio_kernel


def _check_dsp_for_visit_edit(project, path, document, max_checks, source_graphs=(), production=None):
    """Check the saved dependencies of supported Visit effect graphs without executing them."""
    remaining = max_checks
    read_coefficients = _coefficient_reader(project, path, document.get("resources"))
    read_audio_kernel = _audio_kernel_reader(project, production, document.get("productionSha256"))
    for graph_index, graph in enumerate(_list(document.get("graphs"))):
        inputs, nodes, edges = (_list(graph.get(key)) for key in ("inputs", "nodes", "connections"))
        remaining -= 1 + len(inputs) + len(nodes) + len(edges)
        if remaining < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Visit DSP dependency check limit exceeded.")
        _fields_only(graph, {"id", "name", "description", "role", "sampleRateHz", "channels", "arithmetic", "initialization",
                             "compensationFrames", "tailFrames", "inputs", "nodes", "connections", "parameters"})
        main = next((port for port in inputs if port.get("binding") == "main"), None)
        detector = next((port for port in inputs if port.get("binding") == "sidechain"), None)
        if (graph.get("role") not in ("effect", "utility") or main is None or len(inputs) != (2 if detector else 1)
                or main.get("required") is not True or main.get("channels") != graph.get("channels")
                or _list(graph.get("parameters")) or not nodes):
            _unsupported("Visit Comp edits require fixed effects with one required main input.")
        for port in inputs:
            _fields_only(port, {"id", "binding", "channels", "required", "description"})
        channels = graph.get("channels")

        def no_kernel(*_args):
            _unsupported("This Visit sidechain graph cannot use a kernel.")

        if source_graphs and _id(graph.get("id")) in source_graphs:
            node = nodes[0]
            kernel = _row(node.get("kernel")) if node.get("kind") == "fir" else {}
            fixed_fir = kernel.get("kind") in {"inline", "resource", "audioAsset"}
            supported_node = (node.get("kind") == "gain" or
                              (node.get("kind") == "saturator" and node.get("algorithm") == "hard-clip") or fixed_fir)
            if (graph.get("role") != "effect" or channels not in (1, 2) or detector
                    or len(nodes) != 1 or not supported_node):
                _unsupported("Visit detector source effects require a single fixed gain, hard-clip or fixed-coefficient FIR node.")
            if fixed_fir:
                if kernel["kind"] == "audioAsset":
                    tap_count = kernel.get("frameCount")
                elif kernel["kind"] == "resource":
                    tap_count = kernel.get("coefficientCount")
                else:
                    coefficients = kernel.get("coefficients")
                    tap_count = len(coefficients) if isinstance(coefficients, list) else 0
                width = channels if kernel["kind"] == "audioAsset" and kernel.get("channelMapping") == "parallel" else 1
                if _count(tap_count):
                    remaining -= int(tap_count) * width
                if remaining < 0:
                    raise SdkError("SDK.RESOURCE_LIMIT", "Visit DSP dependency check limit exceeded.")
            _order_stages(graph, graph_index, channels, _id(main.get("id")), None, _BUFFER_SAMPLES if fixed_fir else 0, read_coefficients,
                          lambda asset, start, taps, width: read_audio_kernel(asset, start, taps, width, graph.get("sampleRateHz")))
            continue
        if detector:
            if (graph.get("role") != "effect" or channels not in (1, 2)
                    or detector.get("channels") not in (1, channels)
                    or not isinstance(detector.get("required"), bool) or detector.get("id") == main.get("id")
                    or [node.get("kind") for node in nodes] not in (
                        ["compressor"], ["compressor", "matrix"], ["matrix", "compressor"])):
                _unsupported("Visit Comp edits support one explicit detector port on a single compressor.")

            _order_stages(graph, graph_index, channels, _id(main.get("id")), _id(detector.get("id")), 0, no_kernel, no_kernel)
            continue
        for node in nodes:
            if node.get("kind") == "gain":
                _fields_only(node, {"id", "kind", "channels", "gain"})
            elif node.get("kind") == "saturator" and node.get("algorithm") == "hard-clip":
                _fields_only(node, {"id", "kind", "channels", "algorithm", "drive", "ceiling", "mix"})
            elif node.get("kind") == "fir":
                _fields_only(node, {"id", "kind", "channels", "kernel"})
                kernel = _row(node.get("kernel"))
                if kernel.get("kind") == "inline":
                    _fields_only(kernel, {"kind", "coefficients"})
                elif kernel.get("kind") == "resource":
                    _fields_only(kernel, {"kind", "resourceId", "coefficientCount"})
                elif kernel.get("kind") == "audioAsset":
                    _fields_only(kernel, {"kind", "assetId", "startFrame", "frameCount", "channelMapping"})
                else:
                    _unsupported("Visit Comp edits require a fixed FIR kernel.")
            else:
                _unsupported("Visit Comp edits require fixed gain, hard-clip or FIR graphs with one required main input.")
        for edge in edges:
            _fields_only(edge, {"from", "to"})
            _fields_only(_row(edge.get("from")), {"kind", "id"})
            _fields_only(_row(edge.get("to")), {"kind", "id", "port"})
    for use in project.resource_uses:
        if use.document_path != path:
            continue
        remaining -= 1
        if remaining < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Visit DSP dependency check limit exceeded.")
        if use.status != "bound":
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Visit Comp edit requires a bound DSP kernel.", pointer=use.source_pointer)
        if use.metadata_issues:
            raise SdkError("SDK.INVALID_STRUCTURE", "DSP kernel metadata disagrees with its declared resource.", pointer=use.source_pointer)


def _normalized(value):
    return 0.0 if abs(value) < float_info.min else value


@dataclass(frozen=True)
class _Saturator:
    algorithm: str
    drive: float
    ceiling: float
    mix: float

    def process(self, value):
        driven = _normalized(self.drive * value)
        if not math.isfinite(driven):
            return driven
        if self.algorithm == "tanh":
            argument = _normalized(driven / self.ceiling)
            if not math.isfinite(argument):
                return argument
            wet = _normalized(self.ceiling * _normalized(math.tanh(argument)))
        else:
            wet = min(self.ceiling, max(-self.ceiling, driven))
        dry_part = _normalized(_normalized(1.0 - self.mix) * value)
        wet_part = _normalized(self.mix * wet)
        return _normalized(dry_part + wet_part)


@dataclass
class _Biquad:
    coefficients: tuple[float, float, float, float, float]
    history: list[tuple[float, float, float, float]]

    def process(self, value, channel):
        b0, b1, b2, a1, a2 = self.coefficients
        x1, x2, y1, y2 = self.history[channel]
        output = _normalized(b0 * value)
        output = _normalized(output + _normalized(b1 * x1))
        output = _normalized(output + _normalized(b2 * x2))
        output = _normalized(output - _normalized(a1 * y1))
        output = _normalized(output - _normalized(a2 * y2))
        if math.isfinite(output):
            self.history[channel] = (value, x1, output, y1)
        return output


@dataclass(frozen=True)
class _Fir:
    kernels: tuple[list[float] | tuple[float, ...], ...]

    def process(self, value, sample_index, channels, ring):
        cursor = sample_index % len(ring)
        ring[cursor] = value
        output = 0.0
        channel = sample_index % channels if len(self.kernels) > 1 else 0
        for coefficient in self.kernels[channel]:
            output = _normalized(output + _normalized(coefficient * ring[cursor]))
            cursor -= channels
            if cursor < 0:
                cursor += len(ring)
        return output


class _LimiterWindow:
    """Keep only candidates for the maximum in the inclusive lookahead window."""

    def __init__(self, lookahead, channels):
        self.lookahead = lookahead
        self.delay = array("d", [0.0]) * (lookahead * channels)
        self.peaks = array("d", [0.0]) * (lookahead + 1)
        self.positions = array("q", [0]) * (lookahead + 1)
        self.head = self.size = 0

    def read(self, samples, frame, peak, channel):
        channels, capacity = len(samples), len(self.peaks)
        oldest = (frame - self.lookahead) * channels
        if self.size and self.positions[self.head] < oldest:
            self.head = (self.head + 1) % capacity
            self.size -= 1
        while self.size and self.peaks[(self.head + self.size - 1) % capacity] <= peak:
            self.size -= 1
        tail = (self.head + self.size) % capacity
        self.peaks[tail] = peak
        self.positions[tail] = frame * channels + channel
        self.size += 1

        offset = (frame % self.lookahead) * channels
        for channel, value in enumerate(samples):
            samples[channel] = self.delay[offset + channel]
            self.delay[offset + channel] = value
        return self.peaks[self.head], self.positions[self.head] % channels


def _linked_peak_channel(samples):
    peak_channel = 0
    for channel in range(1, len(samples)):
        if abs(samples[channel]) > abs(samples[peak_channel]):
            peak_channel = channel
    return peak_channel


def _frame_coefficient(frames):
    return 0.0 if frames == 0 else _normalized(math.exp(_normalized(-1 / frames)))


@dataclass
class _Limiter:
    ceiling: float
    release: float
    lookahead: int
    gain: float = 1.0
    window: _LimiterWindow | None = None

    def process_frame(self, samples, frame):
        peak_channel = _linked_peak_channel(samples)
        peak = abs(samples[peak_channel])
        if self.window is not None:
            peak, peak_channel = self.window.read(samples, frame, peak, peak_channel)
        ratio = 1.0 if peak == 0 else _normalized(self.ceiling / peak)
        if not math.isfinite(ratio):
            return peak_channel
        target = min(1.0, ratio)
        if target < self.gain:
            self.gain = target
        else:
            released = _normalized(1 + _normalized(_normalized(self.gain - 1) * self.release))
            self.gain = min(target, released)
        for channel, value in enumerate(samples):
            samples[channel] = _normalized(value * self.gain)
        return None


@dataclass
class _Compressor:
    threshold: float
    slope: float
    knee: float
    attack: float
    release: float
    makeup: float
    envelope: float = 0.0

    def process_frame(self, samples, _frame, detector=None):
        detector = samples if detector is None else detector
        peak_channel = _linked_peak_channel(detector)
        peak = abs(detector[peak_channel])
        a = self.attack if peak > self.envelope else self.release
        self.envelope = _normalized(_normalized(a * self.envelope) + _normalized(_normalized(1 - a) * peak))
        if not math.isfinite(self.envelope):
            return peak_channel

        level = _normalized(_normalized(20 * math.log(max(self.envelope, 1e-20))) / math.log(10))
        over = _normalized(level - self.threshold)
        half_knee = _normalized(self.knee / 2)
        reduction = 0.0
        if over >= half_knee:
            reduction = _normalized(self.slope * over)
        elif over > -half_knee:
            q = _normalized(over + half_knee)
            reduction = _normalized(_normalized(_normalized(self.slope * q) * q) / _normalized(2 * self.knee))
        exponent = _normalized(_normalized(_normalized(reduction + self.makeup) / 20) * math.log(10))
        gain = _normalized(math.exp(exponent))
        if not math.isfinite(gain):
            return peak_channel
        for channel, value in enumerate(samples):
            sample = _normalized(value * gain)
            if not math.isfinite(sample):
                return channel
            samples[channel] = sample
        return None


def _in_range(value, maximum):
    return type(value) in (int, float) and 0 <= value <= maximum


def _order_stages(graph, graph_index, channels, main_id, detector_id, max_delay_samples, read_coefficients, read_audio_kernel):
    stages, delay_samples = {}, 0
    detector_matrix = None
    graph_pointer = f"/graphs/{graph_index}"
    for node_index, node in enumerate(_list(graph.get("nodes"), f"{graph_pointer}/nodes")):
        node_pointer = f"{graph_pointer}/nodes/{node_index}"
        key = _id(node.get("id"), f"{node_pointer}/id")
        if key in stages or key == detector_matrix:
            _invalid("Duplicate DSP node or channel mismatch.", f"{node_pointer}/id")
        if not _count(node.get("channels")) or node["channels"] != channels:
            _invalid("Duplicate DSP node or channel mismatch.", f"{node_pointer}/channels")
        if node.get("kind") == "matrix":
            _fields_only(node, ("id", "kind", "channels", "inputChannels", "coefficients"), node_pointer)
            rows = node.get("coefficients")
            if (detector_matrix is not None or channels != 2
                    or not _count(node.get("inputChannels")) or node["inputChannels"] != 1
                    or not isinstance(rows, list) or len(rows) != 2
                    or not all(isinstance(row, list) and len(row) == 1
                               and type(row[0]) in (int, float) and row[0] == 1 for row in rows)
                    or not any(port.get("id") == detector_id and port.get("channels") == 1
                               for port in _list(graph.get("inputs")))):
                _unsupported("Only an explicit unity mono-to-stereo detector matrix is supported.", node_pointer)
            detector_matrix = key
        elif node.get("kind") == "gain":
            _fields_only(node, ("id", "kind", "channels", "gain"), node_pointer)
            gain = node.get("gain")
            if type(gain) not in (int, float) or not math.isfinite(gain) or abs(gain) > 64:
                _invalid("Invalid DSP gain.", f"{node_pointer}/gain")
            stages[key] = (key, gain, 0)
        elif node.get("kind") == "delay":
            _fields_only(node, ("id", "kind", "channels", "delayFrames"), node_pointer)
            frames = node.get("delayFrames")
            if not _count(frames) or not 1 <= frames <= 16777216:
                _invalid("Invalid DSP delay length.", f"{node_pointer}/delayFrames")
            length = int(frames) * channels
            if length > max_delay_samples - delay_samples:
                raise SdkError("SDK.RESOURCE_LIMIT", "Delay storage exceeds the sample budget.",
                               pointer=f"{node_pointer}/delayFrames")
            delay_samples += length
            stages[key] = (key, None, length)
        elif node.get("kind") == "saturator":
            _fields_only(node, ("id", "kind", "channels", "algorithm", "drive", "ceiling", "mix"), node_pointer)
            drive, ceiling, mix = node.get("drive"), node.get("ceiling"), node.get("mix")
            if (node.get("algorithm") not in ("hard-clip", "tanh") or not _in_range(drive, 64)
                    or not _in_range(ceiling, 16) or ceiling == 0 or not _in_range(mix, 1)):
                _invalid("Invalid saturator algorithm or parameters.")
            stages[key] = (key, _Saturator(node["algorithm"], drive, ceiling, mix), 0)
        elif node.get("kind") == "biquad":
            fields = ("b0", "b1", "b2", "a1", "a2")
            _fields_only(node, ("id", "kind", "channels", *fields), node_pointer)
            coefficients = tuple(node.get(field) for field in fields)
            for field, value in zip(fields, coefficients):
                if type(value) not in (int, float) or not math.isfinite(value):
                    _invalid("Invalid normalized biquad coefficient.", f"{node_pointer}/{field}")
            _, _, _, a1, a2 = coefficients
            magnitude = abs(a1)
            # Compare the small difference directly near either end of the stability interval.
            inside = magnitude < 1 + a2 if magnitude < 0.5 else magnitude - 1 < a2
            if abs(a2) >= 1:
                _invalid("Unstable normalized biquad denominator.", f"{node_pointer}/a2")
            if not inside:
                _invalid("Unstable normalized biquad denominator.", node_pointer)
            stages[key] = (key, _Biquad(coefficients, [(0.0, 0.0, 0.0, 0.0)] * channels), 0)
        elif node.get("kind") == "fir":
            _fields_only(node, ("id", "kind", "channels", "kernel"), node_pointer)
            kernel = _row(node.get("kernel"))
            kind = kernel.get("kind")
            if kind not in ("inline", "resource", "audioAsset"):
                _invalid("Invalid FIR kernel kind.")
            inline = kernel.get("coefficients")
            if kind == "audioAsset":
                _fields_only(kernel, ("kind", "assetId", "startFrame", "frameCount", "channelMapping"))
                tap_count = kernel.get("frameCount")
            elif kind == "resource":
                _fields_only(kernel, ("kind", "resourceId", "coefficientCount"))
                tap_count = kernel.get("coefficientCount")
            else:
                _fields_only(kernel, ("kind", "coefficients"))
                tap_count = len(inline) if isinstance(inline, list) else 0
            if not _count(tap_count) or not 1 <= tap_count <= 262144:
                _invalid("Invalid FIR coefficient count or kernel kind.")
            tap_count = int(tap_count)
            length = tap_count * channels
            if length > max_delay_samples - delay_samples:
                raise SdkError("SDK.RESOURCE_LIMIT", "FIR history exceeds the sample budget.")
            delay_samples += length
            if kind == "audioAsset":
                start = kernel.get("startFrame")
                mapping = kernel.get("channelMapping")
                if not _count(start) or mapping not in ("mono-shared", "parallel"):
                    _invalid("Invalid audio-asset FIR window or channel mapping.")
                kernels = read_audio_kernel(_id(kernel.get("assetId")), int(start), tap_count,
                                            1 if mapping == "mono-shared" else channels)
            else:
                coefficients = read_coefficients(_id(kernel.get("resourceId")), tap_count) if kind == "resource" else inline
                if any(type(value) not in (int, float) or not math.isfinite(value) for value in coefficients):
                    _invalid("Expected finite FIR coefficients.")
                kernels = (coefficients,)
            stages[key] = (key, _Fir(kernels), length)
        elif node.get("kind") == "limiter":
            _fields_only(node, ("id", "kind", "channels", "ceilingDb", "lookaheadFrames", "releaseFrames"), node_pointer)
            ceiling_db = node.get("ceilingDb")
            release_frames = node.get("releaseFrames")
            lookahead = node.get("lookaheadFrames")
            if (type(ceiling_db) not in (int, float) or not math.isfinite(ceiling_db) or not -120 <= ceiling_db <= 0
                    or not _count(release_frames) or release_frames > 16777216 or not _count(lookahead)
                    or lookahead > 16777216):
                _invalid("Invalid sample-peak limiter parameters.")
            lookahead = int(lookahead)
            length = lookahead * channels + 2 * (lookahead + 1) if lookahead else 0
            if length > max_delay_samples - delay_samples:
                raise SdkError("SDK.RESOURCE_LIMIT", "Limiter lookahead exceeds the sample budget.")
            delay_samples += length
            ceiling = _normalized(math.exp(_normalized(_normalized(ceiling_db / 20) * math.log(10))))
            stages[key] = (key, _Limiter(ceiling, _frame_coefficient(release_frames), lookahead), 0)
        elif node.get("kind") == "compressor":
            _fields_only(node, ("id", "kind", "channels", "thresholdDb", "ratio", "kneeDb",
                                "attackFrames", "releaseFrames", "makeupDb"), node_pointer)
            threshold, makeup = node.get("thresholdDb"), node.get("makeupDb")
            ratio, knee = node.get("ratio"), node.get("kneeDb")
            attack, release = node.get("attackFrames"), node.get("releaseFrames")
            if (type(threshold) not in (int, float) or not -120 <= threshold <= 24
                    or type(makeup) not in (int, float) or not -120 <= makeup <= 24
                    or not _in_range(ratio, 1000) or ratio < 1 or not _in_range(knee, 48)
                    or not _count(attack) or attack > 16777216 or not _count(release) or release > 16777216):
                _invalid("Invalid compressor parameters.")
            slope = _normalized(_normalized(1 / ratio) - 1)
            stages[key] = (key, _Compressor(threshold, slope, knee,
                                            _frame_coefficient(attack), _frame_coefficient(release), makeup), 0)
        else:
            _unsupported("Expected a static gain, delay, saturator, biquad, FIR, limiter or compressor node.", f"{node_pointer}/kind")
    if not stages:
        _invalid("A graph requires at least one node.", f"{graph_pointer}/nodes")
    incoming = {}
    detector_nodes = set()
    matrix_input = matrix_used = False
    connections_pointer = f"{graph_pointer}/connections"
    for edge_index, edge in enumerate(_list(graph.get("connections"), connections_pointer)):
        edge_pointer = f"{connections_pointer}/{edge_index}"
        from_pointer, to_pointer = f"{edge_pointer}/from", f"{edge_pointer}/to"
        target, source = _row(edge.get("to"), to_pointer), _row(edge.get("from"), from_pointer)
        _fields_only(edge, ("from", "to"), edge_pointer)
        _fields_only(source, ("kind", "id"), from_pointer)
        _fields_only(target, ("kind",) if target.get("kind") == "output" else ("kind", "id", "port"), to_pointer)
        if detector_matrix is not None and target.get("kind") == "node" and target.get("id") == detector_matrix:
            if matrix_input or target.get("port") != "in" or source.get("kind") != "input" or source.get("id") != detector_id:
                _unsupported("The detector matrix needs one connection from the declared mono sidechain input.", edge_pointer)
            matrix_input = True
            continue
        if target.get("kind") == "node" and target.get("port") == "detector":
            key = _id(target.get("id"), f"{to_pointer}/id")
            stage = stages.get(key)
            via_matrix = (detector_matrix is not None and source.get("kind") == "node"
                          and source.get("id") == detector_matrix)
            direct = detector_matrix is None and source.get("kind") == "input" and source.get("id") == detector_id
            if stage is None or not isinstance(stage[1], _Compressor) or detector_id is None or not (via_matrix or direct):
                _unsupported("Expected an explicit sidechain input connected to a compressor detector port.", edge_pointer)
            if key in detector_nodes:
                _invalid("Duplicate compressor detector connection.", f"{edge_pointer}/to")
            detector_nodes.add(key)
            matrix_used |= via_matrix
            continue
        if target.get("kind") != "output" and (target.get("kind") != "node" or target.get("port") != "in"):
            _unsupported("Expected one audio path without control connections.", f"{edge_pointer}/to")
        key = "" if target.get("kind") == "output" else _id(target.get("id"), f"{to_pointer}/id")
        if key in incoming or key and key not in stages:
            _invalid("Duplicate or missing DSP target.", f"{edge_pointer}/to")
        incoming[key] = source, edge_pointer
    ordered, seen, key = [], set(), ""
    while True:
        connection = incoming.get(key)
        if connection is None:
            _invalid("Disconnected DSP input.", connections_pointer)
        source, edge_pointer = connection
        if source.get("kind") == "input" and source.get("id") == main_id:
            break
        if source.get("kind") != "node":
            _invalid("Unknown DSP source port.", f"{edge_pointer}/from")
        key = _id(source.get("id"), f"{edge_pointer}/from/id")
        if key not in stages or key in seen:
            _invalid("Unresolved or cyclic serial DSP path.", f"{edge_pointer}/from")
        ordered.append(stages[key])
        seen.add(key)
    if len(ordered) != len(stages):
        _unsupported("All graph nodes must belong to the selected serial path.", f"{graph_pointer}/nodes")
    ordered.reverse()
    if detector_id is not None and not detector_nodes:
        _unsupported("The sidechain input requires a compressor detector connection.", connections_pointer)
    if detector_matrix is not None and not (matrix_input and matrix_used):
        _unsupported("The detector matrix must connect the sidechain input to the compressor detector.", connections_pointer)
    # The linked peak of two unity copies is the same as that of the original mono signal.
    return ordered, detector_nodes, detector_matrix is not None


def _validate_invocation(graph_id, options):
    if not isinstance(options, dict) or not isinstance(graph_id, str) or not graph_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a graph ID and a DSP invocation.")
    rate, channels = options.get("sampleRateHz"), options.get("channels")
    tail, maximum = options.get("includeTail"), options.get("maxFrames")
    max_work, max_delay = options.get("maxNodeSamples"), options.get("maxDelaySamples")
    if not _count(rate) or not 1 <= rate <= 768000:
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid DSP invocation clock, width or limits.",
                       pointer="/invocation/sampleRateHz")
    if type(channels) is not int or channels not in (1, 2):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid DSP invocation clock, width or limits.",
                       pointer="/invocation/channels")
    if (type(tail) is not bool or not all(_count(v) for v in (maximum, max_work, max_delay))
            or not _count(maximum * channels * 8)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid DSP invocation clock, width or limits.")


def _prepare_serial_dsp(project, graph_id, options, input_frames, detector_port_id, detector_bytes=None,
                        declared_detector_channels=None):
    rate, channels = options["sampleRateHz"], options["channels"]
    tail, maximum = options["includeTail"], options["maxFrames"]
    max_work, max_delay = options["maxNodeSamples"], options["maxDelaySamples"]
    inventory = inspect_ostfp_host_inventory(project)
    member = next((d for d in inventory["documents"] if d["role"] == "dsp"), None)
    if member is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No bound Portable DSP document.")
    if member["family"] != "OSTF-Portable-DSP" or member["version"] not in ("1.0.0", "1.1.0"):
        _unsupported("Unsupported Portable DSP version.")
    document = _row(parse_json(project.read_member(member["path"]).copy_bytes()))
    graphs = [(index, g) for index, g in enumerate(_list(document.get("graphs"), "/graphs")) if g.get("id") == graph_id]
    if not graphs:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Graph ID not found.", pointer="/graphId")
    if len(graphs) != 1:
        _invalid("Ambiguous DSP graph.")
    graph_index, graph = graphs[0]
    graph_pointer = f"/graphs/{graph_index}"
    _fields_only(graph, ("id", "name", "role", "sampleRateHz", "channels", "arithmetic", "initialization", "compensationFrames",
                         "tailFrames", "inputs", "nodes", "connections", "parameters", "description", "extensions", "voicePolicy"),
                 graph_pointer)
    _id(graph.get("id"), f"{graph_pointer}/id")
    if not isinstance(graph.get("name"), str) or not graph["name"]:
        _invalid("Missing DSP graph name.", f"{graph_pointer}/name")
    if (any(_row(g.get("extensions", {})) for g in (document, graph)) or graph.get("arithmetic") != "float64-ordered"
            or graph.get("initialization") != "node-defined-reset" or graph.get("role") not in ("effect", "utility")
            or "voicePolicy" in graph or _list(graph.get("parameters"))):
        _unsupported("Expected an unautomated effect or utility with the defined reset and arithmetic.")
    inputs_pointer = f"{graph_pointer}/inputs"
    ports = _list(graph.get("inputs"), inputs_pointer)
    main_index = next((index for index, port in enumerate(ports) if port.get("binding") == "main"), None)
    detector_index = next((index for index, port in enumerate(ports) if port.get("binding") == "sidechain"), None)
    main = ports[main_index] if main_index is not None else None
    detector = ports[detector_index] if detector_index is not None else None
    if main is None or main.get("required") is not True or len(ports) != (2 if detector is not None else 1):
        pointer = f"{inputs_pointer}/{main_index}/required" if main is not None and main.get("required") is not True else inputs_pointer
        _unsupported("Expected one required main input and at most one sidechain input.", pointer)
    main_pointer = f"{inputs_pointer}/{main_index}"
    _fields_only(main, ("id", "binding", "channels", "required", "description"), main_pointer)
    if not _count(graph.get("sampleRateHz")) or graph["sampleRateHz"] != rate:
        raise SdkError("SDK.INVALID_ARGUMENT", "Input rate or channel width differs from the graph.",
                       pointer="/invocation/sampleRateHz")
    if (not all(_count(v) for v in (graph.get("channels"), main.get("channels")))
            or graph["channels"] != channels or main["channels"] != channels):
        raise SdkError("SDK.INVALID_ARGUMENT", "Input rate or channel width differs from the graph.",
                       pointer="/invocation/channels")
    main_id = _id(main.get("id"), f"{main_pointer}/id")
    detector_id = None
    detector_channels = channels
    if detector is not None:
        detector_pointer = f"{inputs_pointer}/{detector_index}"
        _fields_only(detector, ("id", "binding", "channels", "required", "description"), detector_pointer)
        detector_id = _id(detector.get("id"), f"{detector_pointer}/id")
        if detector_id == main_id or type(detector.get("required")) is not bool:
            field = "id" if detector_id == main_id else "required"
            _invalid("Invalid sidechain input declaration.", f"{detector_pointer}/{field}")
        if not _count(detector.get("channels")) or detector["channels"] not in (1, channels):
            _unsupported("The sidechain input must be mono or match the graph channel width.", f"{detector_pointer}/channels")
        detector_channels = int(detector["channels"])
    if detector_port_id is not None and detector_port_id != detector_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "The sidechain stream must name the graph's declared sidechain port.",
                       pointer="/invocation/sidechain/portId")
    if detector is not None and detector["required"] and detector_port_id is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "A required sidechain stream was not supplied.",
                       pointer="/invocation/sidechain")
    if declared_detector_channels is not None and declared_detector_channels != detector_channels:
        raise SdkError("SDK.INVALID_ARGUMENT", "The detector width must match the declared sidechain port.",
                       pointer="/invocation/sidechain/channels")
    if detector_bytes is not None and detector_bytes != input_frames * detector_channels * 8:
        raise SdkError("SDK.INVALID_ARGUMENT", "The detector buffer must match the declared port width and main frame count.",
                       pointer="/invocation/sidechain/inputF64le")
    if not _count(graph.get("compensationFrames")) or not _count(graph.get("tailFrames")):
        _invalid("Invalid raw output alignment or tail.")
    frames = input_frames + (int(graph["tailFrames"]) if tail else 0)
    read_coefficients = _coefficient_reader(project, member["path"], document.get("resources"))
    production = next((row for row in inventory["documents"] if row["role"] == "productionSession"), None)
    read_audio_kernel = _audio_kernel_reader(project, production, document.get("productionSha256"))

    stages, detector_nodes, detector_matrix = _order_stages(graph, graph_index, channels, main_id, detector_id, min(max_delay, _BUFFER_SAMPLES),
                                           read_coefficients, lambda asset, start, taps, width: read_audio_kernel(asset, start, taps, width, rate))
    work_per_sample = len(detector_nodes) + int(detector_matrix) + sum(len(operation.kernels[0]) if isinstance(operation, _Fir) else 1
                                               for _, operation, _ in stages)
    if frames > maximum or frames * channels > _BUFFER_SAMPLES or frames * channels * work_per_sample > max_work:
        raise SdkError("SDK.RESOURCE_LIMIT", "DSP invocation exceeds its frame or node-sample budget.")
    plan = dict(graphId=graph_id, archiveIdentity=inventory["identity"], dspPath=member["path"],
                dspVersion=member["version"], dspSha256=member["sha256"], sampleRateHz=rate,
                inputFrames=input_frames, requestedFrames=frames, compensationFrames=int(graph["compensationFrames"]),
                tailFrames=int(graph["tailFrames"]), main=dict(portId=main_id, channels=channels))
    if detector is not None:
        plan["sidechain"] = dict(portId=detector_id, channels=detector_channels, required=detector["required"],
                                 source="silence" if detector_port_id is None else "provided")
    return plan, stages, detector_nodes


def preflight_portable_dsp_serial(project, graph_id, options):
    """Validate a bounded offline invocation without supplying or processing PCM."""
    _validate_invocation(graph_id, options)
    input_frames, channels = options.get("inputFrames"), options["channels"]
    if not _count(input_frames):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a main input frame count.", pointer="/invocation/inputFrames")
    if input_frames > min(options["maxFrames"], _BUFFER_SAMPLES // channels):
        raise SdkError("SDK.RESOURCE_LIMIT", "DSP invocation exceeds its frame or node-sample budget.",
                       pointer="/invocation/inputFrames")
    detector_port_id, detector_channels = None, None
    if "sidechain" in options:
        sidechain = options["sidechain"]
        if (not isinstance(sidechain, dict) or not isinstance(sidechain.get("portId"), str) or not sidechain["portId"]
                or type(sidechain.get("channels")) is not int or sidechain["channels"] not in (1, 2)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a sidechain port ID and one or two channels.",
                           pointer="/invocation/sidechain")
        detector_port_id = sidechain["portId"]
        detector_channels = sidechain["channels"]
    plan, _, _ = _prepare_serial_dsp(project, graph_id, options, int(input_frames), detector_port_id,
                                     declared_detector_channels=detector_channels)
    return {"status": "ready", "operation": "offline-render", **plan}


def render_portable_dsp_serial(project, graph_id, input_f64le, options):
    """Render raw interleaved float64le frames and retain complete frames on a numerical failure."""
    _validate_invocation(graph_id, options)
    rate, channels, maximum = options["sampleRateHz"], options["channels"], options["maxFrames"]
    source = ByteSequence.capture(input_f64le, min(_BUFFER_SAMPLES, int(maximum) * channels) * 8)
    input_frames, leftover = divmod(source.byte_length, channels * 8)
    if leftover:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected complete interleaved float64le frames.")
    detector_input, detector_port_id = None, None
    if "sidechain" in options:
        sidechain = options["sidechain"]
        if (not isinstance(sidechain, dict) or not isinstance(sidechain.get("portId"), str) or not sidechain["portId"]
                or not isinstance(sidechain.get("inputF64le"), (bytes, bytearray))):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a sidechain port ID and interleaved Float64 bytes.")
        if len(sidechain["inputF64le"]) not in (input_frames * 8, source.byte_length):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected one or two detector samples per main input frame.",
                           pointer="/invocation/sidechain/inputF64le")
        detector_port_id = sidechain["portId"]
        detector_input = ByteSequence.capture(sidechain["inputF64le"], source.byte_length)
    plan, stages, detector_nodes = _prepare_serial_dsp(project, graph_id, options, input_frames,
                                                     detector_port_id, None if detector_input is None else detector_input.byte_length)
    frames = plan["requestedFrames"]
    detector_channels = plan.get("sidechain", {}).get("channels", channels)
    samples = source.copy_bytes()
    detector_samples = None if detector_input is None else detector_input.copy_bytes()
    output = bytearray(frames * channels * 8)
    phases = []
    scalar = []
    for key, operation, length in stages:
        if isinstance(operation, (_Limiter, _Compressor)):
            if isinstance(operation, _Limiter) and operation.lookahead:
                operation.window = _LimiterWindow(operation.lookahead, channels)
            phases.append((scalar, (key, operation)))
            scalar = []
        else:
            # From reset, no sample can leave this delay inside the requested
            # interval. The planner still charges its full declared history.
            silent_delay = operation is None and length >= frames * channels
            scalar.append((key, operation, None if silent_delay else array("d", [0.0]) * length))
    phases.append((scalar, None))
    frame_values = [0.0] * channels
    silent_detector = [0.0] * detector_channels
    completed, failure = 0, None
    for frame in range(frames):
        first_sample = frame * channels
        for phase_index, (scalar, dynamics) in enumerate(phases):
            for channel in range(channels):
                sample_index = first_sample + channel
                value = frame_values[channel]
                if phase_index == 0:
                    value = struct.unpack_from("<d", samples, sample_index * 8)[0] if frame < input_frames else 0.0
                    if not math.isfinite(value):
                        failure = dict(frame=frame, channel=channel, nodeId=None)
                        break
                for key, operation, ring in scalar:
                    if isinstance(operation, _Saturator):
                        value = operation.process(value)
                    elif isinstance(operation, _Biquad):
                        value = operation.process(value, channel)
                    elif isinstance(operation, _Fir):
                        value = operation.process(value, sample_index, channels, ring)
                    elif operation is not None:
                        value *= operation
                    elif ring is None:
                        value = 0.0
                    else:
                        cursor = sample_index % len(ring)
                        value, ring[cursor] = ring[cursor], value
                    if not math.isfinite(value):
                        failure = dict(frame=frame, channel=channel, nodeId=key)
                        break
                    value = _normalized(value)
                if failure is not None:
                    break
                frame_values[channel] = value
            if failure is not None:
                break
            if dynamics is not None:
                key, operation = dynamics
                if key in detector_nodes:
                    detector_frame = (struct.unpack_from("<" + "d" * detector_channels, detector_samples,
                                                         frame * detector_channels * 8)
                                      if detector_samples is not None and frame < input_frames else silent_detector)
                    invalid_channel = next((i for i, value in enumerate(detector_frame) if not math.isfinite(value)), None)
                    if invalid_channel is not None:
                        failure = dict(frame=frame, channel=invalid_channel, nodeId=key)
                        break
                    failed_channel = operation.process_frame(frame_values, frame, detector_frame)
                else:
                    failed_channel = operation.process_frame(frame_values, frame)
                if failed_channel is not None:
                    failure = dict(frame=frame, channel=failed_channel, nodeId=key)
                    break
        if failure is not None:
            break
        for channel, value in enumerate(frame_values):
            struct.pack_into("<d", output, (first_sample + channel) * 8, value)
        completed += 1
    return dict(status="partial" if failure else "complete", failure=failure, archiveIdentity=plan["archiveIdentity"],
                dspSha256=plan["dspSha256"], graphId=graph_id, inputIdentity=source.identify().as_dict(), sampleRateHz=rate,
                channels=channels, inputFrames=input_frames, requestedFrames=frames, completedFrames=completed,
                compensationFrames=plan["compensationFrames"], output=ByteSequence.capture(output[:completed * channels * 8], len(output)),
                **({"sidechainIdentity": {"portId": detector_port_id, **detector_input.identify().as_dict()}} if detector_input is not None else {}))
