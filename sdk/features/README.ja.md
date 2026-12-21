# SDK機能カタログと対応状況

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[API](../reference/README.ja.md) · [C ABI](../abi/README.ja.md) · [SDK](../README.md)

第1節で目的に合う機能を選び、**開発状況**のリンクから対応版、検証結果、制限を確認できます。実行例には別途ビルドが必要なものがあります。本文は機械支援で作成しています。

1. [機能カタログ](#features)
2. [開発・検証状況](#capabilities) · [検証記録](#development)
3. [DSP・エフェクトカタログ](#dsp)
4. [フォーマット対応一覧](#formats)
5. [ホスト・プラグイン互換性一覧](#hosts)
6. [エンジン・外部依存関係一覧](#engines)
7. [統合・検証状況一覧](#integration)

<a id="features"></a>
## 1. 機能カタログ

<!-- Keep usage here. Update versions, platforms, test results, limitations and evidence under #development. -->

| 機能 | できること | 使い方 | 開発状況 |
|---|---|---|---|
| 段階型の編曲 | Pythonで選んだ2案をJavaScriptで比較し、一括適用とUndoを行います。 モチーフを反復・変奏し、ベースとドラムを付けます。 休符・裏拍・音の長さを指定できます。 | [Tools v1](../../examples/sdk/scoped-generation/README.md#staged-review) · [SQLite](../../examples/sdk/scoped-generation/README.md#saved-rounds) · [Motif](../../examples/sdk/scoped-generation/README.md#motif) · [Timing](../../examples/sdk/scoped-generation/README.md#timed-parts) | [状況](#arrangement) |
| MIDI / OSTF | 指定したTick範囲のノートやMIDI操作を調べ、比較用に元のプロジェクトを保持します。 | [MIDI](../../docs/guides/ja/score.md#midi-messages) · [OSTFP](../cpp/include/ostf/package_c.h) | [OSTF](#core-status) · [MIDI](#midi) |
| 楽譜編集・MusicXML | 楽譜の配置を調べ、冒頭テンポや反復の取り込み結果を確認してから編集候補を作ります。 | [Layout](../score-layout/README.md) · [MusicXML](../../examples/sdk/musicxml-playback/README.md) | [状況](#xml-status) |
| 楽譜認識 | PDFやPNGの楽譜からCoreスコアの候補を作ります。 | [楽譜認識](../../examples/sdk/score-recognition/README.md#printed-spacing) | [状況](#recognition) |
| フレーズ削除 | 1声部の和音と後続音をまとめて削除し、後続の小節や他声部の位置を保ちます。空いた小節は指定範囲で複小節休符にまとめられます。 | [stage_phrase_delete](../multi-rests/README.md#delete-phrase) | [状況](#delete) |
| フレーズの伸縮 | 選択範囲の始点を固定し、音の長さと間隔を同じ比率で伸縮します。整数 Tick に収まらない場合は変更しません。 | [stage_phrase_stretch](../multi-rests/README.md#stretch-phrase) | [状況](#stretch) |
| フレーズの移調 | 指定した声部の和音と後続音を半音単位でまとめて移調します。タイ、強弱記号、他声部と調号を保ちます。 | [stage_phrase_transpose](../multi-rests/README.md#transpose-phrase) | [状況](#transpose) |
| ノートの開始位置をクオンタイズ | 選択した声部の開始位置をグリッドにそろえ、音の長さとIDを保持します。 | [stage_phrase_quantize](../multi-rests/README.md#phrase-quantize) | [公開プレビュー 0.19.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.19.0-rc.1) · [0.19.0-rc.1](../../docs/releases/receipts/multi-rests-v0.19.0-rc.1.json) Windows x64 · 候補ZIP照合済み · 対応するCoreの1声部 · 実DAW・音声は未検証。 |
| クオンタイズ強度 | 演奏のタイミングの揺れを残しながら、選択した声部の発音をグリッドに近づけます。 | [strength_percent](../multi-rests/README.md#phrase-quantize-strength) | 検証済み参照例 · Windows x64 · 単体Core。実DAW・音声は未検証。 · [候補ZIP検証済み](../../docs/releases/receipts/multi-rests-v0.21.0-rc.1.json) |
| 反復時の発音位置を確認 | 選択した声部の音符が演奏順のどこで鳴るかを、元の音符 ID と再生 Tick で確認できます。 0.18.0-rc.1 · 候補。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [inspect_phrase_visits](../multi-rests/README.md#phrase-visits) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.18.0-rc.1.json) |
| 再生位置から音符を探す | 再生中の声部で、タイのどの音符を強調表示するかを小節・譜表・イベント ID から判断できます。 [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · 公開プレビュー。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [inspect_playhead](../multi-rests/README.md#playhead) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.20.0-rc.1.json) |
| 複小節休符の再生位置 | 演奏順の Tick から、保存済みの複小節休符の何小節目にいるかを取得します。 0.22.0-rc.1 · 候補。1パート、固定の演奏順に限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14) | [inspect_rest_playhead](../multi-rests/README.md#rest-playhead) · [check.py](../multi-rests/check.py) |
| Keys DSP | 保存した音源の状態とMIDIから音声を再現し、再生が遅れた箇所を比較します。 | [C++17](../../examples/sdk/keys-recovery/README.md#cpu-batch) | [状況](#keys) |
| Portable DSP | 録音の音量や音色を調整し、残響を加えます。 | [DSP](#dsp) · [WASAPI](../../examples/sdk/effects-host/README.md) | [DSP](#dsp-status) · [Delay](#delay) |
| 歌声合成 | 歌詞とノートの対応をWAVで試聴し、声部ごとに外部処理へ渡せます。 | [WAV / MIDI](../../examples/sdk/singing/README.md) · [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) | [IPA](#ipa) · [Host](#singing) |
| ピッチ編集 | 単旋律の測定音高を基にセント単位で音程を変え、元のフレーム数を保ちます。 | [offline-pitch-v1](../abi/README.ja.md#portable_dsp_c_pitch_render) | [状況](#pitch) |
| ステム分離・音源解析 | 打撃成分と持続音を分ける、指定音高の成分を抽出する、発音時刻を推定する、といった処理を選べます。 | [HPSS](../source-separation/README.md) · [audio-analysis](../../examples/sdk/audio-analysis/README.md) | [HPSS](#separation) · [解析](#analysis) |
| OSTF Tools | ツールを検出し、共通の版を選び、ホスト側で編集提案の確認や取り消しを行います。 | [Tools](../../examples/sdk/tool-session/README.md) · [Undo](../../examples/sdk/tools-editing/README.md) | [Tools](#tools-status) · [ホスト](#hosts) |

<a id="capabilities"></a>
## 2. 開発・検証状況

### 操作別の成熟度

実装済みは記載した操作を実行できる範囲です。Previewは仕様変更の可能性があり、Experimentalは実験用の例です。未対応はその経路を使えないことを示します。表の「—」は今回確認できた記録がない箇所です。

| 操作 | 成熟度 | 対応の境界 |
|---|---|---|
| <a id="core-status"></a>[Core / OSTFP / Lite](../reference/README.ja.md) | 実装済み | 読み込み、範囲指定の編集、対応範囲の変換。採用前に欠落項目を確認します。 |
| [楽譜認識](../../examples/sdk/score-recognition/README.md#printed-spacing) | Experimental | [状況](#recognition) |
| <a id="xml-status"></a>MusicXML | 実装済み | 既存スコアへ冒頭テンポや反復を取り込む候補を作成。 |
| <a id="dsp-status"></a>Portable DSP / HPSS / pitch-comb | Preview | 導入版で使えるC ABIと機能IDを照会して選択。 |
| <a id="ipa"></a>WAV / IPA | Preview | 内蔵歌声合成は一定テンポ、限定した発音記号、最長60秒。 |
| singing-host/1 | Experimental | Node.jsでsinging-transfer/2の配役確認と声部別の再合成が可能。C++17は確認済みの配役を単独再生。合成には別途CPythonが必要。 [状況](#singing)  [声部別の再合成と保存音声の切替](../../examples/sdk/offline-singing/hybrid-duet.md#ja) · Windows x64 C++17 + CPython 3.12.14 · 13/13 · offline · continuous/1  [別エンジンのオフライン試聴](../../examples/sdk/offline-singing/audition-duet.md#ja) · Windows x64 · Node 24.19.0 · harmonic-mixed/1 |
| <a id="tools-status"></a>[OSTF Tools](../../examples/sdk/tool-session/README.md) / [audio-analysis](../../examples/sdk/audio-analysis/README.md) | Experimental | ホストとの任意の連携仕様とオフライン解析例で必要条件が異なります。 [audio-analysis](#analysis) |
| instrument-stems / AAX | 未対応 | 楽器別ステムの適格な方式は未登録。AAXはToolsアダプターの対象外です。 |

<a id="development"></a>
<!-- 2026-12-21. Keep each result with its tested version, OS, host, limits and evidence. -->
### 機能別の開発・検証記録

以下の結果は、各行に記載した版・環境・実行例の範囲に限ります。

#### 編曲・楽譜編集

| 機能 | 対応版・検証範囲・制限 | 根拠 |
|---|---|---|
| <a id="arrangement"></a>段階型の編曲 | Windowsのメモリ内参照ホストで新規和声、既存コード、構成変更、ブリッジ再生成の4例を検証。実DAW・外部AI接続は未検証。 SQLiteの8試験で再起動を挟む3段階のUndo・Redoと、分岐後の旧候補の保持を確認。 SDK 1.1.27 · CPython 3.12.14 · Node.js 24.19.0 4小節の例でブリッジへの跳躍が8半音から5半音に変化。聴感は未評価。 v2の4小節例で発音数は50から43に変化。実DAWは未検証。 | [test_staged_review.py](../../examples/sdk/scoped-generation/test_staged_review.py) · [test_saved_session.py](../../examples/sdk/scoped-generation/test_saved_session.py) · [test_patterns.py](../../examples/sdk/scoped-generation/test_patterns.py) · [test_rhythm_demo.py](../../examples/sdk/scoped-generation/test_rhythm_demo.py) |
| <a id="delete"></a>フレーズ削除 | 0.15.0-rc.1 · 候補。1パート限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.15.0-rc.1.json) |
| <a id="stretch"></a>フレーズの伸縮 | 0.16.0-rc.1 · 候補。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.16.0-rc.1.json) |
| <a id="transpose"></a>フレーズの移調 | [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · 公開プレビュー。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.17.0-rc.1.json) |
| <a id="recognition"></a>楽譜認識 | WindowsのPython CLIで付属PDFと模擬PNGの上下の符幹・音符間隔2種を検証。Core候補16件が一致、異常32件を保留。実機スキャン・DAWは未検証。 | [楽譜認識](../../examples/sdk/score-recognition/README.md#printed-spacing) |

#### 音源・エフェクト

| 機能 | 対応版・検証範囲・制限 | 根拠 |
|---|---|---|
| <a id="keys"></a>Keys DSP · 0.26.0-rc.1 | Windows 11 x64、48 kHz、480フレーム。通常の復帰は8192フレームまで。停止中は最大32768フレームを処理し、途中で失敗した場合は元の音源を保持。無音WASAPIで24回すべての再充填元が一致。復帰だけで10 ms超は8回。出音とDAW適合は未確認。 | [--long-gap](../../examples/sdk/keys-recovery/README.md#long-gap) · [WASAPI](../../examples/sdk/keys-recovery/README.md#refill-pairs) · [Start](../../examples/sdk/keys-recovery/README.md#restart-stages) · [CPU](../../examples/sdk/keys-recovery/README.md#cpu-batch) |
| <a id="delay"></a>Ping Pong Delay | rc.5 · Windows x64のステレオ実装例。44.1/48 kHzでDry/Wet変更中の反復音をオフライン検証。実DAWの処理期限は未検証。 | [ping-mix.csv](../../examples/sdk/effects-host/ping-mix.csv) |
| <a id="feedback"></a>Feedback | Dry/Wet 50%固定でフィードバック変更36地点と次の反復音を照合。リミッターなし。 | [ping-returns.csv](../../examples/sdk/effects-host/ping-returns.csv) |
| <a id="both"></a>Dry/Wet + Feedback | Dry/Wetとフィードバックの同時変更を72地点とその次の反復音で検算。 | [ping-both.csv](../../examples/sdk/effects-host/ping-both.csv) |
| <a id="seek"></a>再生位置の移動 | 両方の変更を含む停止中のシーク36地点で波形とメーター履歴が連続再生と一致。 rc.5 · Windows x64 · 44.1/48 kHz · 2系統の固定ディレイを64フレームで切り替え、オフラインのシーク44地点で波形とメーター履歴が一致。実DAWの処理期限は未検証。 切り替え途中で方向を反転し、停止中のシーク50地点で波形とメーター履歴が連続再生と一致。 | [ping-both-seek.csv](../../examples/sdk/effects-host/ping-both-seek.csv) · [ping-time-seek.csv](../../examples/sdk/effects-host/ping-time-seek.csv) · [ping-time-reverse.csv](../../examples/sdk/effects-host/ping-time-reverse.csv) |
| <a id="pitch"></a>Pitch | [C99境界試験](../../tools/pitch_edge_study.md#edge-native) · Windows x64、Node 24 と導入済み C ABI 1 または C++17 で各12件一致。44.1 kHz モノラルの単一有声区間。SDK外の試作。実DAW・聴感未確認。 [聴き比べ](../../tools/pitch_edge_study.md#edge-listen) · f2 ＋200セント、Edge 159で消音再生、模擬回答6件のみ。 [編集位置の比較](../../tools/pitch_edge_study.md#offsets) · 重複を含む52区間、C99で156件再現。312端中14端を調整。Edgeは消音再生のみ。 [C99平滑化](../../tools/pitch_edge_study.md#smooth-native) · WAV全156件がPythonと一致。4端を調整、308端は不変。 [Audio Editing](../../tools/audio_editing.md#ja) · Python試作で44窓と12窓を照合、12件再現。ワープ処理は計画段階。 | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) |

#### 歌声合成・MIDI

| 機能 | 対応版・検証範囲・制限 | 根拠 |
|---|---|---|
| <a id="singing"></a>singing-host/1 | 試験用ソースのみ。 受信用キットは展開後に再ビルド済み。 Windows x64で2声・ミックス・6区間の一致を確認。実DAWと実時間は未検証。 | [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) |
| <a id="midi"></a>MIDI · SMF 1 | クリップ分割・声部の並べ替え・歌詞編集後に3番と16番を復元。音符や終端が異なる7件を拒否。元MIDIのPPQと拍子列が一致する場合に24・12・36クロックのクリック間隔を復元。トラックIDごとに1～16を重複なく指定。並べ替え後も元MIDIから3番・16番を復元。重ならない2クリップを書出レポートで復元。MIDI単体では各声部1クリップ。Windows Python 3.12.14の試験で各4096件を個別に確認。DAW未検証。 | [Windows Python 3.12.14の試験](../../examples/sdk/singing/check_import_smf.py) |

#### 音源分離・解析

| 機能 | 対応版・検証範囲・制限 | 根拠 |
|---|---|---|
| <a id="analysis"></a>audio-analysis | Windows x64、Python 3.12.14で44.1 kHzモノをオフライン検証。DAW未検証、自動適用なし。 [発音直前の音量](../../examples/sdk/audio-analysis/prelevel.md) · ピアノ13録音26区間。 [楽器別の発音時刻](../../examples/sdk/audio-analysis/instruments.md) · 独奏4楽器、8録音16区間。 [弦楽器の前倒し補正](../../examples/sdk/audio-analysis/strings-advance.md) · 弦楽器4録音の別20区間で10 msの前倒しを検証。 onset-string-misses/1 · [同音再発音の検証](../../examples/sdk/audio-analysis/string-misses.md) · 弦楽器20区間の24件を追跡。 onset-string-ranking/1 · [弱いピークの選別](../../examples/sdk/audio-analysis/string-ranking.md) · 区間ごとに1・3・5件追加し4方式を比較。 | [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| <a id="attacks"></a>pitch-comb | Windows x64、インストール済みrc.3とPython 3.12.14で、歌手1人の4テイクを[36条件で測定](../../tools/separation_attacks.md)。冒頭40ミリ秒の声の実効値は2.18〜10.33 dB低下。高速歌唱は未検証です。 [試作フィルター](../../tools/separation_attacks.md#filter)で36条件中29条件の双方向の漏れが減少。11条件で実効値が低下。SDK未搭載です。 | [HPSS / pitch-comb](../source-separation/README.md) |
| <a id="separation"></a>HPSS / pitch-comb | [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64の独立Cホストから動的モジュールを読み込み、共有版・静的版でHPSSとpitch-combのモノラル・ステレオ処理、進捗、キャンセルを確認。オフライン専用。実DAW・VST3は未検証。 [公開版の検証記録](../../docs/releases/receipts/source-separation-v2026.12.21-rc.4.json) [separation-host/1](../../examples/sdk/separation-host/README.md#ja) · Windows x64、rc.4を使うC++17のオフライン参照例。編集・取り消し・再実行・再オープン後の古い結果を破棄。全音声をコピー。実DAWは未検証。 [separation-host/2](../../examples/sdk/separation-host/README.md#blocks) · Windows x64、rc.4のブロック処理例。8 kHzでモノラル180秒・ステレオ90秒に各37フレームを加えて検証。一時ファイルを使うオフライン処理です。 [separation-host/3](../../examples/sdk/separation-host/README.md#wav) · Windows x64、Python 3.12.14、rc.4でWAV保存を検証。12条件で2本のPCM16 WAVが一括処理と一致。失敗時の破棄8件。DAWへの取り込みは未検証。 | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) |

#### ホストでの再生

| 機能 | 対応版・検証範囲・制限 | 根拠 |
|---|---|---|
| <a id="mac-playback"></a>macOS · VST3 | [Core Audio](../../docs/MAC_PLUGINS.md#core-audio) · 停止後に同じVST3音源で別の範囲を試聴し、新規音源の左右PCMと完全一致。 48 kHzの消音出力で、停止指示と切断の両方で余韻の後に無音になり、次の音が鳴らないことを確認。 VST3の可変テンポ試聴とオフライン途中停止を44.1・48・96 kHzで確認。既定出力は48 kHzで消音前の左右PCMが一致。実DAWとスピーカーは未検証。 | [Macの参照ホストでゲイン変更・逆操作・状態復元を検証。Apple SiliconとRosettaでの結果](../../docs/MAC_PLUGINS.md#ja) |

<a id="dsp"></a>
## 3. DSP・エフェクトカタログ

ブロックは連続音声を分割して処理する経路です。実時間での処理期限は使用ホストで確認してください。ファイルはオフライン例です。チャンネル数は記載の経路に限ります。Mはモノラル、Sはステレオ、Nは準備時の設定数です。

| 処理 | CH | 経路 | 効果と制限 |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.ja.md#portable_dsp_c_process_gain) | Float32 × N | ブロック | サンプルを直接増幅・歪み処理。固定ゲインでは自動クリップしません。 |
| [Gain ramp / Delay](../abi/README.ja.md#portable_dsp_c_delay_create) | N | ブロック | 音量変化を滑らかにする、または一定フレーム遅らせます。ブロック間で履歴を保持します。 |
| [Ping Pong Delay](../../examples/sdk/effects-host/README.md#ja) | S | ファイル | 左右交互に反復音を鳴らし、原音との混合比やフィードバックを変えます。 [状況](#delay) |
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
## 4. フォーマット対応一覧

読み書きは対象データの操作、入出力は別の制作工程への受け渡しです。対応は記載した範囲に限ります。

| 形式 | 読み取り | 書き込み | 取込 | 書出 | 変換と制限 |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | スコア | 指定範囲 | Lite | Lite | Liteに縮小する前に再展開で内容が戻るか確認。 |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | スコア・素材 | OSTFP | 保存にはSDKを使用。Cの事前確認は可否を報告します。 |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | コード進行、メロディー、セクション。Coreから縮小するときは省略を確認。 |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core内のイベント / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#ja) | [.mid¹](../../examples/sdk/singing/import-smf.md#ja) | ¹ 歌声のPython実行例。各声部は単音。テンポ・拍子変更を双方向に変換。 トラックIDごとに1～16のチャンネルを重複なく指定します。 発音・声質は対象外。 SVP・VSQ/VSQX・VPR・UST/USTXの直接入出力は未実装です。 MIDI単体では各声部1クリップです。対応する書き出しレポートがあれば、重ならないクリップを復元できます。 [状況](#midi) |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | テンポ・反復 | — | Core / OSTFP | — | 反復を確認後に候補を作成。楽譜全体の往復は未確認。 |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | オフライン処理例。レートとチャンネル数は処理ごとに確認。 |

<a id="hosts"></a>
## 5. ホスト・プラグイン互換性一覧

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

[macOS · Core Audio](#mac-playback)

<a id="engines"></a>
## 6. エンジン・外部依存関係一覧

| 経路 | 実行主体 | 外部の必要条件 | モデル |
|---|---|---|---|
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | 内蔵合成の実行例 | 不要 |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | 合成にはCPythonが必要です。確認済みの配役はC++17だけで再生できます。 | エンジン次第 |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | 独立したCPUライブラリ。音高指定時は区間と周波数が必要です。 [状況](#attacks) | 不要 |
| [Portable DSP](../portable-dsp/README.md) | C++17 | 別途ビルド。Cから使う場合はC ABIを有効化。 | 不要 |
| [Tools](../../examples/sdk/tool-session/README.md) | ホスト＋アダプター | 対応モジュール、ホストの許可、合意した操作が必要です。 | プラグイン次第 |

<a id="integration"></a>
## 7. 統合・検証状況一覧

[Studioの操作別結合状況](../../docs/STUDIO_INTEGRATION.ja.md) · Studio欄から公開mainとローカル開発版の接続経路を確認できます。参照ホストの試験結果はそのホストに限ります。

| 対象 | 単体 | C ABI | 外部アプリ・参照ホスト | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [SDK接続](../../docs/STUDIO_INTEGRATION.ja.md#ostfp) |
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | 外部楽譜ソフトの書出結果とMIDI再生順を照合 | [独自・開発版でSDK接続](../../docs/STUDIO_INTEGRATION.ja.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [開発版でオフライン接続](../../docs/STUDIO_INTEGRATION.ja.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [状況](#pitch) | [Studio独自](../../docs/STUDIO_INTEGRATION.ja.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[状況](#separation) | [未確認](../../docs/STUDIO_INTEGRATION.ja.md#separation) |
| 歌声 | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [Studio独自](../../docs/STUDIO_INTEGRATION.ja.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3接続](../../docs/STUDIO_INTEGRATION.ja.md#tools) |
