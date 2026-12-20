# Offline singing 0.2 · ひゅう · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/long-vowel.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/long-vowel.md) [![Español](../../../../../images/nav/lang-es.svg)](long-vowel.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/long-vowel.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/long-vowel.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Test and host](../../../../../../examples/sdk/offline-singing/check_long_vowel.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Wind song](wind-song.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_long_vowel.py long-demo
```

```text
wind.ostf    ひゅ          う           ひゅ           う
48 kHz       24000        30000        36000         42000
lead         n0.p1   →    n1.p0        n2.p1    →    n3.p0
--glottal --legato --carry-vowel lead.n0.p1 lead.n1.p0 --carry-vowel lead.n2.p1 lead.n3.p0
```

| Hz · 30000 | −60 ms | −36 ms | −24 ms | −12 ms | +12 ms |
|---|---:|---:|---:|---:|---:|
| A · extended · ɯ | 293.64 | 293.63 | 293.68 | 293.69 | 348.72 |
| B · extended · ɯ | 293.64 | 301.16 | 318.87 | 336.84 | 349.15 |
| B · compact · u | 293.65 | 300.99 | 317.34 | 336.92 | 349.14 |
| B · compact-wide · ɯ | 174.62 | 180.19 | 193.97 | 209.65 | 219.95 |

<a id="ja"></a>
## 日本語

duet-ab.wav は「風の歌」の二声、extended-ab.wav は主旋律、compact-ab.wav は代替発音です。全長の実効値をそろえ、従来の A、長音をつないだ B の順に収録しました。表は最初の「ひゅう」の音符境界を基準に、12 ms窓の相関から推定した音程です。

別の歌詞単位に分けた同じ母音をつなぐには、前後の音素イベントIDを組で指定します。隣接する音符で発音が一致し、両方にピッチカーブがなく、音程差が1オクターブ以内の場合、前の母音の最後の最大48 msで移行します。後ろのIDに --reattack も指定するとエラーになります。未指定の組には従来の処理が適用されます。

6か所の音量変動幅は10 ms窓で最大1.76 dBでした。下声の1回目と代替発音の2回目では従来より少し増えました。下降に編集した2回目の主旋律も差分ミックスと全合成が一致しました。未試聴で、リアルタイム動作は未検証です。

<a id="en"></a>
## English

Hear the duet in duet-ab.wav, the lead in extended-ab.wav and the substitute in compact-ab.wav. Each file plays the original A then the connected B, RMS matched over the full take. The table estimates pitch by 12 ms correlation around the first note change.

Pass both event IDs to connect equal vowels in separate lyric units on adjacent notes. The glide uses up to the final 48 ms of the first vowel, within an octave and without pitch curves on either note. A conflicting --reattack on the second ID is an error. Unmarked pairs keep their existing behavior.

The largest level range over six joins was 1.76 dB using 10 ms windows. It rose slightly on the first lower join and second substitute join. The incremental mix after changing the second lead join to a descent matched a full render. Listening and real time remain untested.

<a id="es"></a>
## Español

duet-ab.wav contiene el dúo, extended-ab.wav la melodía y compact-ab.wav la alternativa. Cada archivo presenta A original y B enlazada con RMS igualado sobre la toma completa. La tabla estima la altura mediante correlación de 12 ms alrededor del primer cambio de nota.

Indique ambos eventos para unir vocales iguales en unidades de letra distintas y notas contiguas. La transición ocupa hasta los últimos 48 ms de la primera vocal, con un intervalo máximo de una octava y sin curvas de altura en las dos notas. Usar --reattack en el segundo evento produce un error. Los pares sin marcar mantienen su comportamiento.

La variación máxima de nivel en seis enlaces fue de 1,76 dB en ventanas de 10 ms. Aumentó ligeramente en el primer enlace de la voz grave y el segundo de la alternativa. Al convertir el segundo enlace de la melodía en un descenso, la mezcla parcial coincidió con la síntesis completa. Faltan la escucha y las pruebas en tiempo real.

<a id="zh"></a>
## 简体中文

duet-ab.wav 是二重唱，extended-ab.wav 是主旋律，compact-ab.wav 使用替代发音。各文件按全长匹配均方根电平，先播放原版 A，再播放连音版 B。表中音高通过首个音符交界处附近的 12 毫秒相关窗口估计。

指定前后两个音素事件 ID，即可连接分属不同歌词单元、位于相邻音符上的相同元音。音程不超过八度且两个音符均无音高曲线时，过渡最多占前一个元音的最后 48 毫秒。若第二个事件同时指定 --reattack，将报错。未标记的组合沿用原有处理。

以 10 毫秒窗口测得六处衔接的最大电平变化范围为 1.76 dB。低声部第一处和替代发音第二处略有增加。将主旋律第二处改为下行后，局部混音与完整合成一致。尚未试听或验证实时处理。
