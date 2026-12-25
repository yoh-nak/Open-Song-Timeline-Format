# Phrase dynamics · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/dynamics.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/dynamics.md) [![Español](../../../../../images/nav/lang-es.svg)](dynamics.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/dynamics.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/dynamics.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [PCM](../../../../../../examples/sdk/singing/check_dynamics.py) · [m/n](../../../../../../examples/sdk/singing/check_nasal_dynamics.py) · [IPA](nasal-links.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/singing/check_dynamics.py build/dynamics24
python -B -X utf8 examples/sdk/singing/check_nasal_dynamics.py
python examples/sdk/singing/preview.py build/take-dynamics --score build/dynamics24/phrase.ostf --tracks lead --dynamics lead 6 10 --vibrato lead 5.5 25
```

`--dynamics TRACK ATTACK_DB RELEASE_DB` · 0–12 dB · plan.json → previewDynamics → TRACK → attackDb, releaseDb

```text
            220 ms                       350 ms
  0 dB            ╭──────────────────────╮
 −6 dB      ╭─────╯                      ╰──╮
−10 dB    s │                               ╰── rest
            a
```

Windows x64 · CPython 3.12.14 · lead · 5.5 Hz ±25 cents · PCM16 · 20 ms RMS · dB

| 6 / 10 dB | /a/ 70–90 ms | 3651.875–3671.875 ms | 3750–3770 ms | 4980–5000 ms |
|---|---:|---:|---:|---:|
| warm | 6.05 | 10.20 | 6.05 | 10.24 |
| bright | 6.11 | 10.43 | 6.10 | 10.36 |

## en

Set positive attenuation once per selected track. The vowel softens and loses some upper harmonics. Independent consonants retain their level. With `--nasal-link`, the phrase gain and spectral filter continue across /m/ and /n/. Previously the closure bypassed both. In 24 probes with a 12 dB setting, closure RMS attenuation ranged from 9.53 to 12.79 dB with the ramp and filter. The peak difference from the filtered PCM reference was under one PCM16 unit. Contiguous notes share one envelope until a rest, including lyric changes. Rise and fall each use at most one third of the available span. The table compares raw audio before the check matches flat and shaped WAVs to RMS 3000. Compare at fixed volume. Omission or two zeros preserve the original. Invalid, duplicate or unselected settings fail before output. Preview plan and audio only. Tested at constant tempo. Listening and DAW tests pending.

## ja

選択したトラックごとに、歌い出しと語尾を弱める量を正の値で1回指定します。母音が弱まると高い倍音も少し減り、独立した子音の音量は保たれます。`--nasal-link` でつなぐ /m/・/n/ には母音から続けて強弱と音色のフィルターを適用します。以前は閉鎖部だけに両方が効いていませんでした。12 dB設定の24条件で、閉鎖部の実効値は強弱の位置とフィルターの影響で9.53〜12.79 dB下がり、補正前のPCMから計算した参照値との差はPCM16の1段階未満でした。休符まで音符が連続していれば、歌詞が替わっても強弱は続きます。立ち上がりと減衰はそれぞれ対象区間の3分の1以内です。表は音量調整前の比較です。試聴用の flat と shaped は実効値を3000に揃えています。再生音量を固定して比較してください。省略または両方0で従来の音声を維持し、不正値、重複、未選択トラックは出力前に拒否します。プレビュー計画と音声に限ります。聴感と実DAWは未検証です。

## es

Indique una vez por pista la atenuación positiva del inicio y del final. Se suavizan la vocal y sus armónicos altos, conservando la consonante aislada. Con `--nasal-link`, la ganancia y el filtro continúan por /m/ y /n/. Antes se omitían durante el cierre. En 24 pruebas con ajuste de 12 dB, la rampa y el filtro atenuaron el cierre entre 9,53 y 12,79 dB RMS. La diferencia máxima respecto al PCM filtrado de referencia fue inferior a una unidad PCM16. La curva continúa entre sílabas hasta una pausa. Cada rampa ocupa como máximo un tercio del tramo disponible. La tabla compara el audio antes de igualar los WAV flat y shaped a RMS 3000. Escuche al mismo volumen. Omitir la opción o usar dos ceros conserva el audio. Los valores inválidos, duplicados o de pistas no elegidas se rechazan antes de escribir. Solo afecta al plan y al audio de la vista previa. Faltan pruebas auditivas y en DAW.

## zh

每条已选轨道可指定一次起音与尾音的衰减量，使用正值。元音减弱时高次谐波也略有衰减，独立辅音保持不变。通过 `--nasal-link` 连接的 /m/ 和 /n/ 沿用母音的强弱和音色滤波，以前闭合段会跳过两者。12 dB设置下24组测试中，渐变和滤波使闭合段有效电平降低9.53至12.79 dB，与滤波参考值的最大差小于一个PCM16量化单位。连续音符即使更换歌词也共用一条曲线，休止后重启。渐强和渐弱各不超过可用时长的三分之一。表中比较的是音量匹配前的音频。请用固定音量试听均方根均为3000的 flat 和 shaped 文件。省略或两个值均为零时保持原声。非法值、重复或未选轨道在写入前报错。仅用于预览计划和音频，尚未听评或在实际 DAW 测试。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
