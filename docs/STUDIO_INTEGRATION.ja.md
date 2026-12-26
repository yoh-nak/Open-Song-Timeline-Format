# OSTF StudioとSDKの結合状況・判定基準

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK機能一覧](../sdk/features/README.ja.md#integration)

2026-12-21 時点のソースと既存の試験記録に基づくアプリ側の調査です。OSTFの適合条件やリリース要件には影響しません。本文は機械支援で作成しています。

| Studio | SDK接続 | 一部接続 | Studio独自 | 未確認 |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| ローカル開発版 | 22 | 3 | 5 | 4 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- ローカル開発版 · `codex/sdk-1-compatibility` · `87b637c83ce4f78d70f940496534361d1e202200` · SDK [1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/3c0c143b745afa5e3158a67bd0100c90a3409611)
- 2026-12-26 · [Studio / Pitch](#pitch) · `codex/sdk-1-1-28` · SDK 1.1.28 + `codex/studio-singer-128`

両列は同じ34操作を比較します。公開ソースへのリンクはmainのものです。開発版のファイル名と行番号は未公開の調査時点を示します。開発版の結果から配布版への収録は判断できません。

## 判定基準

- **SDK接続**　記載した操作でアプリがSDKまたは共通のTools契約を使用します。
- **一部接続**　対象の一部の工程まで接続しています。残りの工程は別に確認します。
- **Studio独自**　Studio側の実装を確認しました。似た機能がSDKにもあるだけでは接続と数えません。
- **未確認**　該当経路を裏付ける直接の記録が不足しています。未対応とは断定しません。

Windows x64の既存記録にはサイドチェインWAV書き出しやMusicXMLのコピー作成があります。今回はアプリ・実機の再試験を行っていません。動作確認を追加する際はアプリのビルド、SDK版、OS、入力、操作、実測結果を記録します。

[OSTFP](#ostfp) · [MIDI・スコア](#score) · [MusicXML](#musicxml) · [Portable DSP](#dsp) · [ピッチ編集](#pitch) · [HPSS / pitch-comb](#separation) · [歌声合成](#singing) · [OSTF Tools](#tools)

<a id="ostfp"></a>
## OSTFP

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| スコアとパッケージを開く。5.4／6.0系のスコアと対応するOSTFPを判別し、概要を表示。全項目の編集可否は別。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · DEV `README.md:42` |
| スコアの原本を取り出す。アーカイブ内のスコアを元のバイト列で取り出す。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · DEV `README.md:43` |
| 埋め込みWAVの取り出し。Manifestに登録された音声を選択して保存。音声の再生成は行わない。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · DEV `README.md:46` |
| 外部素材の照合。利用者が指定したローカル素材を照合。参照先を自動取得しない。 | 未確認 | SDK接続 | DEV `README.md:5` |
| 破損・不整合の診断。開けなかったManifestの問題を読み取り専用で表示。修復や保存は別。 | 未確認 | SDK接続 | DEV `HANDOFF.md:13` |
| 保存済み代替WAVの回収。検証済みの候補を保存。Windowsでバイト一致を確認した記録あり。 | 未確認 | SDK接続 | DEV `HANDOFF.md:19` |
| 機器とプリセットの復元判定。受信側の情報と保存状態を比較。実際の機器への適用・発音は未確認。 | 未確認 | 一部接続 | DEV `SDK_REPLACEMENT_AUDIT.md:10` |
| プロジェクト履歴の復旧。候補プロジェクトのチェックポイントを保存し復旧。編集全般のUndoとは別。 | 未確認 | SDK接続 | DEV `README.md:39` |
| メンバー単位のファイル交換。目録と要求ファイルから指定した素材を復元。ネットワーク送信は範囲外。 | 未確認 | SDK接続 | DEV `README.md:25` |

<a id="score"></a>
## MIDI・スコア

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| クリップ・ノートの表示。ノート位置とフレーム位置を確認。開いたファイルの直接編集は別。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · DEV `README.md:56` |
| LiteとCoreの変換。Liteを展開し、Coreからの縮小時には変換結果を確認。 | 未確認 | SDK接続 | DEV `README.md:29` |
| 再生区間のMIDI初期状態。指定したVisitの開始時に必要なイベント順や状態を確認。任意位置での自動復元は別。 | 未確認 | SDK接続 | DEV `README.md:35` |
| テイクとクリップの選択確認。保存済みテイクの選択状態を検証。 | 未確認 | SDK接続 | DEV `README.md:31` |
| フレーズの別コピー作成。指定したクリップを使ってOSTFPの候補を作成。元のプロジェクトを保持。 | 未確認 | SDK接続 | DEV `HANDOFF.md:71` |

<a id="musicxml"></a>
## MusicXML

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 楽譜の読み込み。Studioに独自の読込処理がある。下のSDK経由の再生情報取り込みとは別経路。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L13) · DEV `MusicXmlImport.cpp:13` |
| 冒頭テンポの取り込み。単体Core 6.0のコピーに適用。元ファイルの変更は行わない。 | 未確認 | SDK接続 | DEV `sdk_writer.py:703` |
| 反復・演奏順の取り込み。小節対応表を使い、Core 6.0またはOSTFP 2.0の再生順を設定したコピーを作成。 | 未確認 | SDK接続 | DEV `HANDOFF.md:83` |

<a id="dsp"></a>
## Portable DSP

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 保存済みグラフからWAV出力。Pythonの直列レンダラーで対応グラフを処理。全エフェクトの一括対応を意味しない。 | 未確認 | SDK接続 | DEV `sdk_writer.py:361` |
| サイドチェイン圧縮。主音声と検出用WAVを渡すオフライン経路。Windowsで照合記録あり。 | 未確認 | SDK接続 | DEV `HANDOFF.md:53` |
| 再生中のエフェクトとメーター。再生とミキサーはStudio側。準備済みC ABIの実時間経路への置き換えは未確認。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| Room・Plateリバーブ。StudioのリバーブとSDKのオフライン処理では設定や実行条件が異なる。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:12` |
| C ABIによるブロック処理。C ABIのサンプルや外部ホスト試験だけではStudioの呼び出しを確認できない。 | 未確認 | 未確認 | 関連資料 · DEV `SDK_REPLACEMENT_AUDIT.md:52` |

<a id="pitch"></a>
## ピッチ編集

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 音声のピッチ変更。通常再生は AudioPitchWarp、選択した単音の WAV 書き出しは SDK。 | Studio独自 | 一部接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` · `SdkPitch.cpp` |
| 音高の解析。通常のガイドは Studio、単音の書き出し時は SDK の C++ 測定例。 | Studio独自 | 一部接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` · `SdkPitch.cpp` |

2026-12-26 · `codex/sdk-1-1-28` · ピッチピアノロールの単音を右クリックし、元音声の選択区間を別ファイルに保存。モノラル PCM16 WAV、16～48 kHz、約50 ms～2秒、80～1000 Hz の連続した有声音、±600 セント。Windows のアダプター試験で音高中央値を照合し、3件の PCM が完全一致。画面操作・聴感・macOS は未確認。

`ostf_pitch_probe --sdk-note` · [C++](../sdk/portable-dsp/examples/mono_pitch.hpp) · [Python / PCM](../sdk/portable-dsp/examples/check_studio_pitch.py)

<a id="separation"></a>
## HPSS / pitch-comb

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 楽器別ステム分離。StudioのStemSeparatorを確認。HPSSの調波・打撃成分とは出力の意味が異なる。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| HPSSによる調波・打撃分離。SDKの出力仕様を比較した記録あり。Studioから呼び出した記録は未確認。 | 未確認 | 未確認 | 関連資料 · DEV `SDK_REPLACEMENT_AUDIT.md:15` |
| pitch-combによる指定音高の抽出。音高ガイドを使う分離処理。Studioからの呼び出しと出力の照合が必要。 | 未確認 | 未確認 | 関連資料 · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## 歌声合成

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| Studioの歌声音源。StudioのSingerを使用。SDK付属のIPA合成例とは別の実装。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| Formant Singer から SDK の IPA 外部ワーカーを呼び出してオフライン合成 | 未確認 | SDK接続 | DEV `SdkSinger.h` · `singing_tests.cpp --sdk-voice` · [check_studio.py](../examples/sdk/offline-singing/clap/check_studio.py) |

2026-12-26 · DEV · Windows x64、CPython 3.12.16 で2声部の合成結果が SDK とバイト単位で一致。Studio 本体で Formant Singer VST3 を読み込み、状態復元、シーク、曲頭からの再生を各声部で確認。44.1／48／96 kHz でマスター左右の誤差は 1e-7 以内。画面操作、実機試聴、リアルタイム合成は未検証。従来の MIDI 歌唱は Studio 独自です。

- Studio `codex/sdk-1-1-28` · `918f4211ac23f4d252060d13301989319d54a456` · SDK 1.1.28 `79bc4952583accfb0d1d65a9db8c9f11f8637ecc` + `codex/studio-singer-128`
- `python -I -B -X utf8 examples/sdk/offline-singing/clap/check_studio.py --processor <ostf_singing_tests> --studio <Studio> --singer <Singer.vst3>`
- [launch_studio.py](../examples/sdk/offline-singing/clap/launch_studio.py) · `python -I -B -X utf8 examples/sdk/offline-singing/clap/launch_studio.py --studio <Studio>` · **SDK render...** → **SDK voice ready** → **Play**
- `mixed.ostf` · `voice.lead / extended` + `voice.lower / compact-wide` · `OSTFPCM1` · 48 kHz · start 21000 · 231480 frames

<a id="tools"></a>
## OSTF Tools

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| VST3の検出と編集提案。スキャンしたVST3から提案を取得。対象や対応する操作を確認してから編集。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · DEV `README.md:62` |
| 選択ノートのベロシティー。選択範囲と提案内容をホストが照合。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · DEV `README.md:60` |
| Note Split・取り消し。提案をSDKで検証し、Studio側のテイク編集とUndoに接続。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · DEV `README.md:57` |
| Scale Editor。小節へのスケール追加提案を検証。置換・削除はStudioの編集機能。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · DEV `README.md:63` |
| CLAP・AUv3の提案受信。参照ホストの試験とStudio本体の接続を区別。対象形式での提案受信を要確認。 | 未確認 | 未確認 | 関連資料 · DEV `SdkToolProposals.cpp:23` |

DEV · `third_party/ostf-sdk/README.md` · `docs/SDK_REPLACEMENT_AUDIT.md` · `HANDOFF.md` · `src/ui/sdk_writer.py`
