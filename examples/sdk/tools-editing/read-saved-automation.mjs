import { readFile } from "node:fs/promises";
import { inspectEditionOstfp, readCoreSourceFramePositions } from "../../../sdk/typescript/dist/index.js";

const [path, vst3ParameterId, clapParameterId] = process.argv.slice(2);
const project = await inspectEditionOstfp(await readFile(path), {
  maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000,
});
const production = JSON.parse(new TextDecoder().decode(project.readMember("production.json").copyBytes()));
const score = project.readMember(project.scorePath).copyBytes();
const mapping = [["vst3", vst3ParameterId, 100], ["clap", clapParameterId, 200]];
const result = Object.fromEntries(mapping.map(([format, parameterId, fullScale]) => {
  const deviceId = `${format}-gain`;
  const lane = production.automation.find(({ target }) => target.kind === "device" &&
    target.deviceId === deviceId && target.parameterId === parameterId);
  if (!lane || lane.interpolation !== "step") throw new Error("Expected the saved device gain step lane");
  const ticks = lane.points.map(({ atTick }) => atTick);
  const positions = readCoreSourceFramePositions(score, ticks, 48_000, 1_000_000, 100);
  const points = positions.map(({ sourceTick, sampleFrame }) => {
    const sample = project.inspectProductionAutomation(sourceTick).find(({ laneId }) => laneId === lane.id);
    if (!sample || sample.source !== "point" || typeof sample.value !== "number") {
      throw new Error("Missing evaluated gain point");
    }
    return { frameOffset: sampleFrame, value: sample.value * fullScale };
  });
  if (points.some((point, index) => index > 0 && point.frameOffset <= points[index - 1].frameOffset)) {
    throw new Error("Saved gain points collide after sample-frame rounding");
  }
  if (points[0]?.frameOffset !== 0) throw new Error("Expected a frame-zero fixture baseline");
  return [format, {
    frames: positions.map(({ sourceTick, numerator, denominator, sampleFrame }) =>
      [sourceTick, numerator, denominator, sampleFrame]),
    input: { before: points[0].value, points: points.slice(1).filter(point => point.frameOffset < 4) },
  }];
}));
process.stdout.write(JSON.stringify(result));
