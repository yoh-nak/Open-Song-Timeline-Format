# OSTF SDKの機能別公開API設計

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/API_ARCHITECTURE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](API_ARCHITECTURE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/API_ARCHITECTURE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/API_ARCHITECTURE.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/API_ARCHITECTURE.ja.md)



SDK 1.0に向けた設計案。最初の段階では用途別の入口から実在する公開宣言とサンプルを引けるようにする。SDKの安定化対象は言語・操作・入力仕様版・実行環境の組み合わせで決める。

配布検査では、npmとwheelのインストール先からCore、Conversion、Rendering、Audio Analysis、Plugin、Tools、Validation、Generationを読み込み、各グループの実行時の公開名がルートと同じ値を参照することを確認する。Audio Processingの入口は独立したPortable DSPのC++とC ABIであり、配布検査も別に実行する。

## 現在の入口と1.0の候補

| グループ | 現在使える入口と範囲 | 安定化の方向 | 将来の候補 |
| --- | --- | --- | --- |
| [Core](reference/python/archive.md#open_project) | `openProject` / `open_project`、ノート・MIDIイベント・歌詞・有限Visitの区間読取、範囲付き編集 | 原本保持、Core・Lite・OSTFPの読取、IDとtick、確認済みの編集契約 | 対応文書と編集操作の拡大 |
| [Conversion](API_REFERENCE.md#core-to-lite-result) | Lite変換、5.4から6.0への移行、MusicXMLの冒頭テンポと反復の限定取り込み | Lite変換・版移行と診断、冒頭テンポ、Pythonでの反復取り込み | MIDIファイル双方向、MusicXMLの一般変換、SVP書出し、DAWproject |
| [Rendering](reference/python/audio.md#render_portable_dsp_serial) | `renderPortableDspSerial` / `render_portable_dsp_serial` による対応グラフのPCM生成、WAVの作業例 | 検証済みのグラフ・PCM・CLI契約 | PDF楽譜、譜面画像、楽曲全体のレンダーと書出し |
| [Audio Analysis（音声解析）](../../../../examples/sdk/pcm-depth/compare.py) | PCM比較、WAVのフレーム・整合確認 | PCM比較の数値と診断 | 音高・ノート・コード・リズムの推定、ステムの特徴量 |
| [Audio Processing（音声処理）](portable-dsp/README.md) | OSTF非依存のPortable DSP C++・C ABI、ゲイン・フィルター・ダイナミクス等 | バッファー、単位、ハンドル寿命、実測済み処理の互換性 | タイムストレッチ、音程処理、ステム分離 |
| [Plugin](reference/python/tools.md#parse_draft_tool_parameter_catalog) | `parseDraftToolParameterCatalog` / `parse_draft_tool_parameter_catalog`。参照ホストでVST3・CLAP・AUv3のパラメーター操作と状態保存を検証 | 既存APIの互換維持。形式別の安定化は独立ホストの証拠で判定 | 汎用ロード・状態復元の統一、外部AUv3への対応。AAXは対象外 |
| [Tools](../examples/sdk/tools-editing/README.md) | 機能合意、対象と改訂の照合、編集案・適用・Undo・同期、一括ミックス操作の草案 | 既存編集契約を維持。同期・操作ごとに独立ホストで証明して安定化 | 全操作への拡張、ホスト能力の標準化 |
| [Validation](reference/python/archive.md#validate_ostfp) | `validateOstfp` / `validate_ostfp`、Coreの参照・構造検査、`describeCapabilities` / `describe_capabilities` | 診断コード、位置、実際に検査した範囲と未検査範囲 | 追加形式と変換規則の意味検証 |
| [生成](reference/python/generation.md#generate_harmony) | オフラインの和声・メロディー・ベース・リズム・フレーズ候補、外部Providerとの接続契約 | 候補と採用の境界、検証済みProvider契約 | 対応する制約、素材、解析結果の拡張 |

SDK 0.13.0のTypeScriptにはルート、機能別サブパス、SQLiteサブパスがある。Pythonには `ostf_sdk.__all__` と機能別モジュールがある。対応操作と制限は能力宣言で確認できる。Rust・C++の形式SDKはプレビューで、Rustの公開関数とC++ヘッダーから対応する読取・検査を呼ぶ。Portable DSPのC ABIはDSP処理を公開し、独自のABI版を持つ。SDKの版、OSTF規格の版、ABIの版は個別に扱う。 [公開API索引](PUBLIC_API_INDEX.md) · [対応範囲](../../../../sdk/SCOPE.json) · [Rust](rust/README.md) · [C++](cpp/README.md) · [Portable DSPのC ABI](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [SDK 0.13.0](../docs/releases/SDK-0.13.0.md) · [公開照合記録](../../../releases/receipts/SDK-0.13.0.json)

安定化候補９項目の入力範囲と公開APIは、言語別の対応表から確認できる。1.0候補では、そのコミットでビルドした配布物を対象操作とランタイムごとに照合する。 [SDK 1.0の安定化候補一覧](../docs/SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope) · [SDK対応範囲](../../../../sdk/SCOPE.json)

公開SDK 0.15.0ではWindows・Ubuntu・macOSでNode.js 22.0.0とPython 3.11.0を使い、安定化候補9項目を検証した。各環境でPortable DSP C ABI 1の66関数と37機能IDも確認した。オプションのSQLiteストレージには、Node.js 22系では22.13以降でnode:sqliteを利用できる環境が必要。 [公開検証報告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json)

C++とRustの形式読取、OSTF Toolsと形式別プラグイン連携はプレビューとして扱う。Portable DSPのC ABIはOS、ライブラリのビルド、ABI版の組み合わせで検証し、OSTF文書を扱うSDKの安定化とは別に判定する。

<a id="sdk-1-0-evidence"></a>

## 安定化候補の検証記録

SDK 0.13.0の正式公開コミットはWindows・Ubuntu・macOSで配布検証を通過し、Implementation Profileのofferと機能宣言を照合した。MusicXMLの冒頭テンポ取り込みは、対応する入力と操作範囲を独立したofferで表す。表の結果は1.0候補と比較するための基準になる。 [公開照合記録](../../../releases/receipts/SDK-0.13.0.json)

| グループ | 確認した範囲 | 追加の検証条件 |
| --- | --- | --- |
| Core | 5.4と6.0の読取とバイト保持。ノート、歌詞、MIDIイベント、有限Visit。Source Tickからフレームへの変換も両配布物で確認した。 | SDK 0.13.0は同じコミットで3環境の配布検証を通過した。1.0候補も候補自身のコミットで照合する。DAWでの読取と保存は個別に検証する。 |
| Conversion | Lite変換と素材付き5.4から6.0への移行を照合した。MusicXMLの冒頭テンポと反復は3環境の配布試験で一致し、Windowsでは最小対応ランタイムでも一致した。 | MusicXMLのテンポ・反復は参考実装の対応範囲で再生と保存を比較する。 |
| Rendering | 対応する直列DSPグラフで出力PCMと不正入力の診断を比較した。 | 運用する処理系ごとにグラフ版、PCM形式、許容誤差を指定する。 |
| Audio Analysis（音声解析） | 比較用PCM16・PCM24の誤差と音声フレームを照合した。 | 対応するPCM入力と拒否条件を環境ごとに確認する。 |
| Audio Processing（音声処理） | Portable DSPのC ABIを使い、独立した利用側のプログラムでWAV処理を実行した。Windows x64でSDK 0.12.0と0.13.0のDLL互換性をC実行ファイルで確認した。 | 対象OSごとに導入済みライブラリを読み込み、PCM出力とABIの互換性を確認する。 |
| Plugin | 参照ホストでVST3・CLAPの状態保存や、AUv3の対応操作を検査した。 | 独立ホストで実インスタンスの発見、パラメーター反映、再読込を照合する。 |
| Tools | Windows上の参照ホストとネイティブVST3で、公開npmとwheelを使ってProject Syncの11段階とOSTFPの7件を照合した。 | 独立DAWで同じ操作を行い、表示、保存、Undo、別ツールへの通知を確認する。 |
| Validation | 配布CLIでCore・OSTFPの版と参照、ダイジェスト不一致を検査した。 | 候補スキーマとSDKの検証箇所を結び付け、拒否コードと入力位置を照合する。 |
| 生成 | オフラインの和声・フレーズなどの候補生成を隔離インストールで実行した。 | 対象の拍子、制約と候補の採用手順を照合する。外部Providerは接続ごとに確認する。 |

配布パッケージが一致する機能を宣言していても、独立DAWでの保存・再読込・Undoは、そのDAWが出した記録で確認する。 [配布検証の手順](../docs/RELEASE_POLICY.ja.md) · [独立DAWの検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision) · [SDK対応表](../docs/SDK_COVERAGE_PLAN.md)

SDK 0.13.0は、対応範囲を限定したMusicXMLの冒頭テンポ取り込み、Pythonでの反復取り込み、Lite変換レポートを収録する。Implementation Profileで機能を照会できるのは、MusicXMLでは冒頭テンポ取り込み。反復取り込みはPythonの公開APIから呼び出せる。対応表に初回収録版と機能IDの有無を記録した。 [SDK対応範囲](../../../../sdk/SCOPE.json)

<a id="released-api-compatibility"></a>

### 正式配布の公開名を照合する

手元にある正式公開のnpmアーカイブとwheelをリリース記録のSHA-256で照合し、候補版の隔離インストール先と比較する。SDK 0.12.0ではnpmのルートとSQLite入口、JavaScriptの実行時名、TypeScriptの宣言名、Pythonの公開名を確認する。追加の入口と名前は結果JSONに記録される。シグネチャや処理結果、対応する環境は操作ごとの試験で確認する。 [SDK 0.12.0の配布記録](../../../releases/receipts/SDK-0.12.0.json)

Pythonは位置引数の順序、キーワード名、引数の種類、省略可否を照合する。数値・文字列・真偽値・バイト列・Noneと、それらを要素とするタプルの既定値は、型も含めて比較する。結果JSONには、照合件数と自動比較できなかった引数を記録する。型注釈と動作は操作ごとの試験で確認する。

Pythonの公開クラスではSDK由来の公開メソッドも照合する。インスタンス・クラス・静的メソッドの区別と呼び出し側が渡す引数を確認する。呼び出しシグネチャの検査は通常のメソッドが対象で、プロパティと演算子は別の契約として扱う。

ライブ音声Compの省略引数は、公開版と候補版それぞれでSDKの省略用の値と同一であることを確認する。重み付き選択では、省略による保存済みCompへのフォールバックと、明示的なNoneの拒否を実行して確認する。

TypeScriptは同じ利用側コードを正式版と候補版のnpmルートに対して厳密に型検査する。単体CoreとOSTFPを開き、単体CoreをOSTFPにまとめる。実行結果として、三つの経路で同じノートを取得し、OSTFPに格納したスコアのバイト列が元と一致するかを確認する。

TypeScriptの公開名と利用例に加え、npm配布物に含まれる型宣言ファイルを公開版と照合する。改行を揃えて内容を比較し、変更・削除・追加されたパスを互換性レポートに記録する。差分は互換性レビューで確認する。

TypeScriptの型宣言に差分がある場合は、ファイル単位の一覧と、各入口で直接参照される公開宣言の変更名・前後のSHA-256を確認する。宣言が参照する型の間接的な変更は、ファイル差分と利用側の型検査で調べる。

SDK 0.13.0以降の機能別入口を持つ公開版では、同じTypeScript利用例をCore・Conversion・Tools・Validationから読み込んで比較する。MusicXMLの冒頭テンポを反映したスコアをProject Syncで受け取り、OSTFPにまとめて内容を検証する。

Core 5.4のスコアを格納したOSTFPでは、編集範囲を確認して指定ノートのベロシティを変更し、変更後のアーカイブを開き直す。元のアーカイブが保持され、指定した値だけが変わることを照合する。変更前のアーカイブ識別情報を使った要求と、変更前のベロシティを前提にした要求は、それぞれ拒否されることを確認する。

SQLiteの照合では、編集済みOSTFPを片方の版で保存して接続を閉じ、もう片方の版で読み直す。保存記録、古い改訂への書き込み拒否、元のバイト列への復元を、正式版と候補版の両方向で確認する。実行にはnode:sqliteを利用できるNode.jsが必要になる。

正式版と候補版を比較するときは、npmで保存してwheelで読む経路と、wheelで保存してnpmで読む経路も確認する。Python側は独立したプロセスでSQLiteを開くため、検証はディスクに残ったバイト列と保存記録を使う。

保存の応答が失われる場合は、書き込み側のプロセスをSQLiteの確定直後に終了させる。別のプロセスから、保存前に保持した操作ID・改訂番号・バイト列の識別情報を使って保存記録を照合し、再送時に同じ改訂が返ることを確認する。

```text
node tools/check_sdk_release_api.mjs TYPESCRIPT_JS PYTHON RELEASE_RECEIPT ASSETS INSTALLED_NPM_PACKAGE INSTALLED_PYTHON_SITE [RELEASED_INSTALLED_NPM_PACKAGE [CANDIDATE_DISTRIBUTION_DIRECTORY]]
```

SDK 0.13.0のnpmは依存パッケージを含む環境に導入し、公開版のパッケージ位置を最後の引数で渡す。検査はその導入先のSDKファイルを公開アーカイブと照合する。JavaScriptとTypeScriptの機能別入口に加え、公開wheelのPython機能別モジュールも公開名と呼び出しシグネチャを比較する。

Ubuntuの配布CIでは、候補版を隔離導入した後にSDK 0.15.0の公開npmとwheelを受領記録のハッシュで照合し、互換性検査を実行する。検査結果は配布証拠の `released-api-compatibility.json` に残す。

SDK 0.13以降を比較元にしたレポートでは、8つの機能別入口の公開名、グループ別のPython呼び出しシグネチャ、配布したTypeScript型宣言の件数と変更パスをすべて確認する。

安定化候補の宣言や呼び出し形式が変わる場合は、操作ID・言語・公開名と、公開版および候補版のSHA-256を対応表の `reviewedChanges` に記録する。各記録には互換性を判断した根拠 `reason` と検証の参照先 `evidence` を付ける。配布検証は未確認の差分、重複した記録、実際の差分と一致しない記録を拒否する。既存の公開名、Pythonの呼び出し互換性、利用側の動作を照合する試験も適用する。 [SDK対応範囲](../../../../sdk/SCOPE.json)

基準版に未収録のTypeScript APIを安定化候補に加える場合は、操作ごとの `introducedTypeScript` に名前を記録する。配布検証では、基準版からの追加として公開ルートと機能別入口の両方に現れ、候補の宣言のSHA-256が両方で一致することを確認する。 [SDK対応範囲](../../../../sdk/SCOPE.json)

TypeScriptの互換性レポートは、宣言そのものの変更と、その宣言が参照する配布済みの型の変更を区別する。例えば、メロディーの拍子を狭めると、その型を直接使う生成関数に加えて、フレーズ生成のように音楽データの型を介して参照する公開関数にも差分が出る。

安定化候補の比較結果には、操作ごとにTypeScriptの公開宣言とPythonの引数名・種類・既定値の照合値を記録する。ルートと機能別入口で同じ契約を確認し、変更があれば対象操作と公開名を特定できる。型の変更が既存の呼び出しに与える影響は、差分と利用例で判定する。

候補版の配布ディレクトリを指定すると、導入先のファイルをnpmとwheelの内容に照合し、候補コミットと両アーカイブのSHA-256を結果に記録する。配布CIの集約では、候補版の検証記録と一致しない互換性レポートを拒否する。

TypeScriptの読込結果が返す `OpenedOstfp` は、既存の `OstfpInspection` として渡せる。音声フレームやサイドチェーンを調べるときは、読込結果の型をそのまま使う。Pythonで既存のコンストラクターを使う場合も、従来の位置引数を使える。

<a id="installed-functional-api-groups"></a>

### 機能別入口の配布検査

インストール後のJavaScriptとPythonでは、各グループの公開名がルートと同じ実体を指すことを確認する。TypeScriptは型専用の公開名も含め、各グループの公開宣言がルートと同じ宣言を参照することを確認する。

Pythonの機能別入口は、wheelとソースの `__all__` をグループごとに照合する。ソースにある公開名の欠落と、wheelだけにある公開名を報告する。正式版0.12.0のPythonではルートの公開APIを比較対象にする。機能別入口はその後に追加した。

TypeScriptもグループごとにソースと配布物の公開名を照合する。実行時には現れない型専用エクスポートの欠落も報告する。

JavaScriptの検査では、インストール先から各入口を読み込む。ソースのモジュールが実行時に公開する名前を照合し、型宣言に名前が残っていても実行時に欠落していれば報告する。

```text
node tools/check_installed_sdk_api_groups.mjs TYPESCRIPT_BIN_TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

## 責務と依存関係

```mermaid
flowchart TD
    Apps["DAW / external apps / AI adapters"] --> Tools
    Apps --> Conversion
    Apps --> Rendering
    Apps --> Analysis["Audio Analysis"]
    Apps --> Generation
    Tools --> Plugin
    Tools --> Validation
    Conversion --> Validation
    Generation --> Validation
    Rendering --> Validation
    Validation --> Core
    Plugin --> Core
    Rendering --> DSP["Audio Processing / Portable DSP"]
    Analysis --> Audio["Shared PCM buffer contract"]
    DSP --> Audio
```

Coreが音楽データと時間・ID・バイト識別を定義する。PCMの型は独立した境界で共有し、OSTFデータを持たないアプリもPortable DSPを呼べる。変換は入力形式を読み対象形式に写像し、Validationが対象形式と対応範囲を検査する。Renderingは検証済みのスコアやグラフを出力に変える。Pluginはホスト経由で機器を操作し、Toolsは目的・対象・許可・改訂を確認して適用を依頼する。実際の確定・保存・Undoはホストが担当する。

## 共通の呼び出し契約

| 項目 | 推奨 |
| --- | --- |
| 命名 | 操作名は対象と動作を示す。TypeScriptはcamelCase、PythonとRustはsnake_case。C ABIは機能領域の接頭辞と固定のシンボル名を使う。既存名も引き続き使える。 |
| データ | OSTFは元バイトと解釈結果を分け、位置にクロックと単位を付ける。PCMはレート・チャンネル・フレーム数・配置を宣言する。ネットワークやファイルの取得はアプリの境界に置く。 |
| 診断 | 既存の `SdkError` と安定したコードを維持する。新規契約は重大度、対象IDまたは入力パス、検査位置、理由を返す。AIは表示文の解析に頼らず、能力とコードを使用する。 |
| 同期と非同期 | メモリ内の短い操作は既存の同期契約を維持する。長時間の変換・レンダー・解析は必要な段階でジョブ化する。進捗は段階と確定できる単位を通知し、総量不明を表現できるようにする。 |
| キャンセル | 新規ジョブは処理の境界で中断を確認し、確定前に中断できれば保存を行わない。確定後は保存済みの結果を返す。リアルタイム処理に待機や進捗通知を持ち込まない。 |
| 互換性 | SDK・文書仕様・アダプター契約・C ABIの版を区別する。対応する操作と制限を照会できるようにし、追加の能力は明示的に合意する。 |
| RustとC ABI | Rustは型付きの安全なAPIを維持する。DSPを呼ぶRustラッパーが必要になった時点で、別の境界にFFIを置く。C ABIには固定幅値、サイズ付きバッファー、opaque handleと明示的な破棄関数を使い、RustやC++の内部レイアウトをABIに出さない。 |

新規の非同期契約では、ホストがキャンセルと進捗を受け取る。進捗へのコールバックは処理スレッドの外に置き、途中結果が取得できる操作だけが有効な出力範囲を明示する。現行の同期API、Promise、エラーコードはその呼び出し方を維持する。

将来の長時間ジョブでは、受付、処理中、完了、失敗、中断の状態を返す。進捗は段階・処理済みの件数やフレーム数・単位を返し、総量が分からない場合は省略する。キャンセルは呼び出し元の要求として受け、出力確定前に確認する。適用や永続化は呼び出し元の明示操作とする。Rustは型付きの結果と診断を返し、C ABIを追加する操作は個別に選び、値域、所有権、解放、スレッド条件を検証する。

<a id="core-entry-points"></a>

### Coreの機能別入口

| 言語 | インポート先 |
| --- | --- |
| タイトル / JavaScript | `ostf-sdk-development/core` |
| Python | `ostf_sdk.core` |

| やりたいこと | 対応する入力と操作 |
| --- | --- |
| スコアやプロジェクトを開く | CoreとOSTFPの5.4・6.0を読める。 |
| 単体スコアをプロジェクトにまとめる | 元のCoreをそのまま格納し、対応するManifestを作る。 |
| 同梱文書の元バイトを読む | Manifestで宣言されたパスとSHA-256を照合する。 |
| ノート、MIDIイベント、歌詞、発音を区間で読む | Core 6.0のSource Tickを使う。有限Visitのノート読取はPerformance Tickを使う。 |
| 音声のフレーム位置を求める | Core 5.4・6.0のSource Tickとサンプルレートを指定する。 |

公開ルートと同じ関数を呼ぶ。パッケージ読取と各区間の読取には個別の上限を指定する。 [プロジェクトからノートを読む例](API_REFERENCE.md#core-group-first-note)

<a id="conversion-entry-points"></a>

### Conversionの機能別入口

開発版では、次のインポート先からLite・Core・OSTFP間の既存の変換関数を呼べる。ルートと機能別入口は同じ公開宣言を参照する。

| 言語 | インポート先 |
| --- | --- |
| タイトル / JavaScript | `ostf-sdk-development/conversion` |
| Python | `ostf_sdk.conversion` |

| 操作 | タイトル / JavaScript | Python |
| --- | --- | --- |
| LiteをCoreに変換 | `convertLiteToCore` | `convert_lite_to_core` |
| CoreをLiteに厳密変換 | `convertCoreToLite` | `convert_core_to_lite` |
| OSTFPをLiteに厳密変換 | `convertOstfpToLite` | `convert_ostfp_to_lite` |
| CoreをLiteに変換して結果を受け取る | `convertCoreToLiteResult` | `convert_core_to_lite_result` |
| OSTFPをLiteに変換して結果を受け取る | `convertOstfpToLiteResult` | `convert_ostfp_to_lite_result` |
| OSTFPからスコアを取り出し、除外した同梱ファイルと未解決の外部素材を確認 | `projectOstfpToScore` | `project_ostfp_to_score` |
| MusicXML 4.0の冒頭テンポを調べ、既存のCoreに適用する候補を作る | `previewMusicXmlInitialTempo` / `stageMusicXmlInitialTempo` | `preview_musicxml_initial_tempo` / `stage_musicxml_initial_tempo` |
| MusicXMLの反復を小節対応に従って単体Coreへ取り込む | — | `preview_musicxml_repeat` / `stage_musicxml_repeat` |
| MusicXMLの反復をOSTFPへ取り込む | — | `preview_musicxml_ostfp_repeat` / `stage_musicxml_ostfp_repeat` |
| 録音素材を保持して単体Core 5.4を6.0に移行 | `migrateCoreWithSuppliedResources` | `migrate_core_with_supplied_resources` |

OSTFPからスコアを取り出す操作は、Coreのスコアを元のバイト列で返し、元のOSTFP、除外された同梱ファイルのパス、未解決の外部素材IDを別に返す。DAWでスコアの単体保存を案内するときは、同梱素材を確認してから候補を保存できる。 [API契約](API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [JavaScriptの例](../../../../examples/sdk/inspect_ostfp.mjs) · [Pythonの例](../../../../examples/sdk/inspect_ostfp.py)

### ConversionResultの実装と拡張案

| Lite変換の実装 | 意味 |
| --- | --- |
| `status: complete` | 完全変換。 |
| `status: partial` | 許可した省略を含む変換。 |
| `status: rejected` | 構造上の拒否。 |
| `report` | 元データと変換後の識別情報、対応範囲、損失や拒否の位置。 |
| `candidate` | 完全変換または部分変換の出力バイト列。 |

引数違反・不正な入力・上限超過は既存のSDKエラー契約で扱う。 [Coreの例](API_REFERENCE.md#core-to-lite-result) · [OSTFPの例](API_REFERENCE.md#ostfp-to-lite-result)

他形式やジョブへ拡張する場合は次のデータ構造を検討する。Liteの実装では既存報告にある項目をその位置から読む。

| 項目 | 意味 |
| --- | --- |
| `status` | `complete`、`partial`、`rejected`、キャンセル対応ジョブの `cancelled`。 |
| `source` / `target` | 形式、仕様版、使用したプロファイル。元バイトを受けたときはサイズとSHA-256も記録する。 |
| `candidate` | 検証に渡せる出力候補。拒否・中断時は省略する。 |
| `diagnostics[]` | コード、重大度、元位置、対象位置、理由。 |
| `losses[]` | 元IDまたはパス、元の単位と値、表現不能・量子化・明示的な省略などの処置。代替表現がある場合は対象位置も示す。 |
| `validation` | 適用したスキーマ・参照検査、対応範囲、保留項目。 |

既定は厳密変換。例えばMIDIへの書出しで発音歌詞を表現できないプロファイルを選ぶと、損失の位置と理由を示して候補を拒否する。損失を許す設定を選ぶと、同じ損失記録と部分変換候補を返せる。候補確認とプロジェクトへの採用は別操作にする。

TypeScript／JavaScriptとPythonの開発版は、MusicXMLの冒頭テンポを既存Coreに取り込める。印刷用の速度表示は `notation.marks[]` に、再生速度は `timeline.tempoChanges[]` に対応する。Pythonでは、明示した小節対応をもとに反復順を単体Coreへ取り込める。反復のプレビューと候補生成では、元XML、Core、小節対応をSHA-256で照合する。 [MusicXMLの参照例](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="validation-entry-points"></a>

## Validationの機能別入口

| 言語 | インポート先 |
| --- | --- |
| タイトル / JavaScript | `ostf-sdk-development/validation` |
| Python | `ostf_sdk.validation` |

| 入力 | 検査 | タイトル / JavaScript | Python |
| --- | --- | --- | --- |
| コア 5.4 | 資源宣言、Song参照、テイク選択 | `validateCoreResourceStructure`, `validateCoreSongReferences`, `validateCoreTakeGroups` | `validate_core_resource_structure`, `validate_core_song_references`, `validate_core_take_groups` |
| Core 5.4 / 6.0 | 歌詞と声部の参照 | `validateCoreVocalReferences` | `validate_core_vocal_references` |
| Core 6.0 | テイク選択 | `validateCandidateCoreTakeGroups` | `validate_candidate_core_take_groups` |
| OSTFP 5.4 | 段階検査、Manifest、資源と同梱文書 | `validateOstfp`, `validateOstfpManifestStructure`, `validateOstfpResourceStructure` | `validate_ostfp`, `validate_ostfp_manifest_structure`, `validate_ostfp_resource_structure` |
| OSTFP 6.0 | 同梱文書の照合、テイク選択、Generation Context、Reproducibilityの参照関係 | `validateEditionOstfp` | `validate_edition_ostfp` |

単体Coreの診断位置はScore内のJSON Pointerで示す。OSTFPの診断では、位置を特定できる場合に同梱文書のパスも返す。各操作は既存の上限とエラー契約を適用する。 [診断の実行例](../examples/sdk/validator-diagnostics.ja.md)

### OSTFPの検証とLite変換の対応範囲

| 入力 | Validation | OSTFPからLiteへの変換 |
| --- | --- | --- |
| 5.4のスコアだけを含むOSTFPで、Liteの範囲内 | 5.4用のValidatorが同梱データを検査する。 | 明示したラッパーIDが一致する場合、Lite候補を返す。 |
| 6.0のOSTFP | 6.0用のValidatorが同梱データを検査する。 | 現行の変換は入力版を `SDK.UNSUPPORTED_FORMAT` で拒否する。 |
| 5.4のOSTFPで、元の十進数のまま往復できないテンポ値を含む | 保存されたパッケージを検査できる場合がある。 | 数値の精度を保てない場合は `SDK.NUMBER_RANGE` を返す。 |

配布検証では、両版のValidatorが対応するOSTFPを受理し、もう一方の版を拒否することを確かめる。Validationの受理後も、変換結果・拒否コードはConversionの契約に従って確認する。

### RustプレビューのCoreとValidation

Rustでは `ostf_sdk_development::core` から原本バイトの保持、CoreとOSTFPの読取、時間計算を呼べる。`ostf_sdk_development::validation` からはManifestの束縛、対応するZIPメンバー、呼び出し元が渡した素材のSHA-256を照合できる。どちらもクレートルートと同じ宣言を公開する。RustのValidationの安定化範囲はこれらの検査単位で判定する。 [RustのAPIと使用例](reference/rust/README.md)

<a id="tools-plugin-entry-points"></a>

## ToolsとPluginの機能別入口

| グループ | タイトル / JavaScript | Python | この入口で行うこと |
| --- | --- | --- | --- |
| Tools | `ostf-sdk-development/tools` | `ostf_sdk.tools` | ホストとToolの操作を合意し、スケール・ノート分割・一括パラメーター変更の候補を作る。Project Syncで許可されたビューと改訂を扱う。 |
| Plugin | `ostf-sdk-development/plugin` | `ostf_sdk.plugin` | ホストが返したパラメーター宣言を読み、現在の権限、値、改訂、オートメーション区間に対して変更案を検査する。 |

両方の入口は公開ルートと同じ関数を使う。プラグインの検出・ロード、変更の確定とUndo、ホスト間の通知の搬送は、対応するDAWやアダプターが担当する。 [実行例](API_REFERENCE.md#tools-plugin-group-example)

<a id="rendering-entry-points"></a>

### MIDI試聴とテイク採用のプレビュー

開発版Pythonの独立した入口 [ostf_sdk.midi_session](python/README.md#midi-session-preview) は、Core 6.0.0 の選択範囲とTools revision 1 の提案を結びます。試聴は開始、停止、選択トラックの音源出力を個別に照会します。採用時は既存テイクを保ち、新しいテイクとCompの出力をまとめて用意します。ホストが保存直前に原本と選択範囲を照合し、保存とUndo履歴を同じトランザクションで確定します。[利用例と検証範囲](../examples/sdk/tool-session/README.md#installed-midi-session)

## Renderingの機能別入口

TypeScript／JavaScriptは `ostf-sdk-development/rendering` 、Pythonは `ostf_sdk.rendering` から、既存の直列グラフレンダーを呼べる。入力PCMとグラフIDを指定すると出力PCMと処理済みフレーム数が返る。FIRの例では1フレームの入力から3フレームの応答を出力する。 [引数・対応グラフ・実行例](API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="audio-analysis-entry-points"></a>

## Audio Analysisの機能別入口

TypeScript／JavaScriptは `ostf-sdk-development/audio-analysis` 、Pythonは `ostf_sdk.audio_analysis` からPCMの振幅比較と監査を呼べる。同じレート・チャンネル数・比較フレーム数のPCM16／PCM24 WAVから最大絶対誤差またはRMS誤差を計算する。監査では記録した素材やレポートの識別子と、OSTFP内の束縛を確認できる。 [比較条件と実行例](API_REFERENCE.md#compare-bound-pcm-audio)

<a id="generation-entry-points"></a>

## Generationの機能別入口

TypeScript／JavaScriptは `ostf-sdk-development/generation` 、Pythonは `ostf_sdk.generation` から、和声・メロディー・ベース・リズム・フレーズの生成を呼べる。Providerを省略すると内蔵ルールで候補を作る。候補を採用する操作は入力と照合して新しいCoreを返す。和声・メロディー・フレーズは対応するOSTFPにも反映できる。 [候補生成と採用の実行例](API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

## Studioで確認できた変換と移行順

ローカルのStudioチェックアウト `dfbdc10` を参照し、`ScoreImportData.h` のMusicXML読込、`SongMidi.cpp` のSMF書出し、`DawProject.cpp` のDAWproject書出し、`SynthVExport.cpp` のSVP書出し、`Notation.cpp` のPDF書出し、`AudioExport.cpp` の音声書出しを確認した。これは実装箇所の確認であり、利用可能な全入出力や変換品質は個別に検証する。Studio側の設定・選択・UIは公開SDKの契約から独立させる。

`MediaImport.cpp` にSMF読込、`DawProject.cpp` にDAWproject読込もある。

MusicXMLの書出しもStudioの保存処理にある。SDKへの移行を検討するときは、読込と書出しを別の操作として扱い、音符、拍子、反復、表示記号のどこまでを保持できるかを方向ごとに確認する。

| Studioで確認した経路 | SDK側の受け口と移行条件 |
| --- | --- |
| SMF読込と書出し、DAWproject読込と書出し、SVP書出し | Conversion。方向ごとに処理対象の版と損失を定義する。SMFとMIDI 2.0の対応は個別に判定する。SVPは音符・歌詞と歌声エンジン固有の表現を分けて試験する。 |
| MusicXML／MXL読込とMusicXML書出し | Conversion。SDKの冒頭テンポ取り込みを起点に、残りの音楽要素と圧縮コンテナーは別の操作として検証する。 |
| PDF楽譜とミックス音声の書出し | Rendering。譜面レイアウトの入力と出力、音声のグラフ・素材・プラグイン状態などの再現条件を定める。アプリ内の表示設定や保存ダイアログはStudioが扱う。 |
| ピッチやノート・コードの推定とステム分離 | 推定はAudio Analysis、分離した音声を返す処理はAudio Processing。SDKのPCM比較や独立したPortable DSPから、対象アルゴリズムの入出力を個別に検証する。 |

1. 機能グループの入口を公式リファレンスに追加し、既存の宣言・実例を引けるようにする。ランタイムと配布物への影響はない。
2. 最初は既存のLite変換を題材に損失報告を試し、同一の入出力と診断をTypeScript・Pythonで照合する。公開名や戻り値の変更を伴わない小さな追加から始める。
3. MusicXMLの限定変換で、元文書・候補・不一致の診断を共通契約に載せる。独立サンプルで譜面と演奏の同一性・損失を確認し、必要な処理ごとに採用する。
4. 検証済みの操作に機能別入口を追加し、ルートと同じ宣言・実体を参照することを確かめる。Core、Conversion、Validation、Tools、Plugin、Renderingから段階導入し、新しい入口を隔離インストールで実行する。
5. SDK 1.0の候補ごとに、公開名、依存関係、配布・対応OS、ABI、独立ホストの再現証拠を固定する。Studio専用の処理は独立した相互運用要件と試験例を揃えてから移行を判断する。

最初の工程は資料とリンクの更新で完了できる。共通結果の導入は型と両言語の試験が必要。汎用の外部形式変換、レンダー、プラグイン接続は形式ごとの独立検証を必要とするため、1.0の必須作業と個別に扱う。

MusicXMLの冒頭テンポと単体Coreへの反復取り込みはTypeScriptとPythonで扱えます。OSTFPへの反復取り込みでは、両言語で静的ルーティングと明示的な録音区間レビューに対応します。配布試験はSCOPE.jsonを使い、公開ルートとConversionの両方から同じ関数を取得できるか確認します。 [SDKの対応範囲](../../../../sdk/SCOPE.json)

### Project Sync の購読管理

Python開発版の [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) は、ホストが許可した範囲を ProjectView で受け取り、ProjectSession が変更時に各 Subscription を更新します。Undo・Redo でも現在の権限を使います。[検証例](../examples/sdk/tools-editing/README.md#managed-project-sync) はメモリ上の1段階の履歴を扱います。

### Project Sync の条件付き保存

Python開発版の [StoredProjectSession](python/README.md#stored-project-sync-preview) は、購読の改訂とSQLiteの保存改訂を別に管理します。[復旧例](../examples/sdk/tools-editing/README.md#stored-project-sync) では応答を失った操作の保存記録と現在の保存内容を個別に照合します。
