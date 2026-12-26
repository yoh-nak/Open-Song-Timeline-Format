# SDK対応表

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← SDK機能カタログと対応状況](README.ja.md) · 機械支援で作成した資料です。

<a id="capabilities"></a>
**[機能別の成熟度](maturity.ja.md) · [接続先別の結合状況](maturity.ja.md#integration)**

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
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core内のイベント / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#ja) | [.mid¹](../../examples/sdk/singing/import-smf.md#ja) | ¹ 歌声のPython実行例。各声部は単音。発音・離鍵ベロシティを個別に保持。テンポ・拍子変更とランニングステータスを双方向に変換。 チャンネル共有は明示指定が必要です。別声部で同じ音高が重なる場合や終了と開始が同じTickの場合は共有書出を拒否します。 発音・声質は対象外。 MIDI単体では各声部1クリップです。対応する書き出しレポートがあれば、重ならないクリップを復元できます。 [状況](singing.ja.md#midi) |
| [SVP · Synthesizer V](conversion.ja.md#svp) | 音符・歌詞 | 音符・歌詞 | → Core | Core → SVP | 開発版Python CLI＋LibreSVIP 2.9.3。3声24音の音高・発音区間・歌詞を再照合。4形式間の直接変換12方向を確認。 |
| [VSQ / UST · 旧形式](../../examples/sdk/vocal-cli.md#guide.ja) | VSQ / UST | VSQ / UST | → Core | Core → VSQ / UST | 開発版Python CLI。Shift_JISのかな歌詞でVSQは3声24音、USTは単声8音。6形式間の直接変換は単声で全30方向を確認。 |
| [VSQX · VOCALOID](conversion.ja.md#vsqx) | 音符・歌詞 | 音符・歌詞 | → Core | Core → VSQX | 開発版Python CLI＋LibreSVIP 2.9.3。3声24音の音高・発音区間・歌詞を再照合。4形式間の直接変換12方向を確認。出力言語IDは0。 |
| [VPR · VOCALOID](conversion.ja.md#vpr) | 音符・歌詞 | 音符・歌詞 | → Core | Core → VPR | 開発版Python CLI＋LibreSVIP 2.9.3。3声24音の音高・発音区間・歌詞を再照合。4形式間の直接変換12方向を確認。空の名前は再生成。 |
| [USTX · OpenUtau](conversion.ja.md#ustx) | 音符・歌詞 | 音符・歌詞 | → Core | Core → USTX | 開発版Python CLI＋LibreSVIP 2.9.3。3声24音の音高・発音区間・歌詞を再照合。4形式間の直接変換12方向を確認。 |
| [DAWproject 1.0](conversion.ja.md#dawproject) | 音符・ベロシティ | 音符・ベロシティ | → Core | Core → DAWproject | Python CLIプレビュー。一定テンポ、4/4、各トラックに全長1クリップ、チャンネル0。音声・機器・自動制御は移しません。 |
| [MusicXML 4.0 · 部分取込](conversion.ja.md#musicxml-import) | .musicxml | — | Core / OSTFP | — | 安定保証・非圧縮データから冒頭テンポをCoreへ、小節対応表を使う有限反復1組をCoreまたはOSTFPへ取り込みます。 |
| [MusicXML 4.0 · Python CLI](conversion.ja.md#musicxml-io) | .musicxml / .mxl | .musicxml / .mxl | → Core | Core → MusicXML | プレビュー · XML / MXL · Python CLI。小節のそろった1〜8パート、各1〜2声。音符・タイ・休符・最大8音の同長和音と2番までの歌詞を再照合。 |
| [楽譜認識 · PDF / PNG → OSTF](conversion.ja.md#recognition) | PDF / PNG | — | → Core | — | 実験段階 · 指定のPDF・PNGの確認済み認識結果からスコア候補を生成。音符ID・音高・発音区間を再読込で照合し、承認内容の一致を確認。 |
| [楽譜PDF書出 · OSTF → PDF](conversion.ja.md#pdf-export) | Core | PDF | — | Core → PDF | プレビュー · WindowsのPython CLI、ReportLab 4.4.9。ト音記号1声、3/4・4/4、1〜64小節。改ページと認識2例の再出力を確認。和音・連符は未対応です。 |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | オフライン処理例。レートとチャンネル数は処理ごとに確認。 |

<a id="hosts"></a>
## ホスト・プラグイン互換性一覧

参照試験で確認できた範囲です。状態の復元だけでは、プリセット一覧の取得、他形式への交換、任意の市販プラグインでの動作までは確認できません。

| 形式 | 検出 | ロード | 値の取得 | 変更 | プリセット・状態 | 複数インスタンス |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | 同一製品2台 |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | 同一製品2台・VST3と併用 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | 同一製品2台・CLAPと併用 |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | 同一製品2台・VST3またはAUv3と併用 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存・再読込 | CLAPと併用 |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ は参照試験あり、× はTools対象外です。保存された aax はデバイスの形式名です。[対象範囲](../../docs/DEVELOPMENT_PLAN.ja.md) · [ネイティブ試験](../../docs/SDK_COVERAGE_PLAN.md) · [ホストの検証手順](../../docs/SDK_ADOPTION.md)

[macOS · Core Audio](hosts.ja.md#mac-playback)

<a id="engines"></a>
## エンジン・外部依存関係一覧

| 経路 | 実行主体 | 外部の必要条件 | モデル |
|---|---|---|---|
| [ipa-formants/1](singing.ja.md#voice-binding) | Node.js + CPython | ホストで歌手と声フォントのID・版、フォントのハッシュを指定。合成にはCPythonが必要です。 | 合成用フォルマントデータ |
| [ipa-voice-transfer/1](singing.ja.md#voice-archive) | Node.js + TypeScript SDK | パッケージと配役を照合。storedはPythonなしで保存WAVを再生。autoは声部ごとに切替、freshは再合成必須。 | 再合成時のみ声フォントが必要 |
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | 内蔵合成の実行例 | 不要 |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | 合成にはCPythonが必要です。確認済みの配役はC++17だけで再生できます。 | エンジン次第 |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | 独立したCPUライブラリ。音高指定時は区間と周波数が必要です。 [状況](analysis.ja.md#attacks) | 不要 |
| [Portable DSP](../portable-dsp/README.md) | C++17 | 別途ビルド。Cから使う場合はC ABIを有効化。 | 不要 |
| [Tools](../../examples/sdk/tool-session/README.md) | ホスト＋アダプター | 対応モジュール、ホストの許可、合意した操作が必要です。 | プラグイン次第 |

<a id="integration"></a>
## 統合・検証状況一覧

[Studioの操作別結合状況](../../docs/STUDIO_INTEGRATION.ja.md) · Studio欄から公開mainとローカル開発版の接続経路を確認できます。参照ホストの試験結果はそのホストに限ります。

Studio欄は記載した処理の **公開main / 開発版A** を示します。● SDK接続 · ◆ Studio独自 · ? 未確認。AとBは別の開発ブランチです。

[ファイル変換 · SVP / VSQX / USTX / VPR / DAWproject / PDF](../../docs/STUDIO_INTEGRATION.ja.md#studio-files) · [B · SDK歌声合成とピッチ補正](../../docs/STUDIO_INTEGRATION.ja.md#studio-voice)

[B · タイムラインとプロジェクトのコピー](../../docs/STUDIO_INTEGRATION.ja.md#studio-b) · 区間・フレーム検索、素材照合、Comp選択、移動・トリミング

| 対象 | 単体 | C ABI | 外部アプリ・参照ホスト | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [● / ●](../../docs/STUDIO_INTEGRATION.ja.md#ostfp) 開く |
| [MusicXML](conversion.ja.md#musicxml-io) | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | 外部楽譜ソフトの書出結果とMIDI再生順を照合 | [? / ●](../../docs/STUDIO_INTEGRATION.ja.md#musicxml) テンポ・反復 |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | ? / ? Keys |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [? / ●](../../docs/STUDIO_INTEGRATION.ja.md#dsp) オフラインWAV |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [状況](pitch.ja.md#pitch) | [◆ / ◆](../../docs/STUDIO_INTEGRATION.ja.md#pitch) 音程変更 · [B ●](../../docs/STUDIO_INTEGRATION.ja.md#studio-voice) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[状況](analysis.ja.md#separation) | [? / ?](../../docs/STUDIO_INTEGRATION.ja.md#separation) HPSS / pitch-comb |
| 歌声 | [Python](../../examples/sdk/singing/README.md) | — | [Node → C#](singing.ja.md#stem-session) · [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [◆ / ◆](../../docs/STUDIO_INTEGRATION.ja.md#singing) Singer · [B ●](../../docs/STUDIO_INTEGRATION.ja.md#studio-voice) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [● / ●](../../docs/STUDIO_INTEGRATION.ja.md#tools) VST3 |
