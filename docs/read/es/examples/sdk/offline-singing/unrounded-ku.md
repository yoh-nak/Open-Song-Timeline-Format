# Offline singing 0.2 · --singer compact-unrounded

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/unrounded-ku.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/unrounded-ku.md) [![Español](../../../../../images/nav/lang-es.svg)](unrounded-ku.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/unrounded-ku.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/unrounded-ku.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_unrounded_ku.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Rules](../../../../../../examples/sdk/offline-singing/compact.json) · [Index](README.md)

<a id="ja"></a>
## 日本語

「おんがくを」の「く」に k ɯ を指定しました。compact.wav は日本語用の明示規則で k u に近似し、compact-unrounded.wav は同じ声質の設定で ɯ を直接合成します。両者ともスコアの IPA と音素時刻はそのままです。既存の compact で規則がなければ、厳格モードが合成前に停止し、未対応箇所を報告します。

下図は母音開始後100～200 msの音程と第2倍音に対する第4倍音の振幅比です。主旋律の比較用 WAV は曲全体の実効値をそろえました。5言語の混在例では「す」の ɯ も直接合成し、英語・中国語・フランス語には各1件の近似が残ります。元の歌手に戻した二声のミックスは完全一致しました。言語全般の対応や聴感上の自然さは未評価です。

<a id="en"></a>
## English

The score specifies k ɯ for く in おんがくを. Compare compact.wav with an explicit Japanese k u approximation against compact-unrounded.wav with direct ɯ synthesis at the same resonance scale. Both preserve authored IPA and timing. Without a rule, strict mode reports the unsupported event on the original compact profile before rendering.

The figure shows pitch and the fourth-to-second harmonic amplitude ratio 100–200 ms into the vowel. Comparison WAVs match whole-lead RMS. In the five-language fixture, ɯ in す also renders directly. One approximation each remains for English, Chinese and French. Switching back restores identical duet bytes. General language coverage and perceptual naturalness remain unverified.

<a id="es"></a>
## Español

La partitura indica k ɯ para く en おんがくを. Compare compact.wav, que aproxima k u mediante una regla explícita para japonés, con compact-unrounded.wav, que sintetiza ɯ directamente con la misma escala de resonancias. Se conservan el IPA y los tiempos originales. Sin regla, el modo estricto informa del sonido no admitido por compact antes de sintetizar.

La figura muestra el tono y la relación de amplitudes del cuarto y segundo armónicos entre 100 y 200 ms desde el inicio de la vocal. Los WAV de comparación tienen el mismo nivel eficaz global. En el ejemplo de cinco idiomas también se sintetiza directamente ɯ en す. Queda una aproximación para cada idioma entre inglés, chino y francés. Al volver a la voz original se recupera la mezcla idéntica. No se han evaluado la cobertura lingüística general ni la naturalidad.

<a id="zh"></a>
## 简体中文

「おんがくを」中「く」的指定发音为 k ɯ。compact.wav 通过明确的日语规则近似为 k u，compact-unrounded.wav 在相同的共振频率缩放比例下直接合成 ɯ。两者都保留原始 IPA 和音素时间。未提供规则时，原 compact 配置在严格模式下会在合成前报告不支持的音素。

下图显示元音开始后 100–200 ms 内的音高和第四谐波对第二谐波的振幅比。对比用的主旋律 WAV 已匹配整体有效值。五种语言混合的示例中，「す」里的 ɯ 也可直接合成。英语、中文和法语各保留一处近似。切回原歌手后，双声部混音逐字节一致。尚未验证普遍的语言支持或听感自然度。

```text
music.ostf · 48 kHz · k [150000,156000) → ɯ [156000,204000)
                            IPA       Hz      H4/H2
extended.wav                ɯ       369.99    +5.24 dB
compact.wav                 ɯ → u   369.99   -17.35 dB
compact-unrounded.wav       ɯ       369.99   +14.60 dB
compact-unrounded/mix.wav

mixed.ostf · す / ah / sí / 雨 / est
original.wav   ɯ  ɑ  i  y  ɛ
mapped.wav     u  a  i  i  e
native.wav     ɯ  a  i  i  e
original/mix.wav = restored/mix.wav
```

`preflight.json` · `approximation.json` · `decisions.json` · `mixed-map.json` · `mixed-decisions.json` · `measurements.json`

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_unrounded_ku.py ku-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_unrounded_ku.py ku-output
```
