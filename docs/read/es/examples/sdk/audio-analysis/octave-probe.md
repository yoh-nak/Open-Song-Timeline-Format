# Octave probe / オクターブ候補の検証 / Prueba de octavas / 八度候选验证

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/octave-probe.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/octave-probe.md) [![Español](../../../../../images/nav/lang-es.svg)](octave-probe.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/octave-probe.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/octave-probe.md)


[Audio analysis](README.md) · [Context / 前後の窓 / Contexto / 相邻窗口](octave-context.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Explicit candidate probe · 216 centers per target
                              original guard      symmetric guard
                              pass wrong defer    pass wrong defer
steady upper                   144    0    72      144    0    72
steady lower                   176    0    40      176    0    40
brief upper                      0  176    40        0    0   216
brief lower                      0    0   216        0    0   216
enter / leave · each target      0    0   216        0    0   216
```

### 日本語

通常の推定で確認フラグが付いたのは高い側で0件、低い側で17件。通常の音高誤差が25セント以内だったのはそれぞれ144件と96件だった。表は別途、主ピークと半分の周波数を明示的に候補とした検証。中央だけ高い音を低く選んだ176件を保留にできたが、音高変化時は全件保留となった。音高一定でも294 Hzの72件はすべて保留。干渉成分は4,704 Hzで、既存の5 kHz境界の影響は未確定。実録音は未検証で、自動補正には使用しない。

### English

Native review triggered for zero upper and 17 lower centers. Native pitch was within 25 cents for 144 upper and 96 lower centers. The table separately tests a measured peak and its suboctave. All 176 false lower choices on brief upper notes became deferrals. All transitions were deferred, as were all 72 steady 294 Hz cases. Their 4704 Hz interference falls below the 5 kHz boundary. Causality and real recordings remain untested.

### Español

La revisión habitual se activó en cero centros superiores y 17 inferiores. Hubo 144 y 96 aciertos dentro de 25 cents, respectivamente. La tabla prueba por separado el pico medido y su suboctava. Se aplazaron las 176 elecciones inferiores erróneas en notas altas breves. Quedaron sin decidir todas las transiciones y los 72 casos estables de 294 Hz. La interferencia de 4704 Hz está bajo el límite de 5 kHz. No se verificaron la causa ni grabaciones reales.

### 简体中文

常规复核标记在高音组为0例，低音组为17例。常规估计误差在25音分以内的分别为144例和96例。表中单独测试实测主峰及其一半频率。短高音被误选为低音的176例均改为暂缓判断。所有音高变化条件及294 Hz恒定音高的72例均暂缓。干扰分量4704 Hz低于5 kHz边界，因果关系和实际录音尚未验证。

### Reproduction · Windows x64 · Python 3.12.14

PowerShell, new output path, no downloads.

```powershell
python onset_octave_probe.py probe.json
$env:OSTF_OCTAVE_PROBE = "probe.json"
python -m unittest -v test_onset_octave_probe
```

[onset_octave_probe.py](../../../../../../examples/sdk/audio-analysis/onset_octave_probe.py) · onset-octave-probe/1 · Offline reference only. No SDK export, automatic pitch change, DAW, device or LLM execution.

`study() -> dict` uses 432 synthetic centers. Source frames [0,2048), [2048,4096), [4096,6144) in mono at 44100 Hz. The lower grid is 147, 196 or 293 Hz, the upper twice that frequency. The upper component has amplitude 0.6. The lower is absent for upper truth and 0.02 for lower truth (0.18 in lower neighbors). Gain 0.5. Upper interference stays fixed at harmonic 32 of the lower grid with a neighbor one or two bins higher, amplitude ratio 1/4 and relative phase 0°, 90°, 180° or 270°. Three [noise shapes](noise-shapes.md) at −20 dB with seeds 37, 59 and 113. Each center is reused with four neighboring contours. Score against the central target only.

`probe(samples) -> dict | None` measures the dominant peak by three-bin Hann interpolation and pairs it with half its frequency. Invalid input length or nonfinite samples raise ValueError. Silence, edge peaks and candidates outside the supported range yield null. The diagnostic uses these explicit candidates independently of the native review trigger.

`symmetric(choice, local) -> str | None` retains the two-sided vote only if the lower-to-upper magnitude ratio at the center is at least −40 dB for a lower vote or below −40 dB for an upper vote. Missing support or evidence yields null. The previous guard tested upper votes only. The tolerance for a vote is 50 cents, scoring is within 25 cents. Missing votes are deferrals. Confidence is null. Future context is required.
