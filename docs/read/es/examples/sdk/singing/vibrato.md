# Vibrato · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/vibrato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [PCM](../../../../../../examples/sdk/singing/check_vibrato.py) · [m/n](../../../../../../examples/sdk/singing/check_vibrato_overlap.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/singing/check_vibrato.py build/vibrato24
python -B -X utf8 examples/sdk/singing/check_vibrato_overlap.py
python examples/sdk/singing/preview.py build/vocal-take --score build/vibrato24/lead.ostf --tracks lead --vibrato lead 5.5 25
```

`--vibrato TRACK HZ CENTS` · 3–8 Hz · 0–60 cents (peak) · plan.json → previewVibrato → TRACK → rateHz, depthCents

```text
vowel   0         180 ms      360 ms                end − 110 ms    end
depth   _____________╭─────────── peak ───────────────────╮__________
```

Windows x64 · CPython 3.12.14 · D4 · 2 s · 16 ms PCM windows · 10 ms step

| Hz / cents | warm | bright |
|---|---|---|
| 5.5 / 25 | 5.501 / 24.82 | 5.501 / 24.79 |
| 4 / 12 | 4.001 / 11.94 | 4.001 / 11.93 |

## en

For short voiced spans the 180 ms rise and 110 ms fall can overlap after the initial 180 ms delay. Their smooth gains now multiply. This reduces peak depth during overlap and removes the abrupt slope change. Non-overlapping ramps retain the original depth. In a 325 ms test spanning linked /m/ or /n/, two timbres at 4 and 8 Hz, 60 cents, 16 PCM pitch estimates on either side differed from the shared phase prediction by at most 0.644 cents. All 32 partial windows matched. Listening pending.

Compare the dry and vibrato WAVs from the check at fixed volume (RMS 3000). The table measures a separate sustained D4. One clock follows the vowel across joined notes. Rests restart it. Supply the option once per selected track that needs vibrato. Omission or zero depth keeps the original sound. Duplicate tracks, unknown tracks and invalid values fail before output. Only the preview plan and audio carry the effect. OSTF and MIDI are unchanged. Tested at fixed tempo. Listening and DAW tests pending.

## ja

短い発声では、最初の180ミリ秒の待ち時間に続く180ミリ秒の立ち上がりと、末尾110ミリ秒の減衰が重なることがあります。両方の係数を掛け合わせ、重なる部分の揺れを浅くして深さの急な折れ曲がりを抑えました。重ならない場合の深さは従来どおりです。325ミリ秒の発声で /m/・/n/ をつなぎ、2声質、4・8 Hz、深さ60セントで測定しました。接続前後16点のPCM推定音程と共通の位相から計算した値との差は最大0.644セントでした。途中32区間のPCMも一致しました。未試聴です。

検査で出力する dry と vibrato のWAVは実効値を3000に揃えています。表は別途D4を伸ばして測った結果です。連結した音符では母音の揺れを保ち、休符後は再開します。揺れを加えるトラックごとに1回指定します。省略時と深さ0は従来の音声です。重複、未選択のトラック、範囲外の値は出力前に拒否します。設定はプレビュー計画と音声にのみ反映し、OSTFとMIDIを変更しません。一定テンポで検証し、聴感と実DAWは未検証です。

## es

Tras 180 ms de espera, la subida de 180 ms y la caída final de 110 ms pueden coincidir en emisiones breves. Sus ganancias se multiplican para reducir la profundidad y evitar un cambio brusco de pendiente solo donde se solapan. Con /m/ y /n/ enlazadas en 325 ms, dos timbres, 4 y 8 Hz y 60 cents, las 16 estimaciones de tono a ambos lados difirieron como máximo 0,644 cents de la fase común prevista. Coincidieron los 32 tramos PCM. Falta la escucha.

Compare los WAV dry y vibrato de la prueba al mismo volumen (RMS 3000). La tabla mide una nota larga (D4). El ciclo continúa entre notas ligadas y se reinicia después de una pausa. Use la opción una vez por pista seleccionada que necesite vibrato. La omisión o profundidad cero conserva el sonido. Los duplicados, las pistas no seleccionadas y los valores inválidos fallan antes de escribir. Solo afecta al plan y al audio de la vista previa. OSTF y MIDI no cambian. Prueba a tempo fijo. Faltan pruebas auditivas y en DAW.

## zh

短发声中，初始等待180毫秒后，180毫秒的渐入和末尾110毫秒的渐出可能重叠。现在两者增益相乘，减小重叠时的颤音深度并消除斜率突变。无重叠时深度不变。以325毫秒发声连接 /m/ 和 /n/，两种音色、4和8 Hz、深度60音分，连接前后16点的PCM估算音高与共用相位预测值相差最多0.644音分。32个局部PCM区间一致。尚未听评。

对比测试生成的 dry 与 vibrato WAV 时请固定音量（RMS 3000）。表中数据来自单独的 D4 长音。颤音在连音间保持连续，休止后重新开始。需要颤音的已选轨道各指定一次。省略或深度为零时保持原声。重复、未选轨道和非法值会在写入前报错。只影响预览计划和音频，OSTF 与 MIDI 不变。本例采用固定速度，尚未听评或在实际 DAW 测试。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
