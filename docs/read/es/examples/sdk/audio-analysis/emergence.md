# Emerging peaks / 新しいピーク / Picos emergentes / 新出现的峰

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/emergence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/emergence.md) [![Español](../../../../../images/nav/lang-es.svg)](emergence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/emergence.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/emergence.md)


[Audio analysis](README.md) · [Partial growth / 倍音の変化 / Parciales / 分音](growth.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
            -30 ms    -20 ms     onset     +20 ms    +30 ms
bin k+1        ·         ·         |          ·         ·
bin k          ·         ·         |          ▲         ▲
bin k-1        ·         ·         |          ·         ·
             max of six                     min of two
                  A                            B
                     20 log10(B/A) ≥ 12 dB
```

### 日本語

ピアノの発音で新しい周波数成分が現れたかを調べる。図の右側の両方で同じ位置に山があり、左側の隣接帯域を含めた最大振幅から12 dB以上強まった場合を数える。近くの帯域からの小さな移動を抑えるための条件で、別の音符の証明にはならない。位相による追加候補98件のうち注釈と一致した18件も含め、通過は0件。通常検出の一致688件中350件と未一致147件中55件で通過した。弱い発音の追加には採用しない。

### English

Look for a peak at the same bin in both right-hand windows, at least 12 dB above the strongest of the six left-hand cells. This limits small shifts between bins. A peak does not identify a note. None of 98 phase additions passed, including 18 annotation matches. Among base detections 350/688 matches and 55/147 unmatched events passed. Keep weak-onset selection unchanged.

### Español

Se busca un máximo en la misma posición en ambas ventanas de la derecha, al menos 12 dB por encima del máximo de las seis celdas de la izquierda. Esto limita pequeños desplazamientos. Un pico no identifica una nota. Ninguno de los 98 candidatos de fase pasó, incluidos 18 aciertos. En la detección base pasaron 350/688 aciertos y 55/147 eventos sin coincidencia. No cambia la selección de ataques débiles.

### 简体中文

要求右侧两窗在同一频点出现峰值，且比左侧六格的最大幅度至少高 12 dB，以减少小幅频移的影响。峰值不能证明出现了新音符。98 个相位新增候选均未通过，其中 18 个与标注匹配。基础检测中，匹配者通过 350/688，未匹配者通过 55/147。弱起音筛选保持不变。

### Replay / 再現 / Reproducción / 复现

Use the local [13 piano pairs and passages](growth.md). Outputs must be new. Set OSTF_GROWTH_MUSICNET to the input directory for both recording tests.

```sh
python onset_emergence.py MUSICNET_DIR six.json --baseline
python onset_emergence.py MUSICNET_DIR seven.json
python -m unittest -v test_onset_emergence test_onset_growth
```

[onset_emergence.py](../../../../../../examples/sdk/audio-analysis/onset_emergence.py) · onset-emergence/1 · offline Python example only.
`emergence(samples, frame, *, start=0) -> dict` accepts normalized 44.1 kHz mono PCM with absolute integer source coordinates. Invalid coordinates, incomplete windows and nonfinite window samples raise ValueError. Four half-open 1024-frame Hann windows use the centers above. Positive bins exclude DC and Nyquist. Amplitude is 4|FFT|/1024. B must reach both 1e-5 and −30 dB relative to the strongest post-window bin. A has a 1e-6 floor. Output includes window ranges, accepted peaks with bin, Hz, amplitudes and gain, and maxStableGainDb before the 12 dB cut (null if no eligible peak). Confidence is null.

50 ms · passing / total · annotations used only after detection

| takes | base matched | base unmatched | phase added matched | phase added unmatched |
|---|---|---|---|---|
| 6 | 121/220 | 32/103 | 0/11 | 0/64 |
| 7 | 229/468 | 23/44 | 0/7 | 0/16 |

Count nonempty peaks in controls grouped by matched50. For additions group audit50 by category and count emerging. The phase pairing can differ from the base pairing. The emerging method preserves all base events. At 50 ms it gives TP/FP/FN 220/103/148 and 468/44/223. Either unions emerging and joint, matching the previous two-band rule (0 and 1 extra events). No SDK exports or edits. These same recordings were used in earlier comparisons.
