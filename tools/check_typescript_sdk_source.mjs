import * as modules from "node:module";

const packageRoot = new URL("../sdk/typescript/", import.meta.url);
const sourceRoot = new URL("src/", packageRoot);
const distPrefix = new URL("dist/", packageRoot).href;

if (typeof modules.registerHooks !== "function" || process.features.typescript !== "transform") {
  throw new Error("Use Node.js 24 with --experimental-transform-types.");
}

// Keep normal package resolution for every import outside the SDK.
modules.registerHooks({
  resolve(specifier, context, nextResolve) {
    const parent = context.parentURL;
    if (parent?.startsWith(packageRoot.href) && specifier.startsWith(".") && specifier.endsWith(".js")) {
      const target = new URL(specifier, parent);
      if (target.href.startsWith(distPrefix)) {
        const source = new URL(target.href.slice(distPrefix.length).replace(/\.js$/u, ".ts"), sourceRoot);
        return nextResolve(source.href, context);
      }
      if (parent.startsWith(sourceRoot.href) && target.href.startsWith(sourceRoot.href)) {
        return nextResolve(target.href.replace(/\.js$/u, ".ts"), context);
      }
    }
    return nextResolve(specifier, context);
  },
});

if (process.argv[2] === "--converter") {
  process.argv.splice(2, 1);
  await import(new URL("bin/ostf-convert.mjs", packageRoot).href);
} else if (process.argv[2] === "--validator") {
  process.argv.splice(2, 1);
  await import(new URL("bin/ostf-validate.mjs", packageRoot).href);
} else {
  console.log(`OSTF SDK source tests on ${process.version}`);
  await import(new URL("tests/bytes.test.mjs", packageRoot).href);
  await import(new URL("tests/generation-exchange.test.mjs", packageRoot).href);
}
