// The parent gives this one-shot client a fresh capability over stdin.
import { readFileSync } from "node:fs";
const { port, route, token, body } = JSON.parse(readFileSync(0, "utf8"));
try {
  const response = await fetch("http://127.0.0.1:" + port + route, {
    method: body === null ? "GET" : "POST",
    headers: { Authorization: "Bearer " + token },
    body: body === null ? undefined : Buffer.from(body, "base64"),
    redirect: "error", signal: AbortSignal.timeout(5000),
  });
  console.log(JSON.stringify([response.status, response.ok ? await response.json() : null]));
} catch (error) {
  if (!["UND_ERR_SOCKET", "ECONNRESET"].includes(error.cause?.code)) throw error;
  console.log("[0,null]");
}
