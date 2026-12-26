<a id="songs-and-example-files--デモ曲とサンプルファイル"></a>
# Demo songs and example files

[![English](../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/examples/README.md) [![Español](../../../images/nav/lang-es.svg)](../../es/examples/README.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/examples/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../examples/README.md)


[Review PDF recognition before staging Core](sdk/score-recognition/README.md)


[Read the consonant before a note](../../../guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../../../guides/en/score.md#lyric-window)

[Sync vocal and effect views](../../../../examples/sdk/daw-extensions/README.md)

[Share and conditionally save an external session](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

[Rest the rhythm on the repeat](../../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [Playing and how to perform.](../../../guides/en/score.md#visit-parts)

**Repeated phrase** — The same score position is re-visited in another take. [The single core](../../../../examples/sdk/visit-note-window/repeat.ostf) · [The design.](../../../guides/en/score.md#visit-note-window) · [Python](../../../../examples/sdk/visit-note-window/read.py) · [JavaScript](../../../../examples/sdk/visit-note-window/read.mjs)

Open an OSTF Core (.ostf) file for the notes and chords, or an OSTFP (.ostfp) for the project and its associated files. On GitHub, choose “Download raw file” to save a copy. Use your usual audio player to listen to the WAV files. [OSTF 6.0.0 standard](../spec/6.0/SPECIFICATION.md)

[PCM 16/24](../../../guides/en/audio.md#pcm-depth) · [JavaScript](../../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../../examples/sdk/pcm-depth/compare.py)

## Send two channels to one bus

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../../../../examples/sdk/mixer-sends/read.mjs) · [Python](../../../../examples/sdk/mixer-sends/read.py)

## OSTF 6.0.0 · OSTFP Manifest 2.0.0

| Song / Songs | Score | Project | What to try / See |
|---|---|---|---|
| **A path into the chorus** | [OSTF](../../../../examples/6.0/a-path-into-the-chorus.ostf) | [OSTFP](../../../../examples/6.0/a-path-into-the-chorus.ostfp) | Verse and Horus each 8 bar chord progression, melody and Japanese lyrics. The single score and the score within the package are the same byte line. Compare any form with the [5.4 score](../../../../examples/5.4/02-expanded-song.ostf). |
| **Daybreak** | [The original play A · OSTF](../../../../examples/sdk/workshop/song/base.ostf) | [Change the base to play B · OSTFP](../../../../examples/sdk/workshop/song/variation.ostfp) | 6/8 time signature, 6 bar. The 4th bar is changing. Compare [A · WAV](../../../../examples/sdk/workshop/song/base.wav) and [B · WAV](../../../../examples/sdk/workshop/song/variation.wav) from 7.5 seconds. |

The Daybreak.[Code spacecraft (Lite 1.0.0)](../../../../examples/sdk/workshop/daybreak.ostfl)I will open it too. The procedure and chart to reproduce the sound is here. [Open the walkthrough](../../../guides/en/workshop.md#song)

<a id="ostf-540--original-examples--旧版の実例"></a>
## OSTF 5.4.0 · Original examples / Examples of the old version

The 13 files below retain the bytes and filenames from the [5.4.0 distribution](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip). Its projects use Manifest 1.4.0. The catalogs contain authored scenarios. [Original example guide](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/EXAMPLES_GUIDE.md) · [Original license policy](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/LICENSE-POLICY.md) · [Notices](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/NOTICE.md)

|Subject| Files |
|---|---|
|Song| [01 · Lite](../../../../examples/5.4/01-song.ostfl.json) · [02 · Core score](../../../../examples/5.4/02-expanded-song.ostf) |
|Musical expression| [03 · Expression project](../../../../examples/5.4/03-musical-expression.ostfp) |
|Portable processing| [04 · Portable DSP](../../../../examples/5.4/04-portable-dsp.ostfp) · [05 · Retained-audio alternative](../../../../examples/5.4/05-dsp-fallback.ostfp) |
|Conversion and exchange| [06 · Lite loss report](../../../../examples/5.4/06-lite-loss-report.json) · [07 · Implementation profile](../../../../examples/5.4/07-implementation-profile.json) · [08 · Efficient exchange](../../../../examples/5.4/08-efficient-exchange.json) |
|Reproducibility| [09 · Reproducibility project](../../../../examples/5.4/09-reproducibility.ostfp) |
|Generation| [10 · Portable project](../../../../examples/5.4/10-generative-portable-project.ostfp) · [11 · Submission](../../../../examples/5.4/11-generation-submit.json) · [12 · Candidate project](../../../../examples/5.4/12-generation-candidate.ostfp) · [13 · Generation exchange](../../../../examples/5.4/13-generation-exchange.json) |

[Resume a keyboard after an output gap / Resume the keyboard sound source after stopping supply](sdk/keys-recovery/README.md)
