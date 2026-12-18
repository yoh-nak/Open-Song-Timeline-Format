// Independent process. Only IPA a is in this probe's inventory.
import { readFileSync } from "node:fs";
const r = JSON.parse(readFileSync(0, "utf8"));
if (r.protocol !== "offline-singing/0.1") throw Error("protocol");
const { pcm, protocol, requestId } = r;
const samples = Buffer.alloc(2 * pcm.frameCount);
const diagnostics = [];
for (const e of r.phonemes) {
  if (e.alphabet !== "ipa" || e.symbol !== "a") {
    diagnostics.push({ code: "unsupported-phoneme", eventId: e.id, action: "silence",
      alphabet: e.alphabet, symbol: e.symbol });
    continue;
  }
  const note = r.notes.find(n => n.id === e.resolvedNoteId);
  const curve = r.pitchCurves.find(c => c.targetNoteId === note.id);
  let phase = 0, index = 0;
  for (let f = e.startFrame; f < e.endFrame; ++f) {
    let cents = 0;
    if (curve && f >= note.startFrame && f < note.endFrame) {
      const points = curve.points;
      while (points[index + 1]?.frame <= f) ++index;
      const a = points[index], b = points[index + 1];
      cents = a.value;
      if (b && f > a.frame && curve.interpolation === "linear")
        cents += (b.value - a.value) * (f - a.frame) / (b.frame - a.frame);
    }
    phase += 2 * Math.PI * 440 * 2 ** ((note.midi - 69 + cents / 100) / 12) / pcm.rateHz;
    const v = 8000 * Math.sin(phase) + 2000 * Math.sin(2 * phase);
    samples.writeInt16LE(Math.round(v), 2 * (f - pcm.startFrame));
  }
}
console.log(JSON.stringify({ protocol, requestId, pcm, voiceId: r.voice.id,
  supportedIPA: ["a"], diagnostics, audio: samples.toString("base64") }));
