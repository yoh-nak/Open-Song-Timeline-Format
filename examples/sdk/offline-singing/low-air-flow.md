# OSTF 6.0.0 · offline-singing/0.2 · --low-air-flow

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_low_air_flow.py) · [Renderer](continuous.py) · [Vowel edits](vowel-context.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_low_air_flow.py low-demo
~~~

~~~text
pi.ostf · JA + ES · 48 kHz · Toca «Pira», Ana
lower.wav / duet.wav · RMS
0    --air-handoff     4.36   4.86    + --low-air-flow   9.22 s
├── /ka/ ── /pi/ ───────┤     ├──── /ka/ ── /pi/ ─────────┤
    2.700   2.850                   7.560   7.710

levels.json · RMS dBFS · N = round(48000 / nominal Hz)
lower         N    first N frames       next N frames      Δ third N (dB)
B3 /ka/     194   -23.29 → -23.04     -21.37 → -21.01         -0.013
G3 /pi/     245   -23.76 → -23.42     -13.76 → -13.68         -0.004
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。下声と二声の各 WAV は同じスコアの補正前、補正後の順です。任意の実験機能で、300 Hz 未満の息から声に移る前半だけ、声道に入る信号を補います。--air-handoff が必要です。上表は指定音高の周期を使った測定です。両母音とも全体の音量変化は 0.05 dB 未満でした。

声道の状態が変わるので別のエンジン ID を使います。/pa/ → /pi/ の部分合成と全体合成で両声部の PCM、再開状態、ミックスが一致しました。主旋律は機能の有無で同一です。聴感は未評価です。

<a id="en"></a>
## English

Use a new directory. Both WAVs compare the same score with the option off then on. This experiment requires --air-handoff and supports the first part of the air-to-voice transition below 300 Hz before vocal tract filtering. Windows follow nominal pitch. Each whole vowel changed by less than 0.05 dB.

A separate engine ID accounts for changed filter state. Partial /pa/ → /pi/ edits matched fresh PCM, checkpoints and mix. The lead was identical across settings. No listening ratings yet.

<a id="es"></a>
## Español

Use una carpeta nueva. Ambos WAV comparan la misma canción con la opción desactivada y luego activada. Esta prueba requiere --air-handoff y refuerza el inicio de la transición del aire a la voz por debajo de 300 Hz antes del filtro vocal. Las ventanas siguen el tono nominal. Cada vocal completa cambió menos de 0,05 dB.

El estado del filtro cambia y se usa otro ID de motor. La edición parcial /pa/ → /pi/ reprodujo el PCM, los estados y la mezcla del cálculo completo. La melodía fue idéntica en ambas versiones. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

请指定新目录。两个 WAV 均使用同一份歌曲文件，先关闭再开启实验选项。此选项需要 --air-handoff，在声道滤波之前增强低于 300 Hz 时从气声转为有声的前半段。测量窗口按标称音高计算。两个元音各自的整体电平均变化不到 0.05 dB。

滤波器状态改变，因此使用独立的引擎 ID。将 /pa/ 改为 /pi/ 后，局部合成的 PCM、恢复状态和混音与完整合成一致。开关前后主旋律完全相同。尚未进行听感评价。
