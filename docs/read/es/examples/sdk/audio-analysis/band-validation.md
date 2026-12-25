# Fixed octave vote / 倍音判定の別区間検証 / Voto fijo de octava / 固定八度判定

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/band-validation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/band-validation.md) [![Español](../../../../../images/nav/lang-es.svg)](band-validation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/band-validation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/band-validation.md)


[Audio analysis](README.md) · [Double period / 2倍周期 / Periodo doble / 双倍周期](double-period.md) · [Harmonic bands](octave-bands.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono       centers  conflicts  recoverable  atRisk  matches  high matches
2203/2204 36–60 s      120         19            0      16       87      15 / 27
2203/2204 72–96 s      117         20            0      17       92      16 / 29
2191/2659  0–96 s      850         96            0      55      249      65 / 210
total                 1087        135            0      88      428      96 / 266

2659 [760798,762846)   MIDI 62 ≈ 293.66 Hz
700 Hz search   ─┐
                 ├── 589.61 Hz (+1206.71 cents) ── no conflict
1400 Hz search  ─┘
```

### 日本語

前回の643件と重ならない12秒区間24本を使用。フルートの36～60秒は以前の音高調査にも使用し、録音自体は未知ではない。上限700 Hzと1,400 Hzで約1オクターブ違う場合だけ、21窓の先頭と末尾の各7窓中4窓以上で奇数次のパワーが偶数次を超えれば低い候補を選ぶ。判定条件は固定した。

注釈から±25セント以内を一致、高音を注釈が700 Hz超とした。低い候補なら一致を失う88件を含め、切り替えは0件。低い候補で回復可能な例も0件で、修正効果は評価できない。1オクターブ低い30件と高い1件が残った。図の高い例は両候補が同じため判定を通らない。

### English

The 24 twelve-second blocks exclude the previous 643 centers. Recordings were known, including earlier pitch checks on flute at 36–60 s. Only about one octave of disagreement between the 700 and 1400 Hz searches permits switching down. The fixed rule requires odd power above even in at least four of seven windows at each end of 21.

Matches are within 25 cents of nominal labels. High means above 700 Hz. No switches occurred, preserving 88 matches at risk. No conflict was recoverable by switching, so correction efficacy is unknown. Thirty octave-low and one octave-high error remained. Identical candidates bypass the vote in the illustrated high error.

### Español

Los 24 bloques de 12 s excluyen los 643 centros anteriores. Las grabaciones ya se conocían, incluida la flauta de 36 a 60 s en pruebas de altura. Solo se considera bajar si las búsquedas de 700 y 1400 Hz difieren aproximadamente una octava. La potencia impar debe superar la par en cuatro o más de las siete ventanas de cada extremo de las 21.

Se admiten ±25 cents respecto a la etiqueta. Agudos por encima de 700 Hz. Sin cambios, se conservaron 88 aciertos en riesgo. Ningún conflicto permitía recuperar un acierto, por lo que la eficacia correctiva sigue sin medirse. Quedaron 30 errores una octava abajo y uno arriba. En el ejemplo ambos candidatos coinciden y se omite la votación.

### 简体中文

24段各12秒，与之前643个中心区间无重叠。录音已知，长笛36至60秒曾用于音高检查。仅在700与1400 Hz搜索结果相差约一个八度时考虑低候选。固定规则要求21窗的首尾各7窗中至少4窗的奇次功率大于偶次功率。

标注音高±25音分内算命中，超过700 Hz算高音。未发生切换，保留了88个有风险的命中。没有可通过切换恢复的命中，纠错效果仍未知。仍有30例低八度和1例高八度错误。图中两候选相同，未触发表决。

### Python 3.12.14 · Windows x64 · examples/sdk/audio-analysis

```powershell
python onset_octave_bands.py MUSICNET_DIR original.json
python onset_band_validation.py MUSICNET_DIR validation.json
$env:OSTF_OCTAVE_BANDS="original.json"
$env:OSTF_BAND_VALIDATION="validation.json"
python -m unittest test_onset_band_validation
```

`onset-band-validation/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `processed`, `unprocessed` · `weakerSideVotes` = min(first seven votes, last seven votes) · `confidence=null` · overlapping blocks → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
