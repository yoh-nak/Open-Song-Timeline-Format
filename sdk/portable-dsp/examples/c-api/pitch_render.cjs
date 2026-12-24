// SPDX-License-Identifier: MIT
// Standalone Node host for the bounded pitch session v1 reference documents.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createHash } = require("node:crypto");
const { isDeepStrictEqual: equal } = require("node:util");

const hash = data => createHash("sha256").update(data).digest("hex");
function check(condition, message) {
  if (!condition) throw Error(message);
}

function snapshot(file, limit) {
  const fd = fs.openSync(file, "r");
  try {
    const info = fs.fstatSync(fd);
    check(info.isFile() && info.size <= limit, "unsupported-size");
    const bytes = Buffer.alloc(info.size);
    for (let pos = 0; pos < bytes.length;) {
      const n = fs.readSync(fd, bytes, pos, bytes.length - pos, null);
      check(n > 0, "short-read");
      pos += n;
    }
    check(fs.fstatSync(fd).size === bytes.length, "changed-size");
    return bytes;
  } finally {
    fs.closeSync(fd);
  }
}

function document(bytes, integersOnly = false) {
  const text = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
  // Count JSON property tokens before parsing, including escaped spellings.
  let count = 0;
  for (const token of text.matchAll(/"(?:[^"\\]|\\.)*"\s*:?/g)) {
    if (token[0].endsWith(":")) count++;
  }
  const obj = JSON.parse(text, (_, value, context) => {
    if (value && typeof value === "object" && !Array.isArray(value)) count -= Object.keys(value).length;
    if (typeof value === "number") {
      check(Number.isFinite(value), "nonfinite");
      if (integersOnly) check(/^-?\d+$/.test(context?.source), "integer-required");
    }
    return value;
  });
  check(count === 0, "duplicate-key");
  return obj;
}

function sourceIdentity(bytes) {
  const four = i => bytes.toString("latin1", i, i + 4);
  check(bytes.length >= 44 && four(0) === "RIFF" && bytes.readUInt32LE(4) === bytes.length - 8 &&
    four(8) === "WAVE" && four(12) === "fmt " && bytes.readUInt32LE(16) === 16 &&
    bytes.readUInt16LE(20) === 1 && bytes.readUInt16LE(22) === 1 &&
    bytes.readUInt16LE(32) === 2 && bytes.readUInt16LE(34) === 16 &&
    four(36) === "data" && bytes.readUInt32LE(40) === bytes.length - 44 &&
    bytes.length % 2 === 0, "unsupported-wav");
  const rate = bytes.readUInt32LE(24);
  check(rate >= 16000 && rate <= 48000 && bytes.readUInt32LE(28) === 2 * rate, "invalid-rate");
  return { sha256: hash(bytes), sampleRateHz: rate, frames: (bytes.length - 44) / 2 };
}

function segments({ regions, windows }, { sampleRateHz: rate, frames }) {
  check(Array.isArray(regions) && regions.length > 0 && regions.length <= 64 &&
    Array.isArray(windows), "invalid-regions");
  const width = 4 * Math.ceil(rate / 80);
  const spans = [];
  let next, index = 0;
  for (const part of regions) {
    check(Array.isArray(part) && part.length === 3, "invalid-region");
    const [a, b, kind] = part;
    check(Number.isInteger(a) && Number.isInteger(b) && a >= 0 && a < b && b <= frames &&
      (next === undefined || next === a) && b - regions[0][0] <= 2 * rate, "invalid-range");
    next = b;
    if (kind === "unvoiced") {
      spans.push([a, b, kind, []]);
      continue;
    }
    check(kind === "mono", "unsupported-source");
    const contour = [];
    let cursor = a;
    function emit(end) {
      if (end <= cursor) return;
      const points = contour.filter(([i]) => cursor <= i && i < end);
      const voiced = points.length > 0 && end - cursor >= width;
      spans.push([cursor, end, voiced ? "voiced" : "undetected", voiced ? points : []]);
    }
    for (let i = a; i + width <= b; i = Math.min(i + width / 4, b - width)) {
      const win = windows[index++];
      check(win && win.engine === "yin-cmnd-v1" && win.resultVersion === 1 &&
        win.sampleRateHz === rate && win.channel === 0 && win.minHz === 80 && win.maxHz === 1000 &&
        win.startFrame === i && win.endFrameExclusive === i + width, "invalid-window");
      const { pitchHz: f, periodicity: q, reason } = win;
      check(f === null ? q === null && typeof reason === "string" :
        Number.isFinite(f) && f >= 80 && f <= 1000 && Number.isFinite(q) &&
        q >= 0 && q <= 1 && reason === null, "invalid-pitch");
      if (f !== null && q >= 0.95) {
        contour.push([i + width / 2, f]);
      } else {
        const previous = spans.at(-1);
        if (cursor >= i && previous && previous[0] >= a && previous[2] === "undetected") {
          previous[1] = i + width;
        } else {
          emit(i);
          spans.push([i, i + width, "undetected", []]);
        }
        cursor = i + width;
      }
      if (i + width === b) break;
    }
    emit(b);
  }
  check(index === windows.length && spans.some(s => s[2] === "voiced"), "invalid-coverage");
  return spans;
}

function interpolate(points) {
  let k = 0;
  return frame => {
    while (k < points.length && points[k][0] <= frame) k++;
    if (!k) return points[0][1];
    if (k === points.length) return points[k - 1][1];
    const [x, y] = points[k - 1], [u, v] = points[k];
    return y + (v - y) * (frame - x) / (u - x);
  };
}

function nearestEven(value) {
  const n = Math.floor(value);
  return value - n === 0.5 ? n + (n & 1) : Math.round(value);
}

// Only an explicit host argument may choose a local executable, never the session.
function nativeSelection(executable, rate, start, end, points, runs, sample) {
  const voiced = runs.filter(r => r[2] === "voiced");
  const fields = [1, rate, start, end - start, points.length, voiced.length];
  for (const [i, cents] of points) fields.push(i, cents);
  for (const [a, b, , contour] of voiced) {
    fields.push(a, b, contour.length);
    for (const [i, hz] of contour) fields.push(i, hz);
  }
  for (let i = start; i < end; i++) fields.push(sample(i));
  const job = require("node:child_process").spawnSync(executable, [], {
    input: fields.join(" ") + "\n", windowsHide: true, timeout: 30000, maxBuffer: 192000
  });
  check(!job.error && job.status === 0 && job.stdout.length === 2 * (end - start), "native-render-failed");
  for (const [a, b, state] of runs) {
    for (let i = a; i < b; i++) {
      if (state !== "voiced" || i === a || i === b - 1)
        check(job.stdout.readInt16LE(2 * (i - start)) === sample(i), "native-boundary-mismatch");
    }
  }
  return job.stdout;
}

function render(wav, analysisBytes, curveBytes, executable) {
  const source = sourceIdentity(wav);
  const analysis = document(analysisBytes), curve = document(curveBytes, true);
  const analysisSha256 = hash(analysisBytes);
  check(analysis.format === "pitch-analysis-v1" && Object.keys(analysis).length === 4 &&
    equal(analysis.source, source), "stale-analysis");
  check(curve.format === "pitch-curve-v1" && Object.keys(curve).length === 3 &&
    curve.analysisSha256 === analysisSha256, "stale-curve");
  const runs = segments(analysis, source);
  const start = runs[0][0], end = runs.at(-1)[1], points = curve.points;
  check(Array.isArray(points) && points.length >= 2 && points.length <= 256 &&
    points.every((p, i) => Array.isArray(p) && p.length === 2 && p.every(Number.isSafeInteger) &&
      Math.abs(p[1]) <= 600 && (!i || p[0] > points[i-1][0])) &&
    points[0][0] === start && points.at(-1)[0] === end, "invalid-curve");
  const cents = interpolate(points), rate = source.sampleRateHz;
  const output = Buffer.from(wav);
  const offset = frame => 44 + 2 * frame;
  const sample = frame => wav.readInt16LE(offset(frame));
  if (executable) {
    nativeSelection(executable, rate, start, end, points, runs, sample).copy(output, offset(start));
  } else for (const [a, b, state, contour] of runs) {
    if (state !== "voiced") continue;
    const pitch = interpolate(contour);
    function at(t) {
      if (t >= b - 1) return sample(b - 1);
      if (t <= a) return sample(a);
      const j = Math.floor(t);
      return sample(j) + (sample(j + 1) - sample(j)) * (t - j);
    }
    let fraction = 0;
    for (let i = a; i < b; ++i) {
      const period = rate / pitch(i);
      const mix = Math.min(1, (Math.min(i - a, b - 1 - i) / period - 1) / 2);
      if (mix > 0) {
        const right = at(i + fraction * period), left = at(i - (1 - fraction) * period);
        const wet = right + (left - right) * fraction;
        output.writeInt16LE(nearestEven(sample(i) + mix * (wet - sample(i))), offset(i));
      }
      fraction += (2 ** (cents(i) / 1200) - 1) / period;
      fraction -= Math.floor(fraction);
    }
  }
  const receipt = {
    format: "pitch-render-v1", analysisSha256, curveSha256: hash(curveBytes), source,
    startFrame: start, endFrameExclusive: end, frameCount: end - start,
    sampleRateHz: rate, outputFrames: source.frames, latencyFrames: 0, tailFrames: 0,
    selectionSha256: hash(output.subarray(offset(start), offset(end))),
    spans: runs.map(s => s.slice(0, 3)), wavSha256: hash(output)
  };
  return { output, receipt };
}

function historyVersion(bytes, trusted, index) {
  check(hash(bytes) === trusted, "untrusted-record");
  const history = document(bytes, true);
  const shape = (value, fields) => value && typeof value === "object" &&
    !Array.isArray(value) && equal(Object.keys(value).sort(), fields);
  check(shape(history, ["cursor", "format", "versions"]) && history.format === "pitch-history/1" &&
    Array.isArray(history.versions) && history.versions.length >= 1 && history.versions.length <= 16,
    "invalid-history");
  const valid = i => Number.isInteger(i) && i >= 0 && i < history.versions.length;
  check(valid(history.cursor), "invalid-cursor");
  check(index === undefined || /^(0|[1-9]\d*)$/.test(index), "invalid-index");
  const selected = index === undefined ? history.cursor : Number(index);
  check(valid(selected), "invalid-index");
  let analysis, chosen;
  for (const [i, raw] of history.versions.entries()) {
    check(typeof raw === "string" && raw.isWellFormed(), "invalid-version");
    const packet = document(Buffer.from(raw));
    check(shape(packet, ["analysis", "curve", "format", "receipt"]) &&
      packet.format === "pitch-handoff/1" && typeof packet.analysis === "string" &&
      typeof packet.curve === "string" && packet.analysis.isWellFormed() && packet.curve.isWellFormed(),
      "invalid-version");
    if (i === 0) analysis = packet.analysis;
    check(packet.analysis === analysis, "different-analysis");
    const digest = hash(Buffer.from(analysis));
    const curve = Buffer.from(packet.curve);
    check(packet.receipt?.analysisSha256 === digest && packet.receipt.curveSha256 === hash(curve) &&
      document(curve, true)?.analysisSha256 === digest, "stale-version");
    if (i === selected) chosen = { analysis: Buffer.from(analysis), curve, expected: packet.receipt };
  }
  return chosen;
}

function main(argv) {
  let executable;
  if (argv[0] === "--native") {
    check(argv[1] && path.isAbsolute(argv[1]), "absolute-native-path-required");
    executable = argv[1];
    argv = argv.slice(2);
  }
  const [action, source, analysis, curve, target, prior, ...extra] = argv;
  check(target && !extra.length && (action === "render" && !prior || action === "reopen" && prior ||
    action === "history"), "render source analysis curve new.wav | reopen source analysis curve new.wav receipt" +
    " | history source history.json historySha256 new.wav [index]");
  const json = p => snapshot(p, 1048576);
  const input = action === "history" ? historyVersion(json(analysis), curve, prior) :
    { analysis: json(analysis), curve: json(curve), expected: prior && document(json(prior)) };
  const { output, receipt } = render(snapshot(source, 64 * 1024 * 1024), input.analysis, input.curve, executable);
  if (action !== "render") check(equal(receipt, input.expected), "receipt-mismatch");
  const stage = fs.mkdtempSync(path.join(path.dirname(target), ".pitch-"));
  const file = path.join(stage, "checked.wav");
  try {
    fs.writeFileSync(file, output, { flag: "wx" });
    fs.linkSync(file, target);
  } finally {
    if (fs.existsSync(file)) fs.unlinkSync(file);
    fs.rmdirSync(stage);
  }
  console.log(JSON.stringify(receipt));
}

try {
  main(process.argv.slice(2));
} catch (error) {
  console.error(JSON.stringify({ error: error.code || error.message }));
  process.exitCode = 2;
}
