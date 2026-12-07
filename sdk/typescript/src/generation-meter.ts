import { SdkError } from "./errors.js";

function tick(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= 0;
}

export function generationBars(values: unknown[], ppq: number, start: number, barCount: 1 | 4): {
  meter: "3/4" | "4/4" | "6/8"; ticksPerBar: number; endTick: number;
} {
  const spans: { at: number; width: number; numerator: number; denominator: number }[] = [];
  let selected = 0;
  for (const value of values) {
    if (!value || typeof value !== "object" || Array.isArray(value)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid meter declaration.");
    }
    const { at, numerator, denominator } = value as Record<string, unknown>;
    if (!tick(at) || !tick(numerator) || numerator < 1 || numerator > 64 || !tick(denominator) ||
        ![1, 2, 4, 8, 16, 32, 64].includes(denominator)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid meter declaration.");
    }
    const previous = spans.at(-1);
    const width = 4 * ppq * numerator / denominator;
    if ((previous ? at <= previous.at : at !== 0) ||
        (at <= start && (!Number.isInteger(width) || (previous && (at - previous.at) % previous.width !== 0)))) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Generation needs increasing meter changes on whole-bar boundaries.");
    }
    if (at <= start) selected = spans.length;
    spans.push({ at, width, numerator, denominator });
  }
  const span = spans[selected];
  const meter = span?.denominator === 4 && span.numerator === 3 ? "3/4"
    : span?.denominator === 4 && span.numerator === 4 ? "4/4"
    : span?.denominator === 8 && span.numerator === 6 ? "6/8" : undefined;
  if (!span || !meter) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Generation requires 3/4, 4/4 or 6/8 in the selection.");
  const endTick = start + barCount * span.width;
  if (!tick(endTick) || (start - span.at) % span.width !== 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", `Expected ${barCount === 4 ? "four complete bars" : "one complete bar"} within the Score timeline.`);
  }
  if (spans[selected + 1] && spans[selected + 1]!.at < endTick) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The selected bars must stay in one meter span.");
  }
  return { meter, ticksPerBar: span.width, endTick };
}
