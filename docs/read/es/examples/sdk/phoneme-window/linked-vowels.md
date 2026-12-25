# --linked-vowel-core · IPA

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/linked-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/linked-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](linked-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/linked-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/linked-vowels.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_linked_vowels.py) · [--late-linked-core](late-linked.md) · [Level](short-guard.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · extended / compact

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_linked_vowels.py build/linked-vowels-demo
```

```text
--keep-vowel-attack + --curve-join → --linked-vowel-core
fast.ostf   みあい    m i | a                          | i
frame                 60000  60288             61312  61600
                           6 ms | parallel tract | 6 ms
iai aie eio oai iue eui uoa aou × MIDI 57 / 64 × 25 / 33.33 / 41.67 ms × 2
```

| Direct probes | Baseline | Linked |
|---|---:|---:|
| Median distance to held vowel | 0.1371 | 0.0238 |
| Closer to control | — | 96 / 96 |

## en

Run in a fresh directory. The opt-in reference engine retains the outgoing resonance in parallel for short, distinct IPA vowels within one lyric unit when adjacent note bends meet. It leaves the first and last 6 ms of the short vowel intact in the score test. Each *-ab.wav plays the baseline and enabled version with matched RMS and a 0.5 s pause. Distance is half the L1 difference between normalized powers of the first six harmonics near the middle of the vowel. The control repeats that vowel in the last gate. Four restarts matched audio and state. Spectral evidence only. No intelligibility panel, commercial DAW or realtime test.

## ja

新規出力先を使います。同じ歌詞単位に異なる短いIPA母音が明示され、連続する音符の直線補間カーブが同じ音高で接続するとき、前の母音の共鳴を並行して残します。「みあい」のスコアでは短い「あ」の冒頭と末尾各6 msは変化しませんでした。比較WAVは実効値を合わせ、従来方式、0.5秒の無音、適用後の順です。比較対象は最後の母音を中央と同じ母音にした音声です。中央付近の第1〜第6倍音の電力比を求め、比較対象との各差の絶対値の合計を2で割りました。4回の再開で音声と状態が一致しました。倍音の測定であり、聞き取りやすさの試聴評価、商用DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. Si dos vocales IPA distintas de una unidad tienen curvas lineales que coinciden en el límite, el motor puede mantener en paralelo la resonancia saliente. En la prueba con partitura se conservaron los primeros y últimos 6 ms. Cada WAV compara ambas versiones con RMS igualado y 0,5 s de silencio. La distancia es la mitad de la suma de diferencias absolutas de las potencias normalizadas de los seis primeros armónicos en el centro. El control repite la vocal central en la última nota. Cuatro reanudaciones conservaron audio y estado. Sin evaluación de inteligibilidad, DAW comercial ni tiempo real.

## zh

使用新目录。同一歌词单元内不同 IPA 元音的线性音高曲线在边界相接时，可并行保留前一元音的共鸣。示例中短元音首尾各 6 ms 不变。比较 WAV 已匹配 RMS，原版和新版之间静音 0.5 秒。对照组在末音重复中央元音。距离为中央位置前六个谐波归一化功率差绝对值之和的一半。四次恢复均保持音频和状态一致。仅测量频谱，未验证听辨效果、商用 DAW 或实时处理。
