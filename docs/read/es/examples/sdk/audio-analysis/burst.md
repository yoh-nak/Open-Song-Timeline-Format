# Short bursts / 短い過渡音 / Transitorios breves / 短暂瞬态

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/burst.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/burst.md) [![Español](../../../../../images/nav/lang-es.svg)](burst.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/burst.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/burst.md)


[Audio analysis](README.md) · [Spectral windows / 解析窓 / Ventanas / 频谱窗](emergence.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
source frame offset / 元音声の相対フレーム / desplazamiento / 相对帧
 -740          -370              0             +370          +740
   | before A    |<------- gap 740 frames ------>| after C     |
                       [ B = 89 samples ] →
       contrast = 20 log10(B / max(A,C))     rise = 20 log10(B / A)
```

### 日本語

ピアノの弱い発音を調べるため、前回の解析窓の間で波形の一次差分の実効値が最大になる約2 msを探す。前後の両方より6 dB以上強い場合と、直前だけより6 dB以上強い場合を比べる。前者では追加候補98件のうち1件が残り、注釈上は音符の途中だった。後者をスペクトル変化のピークで測ると、50 ms以内の一致が6録音で1件増え、余分な検出が3件増えた。別の7録音では増減なし。同音再発音の検出は改善せず、既定の処理を維持した。

### English

Search the gap between the previous spectral windows for the strongest roughly 2 ms of first differences. A 6 dB excess over both sides retained just one of 98 phase additions, inside an annotated note. Relative to the preceding side alone at the flux peak, six takes gained one match within 50 ms and three extras. Seven other takes were unchanged. Repeated notes did not improve. The default detector stays unchanged.

### Español

Se buscan los 2 ms con mayor valor eficaz de las primeras diferencias entre las ventanas espectrales. Superar ambos lados por 6 dB conservó solo uno de 98 candidatos de fase, dentro de una nota anotada. Al comparar solo con el lado anterior en el pico de flujo espectral, seis tomas ganaron un acierto a 50 ms y tres detecciones adicionales. Las otras siete no cambiaron. Las repeticiones no mejoraron. El detector predeterminado se mantiene.

### 简体中文

在两个频谱窗之间寻找一阶差分有效值最大的约 2 ms。要求比前后两侧均高 6 dB 时，98 个相位新增候选仅保留一个，位于标注音符内。在频谱通量峰处只与前侧比较，六段录音在 50 ms 内多匹配一次，同时多出三次误检。另七段没有变化。同音再发音未改善，默认检测保持不变。

### Replay / 再現 / Reproducción / 复现

Use the [same 13 local piano pairs and intervals](growth.md). Set OSTF_GROWTH_MUSICNET to the directory to include the recording test. Use new output names.

```sh
python onset_burst.py MUSICNET_DIR six.json --baseline
python onset_burst.py MUSICNET_DIR seven.json
python -m unittest -v test_onset_burst
```

[onset_burst.py](../../../../../../examples/sdk/audio-analysis/onset_burst.py) · onset-burst/1 · offline Python example only.

`burst(samples, frame, *, start=0) -> dict` takes normalized mono 44100 Hz PCM and integer absolute source coordinates. Invalid coordinates, incomplete context or nonfinite samples in context raise ValueError. frames, gap and strongest are half-open source ranges. A, B and C are within-block first-difference RMS values. Slide 88 consecutive differences by one sample. Use a 1e-6 floor for ratios. strongest is null at or below this floor. contrastDb and riseDb use the equations above. passes and rises respectively require ≥6 dB. Confidence is null. No padding or retiming.

50 ms · TP / FP / FN · repeated starts matched

| takes | guarded | atFrame or eitherBurst | atPeak | riseFrame | risePeak |
|---|---|---|---|---|---|
| 6 | 220/103/148 · 15/21 | 220/104/148 · 15/21 | 220/103/148 · 15/21 | 220/104/148 · 15/21 | 221/106/147 · 15/21 |
| 7 | 468/44/223 · 7/10 | 468/44/223 · 7/10 | 468/44/223 · 7/10 | 468/44/223 · 7/10 | 468/44/223 · 7/10 |

atFrame and atPeak test contrast at the proposed frame and flux peak (+882 frames here). eitherBurst accepts either. riseFrame and risePeak test rise at those centers. The latter two were exploratory after reviewing contrast. All variants keep base events and score additions at the original proposed frames. At 20 ms risePeak gained zero matches and four extras across the two groups. Controls measure base events at proposed frames. Just 1/688 matched controls passed contrast, versus 17/688 for rise. Labels enter only scoring and diagnostics. These reused passages do not establish general performance. No SDK exports or project edits.
