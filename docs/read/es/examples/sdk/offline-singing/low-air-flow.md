# OSTF 6.0.0 · offline-singing/0.2 · --low-air-flow

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/low-air-flow.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/low-air-flow.md) [![Español](../../../../../images/nav/lang-es.svg)](low-air-flow.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/low-air-flow.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/low-air-flow.md)

[Español](#es)


[子音と語尾の保護 / Vowel-only preview / Solo vocales / 仅处理元音](vowel-preview.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Sweep](../../../../../../examples/sdk/offline-singing/check_low_vowels.py) · [Example](../../../../../../examples/sdk/offline-singing/check_low_air_flow.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Vowel edits](vowel-context.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_low_air_flow.py low-demo
python examples/sdk/offline-singing/check_low_vowels.py low-demo
~~~

~~~text
pi.ostf · JA + ES · 48 kHz · Toca «Pira», Ana
lower.wav / duet.wav · RMS
0    --air-handoff     4.36   4.86    + --low-air-flow   9.22 s
├── /ka/ ── /pi/ ───────┤     ├──── /ka/ ── /pi/ ─────────┤
    2.700   2.850                   7.560   7.710

*-low.json · /pa pi pu pe po/ × MIDI 48 52 55 59 62 64
                   |RMS₁ − RMS₂| (dB)
                   ↓    ↑    =
compact-wide      19    6    5
compact           20    5    5
extended          19    6    5

levels.json · RMS dBFS · N = round(48000 / nominal Hz)
lower         N    first N frames       next N frames      Δ third N (dB)
B3 /ka/     194   -23.29 → -23.04     -21.37 → -21.01         -0.013
G3 /pi/     245   -23.76 → -23.42     -13.76 → -13.68         -0.004
~~~

<a id="ja"></a>
## 日本語

2つ目のコマンドは /p/ の開始状態を固定し、母音と音高を変えてフレーズ末尾まで合成します。最初の2周期の音量差は58件で縮小、17件で拡大（最大0.224 dB）、E4 の15件は同一でした。40〜100 ms の変化は0.003 dB未満。冒頭が持続部を上回った10件はすべて補正前からです。

新しい出力先を指定します。下声と二声の各 WAV は同じスコアの補正前、補正後の順です。任意の実験機能で、300 Hz 未満の息から声に移る前半だけ、声道に入る信号を補います。--air-handoff が必要です。上表は指定音高の周期を使った測定です。両母音とも全体の音量変化は 0.05 dB 未満でした。

声道の状態が変わるので別のエンジン ID を使います。/pa/ → /pi/ の部分合成と全体合成で両声部の PCM、再開状態、ミックスが一致しました。主旋律は機能の有無で同一です。聴感は未評価です。

<a id="en"></a>
## English

The second command holds the /p/ restart state fixed and varies pitch and vowel through phrase end. The first two cycles moved closer in level in 58 cases and farther apart in 17 (up to 0.224 dB). All 15 E4 controls matched. RMS at 40–100 ms changed by less than 0.003 dB. All ten attacks above that level already exceeded it before processing.

Use a new directory. Both WAVs compare the same score with the option off then on. This experiment requires --air-handoff and supports the first part of the air-to-voice transition below 300 Hz before vocal tract filtering. Windows follow nominal pitch. Each whole vowel changed by less than 0.05 dB.

A separate engine ID accounts for changed filter state. Partial /pa/ → /pi/ edits matched fresh PCM, checkpoints and mix. The lead was identical across settings. No listening ratings yet.

<a id="es"></a>
## Español

El segundo comando conserva el estado inicial de /p/ y cambia tono y vocal hasta el fin de frase. La diferencia entre los dos primeros ciclos bajó en 58 casos y subió en 17 (máximo 0,224 dB). Los 15 controles E4 coincidieron. El nivel a 40–100 ms cambió menos de 0,003 dB. Los diez ataques por encima de ese nivel ya lo superaban antes.

Use una carpeta nueva. Ambos WAV comparan la misma canción con la opción desactivada y luego activada. Esta prueba requiere --air-handoff y refuerza el inicio de la transición del aire a la voz por debajo de 300 Hz antes del filtro vocal. Las ventanas siguen el tono nominal. Cada vocal completa cambió menos de 0,05 dB.

El estado del filtro cambia y se usa otro ID de motor. La edición parcial /pa/ → /pi/ reprodujo el PCM, los estados y la mezcla del cálculo completo. La melodía fue idéntica en ambas versiones. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

第二条命令固定 /p/ 起点状态，改变音高和元音并合成到乐句末尾。前两个周期的电平差在 58 例中减小，17 例中增大（最多 0.224 dB），15 个 E4 对照完全相同。40–100 ms 的变化小于 0.003 dB。起音超过该电平的 10 例在处理前也都超过。

请指定新目录。两个 WAV 均使用同一份歌曲文件，先关闭再开启实验选项。此选项需要 --air-handoff，在声道滤波之前增强低于 300 Hz 时从气声转为有声的前半段。测量窗口按标称音高计算。两个元音各自的整体电平均变化不到 0.05 dB。

滤波器状态改变，因此使用独立的引擎 ID。将 /pa/ 改为 /pi/ 后，局部合成的 PCM、恢复状态和混音与完整合成一致。开关前后主旋律完全相同。尚未进行听感评价。
