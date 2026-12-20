# Offline singing 0.2 · はな、はな、ひらひら、ふわふわ · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-air.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-air.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-air.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-air.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-air.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host test](../../../../../../examples/sdk/offline-singing/check_phrase_air.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Vowel attacks](breath-variation.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_air.py flowers-demo
```

```text
flowers.ostf · 125 BPM
はな   50 ms   はな   170 ms   ひら   50 ms   ひら   170 ms   ふわ   50 ms   ふわ
h a n a                     ç i ɾ a                     ɸ ɯ w a
A   --rest-entry --rest-dynamics --aspirate --palatal-h --bilabial …
B   A + --phrase-air
```

| Voice | IPA | A · Δ dB | B · Δ dB | B · correlation |
|---|---|---:|---:|---:|
| extended | h | 3.31 | 1.86 | −0.140 |
| extended | ç | 2.28 | 0.43 | 0.106 |
| extended | ɸ | 2.28 | 0.86 | 0.003 |
| compact-wide | h | 3.33 | 0.01 | −0.089 |
| compact-wide | ç | 2.28 | 0.18 | 0.041 |
| compact-wide | ɸ | 2.28 | 0.03 | 0.066 |

<a id="ja"></a>
## 日本語

duet-ab.wav は二声、extended-ab.wav と compact-wide-ab.wav は各声部です。全長の実効値をそろえ、従来の A、調整後の B の順に収録しました。B は声部IDと曲中のフレーム位置から子音の息を生成し、短い休符の後では母音に入る前に強さを戻します。

表は60 ms先行する子音の最初の45 msで、2回目と1回目の実効値の差と波形相関を測ったものです。A の相関は全組0.999以上でした。別の試験で子音位置とフレーズの条件を固定すると、50 ms休符後は20 ms・100 ms休符後より1.89～1.92 dB弱くなりました。12か所の再開と音程編集後の差分ミックスは全合成に一致しました。自然さとリアルタイム動作は未評価です。

<a id="en"></a>
## English

duet-ab.wav plays both voices. extended-ab.wav and compact-wide-ab.wav isolate them. Each plays the original A then B with full-take RMS matched. B generates turbulence from the voice ID and timeline frame. After a short rest the attack is lighter and recovers before the vowel.

The table compares the second occurrence with the first over the initial 45 ms of each 60 ms consonant lead-in. A had waveform correlation above 0.999 throughout. Holding onset and phrase context fixed, the 50 ms gap gave 1.89–1.92 dB less level than 20 or 100 ms. Twelve resumes and a partial pitch edit matched fresh renders. Listening and real time remain untested.

<a id="es"></a>
## Español

duet-ab.wav contiene ambas voces. extended-ab.wav y compact-wide-ab.wav las aíslan. Cada archivo presenta A y luego B con RMS igualado sobre la toma completa. B genera la turbulencia según el identificador de voz y la posición temporal. Tras una pausa breve el ataque es más suave y recupera su intensidad antes de la vocal.

La tabla compara la segunda aparición con la primera en los primeros 45 ms de cada consonante anticipada 60 ms. La correlación de A superó 0,999 en todos los casos. Con el inicio y el contexto de frase fijos, la pausa de 50 ms redujo el nivel entre 1,89 y 1,92 dB respecto a 20 o 100 ms. Las doce reanudaciones y la edición parcial de tono coincidieron con la síntesis completa. Faltan pruebas de escucha y tiempo real.

<a id="zh"></a>
## 简体中文

duet-ab.wav 为二重唱，extended-ab.wav 和 compact-wide-ab.wav 分别播放各声部。每个文件按全长匹配均方根电平，先播放 A 再播放 B。B 根据声部 ID 和时间线帧位置生成气流声。短休止后起音较轻，在进入元音前恢复强度。

表中比较两次出现时提前 60 毫秒的辅音在前 45 毫秒的电平差和波形相关性。A 的相关性均超过 0.999。固定起始位置和乐句条件时，50 毫秒休止后的电平比 20 或 100 毫秒休止后低 1.89 至 1.92 dB。十二处恢复合成和局部音高编辑的结果与完整合成一致。尚未试听或验证实时运行。
