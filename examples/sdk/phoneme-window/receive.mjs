// Independent offline example. Input is a prevalidated Core score and a local request list.
import { readFileSync } from "node:fs";

const read = path => JSON.parse(readFileSync(path, "utf8"));
const score = read(process.argv[2]);

function receive({unitId, language, alphabet, inventory, symbols}) {
  const reject = (code, extra = {}) => ({unitId, code, ...extra});
  if (typeof language !== "string" || !language.trim() ||
      !["ipa", "xsampa"].includes(alphabet) || !Array.isArray(inventory))
    return reject("unsupported-request");
  const units = score.lyrics.units.filter(u => u.id === unitId);
  if (units.length !== 1) return reject("unit-not-unique");
  const unit = units[0];
  const candidates = (unit.phonetics ?? []).filter(v =>
    v.alphabet === alphabet && v.namespace === undefined &&
    v.language?.toLowerCase() === language.toLowerCase() &&
    (symbols === undefined || JSON.stringify(v.symbols) === JSON.stringify(symbols)));
  if (!candidates.length) return reject("no-match");
  const preferred = candidates.filter(v => v.preferred === true);
  const choices = preferred.length ? preferred : candidates;
  if (choices.length !== 1) return reject("ambiguous-candidate");
  const variant = choices[0];
  const missing = variant.symbols.flatMap((symbol, index) =>
    inventory.includes(symbol) ? [] : [{index, symbol}]);
  if (missing.length) return reject("unsupported-symbols", {missing});

  // Existing timed events can differ by voice. Do not retime or substitute them.
  const timings = [];
  for (const track of score.tracks) for (const clip of track.clips) {
    for (const perf of clip.vocalPerformances ?? []) {
      const events = (perf.phonemeEvents ?? []).filter(e => e.unitId === unitId);
      if (events.length) timings.push({trackId:track.id, clipId:clip.id, voiceId:perf.voiceId, events});
    }
  }
  return {unitId, text:unit.text, pronunciation:unit.pronunciation, variant, timings,
          code:timings.length ? "review-timed-events" : "selected"};
}

console.log(JSON.stringify(read(process.argv[3]).map(receive)));
