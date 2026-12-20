# Offline singing 0.2 · 99.5 → 100 ms · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/gradual-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/gradual-release.md) [![Español](../../../../../images/nav/lang-es.svg)](gradual-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/gradual-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/gradual-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host test](../../../../../../examples/sdk/offline-singing/check_gradual_release.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Breath release](breath-release.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_gradual_release.py release-demo
```

```text
125 BPM · 960 PPQ · 48 kHz     a   i   ɯ   e   o   u
shorter.ostf    99.5 ms   | 150.5 ms rest | 150 ms vowel
short.ostf     100.0 ms   | 150.0 ms rest | 150 ms vowel
A   --glottal --phrase-dynamics --soft-ending --breath-release
B   A + --gradual-release
```

| RMS difference / RMS of shorter vowel | A | B |
|---|---:|---:|
| extended · MIDI 65 | 6.40–10.68% | 0.95–1.66% |
| compact-wide · MIDI 60 | 7.70–12.62% | 1.03–1.46% |

<a id="ja"></a>
## 日本語

extended-ab.wav と compact-wide-ab.wav は、同じ short.ostf を A、B の順に実効値をそろえて収録しています。同じ母音が2回ずつ続き、短い1音目の語尾だけが変わります。B は休符前の単独の母音で、長さが60～140 msの間に声門の閉じ方と息の量を徐々に変えます。

表は各設定で1音目を0.5 ms伸ばした際の波形差です。共通の4,776サンプルで差分の実効値を短い方の実効値で割り、6母音の範囲を示しています。休符を10、20、40、90、150、250 msに固定した別の72条件でも差が縮まり、休符なしの12条件では設定間のPCMが同一でした。音程編集時の差分ミックスも全合成と一致しました。自然さとリアルタイム動作は未評価です。

<a id="en"></a>
## English

extended-ab.wav and compact-wide-ab.wav play the same short.ostf with full-take RMS matched, A then B. Each vowel repeats twice. Only the ending of the shorter first note changes. B gradually adjusts glottal closure and aspiration for individual pre-rest vowels lasting 60–140 ms.

The table compares each setting with itself after extending the first note by 0.5 ms. Divide RMS of the difference over 4,776 shared samples by RMS of the shorter vowel. Ranges cover six vowels. All 72 separate trials with fixed 10, 20, 40, 90, 150 or 250 ms gaps reduced the difference. All 12 gapless trials kept identical PCM across settings. A partial pitch edit matched the fresh mix. Listening and real time remain untested.

<a id="es"></a>
## Español

extended-ab.wav y compact-wide-ab.wav reproducen short.ostf con RMS igualado sobre la toma completa, primero A y luego B. Cada vocal aparece dos veces. Solo cambia el final de la primera nota, más corta. B ajusta gradualmente el cierre glótico y el aire en vocales individuales de 60 a 140 ms antes de una pausa.

La tabla compara cada ajuste consigo mismo al prolongar la primera nota 0,5 ms. Se divide el RMS de la diferencia en las 4776 muestras comunes por el RMS de la vocal más corta. Los intervalos abarcan seis vocales. La diferencia disminuyó en 72 pruebas con pausas fijas de 10, 20, 40, 90, 150 o 250 ms. En 12 pruebas sin pausa el PCM fue idéntico entre ajustes. La edición parcial de tono coincidió con la mezcla completa. Faltan pruebas de escucha y tiempo real.

<a id="zh"></a>
## 简体中文

extended-ab.wav 和 compact-wide-ab.wav 使用相同的 short.ostf，按全长匹配均方根电平，先播放 A 再播放 B。每个元音连续出现两次，只有较短的第一个音的末尾发生变化。B 在休止前的单个元音时长为 60 至 140 毫秒时逐渐调整声门闭合与气声量。

表中对每种设置分别比较首音延长 0.5 毫秒前后的波形。以共同的 4776 个采样点上差值的均方根除以较短元音的均方根，列出六个元音的范围。另测 10、20、40、90、150 和 250 毫秒固定休止，72 例差异均缩小。12 个无休止用例的两种设置输出相同 PCM。修改音高后的局部混音与完整合成一致。尚未试听或验证实时运行。
