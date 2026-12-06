# OSTF Toolsのマルチプラグイン操作設計

[![English](../../../images/nav/lang-en.svg)](../../en/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)



**設計提案。** 調査対象は `develop` の `8506af22`。公開済みの比較基準は `ostf-v6.0.0` と `sdk-v0.6.0`。以下の検証結果は開発ブランチの参照実装の記録。共通ホスト契約の追加は提案段階にある。 [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases)

## 1. 現行実装

| 領域 | 現在の到達点 |
| --- | --- |
| Toolの発見・編集依頼 | C++ヘッダーにVST3の共通IIDと提案搬送がある。ホストが選択範囲と機能を確認し、採用した編集とUndoを管理する。 [Editing Profile](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) |
| 読み取り・値の照合 | TypeScript・PythonがParameter Catalog revision 1を解析する。数値・真偽値・選択肢、公開範囲・単位、来歴付きの意味ID、現在値、アクセス権、プロジェクトとカタログの改訂を扱う。 [Parameter Catalog](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) |
| 実プラグイン操作 | Windowsの参照試験でVST3・CLAPの公開ゲインに対し、即時変更・読み戻し・音声・Undoと、ブロック内のステップを照合。CLAP試験には真偽値と選択肢の実書き込みもある。対象は各試験のプラグインと操作。 [参照試験](../examples/sdk/tools-editing/README.md) |
| 永続化・同期 | OSTFPの既存デバイス・ステップ点の置換を両SDKで検証済み。ライブVST3 Toolからの提案、競合後の再提案、確定・Undo後に開いた二つのToolの更新も検証済み。 [Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) |
| AI・外部アプリ | ローカルのJSONパイプとMCPで共通の操作を公開する参照実装がある。即時操作、結果照会、Undo、および一部の時刻指定レンダーを扱う。AI接続、委譲、切断には別の契約がある。自然言語から操作意図に合うパラメーターを選ぶ処理と、独立DAWに共通する接続は提案段階。 [AI接続仕様案](../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) · [MCP参照実装](../../../../examples/sdk/tools-editing/parameter_mcp.py) |

後続のmacOS参照試験では、AudioToolboxのApple Multichannel Mixerで出力音量の照会・編集、新しいインスタンスへのパラメーター再適用、Undoを検証した。オフラインで音声を処理し、再適用後のサンプルは変更直後と一致し、Undoで初期出力に戻った。ネイティブ状態だけを読み込む経路では、保存時の出力音量は復元されなかった。独立DAWによる適合、外部AU、AAX、汎用ホストAPIは未確認。SDKのVST3 Tool ABIはOSTF編集提案の搬送に使い、通常の音源・エフェクトの公開パラメーターは対応ホストが各ネイティブAPIから取得する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

## 2. 共通仕様とアダプターの境界

AUの時刻指定試験では、OSTFPに保存した25%のゲイン点がサンプル375に対応し、Apple標準ミキサーは予約を受理した。PCMの最初の変化はサンプル376で、25%の期待波形と測定末尾まで連続して一致した区間はサンプル1536からだった。共通カタログの即時書き込みとサンプル単位のステップ再生は、別々に適合を確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

```mermaid
flowchart LR
    Client["DAW UI / 外部アプリ / AI"] -->|"許可された照会・提案"| Core["OSTF Tools 共通契約<br/>カタログ・値・権限・結果"]
    Core --> Host["DAWホスト<br/>対象解決・確定・Undo"]
    Host --> V["VST3"]
    Host --> U["AU"]
    Host --> A["AAX<br/>利用条件の確認後"]
    Host --> C["CLAP"]
    Host --> D["Portable DSP<br/>明示的に選択した処理"]
```

ホストは既にロードしているインスタンスを、トラックとデバイスの安定IDから解決する。クライアントが受け取るのは認可済みの `projectId`、`instanceId`、識別ヒント、操作とパラメーターのカタログ。メーカーのIDを形式固有の名前空間で保存し、メーカー名・表示名・ノブ順の一致だけで別のインスタンスを操作しない。複合アドレスや64ビットIDも不透明な文字列で往復させる。

参照ホストでは、試験用VST3・CLAPのアダプターが線形ゲインの説明・意味ID・来歴を同じParameter Catalogに載せる。クライアントは読み取りを許可されたカタログを検索し、返されたパラメーターIDと単位で型付き編集案を作る。この意味IDは試験用マッピングで、共通語彙の候補を追加する場合は個別に設計する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

参照ホストの購読クライアントは、許可済みのカタログを差分で照会できる。可視のパラメーター、値、権限を接続ごとの前回の表示内容と照合する。Project Syncの改訂が変わらなくてもVST3・CLAPの名称変更を検知でき、購読の置き換えや切断で旧接続からの取得は終了する。 [差分照会の再現手順](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

| カタログで伝える情報 | 方針 |
| --- | --- |
| ID、名前、説明、意味 | revision 1を再利用する。意味IDの来歴を出し、メーカー固有項目はネイティブIDで扱える。EQ、コンプレッサー、リバーブ、ディレイ、音源などの共通語彙は、使用例で意味を確かめてから追加する。 |
| 型、現在値、範囲、単位、選択肢 | 数値・真偽値・安定した選択肢IDを使う。明確に対応を確認できる単位だけを数値計算に使う。表示文字列はUI用とし、そこから値や単位を推定しない。 |
| 変換 | revision 1の線形変換を再利用できる箇所は限る。対数・非線形・列挙はアダプターが変換と読み戻しを担当する。変更後の実値と変換精度を結果で示す。 |
| 操作能力 | 読み取り、即時書き込み、タイムラインへの記録、ブロック内の時刻指定、モジュレーション、状態復元を独立に照会する。最初は既存の権限と操作交渉を使う。粒度などを既存の厳格なカタログに収められない場合は、別契約として版を付ける。 |

### 共通契約をどこまで定めるか

| 層 | 共通化する責務 |
| --- | --- |
| OSTF Tools Core | カタログ、操作の能力と版、提案・判定・確定結果の意味を定める。TypeScript・Pythonによる既存の検証を共通の入口に利用する。 |
| ホスト | プロジェクト内の対象、ユーザーと接続の権限、確認、Undo、保存、Project Syncの公開順を管理する。 |
| 形式アダプター | ネイティブID、値の変換、プラグインの制約、実行スレッド、変更通知、読み戻しと復元を扱う。同じ形式でもインスタンスごとに実行できる操作を計算する。 |
| クライアント接続 | DAWの画面、外部アプリ、AIが同じホスト操作を呼ぶ。ローカルパイプとMCPは接続の実例。接続方式からプラグインの権限を推定しない。 |

共通仕様に渡す値には型と単位を含める。たとえば `% wet`、`dB`、正規化値を別の領域として扱い、メーカー固有ノブも元のIDで照会できるようにする。意味IDの採用には対象と効果を示す資料か実測を添える。意味が未確認の公開パラメーターは、利用者がIDと値を明示して操作できる。範囲・選択肢・権限が変わればカタログを再取得する。元のネイティブ状態は既存の保存経路に残し、公開値を列挙した表からプラグイン全体の状態を復元できるとは扱わない。

## 3. 各形式で見込める範囲と制約

| 形式 | ネイティブ対応の候補 | SDK・実装条件 |
| --- | --- | --- |
| VST3 | `IEditController` からParamID、正規化値、表示値・フラグを取得。プロセッサへ変更キューを送る。公開メタデータと変換が分かる範囲で共通化する。対応する数値操作をWindowsで検証済み。 | Steinberg SDKは3.8以降MIT。採用した版のライセンスと商標条件を確認する。既存のOSTF IID契約は継続する。 [パラメーターとオートメーション](https://steinbergmedia.github.io/vst3_dev_portal/pages/Technical%2BDocumentation/Parameters%2BAutomation/Index.html) · [Steinbergのライセンス](https://steinbergmedia.github.io/vst3_dev_portal/pages/VST%2B3%2BLicensing/VST3%2BLicense) |
| CLAP | `clap.params` のID、plain値、範囲、フラグを取得。処理中はイベント、処理外は条件に応じて `flush`。`clap.state` があれば状態を保存・復元。再スキャンをカタログ改訂に反映する。 | 公式ヘッダーはMIT。拡張の有無、スレッド、対象粒度は実行時に確認する。Windowsで確認した範囲は §1 に記載。 [パラメーター](https://github.com/free-audio/clap/blob/main/include/clap/ext/params.h) · [状態](https://github.com/free-audio/clap/blob/main/include/clap/ext/state.h) · [ライセンス](https://github.com/free-audio/clap/blob/main/LICENSE) |
| AU | AudioToolboxのC APIで標準ミキサーの出力音量を操作する。別のAUv3参照ユニットで `AUAudioUnit.parameterTree` の64ビットID、即時変更・Undo、`fullStateForDocument` の保存・再読込、オフラインのステップと線形ランプを検証した。外部AUとツリーの動的再構成は未検証。 | macOSとXcodeのmacOS SDKを使用。AppleにはiOS用ホスト例もある。対象OS・AU世代・署名と配布条件は個別に確認する。 [Appleのホスト実装例](https://developer.apple.com/documentation/audiotoolbox/incorporating-audio-effects-and-instruments) · [AUv3移行](https://developer.apple.com/documentation/audiotoolbox/migrating-your-audio-unit-host-to-the-auv3-api) · [Appleの利用条件](https://developer.apple.com/support/terms/) |
| AAX | Avidが認めるホスト側の接続を確認できた場合に、公開パラメーター、変更通知、状態復元を検討する。独立DAW内でのロード、照会、変更は未対応扱い。 | 公開ページで確認したのはプラグイン開発用SDK。登録と商用クリックラップ契約が必要。Pro Tools Developerの検証にはiLokライセンスが必要で、通常版で動く配布プラグインにはPACE署名が必要。独立DAWでのホストSDK、許可、配布権は同ページから確認できないため、Avidへの確認を前提とする。 [Avid AAX SDK](https://developer.avid.com/aax/) |

AUv3の公開資料にはmacOS・iOS・tvOSの拡張が記載されている。OSTFの参照結果はmacOSのみ。ビルド時のmacOSと実行先のOSは、使用するXcodeの対応表でそれぞれ確認する。配布条件はAppleのXcode・SDK契約と配布経路に従う。Avidの別契約で提供されるPro Tools Scripting SDKで可能な操作も、独立DAWからAAXをロードする権限や機能とは別に確認する。 [AppleのAU対応OS](https://developer.apple.com/documentation/AudioUnit) · [Xcodeの対応表](https://developer.apple.com/xcode/system-requirements/) · [AvidのScripting SDK](https://developer.avid.com/scripting/)

## 4. AI・外部アプリ共通の操作入口

以下はホストの操作名の例。既存SDKへの追加は実装段階で判断する。

1. `listInstances` で認可された曲・トラックの対象を取得し、`readCatalog` で現在の型、意味と許可操作を照会する。
2. `previewChange` は既存の `set-typed-plugin-parameter` の提案形式を使い、`projectId`、`instanceId`、`projectRevision`、`catalogRevision`、`parameterId`、`before`、`after` と数値の単位を検証する。表示用の理由と操作データは分ける。認可を失った場合や対象が変わった場合は古い提案を拒否する。
3. `applyChange` は確認済み提案をホストで受け取り、現在の権限、改訂、ネイティブ値をコミット直前に再照合する。処理スレッドへの値受け渡しはアダプターが担当する。最初の対応範囲は単一の即時数値変更。書き込み後の読み戻しに成功してから、確定改訂とUndo識別子を返す。
4. 結果は `applied`、`unchanged`、`denied`、`unsupported`、`stale`、`invalid-value`、`native-failure` などの機械可読コードにする。失敗後に修復できず値が確定できない場合は状態不明を返し、そのインスタンスを再照会する。再送は要求IDと入力の一致を検査して二重適用を防ぐ。
5. `undoChange` はホストのUndoを呼び出す。対象改訂や別の手動編集を検査する。復元能力はホストが事前に確認し、完全復元を提供できる範囲だけを広告する。

編集案は、選んだインスタンス、現在値と提案値、変更理由、根拠にした意味IDを確認画面に提示する。ホストが対象ごとに確認を取り、確定直前に再検証する。結果には確認済みの実値を載せる。適用済みで結果応答だけを失った場合は同じ接続の結果照会を使う。読み戻しや復元に失敗して現状態を確定できない場合は、その状態を明示して新しい変更を止め、対象の再読込で復旧する。初期対応は1回の提案につき1パラメーターとし、複数プラグインにまたがる一括確定は独立した能力として検討する。

例として「リバーブを減らす」では、対象インスタンスと公開されたWet量が一意に分かる場合に、現在30%から20%への提案を表示する。対応する意味と単位がなければ `unsupported`、複数候補なら対象を確かめる。「シンセを太くする」「ベースのアタックを強くする」も、選択したパラメーターが操作意図に対応すると確認できた場合に提案する。外部AIへの送信はAI接続側が管理し、プラグイン設定を照会する権限と変更する権限は個別に扱う。

### 別プロセスから即時変更を再現する

ローカルJSONパイプの参照実装では、1行のUTF-8 JSONを1要求として扱う。クライアントは `describe` で操作と要求スキーマを得る。ホストは接続ごとに閲覧・変更範囲を管理し、承認とネイティブ操作を担当する。独立ホストで照合する最小の往復は次のとおり。

| 操作 | クライアントが送る内容 | ホストで観測する結果 |
| --- | --- | --- |
| `list-instances` / `read-catalog` | 一覧、または一覧に現れた `instanceId` | 公開カタログと現在値。許可外のインスタンスのカタログは `null` |
| `preview-change` | `instanceId` と型付き提案のJSON文字列 | 対象と改訂が一致すれば `checked`。プレビューで書き込みや承認処理は発生しない |
| `apply-change` | プレビューと同じ提案、接続内で再送に使う `requestId` | ホスト承認とネイティブ読み戻しの後に `applied`、プロジェクト改訂、実値を返す。同じ要求の再送では承認・書き込みを繰り返さない |
| `read-change-receipt` | 同じ `instanceId` と `requestId` | ApplyまたはUndoの確定済み結果。他の対象へ同じIDを送ると `not-found` |
| `undo-change` | `instanceId`、確定後の `projectRevision`、Undo専用の `requestId` | 現在の承認と改訂を照合し、元の値と新しい改訂を返す。応答を受け取れなかった場合は、元の改訂と要求IDを再送して同じ結果を得られる。別対象に有効なUndoがない場合は `no-undo` |

Windowsでは別プロセスのPythonクライアントを参照ホストに接続し、この順序を実VST3・CLAPで照合した。各対象について承認と書き込みはApply・Undoの2回で、元のネイティブ状態も一致した。AUv3用の同じ手順では、ホストが承認の前とクライアント終了後に2台のPCMを比較する。ゲインのアドレスは10進の文字列として往復する。 [パイプによる再現試験](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [AUv3のPCM比較](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

管理対象のクライアントが承認中に終了した場合、参照ホストはその接続の権限を失効させ、終了したプロセスへの応答を送らずに処理を閉じる。実VST3・CLAPの試験では、確定結果やデバイス状態が変更されないことを照合した。

同じチェッカーは `--host-adapter` で別のホスト実行ファイルを起動できる。対象を2台に限定したテスト専用プロジェクトで、カタログ、誤った宛先の拒否、Apply・Undoと再送を検証する。パーセント単位のゲインは、`gain.linearMultiplier` が付いた項目か、開発者が指定した公開IDから特定する。PCMと保存前後の状態はホスト側の観測も使って照合する。 [実行方法](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

JavaScriptの独立した試験ホストは、TypeScript SDKのカタログ・提案検証を使い、改訂、Undo、再送結果を管理する。Pythonの外部チェッカーから異なる公開IDを持つ2台へ変更を送り、ホスト側で適用後とUndo後のFloat32 PCMを照合した。各デバイスへの書き込みは2回だった。この例の処理はソフトウェアゲインで、DAWやネイティブのプラグインは起動しない。 [JavaScriptの試験ホスト](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs)

保存試験では、ホストが試験用JSONへ次の改訂を保存してからApply・Undoの結果を返す。再起動しても保存されたゲインとPCMを再現できる。操作結果の再照会とUndo履歴は接続単位で管理し、以前の接続からは引き継がない。保存失敗時は改訂とゲインを保持する。この例は試験ホストの保存契約で、DAWの保存形式は実装ごとに検証する。 [再起動の再現試験](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

外部アダプターを同じ再起動試験に接続する場合は、チェッカーが渡す `--checkpoint PATH` を専用の保存先として使い、再起動時は `--reopen` を受け付ける。テスト用プロジェクトには公開インスタンス `lead` と `backing` を用意し、初期ゲインを75%と50%に設定する。ゲインの公開IDとプロジェクトID・改訂はカタログから取得する。入力PCMは順に `[0.5, -0.25, 0.125, 0]` と `[-0.5, 0.125, 0, 0.25]` を使う。ホストは実測した4サンプルずつを、標準エラーに `OSTF_PCM ` を付けたJSON行で返す。観測行は `phase`（`open`、`apply-change`、`undo-change`）、`revision`、`pcm`（2台のIDをキーにしたサンプル配列）を含む。存在しない親フォルダーへの保存は試験用の `checkpoint-failed` で表す。保存の内部形式はアダプターに委ねる。

AUv3参照アダプターは、2台とも入力 `[0.5, -0.25, 0.125, -0.5]` を使い、プラグインの状態をOSTFPに格納してSQLiteへ保存する。開き直すたびにProject Syncは新しい識別子と改訂1で開始する。保存の改訂は引き継がれ、前の接続が送った提案は接続先の不一致として拒否する。試験は保存失敗のあとに初期値が残ることと、Undoで直前のOSTFPがバイト単位で戻ることも照合する。 [AUv3の再起動アダプター](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py)

WindowsのVST3・CLAP参照アダプターは同じOSTFP保存経路を使う。`--vst3-clap-fixture` の観測行では、`pcm.lead` はVST3のモノラル1チャンネル、`pcm.backing` はCLAPの左右2チャンネルの配列を受け取る。プローブは先頭サンプルで照合する従来の応答も維持し、`render-pcm` で各チャンネル4サンプルを返す。 [VST3・CLAPの再起動アダプター](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

`--evidence` と `--host-build` を指定した場合は、全工程に通過してから新規JSONへ出力する。結果には5工程の要求・応答、実測PCM、実行ファイルと指定した入力のSHA-256、保存ファイルを終了後に読み取ったSHA-256が入る。ネイティブ参照アダプターは `OSTF_SAVED ` を付けた行でSQLite内のOSTFPの識別情報を報告する。チェッカーはこれを保存ファイル自体の識別情報と区別し、再読込時とUndo後にOSTFPの識別情報が一致することを照合する。ファイル内容や実行コマンド行は証跡に含めない。 [証跡の出力手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

受け取った証跡は `--verify-evidence FILE` で照合できる。ホストを起動せず、記録済みカタログから各変更要求を組み立てて、5工程の要求・応答、改訂、PCM、記録されたOSTFPの識別情報を確認する。元の実行ファイルやモジュールが手元にある場合は、記録と同じラベルを `--identify LABEL FILE` に渡すと実ファイルを照合できる。実行の出所はCIログやホスト側の実行記録と突き合わせる。

### 時刻を指定する操作の公開

現在の参照パイプとMCPの `describe` は、型付きの即時変更を広告する。保存済みのステップ点は対応ホストの保存経路に接続できる。AUv3で確認したオフラインの線形ランプは、ホストが発行したブロックで別の操作として交渉する。カタログの `automate` だけでは、外部クライアントがそのブロックを使えるか、線形ランプを使えるかは決まらない。 [実行時のランプ契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

ホストが時間指定を有効にした接続では、JSONパイプの `read-timed-offer` とMCPの `ostf_read_timed_offer` で、現在の操作名、対象パラメーター、ブロックID、サンプルレートとフレーム数を取得できる。接続に読み取りとオートメーションの両方が許可されたパラメーターだけが返る。同じ接続の `preview-timed-render` と `render-timed` で提案を検査し、ホストが承認して再検査した場合に一度だけオフラインレンダーを実行する。発行先以外の接続、失効済みのブロック、承認中に取り消された権限は拒否する。参照経路は1ブロック分のPCMを返し、実際のDAWの再生と保存済みオートメーションを扱うには個別の接続と検証が必要になる。

| 形式 | 別プロセスのMCPから出力を照合した操作 | 検証範囲 |
| --- | --- | --- |
| VST3 | ステップ | Windows・48 kHz・4フレーム・モノ。フレーム1と3の出力、25%の保持値。 |
| CLAP | ステップ | Windows・48 kHz・4フレーム・ステレオ。両チャンネルのフレーム1と3の出力、25%の保持値。 |
| AUv3 | 線形ランプ | macOS・48 kHz・512フレーム・モノ。承認後のPCM、別インスタンスと再送の拒否。 |
| AAX | 未実装・未検証 | Avidの公開SDK一覧はAAXプラグイン開発とPro Toolsのスクリプト操作を別に案内している。独立ホストへのAAX組み込み条件を裏付ける公開資料は確認できていない。 |

[VST3・CLAPの再現試験](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [AUv3の検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [Avidの公開SDK一覧](https://developer.avid.com/audio/)

MCPのレンダー応答では `audioFormat` からサンプルレート、フレーム数、チャンネル数とPCMの並び順を取得できる。たとえばCLAP参照プラグインは `planar` で、チャンネル0の4サンプルの後にチャンネル1の4サンプルが続く。音声のサンプル数や数値が形式に合わない場合は、ホストがエラーを返す。 [PCM応答の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery)

参照パイプは応答1件を128 KiB未満に制限する。48 kHzのステレオPCMを1秒分返すときは、一時的な音声ID、形式、長さ、SHA-256を返し、同じ接続で16 KiBまでの範囲を順に取得できる。受け手は結合した音声をハッシュで照合できる。レンダー完了後に応答を受け取れなかった場合は、同じ接続から元のブロックIDで音声IDを照会できる。別接続や失効済みIDからの取得は拒否する。範囲読み取りを再送すると同じバイトが返り、レンダーの回数は増えない。 [分割取得と応答回復の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit)

## 5. Portable DSPとの関係

Portable DSPは独立して音声を処理する。ホストは、対応するPortable DSPノードのカタログを独立した対象として公開できる。元のプラグインが利用できない場合は、比較試聴、候補ノード、対応するパラメーターと未移行項目を示し、利用者が選択した場合に別の処理として適用する。元の状態データや参照は保存し、同じ名前や単位で音の同一性を保証しない。元の音を保持する用途では、利用可能なレンダー素材やフリーズ音声も候補になる。 [独立Portable DSP](../sdk/portable-dsp/README.md)

独立したC ABIの固定ゲインをOSTF Toolsの参照ホストにつないだ。Windowsで別プロセスのMCPから実行し、48 kHz・ステレオの48000フレームで、絶対位置1と47997から両チャンネルのゲインが変わることを確認した。元の応答を取り消した後に音声IDを照会し、インターリーブされた768000バイトをSHA-256と照合した。ホスト側アダプターがステップ位置で処理範囲を分け、音声IDを発行する。固定ゲインのC ABIは従来どおり単独で使える。 [MCP再現試験](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [固定ゲインのC ABI例](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gain.py)

線形ランプは、独立したC++例の `GainTimeline` と `GainSmoother` で処理できる。OSTF Toolsの開始フレームは元のゲインを使うため、参照ホストは最初の変化を1フレーム後に渡す。たとえばOSTFのフレーム508から長さ8の指定は、Portable DSPでフレーム509から補間し、516で目標値に到達する。WindowsのMCP試験では、その終了フレームに次のランプが始まるケースを含め、元の応答を取り消した後にステレオ全768000バイトを照合した。 [ランプの独立例](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp)

C ABIでも、既存のC++ `GainSmoother` を保持するストリーム単位のハンドルを提供する。作成時にチャンネル数、最大ブロック幅、最大イベント数を受け取り、音声処理中は事前確保したイベント領域を使う。C ABIはPortable DSPのフレーム規則を使い、OSTFの開始フレームの変換は参照ホストが担当する。Windowsでは旧ライブラリと新ライブラリの両方で既存の固定ゲインを実行し、新ライブラリからランプの追加シンボルを取得できることを確認した。 [C ABIの現行宣言](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

## 6. 移行・実装順

即時ゲインの共通試験では、クライアントが許可された二つのインスタンスを照会し、選んだゲインを25%に変更してUndoする。ネイティブIDへの対応づけは各アダプターが担い、クライアントは公開カタログのIDを要求に使う。別インスタンスに同じ提案を渡すと拒否され、同じ要求の再送は確定済みの結果を返す。この手順をWindowsのVST3・CLAPとmacOSのAUv3で共用する。 [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [共通クライアント試験](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py)

| 段階 | 変更範囲と検証 |
| --- | --- |
| 1. 共通の最小入口 | 既存のParameter Catalog revision 1と型付き提案を使い、照会・合意・即時数値変更・読み戻し・Undoをアダプター型に共通化する。TypeScript/Pythonの同じ要求をWindows実VST3・CLAPに通し、未公開ID、権限不足、古い改訂、値丸め、手動編集との競合、再送とUndoを照合する。低〜中コスト。次は既存のライブ参照例から共通コールバックを抽出できる境界を絞る。 |
| 2. 実装との互換性 | 現在のVST3 Tool IID、提案リビジョン、保存済み自動化とProject Syncの試験を維持する。共通契約のためにCoreやOSTFPを移行する必要はない。ホストのネイティブ状態が保存できる場合は既存のProductionと素材の仕組みを用い、カタログや認可は実行時情報として扱う。 |
| 3. 対応範囲の追加 | 選択肢、真偽値、保存済み点の追加・置換、ブロック内のイベントと状態復元を別の能力として検証する。AUはmacOSの実プラグインで列挙、変更、状態復元、ツリー更新を確認する。AAXはAvidから確認できた条件で設計を判断する。中〜高コスト。 |
| 4. 外部向けの接続 | 同じホスト契約を外部アプリやAIへ公開する任意のアダプターを設計する。MCPやRESTは候補。プロジェクト範囲と操作単位の認可、ユーザー確認、再送、切断後の復旧を検証する。中コスト。 |

段階1の即時ゲインは参照実装がある。次の実装では、既存の `--host-adapter` を使って同じ要求列を独立したDAWの試験用プロジェクトで再現する。対象ともう1台の読み戻し、PCM、変更後の保存と再起動、Undoと再送を比較する。外部DAWから証跡を取るには、そのホストのテスト用アダプターと実行環境が必要になる。段階4のローカルMCPとJSONパイプも参照実装がある。ネットワーク越しの接続を採用する場合は、接続とプロジェクト権限の対応、失効、切断時点ごとの確定結果を別途検証する。

形式ごとに、アダプターとプラグインの組み合わせ、対象OS、対応する操作、読み戻し精度、保存・再読込、実測済みの範囲を記録する。異なるホストで同一プラグインを使う照合と、異なるプラグインで同じ共通手順を使う照合は別の適合試験とする。
