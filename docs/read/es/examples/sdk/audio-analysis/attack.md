# Attack timing / 発音時刻 / Tiempo de ataque / 起音时刻

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/attack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/attack.md) [![Español](../../../../../images/nav/lang-es.svg)](attack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/attack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/attack.md)


[Audio analysis](README.md) · [Bursts / 過渡音 / Transitorios / 瞬态](burst.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
source frames / 元音声のフレーム / fotogramas de origen / 原音频帧
  candidate             midpoint              flux peak
      0 ------------------ 441 ------------------ 882
                [176 ← split → 176]
                before         after

20 ms matches / 一致 / aciertos / 匹配    █ ≈ 20
original   ███████████████████     376
+10 ms     ██████████████████████  437
+20 ms     ██████████████████████  438
attack     █████████████████████   420
```

### 日本語

ピアノの発音候補835件の数を変えず、元の時刻、一律に10 msまたは20 ms遅らせた時刻、波形から求めた立ち上がり時刻を比べた。立ち上がり補正で20 ms以内の一致は44件増えたが、13録音中5録音では減った。元の50 ms以内の対応688組を固定すると、絶対誤差の中央値が最も小さいのは10 ms遅らせた場合だった。それでも296組で誤差が増えた。注釈との一致は聴感上の正しさを保証しない。既定の検出と編集候補は変更しない。

### English

Compare the same 835 piano detections at their original times, 10 or 20 ms later, and at estimated attacks. Attack timing gained 44 matches within 20 ms overall but lost matches on five of 13 recordings. On the original 688 pairs within 50 ms, the 10 ms shift had the smallest median absolute error, yet worsened 296 pairs. Annotation agreement does not establish perceptual accuracy. Defaults and edit proposals remain unchanged.

### Español

Se compararon las mismas 835 detecciones de piano en el instante original, 10 o 20 ms después y en el ataque estimado. El ataque estimado añadió 44 aciertos a 20 ms en total, pero perdió aciertos en cinco de las 13 grabaciones. Al fijar los 688 pares originales a 50 ms, retrasar 10 ms dio la menor mediana del error absoluto, aunque empeoró 296 pares. La coincidencia con anotaciones no garantiza precisión perceptiva. La detección y las propuestas no cambian.

### 简体中文

对同一批 835 个钢琴候选比较原时刻、延后 10 或 20 ms 和估计起音时刻。估计起音使 20 ms 内的匹配总数增加 44 个，但 13 段录音中有 5 段减少。固定原先 50 ms 内匹配的 688 对后，延后 10 ms 的绝对误差中位数最小，仍有 296 对误差增大。标注匹配不能保证听感准确。默认检测和编辑建议不变。

### Replay / 再現 / Reproducción / 复现

Use the same [13 local MusicNet piano pairs and intervals](growth.md). Set OSTF_GROWTH_MUSICNET to their directory for the recording test. Use new output names.

```sh
python onset_attack.py MUSICNET_DIR six.json --baseline
python onset_attack.py MUSICNET_DIR seven.json
python -m unittest -v test_onset_attack test_onset_burst
```

[onset_attack.py](../../../../../../examples/sdk/audio-analysis/onset_attack.py) · onset-attack/1 · offline Python example only.
`attack(samples, frame, *, start=0) -> dict` takes normalized 44100 Hz mono PCM, an absolute candidate frame and the absolute first frame of the buffer. Invalid integer coordinates, nonfinite context or incomplete coverage raise ValueError. frames is the half-open source interval [frame−177, frame+1058). At each integer split from frame through frame+882, compare sums of squared first differences over the adjacent 176 differences on each side. The difference ending at the split belongs to the right. Use the earliest maximum increase. Return split, both RMS values and gainDb (floor 1e−6). proposal keeps frame below 3 dB. Confidence is null.

The study uses only guarded detections. It holds all variants at the original position when fluxPeak reaches the exclusive scoring end (zero holds here). methods contains actual scored frames. No crossing or merging is allowed. Match labels independently at each tolerance. fixed50 instead keeps original pairs, including errors beyond 50 ms. Positive signed errors are late. Pool by calling `fixed(six["recordings"] + seven["recordings"])` on decoded reports.

| method | 20 ms matches (6 + 7 takes) | 50 ms matches (6 + 7) | fixed median absolute error (frames) | improved / worse / same | beyond 50 ms |
|---|---|---|---:|---|---:|
| guarded | 111 + 265 | 220 + 468 | 820 | 0 / 0 / 688 | 0 |
| midpoint | 133 + 304 | 228 + 476 | 687 | 392 / 296 / 0 | 12 |
| fluxPeak | 143 + 295 | 227 + 475 | 704.5 | 340 / 348 / 0 | 39 |
| attack | 129 + 291 | 224 + 477 | 721.5 | 299 / 280 / 109 | 22 |

Repeated starts matched within 20 ms stayed at 15/31 overall for attack and guarded. The six takes gained one and the seven lost one. These passages were used previously. No SDK exports, retiming of source audio or automatic application.
