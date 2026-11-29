# Rust SDK development preview

This dependency-free crate provides the original-byte storage needed by readers and editors. It captures a private copy within a caller-supplied byte limit and supports bounded half-open range copies. Counts use the same nonnegative safe-integer bound and error precedence as the TypeScript and Python SDKs.

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

`inspect_ostfp_prefix(&bytes, max_byte_length)` captures the original bytes and identifies the stored `mimetype` member and following `manifest.json` local header. It checks the leading media type and reports malformed or unsupported headers.

`inspect_ostfp_stored_zip` also validates the central directory, local headers, CRCs and signed or unsigned data descriptors in single-disk, uncompressed ZIP32 with ordinary ASCII file names. It retains the archive and exposes bounded, immutable member slices through `read_member`. The function takes archive size, member count and expanded size limits. Deflate, ZIP64, Manifest contents, hashing and musical data remain open.

Six unit tests and two shared-fixture tests passed with Rust 1.85.1 and the Windows MSVC linker, using `rustc --edition 2021 --test sdk/rust/src/lib.rs`. To exercise the shared fixtures, set `OSTF_TEST_STORED_ZIP` to the stored candidate OSTFP path and `OSTF_TEST_DESCRIPTOR_DIR` to the directory prepared by `sdk/cpp/tests/ostfp_score_binding_fixtures.mjs`. Run `cargo test --manifest-path sdk/rust/Cargo.toml -- --ignored`.
