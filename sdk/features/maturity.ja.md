# 機能別の成熟度

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← 機能一覧](README.ja.md) · [対応表](compatibility.ja.md)

<!-- Generated from sdk/features/daw.json, integration.json, maturity.json and tools-access.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[記号の凡例](#legend) · [接続先別の結合状況](#integration) · [DAW機能別のSDK成熟度](#daw) · [機能別の成熟度と根拠](#details)

<a id="status"></a>
## 開発状況の一覧

◎は公開SDKで約束した範囲、または旧クライアントや固定した旧実装と照合した版付きABIに限定します。◆は記載の条件でSDK 1.1.27と比較した記録です。実運用の信頼性は別途確認が必要です。Rは回帰試験の不一致です。

同じ機能でも、保証済みの処理と拡張・制約を別々に判定します。件数は判定範囲ごとの集計です。

**実装・提供状況**  ◎ 安定保証 **6** · ◆ 1.1.27と照合 **10** · ◐ 限定対応 **29** · P プレビュー **50** · △ 実験段階 **34** · E 参照例 **48**

**計画・未対応**  ◇ 計画段階 **2** ([機器・LLMからの解析依頼](#scope-analysis-external) / [複数端末の同期再生](#scope-network-playback)) · × 未対応 **1** ([楽器別ステム分離](#scope-stems))

**検証・保証の制限**  ? 未検証 **16** ([DAWでの音符追跡表示](#scope-playback-verification) / [実機スキャン・DAW連携](#scope-recognition-verification) / [文章から1曲分の完成音源を生成](#scope-gen-full-song) / [外部AI・実DAWへの編曲接続](#scope-arrangement-verification) / [伴奏のDAW再生・聴感評価](#scope-groove-verification) / [音程編集の聴感評価](#scope-audition-verification) / [歌詞から読みと発音を自動生成](#scope-singing-auto-pronunciation) / [歌詞の聞き取りやすさ・自然さ](#scope-singing-quality) / [外部MIDI機器からの入力](#scope-midi-device) / [外部オーディオ機器からの多チャンネル録音](#scope-audio-device) / [自動ノイズ低減と音声出力](#scope-noise-reduction) / [歌声から歌詞を自動抽出](#scope-singing-transcription) / [独立DAWでの同期検証](#scope-sync-daw) / [AUv2ホスト](#scope-auv2) / [別端末間の共同編集](#scope-network-devices) / [歌声編集ソフトでの再生](#scope-vocal-editor-check)) · ! 保証なし **3** ([Rustクレート・コンパイラーABI](#scope-rust-abi) / [Keys・実時間の処理期限](#scope-keys-deadline) / [DSP・実時間再生の処理期限](#scope-dsp-realtime))

**役割・仕様の境界**  H ホスト担当 **5** · — 対象外 **2** ([PCM照合と聴感品質](#scope-pcm-quality) / [AAXアダプター](#scope-aax))

<a id="integration"></a>
## 接続先別の結合状況

[ファイル変換](#area-conversion) · [スコア・プロジェクト](#area-files) · [ピアノロール・MIDI編集](#area-midi-editing) · [記譜・楽譜編集](#area-notation) · [音楽生成・コードと各パート](#area-arrangement) · [複数小節の編曲とリズム](#area-composition) · [既存の演奏を残した部分再生成](#area-regeneration) · [生成案の比較・試聴・採用](#area-generation-review) · [再生制御・テンポ・拍子](#area-transport) · [音源・DSP](#area-sound) · [音程・音声編集](#area-pitch) · [歌声合成・発音と配役](#area-voice) · [歌い方の調整と聴感評価](#area-voice-expression) · [歌声のホスト連携・再生・再合成](#area-voice-host) · [音声解析・発音位置・音高・テンポ・文字起こし](#area-analysis) · [ノイズの点検と低減](#area-noise) · [音源分離とWAV書き出し](#area-separation) · [Tools・探索と機能交渉](#area-tools) · [Tools・スコア編集と保存](#area-score-tools) · [Tools・プロジェクト同期](#area-project-sync) · [Tools・プラグイン操作](#area-plugin-control) · [プラグイン形式別の接続](#area-plugin-formats) · [ネットワークと共同制作](#area-network)

- **DAW · D 開発版 (24)**　[コード・スケール解析](#scope-theory) · [OSTF Lite](#scope-lite) · [OSTFPのスコア取出・格納](#scope-package-conversion) · [スコアとMIDIの相互変換 · SMF 0/1](#scope-score-midi) · [ChordPro書き出し](#scope-chordpro) · [ステレオ音声書き出し · 7形式](#scope-rendered-audio) · [音声素材の相互変換 · WAV、AIFF、FLAC](#scope-pcm-exchange) · [MIDIイベント相互変換 · SMF 0/1](#scope-midi-events) · [DAWproject相互変換](#scope-exchange-dawproject) · [MusicXML相互変換](#scope-musicxml-roundtrip) · [MusicXML 4.0・部分取込](#scope-musicxml) · [圧縮MXL相互変換](#scope-mxl) · [楽譜PDF書出 · OSTF → PDF](#scope-pdf-export) · [Coreのテンポ・拍子マップ](#scope-core-tempo-meter-map) · [オフライン直列DSP](#scope-serial) · [オフライン音程処理](#scope-pitch) · [音声のワープ処理](#scope-warp-render) · [外部歌声エンジン連携](#scope-singing-host) · [実DAW・プラグイン・実時間再生](#scope-singing-host-verification) · [歌声プロジェクト相互変換 · SVP](#scope-exchange-svp) · [歌声プロジェクト相互変換 · VSQX](#scope-exchange-vsqx) · [歌声プロジェクト相互変換 · USTX](#scope-exchange-ustx) · [オーディオクリップのトリミング・移動](#scope-native-audio-region-edit) · [反復ごとのオーディオComp選択](#scope-audio-visit-comp-selection)
- **DAW · ● 接続 (6)**　[スコア・プロジェクト入出力](#scope-score-io) · [プラグインの探索・ロード](#scope-tools-runtime) · [選択音符のベロシティ編集](#scope-tool-velocity) · [音符の分割](#scope-tool-split) · [スケールの追加](#scope-tool-scale) · [VST3ホスト](#scope-hosts)
- **DAW · ✓ 実測 (4)**　[正弦波音源](#scope-sine) · [Portable DSPブロック処理](#scope-dsp) · [フィルター・EQ](#scope-filters) · [コンプレッサー・リミッター](#scope-dynamics)
- **プラグイン · T 試験ホスト (21)**　[OSTF Synth・CLAP音源](#scope-instrument-clap) · [プラグインの探索・ロード](#scope-tools-runtime) · [選択音符のベロシティ編集](#scope-tool-velocity) · [音符の分割](#scope-tool-split) · [スケールの追加](#scope-tool-scale) · [Project Sync・変更通知](#scope-sync-view) · [プラグインのパラメーター取得](#scope-param-list) · [パラメーターの即時変更](#scope-param-write) · [値・項目名の変更通知](#scope-param-notify) · [ブロック内の自動制御](#scope-param-block) · [自動制御点の追加・変更・削除](#scope-param-points) · [複数インスタンスの個別操作](#scope-param-pair) · [プラグイン状態の保存・復元](#scope-param-state) · [エフェクト順の確認・並べ替え](#scope-chain-order) · [エフェクトの挿入](#scope-chain-add) · [エフェクトの削除](#scope-chain-remove) · [機器の差し替え・欠落時の復旧](#scope-chain-replace) · [外部アプリからの操作](#scope-tools-client) · [VST3ホスト](#scope-hosts) · [CLAPホスト](#scope-clap) · [AUv3ホスト](#scope-au)
- **プラグイン · ✓ 実測 (4)**　[正弦波音源](#scope-sine) · [Portable DSPブロック処理](#scope-dsp) · [フィルター・EQ](#scope-filters) · [コンプレッサー・リミッター](#scope-dynamics)
- **プラグイン · D 開発版 (2)**　[外部歌声エンジン連携](#scope-singing-host) · [実DAW・プラグイン・実時間再生](#scope-singing-host-verification)
- **外部デバイス · ◇ 計画中 (18)**　[OSTFPのスコア取出・格納](#scope-package-conversion) · [スコアとMIDIの相互変換 · SMF 0/1](#scope-score-midi) · [ChordPro書き出し](#scope-chordpro) · [ステレオ音声書き出し · 7形式](#scope-rendered-audio) · [音声素材の相互変換 · WAV、AIFF、FLAC](#scope-pcm-exchange) · [MIDIイベント相互変換 · SMF 0/1](#scope-midi-events) · [DAWproject相互変換](#scope-exchange-dawproject) · [MusicXML相互変換](#scope-musicxml-roundtrip) · [MusicXML 4.0・部分取込](#scope-musicxml) · [圧縮MXL相互変換](#scope-mxl) · [MusicXML 4.0 · Python CLI書出](#scope-xml-export) · [楽譜認識 · PDF / PNG → OSTF](#scope-recognition) · [楽譜PDF書出 · OSTF → PDF](#scope-pdf-export) · [歌声プロジェクト相互変換 · SVP](#scope-exchange-svp) · [歌声プロジェクト相互変換 · VSQX](#scope-exchange-vsqx) · [歌声プロジェクト相互変換 · VPR](#scope-exchange-vpr) · [歌声プロジェクト相互変換 · USTX](#scope-exchange-ustx) · [VSQ / UST](#scope-legacy-vocal-files)
- **外部デバイス · O OS出力 (8)**　[Keys・ブロック音声合成](#scope-keys) · [Keys・実時間の処理期限](#scope-keys-deadline) · [Portable DSP・ネイティブC ABI](#scope-native-dsp) · [DSP・実時間再生の処理期限](#scope-dsp-realtime) · [Portable DSPブロック処理](#scope-dsp) · [コンプレッサー・リミッター](#scope-dynamics) · [ステレオディレイ](#scope-delay) · [ラウドネス・スペクトル計測](#scope-meters)

- 下の機能別表で接続先を横に比較できます。リンクは根拠です。判定は記録のある処理と環境に限ります。
- **実測**は実際のDAWで処理を確認。**接続**は公開アプリのコード、**開発版**は開発版のソースや試験記録で接続を確認。**試験ホスト**はプラグインの読込や処理を参照環境で確認した段階です。
- **OS出力**はWindowsのWASAPI経路での測定です。無音試験を含みます。外部機器の型番別動作、マイク入力、MIDI実機接続、処理期限は別途確認が必要です。
- **部品あり**は組み込める処理、**例のみ**は試作の出発点、**ファイル**はデータ交換までです。**要実装**はホストの担当、**未確認**は根拠不足、**非対応**は現行経路なし、**—** はその接続を評価する対象外です。
- 実測例は正弦波音源のVST3、ゲイン・フィルターのCLAP、コンプレッサーのサイドチェインです。プラグイン欄にはホスト側からの利用も含みます。全形式・全設定の保証はありません。

<a id="daw"></a>
## DAW機能別のSDK成熟度

判定は各行に示すSDKの処理に限ります。ホスト側で用意する処理も併記します。開発状況の集計にはこの表を重ねて数えません。

[ピアノロール・MIDI編集](#area-midi-editing) · [リズムのクオンタイズ](#scope-quantize)

[記号の凡例](#legend) · **判&#8288;定**　**◎** 安定保証 · **◆** 1.1.27と照合 · **◐** 限定対応 · **P** プレビュー · **△** 実験段階 · **E** 参照例 · **H** ホスト担当

**DAW / PLG / EXT**　**✓** 実測 · **●** 接続 · **D** 開発版 · **T** 試験ホスト · **O** OS出力 · **A** 部品あり · **E** 例のみ · **H** 要実装 · **?** 未確認 · **◇** 計画中 · **—** 非該当

**Tools**　**✓** 変更提案可 · **◐** 一部操作可 · **H** ホスト担当 · **?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [OSTFPの読込・保存](#scope-score-io) | **◎** | [●](../../docs/STUDIO_INTEGRATION.ja.md#ostfp) | ? | — | ? | **SDK**　対応するスコアとプロジェクトを開き、原本を保持してスコアをパッケージ化。<br>**ホスト**　ファイル選択・自動保存 |
| [再生・停止・ループ（フレーム制御）](#scope-transport-frame-control) | **◐** | A | ? | — | ? | **SDK**　Pythonで再生・停止・シーク・ループの読み出し区間を計算。<br>**ホスト**　実機の音声時計と音源・DSPの状態復元 |
| [マルチトラック録音](../../examples/sdk/effects-host/FEATURES.tsv) | **H** | H | ? | ? | H | **SDK**　WASAPI例の検証は出力側。多入力録音の提供は未確認。<br>**ホスト**　入力機器、録音待機、モニター、ディスク書込 |
| [MIDIリアルタイム録音](../reference/python/score.md#read_core_midi_event_window) | **H** | H | ? | ? | H | **SDK**　Coreに保存済みのイベントを参照。実機入力の収録は未確認。<br>**ホスト**　MIDIポート、時刻記録、遅延補正 |
| [MIDIファイル交換](#scope-score-midi) | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | **SDK**　SDKワーカーでCoreの音符とPPQ方式のSMF 0/1を相互変換。<br>**ホスト**　トラックの割当と欠落の確認 |
| [テンポ・拍子マップ](#scope-core-tempo-meter-map) | **◐** | [D](../../docs/STUDIO_INTEGRATION.ja.md#studio-b) | ? | — | ? | **SDK**　Coreに保存した全テンポ点・拍子点を参照し、Source Tickと音声フレームを換算。<br>**ホスト**　メトロノーム、外部クロック、実機再生 |
| [オーディオクリップ編集（トリミング・移動）](#scope-native-audio-region-edit) | **◐** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | ? | — | ? | **SDK**　デバイスのないOSTFPで、元のWAVを保って素材範囲のトリミングと曲上の移動を候補化。<br>**ホスト**　波形表示、クロスフェード編集、確定とUndo |
| [テイク選択・コンピング（反復ごとの選択）](#scope-audio-visit-comp-selection) | **◐** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | ? | — | ? | **SDK**　反復の1回だけ既存Compまたは無音に変更し、解除で既定の選択に戻す。他の反復と素材は保持。<br>**ホスト**　テイク収録、聴き比べ、新しいCompの作成 |
| [録音のタイムストレッチ・ワープ](#scope-warp-render) | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | ? | — | ? | **SDK**　DAWprojectのクリップを音程を保って伸縮し、別ファイルに書き出します。<br>**ホスト**　実時間再生とワープマーカー編集 |
| [モノ音声のオフライン移調](#scope-pitch) | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | A | ◇ | ? | **SDK**　音程処理ABIでモノPCM16をレンダリング。<br>**ホスト**　区間選択と音高データの準備 |
| [取り消し・やり直し](#scope-arrangement) | **E** | E | ? | — | [H](#scope-tool-save) | **SDK**　SQLite例で再起動後も編曲案の履歴を復元。<br>**ホスト**　各エディターを横断する履歴管理 |
| [鍵盤音源の合成](#scope-keys) | **◎** | A | A | [O](effects.ja.md#keys) | ? | **SDK**　Windows x64のKeys ABI 1で音声ブロック生成と状態復元。<br>**ホスト**　MIDI配信と出力期限の管理 |
| [サンプラー・ドラムパッド](#scope-native-package) | **H** | H | ? | — | H | **SDK**　パッケージ素材は取得可能。汎用サンプラーの提供は未確認。<br>**ホスト**　鍵域、強弱別の音色切替、発音管理 |
| [チャンネルミキサー](#scope-dsp) | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　ブロック単位のゲイン処理と音量変化の平滑化。<br>**ホスト**　トラックの加算、パン則、ソロ・ミュート |
| [バス・センド・サイドチェイン](#scope-dynamics) | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　直列DSPのコンプレッサーに外部検出信号を入力可能。<br>**ホスト**　バス経路、リターン、遅延補正 |
| [直列インサート処理](#scope-serial) | **◆** | [D](../../docs/STUDIO_INTEGRATION.ja.md#dsp) | ? | — | ? | **SDK**　Portable DSP 1.0.0の初期状態からのモノ・ステレオ直列処理をオフラインで照合。<br>**ホスト**　処理順の指定とバッファ供給 |
| [パラメーターの自動制御](#scope-param-points) | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | [✓](#scope-param-points) | **SDK**　OSTFPの指定Tickでデバイスの段階的な制御点を編集。<br>**ホスト**　操作の記録、曲線補間、再生時の反映 |
| [外部プラグイン利用](#scope-tools-runtime) | **△** | [●](../../docs/STUDIO_INTEGRATION.ja.md#tools) | [T](compatibility.ja.md#hosts) | — | [◐](#scope-param-list) | **SDK**　参照ホストでVST3・CLAP・AUv3の一部構成を検証。<br>**ホスト**　スキャン、障害隔離、製品別の互換検証 |
| [ラウドネス・周波数分析](#scope-meters) | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　C++17のメーターで入力サンプルを計測。<br>**ホスト**　計測位置の指定とメーター表示 |
| [トラックのフリーズ](../reference/python/archive.md#stage_draft_track_freeze) | **△** | A | ? | — | ? | **SDK**　草案APIで検証済みの音声と元の素材を保存。<br>**ホスト**　トラックの音声生成、再生元の切替 |
| [ミックスダウン・WAV書出](compatibility.ja.md#formats) | **E** | E | ? | — | ? | **SDK**　直列DSPでPCMを生成。WAV保存はオフライン例で確認。<br>**ホスト**　全トラックの描画、バス合成、残響末尾処理、符号化 |
| [ステム書き出し](#scope-vocals) | **E** | E | ? | — | ? | **SDK**　NodeとC#の例で合成歌声2パートを個別に受け渡し。<br>**ホスト**　任意のトラック・バス選択と一括書出 |
| [ネットワークと共同制作](#scope-network-standalone) | **E** | E | ? | ? | ? | **SDK**　WAVの差し替え案を承認し、相互TLSで送信して確定済みのプロジェクトを書き出します。<br>**ホスト**　利用者登録、証明書の発行・失効、別端末間の信頼設定はホストが担当します。 |
| [プロジェクト間の音符交換](#scope-exchange-dawproject) | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | **SDK**　開発版Python CLIでDAWprojectの音符・ベロシティと、別途導入するLibreSVIPによる歌声6形式の音符・歌詞を相互変換。<br>**ホスト**　欠落の確認、受け側製品での検証 |
| [歌手の割当と歌声の再現](#scope-voice-binding) | **E** | E | ? | — | ? | **SDK**　2声のIPA例で、声部別の再合成と検証済み保存WAVの再生を確認。<br>**ホスト**　配役、声フォント管理、再生方法の選択 |

<a id="details"></a>
## 機能別の成熟度と根拠

機能名から根拠や詳細を確認できます。判定は記載したインターフェースと環境に限ります。 機械支援で作成した資料です。

[ファイル変換](#area-conversion) · [スコア・プロジェクト](#area-files) · [ピアノロール・MIDI編集](#area-midi-editing) · [記譜・楽譜編集](#area-notation) · [音楽生成・コードと各パート](#area-arrangement) · [複数小節の編曲とリズム](#area-composition) · [既存の演奏を残した部分再生成](#area-regeneration) · [生成案の比較・試聴・採用](#area-generation-review) · [再生制御・テンポ・拍子](#area-transport) · [音源・DSP](#area-sound) · [音程・音声編集](#area-pitch) · [歌声合成・発音と配役](#area-voice) · [歌い方の調整と聴感評価](#area-voice-expression) · [歌声のホスト連携・再生・再合成](#area-voice-host) · [音声解析・発音位置・音高・テンポ・文字起こし](#area-analysis) · [ノイズの点検と低減](#area-noise) · [音源分離とWAV書き出し](#area-separation) · [Tools・探索と機能交渉](#area-tools) · [Tools・スコア編集と保存](#area-score-tools) · [Tools・プロジェクト同期](#area-project-sync) · [Tools・プラグイン操作](#area-plugin-control) · [プラグイン形式別の接続](#area-plugin-formats) · [ネットワークと共同制作](#area-network)

<a id="legend"></a>
### 記号の凡例

**判定（成熟度）**

**◎** 安定保証 · **◆** 1.1.27と照合 · **R** 試験不一致 · **◐** 限定対応 · **P** プレビュー · **C** 候補版 · **△** 実験段階 · **E** 参照例 · **◇** 計画段階 · **×** 未対応 · **?** 未検証 · **!** 保証なし · **H** ホスト担当 · **—** 対象外

**結合状況**　DAW · PLG = プラグイン · EXT = 外部デバイス

**✓** 実測 · **●** 接続 · **D** 開発版 · **T** 試験ホスト · **O** OS出力 · **A** 部品あり · **E** 例のみ · **F** ファイル · **H** 要実装 · **?** 未確認 · **◇** 計画中 · **×** 非対応 · **—** 非該当

**OSTF Tools**　**✓** 変更提案可 · **◐** 一部操作可 · **E** 参照例のみ · **H** ホスト担当 · **?** 経路未確認 · **×** 利用不可 · **—** 対象外

Tools 列は OSTF Tool からホストに依頼できる範囲です。操作の合意と権限が必要で、変更の採否はホストが決めます。SDKのAPIだけが確認できる場合は「?」、Tools自体の仕組みは「—」です。

リンク付きの記号から確認記録を開けます。

- 安定保証は記載した入力とインターフェースの互換性に限ります。限定対応は実装済みの拡張、プレビューは変更の可能性がある機能、候補版は評価用の配布物です。
- 実験段階は試作、参照例はサンプルで確認した範囲です。計画段階は計画が明記されたもの、未対応は条件を満たす実装がないものです。
- 未検証は確認記録がない状態です。保証なしは、測定結果があっても処理期限などを約束していない状態です。ホスト担当と仕様上の対象外は開発の残件に含めません。

<a id="area-conversion"></a>
## ファイル変換

[◇ 外部機器・LLMからホスト経由で変換を依頼する設計案（未実装）](../../examples/sdk/external-conversion.md#plan.ja)

[記号の凡例](#legend) · **判&#8288;定**　**◎** 安定保証 · **P** プレビュー · **△** 実験段階 · **?** 未検証

**DAW / PLG / EXT**　**D** 開発版 · **F** ファイル · **?** 未確認 · **◇** 計画中 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [OSTFPのスコア取出・格納](../../examples/sdk/conversion-host/README.md#packaged.ja)<a id="scope-package-conversion"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64のC++20例。1.4・2.0はスコア単体で往復。1.1・1.2計17件からスコアをバイト単位で復元。セッションは対象外、Studio開発版で変換確認。 5 MiB確認。 |
| [スコアとMIDIの相互変換 · SMF 0/1](../../examples/sdk/conversion-host/README.md#score-midi.ja)<a id="scope-score-midi"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64 C++20。SMF 0/1とOSTFP 1.2・2.0を往復。FIFOで8トラック1914音を照合。小節調整、再発音、単一トラック、コンプ選択、テンポ・拍子のみの書出、曲末計算・延長、ランニングステータス。チャンネル1・7を分離し、コード2件を保って再結合。同時発音は等長に限定。 |
| [ChordPro書き出し](../../examples/sdk/conversion-host/README.md#chordpro.ja)<a id="scope-chordpro"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64のC++20例でコード55件、主歌詞32フレーズを出力。Core 6とOSTFP 2で編集中と保存済みのフレーズ、歌詞8単位、読みが一致。拍子・テンポは冒頭のみ。GUI未検証。 |
| [ステレオ音声書き出し · 7形式](../../examples/sdk/conversion-host/README.md#render.ja)<a id="scope-rendered-audio"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64 · C++20 · PyAV 16.0.1 · WAV/AIFF/FLAC/Vorbis/Opus/MP3/AAC. 4801フレームの再生長を確認。AAC復号末尾319フレームを報告。ミックスはホスト側。Studio開発版で書出確認。 |
| [音声素材の相互変換 · WAV、AIFF、FLAC](../../examples/sdk/conversion-host/README.md#pcm.ja)<a id="scope-pcm-exchange"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64のC++20例。SoundFile 0.13.1でPCM16・24の全6方向のサンプルが一致。4 MiB制限。ミックス処理は対象外。Studio開発版で変換確認。 大容量設定で16 MiB。 |
| [MIDIイベント相互変換 · SMF 0/1](../../examples/sdk/conversion-host/README.md#midi.ja)<a id="scope-midi-events"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64 C++20、960 PPQ。SMF 0/1で絶対tick、テンポ、拍子、歌詞、制御情報を往復。5 MiB確認。編集中の音符一覧からSMF 1単一トラックを書出。同音再発音の順序を照合。音符・イベントのJSONを識別。読込時の発音対応付けはホスト側。SMPTE非対応。 |
| [DAWproject相互変換](conversion.ja.md#dawproject)<a id="scope-exchange-dawproject"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64 · OSTFP 1.2・2.0で録音・音符・ミックス往復。コンプ選択、空トラック分配、拍秒混在・秒曲線・空クリップ。共有WAV・親子の再生範囲・伸縮点・先行音・終端越え・録音ループ終点、子レーンのパン・音量、センド・ドラムに対応。混在パン直線化・末尾延長・ループPCM24化は任意。Core 5.2・6.0とOSTFPからミックス・音符ループ出力。256区間。DAW未検証。 |
| [MusicXML相互変換](conversion.ja.md#musicxml-io)<a id="scope-musicxml-roundtrip"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64・C++20。XML／MXLとOSTFP 1.2・2.0を往復。トラック別譜面・版・原本照合。移調38例、長短調30通り、実音・記譜音のコード、運指、弦・フレット。旋律と打楽器の混在・拍途中の8分音符・第10チャンネル・×符頭。 1～2声のTAB併記譜と三和音を調弦レポート付きで往復。字下げも照合。960 PPQの音符・休符188個とカポ省略を照合。 パート別ch 1～16。 |
| [MusicXML 4.0・部分取込](conversion.ja.md#musicxml-import)<a id="scope-musicxml"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.ja.md#musicxml) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | 非圧縮データから冒頭テンポをCoreへ、小節対応表を使う有限反復1組をCoreまたはOSTFPへ取り込みます。 [SDK 1.0 · musicxml-opening-tempo / musicxml-repeat](../../docs/releases/SDK-1.1.27.md) · [検証](../python/tests/test_bytes.py) |
| [圧縮MXL相互変換](conversion.ja.md#musicxml-io)<a id="scope-mxl"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Python CLI。1 MiB以内の単一楽譜。格納先とCRCを検査し、合唱・合奏・ピアノ・休符・和音の5例で往復を確認。 連桁の再照合を確認。 C++20 · XML/MXL · 未記載時のみ指定BPMを補完 |
| [MusicXML 4.0 · Python CLI書出](../../examples/sdk/musicxml-playback/export.md#export.ja)<a id="scope-xml-export"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | 開発版Python CLI · Windows x64。XSDとVerovio 5.6.0で連符118通り・休符の弱起46通りを確認。MXL、運指、弦・フレット、打楽器1段を往復。DAW・音声未検証。 1～2声のTAB併記譜と三和音を調弦レポート付きで往復。 |
| [楽譜認識 · PDF / PNG → OSTF](conversion.ja.md#recognition)<a id="scope-recognition"></a> | **△** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | 指定のPDF・PNGの確認済み認識結果からスコア候補を生成。音符ID・音高・発音区間を再読込で照合し、承認内容の一致を確認。 |
| [楽譜PDF書出 · OSTF → PDF](conversion.ja.md#pdf-export)<a id="scope-pdf-export"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64・C++20、ReportLab 4.4.10。Core 6・OSTFP 1.2/2.0の採用譜面。ト音記号1～2声または打楽器1声。3/4・4/4、1～64小節。和音・TAB・タイ・運指・歌詞。打楽器は×符頭、隣接符頭、16分音符・休符、混合連桁、連桁付きの同時打ちに対応。GUI未検証。 |
| [実機スキャン・DAW連携](conversion.ja.md#recognition)<a id="scope-recognition-verification"></a> | **?** | ? | ? | ? | ? | 付属ファイルと模擬スキャンで確認。実機スキャナーとDAWの接続は未検証です。 |
| [歌声プロジェクト相互変換 · SVP](conversion.ja.md#svp)<a id="scope-exchange-svp"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64・SVP 113。主旋律194音とコーラス10音を往復。8192声部で順序、音高、発音区間、歌詞、IDを照合。反復、コンプ選択、編集中の歌声分類と表示名に対応。調声対象外。編集ソフト未検証。100は書出のみ。 時刻を丸める前に重なりを判定。 声が未指定の音符は保持・除外・停止を選択。 無効クリップ・切り替え音をまたぐ歌詞に対応。 先行音・コンプ終端越え、OSTFP照合。 |
| [歌声プロジェクト相互変換 · VSQX](conversion.ja.md#vsqx)<a id="scope-exchange-vsqx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64・VSQX 4。主旋律194音とコーラス10音を往復。16声部で順序、音高、発音区間、歌詞、IDを照合。反復、コンプ選択、編集中の歌声分類と表示名に対応。調声対象外。編集ソフト未検証。長い日本語IDも確認。 時刻を丸める前に重なりを判定。 声が未指定の音符は保持・除外・停止を選択。 無効クリップ・切り替え音をまたぐ歌詞に対応。 先行音・コンプ終端越え、OSTFP照合。 |
| [歌声プロジェクト相互変換 · VPR](conversion.ja.md#vpr)<a id="scope-exchange-vpr"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | 開発版Python CLI＋LibreSVIP 2.9.3。3声24音の音高・発音区間・歌詞を再照合。4形式間の直接変換12方向を確認。空の名前は再生成。 |
| [歌声プロジェクト相互変換 · USTX](conversion.ja.md#ustx)<a id="scope-exchange-ustx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | Windows x64・USTX 0.6。主旋律194音とコーラス10音を往復。8192声部で順序、音高、発音区間、歌詞、IDを照合。反復、コンプ選択、編集中の歌声分類と表示名に対応。調声対象外。編集ソフト未検証。 時刻を丸める前に重なりを判定。 声が未指定の音符は保持・除外・停止を選択。 無効クリップ・切り替え音をまたぐ歌詞に対応。 先行音・コンプ終端越え、OSTFP照合。 |
| [VSQ / UST](../../examples/sdk/vocal-cli.md#guide.ja)<a id="scope-legacy-vocal-files"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.ja) | ? | 開発版Python CLI。Shift_JISのかな歌詞でVSQは3声24音、USTは単声8音。6形式間の直接変換は単声で全30方向を確認。 |
| [歌声編集ソフトでの再生](../../examples/sdk/note-exchange.md#guide.ja)<a id="scope-vocal-editor-check"></a> | **?** | ? | ? | — | ? | 再読込で照合したのは音符データです。変換先の製品での読込と歌声合成は未検証です。 |

<a id="area-files"></a>
## スコア・プロジェクト

[記号の凡例](#legend) · **判&#8288;定**　**◎** 安定保証 · **◆** 1.1.27と照合 · **◐** 限定対応 · **E** 参照例 · **?** 未検証 · **!** 保証なし · **H** ホスト担当 · **—** 対象外

**DAW / PLG / EXT**　**●** 接続 · **D** 開発版 · **A** 部品あり · **H** 要実装 · **?** 未確認 · **—** 非該当

**Tools**　**H** ホスト担当 · **?** 経路未確認 · **—** 対象外

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [スコア・プロジェクト入出力](../SCOPE.json)<a id="scope-score-io"></a> | **◎** | [●](../../docs/STUDIO_INTEGRATION.ja.md#ostfp) | ? | — | ? | TypeScript・Pythonで対応版のCore・OSTFPを開き、原本を保持してスコアをパッケージ化する範囲です。重複指定の診断は別行で判定します。 [SDK 1.0 · project-byte-preservation](../../docs/releases/SDK-1.1.27.md) · [検証](../python/tests/test_bytes.py) |
| [Manifestの重複指定の診断](../PROJECT_BINDING_DIAGNOSTICS.ja.md)<a id="scope-manifest-duplicate-diagnostic"></a> | **◎** | A | ? | — | ? | Windows の Python・JavaScript で重複時のコードと位置が SDK 1.1.27 と一致。TypeScript は失敗時に対象リソースも示し、原本を保持。 [OSTFP · duplicate binding diagnostic](../PROJECT_BINDING_DIAGNOSTICS.ja.md) · [検証](../python/tests/test_bytes.py) |
| [Package C・読込前検査](../FEATURES.tsv)<a id="scope-native-package"></a> | **◐** | A | ? | — | ? | ABI 1で原本と指定素材を照合し、検証済みのスコア概要を取得できます。 |
| [Package C・詳細レポート](../SCOPE.json)<a id="scope-package-report"></a> | **◐** | A | ? | — | ? | ABI 1で操作ごとの可否、照合済み外部素材、確認できた代替音声の参照を返します。実際の再生は別途確認します。 |
| [OSTFP読込（C++）](../cpp/README.md#ostfp-stable-reading)<a id="scope-native-package-languages"></a> | **◐** | A | ? | — | ? | C++17で対応する版の組合せのZIP32を検証し、スコアを読みます。ASCIIパスの読込専用ソース契約です。 |
| [Rust・OSTFP読込](../rust/README.md)<a id="scope-rust"></a> | **◐** | A | ? | — | ? | 対応する版の組合せで、ASCIIパスのZIP32を読むソース互換性を確認しました。 |
| [Rust・バイナリ互換性（Package C経由）](../../examples/sdk/package-c-rust/README.md)<a id="scope-rust-package-c-binary"></a> | **E** | A | ? | — | ? | Windows x64で、対応するPackage C ABI 1のDLLを差し替えても、同じRust実行ファイルでOSTFPの読込前確認ができます。 |
| [Rustクレート・コンパイラーABI](../rust/README.md#package-c-binary-boundary)<a id="scope-rust-abi"></a> | **!** | — | — | — | ? | Rust 1.85.1と1.86.0は相手の .rlib を拒否します。クレートを同じ版で再ビルドするか、検証済みのDLLのC ABIを使います。 |
| [Rust製ライブラリ・差し替え可能なスコア読込](../rust/score-c-abi/README.md)<a id="scope-rust-score-c-abi"></a> | **◎** | A | ? | — | ? | 単体Coreスコアの曲名取得用C ABI v1は安定。Windows x64 / Linux x64で、固定した旧実装とRust 1.85.1・1.86.0のビルドを独立したCクライアントで検証しました。 [Rust · Score C ABI v1](../rust/score-c-abi/README.md) · [検証](../rust/score-c-abi/check_toolchains.py) |
| [OSTF Lite](../reference/README.ja.md#lite-stable-scope)<a id="scope-lite"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-files) | ? | — | ? | TypeScript・JavaScript・PythonでLite 1.0からCoreへの展開と、対応範囲内のCore・OSTFPからLiteへの変換を保証します。保存前に省略の報告を確認できます。 [SDK 1.0 · bounded-lite-conversion](../../docs/releases/SDK-1.1.27.md) · [検証](../typescript/tests/bytes.test.mjs) |
| [Liteの音符範囲参照](../API_REFERENCE.md#read-a-lite-note-window)<a id="scope-lite-window"></a> | **◆** | A | ? | — | ? | TypeScript・JavaScript・Pythonで、Lite 1.0.0の半開区間に重なる音符を、開始・終了Tickを保って読み取れます。 |
| [OSTFP内のプラグイン状態](../typescript/FEATURES.tsv)<a id="scope-plugin-state"></a> | **◆** | A | A | — | ? | 単独で紐付けたローカルのVST3・CLAP・AU状態を差し替え、再読込できます。 |
| [復元前の条件確認](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-restore"></a> | **◆** | A | A | — | ? | 原本・デバイス・レンダラー・保存状態を照合し、blocked または requires-check とその理由を返します。 |
| [実機での状態復元・再生](../SCOPE.json)<a id="scope-restore-host"></a> | **H** | H | H | — | H | ホストがプラグインをロードし、状態を適用して再読込や再生を確認します。事前検査だけでは復元の成否は分かりません。 |
| [PCM照合](../typescript/FEATURES.tsv)<a id="scope-pcm"></a> | **◆** | A | ? | — | ? | TypeScript・JavaScript・Pythonで、保存済みの照合記録、素材の同一性、OSTFP内外の参照元を確認できます。 |
| [PCM照合と聴感品質](../SCOPE.json)<a id="scope-pcm-quality"></a> | **—** | — | — | — | — | 保存済みの証拠を照合する契約に、音質の評価やPCMの再計算は含みません。 |
| [外部MIDI機器からの入力](maturity.ja.md#daw)<a id="scope-midi-device"></a> | **?** | H | ? | ? | ? | SMF変換やホストが送るノートイベントの試験では、実機ポートの接続、入力時刻、演奏の収録は確認できません。 |

<a id="area-midi-editing"></a>
## ピアノロール・MIDI編集

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **P** プレビュー

**DAW / PLG / EXT**　**●** 接続 · **T** 試験ホスト · **A** 部品あり · **E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**✓** 変更提案可 · **◐** 一部操作可 · **—** 対象外

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [選択音符のベロシティ編集](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-velocity"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.ja.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#compare-score-edits) | SDK 1.xのPython・TypeScriptで改訂1を検証。1クリップの直下にある音符の選択IDと元値を照合し、発音ベロシティ1～127を一括反映。変更しないスコア部分はバイト単位で保持します。 |
| [音符の分割](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)<a id="scope-tool-split"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.ja.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | SDK 1.xのPython・TypeScriptで改訂1を検証。1クリップ直下の選択音符を元の発音区間内で分割します。音高・有効状態・先頭のIDを保ち、後続のIDはホストが割り当てます。 |
| [ピアノロール・ノート範囲参照](../reference/python/score.md#read_core_note_window)<a id="scope-piano-roll-note-read"></a> | **◐** | A | ? | — | [◐](#scope-midi-tool-value-transport) | Pythonで範囲に重なるCore 6ノートの音高と元の発音区間を参照します。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [空のクリップへのノート入力](../reference/python/score.md#stage_core_note_placements)<a id="scope-piano-roll-note-place"></a> | **◐** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Pythonで空の有効なメロディークリップ1つに重ならないノートを入力できます。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [コントロールチェンジ（CC）](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-cc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | PythonでCoreの保存済みイベントを参照し、value 0–127 の変更候補を作成。Windowsの画面なし参照例で保存・再読込・Undoを検証。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [プログラムチェンジ（PC）](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-pc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | PythonでCoreの保存済みイベントを参照し、program 0–127 の変更候補を作成。Windowsの画面なし参照例で保存・再読込・Undoを検証。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [ピッチベンド](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-bend"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | PythonでCoreの保存済みイベントを参照し、value14 0–16383 の変更候補を作成。Windowsの画面なし参照例で保存・再読込・Undoを検証。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [チャンネルアフタータッチ](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-channel-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | PythonでCoreの保存済みイベントを参照し、value 0–127 の変更候補を作成。Windowsの画面なし参照例で保存・再読込・Undoを検証。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [ポリフォニックアフタータッチ](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-poly-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | PythonでCoreの保存済みイベントを参照し、value 0–127 の変更候補を作成。Windowsの画面なし参照例で保存・再読込・Undoを検証。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [ノートの移動・長さ変更・削除](../HEADLESS_DAW.ja.md)<a id="scope-piano-roll-general-edit"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Pythonで単体Coreの1クリップ内を編集。歌詞、MIDIイベント、Takeなどを含むスコアは別途確認が必要です。 Windows x64で、別プロセスのToolとPythonホストの共通経路を検証済み。 |
| [Toolsからのピアノロール・MIDI編集提案](../../examples/sdk/tools-editing/README.md#piano-roll-tools)<a id="scope-midi-tool-value-transport"></a> | **P** | E | ? | — | — | Windows x64 の導入済み Python wheel と別プロセスの Tool で、MIDI 5レーン、機能交渉、保存、再読込、元バイトへの Undo、拒否13件を確認。単体 Core 6.0.0 限定。DAW 未検証。 |

<a id="area-notation"></a>
## 記譜・楽譜編集

[記号の凡例](#legend) · **判&#8288;定**　**◆** 1.1.27と照合 · **P** プレビュー · **E** 参照例 · **?** 未検証

**DAW / PLG / EXT**　**D** 開発版 · **A** 部品あり · **E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [コード・スケール解析](../theory/README.md)<a id="scope-theory"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-notation) | ? | E | ? | Windows x64でStudioがSDKのFitを使い、音の長さを加味してコード・スケールを採点。Node 24.24.0でCore 6とOSTFP 2の全曲レポートが一致。読取専用でClip Choicesは対象外。 |
| [楽譜レイアウト](../score-layout/FEATURES.tsv)<a id="scope-layout"></a> | **P** | A | ? | ? | ? | 単一の譜表と小節の座標を扱います。楽譜全体の描画は保証範囲外です。 |
| [単旋律の記譜](../../examples/sdk/notation-melody/stable.md#melody.ja)<a id="scope-melody"></a> | **◆** | A | ? | — | ? | TypeScript・Python、4/4拍子、PPQ 480、8分音符単位、1～64小節。休符・タイを含む作成、差し替え、再読込をWindows x64で159例確認。 |
| [和音・複声部などの記譜](../../examples/sdk/notation-melody/voices.md#voices.ja)<a id="scope-notation-options"></a> | **◆** | A | ? | — | ? | Windows x64のTS・Pythonで2声部、各和音8音まで。1.1.27は同時終了のみ（72例）。開発版は小節線で一部の音だけ終了可能（117例）。変拍子の連符は往復118例、拒否76例。DAW未検証。 |
| [ピアノ譜の譜表移動・連桁・休符編集](../../examples/sdk/notation-melody/staff.md#staff.ja)<a id="scope-piano-staff"></a> | **E** | E | ? | — | ? | 開発版TS・Python、Windows x64。小節線固定の5/8・7/8の連桁は復元64例・競合40例。弱起の連桁は復元16例・競合4例。臨時記号は復元36例・拒否16例。DAW未検証。 |
| [拍のグループ化](../grouped-meter/FEATURES.tsv)<a id="scope-meter"></a> | **P** | A | ? | — | ? | Python・JavaScriptで拍のまとまりを計算します。Windowsのコマンドラインで検証しました。 |
| [複小節休符](../multi-rests/FEATURES.tsv)<a id="scope-notation"></a> | **P** | A | ? | — | ? | 複小節休符の表示・編集。1パートの固定演奏順で再生位置から部分解除・分割が可能。 |
| [複小節休符の候補表示](../typescript/FEATURES.tsv)<a id="scope-rest-hints"></a> | **P** | A | ? | — | ? | TypeScript・Pythonの任意指定で候補を読み取ります。スコアは変更しません。 |
| [音符・和音編集](../FEATURES.tsv)<a id="scope-chords"></a> | **E** | E | ? | — | ? | 対応するCoreスコアの音符や和音の構成音を編集するPython例です。 |
| [フレーズ編集](notation.ja.md#delete)<a id="scope-phrase"></a> | **E** | E | ? | — | ? | 選択声部を編集するPython例。例のZIP公開とSDKの安定保証は別です。 |
| [リズムのクオンタイズ](notation.ja.md#swing-quantize)<a id="scope-quantize"></a> | **E** | E | ? | — | ? | 1声部の強度・スウィングを指定できます。記譜グリッドに収まる位置に限ります。 |
| [演奏順と音符の追跡](notation.ja.md#playhead)<a id="scope-playback"></a> | **E** | E | ? | — | ? | 反復を含む演奏位置を1声部の音符に対応付けます。 |
| [DAWでの音符追跡表示](notation.ja.md#playhead)<a id="scope-playback-verification"></a> | **?** | ? | ? | — | ? | 音符との対応付けを実際のDAW画面で確認した記録はありません。 |

<a id="area-arrangement"></a>
## 音楽生成・コードと各パート

オフラインで、用意したスコアにコードやノートを提案します。各パートは1小節、コード進行は4小節が基本単位です。以下の小節数は実例の規模で、曲全体の長さの上限ではありません。

[複数小節の編曲とリズム](#area-composition) · [既存の演奏を残した部分再生成](#area-regeneration) · [生成案の比較・試聴・採用](#area-generation-review)

[SDKの試験条件](../python/tests/test_music_generation.py) · [4小節の編曲例](#scope-gen-four) · [文章からの楽曲生成](#scope-gen-full-song)

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応

**DAW / PLG / EXT**　**A** 部品あり · **?** 未確認 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [4小節のコード進行](../reference/python/generation.md#generate_harmony)<a id="scope-gen-chords"></a> | **◐** | A | ? | — | ? | 調と空き4小節を指定すると、長調・自然短音階・和声的短音階で1小節に1コード、計4つの和音を提案します。 |
| [終止形と進行の選び分け](../../examples/sdk/offline-harmony.py)<a id="scope-gen-ending"></a> | **◐** | A | ? | — | ? | 主和音で終える、属和音で次へつなぐ、変格終止にする、の3通り。ハ長調の例は C–Am–Dm–G。シードで用意された進行から選びます。 |
| [1小節のメロディー](../reference/python/generation.md#generate_melody)<a id="scope-gen-lead"></a> | **◐** | A | ? | — | ? | コードと音域を指定し、空の旋律クリップに単音を配置します。基本形は4/4で四分音符4つ、6/8で付点四分音符2つです。 |
| [ルートと第5音のベース](../reference/python/generation.md#generate_bass)<a id="scope-gen-bass"></a> | **◐** | A | ? | — | ? | ルートと空のベースクリップを指定します。4/4の例は二分音符1つと四分音符2つで、コードの土台を作ります。3/4と6/8にも対応します。 |
| [キック・スネア・ハイハット](../reference/python/generation.md#generate_rhythm)<a id="scope-gen-drums"></a> | **◐** | A | ? | — | ? | キットの3つの発音先を指定し、1小節のドラムノートを作ります。6/8の試験は2グループで計8打。音を鳴らすには音源が必要です。 |
| [1小節を3パートで生成](../reference/python/generation.md#generate_phrase)<a id="scope-gen-phrase"></a> | **◐** | A | ? | — | ? | 同じ小節を基に旋律・ベース・ドラムを一緒に提案します。6/8の試験では旋律2音、ベース2音、ドラム8打です。 |

<a id="area-composition"></a>
## 複数小節の編曲とリズム

[記号の凡例](#legend) · **判&#8288;定**　**△** 実験段階 · **E** 参照例

**DAW / PLG / EXT**　**E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**E** 参照例のみ · **?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [2小節のフレーズ](../../examples/sdk/offline-phrase-sequence.py)<a id="scope-gen-two"></a> | **E** | E | ? | — | ? | 1小節ずつ生成し、両方の検査が通った場合に2小節分を書き出すPython例です。全体を3/4・4/4・6/8のいずれかに固定します。 |
| [コード付き4小節の3パート編曲](../../examples/sdk/compose-offline.py)<a id="scope-gen-four"></a> | **E** | E | ? | — | ? | CoreまたはOSTFPに4小節分のクリップを用意します。実行例は3/4で4コード・旋律12音・ベース8音・ドラム36打、6/8で4コード・旋律8音・ベース8音・ドラム32打です。 |
| [イントロの後から4小節を生成](../../examples/sdk/composition-mixed-meter.ostf)<a id="scope-gen-intro"></a> | **E** | E | ? | — | ? | compose-offline.pyで4/4のイントロ後、1920 Tickから6/8の4小節を生成できました。先頭から指定すると拍子の変更をまたぐため拒否されます。 |
| [曲の構成とパートの割り当て](../../examples/sdk/scoped-generation/README.md#staged)<a id="scope-gen-layout"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged) | ホストが用意した構成案からセクションの並びと各トラックの役割を選び、コード進行、各パートの順に候補を作ります。 |
| [モチーフの反復と変奏](../../examples/sdk/scoped-generation/README.md#motif)<a id="scope-gen-motif"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#motif) | 4小節の例では最初の2小節で「ド・ミ・ソ・ミ」を反復し、最後は「ド・ソ・ミ・ド」に変奏。ベースはコード変更に追従し、ドラムは拍を保ちます。 |
| [休符・裏拍・音の長さ](../../examples/sdk/scoped-generation/README.md#timed-parts)<a id="scope-gen-gates"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#timed-parts) | 2拍目の音を半拍遅らせて3拍目を越えて伸ばすなど、リズムを指定できます。4小節・3パートの例では発音数が50から43に減りました。 |
| [変拍子と小節途中のコード変更](../../examples/sdk/scoped-generation/README.md#group-chords)<a id="scope-gen-groups"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#group-chords) | 5/4から7/8に移る区間で既存のF–Dm–B♭に合わせて編曲。拍のまとまりとコードIDを指定し、まとまりの境界でコードを切り替えます。 |
| [スウィングとドラムフィル](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#groove) | 480 PPQの例では裏拍を240から288 Tickに遅らせます。選んだセクションの最終拍だけにフィルを入れます。 |

<a id="area-regeneration"></a>
## 既存の演奏を残した部分再生成

[記号の凡例](#legend) · **判&#8288;定**　**△** 実験段階

**DAW / PLG / EXT**　**E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**E** 参照例のみ

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [既存の音を残した穴埋め](../../examples/sdk/scoped-generation/README.md#infill)<a id="scope-gen-infill"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#infill) | 6/8の1小節で元の「ラ」を残し、前後の空き時間に入る2案を比較します。残す音と重なるノートは追加しません。 |
| [持続音を保った旋律とベースの再生成](../../examples/sdk/scoped-generation/README.md#ensemble-infill)<a id="scope-gen-duet"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#ensemble-infill) | 5/4から7/8をまたぐ両声部の「レ」を保ち、旋律A＋ベースBと旋律B＋ベースAを比較します。 |
| [ブリッジの旋律だけを変更](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-gen-bridge"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | 置き換えるノートIDを指定します。ブリッジだけを作り直した例では対象9音すべてが変わりました。 |
| [旋律を固定してベースだけ再生成](../../examples/sdk/scoped-generation/README.md#retry-part)<a id="scope-gen-retry"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#retry-part) | 保存した二声の編曲を開き直し、旋律を残してベースの2案を比較します。片方だけを適用し、Undoで戻せます。 |

<a id="area-generation-review"></a>
## 生成案の比較・試聴・採用

[記号の凡例](#legend) · **判&#8288;定**　**◆** 1.1.27と照合 · **△** 実験段階 · **E** 参照例 · **?** 未検証 · **H** ホスト担当

**DAW / PLG / EXT**　**A** 部品あり · **E** 例のみ · **H** 要実装 · **?** 未確認 · **—** 非該当

**Tools**　**E** 参照例のみ · **H** ホスト担当 · **?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [編曲2案の比較と一括適用](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-arrangement"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | PythonとJavaScriptで3パートの2案を比較。50音中、旋律17音に違いがありました。B案の一括適用後にUndoで原本のバイト列を復元しました。 |
| [生成したフレーズの試聴準備](../../examples/sdk/preview-generated-phrase.py)<a id="scope-gen-audition"></a> | **E** | E | ? | — | ? | 確認したノートを試聴用のDSPプログラムに変換します。完成音声を得るには、音源によるレンダリングやミックスが別途必要です。 |
| [文章から1曲分の完成音源を生成](../../examples/sdk/compose-offline.py)<a id="scope-gen-full-song"></a> | **?** | ? | ? | ? | ? | 4小節の例は準備済みのスコアを使います。ジャンルや雰囲気を文章で指定するだけで、歌声やミックスを含む1曲分の完成音源を作る経路は未確認です。 |
| [以前の編曲案を呼び戻して比較](../../examples/sdk/scoped-generation/README.md#recall)<a id="scope-gen-recall"></a> | **E** | E | ? | — | ? | ベースだけを変更した案と、その後に旋律も変更した案を再比較します。両方の履歴を保持し、適用するまでスコアは変わりません。 |
| [生成候補の診断](../../examples/sdk/generation-validation/README.md#validation.ja)<a id="scope-validation"></a> | **◆** | A | ? | — | ? | Python・TypeScriptで検査済み候補の7種類の診断について、順序・重大度・証拠の参照先を確認しました。 |
| [生成候補の採用判断](../../examples/sdk/generation-validation/README.md#validation.ja)<a id="scope-adoption"></a> | **H** | H | H | — | H | 診断結果を基に候補を採用するかはホストが決めます。 |
| [外部AI・実DAWへの編曲接続](score.ja.md#arrangement)<a id="scope-arrangement-verification"></a> | **?** | ? | ? | — | ? | 外部AIへの実接続と実際のDAW内での動作は未検証です。 |
| [伴奏のDAW再生・聴感評価](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove-verification"></a> | **?** | ? | ? | — | ? | 生成した伴奏の実DAWでの再生や聴感は未評価です。 |

<a id="area-transport"></a>
## 再生制御・テンポ・拍子

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **△** 実験段階 · **E** 参照例 · **H** ホスト担当

**DAW / PLG / EXT**　**D** 開発版 · **A** 部品あり · **E** 例のみ · **H** 要実装 · **?** 未確認 · **—** 非該当

**Tools**　**H** ホスト担当 · **?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [再生・停止・シーク・ループ（フレーム制御）](../TRANSPORT.ja.md)<a id="scope-transport-frame-control"></a> | **◐** | A | ? | — | ? | Pythonで読み出し区間、末尾の無音、次の位置を計算。ブロックの分け方を変えても同じフレーム順でループします。 |
| [音声デバイスの再生とシーク時の状態復元](../TRANSPORT.ja.md)<a id="scope-transport-device-playback"></a> | **H** | H | H | H | H | ホストが音声デバイスを駆動し、シーク時の発音、MIDI、DSPの状態を復元します。 |
| [Coreのテンポ・拍子マップ](../TEMPO_METER_MAP.ja.md)<a id="scope-core-tempo-meter-map"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.ja.md#studio-b) | ? | — | ? | PythonでCore 5.4.0・6.0.0の保存済み全テンポ点と全拍子点を参照。BPMの十進値と拍のグループを保持します。 |
| [ローカル機能照会](hosts.ja.md#external-session)<a id="scope-external-session"></a> | **△** | ? | ? | E | ? | ホストの機能を調べ、プロジェクト候補の生成、音量の減衰、演奏の模擬実行を行います。 |
| [グローバルレーンの試聴経路](../../examples/sdk/candidate-production-host-extension.md#global-lane-audition)<a id="scope-global-lane-audition-routes"></a> | **E** | E | ? | — | ? | OSTFPのホスト拡張で、レーンごとの音源と順序付きFXを保存・復元するPython参照例。デバイスの解決はホストが担当。 |

<a id="area-sound"></a>
## 音源・DSP

[記号の凡例](#legend) · **判&#8288;定**　**◎** 安定保証 · **◆** 1.1.27と照合 · **P** プレビュー · **?** 未検証 · **!** 保証なし

**DAW / PLG / EXT**　**✓** 実測 · **D** 開発版 · **T** 試験ホスト · **O** OS出力 · **A** 部品あり · **H** 要実装 · **?** 未確認 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Keys・ブロック音声合成](effects.ja.md#keys)<a id="scope-keys"></a> | **◎** | A | A | [O](effects.ja.md#keys) | ? | Keys 0.27.0のWindows x64でC ABI 1、ブロック描画、KeysState 1復元を保証します。 [Keys 0.27.0 · C ABI 1](../instrument-dsp/c-api/STABILITY.md) · [検証](../instrument-dsp/c-api/verify_abi.py) |
| [OSTF Synth・CLAP音源](../instrument-dsp/plugin/CLAP.md)<a id="scope-instrument-clap"></a> | **P** | ? | [T](../instrument-dsp/FEATURES.tsv) | ? | ? | Windows x64でMIDI 1.0、16チャンネル、96パラメーター。参照ホストで自動制御と状態復元を確認。実DAWと外部MIDI入力は未検証です。 |
| [Keys・実時間の処理期限](effects.ja.md#keys)<a id="scope-keys-deadline"></a> | **!** | ? | ? | [O](effects.ja.md#keys) | ? | 無音WASAPI試験で残量ゼロを2回観測。別のMMCSS Audio試験では7,182回の補充で0回でした。ホスト条件で変わります。 |
| [正弦波音源](../portable-dsp/FEATURES.tsv)<a id="scope-sine"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | ? | ? | C++17の単音・複数ボイス。Windowsでソフトウェア合成を検証しました。 |
| [オフライン直列DSP](../../examples/sdk/serial-dsp/stable.md#serial.ja)<a id="scope-serial"></a> | **◆** | [D](../../docs/STUDIO_INTEGRATION.ja.md#dsp) | ? | — | ? | TypeScript・PythonでPortable DSP 1.0.0を初期状態からモノ／ステレオ処理。Windows x64でSDK 1.1.27と開発版を各50例確認。 |
| [Portable DSP・ネイティブC ABI](../portable-dsp/FEATURES.tsv)<a id="scope-native-dsp"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | C ABI 1は別途ビルドし、導入したライブラリでエフェクトごとの対応を照会します。 |
| [DSP・実時間再生の処理期限](../../examples/sdk/effects-host/FEATURES.tsv)<a id="scope-dsp-realtime"></a> | **!** | ? | ? | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | WindowsのWASAPI参照試験で出力キューが空になる事象を観測。利用する機器とバッファ長での確認が必要です。 |
| [Portable DSPブロック処理](effects.ja.md#dsp-status)<a id="scope-dsp"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | 導入版で機能を照会します。ステレオC ABI例は左右別のパケット分割と、保存した入力とイベントによる停止中の復元に対応します。 DAW実測はCLAPのゲイン処理を含む経路です。 |
| [フィルター・EQ](compatibility.ja.md#dsp)<a id="scope-filters"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | ? | ? | ブロック処理の前にフィルター係数を準備します。 DAW実測はCLAPのゲイン処理に続くフィルターです。 |
| [コンプレッサー・リミッター](compatibility.ja.md#dsp)<a id="scope-dynamics"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | 連動圧縮のサイドチェインはモノ・ステレオに対応。チャンネル数は処理ごとに異なります。 DAW・プラグインの実測はコンプレッサーのサイドチェインに限ります。 |
| [ステレオディレイ](effects.ja.md#delay)<a id="scope-delay"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | 左右交互の反復音に対し、原音との混合比と帰還量の変更を44.1・48 kHzでオフライン検証。 |
| [オフライン残響](../portable-dsp/FEATURES.tsv)<a id="scope-reverb"></a> | **P** | A | A | — | ? | Hall・Room・Plate・逆再生残響に対応。前3種類のC ABIプランは48 kHz限定です。 |
| [ラウドネス・スペクトル計測](../portable-dsp/FEATURES.tsv)<a id="scope-meters"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | C++17でステレオ特性も解析できます。再生中とオフラインでは測定範囲が異なります。 |
| [外部オーディオ機器からの多チャンネル録音](maturity.ja.md#daw)<a id="scope-audio-device"></a> | **?** | H | ? | ? | ? | 出力やループバックの記録から、マイクや外部インターフェースによる録音は判断できません。入力とモニターはホストが担当します。 |

<a id="area-pitch"></a>
## 音程・音声編集

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **P** プレビュー · **△** 実験段階 · **?** 未検証

**DAW / PLG / EXT**　**D** 開発版 · **A** 部品あり · **E** 例のみ · **?** 未確認 · **◇** 計画中 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [オフライン音程処理](../portable-dsp/FEATURES.tsv)<a id="scope-pitch"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | A | ◇ | ? | C ABI のモノラル PCM16 処理と C++ の単音測定例。Studio は別 WAV への書き出しのみ。 |
| [音声区間の編集](pitch.ja.md#audio-editing)<a id="scope-audio-editing"></a> | **△** | E | ? | ◇ | ? | Python試作で解析区間と境界を確認。52区間でWAV 156件が一致しました。 外部機器・LLMからホストへの編集指示は計画中。 |
| [音声のワープ処理](conversion.ja.md#dawproject)<a id="scope-warp-render"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | ? | — | ? | SDK 1.1.29のDAWproject書出で音程を保つ伸縮と区間移調を確認。Windows x64・PCM24。ネイティブのclip_stretchが必要です。実時間ワープは未確認。 |
| [音程カーブの切り出し・延長](pitch.ja.md#audio-editing)<a id="scope-curve"></a> | **△** | E | ? | — | ? | Python・Nodeで端点の丸め方を指定した切り出し12件と単音の延長48件でWAVが一致。 |
| [音程の聴き比べ](pitch.ja.md#audition)<a id="scope-audition"></a> | **△** | E | ? | — | ? | ブラウザーの消音再生と模擬回答を確認しました。 |
| [音程編集の聴感評価](pitch.ja.md#audition)<a id="scope-audition-verification"></a> | **?** | — | — | — | ? | 聴取者による音質評価の記録はありません。 |
| [オーディオクリップのトリミング・移動](../AUDIO_CLIP_EDITING.ja.md)<a id="scope-native-audio-region-edit"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | ? | — | ? | Python・TypeScript・JavaScriptで、デバイスのないOSTFP 2.0.0に保存されたPCM WAVのクリップを編集。Windowsで保存・再読込・PCM照合・Undoを検証。 |
| [反復ごとのオーディオComp選択](../TAKE_COMP_EDITING.ja.md)<a id="scope-audio-visit-comp-selection"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-pitch) | ? | — | ? | Python・TypeScript・JavaScriptで、有限Visitの1回に既存Compまたは無音を指定・解除。選択先で使う素材の結合を確認します。 |

<a id="area-voice"></a>
## 歌声合成・発音と配役

Windowsの参照例では、音符と発音を指定し、ホストが声部ごとに歌手と音源を選んでオフライン合成します。2声の短いフレーズで音声の再現性を確認しました。歌声の自然さや歌詞の明瞭さは未評価です。

[歌い方の調整と聴感評価](#area-voice-expression) · [歌声のホスト連携・再生・再合成](#area-voice-host)

[記号の凡例](#legend) · **判&#8288;定**　**E** 参照例 · **?** 未検証

**DAW / PLG / EXT**　**E** 例のみ · **F** ファイル · **?** 未確認 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [IPAから歌声をWAVで試聴](singing.ja.md#ipa)<a id="scope-singing"></a> | **E** | E | ? | — | ? | 音符と発音の位置を確認するPython例です。一定テンポ、限定したIPA音素で最長60秒。時間制限はこの試聴例の条件です。 |
| [日本語の2声フレーズ](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-phrase"></a> | **E** | E | ? | — | ? | 手入力の発音で各声部15音、休符2か所を含む短い歌を合成。上下の配役を入れ替えた場合も、途中から再開した音声が全体合成のPCMと一致しました。 |
| [5言語の手入力IPA](../../examples/sdk/offline-singing/voice-binding.md)<a id="scope-singing-ipa-languages"></a> | **E** | E | ? | — | ? | 日本語・英語・スペイン語・中国語・フランス語の短い発音例をIPAで指定。未対応の記号は声部・イベント別に報告します。 |
| [歌詞から読みと発音を自動生成](../../examples/sdk/offline-singing/README.md)<a id="scope-singing-auto-pronunciation"></a> | **?** | ? | ? | — | ? | 参照ホストは歌詞の表記と発音を別々に保持します。歌詞だけから読みや歌唱用の音素列を自動で決める経路は未確認です。 |
| [声部ごとの歌手・声フォント指定](singing.ja.md#voice-binding)<a id="scope-voice-binding"></a> | **E** | E | ? | — | ? | NodeとCPythonでipa-formants/1の試験用フォント2種を使用。下声の配役を変えると下声のPCMだけが変化しました。市販の歌声ライブラリの読込は未確認です。 |
| [歌声MIDI連携](singing.ja.md#midi)<a id="scope-vocal-midi"></a> | **E** | F | ? | — | ? | SMF 1で単音の歌声パートとテンポ・拍子の変化を交換します。対応する書出レポートで2クリップを復元。発音記号や声質は引き継ぎません。 |
| [C++でIPA音節を演奏](singing.ja.md#native-vowels)<a id="scope-native-vowels"></a> | **E** | ? | E | E | ? | 独立C++ソースのプレビュー。音源指定・スコア変換はホスト側。アクセントは1音符1区間。CLAPは接続例。安定ABI・処理期限保証なし。 |

<a id="area-voice-expression"></a>
## 歌い方の調整と聴感評価

[記号の凡例](#legend) · **判&#8288;定**　**△** 実験段階 · **?** 未検証

**DAW / PLG / EXT**　**E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [音符の境界で音程を滑らかにつなぐ](../../examples/sdk/offline-singing/morning-pitch.md)<a id="scope-singing-pitch"></a> | **△** | E | ? | — | ? | 2声の試験で音符境界の前後15 msを比較し、34か所すべてで音程の変化幅が縮小しました。聴いたときの自然さは別途評価が必要です。 |
| [母音の長さに合わせたビブラート](../../examples/sdk/offline-singing/nucleus-vibrato.md)<a id="scope-singing-vibrato"></a> | **△** | E | ? | — | ? | 母音の持続時間に応じて揺れを深くするCLIの試作です。2声の12区間を検査。このモードはピッチカーブを指定した音符には適用しません。 |
| [休符前の母音の減衰](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-release"></a> | **△** | E | ? | — | ? | 300 ms以上の母音の後に120 ms以上の間がある場合、末尾の4分の1を最長120 msかけて減衰。休符と次の歌い出しが保たれることを確認しました。 |
| [2声で重なる歯擦音の抑制](../../examples/sdk/offline-singing/local-deess.md)<a id="scope-singing-deess"></a> | **△** | E | ? | — | ? | 合成した2声の「サ行」などが重なる区間だけを調整。4組の配役と48個の解析窓で帯域を調べ、重なりの外ではPCMが変わらないことを確認しました。 |
| [歌詞の聞き取りやすさ・自然さ](../../examples/sdk/offline-singing/blind-phrase.md)<a id="scope-singing-quality"></a> | **?** | ? | ? | — | ? | 歌詞の聞き取りと自然さの5段階評価を行う比較用資料があります。聴取者による採点結果は未確認です。PCMの一致は歌唱品質の評価には使えません。 |

<a id="area-voice-host"></a>
## 歌声のホスト連携・再生・再合成

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **△** 実験段階 · **E** 参照例

**DAW / PLG / EXT**　**D** 開発版 · **E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Python内部の歌声合成エンジン](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-singing-internal"></a> | **△** | E | ? | ? | ? | WindowsのオフラインPCM合成用です。内部実装のため公開Python APIはありません。 |
| [外部歌声エンジン連携](singing.ja.md#singing)<a id="scope-singing-host"></a> | **△** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-voice-host) | — | ? | 外部ワーカーと JSON・PCM を交換。CLAP 例は合成済み音声を再生。Windows x64 の Studio VST3 ホストで2声部を個別に再生し、44.1/48/96 kHz のマスター出力を照合。汎用プラグイン ABI は未提供。 |
| [OSTFPの保存歌声と再合成](singing.ja.md#voice-archive)<a id="scope-voice-archive"></a> | **E** | E | ? | — | ? | Windows x64・2声のipa-voice-transfer/1。保存再生はNodeとビルド済みTypeScript SDKで動作し、Python・声フォントは不要。3経路のC#受信サンプルが一致。パッケージや配役の識別情報が異なる場合は停止します。 |
| [保存した歌声の区間再生](../../examples/sdk/offline-singing/stored-ranges.md)<a id="scope-singing-stored-range"></a> | **E** | E | ? | — | ? | 歌声を再合成せず、2声のOSTFPから指定範囲だけを読み出します。Nodeの例で16区間と拒否条件8件を確認しました。 |
| [声部別の再合成・保存音声再生](singing.ja.md#hybrid)<a id="scope-hybrid"></a> | **△** | E | ? | — | ? | WindowsのC++17とCPythonで声部ごとに保存音声とオフライン合成を切り替えます。 |
| [編集後の部分再合成](singing.ja.md#refresh-host)<a id="scope-refresh-host"></a> | **E** | E | ? | — | ? | Windows x64・Node、CPython、C#の2声例。合成呼出は変更なしで0回、下声音符の変更で1回、共通歌詞の変更で2回。テンポ変更時は全体を再合成します。 |
| [声部別PCMの差分転送](singing.ja.md#stem-session)<a id="scope-stem-session"></a> | **E** | E | ? | — | ? | Windows x64・singing-stem-edit/1。NodeからC#に差分を送り、2声とも全体合成のPCMと一致。PythonからNodeへは全PCMを転送します。オフライン限定です。 |
| [歌声の声部別音声受け渡し](../../examples/sdk/offline-singing/native-stems.md)<a id="scope-vocals"></a> | **E** | E | ? | — | ? | WindowsのNodeとC#で合成した2声部を受け渡し、オフラインでブロック一致を確認しました。 |
| [実DAW・プラグイン・実時間再生](singing.ja.md#singing)<a id="scope-singing-host-verification"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.ja.md#area-voice-host) | ? | ? | Windows x64のStudio VST3で状態復元・シーク後の左右出力が参照PCMと誤差1e-7以内で一致（44.1／48／96 kHz）。オフライン検証のみ。実機再生と実時間の処理期限は未確認。 |

<a id="area-analysis"></a>
## 音声解析・発音位置・音高・テンポ・文字起こし

録音を切る位置や音程、グリッドの目安を得るには下のオフライン解析を使います。音声を加工したい場合は次の2表を参照してください。

[ノイズの点検と低減](#area-noise) · [音源分離とWAV書き出し](#area-separation)

[話し声の文字起こし](#scope-speech-text) · [歌声からの歌詞抽出](#scope-singing-transcription) · [既存歌詞の時刻合わせ](#scope-lyrics-align) · [LRC出力](#scope-lyrics-lrc)

文字起こし・歌詞処理はPythonの参照例です。入力は8～48 kHzのPCM16 WAVで、モノまたはステレオの片方を最長60秒まで指定できます。SDKの公開APIには含まれません。

[記号の凡例](#legend) · **判&#8288;定**　**△** 実験段階 · **E** 参照例 · **◇** 計画段階 · **?** 未検証

**DAW / PLG / EXT**　**E** 例のみ · **F** ファイル · **?** 未確認 · **◇** 計画中 · **—** 非該当

**Tools**　**?** 経路未確認 · **×** 利用不可

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [音量変化から発音位置を検出](../../examples/sdk/audio-analysis/README.md)<a id="scope-onset-level"></a> | **E** | E | ? | — | ? | 隣り合う10 ms窓の実効値（RMS）を比べ、録音を切る位置の候補を得ます。最初の窓は比較用で、音声の分割は行いません。 |
| [楽器ごとの発音時刻のずれ](analysis.ja.md#analysis)<a id="scope-onsets"></a> | **△** | E | ? | ◇ | ? | 4楽器の16区間で検出時刻と注釈を比較。編集前にマーカーの早まりや遅れを点検できます。演奏を自動でそろえる処理はありません。 |
| [同音の弾き直しと余韻](../../examples/sdk/audio-analysis/repeat.md)<a id="scope-onset-repeat"></a> | **△** | E | ? | — | ? | 前の音が減衰する間に同じ音を弾き直した箇所を調べます。マーカーの二重検出や見落としを点検するオフライン実験です。 |
| [発音間隔からテンポを推定](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tempo"></a> | **E** | E | ? | — | ? | 発音間隔からグリッドのBPM候補を得ます。1発音を1拍と仮定するため、半分・倍のテンポは聴いて確認します。 |
| [単音の音高と周期性](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tone"></a> | **E** | E | ? | — | ? | 伸ばした単音の音程確認や抽出ガイドの準備に使えます。周期性は波形の繰り返しの強さです。ミックス中の歌手は特定できません。 |
| [解析結果の編集ガイド化](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-guide"></a> | **E** | E | ? | — | ? | 選んだ解析結果を確認用レイヤーにまとめます。スコアと先頭フレームの対応を指定するとSource Tickで位置を確認できます。原音とスコアはそのままです。 |
| [長い録音の分割解析](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-blocks"></a> | **E** | E | ? | — | ? | audio-analysis/2は同じ依頼内で音高窓と直前の発音情報を保持し、ブロック境界の二重検出を抑えます。別の依頼には引き継ぎません。 |
| [WAVの話し声を文字起こし](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-text"></a> | **E** | F | ? | — | ? | Windowsの言語別音声認識を使うPython例です。原稿なしで日本語の合成話声2件を文字起こしし、確認用のテキスト候補を取得しました。 |
| [単語から録音位置を検索](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-words"></a> | **E** | F | ? | — | ? | JSONから単語を検索し、録音の該当箇所に移動する手がかりを得ます。発話区間は原音のフレーム位置で記録し、単語の境界と信頼度は推定値です。無音は認識結果なしになります。 |
| [歌声から歌詞を自動抽出](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-singing-transcription"></a> | **?** | ? | ? | — | ? | 歌詞ファイルを渡さず音声認識から歌詞候補を作る経路があります。実際に歌った声や伴奏入りの曲で、歌詞をどの程度正しく抽出できるかは未検証です。 |
| [用意した歌詞に時刻を付与](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-align"></a> | **E** | F | ? | — | ? | UTF-8の歌詞を1行ずつ、10 ms単位の音量から検出した区間に順番に割り当てます。認識器は不要です。歌詞の正誤は判定できず、伴奏が続くと区切りを見失う場合があります。 |
| [時刻付き歌詞のLRC出力](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-lrc"></a> | **E** | F | ? | — | ? | 認識した文や用意した歌詞を、行頭の時刻を0.01秒単位に丸めてLRCに書き出します。終了位置や単語情報はJSONに残ります。スコアへの自動反映はありません。 |
| [機器・LLMからの解析依頼](../../examples/sdk/audio-analysis/external-analysis.md)<a id="scope-analysis-external"></a> | **◇** | ◇ | ? | ◇ | × | ホストを介して解析DSPを呼び出し、測定結果を受け取る設計案です。外部からの実行は未検証です。 |

<a id="area-noise"></a>
## ノイズの点検と低減

特定の帯域を手動で弱めるには[フィルター・EQ](#scope-filters)を使えます。自動ノイズ低減は未確認です。

[記号の凡例](#legend) · **判&#8288;定**　**P** プレビュー · **△** 実験段階 · **E** 参照例 · **?** 未検証

**DAW / PLG / EXT**　**A** 部品あり · **E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**?** 経路未確認

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [周波数分布とハム音の点検](../portable-dsp/README.md#compare-a-take-with-background-noise)<a id="scope-spectrum-check"></a> | **P** | A | A | ? | ? | SpectrumAnalyzerで低域に残るピークを調べ、EQを試す帯域を絞れます。楽音もピークになるため、ハム音かどうかは聴いて判断します。 |
| [環境音を基準にした帯域別の比較](../portable-dsp/examples/noise_profile.cpp)<a id="scope-noise-profile"></a> | **E** | E | ? | — | ? | 同じゲインとサンプルレートで、環境音だけの区間と演奏区間を比較。C++例で帯域ごとの増減をdBで確認できます。音源の特定、S/N比の算出、雑音除去はできません。 |
| [ノイズ処理前後の音量比較](../portable-dsp/README.md)<a id="scope-loudness-check"></a> | **P** | A | A | ? | ? | 外部処理の前後で同一区間のLUFSを測り、音量をそろえて聴き比べます。LUFSだけでは雑音が何dB減ったかは分かりません。 |
| [左右の相関とモノ互換性](../portable-dsp/README.md)<a id="scope-stereo-check"></a> | **P** | A | A | ? | ? | 処理後の中央成分と左右の差のレベル、左右相関からモノ化で音が弱まるおそれを点検します。中央成分には歌声以外の音も含まれます。 |
| [白色雑音による音高の誤検出](../../examples/sdk/audio-analysis/noise-grid.md)<a id="scope-white-noise-pitch"></a> | **△** | E | ? | — | ? | 44.1 kHzの合成モノ音285窓で、白色雑音により音高推定が崩れる条件を調査。抽出ガイドの見直しに使える試験で、除去後の音声は出力しません。 |
| [相関雑音下の推定音高の補正](../../examples/sdk/audio-analysis/noise-covariance.md)<a id="scope-correlated-noise-pitch"></a> | **△** | E | ? | — | ? | 643件で5方式ともフルートの一致1件を失った。対象内で回復可能な例なし。オフラインのみ。 [楽器別の周期比較](../../examples/sdk/audio-analysis/period-transfer.md) |
| [自動ノイズ低減と音声出力](../../examples/sdk/audio-analysis/FEATURES.tsv)<a id="scope-noise-reduction"></a> | **?** | ? | ? | ? | ? | 雑音の特徴を学習し、除去後の音声を書き出す経路は未確認です。指定帯域をフィルターで弱めると、その帯域の楽音も弱まります。 |

<a id="area-separation"></a>
## 音源分離とWAV書き出し

HPSSとpitch-combは分離した音を出力します。歌声・ベース・ドラムなどを楽器別のステムに分ける機能は未対応です。

[記号の凡例](#legend) · **判&#8288;定**　**P** プレビュー · **E** 参照例 · **×** 未対応

**DAW / PLG / EXT**　**A** 部品あり · **E** 例のみ · **F** ファイル · **?** 未確認 · **◇** 計画中 · **×** 非対応 · **—** 非該当

**Tools**　**?** 経路未確認 · **×** 利用不可

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [持続音と打撃音の分離（HPSS）](analysis.ja.md#separation)<a id="scope-hpss"></a> | **P** | A | A | ◇ | ? | リズムを聴き取るときは打撃成分、伸びる音を追うときは調波成分を試聴できます。ピアノの打鍵も打撃側に入るため、ドラムだけを取り出す用途には限界があります。 |
| [音高を指定した抽出と残りの音](analysis.ja.md#attacks)<a id="scope-guided"></a> | **P** | A | A | ◇ | ? | 音符の区間と周波数をpitch-combに渡し、旋律を強調した音と残りの音を聴き比べます。同じ倍音を持つ伴奏も混ざることがあります。 |
| [抽出ガイドの音程ずれ補正](../source-separation/README.md#pitch-guided)<a id="scope-guide-refine"></a> | **E** | E | ? | — | ? | 指定した音程と実際の歌声が少しずれる場合に、Python例で位相や倍音からガイドを補正します。初期ガイドが必要で、伴奏の混入も試聴で確認します。 |
| [分離結果のWAV書き出し](../source-separation/FEATURES.tsv)<a id="scope-separation-wav"></a> | **E** | F | ? | — | ? | Python例で分離した音をWAVに保存し、separation-result/1に結果を記録します。DAWの別トラックに読み込んで試聴できます。例では全区間をメモリに保持します。 |
| [チャンネル別バッファでの分離](../source-separation/FEATURES.tsv)<a id="scope-planar"></a> | **P** | A | A | — | ? | ネイティブのオフライン処理でチャンネル別バッファを使い、結果全体を一時保持します。 |
| [分割処理と分離結果の再読込](analysis.ja.md#separation-blocks)<a id="scope-separation-host"></a> | **E** | E | ? | ◇ | ? | Python参照ホストで8 kHzの分割処理を確認。48 kHzのモノ・ステレオで両方式の結果を移動・再読込し、再保存したWAVが一致。 元録音を含む1組に限定。 |
| [楽器別ステム分離](../source-separation/README.md)<a id="scope-stems"></a> | **×** | × | × | ◇ | × | instrument-stemsに適格な方式は登録されていません。 [外部機器・LLMからの分離依頼の設計案](../../examples/sdk/separation-host/README.md#external) |

<a id="area-tools"></a>
## Tools・探索と機能交渉

機能交渉では共通の版と利用できる操作を選びます。ホストが権限を付与し、どの提案を適用するか決めます。 [仕様草案](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

[Tools・スコア編集と保存](#area-score-tools) · [Tools・プロジェクト同期](#area-project-sync) · [Tools・プラグイン操作](#area-plugin-control) · [プラグイン形式別の接続](#area-plugin-formats)

[記号の凡例](#legend) · **判&#8288;定**　**◆** 1.1.27と照合 · **△** 実験段階 · **E** 参照例 · **H** ホスト担当

**DAW / PLG / EXT**　**●** 接続 · **T** 試験ホスト · **A** 部品あり · **E** 例のみ · **H** 要実装 · **?** 未確認 · **—** 非該当

**Tools**　**—** 対象外

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Tools機能交渉（TypeScript・JS）](../typescript/FEATURES.tsv)<a id="scope-negotiation"></a> | **◆** | A | ? | — | — | 共通の最高版、対象・必須機能による絞り込み、返却順と不成立時のnullを確認。 [API](../typescript/README.md#tools-negotiation) |
| [Tools機能交渉（Python）](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-python-tools"></a> | **◆** | A | ? | — | — | 共通の最高版、対象・必須機能による絞り込み、返却順と不成立時のNoneを確認。 [API](../python/README.md#tools-negotiation) |
| [プラグインの探索・ロード](../../examples/sdk/tools-editing/README.md#find-vst3-and-clap-in-selected-folders)<a id="scope-tools-runtime"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.ja.md#tools) | [T](compatibility.ja.md#hosts) | — | — | Windowsで指定フォルダーからVST3・CLAPを検出し、許可済みモジュールをロード直前に再照合。DAW接続の確認はVST3の検出と提案までです。 |
| [Toolsの編集承認](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)<a id="scope-tools-approval"></a> | **H** | H | H | — | — | 機能交渉後の編集内容の確認と実行許可はホストが担当します。 |
| [Toolの探索と起動](../../examples/sdk/tools-editing/README.md#initialize-a-tool-over-draft-framed-stdio)<a id="scope-tool-start"></a> | **E** | E | ? | — | — | 指定フォルダーの記述子から保存済みのToolを探し、ローカルの許可を確認して標準入出力で接続する例です。 |

<a id="area-score-tools"></a>
## Tools・スコア編集と保存

Editing Profile r1 では、Tool がプロジェクト内の指定範囲に対する変更を提案します。Core と OSTFP のファイル仕様は変わりません。 [仕様草案](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **P** プレビュー

**DAW / PLG / EXT**　**●** 接続 · **T** 試験ホスト · **A** 部品あり · **F** ファイル · **?** 未確認 · **—** 非該当

**Tools**　**—** 対象外

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [スケールの追加](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-scale"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.ja.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | — | SDK 1.xのPython・TypeScriptで改訂1を検証。指定範囲にかかるコードとスケールを保存順で読み、新しいIDのスケールを範囲内に重なりなく一括追加します。Studioの接続確認は追加提案までです。 |
| [スコア変更の適用・保存・Undo](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-save"></a> | **P** | F | ? | — | — | 開発版Python CLIでCore 6.0・スコアのみのOSTFPのベロシティ変更、音符分割、スケール追加を確認後にSQLiteへ保存。Windows x64で再起動後の1段階Undoを検証。DAWへの書き戻しは含みません。 |
| [MIDI試聴とテイク採用](../../examples/sdk/tool-session/README.md#installed-midi-session)<a id="scope-tool-take"></a> | **P** | A | ? | — | — | 開発版Python SDKでスコアを変えずに選択トラックへ試聴を依頼し、Core 6.0の固定テイクグループに新規テイクを追加・採用。Windows x64でホスト呼出しとUndoを確認。実機出音は未検証。 |

<a id="area-project-sync"></a>
## Tools・プロジェクト同期

Project Sync r1 は同じプロジェクトを開いている各 Tool に確定した変更を通知します。別端末との同期は[ネットワークと共同制作](#area-network)を参照してください。 [仕様草案](../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **P** プレビュー · **?** 未検証

**DAW / PLG / EXT**　**T** 試験ホスト · **A** 部品あり · **?** 未確認 · **—** 非該当

**Tools**　**—** 対象外

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Project Sync・変更通知](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)<a id="scope-sync-view"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding) | — | — | SDK 1.xのPython・TypeScriptで依頼元を含む全購読者が保存前に最新の確定内容を取得できます。Windows x64の同一プロセス内で通知順24通りと公開競合を検証。 |
| [参照権限とバックグラウンド更新](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-grants"></a> | **P** | A | ? | — | — | WindowsのPython開発版wheelで、変更時に各購読を更新。見える範囲の選択IDを保ち、権限変更時に旧購読を無効化します。メモリ上で検証。外部DAWは未検証です。 |
| [Undoと遅延通知の反映](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-undo"></a> | **P** | A | ? | — | — | WindowsのPython開発版wheelでメモリ上のUndo・Redoを1段階検証。復元時も改訂を進め、別プロセスのJSが遅延応答を拒否します。外部DAWとディスク復旧は未検証です。 |
| [再読込・保存競合の解決](../../examples/sdk/tools-editing/README.md#stored-project-sync)<a id="scope-sync-save"></a> | **P** | A | ? | — | — | WindowsのPython開発版wheelとSQLiteの2接続で検証。競合時は未保存の編集をメモリに保持。確認後の再読込と、応答消失時の操作ID照合に対応。自動統合と外部DAWは対象外です。 |
| [独立DAWでの同期検証](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)<a id="scope-sync-daw"></a> | **?** | ? | ? | — | — | 参照ホストと試験用VST3で通知経路を確認。独立したDAW固有の保存・再読込・Undoを含む同期は別途検証が必要です。 |

<a id="area-plugin-control"></a>
## Tools・プラグイン操作

Tool → ホスト → プラグインの順に操作が伝わります。ホストはプラグインを読み込み、許可したパラメーターを公開し、要求を確認します。各行の判定は記載の接続経路に限ります。 [仕様草案](../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **△** 実験段階 · **E** 参照例

**DAW / PLG / EXT**　**T** 試験ホスト · **A** 部品あり · **E** 例のみ · **?** 未確認 · **—** 非該当

**Tools**　**—** 対象外

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [プラグインのパラメーター取得](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)<a id="scope-param-list"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.xでインスタンス別にParameter Catalog revision 1の項目名、範囲、単位、選択肢、現在値と権限を取得します。Windows x64のPython・TypeScriptで3型と権限16通りを検証。 |
| [パラメーターの即時変更](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)<a id="scope-param-write"></a> | **◐** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | Windows x64の参照ホストでVST3・CLAPのゲイン変更、音声、Undoを確認。成功応答の値が欠落・不一致なら再接続が必要です。Python・TypeScriptで即時変更の提案240件を検証。 |
| [値・項目名の変更通知](../../examples/sdk/tools-editing/README.md#multi-metadata-rescan)<a id="scope-param-notify"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | CLAPの値・属性変更やVST3の項目名変更を受け、対象機器のカタログを更新します。 |
| [ブロック内の自動制御](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)<a id="scope-param-block"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.xで音声ブロック内のステップ変更と直線ランプの提案を検証します。Windows x64のPython・TypeScriptで境界条件900件、VST3・CLAP試験用音源でオフラインのステップ変更を確認。 |
| [自動制御点の追加・変更・削除](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)<a id="scope-param-points"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | — | SDK 1.xでOSTFPのデバイス用ステップ制御点をSource Tick単位で追加・変更・削除します。Windows x64のPython・TypeScriptで出力のバイト一致、Project SyncとUndoを検証。 |
| [複数インスタンスの個別操作](../../examples/sdk/tools-editing/README.md#clap-pair)<a id="scope-param-pair"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#clap-pair) | — | — | 同一チャンネルのCLAP 2台から対象を指定。片方の変更やUndoで、他方の値・音声・保存状態が変わらないことを確認。 |
| [プラグイン状態の保存・復元](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)<a id="scope-param-state"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances) | — | — | VST3・CLAPの状態をOSTFPにまとめて保存し、新しいインスタンスで復元。プリセット一覧取得は別機能です。 |
| [複数機器の一括変更](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)<a id="scope-param-mix"></a> | **E** | E | ? | — | — | 一括変更案を確認し、適用・再読込・Undoを1単位で扱います。状態を正確に復元できる参照アダプターが必要です。 |
| [エフェクト順の確認・並べ替え](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp)<a id="scope-chain-order"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp) | — | — | 処理順を取得し、並べ替え案を確認してOSTFPへ保存。ホストが変更前の順序とプロジェクト改訂を照合します。 |
| [エフェクトの挿入](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)<a id="scope-chain-add"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp) | — | — | ホストが提示したエフェクトと挿入位置を選びます。参照例で挿入後の保存、再読込とUndoを確認しました。 |
| [エフェクトの削除](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect)<a id="scope-chain-remove"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect) | — | — | 対象の依存関係を照合して削除します。Windows参照ホストで削除の保存、Undo、残したVST3だけでの再読込を確認。 |
| [機器の差し替え・欠落時の復旧](../../examples/sdk/tools-editing/README.md#live-replacement)<a id="scope-chain-replace"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#live-replacement) | — | — | VST3・CLAPの処理を差し替えて旧権限を失効させ、見つからないエフェクトを再探索・復旧します。 |
| [外部アプリからの操作](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)<a id="scope-tools-client"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | ローカルのJSONパイプやMCPから、ホストに許可済みの変更を依頼します。参照例で扱う操作と対象機器に限ります。 |

<a id="area-plugin-formats"></a>
## プラグイン形式別の接続

↑ [Tools・プラグイン操作](#area-plugin-control)

[記号の凡例](#legend) · **判&#8288;定**　**△** 実験段階 · **?** 未検証 · **—** 対象外

**DAW / PLG / EXT**　**●** 接続 · **T** 試験ホスト · **?** 未確認 · **×** 非対応 · **—** 非該当

**Tools**　**—** 対象外

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [VST3ホスト](hosts.ja.md#mac-playback)<a id="scope-hosts"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.ja.md#tools) | [T](compatibility.ja.md#hosts) | — | — | Windows・macOS参照ホストで同一製品2台と保存状態の復旧を検証。Windowsで指定フォルダーを探索。DAW接続はVST3検出と提案受信です。 [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [CLAPホスト](compatibility.ja.md#hosts)<a id="scope-clap"></a> | **△** | ? | [T](compatibility.ja.md#hosts) | — | — | Windows・macOS参照ホストで2台の左右PCM・状態の独立性、Undo、OSTFP復旧、VST3との併用を検証。Windowsでは指定フォルダーからの復旧も確認。 [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [AUv3ホスト](compatibility.ja.md#hosts)<a id="scope-au"></a> | **△** | ? | [T](compatibility.ja.md#hosts) | — | — | macOSの参照ホストでCLAPとの併用を確認しました。 |
| [AUv2ホスト](compatibility.ja.md#hosts)<a id="scope-auv2"></a> | **?** | ? | ? | — | — | AUv2のロードや状態復元の検証記録はありません。AUv3の結果は適用できません。 |
| [AAXアダプター](../../docs/DEVELOPMENT_PLAN.ja.md)<a id="scope-aax"></a> | **—** | × | × | — | — | Toolsの連携対象外です。保存済みデバイスの形式名としては記録できます。 |

<a id="area-network"></a>
## ネットワークと共同制作

[記号の凡例](#legend) · **判&#8288;定**　**◐** 限定対応 · **E** 参照例 · **◇** 計画段階 · **?** 未検証 · **H** ホスト担当

**DAW / PLG / EXT**　**A** 部品あり · **E** 例のみ · **H** 要実装 · **?** 未確認 · **◇** 計画中 · **—** 非該当

**Tools**　**H** ホスト担当 · **?** 経路未確認 · **×** 利用不可

| 機能・判定範囲 | 判&#8288;定 | DAW | PLG | EXT | Tools | 現在の対応内容と根拠 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [プロジェクトの分割転送](network.ja.md#exchange-ranges)<a id="scope-exchange-ranges"></a> | **◐** | A | ? | — | ? | Efficient Exchange 1.0.0。WindowsのループバックHTTPで60秒の合成WAVを差し替え。スコアとManifestを含む46区間をSQLiteに保存。最終検査はプロジェクト全体をメモリに読み込みます。 |
| [編集案の作成と競合判定](network.ja.md#exchange-review)<a id="scope-exchange-review"></a> | **◐** | A | ? | — | ? | 固定5.4の依存関係が閉じた音楽スナップショットに限定。ホストが編集範囲を承認し、プロジェクトと受領記録を一括保存します。 |
| [切断後の編集結果の照会](network.ja.md#network-recovery)<a id="scope-network-recovery"></a> | **E** | E | ? | — | ? | WindowsのループバックHTTPで、転送中・確定時のSQLite容量不足からPythonで復旧。再送後も改訂は1回。短い編集はNode.jsでも確認。DAWは未検証。 |
| [Distributed Session 0.7の履歴復旧](network.ja.md#session-history)<a id="scope-session-history"></a> | **◐** | A | ? | — | ? | 信頼済みの初期状態からイベントを検証し、担当トラックと演奏位置を復元。SQLiteの保存改訂と演奏状態の改訂は別に扱います。 |
| [Distributed Session 0.8の読込](network.ja.md#session-read)<a id="scope-session-read"></a> | **◐** | A | ? | — | ? | Core 6.0.0でスナップショットとイベントの役割・参照関係を検査。全イベントを適用する処理は未完了です。 |
| [参加者認証と権限管理](../../examples/sdk/network/README.md)<a id="scope-network-access"></a> | **H** | H | ? | ? | H | 利用者登録、証明書の発行・失効、別端末間の信頼設定はホストが担当します。 |
| [別端末間の共同編集](../../examples/sdk/network/README.md#standalone)<a id="scope-network-devices"></a> | **?** | ? | ? | ◇ | ? | プライベートIPv4の指定に対応。別端末間の通信、実回線での遅延・パケット損失は未測定です。 |
| [複数端末の同期再生](../../examples/sdk/network/README.md)<a id="scope-network-playback"></a> | **◇** | ? | ? | ◇ | × | 端末間の時計のずれとVisitの一致を測定する計画です。遠隔合奏の遅延は保証していません。 |
| [相互TLSによる編集再開](network.ja.md#network-mtls)<a id="scope-network-mtls"></a> | **E** | E | ? | — | ? | WindowsのループバックHTTPSでTLS 1.3を使用。証明書を更新し、PythonからNode.jsへ200ミリ秒のWAV転送を引き継ぎ、確定結果を復旧。再起動後は旧証明書と旧許可を拒否。 |
| [HTTPS転送の自動復旧](network.ja.md#network-delivery)<a id="scope-network-delivery"></a> | **E** | E | ? | — | ? | Windowsのループバック相互TLSでPythonを検証。遅延・欠落・古い応答がある200ミリ秒のWAVは1区間のみ再送。60秒のWAVは全46区間を各1回送信し、改訂は1回。端末間は未検証。 |
| [共同編集ホストと送信側の独立起動](network.ja.md#network-standalone)<a id="scope-network-standalone"></a> | **E** | E | ? | ? | ? | Windowsのループバック相互TLSでPython CLIの別プロセス間転送と書き出し結果の一致を確認。--recover-restart で保存先の識別子と権限の世代が同じ場合に一度だけ自動再開。別端末間は未検証。 |
| [接続診断と転送状況の照会](network.ja.md#network-status)<a id="scope-network-status"></a> | **E** | E | ? | ? | ? | Windowsのループバック相互TLSでPython CLIを検証。読み取り専用の照会で取引を照合し、ホストの起動識別子、残りバイト数、確定結果を表示。照会時間は接続処理を含みます。 |
| [参加者のアクセス停止と再開](network.ja.md#network-suspend)<a id="scope-network-suspend"></a> | **E** | E | ? | ? | ? | Windowsのループバック参照例。ホスト側のSQLiteに停止状態を保存し、再起動後も維持。再開には新しい編集許可が必要です。証明書自体の失効は対象外です。 |
