# Offline singing 0.2 · C5 ↔ G5 · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/carry-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/carry-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](carry-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/carry-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/carry-balance.md)

[Español](#es)


[低い長母音 / Low sustained vowels / Vocales graves sostenidas / 低音延音](low-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host test](../../../../../../examples/sdk/offline-singing/check_carry_balance.py) · [Sweep](../../../../../../examples/sdk/offline-singing/check_carry_sweep.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Blind vowels](blind-vowels.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_carry_balance.py balance-demo
python examples/sdk/offline-singing/check_carry_resonance.py high-demo
python examples/sdk/offline-singing/check_carry_sweep.py high-demo
```

```text
wind-g5.ostf     ひゅ      う      ひゅ       う
MIDI             72   →   79      79   →    72
48 kHz           27696…30000      39696…42000
A                --carry-vowel (pairs) + --carry-resonance + --carry-detail
B                A + --carry-balance
```

| RMS range · dB | A | B |
|---|---:|---:|
| ɯ · extended · C5 → G5 | 3.49 | 1.48 |
| ɯ · compact-wide · C5 → G5 | 3.45 | 1.50 |
| Wind · C5 → G5 | 3.24 | 1.20 |
| Wind · G5 → C5 | 3.63 | 2.19 |

<a id="ja"></a>
## 日本語

lead-ab.wav は「風の歌」の主旋律、duet-ab.wav は二声です。全長の実効値をそろえ、A、B の順で再生します。B は高音の長音で、移行の両端を結ぶ音量の傾きから1 dBを超えて外れると、移行中だけ最大±2 dB補います。表は音符境界の60 ms前から18 ms後まで6 msごとに始まる12 ms窓の実効値の変動幅です。

6母音、2音高、2設定で、移行区間外のPCMと再開状態は同一でした。曲の下声を再利用し、編集後の差分ミックスも全合成に一致しました。別の直接試験51件では37件縮小、12件同値、compact の G4 と G5 の往復で2件微増（最大0.0034 dB未満）。自然さや聞き分け、リアルタイム動作は未評価です。

<a id="en"></a>
## English

lead-ab.wav plays the lead of Wind Song and duet-ab.wav plays both voices. Each plays A then B with full-take RMS matched. B corrects departures exceeding 1 dB from the trend between the ends of a marked high glide. Gain is limited to ±2 dB within the glide. The table uses 12 ms RMS windows starting every 6 ms from −60 to +18 ms around the boundary.

Across six vowels, two pitches and two profiles, PCM outside the glides and checkpoint states stayed identical. The backing was reused and the partial mix matched a full render. Of 51 separate direct probes, 37 ranges fell, 12 stayed equal and two rose by less than 0.0034 dB on compact between G4 and G5. Listening, identification and real time remain untested.

<a id="es"></a>
## Español

lead-ab.wav contiene la melodía de Canción del viento y duet-ab.wav las dos voces. Cada archivo presenta A y B con RMS igualado sobre la toma completa. B corrige desviaciones superiores a 1 dB de la tendencia entre los extremos de la transición aguda marcada, con un límite de ±2 dB dentro de ella. La tabla utiliza ventanas RMS de 12 ms iniciadas cada 6 ms desde −60 hasta +18 ms respecto al cambio de nota.

Con seis vocales, dos alturas y dos perfiles, el PCM exterior y los estados de reanudación se mantuvieron idénticos. Se reutilizó la segunda voz y la mezcla parcial coincidió con la completa. En 51 pruebas directas, la variación bajó en 37, se mantuvo en 12 y aumentó menos de 0,0034 dB en dos casos de compact entre G4 y G5. Faltan pruebas de escucha, identificación y tiempo real.

<a id="zh"></a>
## 简体中文

lead-ab.wav 是《风之歌》的主旋律，duet-ab.wav 是二重唱。各文件按全长匹配均方根电平，先播放 A 再播放 B。B 仅在标记的高音过渡段内，当电平偏离两端连线超过 1 dB 时进行最多 ±2 dB 的补偿。表中使用 12 毫秒均方根窗口，从音符交界前 60 毫秒至交界后 18 毫秒每 6 毫秒取一次。

在六个元音、两个音高、两种配置中，过渡段外的 PCM 和恢复状态均保持一致。低声部得到复用，局部混音与完整合成一致。另测 51 例，37 例波动减小，12 例不变，compact 在 G4 和 G5 之间上下行的两例增幅均小于 0.0034 dB。尚未评估自然度、辨识度和实时运行。
