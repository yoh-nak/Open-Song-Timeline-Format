# OSTF 6.0.0 · offline-singing/0.2 · --balanced-hold

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/balanced-hold.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/balanced-hold.md) [![Español](../../../../../images/nav/lang-es.svg)](balanced-hold.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/balanced-hold.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/balanced-hold.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_balanced_hold.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Filter](../../../../../../examples/sdk/offline-singing/unison_balance.py) · [Phase selection](unison-vowels.md) · [Index](README.md)

[位相と補正の比較 / Compare processed phases / Comparar fases procesadas / 比较处理后的相位](unison-mix.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_balanced_hold.py hold-demo
python examples/sdk/offline-singing/duet_preview.py hold-demo/o76 --balanced-hold
~~~

~~~text
Spanish IPA · G4 and E5 · 120 → 60 BPM · 48 kHz · start 21000 · length 135480
mix.wav                      | /m/ | vowel                                      | tail |
balanced-hold.wav            | dry | vowel preview + tapered shelf    | dry 220 ms       |

comparison       40 ms RMS range (dB)    maximum band deviation (dB)   preview fraction
i76.wav  mi E5   6.85 → 2.83              0.077 → 0.011                 1
o76.wav  mo E5   8.41 → 6.26              0.067 → 0.058                 ½
u76.wav  mu E5   7.56 → 3.05              0.106 → 0.042                 1
a67.wav  ma G4   7.56 → 3.24              0.302 → 0.291                 1

RMS matched      original 2.8225 s | 0.50 s | adjusted 2.8225 s
~~~

<a id="ja"></a>
## 日本語

前回の位相選択と母音補正で元の音を残した4例を、同じ声部のまま再処理した。母音の音量を整えると高域が相対的に強くなったため、低域の量を調整し、500、1500、3000 Hz付近のパワーを再測定した。表の右列は通常の母音補正を混ぜた割合。「mo」は半分で条件を満たした。母音開始から0.50〜2.50秒の間を40ミリ秒の窓で測り、10ミリ秒ずつ移動した。

この試聴処理は保存済みの二声を使う。別の位相も選べる場合はそちらが有利なこともある。C4の「mi」の音量差はこの処理だけで13.68 dB、前回の位相選択と母音補正で3.89 dBだった。音色の測定は3帯域に限る。自然さや発音の明瞭さは未試聴。

<a id="en"></a>
## English

Use a fresh demo directory. Run the standalone flag alone on two verified offline-mix/1 stems. It writes balanced-hold.wav and balanced-hold.json with PCM placement, request IDs and the decision. Original stems, pitch, timing and mix files stay unchanged. The lower voice must hold one supported IPA vowel for at least one second against the same contiguous vowel and written pitch. An ineligible pair uses the dry mean. Invalid receipts or insufficient analysis energy raise errors.

The preview first tries vowel-only gain. If needed, it tries 100%, 75%, 50% and 25% of that change, each with a symmetric 57-tap triangular low-pass component mixed back at −0.15 to +0.18 in steps of 0.005. The centered filter adds no placement offset. Match analysis energy and fade the shelf over 30 ms at each end. A candidate must reduce both level range and interference deviation without clipping, deeper cancellation or higher maximum normalized deviation across three Q=1 probes relative to independent stem powers. Keep the first passing result or retain the dry mix. The E5 to F♯5 lead edit disabled processing and matched fresh synthesis. Listening, other engines and real-time use remain untested.

<a id="es"></a>
## Español

Se reutilizaron las dos voces de cuatro sílabas sostenidas. Tras suavizar el volumen, se ajustó la energía grave y se midió la desviación máxima en tres bandas. La última columna indica la fracción de la corrección de volumen aplicada. En «mo» bastó la mitad. Los WAV comparan el original con el resultado al mismo nivel RMS. Al cambiar la última nota principal de mi5 a fa♯5 se conservó la mezcla original. Quedan pendientes la escucha y las pruebas en tiempo real.

<a id="zh"></a>
## 简体中文

对四个延长音节使用原来的两个声部，平滑音量后调整低频能量，再测量三个频带的最大偏差。表格最后一列是元音音量补偿的混合比例。「mo」采用了一半的补偿量。对比音频先播放原混音，再播放调整版，两段均方根电平一致。主唱尾音从 E5 改为 F♯5 后保留原混音。听感和实时性能尚未验证。
