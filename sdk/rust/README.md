# Rust SDK development preview

This dependency-free crate provides the original-byte storage needed by readers and editors. It captures a private copy within a caller-supplied byte limit and supports bounded half-open range copies. Counts use the same nonnegative safe-integer bound and error precedence as the TypeScript and Python SDKs.

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

`inspect_ostfp_prefix(&bytes, max_byte_length)` captures the original bytes and identifies the stored `mimetype` member and following `manifest.json` local header. It checks the leading media type and reports malformed or unsupported headers. Central directory, CRC, Manifest contents, hashing and musical data remain open.

Four tests passed with Rust 1.85.1 and the Windows MSVC linker, using `rustc --edition 2021 --test sdk/rust/src/lib.rs`.
