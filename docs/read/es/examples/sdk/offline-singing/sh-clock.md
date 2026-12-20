# OSTF 6.0.0 · offline-singing/0.2 · --fricative-sh + --friction-clock

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sh-clock.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sh-clock.md) [![Español](../../../../../images/nav/lang-es.svg)](sh-clock.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sh-clock.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sh-clock.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_sh_clock.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [s / z](friction-clock.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_sh_clock.py repeat-demo
```

```text
repeat.ostf          あ        し        し        し        し
48 kHz /ɕ/           —         33000     57000     81000     105000
/i/                  —         36000     60000     84000     108000
*-ab.wav             A (frictionclock) | 500 ms | B (frictionclock2)
```

| /ɕ/ · extended, compact-wide | min r | max r |
|---|---:|---:|
| A | 0.99997 | 1.00000 |
| B | −0.05365 | 0.07211 |
| B · lead vs harmony | −0.11382 | 0.03034 |

<a id="ja"></a>
## 日本語

休符の後も /ɕ/ の摩擦音を声部と絶対フレームに合わせて変えます。母音へ続く息は従来のままです。新しいフォルダーに出力し、全体RMSを合わせた主旋律で「し」4回を A、B の順に聴き比べてください。各 `mix.wav` は二声です。両オプション併用時は旧キャッシュを再生成します。

表は子音中央20 msの波形の正規化内積です。各歌声で4回から6組を比較しました。時刻変更では該当声部を全体再合成し、音程カーブだけを変えると途中から再合成します。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

After rests, /ɕ/ friction varies by voice and absolute frame. Airflow into the vowel stays intact. Use a new folder and compare four repetitions in each RMS-matched lead, A then B. Each `mix.wav` includes both voices. Rebuild old caches when combining both options.

The table uses normalized dot products of the middle 20 ms of each consonant, six pairs per singer. Moving the boundary rerenders the affected voice in full. Editing only the pitch curve permits a partial render. Naturalness and clarity remain unassessed by ear.

<a id="es"></a>
## Español

Tras las pausas, la fricción de /ɕ/ varía según la voz y la posición absoluta en muestras. Se conserva el soplo hacia la vocal. Use una carpeta nueva y compare las cuatro repeticiones de la voz principal con RMS igualado, primero A y luego B. Cada `mix.wav` contiene dos voces. Regenere la caché al combinar ambas opciones.

La tabla muestra el producto escalar normalizado de los 20 ms centrales de cada consonante, seis pares por cantante. Mover el límite obliga a sintetizar de nuevo toda la voz afectada. Cambiar solo la curva de tono permite una síntesis parcial. Quedan por evaluar la naturalidad y la claridad.

<a id="zh"></a>
## 简体中文

休止后，/ɕ/ 的摩擦声随声部和绝对采样位置变化，通向元音的气流保持不变。指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律中四次重复的“し”。各 `mix.wav` 包含两个声部。合用两个选项时需重新生成缓存。

表中为每个辅音中间 20 ms 波形的归一化内积，每个歌声比较六对。移动音素边界时重新合成整个受影响声部。只修改音高曲线时可局部重算。自然度和清晰度尚未听评。
