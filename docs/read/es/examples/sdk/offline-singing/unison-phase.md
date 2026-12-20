# OSTF 6.0.0 · offline-singing/0.2 · G4 + G4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/unison-phase.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/unison-phase.md) [![Español](../../../../../images/nav/lang-es.svg)](unison-phase.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/unison-phase.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/unison-phase.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_unison_phase.py) · [Pulse](pulse-phase.md) · [Vibrato](vibrato-duet.md) · [Index](README.md)

[帯域の比較 / Band comparison / Comparación de bandas / 频带比较](unison-vowels.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_unison_phase.py unison-demo
python examples/sdk/offline-singing/check_unison_phase.py --select unison-demo/5.75-0 unison-demo/5.75-2
~~~

~~~text
unison.ostf + mi.json · 120 → 60 BPM · 48 kHz · start 21000 · 135000 + 480 frames
lead       /m/ | /i/ G4             | G4                   | G4                  |
lower          | /i/ G4 ---------------------------------------------------------|
frame        24000                60000                  108000              156000

40 ms RMS range in dB · 197 windows · /i/ + 0.50–2.50 s · 10 ms hop
lower vibrato       zero phase      selected (½ cycle)       + vowel preview
auto                    7.56                3.79                  1.98
4.9 Hz                 10.54                4.20                  3.26
5.75 Hz                11.38                4.11                  2.31

5.75.wav           zero phase   2.8225 s | 0.50 s | selected       2.8225 s
5.75-preview.wav   selected     2.8225 s | 0.50 s | vowel preview  2.8225 s
~~~

<a id="ja"></a>
## 日本語

ユニゾンで「み」を伸ばすと、各声部のビブラートを保ったままでも、二声の重なりで音量が大きく揺れる。下声の声帯振動の読み出し位置を4通り比較した。表は母音の中央で測った音量の最大値と最小値の差。今回は全設定で半周期が選ばれた。曲ごとに再測定する。右端はさらに母音だけを音量補正した試聴用の結果。比較用WAVは前後のRMSをそろえた。

短三度と、主声の最後をA4に編集した例では新しい候補を選ばない。編集時は選択済みの下声を再利用し、差分合成と全体合成が一致した。自然さ、ほかの言語、外部エンジン、リアルタイム処理は未評価。

<a id="en"></a>
## English

Use a new demo directory. The example renders four lower pulse offsets (0, ¼, ½, ¾ cycle) per vibrato setting and writes selection.json. Selection reuses the unchanged lead. The optional --select command reads existing render folders and prints a zero-based index, eligibility and metrics as JSON. The first folder is the baseline. This example requires one lower vowel lasting at least one second against contiguous occurrences of the same supported IPA vowel at the same written MIDI pitch. It does not infer unison from measured F0. An ineligible baseline returns index 0 with eligible false. Inconsistent scores, receipts, vibrato settings or insufficient energy raise errors.

Exclude the first 500 and last 250 ms from ranking. Compare mix power with the sum of the individual powers at half amplitude. Minimize the standard deviation of this ratio in dB without increasing the mix range or deepening the worst loss. Half a cycle won for these takes only. The selected oscillator retained a constant offset over 132480 calls per setting. Measured lower vibrato rates changed by less than 0.01 Hz. The optional final column uses the existing vowel-only preview. RMS-matched comparisons cover this /i/ fixture only. Listening, other engines and real-time operation remain untested.

<a id="es"></a>
## Español

Al sostener «mi» al unísono, se compararon cuatro fases de la voz grave sin modificar el vibrato. La tabla muestra la diferencia entre el máximo y el mínimo del nivel RMS. En estas tomas se eligió medio ciclo. La última columna añade la compensación de la vocal. Las comparaciones tienen el mismo nivel RMS. La tercera menor y la melodía editada que termina en A4 quedaron fuera de la selección. Faltan las pruebas de escucha, de otros motores y de tiempo real.

<a id="zh"></a>
## 简体中文

齐唱延长的「mi」时，保留两声部各自的颤音，比较低声部的四种相位。表中是均方根电平的最大值与最小值之差。本例三种设置都选中了半周期，最后一列还加入了元音音量补偿。对比音频的两段均方根电平一致。小三度及主唱尾音改为 A4 的版本不重新选择相位。听感、其他引擎及实时性能尚未验证。
