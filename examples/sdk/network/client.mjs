// One request per connection. The parent supplies a short-lived grant over stdin.
import { readFileSync } from "node:fs";
import { request } from "node:https";

const input = JSON.parse(readFileSync(0, "utf8"));
const { port, route, token, body } = input;
const data = body === null ? undefined : Buffer.from(body, "base64");
const options = {
  method: body === null ? "GET" : "POST",
  headers: { Authorization: "Bearer " + token },
  signal: AbortSignal.timeout(5000),
};

async function secure({ ca, cert, key }) {
  if (data) options.headers["Content-Length"] = String(data.length);
  const response = await new Promise((resolve, reject) => {
    const req = request({
      ...options, host: "127.0.0.1", port, path: route, agent: false,
      ca: readFileSync(ca), cert: readFileSync(cert), key: readFileSync(key),
      minVersion: "TLSv1.3", rejectUnauthorized: true,
    }, resolve);
    req.on("error", reject);
    req.end(data);
  });
  const chunks = [];
  for await (const chunk of response) chunks.push(chunk);
  return [response.statusCode, response.statusCode === 200 ? JSON.parse(Buffer.concat(chunks)) : null];
}

try {
  if ("tls" in input) {
    console.log(JSON.stringify(await secure(input.tls)));
  } else {
    const response = await fetch("http://127.0.0.1:" + port + route, {
      ...options, body: data, redirect: "error",
    });
    console.log(JSON.stringify([response.status, response.ok ? await response.json() : null]));
  }
} catch (error) {
  if (!["UND_ERR_SOCKET", "ECONNRESET"].includes(error.cause?.code ?? error.code)) throw error;
  console.log("[0,null]");
}
