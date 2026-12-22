# Rust-built Score reader DLL

This Windows x64 reference exposes one operation from the existing Rust reader through a versioned C interface. It reads the UTF-8 title of a bounded, standalone Core 5.4.0 or 6.0.0 score. The Rust client is compiled once and can load either DLL build. Use a trusted library from an explicit path.

- **日本語**　Rust製DLLから単体Coreスコアの曲名を取得する参照実装です。呼ぶ側のRust実行ファイルを再ビルドせず、同じC ABIを持つ別ビルドのDLLへ差し替えられます。
- **Español**　Este ejemplo lee el título de una partitura Core mediante una DLL escrita en Rust. El mismo ejecutable puede cargar otra compilación que mantenga la ABI de C.
- **简体中文**　此示例通过 Rust 编译的 DLL 读取独立 Core 乐曲标题。相同的可执行文件可加载保留相同 C ABI 的另一构建。

The [C header](ostf_rust_score.h) defines two exports, the ABI query and the title query. The caller owns the input and output buffers. Query the UTF-8 byte count first, then retry with the same score bytes and room for the whole title. The count excludes a NUL terminator. On insufficient capacity, the function reports the required size and preserves the output. Other errors preserve both output slots. The title query applies the SDK’s existing bounded Core inspection.

[Rust compiler ABI and separate Package C contract](../README.md#package-c-binary-boundary) · [Rust Reference](https://doc.rust-lang.org/reference/items/functions.html#extern-function-qualifier)

## Build and verify

In a Visual Studio x64 developer shell with Rust 1.85.1, run these commands from this directory:

```powershell
rustc --edition 2021 --crate-name ostf_sdk_development --crate-type rlib ../src/lib.rs -o libostf_sdk_development.rlib
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib lib.rs -o baseline.dll
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib -C opt-level=2 lib.rs -o update.dll
rustc --edition 2021 check.rs -o check.exe
[IO.File]::WriteAllBytes((Join-Path $PWD 'title.txt'), [Text.Encoding]::UTF8.GetBytes('A path into the chorus'))
.\check.exe ../../../examples/6.0/a-path-into-the-chorus.ostf title.txt baseline.dll update.dll
```

The test compares the full title, a short buffer, malformed input, the byte limit and overlapping buffers. Both builds use the same compiler version with different optimization levels. The example validates the exchange boundary on Windows x64. The crate’s native ABI, another OS and a different compiler version have separate compatibility requirements.
