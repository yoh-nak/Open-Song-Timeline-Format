# Rust SDK development preview

This dependency-free crate provides the original-byte storage needed by readers and editors. It captures a private copy within a caller-supplied byte limit and supports bounded half-open range copies. Counts use the same nonnegative safe-integer bound and error precedence as the TypeScript and Python SDKs.

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

Hashing, OSTF parsing and OSTFP handling remain open. The Rust compiler was unavailable on the development host when these sources were added.
