# Partial growth / 倍音の変化 / Cambio de parciales / 分音变化

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/growth.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/growth.md) [![Español](../../../../../images/nav/lang-es.svg)](growth.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/growth.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/growth.md)


[Audio analysis](README.md) · [Level / 音量 / Nivel / 电平](envelope.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
                 candidate / 発音候補 / candidato / 候选
                             |
  -30 ms   -20 ms            0           +20 ms   +30 ms
    [FFT]    [FFT]                         [FFT]    [FFT]
    mean power A                           mean power B
                10 log10(B/A) per band
```

### 日本語

ピアノの持続音の揺れを発音と誤認する条件を調べるため、位相から追加した候補の前後で同じ周波数帯を測る。図の時刻は窓の中心。2帯域以上で3 dB以上強まった候補だけを残すと、前回の6録音で75件中0件、別の7録音で23件中1件になった。録音内で、正解に一致した候補と音符の途中にある未一致候補を組にして、上昇幅が2番目に大きい帯域を比較した。正解側が上回ったのは75組中28組と21組中9組。両群がある録音は各4本と2本で、同じ候補を複数の組に使う。発音の判定には採用しない。帯域は個別の音符を分離したものではない。

### English

Compare the same partial bands around each phase addition to investigate false attacks during sustained piano notes. The diagram marks window centers. Requiring two bands to grow by at least 3 dB retained 0/75 additions on the previous six takes and 1/23 on seven other takes. Within each take, compare the second-largest change for every matched addition against each unmatched addition inside an annotated note away from starts. Matches ranked higher in 28/75 and 9/21 pairs. Only four and two takes contributed pairs, which reuse candidates. Bands may mix notes. Keep the detector unchanged.

### Español

Para investigar falsos ataques durante notas sostenidas de piano, se comparan las mismas bandas antes y después de cada candidato de fase. La figura marca los centros de las ventanas. Exigir un aumento de 3 dB en dos bandas conservó 0/75 candidatos en las seis tomas anteriores y 1/23 en otras siete. Por toma se comparó el segundo mayor cambio de cada acierto con el de cada candidato sin coincidencia dentro de una nota y lejos de los ataques. Los aciertos ganaron en 28/75 y 9/21 pares. Solo cuatro y dos tomas aportaron pares que reutilizan candidatos. Las bandas pueden mezclar notas. Se mantiene el detector.

### 简体中文

为分析钢琴持续音中的误检，在每个相位新增候选前后测量相同频带。图中标出窗中心。要求至少两个频带上升 3 dB，原六段录音保留 0/75 个候选，另七段保留 1/23 个。在同一录音内，将每个匹配候选与远离起音且位于标注音符内的未匹配候选配对，比较第二大的频带增幅。匹配者胜出 28/75 和 9/21 对。分别只有四段和两段录音能配对，候选重复使用。频带可能混合多个音符。检测器保持不变。

### Replay / 再現 / Reproducción / 复现

From this directory use the six piano WAV/CSV pairs in [balanced.json](../../../../../../examples/sdk/audio-analysis/balanced.json) for baseline and seven piano pairs in [harmonics.json](../../../../../../examples/sdk/audio-analysis/harmonics.json) and [transients.json](../../../../../../examples/sdk/audio-analysis/transients.json) for comparison. The latter use [36,48) seconds and appeared in earlier research. No claim of unseen performers. Audio stays local.

```sh
python onset_growth.py MUSICNET_DIR baseline.json --baseline
python onset_growth.py MUSICNET_DIR comparison.json
python -m unittest -v test_onset_growth
```

Set OSTF_GROWTH_MUSICNET to the directory for the optional 13-take test. Output files must be new.

[onset_growth.py](../../../../../../examples/sdk/audio-analysis/onset_growth.py) · onset-growth/1 · offline Python example only.
`growth(samples, frame, bins, *, start=0) -> dict` takes normalized 44.1 kHz mono PCM, absolute source frame and ordered FFT bin numbers (2…510, spacing ≥3, at least two). It returns half-open frame windows, raw sums of squared unnormalized Hann FFT magnitudes over each bin and its neighbors, changes in dB (mean power floor 1e-12), rising band count and null confidence. Invalid coordinates, incomplete windows, nonfinite window samples or invalid bands raise ValueError. No padding. The phase detector supplies fixed centers. Labels enter only scoring and separation50. Missing pairs give null rankFraction. Ties count half. No SDK change or edit application.

50 ms · TP / FP / FN · repeated starts matched

| takes | guarded | phase | level | joint = combined |
|---|---|---|---|---|
| 6 | 220/103/148 · 15/21 | 230/168/138 · 16/21 | 228/163/140 · 16/21 | 220/103/148 · 15/21 |
| 7 | 468/44/223 · 7/10 | 475/60/216 · 7/10 | 473/53/218 · 7/10 | 469/44/222 · 7/10 |

Guarded keeps the base only. Phase adds weak peaks. Level uses the [envelope rule](envelope.md). Joint tests two rising bands. Combined requires both level and joint. Each variant rematches all starts. Counts of matched additions can differ from net TP gains.
