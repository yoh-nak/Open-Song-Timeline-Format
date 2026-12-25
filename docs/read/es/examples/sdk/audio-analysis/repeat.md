# Repeat diagnostics · onset-repeat/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/repeat.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/repeat.md) [![Español](../../../../../images/nav/lang-es.svg)](repeat.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/repeat.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/repeat.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Phase / 位相 / Fase / 相位](phase.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

同じ音高の弾き直しを見逃した3件は、注釈の前後50 msにあった山がすべてしきい値以下だった。音量がいったん下がり、再び上がる位置を使って時刻を調整し、弱い候補の追加も別に試した。元の3件は戻らなかった。別区間では時刻調整で20 ms以内の同音再発音が1件増えたが、50 ms以内の件数は変わらなかった。既定の編集候補には反映しない。

<a id="en"></a>
## English

For all three missed repeats, every local peak within 50 ms fell below the threshold. We tested moving markers to a level dip before a rise, then admitting weaker peaks separately. Neither recovered the three original misses. Other passages gained one repeat match at 20 ms and none at 50 ms. Guide generation is unchanged.

<a id="es"></a>
## Español

En las tres repeticiones omitidas, todos los picos a 50 ms quedaron por debajo del umbral. Se probó mover los marcadores al mínimo anterior a una subida y después admitir picos débiles. No se recuperaron las tres omisiones. En otros pasajes se ganó una repetición a 20 ms y ninguna a 50 ms. No se modifican las guías.

<a id="zh"></a>
## 简体中文

漏检的三处同音再发音在标注前后 50 ms 内的局部峰值都未超过阈值。先将标记移到音量回升前的低点，再单独尝试加入较弱的峰。原有三处均未找回。其他片段在 20 ms 内增加了一次同音匹配，50 ms 内没有增加。编辑建议保持不变。

## Windows x64 · Python 3.12 · 44100 Hz

| Calibration take | Missed source frame | Highest local flux / threshold within ±50 ms | Nearest kept frame minus label |
|---|---:|---:|---:|
| 2202 | 2233310 | 0.850 | −6189 |
| 2232 | 2267614 | 0.783 | +2284 |
| 2232 | 2335198 | 0.657 | −20318 |

```text
2232 · source frames relative to 2267614
        −1685    −362     0               +2205 | +2284    +2506
          ×        ×      annotation      limit   kept     retimed
```

| Evaluation | All TP / FP / FN ±20 ms | Repeats ±20 ms | All TP / FP / FN ±50 ms | Repeats ±50 ms |
|---|---:|---:|---:|---:|
| Guarded | 122 / 142 / 172 | 7/12 | 218 / 46 / 76 | 9/12 |
| Retimed | 120 / 144 / 174 | 8/12 | 224 / 40 / 70 | 9/12 |
| Expanded | 121 / 146 / 173 | 8/12 | 225 / 42 / 69 | 9/12 |

## Replay

Follow [MusicNet provenance and file instructions](onsets.md). Use the four [harmonics pairs](../../../../../../examples/sdk/audio-analysis/harmonics.json) and 2203 and 2411 from [transients.json](../../../../../../examples/sdk/audio-analysis/transients.json). For the additional persistence and harmonics regression suites also supply all original manifest pairs. No new recordings are distributed.

```sh
python onset_repeat.py /path/to/pairs trace.json --calibration
python onset_repeat.py /path/to/pairs comparison.json
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_repeat
```

[onset_repeat.py](../../../../../../examples/sdk/audio-analysis/onset_repeat.py) writes new JSON files. Invalid asset bindings or incomplete PCM context raise ValueError. [Recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_repeat.py) skip without OSTF_MUSICNET.

* Calibration replays [harmonic continuity](harmonics.md) on 48–60 s. At ±50 ms the three methods matched 232, 226 and 229 starts respectively, including the same six repeats. Evaluation used annotation-selected disjoint passages, 12–24 s for 2203 and 2247, 36–48 s for 2411 and 2232. The inner 11.8 s are scored. These are not independent performers. The new ±20 ms repeat match was 2411 at source frame 2015198.
* decide(samples, start) takes 12 s of mono PCM and its absolute start frame. Each scored local peak records the original selection decision and blocking peak, last decision stage, level evidence, proposed frame and inclusion flag. Peak placement is independent of annotations. No confidence is inferred.
* dip(samples, peak, start) uses 16 consecutive 220-frame RMS cells beginning 12 cells before the absolute spectral peak. The minimum of cells 4–10 (zero based) must be ≤65% of the maximum in cells 0–3. The latter must be positive. The maximum of cells 11–15 must reach both 0.01 FS and 2.5 times the minimum. Retiming uses the start of that minimum cell and reapplies scoring bounds. Expanded also tries below-threshold peaks at ≥75% of threshold with a qualifying dip and ≥90 ms separation from retained positions.
* trace50 reports the signed distance to the nearest retained marker before retiming, plus local peak IDs in the ±2205 frame interval. Unmatched annotations with a retained marker in tolerance indicate competition. Otherwise the strongest nearby peak determines the reported exclusion stage, or no-local-peak if absent. These observations do not establish the acoustic cause. Each variant re-matches all labels before comparing repeated-start identities per recording.
