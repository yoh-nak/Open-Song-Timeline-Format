# OSTF 6.0.0 · offline-singing/0.2 · --short-unison

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_short_unison.py) · [Preview](duet_preview.py) · [Processing](unison_balance.py) · [Long vowels](phrase-unison.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_unison.py short-demo
python examples/sdk/offline-singing/duet_preview.py short-demo/e-240/0 --short-unison
~~~

`short-demo/e-240/compare.wav` · `mix.wav` → 0.5 s → `short-unison.wav` · RMS matched

`short-demo/e-240/0/short-unison.json` · `short-unison-preview/1` · absolute [startFrame, endFrame) · 48 kHz

| /h/ − vowel RMS, dB · phase 0 | 160 → 200 BPM | 240 → 200 BPM |
|---|---:|---:|
| mi mapa、はなのめ | −12.04 → −10.75 | −10.90 → −9.56 |
| mi mapa、へやのね | −14.08 → −12.46 | −13.16 → −11.52 |
| mi mapa、ほのかな | −13.13 → −11.47 | −12.40 → −10.74 |

~~~text
                     tempo change
/h/                  | vowel                                      |
dry ─────────────────┼───╲____________________________________╱───┤
                     3 ms  12 ms       ≤ 1.8 dB        12 ms  3 ms
~~~

<a id="ja"></a>
## 日本語

同じ高さで歌う2声の母音が強く重なり、先行する息が相対的に弱くなるときの試聴用。元のスコア、声部、ミックスは保持する。開始・終了・MIDI・IPAが一致する単一母音（40 ms超、300 ms未満）が対象。明示曲線、独自名前空間、音素の重なりは除く。2声の和の電力が各声部の電力の合計を1 dB超上回るとき、超過分を最大1.8 dB抑える。両端3 msと子音はそのまま。40〜55 msと240〜300 msでは効果を徐々に切り替える。

表は通常ミックスから試聴版への変化。もう一方の声を半周期ずらした試験では42区間中22区間で電力比が0.5以下になり、補正せず cancellation と記録した。歌詞の聞き取りやすさは未評価。

<a id="en"></a>
## English

Preview a two-voice unison where reinforced vowels mask the relative level of an earlier breath. The original score, stems and mix stay intact. Only single IPA vowels with matching times, symbol and MIDI pitch longer than 40 ms and shorter than 300 ms qualify. Exclude overlaps, private namespaces and explicit pitch curves. When summed waveform power exceeds the sum of individual powers by more than 1 dB, trim the excess by up to 1.8 dB. Leave consonants and the outer 3 ms untouched. Feather the effect over 40–55 and 240–300 ms of duration.

The table compares the original mix with the preview. At a half-cycle offset in the second voice, 22 of 42 regions had a power ratio at or below 0.5. They were left untouched and marked cancellation. Intelligibility remains untested.

<a id="es"></a>
## Español

Preescucha para dos voces al unísono cuando las vocales reforzadas reducen el nivel relativo del aire anterior. Conserva el archivo, las pistas y la mezcla. Solo se procesan vocales IPA individuales de más de 40 y menos de 300 ms con tiempos, símbolo y tono MIDI idénticos. Se excluyen solapamientos, espacios de nombres privados y curvas de tono explícitas. Si la potencia de la onda sumada supera en más de 1 dB la suma de potencias, se atenúa el exceso hasta 1,8 dB. Se conservan las consonantes y los 3 ms de cada extremo. La intensidad varía gradualmente entre 40–55 y 240–300 ms.

La tabla compara la mezcla original con la preescucha. Con un desfase de medio ciclo en la segunda voz, 22 de 42 regiones dieron una relación de potencia de 0,5 o menos. Se marcaron como cancellation sin modificarlas. Inteligibilidad sin evaluar.

<a id="zh"></a>
## 简体中文

两声部齐唱时，元音叠加可能使前面的气声相对变弱。试听保留原始文件、分轨与混音。只处理起止时间、符号与 MIDI 音高相同且时长大于 40 ms、小于 300 ms 的单个 IPA 元音。排除重叠音素、私有命名空间和显式音高曲线。当波形相加后的功率比各声部功率之和高出 1 dB 以上时，将超出部分最多衰减 1.8 dB。辅音和元音两端各 3 ms 保持不变。在 40–55 和 240–300 ms 时长范围内逐渐过渡。

表格对比原始混音和试听版。第二声部偏移半周期时，42 个区间中有 22 个功率比不超过 0.5，保留原音并标记为 cancellation。尚未评估歌词可懂度。
