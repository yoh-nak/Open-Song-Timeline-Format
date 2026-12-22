# Rust consumer for Package C ABI 1

Use one compiled Rust executable to inspect the same OSTFP with interchangeable Windows x64 Package C DLLs. The DLL boundary uses the C calling convention, fixed-width fields and caller-owned buffers. The program validates the ABI number and the required exports, checks the archive pin before opening any host-selected asset, then returns the reviewed-opening JSON report.

- **日本語**　Windows x64で同じRust実行ファイルから、対応するPackage C DLLを差し替えてOSTFPを事前確認できます。ABI番号と必要な公開関数を照合し、原本が変わっている場合は外部素材を開く前に拒否します。
- **Español**　El mismo ejecutable Rust usa DLL compatibles de Package C en Windows x64. Comprueba la versión y los símbolos requeridos, y verifica el archivo antes de abrir los recursos elegidos.
- **简体中文**　在 Windows x64 上，同一个 Rust 可执行文件可切换兼容的 Package C DLL。程序核对 ABI 版本和必需的导出函数，并在打开素材之前核对归档。

The required exports are `ostf_package_c_abi_version`, `ostf_package_check_archive_sha256_v1` and `ostf_package_preflight_reviewed_opening_v1`. Use a trusted Package C DLL with those exports, supported by the SDK 1.1.27 baseline. Earlier development builds that reported ABI 1 can lack an export and are refused. Rust crate ABI and the Package C ABI have separate compatibility scopes. See [SDK scope](../../../sdk/SCOPE.json) and [Package C report fields](../../../sdk/API_REFERENCE.md#package-c-detailed-report).

## Build and replay on Windows x64

From this directory, with Rust 1.85.1 for `x86_64-pc-windows-msvc` and a Visual Studio x64 developer shell:

```powershell
rustc --edition 2021 -D warnings main.rs -o package-c-rust.exe
cl /nologo /W4 /WX /LD wrong_abi.c /Fe:wrong_abi.dll
```

Use `portable-linear-required-preset.ostfp` and `external-preset.bin` from the [SDK 1.1.27 acceptance ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27). Supply DLLs from two separate Package C builds. See [how to build Package C](../../../sdk/cpp/README.md).

```powershell
python check.py .\package-c-rust.exe portable-linear-required-preset.ostfp external-preset.bin baseline\ostf_package_c.dll updated\ostf_package_c.dll --wrong-abi .\wrong_abi.dll
```

The test keeps the executable bytes fixed. Each DLL must block reading when the preset is missing, report the verified preset after it is supplied, and refuse a stale archive pin before trying to open an asset. The version-only test DLL must be refused before v1 symbol lookup.

To use the example independently:

```powershell
$archive = 'portable-linear-required-preset.ostfp'
$pin = (Get-FileHash -Algorithm SHA256 -LiteralPath $archive).Hash.ToLowerInvariant()
.\package-c-rust.exe baseline\ostf_package_c.dll $archive $pin required-preset external-preset.bin
```

In a host, use the hash from the reviewed archive to detect changes. An exit code of zero means the JSON report was delivered. Check each operation's status before taking action.
