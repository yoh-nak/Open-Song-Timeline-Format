# OSTF 6.0.0 · offline-singing/0.2 · unison_mix.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/unison-mix.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/unison-mix.md) [![Español](../../../../../images/nav/lang-es.svg)](unison-mix.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/unison-mix.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/unison-mix.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Mixer](../../../../../../examples/sdk/offline-singing/unison_mix.py) · [Verification](../../../../../../examples/sdk/offline-singing/check_unison_mix.py) · [Vowel takes](unison-vowels.md) · [Filter](balanced-hold.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_unison_vowels.py vowel-demo
python examples/sdk/offline-singing/unison_mix.py chosen-demo vowel-demo/o76/0 vowel-demo/o76/1 vowel-demo/o76/2 vowel-demo/o76/3
python examples/sdk/offline-singing/check_unison_mix.py vowel-demo joint-demo
~~~

~~~text
60 takes · Spanish syllables · 120 → 60 BPM · start 21000 · 135480 frames at 48 kHz
40 ms RMS range in dB · 197 windows · 10 ms hop · 0.50–2.50 s from vowel onset
                  phase first    original phase + balance    joint
mi C4                3.891              13.680                2.130
mi G4                2.305               9.356                2.175
mo E5                8.405               6.259                3.975

comparison.wav         phase first 2.8225 s | 0.50 s | joint 2.8225 s
o76/shelf-comparison.wav   balance 2.8225 s | 0.50 s | joint 2.8225 s
~~~

<a id="ja"></a>
## 日本語

1行目の合成コマンドで用意した候補を使い、各位相で母音の音量補正と帯域補正を試す。既に vowel-demo があれば再合成は不要。chosen-demo/unison.wav が選択した二声で、unison.json に出力位置、採用したリクエスト、測定値を記録する。最後のコマンドは15条件を検証し、違いがあった場合に音量をそろえた比較用WAVを作る。

位相を先に選ぶ手順に比べて音量差が0.1 dBを超えて縮んだのは8条件。帯域補正単独も含めた従来の良いほうと比べると表の3条件だった。C4の「mi」では3帯域の最大偏差が位相先行の0.299 dBから0.458 dBに増えた。上限は無補正の0.823 dB。自然さと明瞭さは未試聴。

<a id="en"></a>
## English

Use fresh output directories. The mixer reads trusted local render receipts, starting with the reference folder. The lead must match exactly. The second voice may vary only by pulse offset. A held unison requires a single lower vowel of at least one second under contiguous occurrences of the same supported IPA vowel at the same written pitch. Ineligible references return the dry mean. Mismatched eligible inputs, stale receipts and insufficient measurement energy raise errors.

The control selects a phase with the three-band guard, then tries vowel gain. For each phase, test the dry signal and the first qualifying preview, trying gain alone then the tapered shelf at decreasing preview fractions. A replacement must reduce both level range and interference deviation versus the control. The worst cancellation and maximum normalized band deviation are bounded by the original dry reference. Select the smallest qualifying range. This is a finite search. It does not guarantee the smallest possible timbre change.

unison.wav is mono PCM16. unison.json identifies the source, request IDs, placement, zero-based candidate index and measured decisions. The output is a listening mix without reusable synthesis checkpoints. Comparison pairs are RMS matched. Three of fifteen cases beat both earlier approaches by over 0.1 dB. For C4 mi the maximum band deviation rose from 0.299 to 0.458 dB versus the control, below the dry reference of 0.823 dB. Listening, continuous lyrics, external engines and real-time operation remain untested here.

<a id="es"></a>
## Español

El mezclador compara cada fase antes y después de ajustar la vocal. unison.wav contiene la mezcla y unison.json indica su posición y las tomas elegidas. En tres de quince casos, el rango de nivel se redujo más de 0,1 dB frente a ambos métodos anteriores. En «mi» de do4 la desviación máxima de banda aumentó de 0,299 a 0,458 dB frente al método que elige primero la fase. El límite de la mezcla original era 0,823 dB. Las comparaciones igualan el nivel RMS. Faltan pruebas de escucha y de tiempo real.

<a id="zh"></a>
## 简体中文

混音工具比较各相位在元音补偿前后的结果。unison.wav 保存混音，unison.json 记录输出位置和所选声部。相对于此前两种方法中较好的结果，15 组中有 3 组的音量范围缩小了 0.1 dB 以上。C4 的「mi」最大频带偏差从先选相位时的 0.299 dB 增至 0.458 dB，低于原混音的 0.823 dB 上限。对比音频已匹配均方根电平。尚未验证听感和实时性能。
