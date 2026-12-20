# Offline singing 0.2 · h ç ɸ · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/jet-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/jet-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](jet-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/jet-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/jet-balance.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host and probes](../../../../../../examples/sdk/offline-singing/check_jet_balance.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Repeated words](phrase-air.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_jet_balance.py balance-demo
```

```text
flowers.ostf     はな はな      ひら ひら       ふわ ふわ
                 h a           ç i            ɸ ɯ
A                --phrase-air
B                --phrase-air --jet-balance
```

| Voice | IPA | 12 positions · A (dB) | B (dB) | Repeat · A (dB) | B (dB) |
|---|---|---:|---:|---:|---:|
| extended | h | 1.93 | 0.62 | 1.86 | 0.39 |
| extended | ç | 1.27 | 0.41 | 0.43 | 0.23 |
| extended | ɸ | 0.82 | 0.23 | 0.86 | −0.29 |
| compact-wide | h | 3.09 | 0.84 | 0.01 | 0.93 |
| compact-wide | ç | 1.51 | 0.63 | 0.18 | −0.43 |
| compact-wide | ɸ | 0.63 | 0.26 | 0.03 | −0.50 |

<a id="ja"></a>
## 日本語

duet-ab.wav は二声、extended-ab.wav と compact-wide-ab.wav は各声部です。全長の実効値をそろえ、A、B の順に再生します。B は歌い出しの子音でフレーズの強弱を加える前に息の強さを測り、最大±2 dB補正します。30 ms以下の子音や直前の母音の響きが残る場合は補正しません。

表は60 msの子音の最初の45 msで測った実効値です。左の2列は同じ音程で子音を12か所に移したときの最大と最小の差、右の2列は曲中の2回目と1回目の差です。位置による差は全組で縮小しましたが、曲中では下声の差が広がりました。母音の波形と再開状態は同一で、差分ミックスも全合成に一致しました。未試聴で、リアルタイム動作は未検証です。

<a id="en"></a>
## English

duet-ab.wav plays both voices. extended-ab.wav and compact-wide-ab.wav isolate them. Each plays A then B with full-take RMS matched. B measures the attack before phrase dynamics and applies up to ±2 dB. It skips consonants of 30 ms or less and attacks with residual tract vibration.

The table uses RMS over the first 45 ms of each 60 ms consonant. The first two numeric columns show the range over 12 positions at fixed pitch. The last two compare the second occurrence with the first in the song. Position ranges narrowed throughout, while repeat differences grew on the lower part. Vowel PCM and checkpoints stayed identical. The partial mix matched the fresh render. Listening and real time remain untested.

<a id="es"></a>
## Español

duet-ab.wav contiene ambas voces. extended-ab.wav y compact-wide-ab.wav las aíslan. Cada archivo presenta A y luego B con RMS igualado sobre la toma completa. B mide el ataque antes de la dinámica de frase y aplica hasta ±2 dB. Omite consonantes de hasta 30 ms y ataques con vibración residual.

Se mide el RMS de los primeros 45 ms de cada consonante de 60 ms. Las dos primeras columnas numéricas muestran la variación entre 12 posiciones a tono fijo. Las últimas comparan la segunda aparición con la primera en la canción. La variación por posición disminuyó en todos los casos, pero aumentaron las diferencias entre repeticiones en la voz grave. Se conservaron el PCM de las vocales y los estados de reanudación. La mezcla parcial coincidió con la completa. Faltan pruebas de escucha y tiempo real.

<a id="zh"></a>
## 简体中文

duet-ab.wav 是二重唱，extended-ab.wav 和 compact-wide-ab.wav 分别播放各声部。各文件按全长匹配均方根电平，先播放 A 再播放 B。B 在施加乐句力度前测量起音，最多补偿 ±2 dB。时长不超过 30 毫秒或声道仍有残余振动的辅音不调整。

表中测量 60 毫秒辅音前 45 毫秒的均方根电平。前两列数值是固定音高下 12 个位置的最大与最小电平之差，后两列是曲中第二次与第一次的电平差。所有组的位置波动都减小，但曲中低声部的重复差异增大。元音 PCM 和恢复状态保持一致，局部混音与完整合成一致。尚未试听或验证实时运行。
