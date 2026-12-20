# OSTF 6.0.0 · offline-singing/0.2 · ma me mi mo mu

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/unison-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/unison-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](unison-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/unison-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/unison-vowels.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_unison_vowels.py) · [Selector](../../../../../../examples/sdk/offline-singing/check_unison_phase.py) · [Unison](unison-phase.md) · [Index](README.md)

[元の音を残した4例 / Four retained mixes / Cuatro mezclas conservadas / 四个保留原混音的示例](balanced-hold.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_unison_vowels.py vowel-demo
python examples/sdk/offline-singing/check_unison_phase.py --select-balanced vowel-demo/i60/0 vowel-demo/i60/1 vowel-demo/i60/2 vowel-demo/i60/3
~~~

~~~text
Spanish IPA · 120 → 60 BPM · 48 kHz · start 21000 · 135000 + 480 frames
40 ms RMS range, dB · 197 windows · 10 ms hop · 0.50–2.50 s from vowel onset
          C4 (60)             G4 (67)             E5 (76)
ma        6.03 → 3.47 P       7.56 = 7.56         6.33 → 6.18
me        8.96 → 3.96 P      11.67 → 2.46 P       6.87 → 2.48 P
mi       16.80 → 3.89 P      11.38 → 2.31 P       6.85 = 6.85
mo        6.86 → 3.02 P       9.71 → 2.45 P       8.41 = 8.41
mu       12.67 → 2.14 P       5.06 → 2.56 P       7.56 = 7.56

audition.wav   baseline  2.8225 s | 0.50 s | final      2.8225 s
selectors.wav  standard  2.8225 s | 0.50 s | balanced   2.8225 s
~~~

<a id="ja"></a>
## 日本語

スペイン語の5音節を3音域で伸ばし、下声の位相を4通りずつ比較した。表は母音内の最大音量と最小音量の差。P は位相選択後に母音の音量補正を採用した例で、= は元の音を維持した例。比較用WAVの前後は全体のRMSをそろえた。

通常の選択に加え、500、1500、3000 Hz付近のパワーを同じ全体音量で比べ、声部別パワーの和に対する偏りの最大値が増えない候補を選べる。C4の「mi」では通常の選択で音量差が2.99 dB、帯域を考慮すると7.78 dB、さらに母音補正を加えると3.89 dBになった。i60/selectors.wav は前の2つ、i60/audition.wav は元の音と最終結果の比較。帯域の測定だけでは発音の明瞭さや自然さは判断できない。未試聴。

<a id="en"></a>
## English

Use a fresh directory. Each score.ostf and choices.json describes one sustained Spanish syllable. The lead spans three notes and the lower vowel spans one. The lower vibrato setting is 5.75 Hz. The optional --select-balanced mode adds a constraint to [phase selection](unison-phase.md). Three overlapping bandpass probes (Q = 1) measure the mixture against summed individual powers after normalizing for total energy. The largest absolute dB deviation across probes cannot increase over the first candidate. This does not constrain each frequency separately. The command prints the phase index and probe data as JSON. It does not apply the preview.

The example separately tries vowel-only processing on the selected take. P requires smaller level range and interference deviation than the selected take, with no deeper cancellation or larger maximum probe deviation than the original. An equals sign keeps the original. See results.json for all decisions. RMS-matched audition.wav pairs are written for changed cases, selectors.wav when the two selectors disagree. The greatest measured change in lower vibrato rate between raw takes was below 0.0027 Hz. These isolated syllables do not establish Spanish fluency, perceptual quality, real-time support or external engine behavior.

<a id="es"></a>
## Español

Se compararon cuatro fases de la voz grave para cinco sílabas sostenidas en tres registros. La tabla muestra la diferencia entre los niveles RMS máximo y mínimo. P indica que también se aplicó la compensación de la vocal. El signo = conserva la mezcla original. Se limitó la desviación máxima de tres bandas centradas en 500, 1500 y 3000 Hz. En audition.wav se escucha primero el original y luego el resultado al mismo nivel RMS. Faltan pruebas de escucha, de canto continuo en español y de tiempo real.

<a id="zh"></a>
## 简体中文

五个西班牙语音节分别在三个音区延长，每次比较低声部的四种相位。表中是均方根电平的最大值与最小值之差。P 表示还采用了元音音量补偿，等号表示保留原混音。选择时限制以 500、1500 和 3000 Hz 为中心的三个频带中的最大偏差。audition.wav 先播放原版，再播放调整版，两段均方根电平一致。尚未验证听感、连续西班牙语演唱和实时性能。
