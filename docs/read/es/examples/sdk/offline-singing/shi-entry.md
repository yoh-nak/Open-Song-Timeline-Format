# OSTF 6.0.0 · offline-singing/0.2 · --fricative-sh + --close-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/shi-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/shi-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](shi-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/shi-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/shi-entry.md)

[Español](#es)


[「し」の反復 / Repeated し / Repetición de し / 重复的 し](sh-clock.md)

[子音長と歌い出し / Consonant length and attack / Duración consonántica y ataque / 辅音时长与起音](fricative-level.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_shi_entry.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [IPA ɕ](fricative-sh.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_shi_entry.py shi-demo
```

```text
shi-si.ostf        あ       し        sí        sí        し
IPA                a        ɕi        si        si        ɕi
48 kHz consonant   —        34800     57000     81000     105000
vowel              24000    36000     60000     84000     108000
lead MIDI          64       80 → 81   80 → 81   82 → 81   82 → 81
*-ab.wav           A (+palatal/1)  | 500 ms |  B (+palatal/2, -shentry/1)
```

| 50 ms + 300 ms · /ɕi/ vs /si/ · MIDI 69, 76, 78–82, 85 | max Δ A (dB) | max Δ B (dB) |
|---|---:|---:|
| extended | 3.26 | 0.23 |
| compact-wide | 3.40 | 0.20 |

<a id="ja"></a>
## 日本語

新しいフォルダーを指定し、主旋律全体のRMSを合わせた A、B の順に最初と最後の「し」を聴き比べます。二声は各フォルダーの `mix.wav` です。/ɕ/ の波形を保ち、続く高い /i/ の補強を早めます。両オプションを併用すると、再開データが /ɕ/ と他の口蓋音を区別するため、旧キャッシュは再生成します。

表では母音の冒頭（10–20 ms）と持続部（100–140 ms）の音量差を測り、同じ位置で子音を替えたときにその値がどれだけ変わるかを示します。混在スコアの隣り合う音は位置も変わるため、別に比較します。明示IPAの例で、自然さや聞き取りやすさは未評価です。

<a id="en"></a>
## English

Use a new directory. Compare the first and last し in each RMS-matched lead, A then B. Each `mix.wav` includes both voices. The /ɕ/ waveform stays intact while high /i/ receives earlier support. Regenerate caches with both options because resume data now distinguishes /ɕ/ from other palatals.

The table gives the largest change in onset (10–20 ms) versus sustain (100–140 ms) level difference when swapping consonants at the same position. Adjacent notes in the mixed score are separate comparisons. This explicit IPA example has no listening assessment of naturalness or intelligibility.

<a id="es"></a>
## Español

Use una carpeta nueva. Compare el primer y el último し de la voz principal con RMS igualado, primero A y luego B. Cada `mix.wav` incluye las dos voces. Se conserva la onda de /ɕ/ y se adelanta el refuerzo de /i/ aguda. Regenere la caché al combinar ambas opciones, pues la reanudación distingue /ɕ/ de otras palatales.

La tabla muestra el cambio máximo en la diferencia de nivel entre ataque (10–20 ms) y sostén (100–140 ms) al alternar las consonantes en la misma posición. Las notas contiguas se comparan por separado. Este ejemplo con IPA explícito carece de evaluación auditiva de naturalidad e inteligibilidad.

<a id="zh"></a>
## 简体中文

指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律中首尾两个“し”。每个 `mix.wav` 包含两个声部。保留 /ɕ/ 波形，提前增强其后的高音 /i/。两个选项合用时，续算数据会区分 /ɕ/ 与其他腭音，需要重新生成缓存。

表格显示同一位置替换辅音后，起音（10–20 ms）与持续段（100–140 ms）电平差的最大变化。混合歌词中相邻音符另行比较。本示例使用显式 IPA，尚未听评自然度和清晰度。
