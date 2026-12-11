import { readFile } from "node:fs/promises";
import { migrateCoreWithSuppliedResources } from "ostf-sdk-development/conversion";

const score = await readFile(new URL("daybreak-legacy.ostf", import.meta.url));
const take = await readFile(new URL("song/base.wav", import.meta.url));
const files = new Map([["daybreak.preview", take]]);
const { migration, resources } = await migrateCoreWithSuppliedResources(score, files, 65536, 400000, 400000);
const upgraded = JSON.parse(new TextDecoder().decode(migration.output.copyBytes()));
const [recording] = resources;
console.log(upgraded.version, recording.uri, recording.identity.byteLength, recording.identity.sha256);
