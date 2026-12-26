<a id="rust-built-score-reader-shared-library"></a>
# Rust-buildのスコアリーダー共有ライブラリ

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/rust/score-c-abi/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/rust/score-c-abi/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/rust/score-c-abi/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/rust/score-c-abi/README.md)


安定したC ABI v1は、既存のRustリーダーから1つの操作を公開しています。 境界線の UTF-8 のタイトルを読みます, スタンドアロンコア 5.4.0 または 6.0.0 スコア. Rust クライアントは、ホストプラットフォームで一度コンパイルされ、そのプラットフォーム上でコンパイラの共有ライブラリをロードできます。 明示的なパスから信頼できるライブラリを使用します。

- **日本語**　Rust製DLLから単体Coreスコアの曲名を取得する参照実装です。呼ぶ側のRust実行ファイルを再ビルドせず、同じC ABIを持つ別ビルドのDLLへ差し替えられます。
- **Español**　エステ・エジェムプロ・リー・エル・ティチュロ・デ・ナ・パティチュラ・コア・メディアンテ・ナ DLL escrita en Rust(エスクリタエンラースト). エル・ミスモ・エジェカット可能なプエデ・カルガー・オトラ・コンピラシオン・ク・マンテンガ・ラ ABI デ・C.
- **简体中文**　此示例通过 Rust 编译的 DLL 读取独立 Core 乐曲标题。相同的可执行文件可加载保留相同 C ABI 的另一构建。

対象の [Cヘッダー](../../../../../../sdk/rust/score-c-abi/ostf_rust_score.h) ABI クエリとタイトルクエリの2つのエクスポートを定義します。 caller は入力と出力バッファを所有しています。 UTF-8バイトのカウントを最初にクエリし、同じスコアバイトと全タイトルのルームをリトライします。 カウントは、NULのターミネーターを除外します。 十分な容量では、機能は必須のサイズを報告し、出力を保存します。 他のエラーは、出力スロットを両方保存します。 タイトルクエリは、SDK の既存のバインドされたコア検査に適用されます。

[RustコンパイラABIと別々のパッケージC契約](../README.md#package-c-binary-boundary) · [Rust リファレンス](https://doc.rust-lang.org/reference/items/functions.html#extern-function-qualifier)

<a id="c-abi-compatibility"></a>
## C ABIの互換性

2つのパブリックエクスポートは、C 署名、ステータスコード、およびコールア所有のバッファルールを保持します。 互換性のない変更は、別々のバージョンのエントリーポイントが必要です。 同じオペレーティングシステムとアーキテクチャのために構築されたライブラリをロードします。 実装はソースから構築されます。

対象の [独立したC11の顧客](../../../../../../sdk/rust/score-c-abi/check_c.c) パブリックヘッダに対してコンパイルします。 Windows x64 / Linux x64 / macOS arm64で同じ冷凍プロデューサーと現在のRustビルドの両方を確認します。 UTF-8 のタイトル、必須バイト数、非接触の短いバッファと入力サイズの制限を検証します。 [結果は](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51249918900)

<a id="verify-across-rust-compiler-versions"></a>
## Rustコンパイラバージョンで検証する

ピン留めされたツールチェーンをインストールし、必要に応じて凍結したGitリビジョンを取得し、CIで使用している同じテストを実行します。 Windows では Visual Studio x64 開発者シェルを使用します。 Linux と macOS で Python コマンドを実行します。 `python3` 必要であれば。

```powershell
rustup toolchain install 1.85.1 1.86.0 --profile minimal
git fetch --no-tags --depth=1 origin 11bd67873dc2fbc58b01d54c3776bc4e1b19049c
python -B -X utf8 check_toolchains.py
```

test はクライアントと共有ライブラリの両方をコンパイラでビルドし、各クライアントが両方のライブラリに対して実行します。 固定クライアントとライブラリをコミットから再構築する `11bd67873` Rust 1.85.1を使う。 固定実行可能なリプレイは、現在のビルドとバイトが保持された定数で、現在の Rust 1.86.0 クライアントは、固定されたライブラリを読み込みます。 ランナーは Windows で DLLs を使用します。 `.so` Linux と Linux のライブラリ `.dylib` macOS のライブラリ。 ダイレクト `.rlib` 再利用は別々にチェックされ、生産が期待されます。 `E0514` 両方の方向で。 [GitHub Actions ワークフロー](../../../../../../.github/workflows/rust-score-c-abi.yml)

**日本語**　Rust 1.85.1と1.86.0でクライアントとDLLを作り、4通りを同じテストで確認します。Rustの `.rlib` を別のコンパイラー版から直接使用する場合は、両方向で `E0514` が返ります。

<a id="build-and-verify-with-one-compiler-on-windows"></a>
## Windows上で1つのコンパイラでビルドして検証

Visual Studio x64 開発者シェルで Rust 1.85.1 で、このディレクトリからこれらのコマンドを実行します。

```powershell
rustc --edition 2021 --crate-name ostf_sdk_development --crate-type rlib ../src/lib.rs -o libostf_sdk_development.rlib
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib lib.rs -o baseline.dll
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib -C opt-level=2 lib.rs -o update.dll
rustc --edition 2021 check.rs -o check.exe
[IO.File]::WriteAllBytes((Join-Path $PWD 'title.txt'), [Text.Encoding]::UTF8.GetBytes('A path into the chorus'))
.\check.exe ../../../examples/6.0/a-path-into-the-chorus.ostf title.txt baseline.dll update.dll
```

テストは、フルタイトル、短いバッファ、マルフォーム入力、バイトの制限と重複バッファを比較します。 両方のビルドは、異なる最適化レベルで同じコンパイラバージョンを使用します。 このシングルコンパイラチェックは、2つのツールチェーン行列を補完します。 対象のWindows x64の上の手動コマンド。 ザ・オブ・ザ・ザ・ [2 compiler CI ワークフロー](../../../../../../.github/workflows/rust-score-c-abi.yml) ホストプラットフォームを独立してカバーします。 Windows x64、Linux x64、macOS arm64 で渡された固定リビジョン再生。 [ホストされた結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51233668367)
