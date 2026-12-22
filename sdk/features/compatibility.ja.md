# SDK対応表

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← SDK機能カタログと対応状況](README.ja.md) · 機械支援で作成した資料です。

<a id="capabilities"></a>
## 機能別の成熟度

- 安定範囲は互換性を保証する契約、限定対応は条件を絞って実装した拡張機能です。
- プレビューは仕様変更の可能性がある機能、候補版は配布に向けて評価中のパッケージです。実験段階は試作、参照例はサンプル内で使える範囲を示します。
- 未対応は条件を満たす実装がない機能、対象外は対応範囲に含めない機能です。表の「—」は確認記録がないことを示します。

| 機能 | 成熟度 | 適用範囲と制限 |
|---|---|---|
| [スコア・プロジェクト入出力](../SCOPE.json) | 安定範囲 | TypeScript・Python。安定保証はSDK 1.0で定めた9項目の範囲に限ります。 |
| [OSTFPネイティブ読込（Package C）](../FEATURES.tsv) | 安定範囲 | ABI 1で原本・素材の照合と検証済みスコア概要の取得を保証します。プロジェクト全体の操作には別の契約があります。 |
| [OSTFPのC++・Rust読込](../cpp/README.md#ostfp-stable-reading) | 安定範囲 | 対応するOSTFPの検証とスコアの読込が安定範囲です。C++とRustには言語別のソース互換契約があります。 |
| [OSTF Lite](../reference/README.ja.md#lite-stable-scope) | 安定範囲 | TypeScript・JavaScript・PythonでLite 1.0からCoreへの展開と、対応範囲内のCore・OSTFPからLiteへの変換を保証します。保存前に省略の報告を確認できます。 |
| [MusicXML連携](notation.ja.md#xml-status) | 限定対応 | 既存スコアの冒頭テンポと反復に対応。楽譜全体の往復変換は未確認です。 |
| [楽譜レイアウト](../score-layout/FEATURES.tsv) | プレビュー | 単一の譜表と小節の座標を扱います。楽譜全体の描画は保証範囲外です。 |
| [複小節休符](../multi-rests/FEATURES.tsv) | プレビュー | 複小節休符の表示・編集。再生位置からの部分解除は1パートの固定演奏順に対応。 |
| [フレーズ編集](notation.ja.md#delete) | 参照例 | 選択声部を編集するPython例。例のZIP公開とSDKの安定保証は別です。 |
| [楽譜認識](notation.ja.md#recognition) | 実験段階 | PDF・PNGからスコア候補を生成。実機スキャンやDAW連携は未検証です。 [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |
| [編曲生成](score.ja.md#arrangement) | 実験段階 | 参照ホストで候補の比較と取り消しを検証。外部AIや実DAWとの接続は未検証です。 |
| [Portable DSPエフェクト](effects.ja.md#dsp-status) | プレビュー | 導入版で機能を照会します。ステレオC ABI例は左右別のパケット分割と、保存した入力とイベントによる停止中の復元に対応します。 |
| [Keys鍵盤音源](effects.ja.md#keys) | 安定範囲 | Windows (x64)のC ABI 1、ブロック描画、KeysState 1復元。実時間の処理期限は保証外です。 |
| [オフライン音程処理](../portable-dsp/FEATURES.tsv) | プレビュー | C ABIのモノラルPCM16レンダリングが対象です。試聴・編集の試作は別に扱います。 |
| [音声編集](pitch.ja.md#audio-editing) | 実験段階 | 区間選択や境界の確認は試作段階。ワープ処理は計画段階です。 |
| [内蔵歌声合成](singing.ja.md#ipa) | プレビュー | 限定したIPA音素と一定テンポで、最長60秒のWAVを生成します。 |
| [外部歌声エンジン連携](singing.ja.md#singing) | 実験段階 | オフラインの参照構成です。合成にはCPythonが必要で、実時間動作は未検証です。 |
| [歌声MIDI連携](singing.ja.md#midi) | 参照例 | 単音声部を扱うPythonのSMF 1例です。発音記号と声質は対象外です。 |
| [調波・打撃成分の分離](analysis.ja.md#separation) | プレビュー | HPSSで2成分をオフライン推定。個々の楽器を特定する機能は含みません。 |
| [音高指定の抽出](analysis.ja.md#attacks) | プレビュー | pitch-combには音符区間と周波数が必要です。倍音が重なる音も残る場合があります。 |
| [発音時刻の解析](analysis.ja.md#analysis) | 実験段階 | モノラル録音の発音時刻をオフラインで解析し、追加候補を選別。スコアへの自動適用なし。 [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [楽器別ステム分離](../source-separation/README.md) | 未対応 | instrument-stemsに適格な方式は登録されていません。 |
| [OSTF Tools機能交渉](../typescript/FEATURES.tsv) | 安定範囲 | TypeScript・JavaScriptで共通の最高版、対象・必須機能による操作の絞り込み、返却順と不成立時のnullを保証。ホストでの実行は別契約です。 [API](../typescript/README.md#tools-negotiation) |
| [プラグインホスト連携](hosts.ja.md#mac-playback) | 実験段階 | 参照ホストで形式・環境を限定して検証。詳細はホスト対応表を参照してください。 |
| [AAXアダプター](../../docs/DEVELOPMENT_PLAN.ja.md) | 対象外 | Toolsの連携対象外です。保存済みデバイスの形式名としては記録できます。 |

<a id="dsp"></a>
## DSP・エフェクトカタログ

ブロックは連続音声を分割して処理する経路です。実時間での処理期限は使用ホストで確認してください。ファイルはオフライン例です。チャンネル数は記載の経路に限ります。Mはモノラル、Sはステレオ、Nは準備時の設定数です。

| 処理 | CH | 経路 | 効果と制限 |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.ja.md#portable_dsp_c_process_gain) | Float32 × N | ブロック | サンプルを直接増幅・歪み処理。固定ゲインでは自動クリップしません。 |
| [Gain ramp / Delay](../abi/README.ja.md#portable_dsp_c_delay_create) | N | ブロック | 音量変化を滑らかにする、または一定フレーム遅らせます。ブロック間で履歴を保持します。 |
| [Ping Pong Delay](../../examples/sdk/effects-host/README.md#ja) | S | ファイル | 左右交互に反復音を鳴らし、原音との混合比やフィードバックを変えます。 [状況](effects.ja.md#delay) |
| [LPF / Biquad / FIR](../abi/README.ja.md#portable_dsp_c_biquad_create) | N | ブロック | 音色を調整。シェルフ、ノッチ、バンドパスなどの係数を処理前に準備します。 |
| [Compressor](../abi/README.ja.md#portable_dsp_c_compressor_process_sidechain) | N + M/S | ブロック | 各チャンネルのゲインを連動。別入力のキックでベースを抑えられます。 |
| [Limiter](../abi/README.ja.md#portable_dsp_c_sample_peak_limiter_drain) | N | ブロック | サンプルピークを制限。先読み時は遅延を補正し、末尾を取り出します。 |
| [Sine](../abi/README.ja.md#portable_dsp_c_sine_voice_pool_render) | N | ブロック | 単音や和音を合成。同時発音数は準備時に指定します。 |
| [Pitch](../abi/README.ja.md#portable_dsp_c_pitch_render) | M | ファイル | PCM16、16〜48 kHz、最長2秒。有声区間と測定値が必要です。 |
| [Room / Hall / Plate / Reverse](../abi/README.ja.md#portable_dsp_c_reverb_inspect) | M/S → S | ファイル | 48 kHzで残響を合成。先に余韻の長さを確認し、残響を抑える場合は検出用音声を渡します。 |
| [Overdrive / Fuzz](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | M/S | ファイル | 16〜96 kHzのPCM16/24で歪みを聞き比べます。 |
| [Dynamic EQ](../portable-dsp/README.md#dynamic-eq-for-one-band) · [3-band](../portable-dsp/README.md#three-band-compressor) | M/S | ファイル | 1帯域のEQ制御または3帯域の圧縮。後者の分割周波数は200 Hz以上離します。 |
| [Chorus](../portable-dsp/README.md#stereo-chorus) · [Flanger](../portable-dsp/README.md#stereo-flanger) · [Phaser](../portable-dsp/README.md#stereo-phaser) | S | ファイル | ステレオの実行例で揺れを比較。モノラルにまとめたときの音は別途確認します。 |
| [Imager](../portable-dsp/README.md#stereo-imager) · [Ducker](../portable-dsp/README.md#sidechain-ducker) | S / M,S | ファイル | 音の広がりを調整、または伴奏を抑制。後者は長さとサンプルレートをそろえた入力が必要です。 |

<a id="formats"></a>
## フォーマット対応一覧

読み書きは対象データの操作、入出力は別の制作工程への受け渡しです。対応は記載した範囲に限ります。

| 形式 | 読み取り | 書き込み | 取込 | 書出 | 変換と制限 |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | スコア | 指定範囲 | Lite | Lite | Liteに縮小する前に再展開で内容が戻るか確認。 |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | スコア・素材 | OSTFP | 保存にはSDKを使用。Cの事前確認は可否を報告します。 |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | コード進行、メロディー、セクション。Coreから縮小するときは省略を確認。 |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core内のイベント / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#ja) | [.mid¹](../../examples/sdk/singing/import-smf.md#ja) | ¹ 歌声のPython実行例。各声部は単音。発音・離鍵ベロシティを個別に保持。テンポ・拍子変更を双方向に変換。 チャンネル共有は明示指定が必要です。別声部で同じ音高が重なる場合や終了と開始が同じTickの場合は共有書出を拒否します。 発音・声質は対象外。 SVP・VSQ/VSQX・VPR・UST/USTXの直接入出力は未実装です。 MIDI単体では各声部1クリップです。対応する書き出しレポートがあれば、重ならないクリップを復元できます。 [状況](singing.ja.md#midi) |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | テンポ・反復 | — | Core / OSTFP | — | 反復を確認後に候補を作成。楽譜全体の往復は未確認。 |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | オフライン処理例。レートとチャンネル数は処理ごとに確認。 |

<a id="hosts"></a>
## ホスト・プラグイン互換性一覧

参照試験で確認できた範囲です。状態の復元だけでは、プリセット一覧の取得、他形式への交換、任意の市販プラグインでの動作までは確認できません。

| 形式 | 検出 | ロード | 値の取得 | 変更 | プリセット・状態 | 複数インスタンス |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | 同一製品2台 |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | VST3と併用 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | 同一製品2台・CLAPと併用 |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | VST3・AUv3と併用 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | CLAPと併用 |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ は参照試験あり、× はTools対象外です。保存された aax はデバイスの形式名です。[対象範囲](../../docs/DEVELOPMENT_PLAN.ja.md) · [ネイティブ試験](../../docs/SDK_COVERAGE_PLAN.md) · [ホストの検証手順](../../docs/SDK_ADOPTION.md)

[macOS · Core Audio](hosts.ja.md#mac-playback)

<a id="engines"></a>
## エンジン・外部依存関係一覧

| 経路 | 実行主体 | 外部の必要条件 | モデル |
|---|---|---|---|
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | 内蔵合成の実行例 | 不要 |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | 合成にはCPythonが必要です。確認済みの配役はC++17だけで再生できます。 | エンジン次第 |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | 独立したCPUライブラリ。音高指定時は区間と周波数が必要です。 [状況](analysis.ja.md#attacks) | 不要 |
| [Portable DSP](../portable-dsp/README.md) | C++17 | 別途ビルド。Cから使う場合はC ABIを有効化。 | 不要 |
| [Tools](../../examples/sdk/tool-session/README.md) | ホスト＋アダプター | 対応モジュール、ホストの許可、合意した操作が必要です。 | プラグイン次第 |

<a id="integration"></a>
## 統合・検証状況一覧

[Studioの操作別結合状況](../../docs/STUDIO_INTEGRATION.ja.md) · Studio欄から公開mainとローカル開発版の接続経路を確認できます。参照ホストの試験結果はそのホストに限ります。

| 対象 | 単体 | C ABI | 外部アプリ・参照ホスト | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [SDK接続](../../docs/STUDIO_INTEGRATION.ja.md#ostfp) |
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | 外部楽譜ソフトの書出結果とMIDI再生順を照合 | [独自・開発版でSDK接続](../../docs/STUDIO_INTEGRATION.ja.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [開発版でオフライン接続](../../docs/STUDIO_INTEGRATION.ja.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [状況](pitch.ja.md#pitch) | [Studio独自](../../docs/STUDIO_INTEGRATION.ja.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[状況](analysis.ja.md#separation) | [未確認](../../docs/STUDIO_INTEGRATION.ja.md#separation) |
| 歌声 | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [Studio独自](../../docs/STUDIO_INTEGRATION.ja.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3接続](../../docs/STUDIO_INTEGRATION.ja.md#tools) |
