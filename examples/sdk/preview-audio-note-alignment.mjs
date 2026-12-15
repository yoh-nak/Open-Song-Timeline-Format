// SPDX-License-Identifier: MIT
import { createHash } from "node:crypto";
import { open, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { isDeepStrictEqual, parseArgs } from "node:util";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = (name) => installed
  ? pathToFileURL(resolve(installed, "dist", name))
  : new URL(`../../sdk/typescript/dist/${name}`, import.meta.url);
const { readCoreSourceTickPositions, stageCoreNotePlacements } = await import(sdk("index.js"));
const { parseJson } = await import(sdk("json.js"));
const { frameFraction } = await import(sdk("package.js"));

const maxBytes = 1_000_000;
const maxChecks = 20_000;
const maxPosition = Number.MAX_SAFE_INTEGER;
const maxNotes = 64;

function integer(value, name, minimum = 0, maximum = maxPosition) {
  if (!Number.isSafeInteger(value) || value < minimum || value > maximum) {
    throw new RangeError(`${name} must be an integer in [${minimum}, ${maximum}].`);
  }
  return value;
}

function object(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function readObject(bytes) {
  if (!(bytes instanceof Uint8Array) || bytes.length > maxBytes) throw new Error("Input exceeds the byte limit.");
  const value = parseJson(bytes);
  if (!object(value)) throw new Error("Expected a JSON object.");
  return value;
}

function ratio(n, d) {
  const sign = n < 0n ? -1n : 1n;
  const result = frameFraction(n * sign, d);
  if (!result) throw new RangeError("Alignment exceeds exact fraction precision.");
  return [result[0] * sign, result[1]];
}

const minus = ([a, b], [c, d]) => ratio(a * d - c * b, b * d);
const asJson = ([n, d]) => ({ numerator: String(n), denominator: String(d) });
const sha = (bytes) => createHash("sha256").update(bytes).digest("hex");

function snapRange(start, end, spacing) {
  const grid = BigInt(spacing);
  const snap = ([n, d]) => {
    const scale = d * grid;
    const index = n / scale;
    const doubledRemainder = 2n * (n % scale);
    const roundUp = doubledRemainder > scale || (doubledRemainder === scale && index % 2n === 1n);
    return grid * (index + BigInt(roundUp));
  };
  const first = snap(start);
  const last = snap(end);
  if (last > BigInt(maxPosition)) return { status: "outside-tick-range" };
  if (first === last) return { status: "collapsed", atTick: Number(first) };
  return { status: "mapped", startTick: Number(first), endTickExclusive: Number(last),
    startErrorTicks: asJson(minus([first, 1n], start)), endErrorTicks: asJson(minus([last, 1n], end)) };
}

export function previewAudioNoteAlignment(core, analysis, { wavOriginTick, snapTicks }) {
  const origin = integer(wavOriginTick, "WAV origin tick");
  if (snapTicks !== undefined) integer(snapTicks, "Snap grid spacing", 1);
  const report = readObject(analysis);
  const { windows, noteCandidates } = report;
  if (report.resultVersion !== 1 || !Array.isArray(windows) || !windows.length || windows.length > maxNotes ||
      !Array.isArray(noteCandidates) || noteCandidates.length > maxNotes || !object(windows[0])) {
    throw new Error("Expected a bounded WAV note-candidate report version 1.");
  }
  const hop = integer(report.hopFrames, "Window hop", 1, 4096);
  const rate = integer(windows[0].sampleRateHz, "Sample rate", 1, 768000);
  const channel = integer(windows[0].channel, "Channel", 0, 1);
  const first = integer(windows[0].startFrame, "Window start");
  const last = integer(first + hop * windows.length, "Analysis end");
  if (!windows.every((window, index) => object(window) && window.startFrame === first + index * hop &&
    window.frameCount === hop && window.channel === channel && window.sampleRateHz === rate)) {
    throw new Error("Note alignment requires consecutive full windows on one audio clock and channel.");
  }
  const minimum = integer(report.minNoteWindows, "Minimum note windows", 1, maxNotes);
  let previous = first;
  const aligned = noteCandidates.map((note) => {
    if (!object(note)) throw new Error("Expected a note candidate object.");
    const start = integer(note.startFrame, "Candidate start", previous, last);
    const end = integer(note.endFrameExclusive, "Candidate end", start + 1, last);
    const count = integer(note.windowCount, "Candidate window count", minimum, maxNotes);
    const pitch = integer(note.midiPitch, "MIDI pitch", 0, 127);
    if ((start - first) % hop || end - start !== count * hop) {
      throw new Error("Candidate bounds must cover full analysis windows.");
    }
    previous = end;
    return { midiPitch: pitch, startFrame: start, endFrameExclusive: end };
  });
  const frames = aligned.flatMap((note) => [note.startFrame, note.endFrameExclusive]);
  const positions = readCoreSourceTickPositions(core, frames, rate, origin, maxBytes, maxChecks);
  for (const [index, note] of aligned.entries()) {
    const { numerator: startN, denominator: startD } = positions[2 * index];
    const { numerator: endN, denominator: endD } = positions[2 * index + 1];
    note.startSourceTick = { numerator: startN, denominator: startD };
    note.endSourceTickExclusive = { numerator: endN, denominator: endD };
    if (snapTicks !== undefined) {
      note.gridPreview = snapRange([BigInt(startN), BigInt(startD)], [BigInt(endN), BigInt(endD)], snapTicks);
    }
  }
  const result = { resultVersion: 1, scoreSha256: sha(core), analysisSha256: sha(analysis), wavOriginTick: origin,
    sampleRateHz: rate, channel, noteCandidates: aligned };
  if (snapTicks !== undefined) result.snapTicks = snapTicks;
  return result;
}

export async function stageAudioNoteAlignment(core, analysis, review, { track, clip }) {
  if (typeof track !== "string" || !track || typeof clip !== "string" || !clip) {
    throw new Error("Staging requires nonempty Track and Clip IDs.");
  }
  const accepted = readObject(review);
  const snap = integer(accepted.snapTicks, "Reviewed snap grid", 1);
  const expected = previewAudioNoteAlignment(core, analysis, { wavOriginTick: accepted.wavOriginTick, snapTicks: snap });
  if (!isDeepStrictEqual(accepted, expected)) throw new Error("The reviewed alignment differs from the current score or analysis.");
  const candidates = expected.noteCandidates;
  if (!candidates.length || candidates.some((note) => note.gridPreview.status !== "mapped")) {
    throw new Error("Staging requires at least one candidate and a positive grid duration for every candidate.");
  }
  const notes = candidates.map((note, index) => ({
    id: `audio-note.${expected.analysisSha256.slice(0, 16)}.${index + 1}`,
    startTick: note.gridPreview.startTick,
    endTickExclusive: note.gridPreview.endTickExclusive,
    pitch: note.midiPitch,
  }));
  const output = await stageCoreNotePlacements(core, notes, {
    trackId: track, clipId: clip, expectedSha256: expected.scoreSha256, maxInputBytes: maxBytes, maxChecks,
  });
  return output.copyBytes();
}

async function readBounded(path) {
  const file = await open(path, "r");
  try {
    const buffer = Buffer.alloc(maxBytes + 1);
    let used = 0;
    while (used < buffer.length) {
      const { bytesRead } = await file.read(buffer, used, buffer.length - used, used);
      if (bytesRead === 0) break;
      used += bytesRead;
    }
    return buffer.subarray(0, used);
  } finally {
    await file.close();
  }
}

async function main() {
  const { positionals, values } = parseArgs({ allowPositionals: true, options: {
    "wav-origin-tick": { type: "string" }, "snap-ticks": { type: "string" },
    review: { type: "string" }, track: { type: "string" }, clip: { type: "string" },
    "stage-output": { type: "string" },
  } });
  if (positionals.length !== 2) throw new Error("Expected a Core score and a WAV analysis JSON.");
  const [core, analysis] = await Promise.all(positionals.map(readBounded));
  const origin = values["wav-origin-tick"];
  const snap = values["snap-ticks"];
  const { review, track, clip, "stage-output": output } = values;
  const staging = [review, track, clip, output];
  if (staging.some((value) => value !== undefined)) {
    if (!staging.every(Boolean) || origin !== undefined || snap !== undefined) {
      throw new Error("Staging requires --review, --track, --clip and --stage-output. Use the reviewed origin and grid.");
    }
    const candidate = await stageAudioNoteAlignment(core, analysis, await readBounded(review), { track, clip });
    await writeFile(output, candidate, { flag: "wx" });
  } else {
    const argument = (value) => typeof value === "string" && /^[-+]?\d+$/.test(value) ? Number(value) : NaN;
    console.log(JSON.stringify(previewAudioNoteAlignment(core, analysis, {
      wavOriginTick: argument(origin), snapTicks: snap === undefined ? undefined : argument(snap),
    })));
  }
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href === import.meta.url) {
  try {
    await main();
  } catch (error) {
    console.error(`note alignment: ${error.message}`);
    process.exitCode = 2;
  }
}
