export const musicXmlSourceLimit = 1024 * 1024;
export const musicXmlCoreLimit = 8 * 1024 * 1024;

/** XML element view supplied by the MusicXML parser adapter. */
export interface MusicXmlElement {
  readonly name: string;
  readonly attributes: Readonly<Record<string, string>>;
  readonly children: readonly MusicXmlElement[];
  readonly text: string;
}

/** A diagnostic from the bounded MusicXML opening tempo operation. */
export class MusicXmlTempoError extends Error {
  constructor(readonly code: string, message: string) {
    super(message);
    this.name = "MusicXmlTempoError";
  }
}

type Ratio = readonly [bigint, bigint];
const beatLengths = new Map<string, Ratio>([
  ["whole", [4n, 1n]], ["half", [2n, 1n]], ["quarter", [1n, 1n]],
  ["eighth", [1n, 2n]], ["16th", [1n, 4n]],
]);

function fail(code: string, message: string): never {
  throw new MusicXmlTempoError(code, message);
}

function tempoDirection(score: MusicXmlElement) {
  const tempos = new Set<MusicXmlElement>();
  const pending = [score];
  while (pending.length) {
    const element = pending.pop()!;
    if (element.name === "metronome" || (element.name === "sound" && Object.hasOwn(element.attributes, "tempo"))) {
      tempos.add(element);
    }
    for (const child of element.children) pending.push(child);
  }
  if (!tempos.size) fail("tempo-absent", "No metronome or sound tempo declaration was found.");

  const part = score.children.find(child => child.name === "part");
  const measure = part?.children.find(child => child.name === "measure");
  const sites = [];
  for (const [index, direction] of (measure?.children ?? []).entries()) {
    if (["note", "backup", "forward"].includes(direction.name)) break;
    if (direction.name !== "direction") continue;
    const marks = direction.children.filter(child => child.name === "direction-type")
      .flatMap(type => type.children.filter(child => child.name === "metronome"));
    const sounds = direction.children.filter(child => child.name === "sound" && tempos.has(child));
    if (marks.length || sounds.length) sites.push({ index, direction, marks, sounds });
  }
  if (sites.length > 1) fail("tempo-multiple", "The first measure contains competing initial tempo directions.");
  const site = sites[0];
  if (!site || site.marks.length + site.sounds.length !== tempos.size) {
    fail("tempo-outside-scope", "Every tempo must be in the same initial direction of the first part.");
  }
  const { index, direction, marks, sounds } = site;
  if (marks.length > 1 || sounds.length > 1) {
    fail("tempo-multiple", "The initial direction contains competing tempo declarations.");
  }
  const partId = part?.attributes.id;
  const measureNumber = measure?.attributes.number;
  if (!partId || !measureNumber) fail("invalid-location", "The tempo source needs a part ID and measure number.");
  const sound = sounds[0];
  if (direction.children.some(child => ["offset", "voice", "staff"].includes(child.name)) ||
      (sound && (sound.children.some(child => child.name === "offset") || Object.hasOwn(sound.attributes, "time-only")))) {
    fail("tempo-outside-scope", "Offset, voice, staff and per-pass tempos are outside this profile.");
  }
  return { location: { partId, measure: measureNumber, measureChild: index + 1 }, direction, mark: marks[0], sound };
}

export function positiveDecimal(raw: string | undefined, code: string) {
  const token = raw?.trim() ?? "";
  if (token.length > 32 || !/^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)$/u.test(token)) {
    fail(code, "Use a single decimal value of at most 32 characters.");
  }
  const [integral, fractional = ""] = token.split(".");
  const numerator = BigInt(integral + fractional);
  if (numerator <= 0n) fail(code, "Use a positive tempo.");
  return { token, numerator, denominator: 10n ** BigInt(fractional.length) };
}

function rationalText(numerator: bigint, denominator: bigint): string {
  let dividend = numerator;
  let divisor = denominator;
  while (divisor !== 0n) [dividend, divisor] = [divisor, dividend % divisor];
  const bottom = denominator / dividend;
  const top = numerator / dividend;
  return bottom === 1n ? String(top) : `${top}/${bottom}`;
}

function readMetronome(mark: MusicXmlElement) {
  const children = mark.children;
  const dots = children.length - 2;
  const beatType = children[0]?.text;
  const length = beatLengths.get(beatType ?? "");
  const perMinute = children[children.length - 1];
  if (!beatType || !length || children[0]?.name !== "beat-unit" || perMinute?.name !== "per-minute" ||
      dots < 0 || dots > 3 || children.slice(1, -1).some(child => child.name !== "beat-unit-dot") ||
      (mark.attributes["print-object"] ?? "yes") !== "yes") {
    fail("unsupported-metronome", "Use one visible numeric mark with a supported beat unit and up to three dots.");
  }
  const value = positiveDecimal(perMinute.text, "unsupported-metronome");
  const dotDenominator = 2n ** BigInt(dots);
  return {
    printedMark: { beatType, dots, perMinute: value.token },
    quarterBpm: rationalText(value.numerator * length[0] * (2n * dotDenominator - 1n),
      value.denominator * length[1] * dotDenominator),
  };
}

/** Extract the opening tempo from a well-formed, namespace-resolved XML tree. */
export function inspectMusicXmlInitialTempo(score: MusicXmlElement) {
  if (score.name !== "score-partwise" || score.attributes.version !== "4.0") {
    fail("unsupported-document", "Use an unnamespaced MusicXML 4.0 score-partwise document.");
  }
  const { location, direction, mark, sound } = tempoDirection(score);
  const metronome = mark ? readMetronome(mark) : null;
  const explicit = sound ? positiveDecimal(sound.attributes.tempo, "unsupported-sound-tempo") : null;
  const diagnostics = direction.children.flatMap((child, directionIndex) => {
    if (child.name === "sound" && (child.children.length ||
      Object.keys(child.attributes).some(name => child !== sound || name !== "tempo"))) {
      return [{
        code: "sound-content-not-imported",
        severity: "info",
        sourceLocation: { ...location, directionChild: directionIndex + 1, typeChild: 0, element: "sound" },
      }];
    }
    if (child.name !== "direction-type") return [];
    return child.children.flatMap((element, typeIndex) => {
      let code = "direction-element-not-imported";
      if (element === mark) {
        const unrepresented = Object.entries(element.attributes).some(([name, value]) =>
          !(name === "print-object" && value === "yes") && !(name === "parentheses" && value === "no")) ||
          element.children.some(item => Object.keys(item.attributes).length > 0 || item.children.length > 0);
        if (!unrepresented) return [];
        code = "metronome-content-not-imported";
      }
      return [{
        code,
        severity: "info",
        sourceLocation: { ...location, directionChild: directionIndex + 1, typeChild: typeIndex + 1, element: element.name },
      }];
    });
  });
  return {
    timing: {
      location, sourceTick: 0, printedMark: metronome?.printedMark ?? null,
      quarterBpmFromPrintedMark: metronome?.quarterBpm ?? null,
      soundQuarterBpm: explicit?.token ?? null,
      selectedQuarterBpm: explicit
        ? rationalText(explicit.numerator, explicit.denominator)
        : metronome!.quarterBpm,
      selectedFrom: explicit ? "sound" : "metronome",
    },
    diagnostics,
  };
}
