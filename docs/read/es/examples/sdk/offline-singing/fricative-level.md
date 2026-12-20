# OSTF 6.0.0 · offline-singing/0.2 · --fricative-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/fricative-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/fricative-level.md) [![Español](../../../../../images/nav/lang-es.svg)](fricative-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/fricative-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/fricative-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_fricative_level.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [IPA ɕ and s](shi-entry.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_fricative_level.py level-demo
```

```text
--glottal --close-support --fricative-level
    + --sibilant (/s/)  |  --fricative-sh (/ɕ/)  |  both

shi-si.ostf             あ       し          sí          sí          し
lead MIDI               64       80 → 81     80 → 81     82 → 81     82 → 81
consonant (ms)          —        25          62.5        62.5        62.5
/i/ start (48 kHz)      —        36000       60000       84000       108000
*-ab.wav                A (off)  | 500 ms |  B (on, -friclevel/1)
```

| し → sí · MIDI 80 → 81 | A (dB) | B (dB) |
|---|---:|---:|
| extended | 2.07 | 1.00 |
| compact-wide | 1.72 | 0.75 |

| /s/, /ɕ/ · 25 vs 62.5 ms · MIDI 80, 82 · gap | max Δ A (dB) | max Δ B (dB) |
|---|---:|---:|
| 0 ms | 1.07 | 0.16 |
| 37.5 ms | 1.03 | 0.12 |
| 75 ms | 1.05 | 0.10 |

<a id="ja"></a>
## 日本語

先行する /s/ や /ɕ/ が長いほど、音量調整の影響で次の高い /i/ が強くなる場合に使います。50 ms の無声音の後を基準に、母音冒頭の最大75 msだけ補正します。補正量は波形の飽和処理前で±1.5 dB以内です。子音とフレーズの強弱設定を保ちます。上記の前提オプションが足りない場合は引数エラーになります。

新規フォルダーを指定し、主旋律の全体RMSを合わせた A、B で最初の「し」「sí」を聴き比べます。表は母音冒頭（10–20 ms）と持続部（100–140 ms）の音量差が、この2音の間でどれだけ変わるかを示します。別途、子音長だけを変える試験を行います。自然さは未試聴です。

<a id="en"></a>
## English

Use this when a longer /s/ or /ɕ/ makes a high /i/ louder through gain recovery. The reference is 50 ms of unvoiced input. Correction lasts at most 75 ms and stays within ±1.5 dB before saturation. Consonants and phrase dynamics settings are preserved. Missing prerequisites above cause an argument error.

Use a new directory. Compare the first し and sí in the RMS-matched lead, A then B. The table gives the absolute difference between these two notes in onset (10–20 ms) relative to sustain (100–140 ms). Separate probes vary consonant length alone. Naturalness has not been assessed by ear.

<a id="es"></a>
## Español

Use esta opción cuando una /s/ o /ɕ/ larga aumente la ganancia de la /i/ aguda. La referencia son 50 ms sin voz. La corrección dura hasta 75 ms y se limita a ±1,5 dB antes de la saturación. Se conservan las consonantes y los ajustes de dinámica de frase. Si faltan los requisitos indicados, se informa de un error de argumentos.

Use una carpeta nueva. Compare el primer par し y sí de la voz principal con RMS igualado, primero A y luego B. La tabla indica cuánto difiere entre ambas notas el nivel del ataque (10–20 ms) respecto al sostén (100–140 ms). Otras pruebas varían solo la duración consonántica. La naturalidad sigue sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

如果 /s/ 或 /ɕ/ 较长时增益恢复使后续高音 /i/ 偏响，可启用此选项。以 50 ms 清音后的电平为参考，只校正元音开头最多 75 ms，饱和处理前的校正幅度限制在 ±1.5 dB 内。保留辅音和乐句力度设置。缺少上述必要选项时会报告参数错误。

指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律中的第一对 し 和 sí。表中数值是两音各自起音（10–20 ms）相对持续段（100–140 ms）的电平差之差的绝对值。另有仅改变辅音长度的测试。尚未听评自然度。
