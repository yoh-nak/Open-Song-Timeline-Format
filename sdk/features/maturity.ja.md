# 機能別の成熟度

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← 機能一覧](README.ja.md) · [対応表](compatibility.ja.md)

<!-- Generated from sdk/features/daw.json and maturity.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[DAWの機能別に見る対応範囲](#daw) · [機能別の成熟度と根拠](#details)

<a id="daw"></a>
## DAWの機能別に見る対応範囲

**全24項目** · 直接対応 **5** · 部分対応 **10** · 参照例 **5** · ホスト主体 **4**

ここでは別途ビルドする音源・DSPもSDKに含めます。スコアの読み書きや音声処理を利用でき、録音機器の制御、再生タイミングの管理、複数トラックのミックスはホスト側で組み立てます。

直接対応は記載条件で主な処理を実行できます。部分対応は工程の一部、参照例はサンプルで確認した範囲です。ホスト主体は主な処理を担うSDK実装を確認できなかった項目です。

件数はこの表で選んだ機能の内訳です。開発工数やDAW全体の完成率は示しません。機能名から根拠を確認できます。

| DAWの機能 | 対応範囲 | SDKでできること | ホスト側で用意するもの |
|---|---|---|---|
| [OSTFPの読込・保存](../SCOPE.json) | 直接対応 | スコアと素材を読み、対応する編集結果を保存。 | ファイル選択・自動保存 |
| [再生・停止・ループ](../reference/python/sessions.md#inspect_score_performance_plan_route) | 部分対応 | 保存された反復・ジャンプから演奏順を取得。 | 再生時計、シーク、ループ制御 |
| [マルチトラック録音](../../examples/sdk/effects-host/FEATURES.tsv) | ホスト主体 | WASAPI例の検証は出力側。多入力録音の提供は未確認。 | 入力機器、録音待機、モニター、ディスク書込 |
| [MIDIリアルタイム録音](../reference/python/score.md#read_core_midi_event_window) | ホスト主体 | Coreに保存済みのイベントを参照。実機入力の収録は未確認。 | MIDIポート、時刻記録、遅延補正 |
| [ピアノロール](../reference/python/score.md#read_core_note_window) | 部分対応 | 選択範囲に重なるノートの音高と元の開始・終了位置を取得。 | グリッド描画、ドラッグ編集、試聴 |
| [MIDIファイル交換](singing.ja.md#midi) | 参照例 | Python例で単音の歌声パートをSMF 1入出力。 | 汎用の多音取込、トラック割当 |
| [クオンタイズ・スウィング](notation.ja.md#swing-quantize) | 参照例 | 1声部の参照例で強度と揺れを指定。記譜可能な位置に限定。 | 複数トラック選択とプレビュー |
| [テンポ・拍子マップ](notation.ja.md#xml-status) | 部分対応 | MusicXMLの冒頭テンポを取込。SMF例ではテンポ・拍子変更を交換。 | テンポ曲線、同期、メトロノーム |
| [オーディオクリップ編集](../reference/python/archive.md#stage_ostfp_native_audio_region_crop) | 部分対応 | 紐付け済みリージョンの移動・トリミング案を作成。元のWAVを保持。 | 波形表示、クロスフェード、変更確定 |
| [テイク選択・コンピング](../reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) | 部分対応 | 反復の1回だけ別テイクまたは無音にする候補を作成。 | テイク収録、聴き比べ、つなぎ処理 |
| [録音のタイムストレッチ・ワープ](pitch.ja.md#audio-editing) | ホスト主体 | 解析区間は確認可能。録音全体のワープ処理は未確認。 | ワープマーカー、伸縮エンジン |
| [モノ音声のオフライン移調](../portable-dsp/FEATURES.tsv) | 直接対応 | 音程処理ABIでモノPCM16をレンダリング。 | 区間選択と音高データの準備 |
| [取り消し・やり直し](score.ja.md#arrangement) | 参照例 | SQLite例で再起動後も編曲案の履歴を復元。 | 各エディターを横断する履歴管理 |
| [鍵盤音源の合成](effects.ja.md#keys) | 直接対応 | Windows x64のKeys ABI 1で音声ブロック生成と状態復元。 | MIDI配信と出力期限の管理 |
| [サンプラー・ドラムパッド](../FEATURES.tsv) | ホスト主体 | パッケージ素材は取得可能。汎用サンプラーの提供は未確認。 | 鍵域、強弱別の音色切替、発音管理 |
| [チャンネルミキサー](effects.ja.md#dsp-status) | 部分対応 | ブロック単位のゲイン処理と音量変化の平滑化。 | トラックの加算、パン則、ソロ・ミュート |
| [バス・センド・サイドチェイン](../reference/python/audio.md#render_portable_dsp_serial) | 部分対応 | 直列DSPのコンプレッサーに外部検出信号を入力可能。 | バス経路、リターン、遅延補正 |
| [直列インサート処理](../../examples/sdk/serial-dsp/stable.md#serial.ja) | 直接対応 | レート・チャンネル数の合うPCMに対応エフェクトを直列適用。 | 処理順の指定とバッファ供給 |
| [パラメーターの自動制御](../reference/python/archive.md#insert_ostfp_device_automation_point) | 部分対応 | OSTFPの指定Tickでデバイスの段階的な制御点を編集。 | 操作の記録、曲線補間、再生時の反映 |
| [外部プラグイン利用](compatibility.ja.md#hosts) | 参照例 | 参照ホストでVST3・CLAP・AUv3の一部構成を検証。 | スキャン、障害隔離、製品別の互換検証 |
| [ラウドネス・周波数分析](../portable-dsp/FEATURES.tsv) | 直接対応 | C++17のメーターで入力サンプルを計測。 | 計測位置の指定とメーター表示 |
| [トラックのフリーズ](../reference/python/archive.md#stage_draft_track_freeze) | 部分対応 | 草案APIで検証済みの音声と元の素材を保存。 | トラックの音声生成、再生元の切替 |
| [ミックスダウン・WAV書出](compatibility.ja.md#formats) | 部分対応 | 直列DSPでPCMを生成。WAV保存はオフライン例で確認。 | 全トラックの描画、バス合成、残響末尾処理、符号化 |
| [ステム書き出し](../../examples/sdk/offline-singing/native-stems.md) | 参照例 | NodeとC#の例で合成歌声2パートを個別に受け渡し。 | 任意のトラック・バス選択と一括書出 |

<a id="details"></a>
## 機能別の成熟度と根拠

機能名から根拠や詳細を確認できます。判定は記載したインターフェースと環境に限ります。 機械支援で作成した資料です。

[スコア・プロジェクト](#area-files) · [記譜・楽譜編集](#area-notation) · [編曲・生成](#area-arrangement) · [音源・DSP](#area-sound) · [音程・音声編集](#area-pitch) · [歌声合成](#area-voice) · [解析・音源分離](#area-analysis) · [Tools・ホスト連携](#area-tools)

- 安定範囲は互換性を保証する契約、限定対応は条件を絞って実装した拡張機能です。
- プレビューは仕様変更の可能性がある機能、候補版は配布に向けて評価中のパッケージです。実験段階は試作、参照例はサンプル内で使える範囲を示します。
- 未対応は条件を満たす実装がない機能、対象外は対応範囲に含めない機能です。表の「—」は確認記録がないことを示します。

<a id="area-files"></a>
## スコア・プロジェクト

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [スコア・プロジェクト入出力](../SCOPE.json) | 安定範囲 | TypeScript・Python。安定保証はSDK 1.0で定めた9項目の範囲に限ります。 |
| [OSTFPネイティブ読込（Package C）](../FEATURES.tsv) | 安定範囲 | ABI 1で原本・素材の照合と検証済みスコア概要の取得を保証します。プロジェクト全体の操作には別の契約があります。 |
| [OSTFP読込（C++）](../cpp/README.md#ostfp-stable-reading) | 安定範囲 | 対応するOSTFPの検証とスコア読込についてソース互換性を保証します。 |
| [OSTFP読込（Rust）](../rust/README.md) | 安定範囲 | 対応パッケージの読込専用ソース契約です。バイナリABIの保証はありません。 |
| [OSTF Lite](../reference/README.ja.md#lite-stable-scope) | 安定範囲 | TypeScript・JavaScript・PythonでLite 1.0からCoreへの展開と、対応範囲内のCore・OSTFPからLiteへの変換を保証します。保存前に省略の報告を確認できます。 |
| [Liteの音符範囲参照](../API_REFERENCE.md#read-a-lite-note-window) | 安定範囲 | TypeScript・JavaScript・Pythonで、Lite 1.0.0の半開区間に重なる音符を、開始・終了Tickを保って読み取れます。 |
| [プラグイン状態の保存](../typescript/FEATURES.tsv) | 安定範囲 | OSTFP内でローカルに紐付けられたVST3・CLAP・AUの状態を差し替え、再読込できます。実プラグインでの状態復元・再生は別の契約です。 |
| [ネイティブ環境の復元可否判定](../python/src/ostf_sdk/FEATURES.tsv) | 安定範囲 | 原本、デバイス、レンダラー、保存状態を照合し、拒否理由や次に必要な確認を返します。状態の適用と動作確認はホストが行います。 |
| [PCM照合](../typescript/FEATURES.tsv) | 安定範囲 | TypeScript・JavaScript・Pythonで、保存済みの照合記録、素材の同一性、OSTFP内外の参照元を確認できます。 |

<a id="area-notation"></a>
## 記譜・楽譜編集

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [MusicXML連携](notation.ja.md#xml-status) | 安定範囲 | 冒頭テンポはCoreへ、小節対応表を使う有限反復1組はCoreまたはOSTFPへ取り込みます。MXL・書出は対象外です。 |
| [楽譜レイアウト](../score-layout/FEATURES.tsv) | プレビュー | 単一の譜表と小節の座標を扱います。楽譜全体の描画は保証範囲外です。 |
| [旋律の記譜](../../examples/sdk/notation-melody/stable.md#melody.ja) | 安定範囲 | 4/4拍子・8分音符単位の単旋律を作成・差し替え・再読込。タイと休符を含む159例をWindows x64のTypeScriptとPythonで確認。和音や複声部などのオプションは限定範囲。 |
| [拍のグループ化](../grouped-meter/FEATURES.tsv) | プレビュー | Python・JavaScriptで拍のまとまりを計算します。Windowsのコマンドラインで検証しました。 |
| [複小節休符](../multi-rests/FEATURES.tsv) | プレビュー | 複小節休符の表示・編集。1パートの固定演奏順で再生位置から部分解除・分割が可能。 |
| [複小節休符の候補表示](../typescript/FEATURES.tsv) | プレビュー | TypeScript・Pythonの任意指定で候補を読み取ります。スコアは変更しません。 |
| [音符・和音編集](../FEATURES.tsv) | 参照例 | 対応するCoreスコアの音符や和音の構成音を編集するPython例です。 |
| [フレーズ編集](notation.ja.md#delete) | 参照例 | 選択声部を編集するPython例。例のZIP公開とSDKの安定保証は別です。 |
| [リズムのクオンタイズ](notation.ja.md#swing-quantize) | 参照例 | 1声部の強度・スウィングを指定できます。記譜グリッドに収まる位置に限ります。 |
| [演奏順と音符の追跡](notation.ja.md#playhead) | 参照例 | 反復を含む演奏位置を1声部の音符に対応付けます。DAWでの表示は未検証です。 |
| [楽譜認識](notation.ja.md#recognition) | 実験段階 | PDF・PNGからスコア候補を生成。実機スキャンやDAW連携は未検証です。 [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |

<a id="area-arrangement"></a>
## 編曲・生成

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [生成候補の検証](../../examples/sdk/generation-validation/README.md#validation.ja) | 安定範囲 | Python・TypeScriptで検査済み候補の7種類の診断について、順序・重大度・証拠の参照先を保証します。採用の判断はホストが行います。 |
| [編曲生成](score.ja.md#arrangement) | 実験段階 | 参照ホストで候補の比較と取り消しを検証。外部AIや実DAWとの接続は未検証です。 |
| [リズム伴奏生成](../../examples/sdk/scoped-generation/README.md#groove) | 実験段階 | 参照ホストで拍子に応じたドラムの発音位置とUndoを確認。実DAW・聴感は未検証です。 |

<a id="area-sound"></a>
## 音源・DSP

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [Keys鍵盤音源](effects.ja.md#keys) | 安定範囲 | Windows (x64)のC ABI 1、ブロック描画、KeysState 1復元。実時間の処理期限は保証外です。 |
| [正弦波音源](../portable-dsp/FEATURES.tsv) | プレビュー | C++17の単音・複数ボイス。Windowsでソフトウェア合成を検証しました。 |
| [DSPの直列処理](../../examples/sdk/serial-dsp/stable.md#serial.ja) | 安定範囲 | TypeScript・PythonでPortable DSP 1.0.0を初期状態からモノ／ステレオでオフライン処理。Windows x64でSDK 1.1.27と開発版を各50例で確認。ネイティブABIと実時間ホストは対象外。 |
| [Portable DSPブロック処理](effects.ja.md#dsp-status) | プレビュー | 導入版で機能を照会します。ステレオC ABI例は左右別のパケット分割と、保存した入力とイベントによる停止中の復元に対応します。 |
| [フィルター・EQ](compatibility.ja.md#dsp) | プレビュー | ブロック処理の前にフィルター係数を準備します。 |
| [コンプレッサー・リミッター](compatibility.ja.md#dsp) | プレビュー | 連動圧縮のサイドチェインはモノ・ステレオに対応。チャンネル数は処理ごとに異なります。 |
| [ステレオディレイ](effects.ja.md#delay) | プレビュー | 左右交互の反復音に対し、原音との混合比と帰還量の変更を44.1・48 kHzでオフライン検証。 |
| [オフライン残響](../portable-dsp/FEATURES.tsv) | プレビュー | Hall・Room・Plate・逆再生残響に対応。前3種類のC ABIプランは48 kHz限定です。 |
| [ラウドネス・スペクトル計測](../portable-dsp/FEATURES.tsv) | プレビュー | C++17でステレオ特性も解析できます。再生中とオフラインでは測定範囲が異なります。 |

<a id="area-pitch"></a>
## 音程・音声編集

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [オフライン音程処理](../portable-dsp/FEATURES.tsv) | プレビュー | C ABIのモノラルPCM16レンダリングが対象です。試聴・編集の試作は別に扱います。 |
| [音声編集](pitch.ja.md#audio-editing) | 実験段階 | 区間選択や境界の確認は試作段階。ワープ処理は計画段階です。 |
| [音程カーブの編集](pitch.ja.md#audio-editing) | 実験段階 | PythonとNodeで切り出したWAVが12件一致。端点が小数の場合は丸め方の指定が必要です。 |
| [音程の聴き比べ](pitch.ja.md#audition) | 実験段階 | ブラウザーの消音再生と模擬回答のみ確認。聴取者の評価はありません。 |

<a id="area-voice"></a>
## 歌声合成

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [IPA歌声のWAV試聴](singing.ja.md#ipa) | プレビュー | 限定したIPA音素と一定テンポで、最長60秒のWAVを生成します。 |
| [Python内部の歌声合成エンジン](../python/src/ostf_sdk/FEATURES.tsv) | 実験段階 | WindowsのオフラインPCM合成用です。内部実装のため公開Python APIはありません。 |
| [外部歌声エンジン連携](singing.ja.md#singing) | 実験段階 | オフラインの参照構成です。合成にはCPythonが必要で、実時間動作は未検証です。 |
| [声部別の再合成・保存音声再生](singing.ja.md#hybrid) | 実験段階 | WindowsのC++17とCPythonで声部ごとに保存音声とオフライン合成を切り替えます。 |
| [歌声の声部別音声受け渡し](../../examples/sdk/offline-singing/native-stems.md) | 参照例 | WindowsのNodeとC#で合成した2声部を受け渡し、オフラインでブロック一致を確認しました。 |
| [歌声MIDI連携](singing.ja.md#midi) | 参照例 | 単音声部を扱うPythonのSMF 1例です。発音記号と声質は対象外です。 |

<a id="area-analysis"></a>
## 解析・音源分離

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [調波・打撃成分の分離](analysis.ja.md#separation) | プレビュー | HPSSで2成分をオフライン推定。個々の楽器を特定する機能は含みません。 |
| [音高指定の抽出](analysis.ja.md#attacks) | プレビュー | pitch-combには音符区間と周波数が必要です。倍音が重なる音も残る場合があります。 |
| [チャンネル別バッファでの分離](../source-separation/FEATURES.tsv) | プレビュー | ネイティブのオフライン処理でチャンネル別バッファを使い、結果全体を一時保持します。 |
| [分離処理のホスト連携](analysis.ja.md#separation-blocks) | 参照例 | Pythonのオフライン参照ホストで8 kHzのモノ・ステレオを確認。実時間保証はありません。 |
| [発音時刻の解析](analysis.ja.md#analysis) | 実験段階 | モノラル音声のオフライン発音解析、弱い候補の選別と誤検出の分類。自動編集なし。 [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [楽器別ステム分離](../source-separation/README.md) | 未対応 | instrument-stemsに適格な方式は登録されていません。 |

<a id="area-tools"></a>
## Tools・ホスト連携

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [Tools · TypeScript / JavaScript](../typescript/FEATURES.tsv) | 安定範囲 | TypeScript・JavaScriptで共通の最高版、対象・必須機能による操作の絞り込み、返却順と不成立時のnullを保証。ホストでの実行は別契約です。 [API](../typescript/README.md#tools-negotiation) |
| [Tools機能交渉（Python）](../python/src/ostf_sdk/FEATURES.tsv) | 安定範囲 | 共通の最高版、対象と必須機能による操作の絞り込み、返却順、不成立時のNoneを保証。実行や編集の承認は対象外です。 [API](../python/README.md#tools-negotiation) |
| [VST3ホスト](hosts.ja.md#mac-playback) | 実験段階 | Windows・macOSの参照ホストで同一製品の2インスタンスを確認しました。 |
| [CLAPホスト](compatibility.ja.md#hosts) | 実験段階 | Windows・macOSの参照ホストで状態復元とVST3との併用を確認。 |
| [AUv3ホスト](compatibility.ja.md#hosts) | 実験段階 | macOSの参照ホストでCLAPとの併用を確認。AUv2の検証記録はありません。 |
| [AAXアダプター](../../docs/DEVELOPMENT_PLAN.ja.md) | 対象外 | Toolsの連携対象外です。保存済みデバイスの形式名としては記録できます。 |
