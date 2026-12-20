// SPDX-License-Identifier: MIT
/** One pair [offset, duration] per group in Source Ticks from the bar start. */
export function groupSpans(ppq, numerator, denominator, groups) {
  if (![ppq, numerator, denominator].every(Number.isSafeInteger) || ppq < 1 || ppq > 0x1fffffff ||
      !(numerator === 5 && denominator === 4 || numerator === 7 && denominator === 8) ||
      4 * ppq % denominator !== 0) {
    throw new RangeError("Expected 5/4 or 7/8 with integral ticks per unit");
  }
  if (!Array.isArray(groups) || ![2, 3].includes(groups.length) ||
      [...groups].some(n => n !== 2 && n !== 3) || groups.reduce((a,b) => a+b, 0) !== numerator) {
    throw new RangeError("Groups of two or three must fill the bar exactly");
  }
  const unit = 4 * ppq / denominator;
  let offset = 0;
  return groups.map(n => {
    const pair = [offset, n * unit];
    offset += pair[1];
    return pair;
  });
}
