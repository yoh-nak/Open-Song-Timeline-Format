# Songs and example files / デモ曲とサンプルファイル

[PDF楽譜の確認・修正とCore候補の出力 / Review PDF recognition before staging Core](sdk/score-recognition/README.md)

[![English](../docs/images/nav/lang-en.svg)](../docs/read/en/examples/README.md) [![日本語](../docs/images/nav/lang-ja.svg)](../docs/read/ja/examples/README.md) [![Español](../docs/images/nav/lang-es.svg)](../docs/read/es/examples/README.md) [![简体中文](../docs/images/nav/lang-zh.svg)](../docs/read/zh/examples/README.md)

[Read the consonant before a note](../docs/guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../docs/guides/en/score.md#lyric-window)

[歌唱音源とエフェクトへの別々の同期 / Sync vocal and effect views](sdk/daw-extensions/README.md)

[OSTF非対応DAWでの共有セッションと条件付き保存 / Share and save an external session](sdk/daw-extensions/README.md#manage-an-external-session)

[2回目だけ伴奏を休ませるCoreファイル / Rest the rhythm on the repeat](sdk/visit-note-window/rest-on-repeat.ostf) · [演奏図と実行方法](../docs/guides/ja/score.md#visit-parts)

**演奏順と別テイク / Repeated phrase** — 同じ譜面位置を別のテイクで再訪する例。 [単体Core](sdk/visit-note-window/repeat.ostf) · [図解](../docs/guides/ja/score.md#visit-note-window) · [Python](sdk/visit-note-window/read.py) · [JavaScript](sdk/visit-note-window/read.mjs)

ノートやコード進行はOSTF Core（.ostf）、関連ファイルをまとめたプロジェクトはOSTFP（.ostfp）で開けます。保存するときはGitHubの「Download raw file」を選んでください。WAVは普段のオーディオプレーヤーで試聴できます。 [OSTF 6.0.0規格本文](../spec/6.0/SPECIFICATION.md)

[PCM 16/24](../docs/guides/en/audio.md#pcm-depth) · [JavaScript](sdk/pcm-depth/compare.mjs) · [Python](sdk/pcm-depth/compare.py)

## Send two channels to one bus

[two-sends.ostfp](sdk/mixer-sends/two-sends.ostfp) · [JavaScript](sdk/mixer-sends/read.mjs) · [Python](sdk/mixer-sends/read.py)

## OSTF 6.0.0 · OSTFP Manifest 2.0.0

| Song / 曲 | Score | Project | What to try / 見どころ |
|---|---|---|---|
| **A path into the chorus** | [OSTF](6.0/a-path-into-the-chorus.ostf) | [OSTFP](6.0/a-path-into-the-chorus.ostfp) | VerseとChorus各8小節のコード進行・旋律・日本語歌詞。単体のCoreファイルとプロジェクト内のCoreファイルは同じバイト列です。Compare either form with the [5.4 score](5.4/02-expanded-song.ostf). |
| **Daybreak** | [元の演奏 A · OSTF](sdk/workshop/song/base.ostf) | [ベースを変えた演奏 B · OSTFP](sdk/workshop/song/variation.ostfp) | 6/8拍子、6小節。第4小節でベースが変わります。Compare [A · WAV](sdk/workshop/song/base.wav) and [B · WAV](sdk/workshop/song/variation.wav) from 7.5 seconds. |

Daybreakの[コード進行とメロディー（OSTF Lite 1.0.0）](sdk/workshop/daybreak.ostfl)も開けます。曲のデータと音声を再現する手順と図はこちらです。 [制作手順を見る / Open the walkthrough](../docs/guides/ja/workshop.md#song)

## OSTF 5.4.0 · Original examples / 旧版の実例

The 13 files below retain the bytes and filenames from the [5.4.0 distribution](../baseline/OSTF_5.4.0_GitHub_Release.zip). Its projects use Manifest 1.4.0. The catalogs contain authored scenarios. [Original example guide](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/EXAMPLES_GUIDE.md) · [Original license policy](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/LICENSE-POLICY.md) · [Notices](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/NOTICE.md)

| 関心のある項目 / Subject | Files |
|---|---|
| コード・旋律・歌詞 / Song | [01 · Lite](5.4/01-song.ostfl.json) · [02 · Core score](5.4/02-expanded-song.ostf) |
| 演奏表現 / Musical expression | [03 · Expression project](5.4/03-musical-expression.ostfp) |
| 音響処理と代替音源 / Portable processing | [04 · Portable DSP](5.4/04-portable-dsp.ostfp) · [05 · Retained-audio alternative](5.4/05-dsp-fallback.ostfp) |
| 変換損失・能力宣言・交換 / Conversion and exchange | [06 · Lite loss report](5.4/06-lite-loss-report.json) · [07 · Implementation profile](5.4/07-implementation-profile.json) · [08 · Efficient exchange](5.4/08-efficient-exchange.json) |
| 再現性 / Reproducibility | [09 · Reproducibility project](5.4/09-reproducibility.ostfp) |
| 生成要求と候補の受け渡し / Generation | [10 · Portable project](5.4/10-generative-portable-project.ostfp) · [11 · Submission](5.4/11-generation-submit.json) · [12 · Candidate project](5.4/12-generation-candidate.ostfp) · [13 · Generation exchange](5.4/13-generation-exchange.json) |

[Resume a keyboard after an output gap / 供給停止後の鍵盤音源の再開](sdk/keys-recovery/README.md)
