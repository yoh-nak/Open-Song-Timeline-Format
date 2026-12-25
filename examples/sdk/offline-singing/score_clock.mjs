// Shared offline host clock, independent of package decoding.
import assert from "node:assert/strict";

function gcd(a,b) {
  while (b) [a,b] = [b,a%b];
  return a;
}

// Accumulate the absolute frame position in a common integer subdivision.
// Round once at each queried tick, with half frames going to the even frame.
export function scoreClock(score, profile) {
  return frameClock(score, 48000, profile);
}

// Other offline hosts may use a different frame grid. Transfer stays at 48 kHz.
export function frameClock(score, rate, profile) {
  assert.ok(Number.isSafeInteger(rate) && rate > 0);
  const tempos = score.timeline.tempoChanges;
  assert.ok(Number.isInteger(score.ppq) && score.ppq>=1 && score.ppq<=960000);
  if (profile === "singing-transfer/1") {
    assert.equal(score.ppq,960);
    assert.deepEqual(tempos,[{at:0,bpm:120},{at:1440,bpm:60}]);
  }
  assert.ok(tempos.length>0 && tempos.length<=256);
  const segments = [];
  let denominator = 1n;
  for (const item of tempos) {
    const {at,bpm} = item, prior = segments.at(-1);
    assert.deepEqual(item,{at,bpm});
    assert.ok(Number.isSafeInteger(at) && (prior ? at>prior.at : at===0));
    assert.ok(typeof bpm==="number" && bpm>=1 && bpm<=1000);
    // In this BPM range Number.toString uses ordinary decimal notation.
    const [whole,decimal=""] = String(bpm).split(".");
    const numerator = BigInt(rate)*60n*10n**BigInt(decimal.length);
    const divisor = BigInt(score.ppq)*BigInt(whole+decimal);
    const factor = gcd(numerator,divisor);
    const d = divisor/factor;
    denominator = denominator/gcd(denominator,d)*d;
    segments.push({at,n:numerator/factor,d});
  }
  let previous;
  for (const s of segments) {
    s.step = s.n*(denominator/s.d);
    s.base = previous ? previous.base+BigInt(s.at-previous.at)*previous.step : 0n;
    previous = s;
  }
  return tick => {
    assert.ok(Number.isSafeInteger(tick) && tick>=0);
    const s = segments.findLast(segment => segment.at<=tick);
    const units = s.base+BigInt(tick-s.at)*s.step;
    const lower = units/denominator, twice = 2n*(units%denominator);
    const up = twice>denominator || (twice===denominator && lower%2n===1n);
    const frame = Number(up ? lower+1n : lower);
    assert.ok(Number.isSafeInteger(frame));
    return frame;
  };
}
