# Rust-built Score reader shared library

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/rust/score-c-abi/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/rust/score-c-abi/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/rust/score-c-abi/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/rust/score-c-abi/README.md)


The stable C ABI v1 exposes one operation from the existing Rust reader. It reads the UTF-8 title of a bounded, standalone Core 5.4.0 or 6.0.0 score. The Rust client is compiled once for its host platform and can load either compiler's shared library on that platform. Use a trusted library from an explicit path.

- **Japanese**　This example reads the title of a standalone Core score through a Rust DLL. Swap in a build with the same C ABI without rebuilding the Rust caller.
- **Español**　Este ejemplo lee el título de una partitura Core mediante una DLL escrita en Rust. El mismo ejecutable puede cargar otra compilación que mantenga la ABI de C.
- **简体中文**　The Rust DLL reads a standalone Core title. The same executable loads another build with the same C ABI.

The [C header](../../../../../../sdk/rust/score-c-abi/ostf_rust_score.h) defines two exports, the ABI query and the title query. The caller owns the input and output buffers. Query the UTF-8 byte count first, then retry with the same score bytes and room for the whole title. The count excludes a NUL terminator. On insufficient capacity, the function reports the required size and preserves the output. Other errors preserve both output slots. The title query applies the SDK’s existing bounded Core inspection.

[Rust compiler ABI and separate Package C contract](../README.md#package-c-binary-boundary) · [Rust Reference](https://doc.rust-lang.org/reference/items/functions.html#extern-function-qualifier)

## C ABI compatibility

The two public exports retain their C signatures, status codes and caller-owned buffer rules. An incompatible change requires a separately versioned entry point. Load a library built for the same operating system and architecture. The implementation is built from source.

The [independent C11 client](../../../../../../sdk/rust/score-c-abi/check_c.c) compiles against the public header. It checks the same frozen producer and both current Rust builds on Windows x64 / Linux x64 / macOS arm64. It verifies the UTF-8 title, required byte count, untouched short buffer and input-size limit. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51249918900)

## Verify across Rust compiler versions

Install the pinned toolchains, retrieve the frozen Git revision if needed, and run the same test used by CI. On Windows use a Visual Studio x64 developer shell. On Linux and macOS run the Python command with `python3` if needed.

```powershell
rustup toolchain install 1.85.1 1.86.0 --profile minimal
git fetch --no-tags --depth=1 origin 11bd67873dc2fbc58b01d54c3776bc4e1b19049c
python -B -X utf8 check_toolchains.py
```

The test builds both the client and the shared library with each compiler, then runs each client against both libraries. It also reconstructs the fixed client and library from commit `11bd67873` using Rust 1.85.1. The fixed executable replays both current builds with its bytes held constant, and the current Rust 1.86.0 client reads through the fixed library. The runner uses DLLs on Windows, `.so` libraries on Linux and `.dylib` libraries on macOS. Direct `.rlib` reuse is checked separately and is expected to produce `E0514` in both directions. [GitHub Actions workflow](../../../../../../.github/workflows/rust-score-c-abi.yml)

**Japanese**　Check the same test to make the client and DLL in Rust 1.85.1 and 1.86.0.Rust `.rlib` If you want to use a different compiler version, in both directions `E0514` return.

## Build and verify with one compiler on Windows

In a Visual Studio x64 developer shell with Rust 1.85.1, run these commands from this directory:

```powershell
rustc --edition 2021 --crate-name ostf_sdk_development --crate-type rlib ../src/lib.rs -o libostf_sdk_development.rlib
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib lib.rs -o baseline.dll
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib -C opt-level=2 lib.rs -o update.dll
rustc --edition 2021 check.rs -o check.exe
[IO.File]::WriteAllBytes((Join-Path $PWD 'title.txt'), [Text.Encoding]::UTF8.GetBytes('A path into the chorus'))
.\check.exe ../../../examples/6.0/a-path-into-the-chorus.ostf title.txt baseline.dll update.dll
```

The test compares the full title, a short buffer, malformed input, the byte limit and overlapping buffers. Both builds use the same compiler version with different optimization levels. This single-compiler check complements the two-toolchain matrix. The manual commands above target Windows x64. The [two-compiler CI workflow](../../../../../../.github/workflows/rust-score-c-abi.yml) covers the host platforms independently. The fixed-revision replay passed on Windows x64, Linux x64 and macOS arm64. [Hosted results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51233668367)
