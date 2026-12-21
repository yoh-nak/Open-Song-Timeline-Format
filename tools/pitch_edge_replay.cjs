// SPDX-License-Identifier: MIT
// Internal replay of the Python boundary study. Node 24, canonical mono PCM16.
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const {createHash} = require("node:crypto");
const {execFileSync, spawnSync} = require("node:child_process");
const {isDeepStrictEqual: equal} = require("node:util");
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const edge = 441, guard = 1103;

function requireThat(value, reason) {
  if (!value) throw Error(reason);
}

function read(file, limit) {
  const fd = fs.openSync(file, "r");
  try {
    const stat = fs.fstatSync(fd);
    requireThat(stat.isFile() && stat.size <= limit, "bad-size");
    const bytes = Buffer.alloc(stat.size);
    for (let i = 0; i < bytes.length;) {
      const count = fs.readSync(fd, bytes, i, bytes.length - i, null);
      requireThat(count > 0, "short-read");
      i += count;
    }
    requireThat(fs.fstatSync(fd).size === bytes.length, "changed-size");
    return bytes;
  } finally {
    fs.closeSync(fd);
  }
}

function peak(samples, width) {
  let max = 0;
  for (let i = 1; i <= width; ++i) max = Math.max(max, Math.abs(samples[i] - samples[i-1]));
  return max;
}

function energy(samples) {
  let total = 0;
  for (let i = 1; i <= edge; ++i) total += samples[i] ** 2;
  return total;
}

function nearestEven(n) {
  const lower = Math.floor(n);
  return n - lower === 0.5 ? lower + (lower & 1) : Math.round(n);
}

function protect(wav, output, frame, direction) {
  const offset = i => 44 + 2 * (frame + direction * i);
  const extract = data => Array.from({length: guard+1}, (_, i) => data.readInt16LE(offset(i)));
  const dry = extract(wav), base = extract(output);
  requireThat(dry[0] === base[0] && dry[1] === base[1], "bad-join");
  const limit = peak(dry, edge), power = energy(base);
  if (!power || peak(base, edge) <= limit) return 0;
  for (let step = 1; step <= 16; ++step) {
    const trial = base.slice();
    for (let i = 1; i <= edge; ++i) {
      const mix = step / 16 * (1 + Math.cos(Math.PI * (i-1) / edge)) / 2;
      trial[i] = nearestEven(base[i] + mix * (dry[i] - base[i]));
    }
    if (peak(trial, edge) > limit || peak(trial, guard) > peak(base, guard) ||
        Math.abs(10 * Math.log10(energy(trial) / power)) > 0.25) continue;
    for (let i = 1; i <= edge; ++i) output.writeInt16LE(trial[i], offset(i));
    return step;
  }
  return 0;
}

function nativeEdges(worker, wav, output, a, b, smooth = false) {
  const ends = [[a-1, 1], [b, -1]];
  const packet = Buffer.alloc(8 * (guard+1));
  let cursor = 0;
  for (const [start, direction] of ends) {
    for (const data of [wav, output]) {
      for (let i = 0; i <= guard; ++i) {
        cursor = packet.writeInt16LE(data.readInt16LE(44 + 2*(start + i*direction)), cursor);
      }
    }
  }
  const size = 2 * (1 + 2*edge);
  const job = spawnSync(worker, smooth ? ["--smooth"] : [], {
    input: packet, maxBuffer: size, timeout: 30000, windowsHide: true
  });
  requireThat(!job.error && job.status === 0 && job.stdout.length === size, "edge-worker-failed");
  cursor = 0;
  return ends.map(([start, direction]) => {
    const step = job.stdout[cursor++];
    requireThat(step <= 16, "invalid-edge-step");
    for (let i = 1; i <= edge; ++i) {
      const offset = 44 + 2*(start + i*direction);
      const sample = job.stdout.readInt16LE(cursor);
      cursor += 2;
      if (!step || i === 1 || (smooth && i === edge)) requireThat(output.readInt16LE(offset) === sample, "invalid-edge-pcm");
      output.writeInt16LE(sample, offset);
    }
    return step;
  });
}

function replay(args) {
  let pitchWorker, edgeWorker;
  if (args[0] === "--native") {
    [, pitchWorker, edgeWorker] = args;
    requireThat(pitchWorker && edgeWorker && path.isAbsolute(pitchWorker) &&
      path.isAbsolute(edgeWorker), "absolute-worker-paths-required");
    args = args.slice(3);
  }
  let expected;
  if (args[0] === "--smooth") {
    expected = args[1];
    requireThat(edgeWorker && typeof expected === "string" && /^[a-f0-9]{64}$/.test(expected),
      "native-and-trusted-smooth-hash-required");
    args = args.slice(2);
  }
  const [source, record, trusted, target, ...extra] = args;
  requireThat(source && record && trusted && !extra.length, "source.wav record.json trustedSha256 [new.wav]");
  const bytes = read(record, 1048576);
  requireThat(hash(bytes) === trusted, "untrusted-record");
  const saved = JSON.parse(bytes);
  requireThat(saved && equal(Object.keys(saved), ["format", "policy", "analysis", "curve",
    "baselineSha256", "steps16", "selectionSha256", "wavSha256"]) &&
    bytes.equals(Buffer.from(JSON.stringify(saved))) && saved.format === "pitch-edge-replay/1" &&
    saved.policy === "cosine-441-1103-16-025/1" &&
    typeof saved.analysis === "string" && typeof saved.curve === "string", "unsupported-record");
  const wav = read(source, 64 * 1024 * 1024);
  const analysis = JSON.parse(saved.analysis);
  requireThat(hash(wav) === analysis.source.sha256, "stale-source");
  requireThat(analysis.source.sampleRateHz === 44100, "unsupported-rate");
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "ostf-edges-"));
  try {
    const [info, edit, file] = ["analysis.json", "curve.json", "base.wav"]
      .map(name => path.join(dir, name));
    fs.writeFileSync(info, saved.analysis);
    fs.writeFileSync(edit, saved.curve);
    const renderer = path.resolve(__dirname, "../sdk/portable-dsp/examples/c-api/pitch_render.cjs");
    let receipt;
    try {
      receipt = JSON.parse(execFileSync(process.execPath,
        [renderer, ...(pitchWorker ? ["--native", pitchWorker] : []), "render", source, info, edit, file],
        {timeout: 60000, windowsHide: true, stdio: ["ignore", "pipe", "pipe"]}));
    } catch (error) {
      if (error.status === 2) throw Error("render-refused");
      throw error;
    }
    const output = read(file, wav.length);
    fs.unlinkSync(file);
    const {startFrame: a, endFrameExclusive: b} = receipt;
    requireThat(output.length === wav.length && hash(output) === saved.baselineSha256 &&
      receipt.latencyFrames === 0 && receipt.tailFrames === 0, "baseline-mismatch");
    requireThat(a > 0 && b < receipt.outputFrames && b-a >= 2*guard &&
      equal(receipt.spans, [[a,b,"voiced"]]), "unsupported-span");
    const steps16 = edgeWorker ? nativeEdges(edgeWorker, wav, output, a, b) :
      [protect(wav, output, a-1, 1), protect(wav, output, b, -1)];
    const selectionSha256 = hash(output.subarray(44+2*a, 44+2*b)), wavSha256 = hash(output);
    requireThat(equal(steps16, saved.steps16) && selectionSha256 === saved.selectionSha256 &&
      wavSha256 === saved.wavSha256, "edge-mismatch");
    let result = {steps16, selectionSha256, wavSha256};
    if (expected) {
      // The previous WAV is verified before the optional second pass.
      const smoothSteps16 = nativeEdges(edgeWorker, wav, output, a, b, true);
      requireThat(hash(output) === expected && smoothSteps16.every((s, i) => !s || !steps16[i]),
        "smooth-mismatch");
      result = {steps16, smoothSteps16, previousSha256: wavSha256,
        selectionSha256: hash(output.subarray(44+2*a, 44+2*b)), wavSha256: expected};
    }
    if (target) {
      // Publish only a fully verified file, without replacing existing paths.
      const stage = fs.mkdtempSync(path.join(path.dirname(target), ".edge-"));
      try {
        const checked = path.join(stage, "checked.wav");
        fs.writeFileSync(checked, output, {flag:"wx"});
        fs.linkSync(checked, target);
      } finally {
        fs.rmSync(path.join(stage, "checked.wav"), {force:true});
        fs.rmdirSync(stage);
      }
    }
    return result;
  } finally {
    for (const name of ["analysis.json", "curve.json", "base.wav"])
      fs.rmSync(path.join(dir, name), {force:true});
    fs.rmdirSync(dir);
  }
}

try {
  console.log(JSON.stringify(replay(process.argv.slice(2))));
} catch (e) {
  console.error(JSON.stringify({error:e.code || e.message}));
  process.exitCode = 2;
}
