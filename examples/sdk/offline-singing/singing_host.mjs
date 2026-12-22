// Host-side example. Only the application chooses callbacks and executable paths.
import { spawn, execFile } from "node:child_process";
import { createInterface } from "node:readline";
import { fileURLToPath } from "node:url";
import { existsSync } from "node:fs";
import { createHash } from "node:crypto";

const protocol = "singing-host/1";
const worker = fileURLToPath(new URL("./singing_bridge.py", import.meta.url));

const sources = fileURLToPath(new URL("../../../sdk/python/src/", import.meta.url));

export function processEngine(executable, args) {
  return (message, signal) => new Promise((resolve, reject) => {
    const child = execFile(executable, args, {
      env: {...process.env, PYTHONUTF8:"1"}, signal, timeout: 30000, windowsHide: true, maxBuffer: 64 * 1024 * 1024
    }, (error, stdout) => {
      if (error) return reject(error);
      try { resolve(JSON.parse(stdout)); } catch (err) { reject(err); }
    });
    child.stdin?.on("error", reject);
    child.stdin?.end(JSON.stringify(message));
  });
}

function unpack(item) {
  const p = item.pcm;
  if (p.rateHz !== 48000 || p.channels !== 1 || p.format !== "s16le" ||
      !Number.isSafeInteger(p.startFrame) || !Number.isSafeInteger(p.frameCount) ||
      p.frameCount < 0 || typeof item.audio !== "string") throw Error("invalid PCM");
  const audio = Buffer.from(item.audio, "base64");
  if (audio.length !== 2*p.frameCount || audio.toString("base64") !== item.audio)
    throw Error("PCM length or encoding mismatch");
  return { ...item, audio };
}

export function singingHost(python, routes) {
  const engines = new Map(routes);
  // The caller may edit or discard its buffers. Cache immutable wire strings only.
  const snapshots = new WeakMap();
  function exchange(score, plan, previous) {
    const data = Buffer.from(score);
    const sourceSha256 = createHash("sha256").update(data).digest("hex");
    const rendering = plan !== undefined;
    if (rendering && (!plan?.planId || plan.sourceSha256 !== sourceSha256))
      return Promise.reject(Error("stale-plan"));
    const planId = plan?.planId;
    return new Promise((resolve, reject) => {
      const child = spawn(python, ["-B", "-X", "utf8", worker], {
        env: existsSync(sources) ? {...process.env, PYTHONPATH:sources} : process.env,
        windowsHide: true, stdio: ["pipe", "pipe", "inherit"]
      });
      const controller = new AbortController();
      const lines = createInterface({input: child.stdout, crlfDelay: Infinity});
      const timer = setTimeout(() => fail(Error("host timeout")), 120000);
      let sequence = 0, busy = false, final;
      function fail(error) {
        clearTimeout(timer);
        controller.abort();
        child.kill();
        reject(error);
      }
      child.on("error", fail);
      child.stdin.on("error", fail);
      child.stdout.on("error", fail);
      child.on("close", code => {
        clearTimeout(timer);
        if (code !== 0 || !final) return fail(Error("incomplete host exchange"));
        resolve(final);
      });
      function send(fields) {
        const line = JSON.stringify({protocol,...fields})+"\n";
        if (Buffer.byteLength(line) > 64*1024*1024) throw Error("oversized host message");
        child.stdin.write(line);
      }
      lines.on("line", async line => {
        try {
          if (busy || final) throw Error("unexpected host message");
          const msg = JSON.parse(line);
          if (msg.protocol !== protocol) throw Error("wrong host protocol");
          if (msg.kind === "error") throw Object.assign(Error(msg.code), {report:msg});
          if (msg.kind === "call") {
            const {voiceId, message} = msg;
            if (msg.sequence !== ++sequence || message.protocol !== "offline-singing/0.2" ||
                !(message.operation === "capabilities" ||
                  (rendering && message.operation === "render" && message.voice.id === voiceId &&
                   message.sourceSha256 === sourceSha256)))
              throw Error("invalid engine call");
            const engine = engines.get(voiceId);
            if (typeof engine !== "function") throw Error("missing route: "+voiceId);
            busy = true;
            const reply = await engine(message,controller.signal);
            busy = false;
            if (!controller.signal.aborted) send({kind:"reply",sequence,voiceId,message:reply});
            return;
          }
          if (msg.sourceSha256 !== sourceSha256 || msg.kind !== (rendering ? "audio" : "plan"))
            throw Error("invalid host result");
          if (rendering) {
            if (msg.planId !== planId) throw Error("stale-plan");
            const snapshot = previous && msg.stems.map(({state,audio})=>{
              if (typeof state!=="string") throw Error("missing render state");
              return {state,audio};
            });
            final = {...unpack(msg), stems:msg.stems.map(({state,...stem})=>unpack(stem))};
            if (snapshot) snapshots.set(final,snapshot);
          } else final = msg;
          child.stdin.end();
        } catch (error) { fail(error); }
      });
      try { send({kind:previous ? "refresh" : rendering ? "render" : "inspect",previous,score:data.toString("base64"),planId}); }
      catch (error) { fail(error); }
    });
  }
  return {inspect:score => exchange(score), render:(score,plan) =>
    plan ? exchange(score,plan) : Promise.reject(Error("plan required")),
    refresh(score,plan,prior) {
      if (!plan) return Promise.reject(Error("plan required"));
      const previous = prior===undefined ? [] : snapshots.get(prior);
      if (!previous) return Promise.reject(Error("unknown render snapshot"));
      return exchange(score,plan,previous);
    }};
}

// Fill a host-owned mono block on the absolute timeline, including out-of-range silence.
export function readBlock(stem, startFrame, target) {
  if (!Number.isSafeInteger(startFrame) || !(target instanceof Float32Array) ||
      !Number.isSafeInteger(startFrame+target.length)) throw RangeError("invalid block");
  const {pcm, audio} = stem;
  if (pcm.format !== "s16le" || pcm.channels !== 1 || pcm.rateHz !== 48000 ||
      !Buffer.isBuffer(audio) || audio.length !== 2*pcm.frameCount) throw Error("invalid stem");
  const first = Math.max(startFrame,pcm.startFrame);
  const last = Math.min(startFrame+target.length,pcm.startFrame+pcm.frameCount);
  target.fill(0);
  for (let frame=first; frame<last; ++frame)
    target[frame-startFrame] = audio.readInt16LE(2*(frame-pcm.startFrame))/32768;
  return Math.max(0,last-first);
}
