# Host vibrato · OSTF pitchCurves

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/host-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/host-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](host-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/host-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/host-vibrato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/host_vibrato.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_host_vibrato.py) · [overlay_vibrato](bend-vibrato.md) · [Engine](rest-pitch.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · offline-mix/2 · 48 kHz mono s16le · MIDI 64 · compact-wide ɛ

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_host_vibrato.py build/vibrato-demo
```

```text
vibrato_curve(score, clip, note, curve_id, *, rate_hz, depth_cents,
              delay_ms=100, rise_ms=100, release_ms=100) -> dict
2–9 Hz · 0–100 cents peak · delay 0–30000 ms · rise/release 20–2000 ms · ≤32 s
0 ms     100      200                500                     1000    1100
| delay  | rise   | 5 Hz, ±40 cents   |                       | fade  |
| 60 BPM                              | 75 BPM                        |
```

| Target Hz / cents | Points | PCM Hz / cents | Max plateau error (cent) |
|---|---:|---|---:|
| 5 / 40 | 140 | 4.998 / 39.02 | 3.36 or less |
| 6.25 / 25 | 102 | 6.257 / 23.97 | 2.46 or less |

## en

The host can append the returned linear curve to the chosen performance. Use a fresh ID. Time follows the audio clock at about 8 ms intervals with explicit tempo knots. The saved clip ticks and cents preserve the sampled curve, not the original controls. Regenerate after tempo edits to retain Hz. Existing target curves, invalid controls, insufficient duration or coarse clocks raise ValueError. In a new directory compare straight.wav and vibrato.wav (5 Hz, 1.11 s, matched RMS). Pitch estimates use 25 ms windows every 10 ms. Rate uses rising crossings and depth uses half the peak-to-peak range during sustain. Partial edit and undo matched full renders and independent Node reconstruction. No listening, commercial DAW or realtime tests.

## ja

ホストは未使用のIDを指定し、返された直線補間カーブを対象の歌唱データに追加できます。実時間で約8 msごとに点を取り、テンポ変更位置も含めます。保存されるのはクリップ内のtickとセント値です。元の設定値は保存されないため、テンポ編集後も同じHzを保つには再生成します。既存カーブとの競合、設定範囲外、音長や時刻分解能の不足はValueErrorになります。新規出力先で生成するstraight.wavとvibrato.wavは5 Hzの比較用で、1.11秒間の実効値を揃えています。25 msの窓を10 msずつ進めて音程を推定し、安定区間の上向きゼロ交差から速さ、最大値と最小値の差の半分から深さを算出しました。部分編集と取り消しは全体合成および独立したNode.jsでの復元と一致しました。試聴、商用DAW、リアルタイム処理は未検証です。

## es

Use un ID nuevo y añada la curva lineal a la interpretación elegida. Se toman puntos cada 8 ms aproximadamente y en los cambios de tempo. Se guardan ticks del clip y cents. Para conservar los Hz tras editar el tempo, regenere la curva con los controles originales. Conflictos, controles inválidos, duración o resolución insuficientes producen ValueError. En una carpeta nueva compare straight.wav y vibrato.wav (5 Hz, 1,11 s, RMS igualado). Ventanas de 25 ms cada 10 ms, cruces ascendentes y mitad del recorrido durante el sostenido. La edición parcial y su reversión coinciden con la síntesis completa y la reconstrucción en Node. Sin pruebas auditivas, de DAW comercial ni de tiempo real.

## zh

使用新 ID，将返回的线性曲线添加到指定演唱数据中。按实际时间约每 8 ms 采样并加入变速点。保存的是片段 tick 和音分值，修改速度后须用原参数重新生成以保持频率。已有目标曲线、参数无效、时长或时间分辨率不足会引发 ValueError。在新目录比较 straight.wav 和 vibrato.wav（5 Hz，1.11 秒，RMS 匹配）。每 10 ms 取 25 ms 窗口，以稳定段上升过零点估计频率，以峰峰值的一半估计深度。部分编辑和撤销均与完整合成及独立 Node 重建一致。未做听评、商用 DAW 或实时测试。
