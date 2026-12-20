# OSTF 6.0.0 · offline-singing/0.2 · --vowels-only

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-preview.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-preview.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-preview.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-preview.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-preview.md)

[Español](#es)


[休符前の語尾 / Pre-rest releases / Finales antes de pausas / 休止前的尾音](staggered-preview.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [JA/ES test](../../../../../../examples/sdk/offline-singing/check_vowel_preview.py) · [G4 test](../../../../../../examples/sdk/offline-singing/check_vibrato_duet.py) · [Duet](vibrato-duet.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vowel_preview.py protected-demo
python examples/sdk/offline-singing/duet_preview.py protected-demo/unison --vowels-only
~~~

~~~text
harmony-comparison.wav / unison-comparison.wav · RMS
0       preview.wav   4.36     4.86      vowels.wav    9.22 s
├────── /ɾ/ ────────────┤       ├────── /ɾ/ ─────────────┤
       2.9625                          7.8225

48 kHz · start 24000 · /ɾ/ [166200,169800) · RMS dBFS
                          mix.wav   preview.wav   vowels.wav
harmony.ostf               -16.12      -17.01       -16.12
unison.ostf                -13.88      -15.68       -13.88
67-vary G4 · Δ dB            7.56        3.80         4.18
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。比較音声は従来の試聴ミックス、母音限定版の順です。表は音量合わせ前の測定値です。G4 は別の「み」の試験で、母音開始0.5〜2.5秒の40 ms 実効値の変動幅です。

両声部の合成記録と WAV を照合し、両方が対応する IPA 母音（a i u e o ɯ ɑ y ɛ）の区間だけで干渉の変化を補正します。子音、空白、先に終わる声部の最終母音終了までの最後の220 ms とそれ以降は元のミックスを保ちます。日西混在の母音編集で部分合成と全体合成の vowels.wav は一致しました。聴感は未評価です。

<a id="en"></a>
## English

Use a new directory. Pairs play the original preview then the vowel-only preview. The table precedes RMS matching. G4 is a separate held /mi/ test showing the 40 ms RMS range from 0.5 to 2.5 s into /i/.

Both render receipts and WAVs must match. Only changing interference during overlapping supported IPA vowels (a i u e o ɯ ɑ y ɛ) is corrected. Consonants, gaps and everything from 220 ms before the earlier final vowel end stay dry. Partial and full JA/ES edits yielded identical vowels.wav files. Listening is unverified.

<a id="es"></a>
## Español

Use una carpeta nueva. Cada par reproduce la mezcla de prueba anterior y luego la versión limitada a vocales. La tabla precede al ajuste RMS. G4 mide el recorrido RMS de 40 ms entre 0,5 y 2,5 s de la /i/ de otro ensayo con /mi/.

Se verifican los registros de síntesis y los WAV. Solo se corrigen interferencias variables entre vocales IPA admitidas (a i u e o ɯ ɑ y ɛ). Se conservan las consonantes, las pausas y todo desde 220 ms antes del primer final de vocal terminal. La edición parcial y la completa en japonés y español dieron el mismo vowels.wav. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请使用新目录。每组先播放原试听混音，再播放仅处理元音的版本。表中数值在 RMS 匹配之前测得。G4 来自单独的 /mi/ 延音测试，表示 /i/ 开始后 0.5 至 2.5 秒内 40 ms RMS 的极差。

校验两声部的合成记录和 WAV 后，仅补偿两声部支持的 IPA 元音（a i u e o ɯ ɑ y ɛ）重叠时的干涉变化。辅音、空隙及较早结束的末元音结束前 220 ms 起的全部音频均保留原混音。日西混合歌词编辑后，局部和完整合成的 vowels.wav 完全一致。尚未进行听感评价。
