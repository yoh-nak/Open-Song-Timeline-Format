import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import { inspectWaveSamples, signedWavePcmReader } from "./generation_exchange.js";
import { parseJson } from "./json.js";
import { inspectOstfpHostInventory } from "./ostfp-host-inventory.js";
import type { CoreReadVersion } from "./core.js";
import type { OstfpInspection } from "./package.js";

type Row = Record<string, unknown>;
const bufferSamples = 8 * 1024 * 1024;
function invalid(message: string, pointer?: string): never { throw new SdkError("SDK.INVALID_STRUCTURE", message, pointer); }
function unsupported(message: string, pointer?: string): never { throw new SdkError("SDK.UNSUPPORTED_FORMAT", message, pointer); }
function count(v: unknown): v is number { return typeof v === "number" && Number.isSafeInteger(v) && v >= 0; }
function object(v: unknown, pointer?: string): Row {
  if (!v || typeof v !== "object" || Array.isArray(v)) invalid("Expected a Portable DSP object.", pointer);
  return v as Row;
}
function list(v: unknown, pointer?: string): Row[] {
  if (!Array.isArray(v)) invalid("Expected a Portable DSP array.", pointer);
  return v.map((row, index) => object(row, pointer === undefined ? undefined : `${pointer}/${index}`));
}
function id(v: unknown, pointer?: string): string {
  if (typeof v !== "string" || !/^[a-zA-Z0-9][a-zA-Z0-9._:-]{0,127}$(?![\s\S])/u.test(v)) invalid("Invalid Portable DSP ID.", pointer);
  return v;
}
function fieldsOnly(value: Row, fields: string[], pointer?: string) {
  const extra = Object.keys(value).filter(key => !fields.includes(key));
  if (!extra.length) return;
  const location = pointer !== undefined && extra.length === 1
    ? `${pointer}/${extra[0]!.replaceAll("~", "~0").replaceAll("/", "~1")}` : pointer;
  unsupported("Unrecognized fields on an executed DSP object.", location);
}

function coefficientReader(project: OstfpInspection<CoreReadVersion>, path: string, resources: unknown) {
  let declarations: Map<unknown, Row> | undefined;
  return (resourceId: string, tapCount: number) => {
    const bytes = project.resolveResource(path, "dspResource", resourceId);
    declarations ??= new Map(list(resources).map(resource => [resource.id, resource]));
    const declaration = declarations.get(resourceId);
    if (declaration?.kind !== "coefficients" || declaration.byteLength !== tapCount * 8 || bytes.byteLength !== tapCount * 8) {
      invalid("FIR coefficient resource kind or byte length does not match the kernel.");
    }
    const data = new DataView(bytes.copyBytes().buffer);
    return Array.from({length: tapCount}, (_, index) => data.getFloat64(index * 8, true));
  };
}

function audioKernelReader(project: OstfpInspection<CoreReadVersion>,
  production: {path: string; sha256: string} | undefined, productionSha256: unknown) {
  let audioSources: Map<unknown, Row> | undefined;
  return (kernel: AudioKernel, tapCount: number, sampleRateHz: unknown) => {
    if (!production || productionSha256 === undefined) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Audio-asset FIR needs an explicitly pinned Production Session.");
    }
    if (productionSha256 !== production.sha256) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Audio-asset FIR Production Session digest differs from the DSP pin.");
    }
    audioSources ??= new Map(list(object(parseJson(project.readMember(production.path).copyBytes())).assets)
      .map(asset => [asset.id, asset]));
    const asset = audioSources.get(kernel.assetId);
    const bytes = project.resolveResource(production.path, "productionAsset", kernel.assetId);
    const wave = inspectWaveSamples(bytes, true);
    if (!wave || (wave.bits !== 8 && wave.bits !== 16 && wave.bits !== 24 && wave.bits !== 32)) {
      unsupported("Audio-asset FIR requires PCM8, PCM16, PCM24, PCM32 or IEEE Float32 WAV.");
    }
    if (asset?.purpose !== "audioSource" || asset.sampleRateHz !== sampleRateHz || wave.sampleRate !== sampleRateHz ||
        asset.audioChannels !== kernel.channels || wave.channels !== kernel.channels ||
        asset.frameCount !== wave.frameCount || tapCount > wave.frameCount - kernel.startFrame) {
      invalid("Audio-asset FIR range, sample rate or channel mapping differs from the bound source.");
    }
    const size = tapCount * wave.alignment;
    const payload = bytes.copyRange(wave.dataOffset + kernel.startFrame * wave.alignment, size, size);
    const pcm = new DataView(payload.buffer, payload.byteOffset, payload.byteLength);
    if (wave.floatingPoint) {
      return Array.from({length: wave.channels}, (_, channel) => Array.from({length: tapCount}, (_, frame) => {
        const value = pcm.getFloat32((frame * wave.channels + channel) * 4, true);
        if (!Number.isFinite(value)) invalid("Audio-asset FIR coefficients must be finite.");
        return value;
      }));
    }
    const sample = wave.bits === 8 ? (index: number) => pcm.getUint8(index) - 128 : signedWavePcmReader(pcm, wave.bits);
    const scale = 2 ** (wave.bits - 1);
    return Array.from({length: wave.channels}, (_, channel) => Array.from({length: tapCount},
      (_, frame) => sample(frame * wave.channels + channel) / scale));
  };
}

/** Check the saved dependencies of supported Visit effect graphs without executing them. */
export function checkDspForVisitEdit(project: OstfpInspection<CoreReadVersion>, path: string, document: Row, maxChecks: number,
  sourceGraphs?: ReadonlySet<string>, production?: {path: string; sha256: string}) {
  let remaining = maxChecks;
  const readCoefficients = coefficientReader(project, path, document.resources);
  const readAudioKernel = audioKernelReader(project, production, document.productionSha256);
  for (const [graphIndex, graph] of list(document.graphs).entries()) {
    const inputs = list(graph.inputs), nodes = list(graph.nodes), edges = list(graph.connections);
    remaining -= 1 + inputs.length + nodes.length + edges.length;
    if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit DSP dependency check limit exceeded.");
    fieldsOnly(graph, ["id", "name", "description", "role", "sampleRateHz", "channels", "arithmetic", "initialization",
      "compensationFrames", "tailFrames", "inputs", "nodes", "connections", "parameters"]);
    const main = inputs.find(input => input.binding === "main");
    const detector = inputs.find(input => input.binding === "sidechain");
    if ((graph.role !== "effect" && graph.role !== "utility") || !main || inputs.length !== (detector ? 2 : 1) ||
        main.required !== true || main.channels !== graph.channels ||
        list(graph.parameters).length || !nodes.length) {
      unsupported("Visit Comp edits require fixed effects with one required main input.");
    }
    for (const input of inputs) fieldsOnly(input, ["id", "binding", "channels", "required", "description"]);
    const channels = graph.channels;
    const noKernel = () => unsupported("This Visit sidechain graph cannot use a kernel.");
    if (sourceGraphs?.size && sourceGraphs.has(id(graph.id))) {
      const node = nodes[0]!;
      const kernel = node.kind === "fir" ? object(node.kernel) : undefined;
      const fixedFir = kernel?.kind === "inline" || kernel?.kind === "resource" || kernel?.kind === "audioAsset";
      const supportedNode = node.kind === "gain" || (node.kind === "saturator" && node.algorithm === "hard-clip") || fixedFir;
      if (graph.role !== "effect" || (channels !== 1 && channels !== 2) || detector || nodes.length !== 1 || !supportedNode) {
        unsupported("Visit detector source effects require a single fixed gain, hard-clip or fixed-coefficient FIR node.");
      }
      if (fixedFir) {
        const tapCount = kernel.kind === "audioAsset" ? kernel.frameCount : kernel.kind === "resource" ? kernel.coefficientCount
          : Array.isArray(kernel.coefficients) ? kernel.coefficients.length : 0;
        const width = kernel.kind === "audioAsset" && kernel.channelMapping === "parallel" ? channels : 1;
        if (count(tapCount)) remaining -= tapCount * width;
        if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit DSP dependency check limit exceeded.");
      }
      orderStages(graph, graphIndex, channels, id(main.id), undefined, fixedFir ? bufferSamples : 0, readCoefficients,
        (window, taps) => readAudioKernel(window, taps, graph.sampleRateHz));
      continue;
    }
    if (detector) {
      if (graph.role !== "effect" || (channels !== 1 && channels !== 2) ||
          (detector.channels !== 1 && detector.channels !== channels) ||
          typeof detector.required !== "boolean" || detector.id === main.id ||
          nodes.filter(node => node.kind === "compressor").length !== 1 ||
          nodes.length !== 1 + nodes.filter(node => node.kind === "matrix").length) {
        unsupported("Visit Comp edits support one explicit detector port on a single compressor.");
      }
      orderStages(graph, graphIndex, channels, id(main.id), id(detector.id), 0, noKernel, noKernel);
      continue;
    }
    for (const node of nodes) {
      if (node.kind === "gain") {
        fieldsOnly(node, ["id", "kind", "channels", "gain"]);
      } else if (node.kind === "saturator" && node.algorithm === "hard-clip") {
        fieldsOnly(node, ["id", "kind", "channels", "algorithm", "drive", "ceiling", "mix"]);
      } else if (node.kind === "fir") {
        fieldsOnly(node, ["id", "kind", "channels", "kernel"]);
        const kernel = object(node.kernel);
        if (kernel.kind === "inline") fieldsOnly(kernel, ["kind", "coefficients"]);
        else if (kernel.kind === "resource") fieldsOnly(kernel, ["kind", "resourceId", "coefficientCount"]);
        else if (kernel.kind === "audioAsset") fieldsOnly(kernel, ["kind", "assetId", "startFrame", "frameCount", "channelMapping"]);
        else unsupported("Visit Comp edits require a fixed FIR kernel.");
      } else unsupported("Visit Comp edits require fixed gain, hard-clip or FIR graphs with one required main input.");
    }
    for (const edge of edges) {
      fieldsOnly(edge, ["from", "to"]);
      fieldsOnly(object(edge.from), ["kind", "id"]);
      fieldsOnly(object(edge.to), ["kind", "id", "port"]);
    }
  }
  for (const use of project.resourceUses) {
    if (use.documentPath !== path) continue;
    if (--remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit DSP dependency check limit exceeded.");
    if (use.status !== "bound") throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Visit Comp edit requires a bound DSP kernel.", use.sourcePointer);
    if (use.metadataIssues.length) throw new SdkError("SDK.INVALID_STRUCTURE", "DSP kernel metadata disagrees with its declared resource.", use.sourcePointer);
  }
}

type Saturator = {id: string; algorithm: "hard-clip" | "tanh"; drive: number; ceiling: number; mix: number};
type Biquad = {id: string; coefficients: {b0: number; b1: number; b2: number; a1: number; a2: number}};
type Fir = {id: string; kernels: number[][]; historySamples: number};
type AudioKernel = {assetId: string; startFrame: number; channels: number};
type Limiter = {id: string; limiter: {ceiling: number; release: number; lookahead: number}};
type Compressor = {id: string; compressor: {threshold: number; slope: number; knee: number;
  attack: number; release: number; makeup: number}};
type ScalarStage = {id: string; gain: number} | {id: string; delaySamples: number} | Saturator | Biquad | Fir;
type Stage = ScalarStage | Limiter | Compressor;

function normalized(value: number): number {
  return Math.abs(value) < 2 ** -1022 ? 0 : value;
}

function saturate(value: number, stage: Saturator): number {
  const driven = normalized(stage.drive * value);
  if (!Number.isFinite(driven)) return driven;
  let wet: number;
  if (stage.algorithm === "tanh") {
    const argument = normalized(driven / stage.ceiling);
    if (!Number.isFinite(argument)) return argument;
    wet = normalized(stage.ceiling * normalized(Math.tanh(argument)));
  } else {
    wet = Math.min(stage.ceiling, Math.max(-stage.ceiling, driven));
  }
  const dryPart = normalized(normalized(1 - stage.mix) * value);
  const wetPart = normalized(stage.mix * wet);
  return normalized(dryPart + wetPart);
}

function biquad(value: number, channel: number, stage: Biquad & {history: Float64Array}): number {
  const offset = channel * 4, state = stage.history;
  const {b0, b1, b2, a1, a2} = stage.coefficients;
  const x1 = state[offset]!, x2 = state[offset + 1]!, y1 = state[offset + 2]!, y2 = state[offset + 3]!;
  let output = normalized(b0 * value);
  output = normalized(output + normalized(b1 * x1));
  output = normalized(output + normalized(b2 * x2));
  output = normalized(output - normalized(a1 * y1));
  output = normalized(output - normalized(a2 * y2));
  if (Number.isFinite(output)) {
    state[offset] = value;
    state[offset + 1] = x1;
    state[offset + 2] = output;
    state[offset + 3] = y1;
  }
  return output;
}

function biquadCoefficient(value: unknown, pointer: string): number {
  if (typeof value !== "number" || !Number.isFinite(value)) invalid("Invalid normalized biquad coefficient.", pointer);
  return value;
}

function convolve(value: number, index: number, channels: number, kernel: number[], ring: Float64Array): number {
  let cursor = index % ring.length;
  ring[cursor] = value;
  let output = 0;
  for (const coefficient of kernel) {
    output = normalized(output + normalized(coefficient * ring[cursor]!));
    cursor -= channels;
    if (cursor < 0) cursor += ring.length;
  }
  return output;
}

// The deque retains only candidates for the maximum in the inclusive lookahead window.
class LimiterWindow {
  private readonly delay: Float64Array;
  private readonly peaks: Float64Array;
  private readonly positions: Uint32Array;
  private head = 0;
  private size = 0;

  constructor(private readonly lookahead: number, channels: number) {
    this.delay = new Float64Array(lookahead * channels);
    this.peaks = new Float64Array(lookahead + 1);
    this.positions = new Uint32Array(lookahead + 1);
  }

  read(frame: Float64Array, frameIndex: number, peak: number, channel: number): [number, number] {
    const channels = frame.length;
    const oldest = (frameIndex - this.lookahead) * channels;
    const capacity = this.peaks.length;
    if (this.size > 0 && this.positions[this.head]! < oldest) {
      this.head = (this.head + 1) % capacity;
      this.size--;
    }
    while (this.size > 0 && this.peaks[(this.head + this.size - 1) % capacity]! <= peak) this.size--;
    const tail = (this.head + this.size) % capacity;
    this.peaks[tail] = peak;
    this.positions[tail] = frameIndex * channels + channel;
    this.size++;

    const offset = (frameIndex % this.lookahead) * channels;
    for (let c = 0; c < channels; c++) {
      const delayed = this.delay[offset + c]!;
      this.delay[offset + c] = frame[c]!;
      frame[c] = delayed;
    }
    return [this.peaks[this.head]!, this.positions[this.head]! % channels];
  }
}

type PreparedLimiter = Limiter["limiter"] & {id: string; gain: number; window?: LimiterWindow};
type PreparedCompressor = Compressor["compressor"] & {id: string; envelope: number};

function linkedPeakChannel(frame: Float64Array): number {
  let peakChannel = 0;
  for (let channel = 1; channel < frame.length; channel++) {
    if (Math.abs(frame[channel]!) > Math.abs(frame[peakChannel]!)) peakChannel = channel;
  }
  return peakChannel;
}

function frameCoefficient(frames: number): number {
  return frames === 0 ? 0 : normalized(Math.exp(normalized(-1 / frames)));
}

function limitFrame(frame: Float64Array, frameIndex: number, stage: PreparedLimiter): number | null {
  let peakChannel = linkedPeakChannel(frame);
  let peak = Math.abs(frame[peakChannel]!);
  if (stage.window) [peak, peakChannel] = stage.window.read(frame, frameIndex, peak, peakChannel);
  const ratio = peak === 0 ? 1 : normalized(stage.ceiling / peak);
  if (!Number.isFinite(ratio)) return peakChannel;
  const target = Math.min(1, ratio);
  if (target < stage.gain) stage.gain = target;
  else stage.gain = Math.min(target, normalized(1 + normalized(normalized(stage.gain - 1) * stage.release)));
  for (let channel = 0; channel < frame.length; channel++) {
    frame[channel] = normalized(frame[channel]! * stage.gain);
  }
  return null;
}

function compressFrame(frame: Float64Array, stage: PreparedCompressor, detector = frame): number | null {
  const peakChannel = linkedPeakChannel(detector);
  const peak = Math.abs(detector[peakChannel]!);
  const a = peak > stage.envelope ? stage.attack : stage.release;
  stage.envelope = normalized(normalized(a * stage.envelope) + normalized(normalized(1 - a) * peak));
  if (!Number.isFinite(stage.envelope)) return peakChannel;

  const level = normalized(normalized(20 * Math.log(Math.max(stage.envelope, 1e-20))) / Math.log(10));
  const over = normalized(level - stage.threshold);
  const halfKnee = normalized(stage.knee / 2);
  let reduction = 0;
  if (over >= halfKnee) reduction = normalized(stage.slope * over);
  else if (over > -halfKnee) {
    const q = normalized(over + halfKnee);
    reduction = normalized(normalized(normalized(stage.slope * q) * q) / normalized(2 * stage.knee));
  }
  const gain = normalized(Math.exp(normalized(normalized(normalized(reduction + stage.makeup) / 20) * Math.log(10))));
  if (!Number.isFinite(gain)) return peakChannel;
  for (let channel = 0; channel < frame.length; channel++) {
    const sample = normalized(frame[channel]! * gain);
    if (!Number.isFinite(sample)) return channel;
    frame[channel] = sample;
  }
  return null;
}

function inRange(value: unknown, max: number): value is number {
  return typeof value === "number" && value >= 0 && value <= max;
}

function orderStages(graph: Row, graphIndex: number, channels: number, mainId: string, detectorId: string | undefined, maxDelaySamples: number,
  readCoefficients: (resourceId: string, count: number) => number[],
  readAudioKernel: (kernel: AudioKernel, count: number) => number[][]) {
  const stages = new Map<string, Stage>();
  let detectorMatrix: string | undefined;
  let delaySamples = 0;
  const graphPointer = `/graphs/${graphIndex}`;
  for (const [nodeIndex, node] of list(graph.nodes, `${graphPointer}/nodes`).entries()) {
    const nodePointer = `${graphPointer}/nodes/${nodeIndex}`;
    const key = id(node.id, `${nodePointer}/id`);
    if (stages.has(key) || key === detectorMatrix) invalid("Duplicate DSP node or channel mismatch.", `${nodePointer}/id`);
    if (node.channels !== channels) invalid("Duplicate DSP node or channel mismatch.", `${nodePointer}/channels`);
    if (node.kind === "matrix") {
      fieldsOnly(node, ["id", "kind", "channels", "inputChannels", "coefficients"], nodePointer);
      const rows = node.coefficients;
      if (detectorMatrix !== undefined || channels !== 2 || node.inputChannels !== 1 ||
          !Array.isArray(rows) || rows.length !== 2 ||
          !rows.every(row => Array.isArray(row) && row.length === 1 && row[0] === 1) ||
          !list(graph.inputs).some(port => port.id === detectorId && port.channels === 1)) {
        unsupported("Only an explicit unity mono-to-stereo detector matrix is supported.", nodePointer);
      }
      detectorMatrix = key;
    } else if (node.kind === "gain") {
      fieldsOnly(node, ["id","kind","channels","gain"], nodePointer);
      if (typeof node.gain !== "number" || !Number.isFinite(node.gain) || Math.abs(node.gain) > 64)
        invalid("Invalid DSP gain.", `${nodePointer}/gain`);
      stages.set(key, {id: key, gain: node.gain});
    } else if (node.kind === "delay") {
      fieldsOnly(node, ["id","kind","channels","delayFrames"], nodePointer);
      if (!count(node.delayFrames) || node.delayFrames < 1 || node.delayFrames > 16777216)
        invalid("Invalid DSP delay length.", `${nodePointer}/delayFrames`);
      const length = node.delayFrames * channels;
      if (length > maxDelaySamples - delaySamples)
        throw new SdkError("SDK.RESOURCE_LIMIT", "Delay storage exceeds the sample budget.", `${nodePointer}/delayFrames`);
      delaySamples += length;
      stages.set(key, {id: key, delaySamples: length});
    } else if (node.kind === "saturator") {
      fieldsOnly(node, ["id", "kind", "channels", "algorithm", "drive", "ceiling", "mix"], nodePointer);
      if ((node.algorithm !== "hard-clip" && node.algorithm !== "tanh") || !inRange(node.drive, 64) ||
          !inRange(node.ceiling, 16) || node.ceiling === 0 || !inRange(node.mix, 1)) {
        invalid("Invalid saturator algorithm or parameters.");
      }
      stages.set(key, {id: key, algorithm: node.algorithm, drive: node.drive, ceiling: node.ceiling, mix: node.mix});
    } else if (node.kind === "biquad") {
      fieldsOnly(node, ["id", "kind", "channels", "b0", "b1", "b2", "a1", "a2"], nodePointer);
      const a1 = biquadCoefficient(node.a1, `${nodePointer}/a1`);
      const a2 = biquadCoefficient(node.a2, `${nodePointer}/a2`);
      const magnitude = Math.abs(a1);
      // Compare the small difference directly near either end of the stability interval.
      const inside = magnitude < 0.5 ? magnitude < 1 + a2 : magnitude - 1 < a2;
      if (Math.abs(a2) >= 1) invalid("Unstable normalized biquad denominator.", `${nodePointer}/a2`);
      if (!inside) invalid("Unstable normalized biquad denominator.", nodePointer);
      stages.set(key, {id: key, coefficients: {
        b0: biquadCoefficient(node.b0, `${nodePointer}/b0`),
        b1: biquadCoefficient(node.b1, `${nodePointer}/b1`),
        b2: biquadCoefficient(node.b2, `${nodePointer}/b2`), a1, a2,
      }});
    } else if (node.kind === "fir") {
      fieldsOnly(node, ["id", "kind", "channels", "kernel"], nodePointer);
      const kernel = object(node.kernel);
      const resource = kernel.kind === "resource";
      const audioAsset = kernel.kind === "audioAsset";
      fieldsOnly(kernel, resource ? ["kind", "resourceId", "coefficientCount"]
        : audioAsset ? ["kind", "assetId", "startFrame", "frameCount", "channelMapping"] : ["kind", "coefficients"]);
      const inline = kernel.coefficients;
      const tapCount = resource ? kernel.coefficientCount : audioAsset ? kernel.frameCount : Array.isArray(inline) ? inline.length : 0;
      if ((kernel.kind !== "inline" && !resource && !audioAsset) || !count(tapCount) || tapCount < 1 || tapCount > 262144) {
        invalid("Invalid FIR coefficient count or kernel kind.");
      }
      const historySamples = tapCount * channels;
      if (historySamples > maxDelaySamples - delaySamples) throw new SdkError("SDK.RESOURCE_LIMIT", "FIR history exceeds the sample budget.");
      delaySamples += historySamples;
      if (audioAsset) {
        if (!count(kernel.startFrame) || (kernel.channelMapping !== "mono-shared" && kernel.channelMapping !== "parallel")) {
          invalid("Invalid audio-asset FIR window or channel mapping.");
        }
        const audio = {assetId: id(kernel.assetId), startFrame: kernel.startFrame,
          channels: kernel.channelMapping === "mono-shared" ? 1 : channels};
        stages.set(key, {id: key, kernels: readAudioKernel(audio, tapCount), historySamples});
      } else {
        const coefficients = resource ? readCoefficients(id(kernel.resourceId), tapCount) : inline;
        if (!Array.isArray(coefficients) || !coefficients.every(v => typeof v === "number" && Number.isFinite(v))) {
          invalid("Expected finite FIR coefficients.");
        }
        stages.set(key, {id: key, kernels: [coefficients], historySamples});
      }
    } else if (node.kind === "limiter") {
      fieldsOnly(node, ["id", "kind", "channels", "ceilingDb", "lookaheadFrames", "releaseFrames"], nodePointer);
      if (typeof node.ceilingDb !== "number" || !Number.isFinite(node.ceilingDb) ||
          node.ceilingDb < -120 || node.ceilingDb > 0 || !count(node.releaseFrames) || node.releaseFrames > 16777216 ||
          !count(node.lookaheadFrames) || node.lookaheadFrames > 16777216) {
        invalid("Invalid sample-peak limiter parameters.");
      }
      const lookahead = node.lookaheadFrames;
      const length = lookahead === 0 ? 0 : lookahead * channels + 2 * (lookahead + 1);
      if (length > maxDelaySamples - delaySamples) throw new SdkError("SDK.RESOURCE_LIMIT", "Limiter lookahead exceeds the sample budget.");
      delaySamples += length;
      const ceiling = normalized(Math.exp(normalized(normalized(node.ceilingDb / 20) * Math.log(10))));
      const release = frameCoefficient(node.releaseFrames);
      stages.set(key, {id: key, limiter: {ceiling, release, lookahead}});
    } else if (node.kind === "compressor") {
      fieldsOnly(node, ["id", "kind", "channels", "thresholdDb", "ratio", "kneeDb", "attackFrames", "releaseFrames", "makeupDb"], nodePointer);
      const {thresholdDb, ratio, kneeDb, attackFrames, releaseFrames, makeupDb} = node;
      if (typeof thresholdDb !== "number" || !(thresholdDb >= -120 && thresholdDb <= 24) ||
          typeof makeupDb !== "number" || !(makeupDb >= -120 && makeupDb <= 24) ||
          !inRange(ratio, 1000) || ratio < 1 || !inRange(kneeDb, 48) ||
          !count(attackFrames) || attackFrames > 16777216 || !count(releaseFrames) || releaseFrames > 16777216) {
        invalid("Invalid compressor parameters.");
      }
      stages.set(key, {id: key, compressor: {threshold: thresholdDb, slope: normalized(normalized(1 / ratio) - 1),
        knee: kneeDb, attack: frameCoefficient(attackFrames), release: frameCoefficient(releaseFrames), makeup: makeupDb}});
    } else unsupported("Expected a static gain, delay, saturator, biquad, FIR, limiter or compressor node.", `${nodePointer}/kind`);
  }
  if (!stages.size) invalid("A graph requires at least one node.", `${graphPointer}/nodes`);
  const incoming = new Map<string, { from: Row; pointer: string }>();
  const detectorNodes = new Set<string>();
  let matrixInput = false, matrixUsed = false;
  const connectionsPointer = `${graphPointer}/connections`;
  for (const [edgeIndex, edge] of list(graph.connections, connectionsPointer).entries()) {
    const edgePointer = `${connectionsPointer}/${edgeIndex}`;
    const fromPointer = `${edgePointer}/from`, toPointer = `${edgePointer}/to`;
    const to = object(edge.to, toPointer), from = object(edge.from, fromPointer);
    fieldsOnly(edge, ["from","to"], edgePointer);
    fieldsOnly(from, ["kind","id"], fromPointer);
    fieldsOnly(to, to.kind === "output" ? ["kind"] : ["kind","id","port"], toPointer);
    if (detectorMatrix !== undefined && to.kind === "node" && to.id === detectorMatrix) {
      if (matrixInput || to.port !== "in" || from.kind !== "input" || from.id !== detectorId) {
        unsupported("The detector matrix needs one connection from the declared mono sidechain input.", edgePointer);
      }
      matrixInput = true;
      continue;
    }
    if (to.kind === "node" && to.port === "detector") {
      const target = id(to.id, `${toPointer}/id`), stage = stages.get(target);
      const viaMatrix = detectorMatrix !== undefined && from.kind === "node" && from.id === detectorMatrix;
      const direct = detectorMatrix === undefined && from.kind === "input" && from.id === detectorId;
      if (!stage || !("compressor" in stage) || detectorId === undefined || !(viaMatrix || direct)) {
        unsupported("Expected an explicit sidechain input connected to a compressor detector port.", edgePointer);
      }
      if (detectorNodes.has(target)) invalid("Duplicate compressor detector connection.", `${edgePointer}/to`);
      detectorNodes.add(target);
      matrixUsed ||= viaMatrix;
      continue;
    }
    if (to.kind !== "output" && (to.kind !== "node" || to.port !== "in"))
      unsupported("Expected one audio path without control connections.", `${edgePointer}/to`);
    const target = to.kind === "output" ? "" : id(to.id, `${toPointer}/id`);
    if (incoming.has(target) || target && !stages.has(target)) invalid("Duplicate or missing DSP target.", `${edgePointer}/to`);
    incoming.set(target, { from, pointer: edgePointer });
  }
  const result: Stage[] = [], seen = new Set<string>();
  let target = "";
  while (true) {
    const connection = incoming.get(target);
    if (!connection) invalid("Disconnected DSP input.", connectionsPointer);
    const { from, pointer } = connection;
    if (from.kind === "input" && from.id === mainId) break;
    if (from.kind !== "node") invalid("Unknown DSP source port.", `${pointer}/from`);
    const key = id(from.id, `${pointer}/from/id`), stage = stages.get(key);
    if (!stage || seen.has(key)) invalid("Unresolved or cyclic serial DSP path.", `${pointer}/from`);
    seen.add(key);
    result.push(stage);
    target = key;
  }
  if (result.length !== stages.size) unsupported("All graph nodes must belong to the selected serial path.", `${graphPointer}/nodes`);
  if (detectorId !== undefined && !detectorNodes.size)
    unsupported("The sidechain input requires a compressor detector connection.", connectionsPointer);
  if (detectorMatrix !== undefined && !(matrixInput && matrixUsed)) {
    unsupported("The detector matrix must connect the sidechain input to the compressor detector.", connectionsPointer);
  }
  // The linked peak of two unity copies is the same as that of the original mono signal.
  return { stages: result.reverse(), detectorNodes, detectorMatrix: detectorMatrix !== undefined };
}

export interface SerialDspInvocation {
  readonly sampleRateHz: number;
  readonly channels: 1 | 2;
  readonly includeTail: boolean;
  readonly maxFrames: number;
  readonly maxNodeSamples: number;
  readonly maxDelaySamples: number;
  readonly sidechain?: Readonly<{ portId: string; inputF64le: Uint8Array }>;
}

export type SerialDspPreflightInvocation = Omit<SerialDspInvocation, "sidechain"> & {
  readonly inputFrames: number;
  readonly sidechain?: Readonly<{ portId: string; channels: 1 | 2 }>;
};

export interface SerialDspPreflight {
  readonly status: "ready";
  readonly operation: "offline-render";
  readonly graphId: string;
  readonly archiveIdentity: Readonly<import("./index.js").ArtifactIdentity>;
  readonly dspPath: string;
  readonly dspVersion: string;
  readonly dspSha256: string;
  readonly sampleRateHz: number;
  readonly inputFrames: number;
  readonly requestedFrames: number;
  readonly compensationFrames: number;
  readonly tailFrames: number;
  readonly main: Readonly<{ portId: string; channels: 1 | 2 }>;
  readonly sidechain?: Readonly<{ portId: string; channels: 1 | 2; required: boolean; source: "silence" | "provided" }>;
}

function validateInvocation(graphId: string, options: Omit<SerialDspInvocation, "sidechain">): void {
  if (!options || typeof options !== "object" || typeof graphId !== "string" || !graphId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a graph ID and a DSP invocation.");
  }
  const {sampleRateHz, channels, maxFrames, maxNodeSamples, maxDelaySamples} = options;
  if (!count(sampleRateHz) || !sampleRateHz || sampleRateHz > 768000) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid DSP invocation clock, width or limits.", "/invocation/sampleRateHz");
  }
  if (![1, 2].includes(channels)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid DSP invocation clock, width or limits.", "/invocation/channels");
  }
  if (typeof options.includeTail !== "boolean" ||
      !count(maxFrames) || !count(maxFrames * channels * 8) || !count(maxNodeSamples) || !count(maxDelaySamples)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid DSP invocation clock, width or limits.");
  }
}

async function prepareSerialDsp(project: OstfpInspection<CoreReadVersion>, graphId: string,
  options: Omit<SerialDspInvocation, "sidechain">, inputFrames: number, detectorPortId?: string,
  detectorBytes?: number, declaredDetectorChannels?: number) {
  const {sampleRateHz, channels, includeTail, maxFrames, maxNodeSamples, maxDelaySamples} = options;
  const inventory = await inspectOstfpHostInventory(project), member = inventory.documents.find(d => d.role === "dsp");
  if (!member) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No bound Portable DSP document.");
  if (member.family !== "OSTF-Portable-DSP" || !["1.0.0","1.1.0"].includes(member.version)) unsupported("Unsupported Portable DSP version.");
  const document = object(parseJson(project.readMember(member.path).copyBytes()));
  const graphs = list(document.graphs, "/graphs");
  const graphIndex = graphs.findIndex(graph => graph.id === graphId);
  if (graphIndex === -1) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Graph ID not found.", "/graphId");
  if (graphs.some((graph, index) => index > graphIndex && graph.id === graphId)) invalid("Ambiguous DSP graph.");
  const graph = graphs[graphIndex]!;
  const graphPointer = `/graphs/${graphIndex}`;
  fieldsOnly(graph, ["id","name","role","sampleRateHz","channels","arithmetic","initialization","compensationFrames",
    "tailFrames","inputs","nodes","connections","parameters","description","extensions","voicePolicy"], graphPointer);
  id(graph.id, `${graphPointer}/id`);
  if (typeof graph.name !== "string" || !graph.name) invalid("Missing DSP graph name.", `${graphPointer}/name`);
  if ([document, graph].some(g => g.extensions !== undefined && Object.keys(object(g.extensions)).length) ||
      graph.arithmetic !== "float64-ordered" || graph.initialization !== "node-defined-reset" ||
      (graph.role !== "effect" && graph.role !== "utility") || "voicePolicy" in graph || list(graph.parameters).length) {
    unsupported("Expected an unautomated effect or utility with the defined reset and arithmetic.");
  }
  const inputsPointer = `${graphPointer}/inputs`;
  const ports = list(graph.inputs, inputsPointer);
  const mainIndex = ports.findIndex(port => port.binding === "main");
  const detectorIndex = ports.findIndex(port => port.binding === "sidechain");
  const main = ports[mainIndex], detector = ports[detectorIndex];
  if (!main || main.required !== true || ports.length !== (detector ? 2 : 1)) {
    const pointer = main && main.required !== true ? `${inputsPointer}/${mainIndex}/required` : inputsPointer;
    unsupported("Expected one required main input and at most one sidechain input.", pointer);
  }
  const mainPointer = `${inputsPointer}/${mainIndex}`, detectorPointer = `${inputsPointer}/${detectorIndex}`;
  fieldsOnly(main, ["id","binding","channels","required","description"], mainPointer);
  if (graph.sampleRateHz !== sampleRateHz) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Input rate or channel width differs from the graph.", "/invocation/sampleRateHz");
  }
  if (graph.channels !== channels || main.channels !== channels) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Input rate or channel width differs from the graph.", "/invocation/channels");
  }
  const mainId = id(main.id, `${mainPointer}/id`);
  const detectorId = detector === undefined ? undefined : id(detector.id, `${detectorPointer}/id`);
  let detectorChannels = channels;
  if (detector) {
    fieldsOnly(detector, ["id", "binding", "channels", "required", "description"], detectorPointer);
    if (detectorId === mainId || typeof detector.required !== "boolean") {
      const field = detectorId === mainId ? "id" : "required";
      invalid("Invalid sidechain input declaration.", `${detectorPointer}/${field}`);
    }
    if (detector.channels !== 1 && detector.channels !== channels) {
      unsupported("The sidechain input must be mono or match the graph channel width.", `${detectorPointer}/channels`);
    }
    detectorChannels = detector.channels === 1 ? 1 : channels;
  }
  if (detectorPortId !== undefined && detectorPortId !== detectorId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The sidechain stream must name the graph's declared sidechain port.",
      "/invocation/sidechain/portId");
  }
  if (detector?.required && detectorPortId === undefined) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "A required sidechain stream was not supplied.", "/invocation/sidechain");
  }
  if (declaredDetectorChannels !== undefined && declaredDetectorChannels !== detectorChannels) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The detector width must match the declared sidechain port.",
      "/invocation/sidechain/channels");
  }
  if (detectorBytes !== undefined && detectorBytes !== inputFrames * detectorChannels * 8) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The detector buffer must match the declared port width and main frame count.",
      "/invocation/sidechain/inputF64le");
  }
  if (!count(graph.compensationFrames) || !count(graph.tailFrames)) invalid("Invalid raw output alignment or tail.");
  const frames = inputFrames + (includeTail ? graph.tailFrames : 0);
  const readCoefficients = coefficientReader(project, member.path, document.resources);
  const production = inventory.documents.find(entry => entry.role === "productionSession");
  const readAudioKernel = audioKernelReader(project, production, document.productionSha256);
  const { stages, detectorNodes, detectorMatrix } = orderStages(graph, graphIndex, channels, mainId, detectorId, Math.min(maxDelaySamples, bufferSamples),
    readCoefficients, (kernel, tapCount) => readAudioKernel(kernel, tapCount, sampleRateHz));
  const workPerSample = stages.reduce((sum, stage) => sum + ("kernels" in stage ? stage.kernels[0]!.length : 1),
    detectorNodes.size + Number(detectorMatrix));
  if (!count(frames) || frames > maxFrames || frames * channels > bufferSamples || frames * channels > Math.floor(maxNodeSamples / workPerSample)) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "DSP invocation exceeds its frame or node-sample budget.");
  }
  const plan = {
    graphId, archiveIdentity: inventory.identity, dspPath: member.path, dspVersion: member.version, dspSha256: member.sha256,
    sampleRateHz, inputFrames, requestedFrames: frames, compensationFrames: graph.compensationFrames, tailFrames: graph.tailFrames,
    main: { portId: mainId, channels },
    ...(detector && { sidechain: { portId: detectorId!, channels: detectorChannels, required: detector.required as boolean,
      source: detectorPortId === undefined ? "silence" as const : "provided" as const } }),
  };
  return { plan, stages, detectorNodes };
}

/** Validate a bounded offline invocation without supplying or processing PCM. */
export async function preflightPortableDspSerial(project: OstfpInspection<CoreReadVersion>,
  graphId: string, options: SerialDspPreflightInvocation): Promise<SerialDspPreflight> {
  validateInvocation(graphId, options);
  const {inputFrames, channels, maxFrames, sidechain} = options;
  if (!count(inputFrames)) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a main input frame count.", "/invocation/inputFrames");
  if (inputFrames > Math.min(maxFrames, Math.floor(bufferSamples / channels))) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "DSP invocation exceeds its frame or node-sample budget.", "/invocation/inputFrames");
  }
  if (sidechain !== undefined && (!sidechain || typeof sidechain.portId !== "string" || !sidechain.portId ||
      ![1, 2].includes(sidechain.channels))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a sidechain port ID and one or two channels.", "/invocation/sidechain");
  }
  const { plan } = await prepareSerialDsp(project, graphId, options, inputFrames, sidechain?.portId, undefined,
    sidechain?.channels);
  return { status: "ready" as const, operation: "offline-render" as const, ...plan };
}

/** Execute a fresh raw graph invocation on explicitly supplied interleaved float64le input. */
export async function renderPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string,
  inputF64le: Uint8Array, options: SerialDspInvocation) {
  validateInvocation(graphId, options);
  const {sampleRateHz, channels, maxFrames} = options;
  const input = ByteSequence.capture(inputF64le, Math.min(bufferSamples, maxFrames * channels) * 8);
  const inputFrames = input.byteLength / (8 * channels);
  if (!count(inputFrames)) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected complete interleaved float64le frames.");
  const sidechain = options.sidechain;
  if (sidechain !== undefined && (!sidechain || typeof sidechain.portId !== "string" || !sidechain.portId ||
      !(sidechain.inputF64le instanceof Uint8Array))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a sidechain port ID and interleaved Float64 bytes.");
  }
  if (sidechain && ![inputFrames * 8, input.byteLength].includes(sidechain.inputF64le.byteLength)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected one or two detector samples per main input frame.",
      "/invocation/sidechain/inputF64le");
  }
  const detectorPortId = sidechain?.portId;
  const detectorInput = sidechain && ByteSequence.capture(sidechain.inputF64le, input.byteLength);
  const { plan, stages, detectorNodes } = await prepareSerialDsp(project, graphId, options,
    inputFrames, detectorPortId, detectorInput?.byteLength);
  const frames = plan.requestedFrames, detectorChannels = plan.sidechain?.channels ?? channels;
  const samples = new DataView(input.copyBytes().buffer);
  const detectorSamples = detectorInput && new DataView(detectorInput.copyBytes().buffer);
  const output = new Uint8Array(frames * channels * 8), view = new DataView(output.buffer);
  const prepareScalar = (s: ScalarStage) => {
    // A reset delay at least as long as the entire request (including tail)
    // returns only zeros. Keep the declared budget check and all upstream work.
    if ("delaySamples" in s) return {id: s.id, cursor: 0,
      ring: s.delaySamples >= frames * channels ? null : new Float64Array(s.delaySamples)};
    if ("coefficients" in s) return {...s, history: new Float64Array(channels * 4)};
    if ("kernels" in s) return {...s, ring: new Float64Array(s.historySamples)};
    return s;
  };
  const phases: {scalar: ReturnType<typeof prepareScalar>[]; dynamics?: PreparedLimiter | PreparedCompressor}[] = [];
  let scalar: ReturnType<typeof prepareScalar>[] = [];
  for (const stage of stages) {
    if ("limiter" in stage) {
      const {lookahead} = stage.limiter;
      phases.push({scalar, dynamics: {id: stage.id, gain: 1, ...stage.limiter,
        ...(lookahead > 0 && {window: new LimiterWindow(lookahead, channels)})}});
      scalar = [];
    } else if ("compressor" in stage) {
      phases.push({scalar, dynamics: {id: stage.id, envelope: 0, ...stage.compressor}});
      scalar = [];
    } else {
      scalar.push(prepareScalar(stage));
    }
  }
  phases.push({scalar});
  const frame = new Float64Array(channels);
  const detectorFrame = new Float64Array(detectorChannels);
  let completedFrames = 0;
  let failure: {frame: number; channel: number; nodeId: string | null} | null = null;
  render: for (; completedFrames < frames; completedFrames++) {
    const firstSample = completedFrames * channels;
    for (let index = 0; index < phases.length; index++) {
      const phase = phases[index]!;
      for (let channel = 0; channel < channels; channel++) {
        const sampleIndex = firstSample + channel;
        let value = frame[channel]!;
        if (index === 0) {
          value = completedFrames < inputFrames ? samples.getFloat64(sampleIndex * 8, true) : 0;
          if (!Number.isFinite(value)) { failure = {frame: completedFrames, channel, nodeId: null}; break render; }
        }
        for (const stage of phase.scalar) {
          if ("gain" in stage) value *= stage.gain;
          else if ("drive" in stage) value = saturate(value, stage);
          else if ("history" in stage) value = biquad(value, channel, stage);
          else if ("kernels" in stage) value = convolve(value, sampleIndex, channels, stage.kernels[channel] ?? stage.kernels[0]!, stage.ring);
          else if (!stage.ring) value = 0;
          else {
            const old = stage.ring[stage.cursor]!;
            stage.ring[stage.cursor] = value;
            stage.cursor = (stage.cursor + 1) % stage.ring.length;
            value = old;
          }
          if (!Number.isFinite(value)) { failure = {frame: completedFrames, channel, nodeId: stage.id}; break render; }
          value = normalized(value);
        }
        frame[channel] = value;
      }
      if (phase.dynamics) {
        const stage = phase.dynamics;
        const external = detectorNodes.has(stage.id);
        if (external && detectorSamples && completedFrames < inputFrames) {
          for (let channel = 0; channel < detectorChannels; channel++) {
            const value = detectorSamples.getFloat64((completedFrames * detectorChannels + channel) * 8, true);
            if (!Number.isFinite(value)) { failure = {frame: completedFrames, channel, nodeId: stage.id}; break render; }
            detectorFrame[channel] = value;
          }
        } else if (external) detectorFrame.fill(0);
        const channel = "gain" in stage ? limitFrame(frame, completedFrames, stage)
          : compressFrame(frame, stage, external ? detectorFrame : frame);
        if (channel !== null) {
          failure = {frame: completedFrames, channel, nodeId: stage.id};
          break render;
        }
      }
    }
    for (let channel = 0; channel < channels; channel++) {
      view.setFloat64((firstSample + channel) * 8, frame[channel]!, true);
    }
  }
  return {status: failure ? "partial" as const : "complete" as const, failure, archiveIdentity: plan.archiveIdentity, dspSha256: plan.dspSha256,
    graphId, inputIdentity: await input.identify(), sampleRateHz, channels, inputFrames, requestedFrames: frames, completedFrames,
    ...(detectorInput && { sidechainIdentity: { portId: detectorPortId!, ...await detectorInput.identify() } }),
    compensationFrames: plan.compensationFrames, output: ByteSequence.capture(output.subarray(0, completedFrames * channels * 8), output.byteLength)};
}
