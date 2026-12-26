<a id="rust-consumer-for-package-c-abi-1"></a>
# パッケージC ABI 1の錆の利用側

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/package-c-rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/package-c-rust/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/package-c-rust/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/package-c-rust/README.md)


コンパイル済みの Rust 実行可能 を使用して、同一の検査を行います。 OSTFP 交換可能なWindows x64のパッケージCを使って DLLs. ザ・オブ・ザ・ザ・ DLL 境界線は、C 呼び出し慣行を使用します。 fixed-width フィールドとフィールド caller-owned バッファ. プログラムは、プログラムが検証します。 ABI 番号と必要なエクスポートは、任意の開口部の前にアーカイブピンをチェックします host-selected アセットを返し、 reviewed-opening JSON レポート。

- **日本語**　Windows x64で同じRust実行ファイルから、対応するPackage C DLLを差し替えてOSTFPを事前確認できます。ABI番号と必要な公開関数を照合し、原本が変わっている場合は外部素材を開く前に拒否します。
- **Español**　El ミスモ ejecutable Rust usa DLL 互換パッケージ C en Windows x64. Comprueba la versión y los símbolos requeridos, y verifica el archivo antes de abrir los recursos elegidos.
- **简体中文**　在 Windows x64 上，同一个 Rust 可执行文件可切换兼容的 Package C DLL。程序核对 ABI 版本和必需的导出函数，并在打开素材之前核对归档。

必要な輸出はあります `ostf_package_c_abi_version`, `ostf_package_check_archive_sha256_v1` そして、 `ostf_package_preflight_reviewed_opening_v1`. SDK 1.1.27ベースラインでサポートされているこれらのエクスポートで信頼できるパッケージC DLLを使用してください。 ABI 1 がエクスポートを欠くことができ、拒否されたことを報告した初期開発ビルド。 ABIとパッケージC ABIは、互換の互換性範囲を持っています。 詳しくはこちら [SDK 範囲](../../../../../../sdk/SCOPE.json) そして、 [パッケージCレポートフィールド](../../../sdk/API_REFERENCE.md#package-c-detailed-report).

<a id="build-and-replay-on-windows-x64"></a>
## Windows x64でビルドして再生する

このディレクトリから、Rust 1.85.1 を使って `x86_64-pc-windows-msvc` Visual Studio x64 開発者シェル:

```powershell
rustc --edition 2021 -D warnings main.rs -o package-c-rust.exe
cl /nologo /W4 /WX /LD wrong_abi.c /Fe:wrong_abi.dll
```

用途 `portable-linear-required-preset.ostfp` そして、 `external-preset.bin` から まで [SDK 1.1.27 受付 ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27). ソリューション DLLs 2つの別々のパッケージCビルドから. 詳しくはこちら [パッケージ C を作成する方法](../../../sdk/cpp/README.md).

```powershell
python check.py .\package-c-rust.exe portable-linear-required-preset.ostfp external-preset.bin baseline\ostf_package_c.dll updated\ostf_package_c.dll --wrong-abi .\wrong_abi.dll
```

テストは実行可能バイトを固定します。 各 DLL は、プリセットが欠落したときに読みをブロックしなければなりません。 提供された後に検証済みのプリセットを報告し、アセットを開く前に、スタイル アーカイブ ピンを拒否します。 バージョンのみのテスト DLL は、v1 のシンボルルックアップの前に拒否する必要があります。

独自に例を使用するには:

```powershell
$archive = 'portable-linear-required-preset.ostfp'
$pin = (Get-FileHash -Algorithm SHA256 -LiteralPath $archive).Hash.ToLowerInvariant()
.\package-c-rust.exe baseline\ostf_package_c.dll $archive $pin required-preset external-preset.bin
```

ホストでは、レビューされたアーカイブからハッシュを使用して変更を検出します。 ゼロの終了コードは、JSON レポートが配信されたことを意味します。 アクションを実行する前に、各操作のステータスを確認してください。
