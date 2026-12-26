<a id="rust-sdk-development-preview"></a>

<a id="rust-sdk"></a>
# Rust SDKのリリース

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/rust/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/rust/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/rust/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/rust/README.md)



<a id="ostfp-stable-reading"></a>

<a id="stable-ostfp-reading"></a>
## 安定したOSTFP読書

安定した源の契約カバーはOSTFP 1.4.0/Core 5.4.0およびOSTFP 2.0.0/Core 6.0.0読書にバインドしました。 ZIP32は、保存されたか、メンバーとASCIIのパスを保護することでカバーします。 プロジェクトの編集、メディアの再生、ZIP64および残りのインターフェイスは別の規模を持っています。

用途 `inspect_ostfp_stored_zip` またはホストの未加工 Deflate の膨脹器に渡して下さい `inspect_ostfp_zip32`. 正会員のバイトを借りるときにアーカイブの点検を生きたままにします。 スコアを検証する `verify_ostfp_manifest_members`, `decode_ostfp_manifest_json` そして、 `sha256`それから電話をかけて下さい `inspect_score_overview` 検証されたバイトで。

[互換性スコープ](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

Rust製の曲目管理ツール向けに、OSTFの楽譜から曲名とトラック名を取得できます。

<a id="package-c-binary-boundary"></a>

<a id="use-a-compatible-package-c-dll-from-a-rust-executable"></a>
## Rustの実行可能から互換性のあるパッケージC DLLを使用する

Rustのソース契約は、Rustアプリケーションを再コンパイルするカバーします。 Rust実行可能固定を維持しながら、互換性のあるOSTFPリーダーDLLを交換する必要があるWindows x64アプリケーションでは、バージョン付きパッケージC ABI 1. 独立した例は、レビューされたオープンレポートを要求する前にバージョンと必要なエクスポートをチェックします。 [利用側および再生を追跡して下さい](../../examples/sdk/package-c-rust/README.md)

安定したスコアC ABI v1は、スタンドアロンコアスコアからタイトル読み取りをカバーします。 コンパイルされたクライアントは、同じOSとアーキテクチャの互換性のあるRustビルド共有ライブラリをロードできます。 コンパイラバージョンのネイティブ Rust ライブラリを直接再利用することで、コンパイラに依存します。 [スコアC ABIの互換性と再生](score-c-abi/README.md) · [Compilerの診断E0514](https://doc.rust-lang.org/error_codes/E0514.html)

<a id="use-the-crate-from-a-separate-application"></a>
## 別のアプリからクレートを使う

リポジトリのルートからローカル貨物のアーカイブをビルドします。 貨物のアーカイブは、ローカルでの使用のためにあります。

```sh
cargo package --offline --locked --manifest-path sdk/rust/Cargo.toml
```

生成したクレートアーカイブをソース用のディレクトリーに展開し、アプリのCargo.tomlにそのディレクトリーを指すパス依存を追加します。クレートにはRustソース、ライセンス、オフライン試験用に2つのテンポとハッシュ付きの素材参照を含む小さなスコアが入っています。

独自のCargoプロジェクトで単体スコアを検証するには、crateに入っている `tests/functional_groups.rs` そして、 `tests/fixtures/functional-groups.ostf` をそのプロジェクト内の同じ相対パスにコピーします。 `cargo test --offline --test functional_groups` を実行すると、機能別APIのインポート、サンプルフレームの正確な値、素材の照合を確認できます。

```toml
[dependencies]
ostf-sdk-development = { path = "../ostf-rust-preview" }
```

アプリのエントリーポイントには [曲名・トラック名を読むサンプル](../../../../../sdk/rust/examples/song_summary.rs) を使います。cargo build --offlineでビルドし、Coreファイルを渡すと曲名とトラック名を読み取れます。このアプリでの読取にTypeScriptやPythonのSDKは不要です。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 選択区間の長さをオーディオのフレーム数で読む

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

Coreの原本バイト、開始tick（含む）、終了tick（含まない）、サンプルレート（1～768000 Hz）を渡します。RustプレビューはCore 5.4.0と6.0.0のJSONに書かれた十進テンポを直接読みます。既約分数の分子と分母は各64ビット符号なし整数に収まる必要があります。十進係数、10の累乗、中間の積は128ビット符号なし演算の範囲で扱います。検査対象はスコアの時計です。演奏プランで区間を反復する場合も元のスコア上の位置を使います。

正当な空区間は0/1になります。区間の逆転や不正なサンプルレートはSDK.INVALID_ARGUMENT、テンポ位置の順序違反や範囲外のテンポ（0以下または1000超）はSDK.INVALID_STRUCTURE、計算の上限超過はSDK.RESOURCE_LIMITです。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Rustエディターで選択区間の秒数を表示する

この例は4分音符あたり960 tickです。最初の1拍は62.5 BPMで0.96秒、次の1拍は125 BPMで0.48秒です。Rustプレビューで2拍を選択すると1.44秒と表示できます。この計算で使う位置は元のスコアのtickです。演奏プランで同じ小節を繰り返した場合、各回の再生位置は別に扱います。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

`elapsed_score_seconds(&score, start_tick, end_tick)`

読み込んだScoreOverviewと開始・終了tickを渡します。開始位置のテンポ変更は選択範囲に含まれ、終了位置の変更は次の範囲に適用されます。空の範囲は0秒です。長さがある範囲では開始位置に有効なテンポが必要です。開始と終了の逆転、テンポ列の不正、秒数が有限値に収まらない場合はエラーを返します。

![どちらも長さは960 tickです。62.5 BPMの最初の1拍は125 BPMの次の1拍の2倍の時間がかかります。](../../../../images/workflows/ja/selection-time.svg)

[selection_time.rs](../../../../../sdk/rust/examples/selection_time.rs) · [Core](../../../../../examples/sdk/decimal-clocks.candidate.ostf)

<a id="identify-a-recording-chosen-by-the-user"></a>
## 利用者が選んだ録音を照合する

ライブラリで見つからなくなった録音を選び直す例です。Daybreakの元テイクと別テイクはどちらも15秒です。スコア、素材ID、録音ファイルを指定すると、Rustプレビューが実バイトと保存済みのSHA-256を照合し、ホストが元テイクを特定できます。

![Daybreakの2つのテイク](../../../../images/workshop/ja/recording-identity.svg)

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example check_recording -- examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
```

録音にvariation.wavを指定すると、サンプルはSDK.STALE_ARTIFACTを返します。スコアにハッシュがない場合は、実測値と「No saved SHA-256」を表示します。URIはスコアに書かれた値をそのまま表示し、開くファイルはコマンドで指定した2つだけです。

[check_recording.rs](../../../../../sdk/rust/examples/check_recording.rs)

<a id="list-a-song-while-its-recording-is-offline"></a>
## 録音が手元にない曲を一覧に載せる

Rustプレビューは単体スコアから曲名とトラック名を読みます。Daybreakでは、録音が手元にない場合、同じ長さの別テイクがある場合、元の録音がある場合のいずれも同じ一覧を表示できました。楽曲ライブラリはその場で曲を一覧に載せられます。「録音を確認済み」と表示するには、選んだ録音とスコアの素材宣言を別途照合します。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/sdk/workshop/daybreak-with-audio.ostf
```

[Daybreak](../../../../OVERVIEW.ja.md#standalone-media) · [Rust](../../../../../sdk/rust/examples/song_summary.rs) · [SHA-256](../../../../../examples/sdk/workshop/check-recording.py)

[アプリの用途からSDKを選ぶ（C++・Rustの実行例付き）](../../../../OVERVIEW.ja.md#choose-sdk)

[図解APIリファレンス](../reference/rust/README.md)

このクレートは依存パッケージを追加せずに、読み取り・編集で必要となる原本バイト列を保持します。呼び出し側が指定したバイト上限内で専用のコピーを取り、半開区間を指定したコピーにも対応します。件数にはTypeScript版・Python版と同じ非負の安全整数の上限とエラーの優先順を適用します。

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

`inspect_ostfp_prefix(&bytes, max_byte_length)` オリジナルのバイトを記録し、保存されたものを特定します。 `mimetype` メンバーと次へ `manifest.json` 地元ヘッダー主なメディアタイプをチェックし、誤ったまたはサポートされていないヘッダーを報告します。

`inspect_ostfp_stored_zip` また、中央ディレクトリ、ローカルヘッダー、CRC、サインまたは未サインのデータ説明器を単一ディスクで確認し、通常のASCIIファイル名を含む未圧縮ZIP32。利用 `inspect_ostfp_zip32` ホストの原料デフライトの呼び出しで、圧縮されたメンバーを読み取る。利用 `inspect_ostfp_zip` サポートされた単一ディスク ZIP64 レイアウト、64 ビットデータ説明器を含む。Callback は固定サイズの出力スライスを受け取っており、すべての入力を消費し、そのスライスを満たすときにのみ成功を報告しなければなりません。これらのAPIは、アーカイブを保存し、制限され、変わらないメンバーのスライドを展示します。

`verify_ostfp_manifest_members` 厳格な JSON デコーダーと SHA-256 呼び戻しを受け入れる。SDKを通して `decode_ostfp_manifest_json` そして、 `sha256` 結合実施について。デコーダーは、ダブルキー、不適切なUTF-8およびトラリングデータを拒否し、64でスイッチをキャプチャし、明確な非ネガティブな全体のトークンを認め、宣言されたバイトの長さです。5.4 または 6.0 候補バージョンカップル、地元の声明、長さおよびハッシュをチェックし、その後正確なスコアバイトを返します。音楽リファレンス解像度と完全なフォーマット認証がオープンです。 [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)

用途 `validation::preflight_ostfp_external_assets` を使います。外部素材IDとバイト列の組のスライス、ZIPの検査結果、Manifest・メンバー・外部素材の合計バイト上限を渡します。結果には原本の識別情報、構造化された診断、欠落した任意素材のIDが入ります。ホストは文書内の紐付けや再生の前に素材の同一性を確認できます。

対象の `check_ostfp_external_assets` サンプルは非圧縮ZIPの試験素材を読み込み、共通の引き継ぎ試験に `--rust-reader`を付けて参加できます。Deflateを使用するアプリは既存のホストコールバックでZIPの検査結果を準備できます。 [共通の引き継ぎサンプル](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

用途 `inspect_ostfp_manifest_bindings` 確認された地元の資産をIDまたはドキュメントパス、リソースタイプおよびリソースIDの正確なトップルで検索する。電話 `declared_resource` また、スコア、生産セッション、ポータブル DSP、音楽表現、または 5.4 世代および再生性のプロファイル内の参照宣言を確認する前に、資産バイトを返します。5.4 再生性依存グラフは、欠けているID、複製の端、サイクルのためにチェックされます。この検索は、一つの結合資産を確認します。完全な文書セマンティックが開いている。

OSTFP 2.0.0 候補者では、強制読者は同伴の役割のユニークさ、家族/バージョンカップル、強制所有権をチェックします。電話 `verify_candidate_companion_score_pins` スコアピンと生産セッションピンは、候補生産セッション、表現およびポータブルDSPで確認できます。これらの仲間にとって、文書のプロファイルとバージョンはマニフェストと一致しなければならず、スコアピンは宣言しなければならない。 `6.0.0` スコア・ディーゲストに合う。生産依存性の消化は、完全な生産メンバーバイトに対してチェックされます。準備済み配布セッションでは、スコアのアイデンティティ、最終訪問順序とソースランジ、累積パフォーマンスティック制限、および選択的な参加者ロスター、および割り当てられたスコアのトラックをチェックします。利用 `candidate_prepared_route` パフォーマンスの順序で確認された訪問とスナップショットアンカーインデックスを取得するために。各訪問は、スコア ティックのソースポジション、パフォーマンスポジション、および期間を報告します。同じルートのための candidate_prepared_route_details を呼び、再生順序で Visit ごとにすべてのソース インターバルを追加します。電話 `verify_candidate_package_evidence` マニフェストに対する候補者の証拠を検証し、証拠の記述者が無視された。デシマル値はバイナリー回転なしで比較されます。ノンゼロ値の場合、標準化されたエクスポンサーが署名された64ビット範囲を超える場合、同一数のトークンを適合する必要があります。電話 `verify_all_resource_declarations` すべての明示的な宣言がその所有する文書に対して拘束されることを確認すること。電話 `reproducibility_resources` 根とその移行性のための深い最初の宣言順に 5.4 依存を組み込む。すべてのリソースIDが一度に表示されます。欠けているか、不適切な依存性の結びつきが検索アップを失敗させます。

共通フィクスチャーを使うには、環境変数 `OSTF_TEST_STORED_ZIP` に、5.4の `04-portable-dsp.ostfp` を草案経由で候補版に移行した無圧縮OSTFPを指定します。 `OSTF_TEST_DESCRIPTOR_DIR` には次のスクリプトで用意したディレクトリーを指定します。 `sdk/cpp/tests/ostfp_score_binding_fixtures.mjs`, `OSTF_TEST_BASELINE_EXAMPLES` には展開した5.4のサンプルディレクトリー、 `OSTF_TEST_SDK_CANDIDATE` には後述の準備済みセッションの試験ファイルを指定します。Deflateの試験ではNodeをホスト側の処理に使います。実行コマンドは `cargo test --offline --manifest-path sdk/rust/Cargo.toml -- --ignored`。native-candidateのCIジョブが試験入力を用意します。WindowsではRust 1.85.1とMSVCリンカーで検証しました。

TypeScript SDK を構築した後、実行 `node sdk/rust/tests/candidate_interop_fixture.mjs output.ostfp` リポジトリの根から。セット `OSTF_TEST_SDK_CANDIDATE` この道を歩み、無知な者たちを導く。 `reads_typescript_prepared_session_and_evidence` ラストテストすべての生成された同伴テストファイルを候補者の隣に保管します。ロスターなしのスナップショットは、明確なロスターを持つスナップショットと同じルートで解決しなければなりません。テストは、各アーカイブのメンバーの完全性を確認し、同伴の認証がステールエクスプレッションレビュー、不適切な生産依存性、ステールポータブルDSPプロフィールバージョンを拒否することを確認します。
`inspect_score_overview` タイトル、メロディー・トラックと主なリリック・ドキュメントの参照、PPQ、ペットとメーターイベント、セクション、オプションの期間とバー出身、トラック、クリップ名、有効な状態とスペース、およびピッチまたは解決されたサウンド・スロットID、速度と有効な状態から限定 5.4 または候補 6.0 スコアでノートプレビューを読む。利用 `score_overview` 確認されたパッケージのリンクでは、マニフェストスコア版もチェックします。
概要は、文書、フレーズ、ユニット、調和、および声の間のリリックリンクをチェックし、調和が声を呼ぶときのノートおよび所有権を追跡します。
音声パフォーマンスチェックは、Voice/Track所有権および現地のノートリストを明確にカバーし、現地に調整されたノートの必要なカバーを含む。
音声曲線およびイベントチェックには、音声所有のノートターゲットおよび音声ユニットドキュメント所有が含まれています。概要はまた、同じタックのフォネームオーダー、イベント制限、曲線ポイントオーダー、およびフィッチノートゲートをチェックします。このチェックの外に残る。
概要は、著者の順序で特別トラック 1.0 文字、音声およびコルス宣言を示しています。コルス会員は声明に決まり、会員の命令を守る。
特別トラック ID は、概要外のコア 声明と比較されます。音声チェックには曲線インターポレーション、ユニット、および値範囲が含まれます。
スコアキー検査は、著作のトンモードとプレリングを保存し、アトナルと未定のキーを区別します。

用途 `inspect_score_performance_plan_route` 制限された独自のスコアと明確なプランIDで、準備されたセッションなしで最終的な訪問タイムラインを検証します。結果は、デフォルト実現、すべてのプロジェクトセグメントおよび著作トラックパーツを提供し、それらのオプションプレイ役と代わりのディレクションIDを含む。読者は、同じトラックの所有権と訪問ソースの間隔との交差点をチェックします。パッケージの場合は、OstfpVerifiedBindings で score_performance_plan_route を呼び出して、同じルートを直接検索し、マニフェストに対して Score バージョンをチェックします。PlaybackはこのAPIの外に残ります。
