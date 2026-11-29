// Print the same rehearsal chart from the standalone Score or the selected package.
import { readFile } from "node:fs/promises";
import { openProject } from "ostf-sdk-development";

const [path] = process.argv.slice(2);
if (!path) throw new Error("Pass the path to the Daybreak .ostf or .ostfp");
const project = await openProject(await readFile(path), {
  maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 10,
});
const scoreBytes = ("score" in project ? project.score : project).original.copyBytes();
const score = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(scoreBytes));
for (const section of score.timeline.sections) {
  const end = section.start + section.duration;
  const chords = score.harmony.chords.filter(chord =>
    chord.start < end && chord.start + chord.duration > section.start);
  console.log(section.name, section.start, end, chords.map(chord => chord.label).join(" "));
}
