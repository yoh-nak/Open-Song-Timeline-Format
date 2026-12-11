import { spawn } from "node:child_process";
import { once } from "node:events";
import { sdkModule } from "./reference-sdk.mjs";

const { parseJson } = await import(sdkModule("json.js"));

const frameLimit = 1024 * 1024;

export class DraftConnectionError extends Error {}

function withDeadline(operation, duration) {
  let timer;
  const timeout = new Promise((_, reject) => {
    timer = setTimeout(() => reject(new DraftConnectionError("framed connection timed out")), duration);
  });
  return Promise.race([operation, timeout]).finally(() => clearTimeout(timer));
}

// The fixture supplies an explicit, locally approved command.
export async function withFramedTool([executable, ...args], run) {
  const child = spawn(executable, args, { stdio: ["pipe", "pipe", "inherit"], windowsHide: true });
  const exit = once(child, "close").then(([code]) => ({ code }), error => ({ error }));
  child.stdin.on("error", () => {}); // exchange handles write failures through their callbacks.
  const stream = child.stdout[Symbol.asyncIterator]();
  let remaining = Buffer.alloc(0);

  async function take(length) {
    const parts = [];
    let needed = length;
    while (needed) {
      if (!remaining.length) {
        const chunk = await stream.next();
        if (chunk.done) throw new DraftConnectionError("incomplete frame");
        remaining = chunk.value;
      }
      const count = Math.min(needed, remaining.length);
      parts.push(remaining.subarray(0, count));
      remaining = remaining.subarray(count);
      needed -= count;
    }
    return Buffer.concat(parts, length);
  }

  async function sendAndReceive(body, requestId) {
    if (!body.length || body.length > frameLimit) throw new DraftConnectionError("invalid frame size");
    const header = Buffer.alloc(4);
    header.writeUInt32BE(body.length);
    await new Promise((resolve, reject) => {
      child.stdin.write(Buffer.concat([header, body]), error => {
        if (error) reject(new DraftConnectionError("Tool input closed before response", { cause: error }));
        else resolve();
      });
    });
    const length = (await take(4)).readUInt32BE(0);
    if (length === 0 || length > frameLimit) throw new DraftConnectionError("invalid response frame size");
    const response = parseJson(await take(length));
    if (!response || Array.isArray(response) || typeof response !== "object" || response.id !== requestId) {
      throw new DraftConnectionError("unexpected response ID");
    }
    return response;
  }

  let completion;
  let acknowledgedShutdown = false;
  async function closeConnection() {
    if (acknowledgedShutdown) {
      const response = await sendAndReceive(Buffer.from('{"id":"r3","method":"shutdown","params":{}}'), "r3");
      if (response.status !== "ok") throw new DraftConnectionError("shutdown rejected");
    }
    child.stdin.end();
    const outcome = await exit;
    if (outcome.error || outcome.code !== 0) {
      throw new DraftConnectionError("Tool did not exit cleanly", { cause: outcome.error });
    }
  }

  function finish() {
    completion ??= withDeadline(closeConnection(), 2000);
    return completion;
  }

  async function exchange(body, requestId, duration, { final = false } = {}) {
    const response = await withDeadline(sendAndReceive(body, requestId), duration);
    if (final) await finish();
    return response;
  }

  try {
    const result = await run(exchange, supported => { acknowledgedShutdown = supported; });
    await finish();
    return result;
  } finally {
    if (child.exitCode === null && child.signalCode === null) child.kill();
  }
}
