# OSTF StudioとSDKの結合状況・判定基準

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK対応表](../sdk/features/compatibility.ja.md) · [機能別成熟度](../sdk/features/maturity.ja.md)

公開版はmain列、最新の開発版はC列を参照してください。A・BはCに統合された旧開発版です。機能名から成熟度表を開けます。↳ は個別の操作です。

**● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外**

● はStudioがSDKまたは共通のTools契約を使う経路を確認した印です。× は確認した経路が別実装という意味です。? は呼び出しや結果を確認できず、記載のない原因は不明です。既存の試験記録を参照し、今回の再試験は行っていません。機械支援で作成しました。

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · ローカル開発版 · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)
- B · `codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)
- **C** · `codex/track-inspector` · `bd9b403132d62eec9b331ce71bb7d23f9d2858bd` · [SDK 1.1.29](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/6cd49f4faa445822ec61a1b247a1bd70b5685dbe)

Cで継続している処理のA・B表記は元の実装の参照先です。Cの根拠はWindows x64の HANDOFF.md と docs/SDK_REPLACEMENT_AUDIT.md です。

`README.md` = `third_party/ostf-sdk/README.md` · `sdk_writer.py` = `src/ui/sdk_writer.py` · `SDK_REPLACEMENT_AUDIT.md` = `docs/SDK_REPLACEMENT_AUDIT.md`

[DAW機能別のSDK成熟度](#daw) · [ファイル変換](#area-conversion) · [スコア・プロジェクト](#area-files) · [ピアノロール・MIDI編集](#area-midi-editing)

[記譜・楽譜編集](#area-notation) · [音楽生成・コードと各パート](#area-arrangement) · [複数小節の編曲とリズム](#area-composition) · [既存の演奏を残した部分再生成](#area-regeneration)

[生成案の比較・試聴・採用](#area-generation-review) · [再生制御・テンポ・拍子](#area-transport) · [音源・DSP](#area-sound) · [音程・音声編集](#area-pitch)

[歌声合成・発音と配役](#area-voice) · [歌い方の調整と聴感評価](#area-voice-expression) · [歌声のホスト連携・再生・再合成](#area-voice-host) · [音声解析・発音位置・音高・テンポ・文字起こし](#area-analysis)

[ノイズの点検と低減](#area-noise) · [音源分離とWAV書き出し](#area-separation) · [Tools・探索と機能交渉](#area-tools) · [Tools・スコア編集と保存](#area-score-tools)

[Tools・プロジェクト同期](#area-project-sync) · [Tools・プラグイン操作](#area-plugin-control) · [プラグイン形式別の接続](#area-plugin-formats) · [ネットワークと共同制作](#area-network)

<a id="daw"></a>
## DAW機能別のSDK成熟度

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [OSTFPの読込・保存](../sdk/features/maturity.ja.md#daw) | ◐ | ◐ | ◐ | ◐ | スコアとパッケージを開く。5.4／6.0系のスコアと対応するOSTFPを判別し、概要を表示。全項目の編集可否は別。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | 読込を確認。全項目の編集は未確認。 |
| [再生・停止・ループ（フレーム制御）](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [マルチトラック録音](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [MIDIリアルタイム録音](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [MIDIファイル交換](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | PPQ方式。保存前に欠落を確認。 |
| [テンポ・拍子マップ](../sdk/features/maturity.ja.md#daw) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>テンポ・拍子 → BPMの比と拍のグループ · B `sdk_writer.py:277` | 保存済みの変化点が対象 |
| [オーディオクリップ編集（トリミング・移動）](../sdk/features/maturity.ja.md#daw) | ? | ? | ◐ | ◐ | リージョン移動 → コピー上で開始Tickを変更 · B `sdk_writer.py:61`<br>トリミング → コピー上で素材の開始フレームと長さを変更 · B `sdk_writer.py:63` | 別コピーに限定。非対応素材や機器依存で拒否される場合あり。 |
| [テイク選択・コンピング（反復ごとの選択）](../sdk/features/maturity.ja.md#daw) | ? | ? | ◐ | ◐ | 反復の1回を指定 → Comp選択・無音化・既定に戻す変更をコピーに反映 · B `sdk_writer.py:68`<br>保存済み音声設定 → 反復ごとの上書きとサイドチェイン経路を点検 · B `sdk_writer.py:785` | 左記の処理に限定 |
| [録音のタイムストレッチ・ワープ](../sdk/features/maturity.ja.md#daw) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | DAWproject書出時のみ。clip_stretchがないと音程維持を拒否。実時間ワープは未確認。 |
| [モノ音声のオフライン移調](../sdk/features/maturity.ja.md#daw) | ? | ? | ● | ● | B · 単音を指定して補正 → 別WAVに書出<br>Windows x64の16／44.1／48 kHzで参照PCMと完全一致、音高中央値の差は1e-8 Hz以内。聴感・画面操作は未検証。 `HANDOFF.md` · `tests/sdk_pitch.py` | 連続して音高を測定できる単音に限定 · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| [取り消し・やり直し](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [鍵盤音源の合成](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [サンプラー・ドラムパッド](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [チャンネルミキサー](../sdk/features/maturity.ja.md#daw) | × | × | × | × | 再生中のエフェクトとメーター。再生とミキサーはStudio側。準備済みC ABIの実時間経路への置き換えは未確認。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Studio独自処理 |
| [バス・センド・サイドチェイン](../sdk/features/maturity.ja.md#daw) | ? | ◐ | ? | ◐ | サイドチェイン圧縮。主音声と検出用WAVを渡すオフライン経路。Windowsで照合記録あり。 A `HANDOFF.md:59` | サイドチェイン圧縮のみ確認 |
| [直列インサート処理](../sdk/features/maturity.ja.md#daw) | ? | ◐ | ? | ◐ | 保存済みグラフからWAV出力。Pythonの直列レンダラーで対応グラフを処理。全エフェクトの一括対応を意味しない。 A `sdk_writer.py:361` | オフラインWAV出力に限定 |
| [パラメーターの自動制御](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [外部プラグイン利用](../sdk/features/maturity.ja.md#daw) | ◐ | ◐ | ◐ | ◐ | VST3の検出と編集提案。スキャンしたVST3から提案を取得。対象や対応する操作を確認してから編集。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | 編集提案の受信まで。全プラグイン操作の確認は未実施。 |
| [ラウドネス・周波数分析](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [トラックのフリーズ](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [ミックスダウン・WAV書出](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [ステム書き出し](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [ネットワークと共同制作](../sdk/features/maturity.ja.md#daw) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [プロジェクト間の音符交換](../sdk/features/maturity.ja.md#daw) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | SDK経由で別ファイルを作成。通常の保存処理は独自。外部DAWでの再生は未確認。 |
| [歌手の割当と歌声の再現](../sdk/features/maturity.ja.md#daw) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | 1インスタンス1声部。2声部は別々に検証。 |

<a id="studio-files"></a><a id="musicxml"></a><a id="area-conversion"></a>
## ファイル変換

**C · Convert → SDK file conversion** · 損失を確認し、承認後に新規ファイルを保存。標準のPython環境で78経路、追加コーデック導入時は計87経路で保存を確認。件数は変換方向別です。手動の画面操作と他社製品での再生は未確認。 `tests/sdk_conversion.py --all-routes`

**Windows x64での一時結合試験** · Studio `9db97165` の `tools/bundle_sdk_python.py` を一時複製し、SDKのGitオブジェクトからZIPを作成。追加コーデックを有効にして、再作成したZIPと、wheelに別途 `sdk/theory/ostf_theory.py` を組み合わせた構成の両方で87経路を保存まで確認しました。wheel単体には理論モジュールが含まれません。試験では変換先選択時にJSONを渡しました。`src/ui/SdkConversion.cpp` に設定欄がありますが、画面操作とmacOS arm64は未検証です。`src/ui/MainComponent.cpp` の通常のDAWproject読込・保存と歌声書出は独自処理です。下表の同梱版と判定は据え置きです。

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [OSTFPのスコア取出・格納](../sdk/features/maturity.ja.md#scope-package-conversion) | ? | ? | ? | ● | C · OSTFP ↔ Core | スコアのみの格納。省略した素材は復元できません。 |
| [スコアとMIDIの相互変換 · SMF 0/1](../sdk/features/maturity.ja.md#scope-score-midi) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | PPQ方式。保存前に欠落を確認。 b12365aの標準書出と全曲・単一トラックの20件でイベント一致。一時接続で9件保存。通常保存とドラッグ操作は独自。 b12365aの読込関数とコード23種×2通りで一致。一時接続でOSTF・OSTFPからMIDI経由でコードを復元。 b12365aの読込関数と再発音・ドラム・演奏イベント5種を8件照合。IDと消音強度を除く。一時接続でSMF 0/1を各1件保存。 一時接続でSMF 0/1から各2形式を保存。読込関数で1.2は2トラック編集可、2.0は概要のみ。画面操作は未確認。 00ecea0 のCore 5.2読込・書出で演奏なしのSMF 0・1・単独パートを照合。GUI・macOS未検証。 未保存の1音で、音符指定の1とトラック設定の7を3形式で照合。 7fbdaecのホストスクリプトとC++20でCore 6・OSTFP 2の曲末延長6件が一致。GUIのドラッグ操作は未検証。 7fbdaecのスクリプトとC++20でチャンネル1・7のコード変換7経路が一致。GUI未検証。 7fbdaecのスクリプトとC++20でCore 6・OSTFP 1.2/2.0経由の再結合6件が一致。GUI未検証。 [Windows x64で曲末計算・ランニングステータスを含む48件がバイト一致。PythonスクリプトとC++20も各10件一致。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#midi-extent) [Windows x64でテイク2候補と編集済みの終端を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-comps) |
| [ChordPro書き出し](../sdk/features/maturity.ja.md#scope-chordpro) | ? | ? | ? | ● | C · Core → ChordPro | 7fbdaecのホストスクリプト単体でCore 6とOSTFP 2の編集中の歌詞が一致。GUIは独自処理を使用中。 |
| [ステレオ音声書き出し · 7形式](../sdk/features/maturity.ja.md#scope-rendered-audio) | ? | ? | ? | ● | C · render_worker · PyAV 16.0.1 | ステレオの既存ファイル、44.1／48 kHz、16 MiBかつ400万フレーム以下。Opusは48 kHz。導入済みコーデック限定。 |
| [音声素材の相互変換 · WAV、AIFF、FLAC](../sdk/features/maturity.ja.md#scope-pcm-exchange) | ? | ? | ? | ● | C · WAV / AIFF / FLAC | SoundFile 0.13.1が必要 |
| [MIDIイベント相互変換 · SMF 0/1](../sdk/features/maturity.ja.md#scope-midi-events) | ? | ? | ? | ● | C · SMF 0/1 ↔ MIDI events | イベントのファイル交換。実機収録は別。 開発版の音符一覧→SMF 1をC++20で照合。追加トラックのドラッグ処理への接続は未確認。 |
| [DAWproject相互変換](../sdk/features/maturity.ja.md#scope-exchange-dawproject) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | 別ファイルへの変換で録音のみ、ノートとミキサーのみ、混在を確認。通常の読込・保存は独自。 [DAWprojectの結合試験](#dawproject-tests) 00ecea0 の通常関数でチャンネル10のGMドラムと10・3混在の旋律トラックを照合。GUI・macOS未検証。 00ecea0 の読込・書出関数で2トラックとマスターの音量ゼロとミュートを照合。両方向で zeroGainAtMinus100Db が必要。 00ecea0 の未保存ノート、音量、パン、ミュート、ソロ、MIDI割当を通常書出と照合。Core 5.2・6.0とOSTFP 1.2・2.0は一時ホストで検証。通常保存は独自。 ステップ3点・直線2点のパンも照合。 00ecea0 で1920ティックの周期を4800まで伸ばし、末尾480ティックを含む3音を照合。一時ホストとC++20でCore 6・OSTFP両版の取込結果に対応表を添えて周期を復元。アプリ本体は未確認。 一時ホストとC++20で両版の録音ループを3区間に展開して往復。両版で対応表を使い録音と音符のループを同時に復元。編集後の対応表は無効。 両版で共有録音の再生範囲と入れ子の開始位置を往復。一時ホストとC++20で両版のWAVの親子関係、共有IDと再生終了位置を復元。未変更のファイルと対応表が必要。 両版で3点の伸縮マーカーとWAVを照合。4点は2.0で確認。区間境界の音質は未検証。 両版でパンの段階8点・直線11点、テンポ変更をまたぐ音量4点、WAV一致を確認。クリップごとの曲線はトラックに展開。 音量をPCM24に反映し両版で7000フレームを照合。音量曲線は残さずパンは保持。 同名の2トラックで3曲線をIDで振り分け、片方の録音ループ7000フレームと他方のWAV原本を照合。 両版で混在パン1本を直線化し、別の段階補間は保持。4800ティック目の点と長さ4801を再取込で照合。 [先行音を曲中の0・120ティックに保持。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64で曲長省略とクリップ終端を越える音符を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64でテイク2候補と編集済みの終端を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-comps) [先行音1回、反復音3回と共有WAVを2往復で照合。](../examples/sdk/conversion-host/README.md#daw-loop-window) [持続音の途中から再生し、反復の両端を照合。](../examples/sdk/conversion-host/README.md#daw-loop-cursor) [再生終了位置、末尾の無音、反復時の長さを照合。](../examples/sdk/conversion-host/README.md#daw-note-stop) [共有音符を参照ごとに展開。](../examples/sdk/conversion-host/README.md#shared-note-stops) [テンポ変更をまたぐ1秒を960 PPQで1530ティックに換算。](../examples/sdk/conversion-host/README.md#seconds-note-placement) [秒単位の子クリップを別トラックへ配置。](../examples/sdk/conversion-host/README.md#nested-note-seconds) [0.25秒の反復を480・415・350ティックで確認。](../examples/sdk/conversion-host/README.md#note-content-seconds) [レーン直下と参照先を415・350ティックで確認。](../examples/sdk/conversion-host/README.md#lane-seconds) [入れ子の0.5秒の音符を830・700ティックで確認。](../examples/sdk/conversion-host/README.md#nested-second-gates) [一覧・レーンの共有参照を18通りで往復。](../examples/sdk/conversion-host/README.md#shared-second-lists) [時間単位の継承を18通りで往復し、WAVのフェードも照合。](../examples/sdk/conversion-host/README.md#lane-clocks) [秒指定のパン・音量を8通りで往復。](../examples/sdk/conversion-host/README.md#seconds-automation) [共有クリップ内のパン・音量を8通りで往復。](../examples/sdk/conversion-host/README.md#local-seconds-automation) [混在するパン補間を12通りで往復。](../examples/sdk/conversion-host/README.md#mixed-clip-pan) [共有元と参照先の時間単位を18通りで往復。](../examples/sdk/conversion-host/README.md#shared-lane-clocks) [録音の共有参照を36通りで往復。](../examples/sdk/conversion-host/README.md#shared-audio-clocks) [入れ子の音符参照](../examples/sdk/conversion-host/README.md#nested-lane-references) [共有録音と制御点](../examples/sdk/conversion-host/README.md#shared-placement-clocks) [録音と制御点の一括配置](../examples/sdk/conversion-host/README.md#mixed-seconds) [伸縮付き録音の相対配置](../examples/sdk/conversion-host/README.md#relative-warp-placement) [録音ループの再生時間](../examples/sdk/conversion-host/README.md#audio-loop-stops) [入れ子の録音ループ](../examples/sdk/conversion-host/README.md#placed-loops) [共有録音の親子構造](../examples/sdk/conversion-host/README.md#shared-wav-layout) [伸縮点と共有参照](../examples/sdk/conversion-host/README.md#shared-warp-layout) [共有録音のパンと音量](../examples/sdk/conversion-host/README.md#shared-automation-layout) [トラックとクリップの制御](../examples/sdk/conversion-host/README.md#track-automation-layout) [入れ子の制御曲線](../examples/sdk/conversion-host/README.md#nested-track-layout) [音符トラックの制御曲線](../examples/sdk/conversion-host/README.md#note-envelope-layout) [音符と制御の混在](../examples/sdk/conversion-host/README.md#mixed-note-layout) [複数の音符群](../examples/sdk/conversion-host/README.md#split-note-layout) [音符の共有参照](../examples/sdk/conversion-host/README.md#linked-note-layout) [入れ子の参照配置](../examples/sdk/conversion-host/README.md#placed-note-layout) [親クリップの再生範囲](../examples/sdk/conversion-host/README.md#parent-note-windows) [音符参照の分岐](../examples/sdk/conversion-host/README.md#branched-note-layout) [直書きと参照の混在](../examples/sdk/conversion-host/README.md#mixed-reference-branches) [部分再生からの復元](../examples/sdk/conversion-host/README.md#partial-note-visits) [子クリップの再生範囲](../examples/sdk/conversion-host/README.md#inline-note-windows) [反復ごとに分割](../examples/sdk/conversion-host/README.md#split-branch-windows) [単独クリップ](../examples/sdk/conversion-host/README.md#standalone-note-windows) [途中再生](../examples/sdk/conversion-host/README.md#later-note-loop-visits) [共有元のループ](../examples/sdk/conversion-host/README.md#shared-note-loop-sources) [親クリップ内の共有元](../examples/sdk/conversion-host/README.md#nested-shared-sources) [親トラックの継承・明示指定で各48例が960 PPQで一致](../examples/sdk/conversion-host/README.md#nested-shared-lanes) [空トラックを含む2トラックへの振り分けで96例一致](../examples/sdk/conversion-host/README.md#empty-note-destinations) [パンは12例一致。従来出力で欠落した音量カーブ8例をSDKで保持。](../examples/sdk/conversion-host/README.md#note-destination-layouts) [子レーン48例で音符とパンが一致。従来出力で欠落した音量カーブ48例をSDKで保持。](../examples/sdk/conversion-host/README.md#nested-note-destinations) [親子の音符群をWindowsで96件比較し2272音が一致。従来の再書出では音量カーブ96本が欠落。](../examples/sdk/conversion-host/README.md#mixed-depth-groups) [カーブのない親子・兄弟レーンをWindowsで72件比較し、1,032クリップと1,704音が一致。](../examples/sdk/conversion-host/README.md#plain-note-groups) [子レーンの音符群が1つの場合をWindowsで48件比較し、688クリップと1,136音が一致。](../examples/sdk/conversion-host/README.md#single-note-group) [秒単位の子レーンをWindowsで24件比較し344クリップと568音が一致。](../examples/sdk/conversion-host/README.md#nested-seconds) [Windowsで48件の空クリップの位置と長さを復元。](../examples/sdk/conversion-host/README.md#routed-tail) [Windowsで48件を比較し、空クリップ144個の位置と長さが一致。](../examples/sdk/conversion-host/README.md#routed-markers) [Windowsで48件を比較し、空クリップ144個の名前と有効・無効が一致。](../examples/sdk/conversion-host/README.md#routed-attributes) [Windowsで48件を比較し、1024文字の名前144個を保持。](../examples/sdk/conversion-host/README.md#compact-tail) [Windowsで48件を比較し、延べ1152個の空クリップ名と状態が一致。](../examples/sdk/conversion-host/README.md#repeated-tail) [通常トラックの空クリップ324個をWindowsで24件照合。](../examples/sdk/conversion-host/README.md#local-markers) [Windowsで各トラック2組の拍単位の配置を24件照合。](../examples/sdk/conversion-host/README.md#local-groups) [Windowsでパン72点を24件照合。音量はSDK側のみ検証。](../examples/sdk/conversion-host/README.md#local-curves) [Windowsで拍・秒指定24件のパン96点を照合。](../examples/sdk/conversion-host/README.md#local-clocks) [秒指定クリップをWindowsで48件照合し音符192個・パン96点が一致。](../examples/sdk/conversion-host/README.md#local-clip-clocks) [Windows x64、fbc263ee。拍・秒混在48件で音符192個とパン96点が一致。元のホスト試験はmidi-notesで停止。試験側の照会にformatKindsを指定し15経路の例をメモリ上で追加すると、既存Pythonホストで102経路中93経路を保存。LibreSVIPとSoundFile追加時は102経路すべてを保存。MIDI音符JSONは別途C++20で確認。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#format-kinds) [Windows x64、fbc263ee。試験用コピーにmidi-notesの拡張子対応、identifyJsonとidentifiedSha256を追加。入力例と任意コーデックを補い103経路を保存。独立プロセスでも45バイトのSMFが一致。元のホストは音符JSONを誤判定。GUIとmacOSは未検証。](../examples/sdk/conversion-host/README.md#identify-json) [Windows x64の試験用ホストで譜面IDを照会。第2パートのMusicXML・MXL・PDF出力9件が単独出力と一致。実際の編集画面との接続は未検証。](../examples/sdk/conversion-host/README.md#notation-parts) [Windows x64で2声の各トラックから譜面全体を出力。C++20とPythonスクリプトで各18件一致。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#notation-track) [MSVCで6件照会。ファイル全体のハッシュ付きでスクリプトから18件出力。再梱包をプレビュー前に検出。](../examples/sdk/conversion-host/README.md#notation-source) 全音符を別トラックへ送る親クリップが連続する追加48例も一致。 一部・全音符を別トラックに振り分けた96例で中間スコアと再読込のクリップ順が一致。 Windows x64の従来読込と80例・844クリップ・1456音が960 PPQで一致。 Windows x64の従来読込と48例・296クリップ・496音が960 PPQで一致。 Windows x64でループ途中から再生した48例・292クリップ・428音が従来読込と960 PPQで一致。 Windows x64の従来読込と56例・248クリップ・360音が一致。 Windows x64の従来読込とSDKで28例・156クリップ・220音が960 PPQで一致。画面操作は未検証。 Windows x64の一時接続とC++20で各8件一致。通常の読込・保存は未検証。 [Windows x64の一時接続でCore 5.2とOSTFP 1.2を確認。別トラックにループがある例で、再読込時に既存経路は960 tick、SDKは3300 tickを保持。画面とmacOSは未検証。](../examples/sdk/conversion-host/README.md#loop-tail) |
| [MusicXML相互変換](../sdk/features/maturity.ja.md#scope-musicxml-roundtrip) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | 既定は冒頭テンポ必須。開発版を一時接続しホスト試験で未記載時に120 BPMを指定、既存96 BPMは維持。通常の楽譜編集はStudio独自。 一時接続で合唱譜の入出力8件を照合。読込関数では1.2は編集対象2トラック、2.0は概要のみ。通常の画面操作は未検証。 a0ea243の読込・編集・保存関数で4譜例を再保存、先頭音を半音上げた別コピーも保存。一時接続とC++20でXML／MXLの16件の歌詞・音高・時間を照合。GUI未確認。 a0ea243の編集・保存関数で4譜例の開始を遅らせる、短縮する、短縮と音高変更を併用する計12件を保存。一時接続とC++20でXML／MXL計24件の歌詞・音高・開始・長さ・時間軸が一致。GUI未検証。 a0ea243の編集・保存関数で4譜例へ音符を追加し、和音の歌詞なし音を削除・差し替え。一時接続とC++20でXML／MXL計12件の音符・歌詞の割当・時間軸を照合。GUI未検証。 a0ea243の歌詞編集・保存関数で既存3件、新規音符4件。一時接続とC++20でXML／MXL計14件の歌詞・発音位置・音高・時間軸を照合。複数歌詞のある音の直接編集はホスト側で拒否。GUI未確認。 a0ea243の表示歌詞編集6件を表示・歌唱の両設定で、読み3件を表示文字として出力。一時接続とC++20でXML／MXL計30件の文字、声部、音符、時間軸を照合。GUI未確認。 a0ea243のreadMusicXmlと拍単位4種×付点有無×分解能3種で速度・音符・曲長が一致。一時接続とC++20で8変換。MXLは展開後のXMLを関数で確認。GUI未検証。 a0ea243 の読込関数で4点の位置と速度が一致。XML／MXLの8変換を一時ホストとC++20で確認。GUI・macOS未検証。 a0ea243 で分数コード16種を照合。8変換のセクション名はSDKで確認。Studioの読込関数はリハーサル記号を取り込まない。GUI・macOS未検証。 a0ea243 の読込関数で長短調30通りと1920 tickの転調を照合。8変換は一時ホストとC++20で確認。GUI・macOS未検証。 a0ea243 で移調38例の実音が一致。8変換で譜表の調号と実音を確認。Studio読込関数の調は記譜調、SDKの曲全体の調は実音。GUI・macOS未検証。 a0ea243 はコード名をそのまま読むため concert を指定。written はSDKで記譜音から実音へ換算。GUI・macOS未検証。 7fbdaecのホスト単体とC++20で運指付きXML・MXLの6往復が一致。GUI未検証。 7fbdaecのホスト単体とC++20で打楽器の6往復が一致。GUI未検証。 7fbdaecのホスト単体とC++20で採用した第2パートの出力が一致。編集画面との結合は未検証。 SDKの併記譜6往復が一致。調弦とカポはレポートにのみ保持。 C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) · [TAB 1～2声](../examples/sdk/conversion-host/check_adopted_tab_voices.py) 書式を変えた併記譜で取込6経路を確認。 [960 PPQの音符・休符188個とカポ省略を照合。](../examples/sdk/conversion-host/README.md#duration-only) [有音高楽器1件と共通チャンネル16を照合。](../examples/sdk/conversion-host/README.md#pitched-instrument) [未指定を含む8パートの楽器設定を往復。](../examples/sdk/conversion-host/README.md#assigned-parts) [旋律と打楽器のパート順を入れ替えて照合。](../examples/sdk/conversion-host/README.md#mixed-percussion) [打楽器136打、部分連桁は前後各8本。](../examples/sdk/conversion-host/README.md#kit-offbeat) |
| [MusicXML 4.0・部分取込](../sdk/features/maturity.ja.md#scope-musicxml) | ? | ● | ? | ● | 冒頭テンポの取り込み。単体Core 6.0のコピーに適用。元ファイルの変更は行わない。 A `sdk_writer.py:703`<br>反復・演奏順の取り込み。小節対応表を使い、Core 6.0またはOSTFP 2.0の再生順を設定したコピーを作成。 A `HANDOFF.md:89` | 再生情報のコピーに限定。楽譜全体の読込はStudio独自。 |
| [圧縮MXL相互変換](../sdk/features/maturity.ja.md#scope-mxl) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | 既定は冒頭テンポ必須。開発版を一時接続しホスト試験で未記載時に120 BPMを指定、既存96 BPMは維持。通常の楽譜編集はStudio独自。 |
| [MusicXML 4.0 · Python CLI書出](../sdk/features/maturity.ja.md#scope-xml-export) | × | × | × | ? | Studio → writePartXml · `ScoreView.cpp:434` | Cはワーカー経由。Python CLIの直接呼び出しは未確認。 運指と弦・フレットをCLIで往復。 |
| [楽譜認識 · PDF / PNG → OSTF](../sdk/features/maturity.ja.md#scope-recognition) | × | × | × | × | Audiveris → MXL → MusicXML | StudioはAudiverisを別途必要とし、認識結果のMXLが1件の場合に読み込みます。SDK例の入力は確認済みの認識結果です。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.ja.md#recognition) SDK変換CLIの呼び出し未確認 |
| [楽譜PDF書出 · OSTF → PDF](../sdk/features/maturity.ja.md#scope-pdf-export) | × | × | × | ● | C · SDK → score-pdf@1 | ReportLab 4.4.9／4.4.10で単一パートを書出。PDF認識は別経路。 7fbdaecのホスト単体とC++20で採用した第2パートの出力が一致。編集画面との結合は未検証。 運指・弦・フレット付きで16小節を1ページに印刷。 6弦・カポ2の併記譜16小節を2ページに印刷。 C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) [2声とTABを16小節・62列で出力。](../examples/sdk/score-pdf/README.md#two-voices) 歌詞2行と下声のタイ3組を確認。 [和音のタイ9本・歌詞3か所。](../examples/sdk/score-pdf/README.md#paired-chords) 和音構成音の運指・歌詞を各9か所で確認。 [8小節で×符頭20個を確認。](../examples/sdk/conversion-host/README.md#percussion-print) [符頭16個の左右配置と2本の連桁16組を確認。](../examples/sdk/conversion-host/README.md#kit-sixteenths) [連桁付きの同時打ち32組と短い連桁8本を確認。](../examples/sdk/conversion-host/README.md#kit-mixed-beams) |
| [実機スキャン・DAW連携](../sdk/features/maturity.ja.md#scope-recognition-verification) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [歌声プロジェクト相互変換 · SVP](../sdk/features/maturity.ja.md#scope-exchange-svp) | × | × | × | ● | C · SVP 113 / 100 · voices-v1 / trackIds | 100は書出のみ。トラック指定書出にはLibreSVIPが必要。各社エディタでの再生は未確認。 ad382e1の標準書出と2種の歌詞×3声部選択で一致。activeLyricsは一時接続で検査。通常保存は独自。 b12365aの一時接続でCore 6.0とOSTFP 1.2・2.0から2コンプを保存。標準書出と主旋律・全声部で一致。通常保存は独自。 b12365aで演奏順を一時接続。Core 6.0とOSTFP 2.0は16音、1.2は反復ごとに異なる4音を確認。通常保存は独自。 00ecea0 の通常書出関数と513声・8192声で照合。一時ホストとC++20で往復。GUI・macOS未検証。 歌声の登録順を逆にした1100声と8192声を通常書出と照合。Core 6とOSTFP 2.0で出力と全IDが一致。 主旋律を残し追加したコーラスの日本語名を再読込。画面からの指定は未確認。 [960 PPQで1ティックの重なりを2声に分離。](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [共有音を両声に残し、声が未指定の音符だけを除外可能。](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64でCore 5.2とOSTFP 1.2を独自処理で読み書きし、編集中の名前を含む各形式16件を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#vocal-package) [無効クリップをまたぐ歌詞の対応をリンク順で確認。](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [声部指定のない歌詞と切り替え音。Windows x64で主旋律・コーラスを含む各形式6件を独自書出と照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [先行音を曲中の0・120ティックに保持。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64で曲長省略とクリップ終端を越える音符を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64でテイク2候補と編集済みの終端を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-comps) |
| [歌声プロジェクト相互変換 · VSQX](../sdk/features/maturity.ja.md#scope-exchange-vsqx) | ? | × | ? | ● | C · VSQX 4 · voices-v1 / trackIds | トラック指定書出にはLibreSVIPが必要。各社エディタでの再生は未確認。 ad382e1の標準書出と2種の歌詞×3声部選択で一致。activeLyricsは一時接続で検査。通常保存は独自。 b12365aの一時接続でCore 6.0とOSTFP 1.2・2.0から2コンプを保存。標準書出と主旋律・全声部で一致。通常保存は独自。 b12365aで演奏順を一時接続。Core 6.0とOSTFP 2.0は16音、1.2は反復ごとに異なる4音を確認。通常保存は独自。 00ecea0 の通常書出関数と16声で照合。SDKは17声で停止。GUI・macOS未検証。 主旋律を残し追加したコーラスの日本語名を再読込。画面からの指定は未確認。 [960 PPQで1ティックの重なりを2声に分離。](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [共有音を両声に残し、声が未指定の音符だけを除外可能。](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64でCore 5.2とOSTFP 1.2を独自処理で読み書きし、編集中の名前を含む各形式16件を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#vocal-package) [無効クリップをまたぐ歌詞の対応をリンク順で確認。](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [声部指定のない歌詞と切り替え音。Windows x64で主旋律・コーラスを含む各形式6件を独自書出と照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [先行音を曲中の0・120ティックに保持。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64で曲長省略とクリップ終端を越える音符を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64でテイク2候補と編集済みの終端を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-comps) |
| [歌声プロジェクト相互変換 · VPR](../sdk/features/maturity.ja.md#scope-exchange-vpr) | ? | ? | ? | ? | SDK CLI · LibreSVIP | 単独CLIの対象。Studioが使うワーカーv1の対象外。 |
| [歌声プロジェクト相互変換 · USTX](../sdk/features/maturity.ja.md#scope-exchange-ustx) | ? | × | ? | ● | C · USTX 0.6 · voices-v1 / trackIds | トラック指定書出にはLibreSVIPが必要。各社エディタでの再生は未確認。 ad382e1の標準書出と2種の歌詞×3声部選択で一致。activeLyricsは一時接続で検査。通常保存は独自。 b12365aの一時接続でCore 6.0とOSTFP 1.2・2.0から2コンプを保存。標準書出と主旋律・全声部で一致。通常保存は独自。 b12365aで演奏順を一時接続。Core 6.0とOSTFP 2.0は16音、1.2は反復ごとに異なる4音を確認。通常保存は独自。 00ecea0 の通常書出関数と513声・8192声で照合。一時ホストとC++20で往復。GUI・macOS未検証。 歌声の登録順を逆にした1100声と8192声を通常書出と照合。Core 6とOSTFP 2.0で出力と全IDが一致。 主旋律を残し追加したコーラスの日本語名を再読込。画面からの指定は未確認。 [960 PPQで1ティックの重なりを2声に分離。](../examples/sdk/conversion-host/README.md#vocal-source-overlap) ホストのJSON空白設定を変えてUSTX出力を照合。 [共有音を両声に残し、声が未指定の音符だけを除外可能。](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64でCore 5.2とOSTFP 1.2を独自処理で読み書きし、編集中の名前を含む各形式16件を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#vocal-package) [無効クリップをまたぐ歌詞の対応をリンク順で確認。](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [声部指定のない歌詞と切り替え音。Windows x64で主旋律・コーラスを含む各形式6件を独自書出と照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [先行音を曲中の0・120ティックに保持。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64で曲長省略とクリップ終端を越える音符を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64でテイク2候補と編集済みの終端を照合。GUI・macOS未検証。](../examples/sdk/conversion-host/README.md#score-comps) |
| [VSQ / UST](../sdk/features/maturity.ja.md#scope-legacy-vocal-files) | ? | ? | ? | ? | SDK CLI · LibreSVIP | 単独CLIの対象。Studioが使うワーカーv1の対象外。 |
| [歌声編集ソフトでの再生](../sdk/features/maturity.ja.md#scope-vocal-editor-check) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |

診断で追加した15経路の入力例です。変更はメモリ上の試験のみです。musicxml-playbackの合唱例、ホスト試験のMXL、次の例を使用しました。

| # | Input → Output | [SDK](../examples/sdk/conversion-host/README.md#format-kinds) |
|---|---|---|
| 4 | SMF 0/1 → OSTFP 1.2/2.0 | [check_midi_project.py](../examples/sdk/conversion-host/check_midi_project.py) · `fixture(fmt)`, `request(fmt, target)` |
| 4 | MusicXML/MXL → OSTFP 1.2/2.0 | [check_notation_project.py](../examples/sdk/conversion-host/check_notation_project.py) · `projectId` |
| 2 | DAWproject → OSTFP 1.2/2.0 | [check_production_daw.py](../examples/sdk/conversion-host/check_production_daw.py) · `local_clip_clock_fixture(content=("beats","seconds"), inherited=True, inline=True)`, `production-daw-v1`, 960 PPQ, `resolveNotes`, `resolveClipTiming`, `preserveEmptyClips` |
| 2 | OSTFP 1.2 / Core 5.2 → DAWproject | `production-daw-v1` / `score-daw-v1` |
| 2 | OSTFP 1.2 → MusicXML/MXL | `notation-project-v1` |
| 1 | OSTFP 1.2 → PDF | [check_adopted_part.py](../examples/sdk/conversion-host/check_adopted_part.py) · `adoptedPart=choice(embedded)` |


<a id="dawproject-tests"></a>
### DAWprojectの結合試験

**Windows x64 · d14e19e1 · OSTFP 1.2 → DAWproject 1.0 → OSTFP 2.0**

ノートだけのOSTFP 1.2を標準処理で編集し、先頭の音高を60から61に変更。再保存後、SDKでDAWprojectを経由して2.0に戻し、変更した1音、残り3音、パン6点、ゲインとミュートが一致。録音だけの1.2でも、再保存後に共有WAVと2区間を維持。GUI・macOS arm64・外部DAWでの再生は未検証。

SDK経由で別ファイルを作成。通常の保存処理は独自。外部DAWでの再生は未確認。 Windows x64 · c18a4dd6の変換ホストで開発版を一時検証。入れ子の音符とワープ反復の位置・長さが従来出力と一致。空末尾も再読込。 120・90 BPMの音声6区間で、音源位置とフェードが両経路で一致。 入れ子レーン6音と直接配置を含む7音の2例で、従来処理の再読込後も2トラックの割当・音高・位置・長さが一致。 9db97165の変換ホストに開発版を一時接続。JSON・ZIP経由でパンのステップ8点と直線11点を従来処理で再保存し一致。 81ffa203で一時ZIPを接続。音量をPCM24に反映した8ファイルは従来処理で再保存後も全サンプル一致。従来の読込は音量の制御点を省略。 81ffa203の一時接続でscore-daw-v1を指定。標準処理で再保存後も960 PPQ・2トラック4クリップ・テンポと拍子の変更・セクション・末尾・ノートオフ時の強さが一致。 81ffa203の変換ホストに一時接続。OSTFPと3トラックを往復し、標準処理の再保存後も共有WAV全バイト、音声2区間、フェード、音量、パンが一致。区間名は変化。新経路2件を試験の一時コピーに加えて89経路を別保存。 1.2出力は標準リーダーで3トラック・音声2区間を編集用に展開。2.0は概要表示。 d14e19e1に一時接続。保存試験を3件補い90経路を確認。1.2を標準処理で編集・再保存し、DAWproject経由で音高60→61の変更、パン6点、WAVと2区間を維持。通常の読込・保存は独自。 d14e19e1の一時接続で90経路を再確認。1.2を標準処理で編集し、SDKでバスの−3 dB・ミュート、リターンの−7 dB、センド2本を維持。標準のDAWproject再保存ではバスとセンドが消失。 d14e19e1の一時接続で90経路を再確認。Stretchを追加したSDKと標準書出の差は音程追従・維持の各26,400サンプルでPCM24の最小単位以内。通常保存は未変更。 ミュートした編集区間は標準書出で無音、SDKでは解除可能。音声を除外する用途では自動切替不可。 `silenceMutedPrints` 無音出力指定で音程追従・維持とも各26,400サンプルが標準出力と一致。共有WAVや未処理区間は残るため音声の削除は保証しません。 録音1トラック・2区間・ノート0件で標準DAWproject再保存後もWAV、パン、テンポ・拍子と曲末7680ティックまでの空白が一致。1.2は編集可能。一時接続90経路。通常保存は未変更。 allowNoteOnly指定時、標準DAWproject再保存後も4音、パン2曲線、ゲイン、ミュートが一致。1.2は編集可能。d14e19e1の一時接続90経路。通常保存は未変更。

<a id="ostfp"></a><a id="area-files"></a>
## スコア・プロジェクト

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [スコア・プロジェクト入出力](../sdk/features/maturity.ja.md#scope-score-io) | ● | ● | ● | ● | スコアとパッケージを開く。5.4／6.0系のスコアと対応するOSTFPを判別し、概要を表示。全項目の編集可否は別。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | 読込を確認。全項目の編集は未確認。 |
| ↳ ローカル素材照合 | ? | ● | ● | ● | 外部素材の照合。利用者が指定したローカル素材を照合。参照先を自動取得しない。 A `README.md:5`<br>ローカルファイルを選ぶ → 宣言と照合。ハッシュがなければ同一性は確定しない。 · B `SdkScoreOverview.cpp:659` | 左記の処理に限定 |
| ↳ 代替WAV | ? | ● | ? | ● | 保存済み代替WAVの回収。検証済みの候補を保存。Windowsでバイト一致を確認した記録あり。 A `HANDOFF.md:25` | 左記の処理に限定 |
| ↳ 履歴復旧 | ? | ● | ● | ● | プロジェクト履歴の復旧。候補プロジェクトのチェックポイントを保存し復旧。編集全般のUndoとは別。 A `README.md:39` · B README.md:28 | 左記の処理に限定 |
| ↳ Interchange原本 | ? | ? | ● | ● | 原本を取り出す → OSTFP 1.4に保存したInterchange原本を照合して抽出。URIへのアクセスなし。 · B `sdk_writer.py:661` | 左記の処理に限定 |
| ↳ OSTFP 1.4検証 | ? | ? | ● | ● | OSTFP 1.4 → 検証結果を表示。自動修復なし。 · B `sdk_writer.py:231` | 左記の処理に限定 |
| ↳ OSTFP 2.0事前確認 | ? | ? | ● | ● | OSTFP 2.0 → 6操作の実行条件を個別に表示。実行可否の判断材料。 · B `sdk_writer.py:293` | 左記の処理に限定 |
| [Manifestの重複指定の診断](../sdk/features/maturity.ja.md#scope-manifest-duplicate-diagnostic) | ? | ? | ? | ? | 破損・不整合の診断。開けなかったManifestの問題を読み取り専用で表示。修復や保存は別。 A `HANDOFF.md:19` | Manifestの診断まで。重複専用の表示は未確認。 |
| [Package C・読込前検査](../sdk/features/maturity.ja.md#scope-native-package) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [Package C・詳細レポート](../sdk/features/maturity.ja.md#scope-package-report) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [OSTFP読込（C++）](../sdk/features/maturity.ja.md#scope-native-package-languages) | ● | ● | ● | ● | スコアの原本を取り出す。アーカイブ内のスコアを元のバイト列で取り出す。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · A `README.md:43`<br>埋め込みWAVの取り出し。Manifestに登録された音声を選択して保存。音声の再生成は行わない。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · A `README.md:46` · B README.md:32,35 | C++ · ZIP32 |
| [Rust・OSTFP読込](../sdk/features/maturity.ja.md#scope-rust) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [Rust・バイナリ互換性（Package C経由）](../sdk/features/maturity.ja.md#scope-rust-package-c-binary) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [Rustクレート・コンパイラーABI](../sdk/features/maturity.ja.md#scope-rust-abi) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [Rust製ライブラリ・差し替え可能なスコア読込](../sdk/features/maturity.ja.md#scope-rust-score-c-abi) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [OSTF Lite](../sdk/features/maturity.ja.md#scope-lite) | ? | ● | ● | ● | LiteとCoreの変換。Liteを展開し、Coreからの縮小時には変換結果を確認。 A `README.md:29`<br>Core／OSTFP → Liteコピーを保存する前に省略箇所や拒否理由を確認 · B `sdk_writer.py:454` | 保存前に省略・拒否理由を確認 |
| [Liteの音符範囲参照](../sdk/features/maturity.ja.md#scope-lite-window) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [OSTFP内のプラグイン状態](../sdk/features/maturity.ja.md#scope-plugin-state) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [復元前の条件確認](../sdk/features/maturity.ja.md#scope-restore) | ? | ◐ | ? | ◐ | 機器とプリセットの復元判定。受信側の情報と保存状態を比較。実際の機器への適用・発音は未確認。 A `SDK_REPLACEMENT_AUDIT.md:23` | 実機への適用・発音は未確認 |
| [実機での状態復元・再生](../sdk/features/maturity.ja.md#scope-restore-host) | — | — | — | — | ホスト側の処理 | SDKが直接実行しない処理 |
| [PCM照合](../sdk/features/maturity.ja.md#scope-pcm) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [PCM照合と聴感品質](../sdk/features/maturity.ja.md#scope-pcm-quality) | — | — | — | — | SDK | SDKの契約範囲外 |
| [外部MIDI機器からの入力](../sdk/features/maturity.ja.md#scope-midi-device) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |

<a id="score"></a><a id="area-midi-editing"></a>
## ピアノロール・MIDI編集

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [選択音符のベロシティ編集](../sdk/features/maturity.ja.md#scope-tool-velocity) | ● | ● | ● | ● | 選択ノートのベロシティー。選択範囲と提案内容をホストが照合。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` · B README.md:46 | VST3 · 左記の処理に限定 |
| [音符の分割](../sdk/features/maturity.ja.md#scope-tool-split) | ● | ● | ● | ● | Note Split・取り消し。提案をSDKで検証し、Studio側のテイク編集とUndoに接続。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` · B README.md:43 | VST3 · 左記の処理に限定 |
| [ピアノロール・ノート範囲参照](../sdk/features/maturity.ja.md#scope-piano-roll-note-read) | ◐ | ◐ | ● | ● | クリップ・ノートの表示。ノート位置とフレーム位置を確認。開いたファイルの直接編集は別。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · A `README.md:56`<br>範囲を指定 → Core 5.4／6.0のスコア上と演奏順の区間を区別。ノート・MIDI・歌詞・音素の検索は6.0限定。 · B `sdk_writer.py:207` | 範囲検索はBで確認 |
| [空のクリップへのノート入力](../sdk/features/maturity.ja.md#scope-piano-roll-note-place) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |
| [コントロールチェンジ（CC）](../sdk/features/maturity.ja.md#scope-midi-edit-cc) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |
| [プログラムチェンジ（PC）](../sdk/features/maturity.ja.md#scope-midi-edit-pc) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |
| [ピッチベンド](../sdk/features/maturity.ja.md#scope-midi-edit-bend) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |
| [チャンネルアフタータッチ](../sdk/features/maturity.ja.md#scope-midi-edit-channel-pressure) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |
| [ポリフォニックアフタータッチ](../sdk/features/maturity.ja.md#scope-midi-edit-poly-pressure) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |
| [ノートの移動・長さ変更・削除](../sdk/features/maturity.ja.md#scope-piano-roll-general-edit) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |
| [Toolsからのピアノロール・MIDI編集提案](../sdk/features/maturity.ja.md#scope-midi-tool-value-transport) | ? | ? | ? | ? | 要確認 · Studio → SDK → MIDI | Studioからの呼び出し記録なし |

<a id="area-notation"></a>
## 記譜・楽譜編集

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [コード・スケール解析](../sdk/features/maturity.ja.md#scope-theory) | ? | ? | ? | ● | C · Fit · SDK scale plan · `tests/sdk_conversion.py` | 音長加重の適合度を計算。全曲レポートはNode 24.24.0、Core 6／OSTFP 2の読取専用。Clip Choicesは対象外。 |
| [楽譜レイアウト](../sdk/features/maturity.ja.md#scope-layout) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [単旋律の記譜](../sdk/features/maturity.ja.md#scope-melody) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [和音・複声部などの記譜](../sdk/features/maturity.ja.md#scope-notation-options) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [ピアノ譜の譜表移動・連桁・休符編集](../sdk/features/maturity.ja.md#scope-piano-staff) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [拍のグループ化](../sdk/features/maturity.ja.md#scope-meter) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [複小節休符](../sdk/features/maturity.ja.md#scope-notation) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [複小節休符の候補表示](../sdk/features/maturity.ja.md#scope-rest-hints) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [音符・和音編集](../sdk/features/maturity.ja.md#scope-chords) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [フレーズ編集](../sdk/features/maturity.ja.md#scope-phrase) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| ↳ フレーズのコピー | ? | ● | ● | ● | フレーズの別コピー作成。指定したクリップを使ってOSTFPの候補を作成。元のプロジェクトを保持。 A `HANDOFF.md:77` · B README.md:21 | 左記の処理に限定 |
| [リズムのクオンタイズ](../sdk/features/maturity.ja.md#scope-quantize) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [演奏順と音符の追跡](../sdk/features/maturity.ja.md#scope-playback) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [DAWでの音符追跡表示](../sdk/features/maturity.ja.md#scope-playback-verification) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |

<a id="area-arrangement"></a>
## 音楽生成・コードと各パート

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [4小節のコード進行](../sdk/features/maturity.ja.md#scope-gen-chords) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [終止形と進行の選び分け](../sdk/features/maturity.ja.md#scope-gen-ending) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [1小節のメロディー](../sdk/features/maturity.ja.md#scope-gen-lead) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [ルートと第5音のベース](../sdk/features/maturity.ja.md#scope-gen-bass) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [キック・スネア・ハイハット](../sdk/features/maturity.ja.md#scope-gen-drums) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [1小節を3パートで生成](../sdk/features/maturity.ja.md#scope-gen-phrase) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |

<a id="area-composition"></a>
## 複数小節の編曲とリズム

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [2小節のフレーズ](../sdk/features/maturity.ja.md#scope-gen-two) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [コード付き4小節の3パート編曲](../sdk/features/maturity.ja.md#scope-gen-four) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [イントロの後から4小節を生成](../sdk/features/maturity.ja.md#scope-gen-intro) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [曲の構成とパートの割り当て](../sdk/features/maturity.ja.md#scope-gen-layout) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [モチーフの反復と変奏](../sdk/features/maturity.ja.md#scope-gen-motif) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [休符・裏拍・音の長さ](../sdk/features/maturity.ja.md#scope-gen-gates) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [変拍子と小節途中のコード変更](../sdk/features/maturity.ja.md#scope-gen-groups) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [スウィングとドラムフィル](../sdk/features/maturity.ja.md#scope-groove) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |

<a id="area-regeneration"></a>
## 既存の演奏を残した部分再生成

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [既存の音を残した穴埋め](../sdk/features/maturity.ja.md#scope-gen-infill) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [持続音を保った旋律とベースの再生成](../sdk/features/maturity.ja.md#scope-gen-duet) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [ブリッジの旋律だけを変更](../sdk/features/maturity.ja.md#scope-gen-bridge) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |
| [旋律を固定してベースだけ再生成](../sdk/features/maturity.ja.md#scope-gen-retry) | ? | ? | ? | ? | 要確認 · Studio → SDK → Core | Studioからの呼び出し記録なし |

<a id="area-generation-review"></a>
## 生成案の比較・試聴・採用

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [編曲2案の比較と一括適用](../sdk/features/maturity.ja.md#scope-arrangement) | ? | ? | ? | ? | 要確認 · Studio → SDK → Apply / Undo | Studioからの呼び出し記録なし |
| [生成したフレーズの試聴準備](../sdk/features/maturity.ja.md#scope-gen-audition) | ? | ? | ? | ? | 要確認 · Studio → SDK → Apply / Undo | Studioからの呼び出し記録なし |
| [文章から1曲分の完成音源を生成](../sdk/features/maturity.ja.md#scope-gen-full-song) | ? | ? | ? | ? | 要確認 · Studio → SDK → Apply / Undo | Studioからの呼び出し記録なし |
| [以前の編曲案を呼び戻して比較](../sdk/features/maturity.ja.md#scope-gen-recall) | ? | ? | ? | ? | 要確認 · Studio → SDK → Apply / Undo | Studioからの呼び出し記録なし |
| [生成候補の診断](../sdk/features/maturity.ja.md#scope-validation) | ? | ? | ? | ? | 要確認 · Studio → SDK → Apply / Undo | Studioからの呼び出し記録なし |
| [生成候補の採用判断](../sdk/features/maturity.ja.md#scope-adoption) | — | — | — | — | ホスト側の処理 | SDKが直接実行しない処理 |
| [外部AI・実DAWへの編曲接続](../sdk/features/maturity.ja.md#scope-arrangement-verification) | ? | ? | ? | ? | 要確認 · Studio → SDK → Apply / Undo | Studioからの呼び出し記録なし |
| [伴奏のDAW再生・聴感評価](../sdk/features/maturity.ja.md#scope-groove-verification) | ? | ? | ? | ? | 要確認 · Studio → SDK → Apply / Undo | Studioからの呼び出し記録なし |

<a id="studio-b"></a><a id="area-transport"></a>
## 再生制御・テンポ・拍子

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [再生・停止・シーク・ループ（フレーム制御）](../sdk/features/maturity.ja.md#scope-transport-frame-control) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| ↳ MIDI初期状態 | ? | ● | ● | ● | 再生区間のMIDI初期状態。指定したVisitの開始時に必要なイベント順や状態を確認。任意位置での自動復元は別。 A `README.md:35` · B README.md:24 | 左記の処理に限定 |
| [音声デバイスの再生とシーク時の状態復元](../sdk/features/maturity.ja.md#scope-transport-device-playback) | — | — | — | — | ホスト側の処理 · B README.md:50 | 再生区間のMIDI初期状態。指定したVisitの開始時に必要なイベント順や状態を確認。任意位置での自動復元は別。 A `README.md:35` |
| [Coreのテンポ・拍子マップ](../sdk/features/maturity.ja.md#scope-core-tempo-meter-map) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>テンポ・拍子 → BPMの比と拍のグループ · B `sdk_writer.py:277` | 保存済みの変化点が対象 |
| ↳ フレーム → Tick | ? | ? | ● | ● | 再生フレーム → 反復の何回目かを考慮した元のTick · B `sdk_writer.py:123` | 左記の処理に限定 |
| [ローカル機能照会](../sdk/features/maturity.ja.md#scope-external-session) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [グローバルレーンの試聴経路](../sdk/features/maturity.ja.md#scope-global-lane-audition-routes) | ? | ? | ? | ? | 参考実装 | Studio での利用は未確認 |

<a id="dsp"></a><a id="area-sound"></a>
## 音源・DSP

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Keys・ブロック音声合成](../sdk/features/maturity.ja.md#scope-keys) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [OSTF Synth・CLAP音源](../sdk/features/maturity.ja.md#scope-instrument-clap) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [Keys・実時間の処理期限](../sdk/features/maturity.ja.md#scope-keys-deadline) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [正弦波音源](../sdk/features/maturity.ja.md#scope-sine) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [オフライン直列DSP](../sdk/features/maturity.ja.md#scope-serial) | ? | ● | ? | ● | 保存済みグラフからWAV出力。Pythonの直列レンダラーで対応グラフを処理。全エフェクトの一括対応を意味しない。 A `sdk_writer.py:361` | オフラインWAV出力に限定 |
| [Portable DSP・ネイティブC ABI](../sdk/features/maturity.ja.md#scope-native-dsp) | ? | ? | ? | ? | 関連資料 · A `SDK_REPLACEMENT_AUDIT.md:65` | C ABIによるブロック処理。C ABIのサンプルや外部ホスト試験だけではStudioの呼び出しを確認できない。 |
| [DSP・実時間再生の処理期限](../sdk/features/maturity.ja.md#scope-dsp-realtime) | × | × | × | × | 再生中のエフェクトとメーター。再生とミキサーはStudio側。準備済みC ABIの実時間経路への置き換えは未確認。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Studio独自処理 |
| [Portable DSPブロック処理](../sdk/features/maturity.ja.md#scope-dsp) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [フィルター・EQ](../sdk/features/maturity.ja.md#scope-filters) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [コンプレッサー・リミッター](../sdk/features/maturity.ja.md#scope-dynamics) | ? | ◐ | ? | ◐ | サイドチェイン圧縮。主音声と検出用WAVを渡すオフライン経路。Windowsで照合記録あり。 A `HANDOFF.md:59` | サイドチェイン圧縮のみ確認 |
| [ステレオディレイ](../sdk/features/maturity.ja.md#scope-delay) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [オフライン残響](../sdk/features/maturity.ja.md#scope-reverb) | × | × | × | × | Room・Plateリバーブ。StudioのリバーブとSDKのオフライン処理では設定や実行条件が異なる。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · A `SDK_REPLACEMENT_AUDIT.md:25` | Studio独自処理 |
| [ラウドネス・スペクトル計測](../sdk/features/maturity.ja.md#scope-meters) | × | × | × | × | 再生中のエフェクトとメーター。再生とミキサーはStudio側。準備済みC ABIの実時間経路への置き換えは未確認。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Studio独自処理 |
| [外部オーディオ機器からの多チャンネル録音](../sdk/features/maturity.ja.md#scope-audio-device) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |

<a id="pitch"></a><a id="area-pitch"></a>
## 音程・音声編集

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [オフライン音程処理](../sdk/features/maturity.ja.md#scope-pitch) | ? | ? | ● | ● | B · 単音を指定して補正 → 別WAVに書出<br>Windows x64の16／44.1／48 kHzで参照PCMと完全一致、音高中央値の差は1e-8 Hz以内。聴感・画面操作は未検証。 `HANDOFF.md` · `tests/sdk_pitch.py` | 連続して音高を測定できる単音に限定 · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| ↳ 通常の音程変更 | × | × | × | × | 音声のピッチ変更。Studio内のAudioPitchWarpを確認。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` | Studio独自処理 |
| [音声区間の編集](../sdk/features/maturity.ja.md#scope-audio-editing) | ? | ? | ? | ? | B · SDK pitch | 単音の別WAV書出では元クリップへの編集適用を確認できません。 |
| [音声のワープ処理](../sdk/features/maturity.ja.md#scope-warp-render) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | DAWproject書出時のみ。clip_stretchがないと音程維持を拒否。実時間ワープは未確認。 |
| [音程カーブの切り出し・延長](../sdk/features/maturity.ja.md#scope-curve) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [音程の聴き比べ](../sdk/features/maturity.ja.md#scope-audition) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [音程編集の聴感評価](../sdk/features/maturity.ja.md#scope-audition-verification) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [オーディオクリップのトリミング・移動](../sdk/features/maturity.ja.md#scope-native-audio-region-edit) | ? | ? | ● | ● | リージョン移動 → コピー上で開始Tickを変更 · B `sdk_writer.py:61`<br>トリミング → コピー上で素材の開始フレームと長さを変更 · B `sdk_writer.py:63` | 別コピーに限定。非対応素材や機器依存で拒否される場合あり。 |
| ↳ 元WAV位置 | ? | ? | ● | ● | リージョンIDとTick → 元WAVのフレーム位置（native／fit）。発音中かは別判定。 · B `sdk_writer.py:143` | 左記の処理に限定 |
| [反復ごとのオーディオComp選択](../sdk/features/maturity.ja.md#scope-audio-visit-comp-selection) | ? | ? | ● | ● | 反復の1回を指定 → Comp選択・無音化・既定に戻す変更をコピーに反映 · B `sdk_writer.py:68`<br>保存済み音声設定 → 反復ごとの上書きとサイドチェイン経路を点検 · B `sdk_writer.py:785` | 左記の処理に限定 |

<a id="singing"></a><a id="studio-voice"></a><a id="area-voice"></a>
## 歌声合成・発音と配役

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [IPAから歌声をWAVで試聴](../sdk/features/maturity.ja.md#scope-singing) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 | Bは合成済みPCMを再生。WAV試聴例の直接呼び出しは未確認。 |
| ↳ 通常のMIDI歌唱 | × | × | × | × | Studioの歌声音源。StudioのSingerを使用。SDK付属のIPA合成例とは別の実装。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · A `Singer.cpp:17` | Studio独自処理 · B `docs/SDK_SINGER.md` |
| ↳ SDKの歌声合成 | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 | 時間付き音素とPythonが必要。1インスタンス1声部。 |
| [日本語の2声フレーズ](../sdk/features/maturity.ja.md#scope-singing-phrase) | ? | ? | ? | ? | B · mixed.ostf | 2声部を個別に照合した記録だけでは、この機能の利用は未確認。 |
| [5言語の手入力IPA](../sdk/features/maturity.ja.md#scope-singing-ipa-languages) | ? | ? | ? | ? | B · mixed.ostf | 2声部を個別に照合した記録だけでは、この機能の利用は未確認。 |
| [歌詞から読みと発音を自動生成](../sdk/features/maturity.ja.md#scope-singing-auto-pronunciation) | ? | ? | ? | ? | B · render_voice.py | 時間付き音素が必要。歌詞だけからの自動生成は未確認。 |
| [声部ごとの歌手・声フォント指定](../sdk/features/maturity.ja.md#scope-voice-binding) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | 1インスタンス1声部。2声部は別々に検証。 |
| [歌声MIDI連携](../sdk/features/maturity.ja.md#scope-vocal-midi) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [C++でIPA音節を演奏](../sdk/features/maturity.ja.md#scope-native-vowels) | ? | ? | ? | ? | 参考実装 | Studio での利用は未確認 |

<a id="area-voice-expression"></a>
## 歌い方の調整と聴感評価

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [音符の境界で音程を滑らかにつなぐ](../sdk/features/maturity.ja.md#scope-singing-pitch) | ? | ? | ? | ? | 要確認 · Studio → render_voice.py | Studioからの呼び出し記録なし |
| [母音の長さに合わせたビブラート](../sdk/features/maturity.ja.md#scope-singing-vibrato) | ? | ? | ? | ? | 要確認 · Studio → render_voice.py | Studioからの呼び出し記録なし |
| [休符前の母音の減衰](../sdk/features/maturity.ja.md#scope-singing-release) | ? | ? | ? | ? | 要確認 · Studio → render_voice.py | Studioからの呼び出し記録なし |
| [2声で重なる歯擦音の抑制](../sdk/features/maturity.ja.md#scope-singing-deess) | ? | ? | ? | ? | 要確認 · Studio → render_voice.py | Studioからの呼び出し記録なし |
| [歌詞の聞き取りやすさ・自然さ](../sdk/features/maturity.ja.md#scope-singing-quality) | ? | ? | ? | ? | B · PCM | PCMの一致だけでは歌詞の聞き取りやすさを判定できません。 |

<a id="area-voice-host"></a>
## 歌声のホスト連携・再生・再合成

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Python内部の歌声合成エンジン](../sdk/features/maturity.ja.md#scope-singing-internal) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 · render_voice.py | Bはオフラインワーカー経由。内部APIの直接呼び出しは未確認。 |
| [外部歌声エンジン連携](../sdk/features/maturity.ja.md#scope-singing-host) | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 · `src/plugins/instruments/SdkSinger.h:94` | 再合成にはPythonとSDKソース一式が必要です。同梱ZIPだけではワーカーと素材がそろいません。 `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94` |
| [OSTFPの保存歌声と再合成](../sdk/features/maturity.ja.md#scope-voice-archive) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [保存した歌声の区間再生](../sdk/features/maturity.ja.md#scope-singing-stored-range) | ? | ? | ◐ | ◐ | B · OSTFPCM1 · `docs/SDK_SINGER.md` | 曲頭基準の再生とシークを確認。SDKの区間読出APIは未確認。 |
| [声部別の再合成・保存音声再生](../sdk/features/maturity.ja.md#scope-hybrid) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [編集後の部分再合成](../sdk/features/maturity.ja.md#scope-refresh-host) | ? | ? | ? | ? | B · SDK render · `docs/SDK_SINGER.md` | ノート・テンポ変更後は再合成が必要。変更区間だけの更新は未確認。 |
| [声部別PCMの差分転送](../sdk/features/maturity.ja.md#scope-stem-session) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [歌声の声部別音声受け渡し](../sdk/features/maturity.ja.md#scope-vocals) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [実DAW・プラグイン・実時間再生](../sdk/features/maturity.ja.md#scope-singing-host-verification) | ? | ? | ◐ | ◐ | B · VST3 → PreviewTransport → Master<br>Windows x64・Python 3.12.16で2声部を別々に合成し、各参照ファイルとバイト一致。VST3の状態復元とシークを含む試験で、44.1／48／96 kHzのマスター左右出力が参照PCMと誤差1e-7以内で一致。実機出力・処理期限は未確認。 `docs/SDK_SINGER.md` · `src/app/Main.cpp:276` | オフライン照合まで。実機出力と実時間の処理期限は未確認。 |

<a id="area-analysis"></a>
## 音声解析・発音位置・音高・テンポ・文字起こし

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [音量変化から発音位置を検出](../sdk/features/maturity.ja.md#scope-onset-level) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [楽器ごとの発音時刻のずれ](../sdk/features/maturity.ja.md#scope-onsets) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [同音の弾き直しと余韻](../sdk/features/maturity.ja.md#scope-onset-repeat) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [発音間隔からテンポを推定](../sdk/features/maturity.ja.md#scope-analysis-tempo) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [単音の音高と周期性](../sdk/features/maturity.ja.md#scope-analysis-tone) | × | × | ◐ | ◐ | 音高の解析。Studioのピッチ解析コードあり。SDKの音高測定を使っているかは未確認。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · A `AudioPitchAnalysis.h:10` · B `SdkPitch.cpp:28` | BのSDK測定は書き出す持続音1音のみ。一般解析は独自。 |
| [解析結果の編集ガイド化](../sdk/features/maturity.ja.md#scope-analysis-guide) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [長い録音の分割解析](../sdk/features/maturity.ja.md#scope-analysis-blocks) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [WAVの話し声を文字起こし](../sdk/features/maturity.ja.md#scope-speech-text) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [単語から録音位置を検索](../sdk/features/maturity.ja.md#scope-speech-words) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [歌声から歌詞を自動抽出](../sdk/features/maturity.ja.md#scope-singing-transcription) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [用意した歌詞に時刻を付与](../sdk/features/maturity.ja.md#scope-lyrics-align) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [時刻付き歌詞のLRC出力](../sdk/features/maturity.ja.md#scope-lyrics-lrc) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [機器・LLMからの解析依頼](../sdk/features/maturity.ja.md#scope-analysis-external) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |

<a id="area-noise"></a>
## ノイズの点検と低減

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [周波数分布とハム音の点検](../sdk/features/maturity.ja.md#scope-spectrum-check) | ? | ? | ? | ? | 要確認 · Studio → SDK → PCM | Studioからの呼び出し記録なし |
| [環境音を基準にした帯域別の比較](../sdk/features/maturity.ja.md#scope-noise-profile) | ? | ? | ? | ? | 要確認 · Studio → SDK → PCM | Studioからの呼び出し記録なし |
| [ノイズ処理前後の音量比較](../sdk/features/maturity.ja.md#scope-loudness-check) | ? | ? | ? | ? | 要確認 · Studio → SDK → PCM | Studioからの呼び出し記録なし |
| [左右の相関とモノ互換性](../sdk/features/maturity.ja.md#scope-stereo-check) | ? | ? | ? | ? | 要確認 · Studio → SDK → PCM | Studioからの呼び出し記録なし |
| [白色雑音による音高の誤検出](../sdk/features/maturity.ja.md#scope-white-noise-pitch) | ? | ? | ? | ? | 要確認 · Studio → SDK → PCM | Studioからの呼び出し記録なし |
| [相関雑音下の推定音高の補正](../sdk/features/maturity.ja.md#scope-correlated-noise-pitch) | ? | ? | ? | ? | 要確認 · Studio → SDK → PCM | Studioからの呼び出し記録なし |
| [自動ノイズ低減と音声出力](../sdk/features/maturity.ja.md#scope-noise-reduction) | ? | ? | ? | ? | 要確認 · Studio → SDK → PCM | Studioからの呼び出し記録なし |

<a id="separation"></a><a id="area-separation"></a>
## 音源分離とWAV書き出し

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [持続音と打撃音の分離（HPSS）](../sdk/features/maturity.ja.md#scope-hpss) | ? | ? | ? | ? | 関連資料 · A `SDK_REPLACEMENT_AUDIT.md:28` | HPSSによる調波・打撃分離。SDKの出力仕様を比較した記録あり。Studioから呼び出した記録は未確認。 |
| [音高を指定した抽出と残りの音](../sdk/features/maturity.ja.md#scope-guided) | ? | ? | ? | ? | 関連資料 · A `LocalStemAnalysis.h:8` | pitch-combによる指定音高の抽出。音高ガイドを使う分離処理。Studioからの呼び出しと出力の照合が必要。 |
| [抽出ガイドの音程ずれ補正](../sdk/features/maturity.ja.md#scope-guide-refine) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [分離結果のWAV書き出し](../sdk/features/maturity.ja.md#scope-separation-wav) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [チャンネル別バッファでの分離](../sdk/features/maturity.ja.md#scope-planar) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [分割処理と分離結果の再読込](../sdk/features/maturity.ja.md#scope-separation-host) | ? | ? | ? | ? | 要確認 · Studio → SDK | Studioからの呼び出し記録なし |
| [楽器別ステム分離](../sdk/features/maturity.ja.md#scope-stems) | × | × | × | × | 楽器別ステム分離。StudioのStemSeparatorを確認。HPSSの調波・打撃成分とは出力の意味が異なる。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · A `StemSeparator.cpp:6` | SDKのHPSSは調波・打撃成分を分離。楽器別の出力は得られません。 |

<a id="tools"></a><a id="area-tools"></a>
## Tools・探索と機能交渉

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Tools機能交渉（TypeScript・JS）](../sdk/features/maturity.ja.md#scope-negotiation) | ● | ● | ● | ● | main README.md:18 · A README.md:61 · B README.md:47 · negotiateDraftTool | VST3 · 左記の処理に限定 |
| [Tools機能交渉（Python）](../sdk/features/maturity.ja.md#scope-python-tools) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [プラグインの探索・ロード](../sdk/features/maturity.ja.md#scope-tools-runtime) | ● | ● | ● | ● | VST3の検出と編集提案。スキャンしたVST3から提案を取得。対象や対応する操作を確認してから編集。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | VST3 · 左記の処理に限定 |
| [Toolsの編集承認](../sdk/features/maturity.ja.md#scope-tools-approval) | — | — | — | — | ホスト側の処理 | 選択ノートのベロシティー。選択範囲と提案内容をホストが照合。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` |
| [Toolの探索と起動](../sdk/features/maturity.ja.md#scope-tool-start) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |

<a id="area-score-tools"></a>
## Tools・スコア編集と保存

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [スケールの追加](../sdk/features/maturity.ja.md#scope-tool-scale) | ● | ● | ● | ● | Scale Editor。小節へのスケール追加提案を検証。置換・削除はStudioの編集機能。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · A `README.md:63` · B README.md:49 | VST3 · 左記の処理に限定 |
| [スコア変更の適用・保存・Undo](../sdk/features/maturity.ja.md#scope-tool-save) | ◐ | ◐ | ◐ | ◐ | Note Split・取り消し。提案をSDKで検証し、Studio側のテイク編集とUndoに接続。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` | Note SplitのUndoまで。汎用の保存は未確認。 |
| [MIDI試聴とテイク採用](../sdk/features/maturity.ja.md#scope-tool-take) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| ↳ 保存テイクの確認 | ? | ● | ● | ● | テイクとクリップの選択確認。保存済みテイクの選択状態を検証。 A `README.md:31` · B README.md:20 | 左記の処理に限定 |

<a id="area-project-sync"></a>
## Tools・プロジェクト同期

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Project Sync・変更通知](../sdk/features/maturity.ja.md#scope-sync-view) | ? | ? | ? | ? | 要確認 · Studio → Project Sync | Studioからの呼び出し記録なし |
| [参照権限とバックグラウンド更新](../sdk/features/maturity.ja.md#scope-sync-grants) | ? | ? | ? | ? | 要確認 · Studio → Project Sync | Studioからの呼び出し記録なし |
| [Undoと遅延通知の反映](../sdk/features/maturity.ja.md#scope-sync-undo) | ? | ? | ? | ? | 要確認 · Studio → Project Sync | Studioからの呼び出し記録なし |
| [再読込・保存競合の解決](../sdk/features/maturity.ja.md#scope-sync-save) | ? | ? | ? | ? | 要確認 · Studio → Project Sync | Studioからの呼び出し記録なし |
| [独立DAWでの同期検証](../sdk/features/maturity.ja.md#scope-sync-daw) | ? | ? | ? | ? | 要確認 · Studio → Project Sync | Studioからの呼び出し記録なし |

<a id="area-plugin-control"></a>
## Tools・プラグイン操作

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [プラグインのパラメーター取得](../sdk/features/maturity.ja.md#scope-param-list) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [パラメーターの即時変更](../sdk/features/maturity.ja.md#scope-param-write) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [値・項目名の変更通知](../sdk/features/maturity.ja.md#scope-param-notify) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [ブロック内の自動制御](../sdk/features/maturity.ja.md#scope-param-block) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [自動制御点の追加・変更・削除](../sdk/features/maturity.ja.md#scope-param-points) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [複数インスタンスの個別操作](../sdk/features/maturity.ja.md#scope-param-pair) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [プラグイン状態の保存・復元](../sdk/features/maturity.ja.md#scope-param-state) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [複数機器の一括変更](../sdk/features/maturity.ja.md#scope-param-mix) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [エフェクト順の確認・並べ替え](../sdk/features/maturity.ja.md#scope-chain-order) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [エフェクトの挿入](../sdk/features/maturity.ja.md#scope-chain-add) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [エフェクトの削除](../sdk/features/maturity.ja.md#scope-chain-remove) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [機器の差し替え・欠落時の復旧](../sdk/features/maturity.ja.md#scope-chain-replace) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |
| [外部アプリからの操作](../sdk/features/maturity.ja.md#scope-tools-client) | ? | ? | ? | ? | 要確認 · Studio → OSTF Tools → plug-in | Studioからの呼び出し記録なし |

<a id="area-plugin-formats"></a>
## プラグイン形式別の接続

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [VST3ホスト](../sdk/features/maturity.ja.md#scope-hosts) | ◐ | ◐ | ◐ | ◐ | VST3の検出と編集提案。スキャンしたVST3から提案を取得。対象や対応する操作を確認してから編集。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | 編集提案の受信まで。全プラグイン操作の確認は未実施。 |
| [CLAPホスト](../sdk/features/maturity.ja.md#scope-clap) | ? | ? | ? | ? | 関連資料 · A `SdkToolProposals.cpp:23` | CLAP・AUv3の提案受信。参照ホストの試験とStudio本体の接続を区別。対象形式での提案受信を要確認。 |
| [AUv3ホスト](../sdk/features/maturity.ja.md#scope-au) | ? | ? | ? | ? | 関連資料 · A `SdkToolProposals.cpp:23` | CLAP・AUv3の提案受信。参照ホストの試験とStudio本体の接続を区別。対象形式での提案受信を要確認。 |
| [AUv2ホスト](../sdk/features/maturity.ja.md#scope-auv2) | ? | ? | ? | ? | 未確認 | Studioからの呼び出し記録なし |
| [AAXアダプター](../sdk/features/maturity.ja.md#scope-aax) | — | — | — | — | SDK | SDKの契約範囲外 |

<a id="area-network"></a>
## ネットワークと共同制作

● SDK結合済み · ◐ 一部結合 · × SDK未結合（別実装） · ? 未確認 · — SDK対象外

| 機能 | main | A | B | C | Studioの処理・根拠 | 未結合の理由・制約 |
|---|:---:|:---:|:---:|:---:|---|---|
| [プロジェクトの分割転送](../sdk/features/maturity.ja.md#scope-exchange-ranges) | ? | ● | ● | ● | メンバー単位のファイル交換。目録と要求ファイルから指定した素材を復元。ネットワーク送信は範囲外。 A `README.md:25`<br>プロジェクト交換 → 検査した要求と応答を照合し、分割データからファイルを復元 · B `sdk_writer.py:605` | ファイルでの交換まで。ネットワーク送信は未確認。 |
| [編集案の作成と競合判定](../sdk/features/maturity.ja.md#scope-exchange-review) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [切断後の編集結果の照会](../sdk/features/maturity.ja.md#scope-network-recovery) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [Distributed Session 0.7の履歴復旧](../sdk/features/maturity.ja.md#scope-session-history) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [Distributed Session 0.8の読込](../sdk/features/maturity.ja.md#scope-session-read) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [参加者認証と権限管理](../sdk/features/maturity.ja.md#scope-network-access) | — | — | — | — | ホスト側の処理 | SDKが直接実行しない処理 |
| [別端末間の共同編集](../sdk/features/maturity.ja.md#scope-network-devices) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [複数端末の同期再生](../sdk/features/maturity.ja.md#scope-network-playback) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [相互TLSによる編集再開](../sdk/features/maturity.ja.md#scope-network-mtls) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [HTTPS転送の自動復旧](../sdk/features/maturity.ja.md#scope-network-delivery) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [共同編集ホストと送信側の独立起動](../sdk/features/maturity.ja.md#scope-network-standalone) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [接続診断と転送状況の照会](../sdk/features/maturity.ja.md#scope-network-status) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
| [参加者のアクセス停止と再開](../sdk/features/maturity.ja.md#scope-network-suspend) | ? | ? | ? | ? | 要確認 · Studio → Distributed Session | Studioからの呼び出し記録なし |
