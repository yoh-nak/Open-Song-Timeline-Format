// Independent process. The default probe supports only IPA a.
import { readFileSync } from "node:fs";
import { isDeepStrictEqual } from "node:util";
const r = JSON.parse(readFileSync(0, "utf8"));
const mixed = process.argv[2] === "--mixed-ipa";
// Harmonic weights for a timing probe, not a language model.
const colors = new Map([["ɯ", .15], ["ɑ", .35], ["i", .08], ["y", .12], ["ɛ", .28]]);
const inventory = mixed ? ["s", ...colors.keys()] : ["a"];
const caps = { protocol: "offline-singing/0.2", operation: "capabilities", engineId: mixed ? "harmonic-mixed/1" : "harmonic/1",
  range: { mode: "independent-phonemes/1", tailHistoryFrames: 256 },
  endPitchModes: ["hold-last-frame/1"], supportedIPA: inventory, formats: [{ rateHz: 48000, channels: 1, format: "s16le" }],
  timing: { latencyFrames: 256, lookaheadFrames: 64, tailFrames: 960 } };
const negotiated = r.protocol === caps.protocol;
if (mixed && !negotiated) throw Error("mixed requires offline-singing/0.2");
if (negotiated && r.operation === "capabilities") {
  console.log(JSON.stringify(caps));
} else {
  if (negotiated ? r.operation !== "render" || !isDeepStrictEqual(r.capabilities, caps)
                 : r.protocol !== "offline-singing/0.1") throw Error("protocol or capability mismatch");
  render();
}

function render() {
  const { pcm, protocol, requestId } = r;
  if ("endPitch" in r && (!negotiated || !caps.endPitchModes.includes(r.endPitch)))
    throw Error("unsupported end pitch mode");
  const samples = Buffer.alloc(2 * pcm.frameCount);
  const diagnostics = [];
  for (const e of r.phonemes) {
    if (e.alphabet !== "ipa" || !inventory.includes(e.symbol)) {
      diagnostics.push({ code: "unsupported-phoneme", eventId: e.id, action: "silence",
        alphabet: e.alphabet, symbol: e.symbol });
      continue;
    }
    const note = r.notes.find(n => n.id === e.resolvedNoteId);
    const curve = r.pitchCurves.find(c => c.targetNoteId === note.id);
    const hold = r.endPitch === "hold-last-frame/1" && e.startFrame < note.endFrame && note.endFrame < e.endFrame;
    let phase = 0, index = 0, cents = 0;
    for (let f = e.startFrame; f < e.endFrame; ++f) {
      if (!hold) cents = 0;
      if (curve && f >= note.startFrame && f < note.endFrame) {
        const points = curve.points;
        while (points[index + 1]?.frame <= f) ++index;
        const a = points[index], b = points[index + 1];
        cents = a.value;
        if (b && f > a.frame && curve.interpolation === "linear")
          cents += (b.value - a.value) * (f - a.frame) / (b.frame - a.frame);
      }
      phase += 2 * Math.PI * 440 * 2 ** ((note.midi - 69 + cents / 100) / 12) / pcm.rateHz;
      const v = e.symbol === "s" ? 3000 * Math.sin(2 * Math.PI * 3500 * (f - e.startFrame + 1) / pcm.rateHz)
        : 8000 * (Math.sin(phase) + (colors.get(e.symbol) ?? .25) * Math.sin(2 * phase));
      samples.writeInt16LE(Math.round(v), 2 * (f - pcm.startFrame));
    }
  }
  const reply = { protocol, requestId, pcm, voiceId: r.voice.id, supportedIPA: inventory, diagnostics };
  if ("endPitch" in r) reply.endPitch = r.endPitch;
  let output = samples;
  if (negotiated) {
    const { latencyFrames, lookaheadFrames, tailFrames } = caps.timing;
    const n = pcm.frameCount;
    output = Buffer.alloc(2 * (latencyFrames + n + tailFrames));
    // Synthetic delay and a fading replay of the final sample window.
    // The preview limiter can inspect future body samples; it never shifts the clock.
    for (let i = 0; i < n; ++i) {
      let peak = 0;
      for (let j = i; j <= Math.min(n - 1, i + lookaheadFrames); ++j)
        peak = Math.max(peak, Math.abs(samples.readInt16LE(2 * j)));
      const gain = peak > 8000 ? 8000 / peak : 1;
      output.writeInt16LE(Math.round(samples.readInt16LE(2 * i) * gain), 2 * (latencyFrames + i));
    }
    const width = Math.min(n, 256);
    if (samples.readInt16LE(2 * (n - 1)) !== 0) {
      for (let i = 0; i < tailFrames; ++i) {
        const sample = output.readInt16LE(2 * (latencyFrames + n - width + i % width));
        output.writeInt16LE(Math.round(sample * (1 - (i + 1) / tailFrames)), 2 * (latencyFrames + n + i));
      }
    }
    Object.assign(reply, { timing: caps.timing, engineId: caps.engineId });
  }
  console.log(JSON.stringify({ ...reply, audio: output.toString("base64") }));
}
