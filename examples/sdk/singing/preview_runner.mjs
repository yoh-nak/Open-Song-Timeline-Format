// One offline mix per runner. Only stop child processes started here.
import assert from "node:assert/strict";
import {spawn} from "node:child_process";
import {mkdtempSync, readFileSync, rmdirSync, unlinkSync, writeFileSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {createInterface} from "node:readline";
import {fileURLToPath} from "node:url";
import {bundledResources} from "./preview_resources.mjs";
import {createPreviewHost} from "./preview_host.mjs";

const cli = fileURLToPath(new URL("refresh.py", import.meta.url));

export function createPreviewRunner(python, {reuse = false} = {}) {
  assert.equal(typeof reuse, "boolean");
  const host = createPreviewHost({reuse});
  let active, waiting, scheduled = false;

  function schedule() {
    if (active || scheduled || !waiting) return;
    scheduled = true;
    setImmediate(() => {
      scheduled = false;
      if (!waiting) return;
      const job = waiting;
      waiting = undefined;
      active = job;
      run(job).finally(() => {
        job.notify(false);
        host.cancel(job.requestId);
        active = undefined;
        schedule();
      }).then(job.resolve, job.reject);
    });
  }

  function cancel(job) {
    if (job.cancelled || (job !== waiting && job !== active)) return false;
    job.cancelled = true;
    host.cancel(job.requestId);
    if (job === waiting) {
      waiting = undefined;
      job.bytes = undefined;
      job.notify(false);
      job.resolve({requestId:job.requestId, cancelled:true, launched:false,
                   code:null, signal:null, result:null});
    } else {
      const child = job.child;
      if (child && child.exitCode === null && child.signalCode === null) child.kill();
    }
    return true;
  }

  function start(bytes, singers, rate) {
    assert.ok(Buffer.isBuffer(bytes) && bytes.length > 0 && bytes.length <= 2**20);
    // Validate before superseding a good request. Capture mutable caller data.
    const resources = reuse ? bundledResources(singers) : undefined;
    const requestId = host.begin(bytes, singers, rate, resources);
    const job = {requestId, bytes:Buffer.from(bytes), singers:{...singers}, resources, cancelled:false};
    const firstVoice = new Promise(resolve => { job.notify = resolve; });
    const done = new Promise((resolve, reject) => { job.resolve = resolve; job.reject = reject; });
    if (waiting) cancel(waiting);
    if (active) cancel(active);
    waiting = job;
    schedule();
    return Object.freeze({requestId, firstVoice, cancel:() => cancel(job), done});
  }

  async function run(job) {
    const {requestId, singers} = job;
    if (reuse) assert.deepEqual(bundledResources(singers), job.resources, "renderer changed before dispatch");
    const cached = host.replay(requestId);
    if (cached) {
      job.bytes = undefined;
      return {requestId, cancelled:false, launched:false, code:null, signal:null,
              reusedFromRequestId:cached.sourceReport.requestId, result:cached};
    }
    const dir = mkdtempSync(join(tmpdir(), "ostf-preview-"));
    const input = join(dir, "input.ostf"), output = join(dir, "take");
    const wav = join(output, "000.wav"), json = join(output, "000.json");
    try {
      writeFileSync(input, job.bytes, {flag:"wx"});
      job.bytes = undefined;
      const args = ["-B", "-X", "utf8", cli, output, input, "--timed-ipa",
                    "--request-id", requestId, "--voice-progress", "--tracks", ...Object.keys(singers)];
      for (const [track, singer] of Object.entries(singers))
        args.push("--track-singer", track, singer);
      if (reuse) args.push("--bind-resources");
      const child = spawn(python, args, {windowsHide:true, stdio:["ignore","pipe","pipe"]});
      job.child = child;
      let failure, stderr = "";
      child.on("error", error => { failure = error; });
      const lines = createInterface({input:child.stdout});
      lines.on("line", line => {
        if (line === "voice-complete") job.notify(true);
      });
      child.stderr.setEncoding("utf8");
      child.stderr.on("data", data => { stderr = (stderr+data).slice(-4096); });
      const [code, signal] = await new Promise(resolve => {
        child.once("close", (code, signal) => resolve([code, signal]));
      });
      if (failure) throw failure;
      let result = null;
      if (!job.cancelled) {
        if (code !== 0) throw Error(stderr || `preview exited ${signal ?? code}`);
        const report = JSON.parse(readFileSync(json, "utf8"));
        assert.equal(report.requestId, requestId);
        if (reuse) assert.deepEqual(bundledResources(singers), job.resources, "renderer changed during render");
        result = host.accept(wav, report);
        assert.ok(result, "unexpected stale preview");
        result.sourceReport = report;
      }
      return {requestId, cancelled:job.cancelled, launched:true, code, signal, result};
    } finally {
      job.child = undefined;
      for (const path of [wav, json, input, output, dir]) {
        try {
          if (path === dir || path === output) rmdirSync(path);
          else unlinkSync(path);
        } catch (error) {
          if (error.code !== "ENOENT") throw error;
        }
      }
    }
  }
  return {start};
}
