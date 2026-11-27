# OSTF SDK TypeScript development package

**0.1.0-dev.0 — authored bounded inspections and byte primitives, build/test not run.**

`src/index.ts` contains `ByteSequence`, complete-byte SHA-256 identity and local diagnostics. The public entry point also exports bounded Core and OSTFP prefix inspection. See [the SDK scope](../README.md) and [API reference](../API_REFERENCE.md).

The initial development target is Node.js 22+; the compiler is pinned to TypeScript 5.9.3. No dependencies were installed in producing the starter and no lockfile is fabricated. Generate and retain the actual `package-lock.json` on the first permitted dependency installation.

From this directory, future development commands are:

```sh
npm install
npm run typecheck
npm run build
npm test
```

`test` loads `dist/index.js` and therefore requires a completed build. It runs real authored test cases rather than a placeholder success command. The shared byte vectors remain at `../fixtures/byte-cases.json`; these repository tests are not an npm package consumer example.

From the repository root after a build:

```sh
node examples/sdk/byte_identity.mjs
```

The `dist` directory is build output and is not included in this unbuilt starter. `private: true` prevents npm publication in the initial manifest. The temporary package name does not imply registry reservation. Choose public naming and publication settings when an actual SDK release is requested.

The source uses Web Crypto. Environments without a usable `crypto.subtle` receive an explicit local error. Browser support has not been tested or advertised. Full audio sources need a separately implemented streaming/resolver layer; the initial implementation retains complete bounded byte arrays in memory.

License: MIT, with the complete text in `LICENSE`.
