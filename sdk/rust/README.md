# Rust SDK development preview

This dependency-free crate provides the original-byte storage needed by readers and editors. It captures a private copy within a caller-supplied byte limit and supports bounded half-open range copies. Counts use the same nonnegative safe-integer bound and error precedence as the TypeScript and Python SDKs.

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

`inspect_ostfp_prefix(&bytes, max_byte_length)` captures the original bytes and identifies the stored `mimetype` member and following `manifest.json` local header. It checks the leading media type and reports malformed or unsupported headers.

`inspect_ostfp_stored_zip` also validates the central directory, local headers, CRCs and signed or unsigned data descriptors in single-disk, uncompressed ZIP32 with ordinary ASCII file names. Use `inspect_ostfp_zip32` with a host raw-Deflate callback to read compressed members. Use `inspect_ostfp_zip` for the supported single-disk ZIP64 layout, including 64-bit data descriptors. The callback receives a fixed-size output slice and must report success only when it consumes all input and fills that slice. These APIs retain the archive and expose bounded, immutable member slices.

`verify_ostfp_manifest_members` accepts a strict JSON decoder and SHA-256 callback. Pass the SDK's `decode_ostfp_manifest_json` and `sha256` for the bundled implementations. The decoder rejects duplicate keys, invalid UTF-8 and trailing data, caps nesting at 64, and accepts plain nonnegative integer tokens for declared byte lengths. The verifier checks the 5.4 or 6.0 candidate version pair, local declarations, lengths and hashes, then returns the exact Score bytes. Musical reference resolution and full format validation remain open. [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)

Use `inspect_ostfp_manifest_bindings` for verified local asset lookup by ID or by the exact tuple of document path, resource kind and resource ID. Call `declared_resource` to also check the referenced declaration inside Score, Production Session, Portable DSP, Musical Expression, or the 5.4 Generation and Reproducibility profiles before returning asset bytes. The 5.4 Reproducibility dependency graph is checked for missing IDs, duplicate edges and cycles. This lookup verifies one bound asset. Full document semantics remain open.

For candidate OSTFP 2.0.0, the binding reader checks companion role uniqueness, family/version pairs and binding ownership. Call `verify_candidate_companion_score_pins` to check Score pins and any Production Session pins in candidate Production Session, Expression and Portable DSP. For Prepared Distributed Session it checks the Score identity, finite Visit order and source ranges, cumulative performance tick bounds, and optional participant roster and assigned Score tracks. Call `verify_candidate_package_evidence` to check the candidate evidence subject against the Manifest with evidence descriptors omitted. Decimal values are compared without binary rounding. For nonzero values whose normalized exponent exceeds the signed 64-bit range, matching requires identical number tokens. Call `verify_all_resource_declarations` to check every explicit Manifest binding against its owning document. Call `reproducibility_resources` for the root and its transitive embedded 5.4 dependencies in depth-first declaration order. Each resource ID appears once. Missing or mismatched dependency bindings fail the lookup.

To exercise the shared fixtures, set `OSTF_TEST_STORED_ZIP` to the stored candidate OSTFP path, `OSTF_TEST_DESCRIPTOR_DIR` to the directory prepared by `sdk/cpp/tests/ostfp_score_binding_fixtures.mjs`, and `OSTF_TEST_BASELINE_EXAMPLES` to the extracted 5.4 examples directory. The Deflate test uses Node as its host backend. Run `cargo test --manifest-path sdk/rust/Cargo.toml -- --ignored`. Windows checks used Rust 1.85.1 and the MSVC linker.

After building the TypeScript SDK, run `node sdk/rust/tests/candidate_interop_fixture.mjs output.ostfp` from the repository root. Set `OSTF_TEST_SDK_CANDIDATE` to that path and run the ignored `reads_typescript_prepared_session_and_evidence` Rust test.
