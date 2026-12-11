import { MusicXmlTempoError, positiveDecimal, type MusicXmlElement } from "./musicxml-tempo.js";
import { readMusicXml } from "./musicxml-xml.js";

const maxVisits = 4096;
const timedElements = new Set(["note", "backup", "forward"]);
const jumps = ["dacapo", "dalsegno", "segno", "coda", "tocoda", "fine", "forward-repeat"];

type Range = { start: number; duration: number };
type Repeat = { measure: number; direction: "forward" | "backward"; times?: string };
type Ending = { measure: number; pass: 1 | 2; kind: "start" | "stop" | "discontinue" };
type RepeatFormattingDiagnostic = {
  code: "repeat-formatting-not-imported" | "ending-formatting-not-imported";
  severity: "info";
  sourceLocation: { partId: string; measure: string; measureChild: number; barlineChild: number; element: string };
};

function require(condition: unknown, message: string, code = "navigation-outside-scope"): asserts condition {
  if (!condition) throw new MusicXmlTempoError(code, message);
}

function partNavigation(part: MusicXmlElement, observed: Set<MusicXmlElement>, diagnostics: RepeatFormattingDiagnostic[]) {
  const measures = part.children.filter(node => node.name === "measure");
  const labels = measures.map(measure => measure.attributes.number!);
  require(labels.length && labels.every(Boolean) && new Set(labels).size === labels.length,
    "Each part needs nonempty, unique measure numbers.");
  const repeats: Repeat[] = [];
  const endings: Ending[] = [];
  for (const [index, measure] of measures.entries()) {
    const first = measure.children.findIndex(node => timedElements.has(node.name));
    let last = first;
    for (const [position, node] of measure.children.entries()) {
      if (timedElements.has(node.name)) last = position;
    }
    for (const [position, barline] of measure.children.entries()) {
      if (barline.name !== "barline") continue;
      const location = barline.attributes.location ?? "right";
      for (const [markerIndex, marker] of barline.children.entries()) {
        const kind = marker.name;
        if (kind !== "repeat" && kind !== "ending") continue;
        observed.add(marker);
        require(first < 0 || (location === "left" && position < first) || (location === "right" && position > last),
          "A repeat or ending must occur at a measure boundary.");
        let omitted;
        if (kind === "repeat") {
          const { direction, times, winged = "none" } = marker.attributes;
          require(!Object.hasOwn(marker.attributes, "after-jump") &&
              ((direction === "forward" && location === "left" && times === undefined) ||
               (direction === "backward" && location === "right")),
          "Use a forward repeat at the left boundary and a backward repeat at the right boundary.");
          repeats.push({ measure: index, direction, ...(times !== undefined && { times }) });
          omitted = winged !== "none";
        } else {
          const { number, type } = marker.attributes;
          require((number === "1" || number === "2") &&
              ((type === "start" && location === "left") ||
               ((type === "stop" || type === "discontinue") && location === "right")),
          "Use single-number first and second endings with start and end barlines.");
          endings.push({ measure: index, pass: number === "1" ? 1 : 2, kind: type });
          omitted = Boolean(marker.text.trim()) || Object.entries(marker.attributes).some(([name, value]) =>
            name !== "number" && name !== "type" && !(name === "print-object" && value === "yes"));
        }
        if (omitted) diagnostics.push({
          code: `${kind}-formatting-not-imported`, severity: "info",
          sourceLocation: {
            partId: part.attributes.id!, measure: labels[index]!, measureChild: position + 1,
            barlineChild: markerIndex + 1, element: kind,
          },
        });
      }
    }
  }
  return { measures, labels, repeats, endings };
}

function expandOrder(labels: string[], repeats: Repeat[], endings: Ending[]) {
  require(labels.length <= maxVisits, "The written score exceeds the measure Visit limit.", "navigation-limit");
  if (!repeats.length && !endings.length) return { order: labels, repeat: null };
  require(repeats.length === 2 && repeats[0]?.direction === "forward" && repeats[1]?.direction === "backward",
    "Use one explicitly opened and closed repeat without nested repeats.");
  const first = repeats[0].measure;
  const { measure: last, times } = repeats[1];
  require(first <= last, "The backward repeat must follow its opening.");
  const boundaries = { startMeasure: labels[first]!, backwardMeasure: labels[last]! };
  if (!endings.length) {
    const token = times?.trim() ?? "2";
    require(/^\+?[0-9]{1,8}$/u.test(token), "Use a positive whole-number repeat count.");
    const count = Number(token);
    require(count >= 1 && count <= 16 && labels.length + (last - first + 1) * (count - 1) <= maxVisits,
      "The repeat exceeds the supported count or measure Visit limit.", "navigation-limit");
    const order = labels.slice(0, first);
    for (let pass = 0; pass < count; pass++) order.push(...labels.slice(first, last + 1));
    order.push(...labels.slice(last + 1));
    return { order, repeat: { ...boundaries, count, endings: [] } };
  }

  require(times === undefined, "A backward repeat in an ending cannot set times.");
  const [firstStart, firstEnd, secondStart, secondEnd] = endings;
  require(endings.length === 4 && firstStart?.pass === 1 && firstStart.kind === "start" &&
      firstEnd?.pass === 1 && firstEnd.kind !== "start" && secondStart?.pass === 2 && secondStart.kind === "start" &&
      secondEnd?.pass === 2 && secondEnd.kind !== "start", "Use one matched first ending followed by one matched second ending.");
  require(first < firstStart.measure && firstStart.measure <= firstEnd.measure && firstEnd.measure === last &&
      secondStart.measure === last + 1 && secondStart.measure <= secondEnd.measure,
  "The first ending must end at the repeat. The second ending must follow it immediately.");
  const common = labels.slice(first, firstStart.measure);
  require(labels.length + common.length <= maxVisits,
    "The repeat exceeds the measure Visit limit.", "navigation-limit");
  const endingRange = (start: Ending, end: Ending) => ({
    pass: start.pass, startMeasure: labels[start.measure]!, endMeasure: labels[end.measure]!, endType: end.kind,
  });
  return {
    order: [...labels.slice(0, last + 1), ...common, ...labels.slice(secondStart.measure)],
    repeat: { ...boundaries, count: 2, endings: [endingRange(firstStart, firstEnd), endingRange(secondStart, secondEnd)] },
  };
}

function measureValue(elements: readonly MusicXmlElement[], field: string, location: string): bigint {
  const element = elements[0];
  require(elements.length === 1 && !element?.children.length,
    `${location}: expected one positive decimal ${field}.`, "invalid-measure-clock");
  const value = positiveDecimal(element?.text, "invalid-measure-clock");
  // Express every permitted decimal in the same units to keep cursor arithmetic exact.
  return value.numerator * (10n ** 32n / value.denominator);
}

function measureTicks(measure: MusicXmlElement, divisions: bigint | undefined, ppq: number, location: string) {
  require((measure.attributes["non-controlling"] ?? "no") === "no",
    `${location}: independent barlines cannot share one Core range.`, "timing-outside-scope");
  let cursor = 0n;
  let end = 0n;
  let chordBase: bigint | undefined;
  let started = false;
  for (const element of measure.children) {
    if (element.name === "attributes") {
      const declared = element.children.filter(node => node.name === "divisions");
      if (declared.length) {
        const updated = measureValue(declared, "divisions", location);
        require(!started || updated === divisions, `${location}: divisions changed inside the measure.`, "timing-outside-scope");
        divisions = updated;
      }
    }
    if (!timedElements.has(element.name)) continue;
    const durations = element.children.filter(node => node.name === "duration");
    if (element.name === "note" && element.children.some(node => node.name === "grace")) {
      require(!durations.length, `${location}: grace notes cannot advance the written cursor.`, "invalid-measure-clock");
      chordBase = undefined;
      continue;
    }
    require(divisions, `${location}: durations need a divisions value.`, "invalid-measure-clock");
    started = true;
    const duration = measureValue(durations, "duration", location);
    if (element.name === "note" && element.children.some(node => node.name === "chord")) {
      require(chordBase !== undefined && duration <= chordBase,
        `${location}: chord tone needs a preceding note of sufficient duration.`, "invalid-measure-clock");
      continue;
    }
    chordBase = element.name === "note" ? duration : undefined;
    cursor += element.name === "backup" ? -duration : duration;
    require(cursor >= 0n, `${location}: backup crossed the start of the measure.`, "invalid-measure-clock");
    if (cursor > end) end = cursor;
  }
  require(divisions && end > 0n, `${location}: measure has no positive written duration.`, "invalid-measure-clock");
  const scaled = end * BigInt(ppq);
  require(scaled % divisions === 0n, `${location}: measure duration is fractional at PPQ ${ppq}.`, "timing-off-grid");
  const ticks = scaled / divisions;
  require(ticks <= BigInt(Number.MAX_SAFE_INTEGER), "The source exceeds the Core tick limit.", "timing-limit");
  return { duration: Number(ticks), divisions };
}

export function readMusicXmlRepeatTiming(source: Uint8Array, ppq: number) {
  require(Number.isInteger(ppq) && ppq >= 1 && ppq <= 960000, "Use an integer PPQ from 1 to 960000.", "invalid-ppq");
  const score = readMusicXml(source);
  require(score.name === "score-partwise" && score.attributes.version === "4.0",
    "Use an unnamespaced MusicXML 4.0 score-partwise document.", "unsupported-document");
  const pending = [score];
  const markers = new Set<MusicXmlElement>();
  while (pending.length) {
    const node = pending.pop()!;
    require(node.name !== "segno" && node.name !== "coda" &&
      (!["sound", "barline"].includes(node.name) || !jumps.some(key => Object.hasOwn(node.attributes, key))),
    "Da capo, dal segno, coda and implicit repeat jumps are outside this profile.");
    if (node.name === "repeat" || node.name === "ending") markers.add(node);
    for (const child of node.children) pending.push(child);
  }
  const parts = score.children.filter(node => node.name === "part");
  const ids = parts.map(part => part.attributes.id);
  require(ids.length && ids.every(Boolean) && new Set(ids).size === ids.length, "The score needs nonempty, unique part IDs.");
  const diagnostics: RepeatFormattingDiagnostic[] = [];
  const observed = new Set<MusicXmlElement>();
  const navigation = parts.map(part => partNavigation(part, observed, diagnostics));
  require(markers.size === observed.size, "Repeat and ending instructions must occur on measure barlines.");
  const first = navigation[0]!;
  const plan = expandOrder(first.labels, first.repeats, first.endings);
  const expected = JSON.stringify([first.labels, plan]);
  for (const [index, part] of navigation.entries()) {
    require(JSON.stringify([part.labels, expandOrder(part.labels, part.repeats, part.endings)]) === expected,
      `Measure numbers or navigation differ in part ${ids[index]}.`, "navigation-conflict");
  }
  const ranges = new Map<string, Range>();
  for (const [partIndex, part] of navigation.entries()) {
    let divisions: bigint | undefined;
    let start = 0;
    for (const [index, measure] of part.measures.entries()) {
      const label = part.labels[index]!;
      const location = `Part ${ids[partIndex]}, measure ${label}`;
      const measured = measureTicks(measure, divisions, ppq, location);
      divisions = measured.divisions;
      if (partIndex === 0) ranges.set(label, { start, duration: measured.duration });
      else {
        const authored = ranges.get(label)!;
        require(authored.start === start && authored.duration === measured.duration,
          `${location}: measure range differs from the first part.`, "timing-conflict");
      }
      start += measured.duration;
      require(Number.isSafeInteger(start), "The source exceeds the Core tick limit.", "timing-limit");
    }
  }
  const performanceDurationTicks = plan.order.reduce((total, label) => total + ranges.get(label)!.duration, 0);
  require(Number.isSafeInteger(performanceDurationTicks), "The expanded playback exceeds the Core tick limit.", "timing-limit");
  return { labels: first.labels, order: plan.order, ranges, performanceDurationTicks, diagnostics };
}
