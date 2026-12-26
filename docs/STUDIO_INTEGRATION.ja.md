# OSTF StudioとSDKの結合状況・判定基準

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK対応表](../sdk/features/compatibility.ja.md#integration)

2026-12-26 時点のソースと既存の試験記録に基づくアプリ側の調査です。OSTFの適合条件やリリース要件には影響しません。本文は機械支援で作成しています。

## Studioの操作とSDKの処理結果

開発版AとBはSDK 1.1.28を使う別々のローカルブランチです。公開ソースはmainです。34操作の比較対象はmainとAです。BにはAと重複する処理があり、件数に加算しません。未コミットの変更は含みません。

```mermaid
flowchart LR
    I0["main + A · OSTFPを開く"] --> S0["SDK C++"] --> R0["スコア・WAV抽出"]
    I1["main + A · VST3編集提案"] --> S1["OSTF Tools"] --> R1["選択範囲の照合"]
    I2["A · MusicXML"] --> S2["SDK Python"] --> R2["テンポ・反復をコピーへ反映"]
    I3["B · 音声リージョン"] --> S3["SDK Python"] --> R3["コピーで移動・トリミング"]
    I4["B · Formant Singer"] --> S4["SDK render"] --> R4["VST3 → Master"]
    I5["B · SDK pitch"] --> S5["render_offline_pitch"] --> R5["WAV"]
```

[ファイル変換](#studio-files) · [B · SDK歌声合成とピッチ補正](#studio-voice) · [↓ B · タイムラインとプロジェクトのコピー](#studio-b)

## 公開mainと開発版A

| Studio | SDK接続 | 一部接続 | Studio独自 | 未確認 |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| A · ローカル開発版 | 21 | 1 | 7 | 5 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · ローカル開発版 · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)

両列は同じ34操作を比較します。公開ソースへのリンクはmainのものです。開発版のファイル名と行番号は未公開の調査時点を示します。開発版の結果から配布版への収録は判断できません。

AではOSTFP 2.0の事前確認にテンポ・拍子を表示します。Windows x64の記録には16件のCTest、90.125 BPMと拍をグループ化した5/8拍子の確認があります。この追加確認は34操作の集計外です。 · DEV `src/ui/sdk_writer.py:1791` · `HANDOFF.md:3`

## 判定基準

- **SDK接続**　記載した操作でアプリがSDKまたは共通のTools契約を使用します。
- **一部接続**　対象の一部の工程まで接続しています。残りの工程は別に確認します。
- **Studio独自**　Studio側の実装を確認しました。似た機能がSDKにもあるだけでは接続と数えません。
- **未確認**　該当経路を裏付ける直接の記録が不足しています。未対応とは断定しません。

Windows x64の既存記録にはサイドチェインWAV書き出しやMusicXMLのコピー作成があります。今回はアプリ・実機の再試験を行っていません。動作確認を追加する際はアプリのビルド、SDK版、OS、入力、操作、実測結果を記録します。

[OSTFP](#ostfp) · [MIDI・スコア](#score) · [MusicXML](#musicxml) · [Portable DSP](#dsp) · [ピッチ編集](#pitch) · [HPSS / pitch-comb](#separation) · [歌声合成](#singing) · [OSTF Tools](#tools)

<a id="studio-files"></a>
## ファイル変換

以下は34操作の集計外です。「独自」はStudio側の処理、? は経路未確認です。右欄は確認できた接続範囲と制約を示します。採用を見送った理由が記録されていない場合、技術的に結合できないとは判定しません。

| 形式 | main | A | B | SDKとの接続範囲・制約と根拠 |
|---|---|---|---|---|
| SVP | 独自書出 | 独自書出 | 独自書出 | 主旋律・コーラス・両方を選択。読込は未確認。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MainComponent.cpp#L1587) · [SDK](../sdk/features/conversion.ja.md#svp) |
| VSQX | ? | 独自書出 | ? | Aの書出メニューからSynthVExport.cppを使用。読込は未確認。 A · `MainComponent.cpp:1651` · [SDK](../sdk/features/conversion.ja.md#vsqx) |
| USTX | ? | 独自書出 | ? | Aで主旋律・コーラスを選択可能。読込は未確認。 A · `MainComponent.cpp:1652` · [SDK](../sdk/features/conversion.ja.md#ustx) |
| VPR | ? | ? | ? | SDK側に変換例あり。Studioの読込・書出メニューは確認できず、未接続の理由も不明。 [SDK](../sdk/features/conversion.ja.md#vpr) |
| DAWproject | 独自入出力 | 独自入出力 | 独自入出力 | Studioは埋め込みWAVも扱います。SDKのCLIで確認したのは1〜8トラックの音符・ベロシティです。音声素材まで保持できるかは未確認。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.ja.md#dawproject) |
| PDF → MXL | ローカル認識 | ローカル認識 | ローカル認識 | StudioはAudiverisを別途必要とし、認識結果のMXLが1件の場合に読み込みます。SDK例の入力は確認済みの認識結果です。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.ja.md#recognition) |
| → PDF | 独自書出 | 独自書出 | 独自書出 | Studioはリードシート・パート譜を出力。SDK例はA4・ト音記号1声・3/4か4/4・最大64小節に限定。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/ScoreView.cpp#L433) · [SDK](../sdk/features/conversion.ja.md#pdf-export) |

歌声4形式のSDK変換はPythonとLibreSVIP 2.9.3で音高・発音区間・歌詞を照合します。StudioからこのCLIを呼ぶ経路は未確認です。歌声ファイルの交換と、下記の音声合成は別の処理です。

<a id="studio-voice"></a>
## B · SDK歌声合成とピッチ補正

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)

● 開発版BでSDK接続を確認したのは次のオフライン処理です。通常のMIDI歌唱、一般の音高解析、AudioPitchWarpは引き続きStudio独自です。

**Formant Singer VST3 → SDK render → OSTFPCM1 → PreviewTransport → Master**

時間付き音素のあるスコアを開き、1インスタンスにつき1声部と音色（extended／compact-wide）を選択します。波形と再生区間を表示し、曲頭基準で再生します。ノートやテンポを変更したら再合成が必要です。

- 再合成にはPythonとSDKソース一式が必要です。同梱ZIPだけではワーカーと素材がそろいません。 `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94`
- Windows x64・Python 3.12.16で2声部を別々に合成し、各参照ファイルとバイト一致。VST3の状態復元とシークを含む試験で、44.1／48／96 kHzのマスター左右出力が参照PCMと誤差1e-7以内で一致。実機出力・処理期限は未確認。 `docs/SDK_SINGER.md` · `src/app/Main.cpp:276`

**SDK pitch / Export source note → measure_mono_note → render_offline_pitch → WAV**

持続音を1音だけ右クリックし、音高の推移を測定して指定量だけ補正した別WAVを書き出します。テイク全体の自動音程補正や元クリップへの上書きは行いません。

- 連続して音高を測定できる単音に限定 · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34`
- Windows x64の16／44.1／48 kHzで参照PCMと完全一致、音高中央値の差は1e-8 Hz以内。聴感・画面操作は未検証。 `HANDOFF.md` · `tests/sdk_pitch.py`

<a id="ostfp"></a>
## OSTFP

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| スコアとパッケージを開く。5.4／6.0系のスコアと対応するOSTFPを判別し、概要を表示。全項目の編集可否は別。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · DEV `README.md:42` |
| スコアの原本を取り出す。アーカイブ内のスコアを元のバイト列で取り出す。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · DEV `README.md:43` |
| 埋め込みWAVの取り出し。Manifestに登録された音声を選択して保存。音声の再生成は行わない。 | SDK接続 | SDK接続 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · DEV `README.md:46` |
| 外部素材の照合。利用者が指定したローカル素材を照合。参照先を自動取得しない。 | 未確認 | SDK接続 | DEV `README.md:5` |
| 破損・不整合の診断。開けなかったManifestの問題を読み取り専用で表示。修復や保存は別。 | 未確認 | SDK接続 | DEV `HANDOFF.md:19` |
| 保存済み代替WAVの回収。検証済みの候補を保存。Windowsでバイト一致を確認した記録あり。 | 未確認 | SDK接続 | DEV `HANDOFF.md:25` |
| 機器とプリセットの復元判定。受信側の情報と保存状態を比較。実際の機器への適用・発音は未確認。 | 未確認 | 一部接続 | DEV `SDK_REPLACEMENT_AUDIT.md:23` |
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
| フレーズの別コピー作成。指定したクリップを使ってOSTFPの候補を作成。元のプロジェクトを保持。 | 未確認 | SDK接続 | DEV `HANDOFF.md:77` |

<a id="musicxml"></a>
## MusicXML

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 楽譜の読み込み。Studioに独自の読込処理がある。下のSDK経由の再生情報取り込みとは別経路。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L291) · DEV `MusicXmlImport.cpp:291` |
| 冒頭テンポの取り込み。単体Core 6.0のコピーに適用。元ファイルの変更は行わない。 | 未確認 | SDK接続 | DEV `sdk_writer.py:703` |
| 反復・演奏順の取り込み。小節対応表を使い、Core 6.0またはOSTFP 2.0の再生順を設定したコピーを作成。 | 未確認 | SDK接続 | DEV `HANDOFF.md:89` |

<a id="dsp"></a>
## Portable DSP

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 保存済みグラフからWAV出力。Pythonの直列レンダラーで対応グラフを処理。全エフェクトの一括対応を意味しない。 | 未確認 | SDK接続 | DEV `sdk_writer.py:361` |
| サイドチェイン圧縮。主音声と検出用WAVを渡すオフライン経路。Windowsで照合記録あり。 | 未確認 | SDK接続 | DEV `HANDOFF.md:59` |
| 再生中のエフェクトとメーター。再生とミキサーはStudio側。準備済みC ABIの実時間経路への置き換えは未確認。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| Room・Plateリバーブ。StudioのリバーブとSDKのオフライン処理では設定や実行条件が異なる。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:25` |
| C ABIによるブロック処理。C ABIのサンプルや外部ホスト試験だけではStudioの呼び出しを確認できない。 | 未確認 | 未確認 | 関連資料 · DEV `SDK_REPLACEMENT_AUDIT.md:65` |

<a id="pitch"></a>
## ピッチ編集

**main / A** · [→ B · オフライン歌声合成と単音書出](#studio-voice)

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 音声のピッチ変更。Studio内のAudioPitchWarpを確認。SDKのoffline-pitch-v1への接続は未確認。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` |
| 音高の解析。Studioのピッチ解析コードあり。SDKの音高測定を使っているかは未確認。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` |

<a id="separation"></a>
## HPSS / pitch-comb

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| 楽器別ステム分離。StudioのStemSeparatorを確認。HPSSの調波・打撃成分とは出力の意味が異なる。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| HPSSによる調波・打撃分離。SDKの出力仕様を比較した記録あり。Studioから呼び出した記録は未確認。 | 未確認 | 未確認 | 関連資料 · DEV `SDK_REPLACEMENT_AUDIT.md:28` |
| pitch-combによる指定音高の抽出。音高ガイドを使う分離処理。Studioからの呼び出しと出力の照合が必要。 | 未確認 | 未確認 | 関連資料 · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## 歌声合成

**main / A** · [→ B · オフライン歌声合成と単音書出](#studio-voice)

| 操作と範囲 | main | ローカル開発版 | 根拠 |
|---|---|---|---|
| Studioの歌声音源。StudioのSingerを使用。SDK付属のIPA合成例とは別の実装。 | Studio独自 | Studio独自 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| SDKのIPA合成・外部ワーカー。SDK側の合成例やNodeとPythonの連携実績だけでは、Studioでの利用は未確認。 | 未確認 | 未確認 | 関連資料 · DEV `SDK_REPLACEMENT_AUDIT.md:38` |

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

<a id="studio-b"></a>
## B · タイムラインとプロジェクトのコピー

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28

各行はBで確認したSDK呼び出しです。実時間再生・録音・UndoはStudioが担当します。非対応の素材や機器への依存により、コピーの作成を拒否する場合があります。

| 操作 → 結果 | 呼び出し元 | SDK / Studio |
|---|---|---|
| テンポ・拍子 → BPMの比と拍のグループ | `sdk_writer.py:277` | `read_core_tempo_meter_map` |
| 範囲を指定 → Core 5.4／6.0のスコア上と演奏順の区間を区別。ノート・MIDI・歌詞・音素の検索は6.0限定。 | `sdk_writer.py:207` | `read_core_note_window` |
| 再生フレーム → 反復の何回目かを考慮した元のTick | `sdk_writer.py:123` | `inspect_plan_source_ticks` |
| リージョンIDとTick → 元WAVのフレーム位置（native／fit）。発音中かは別判定。 | `sdk_writer.py:143` | `inspect_native_audio_region_frames` |
| ローカルファイルを選ぶ → 宣言と照合。ハッシュがなければ同一性は確定しない。 | `SdkScoreOverview.cpp:659` | `inspectSuppliedCoreResource` |
| 原本を取り出す → OSTFP 1.4に保存したInterchange原本を照合して抽出。URIへのアクセスなし。 | `sdk_writer.py:661` | `extract_ostfp_interchange_original` |
| OSTFP 1.4 → 検証結果を表示。自動修復なし。 | `sdk_writer.py:231` | `validate_ostfp` |
| OSTFP 2.0 → 6操作の実行条件を個別に表示。実行可否の判断材料。 | `sdk_writer.py:293` | `preflight_edition_ostfp` |
| プロジェクト交換 → 検査した要求と応答を照合し、分割データからファイルを復元 | `sdk_writer.py:605` | `inspect_efficient_blob_request` |
| Core／OSTFP → Liteコピーを保存する前に省略箇所や拒否理由を確認 | `sdk_writer.py:454` | `convert_core_to_lite_result` |
| 保存済み音声設定 → 反復ごとの上書きとサイドチェイン経路を点検 | `sdk_writer.py:785` | `inspect_audio_visit_override_diagnostics` |
| 反復の1回を指定 → Comp選択・無音化・既定に戻す変更をコピーに反映 | `sdk_writer.py:68` | `stage_ostfp_audio_visit_comp_selection` |
| リージョン移動 → コピー上で開始Tickを変更 | `sdk_writer.py:61` | `stage_ostfp_native_audio_region_move` |
| トリミング → コピー上で素材の開始フレームと長さを変更 | `sdk_writer.py:63` | `stage_ostfp_native_audio_region_crop` |

根拠はBの src/ui 配下です。HANDOFF.mdにはWindows x64でのCTest 11件と、別途実施した書き出し・MIDI・Liteの確認記録があります。全画面の操作や実機再生までは確認できません。今回の調査でStudioの再ビルド・再試験は行っていません。

`tests/sdk_midi_entry.py` · `tests/sdk_project_history.py` · `tests/sdk_exchange.py` · `tests/sdk_lite.py`
