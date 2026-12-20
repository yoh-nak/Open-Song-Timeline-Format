# Offline singing 0.2 · ひゃ / ひょ · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/palatal-flow.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/palatal-flow.md) [![Español](../../../../../images/nav/lang-es.svg)](palatal-flow.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/palatal-flow.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/palatal-flow.md)

[Español](#es)


[「ひゅ」の立ち上がり / Palatal onset / Ataque palatal / 腭音后的起音](palatal-rise.md)

[「う」から「ひゅ」へ / Connected friction / Fricción enlazada / 连读摩擦音](linked-palatal.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Test](../../../../../../examples/sdk/offline-singing/check_palatal_flow.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Opening](opening.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_palatal_flow.py flow-demo
```

```text
flow.ostf      ひゃ   ひゅ   ひょ    |    ひゃ   ひゅ   ひょ
vowel (ms)    200   200   200    |    90    90    90
A             --glottal --palatal-h --palatal-opening
B             A + --palatal-flow
```

| Dip (dB) | A | B |
|---|---:|---:|
| extended · ひょ · MIDI 65 · 200 ms | 2.46 | 1.67 |
| compact-wide · ひゃ · MIDI 60 · 200 ms | 2.26 | 1.04 |
| Mean · original voice IDs · 60 | 0.406 | 0.157 |
| Mean · alternate voice IDs · 60 | 0.228 | 0.074 |

<a id="ja"></a>
## 日本語

extended-ab.wav の3音目と compact-wide-ab.wav の1音目を比べます。各ファイルは全長の実効値をそろえた A、0.5秒の間、B の順です。B は ç の最後の5 msが直前の5 msより弱いときに最大3 dB補い、母音に入ると息と声を等パワーで混ぜます。after/mix.wav は処理後の二声です。

表は母音開始の10 ms前から40 ms後まで、両端の静かな方に対する5 ms窓の落ち込みです。スコアを通した12例に加え、レンダラーに直接渡す音程とノイズの種になる声部IDを変えて108例を測定しました。各シンガー5音程、2種類のIDで悪化はなく、推定音程の誤差は0.24 Hz未満でした。再開と主旋律編集後の差分ミックスは全合成と一致しました。聴感、ほかの言語、リアルタイム処理は未検証です。

<a id="en"></a>
## English

Listen to note 3 in extended-ab.wav and note 1 in compact-wide-ab.wav. Each file plays A, half a second of silence and B with full-length RMS matched. B lifts the last 5 ms of ç by up to 3 dB if weaker than the preceding 5 ms. It crossfades breath and voicing at equal power in the vowel. after/mix.wav contains both voices.

Dip uses 5 ms windows from −10 to +40 ms around vowel onset relative to the quieter endpoint. Twelve cases used the score and 108 direct renderer probes varied MIDI pitch and the voice ID seeding turbulence. Across five pitches and two IDs per singer no dip worsened and estimated pitch error stayed below 0.24 Hz. Resumes and a partial lead edit matched full renders. Listening, other languages and real time remain untested.

<a id="es"></a>
## Español

Escuche la tercera nota de extended-ab.wav y la primera de compact-wide-ab.wav. Cada archivo reproduce A y B con RMS igualado sobre la duración completa y medio segundo de silencio entre ambos. B refuerza hasta 3 dB los últimos 5 ms de ç si son más débiles que los 5 ms anteriores. Mezcla aire y voz a potencia constante en la vocal. after/mix.wav contiene ambas voces.

La caída se mide en ventanas de 5 ms de −10 a +40 ms respecto al extremo más suave. Se usaron 12 casos de la partitura y 108 pruebas directas con distintas alturas MIDI e identificadores de voz que determinan el ruido. Con cinco alturas y dos identificadores por cantante, ninguna caída empeoró y el error de tono estimado fue inferior a 0,24 Hz. La reanudación y la edición parcial coincidieron con la síntesis completa. Faltan pruebas de escucha, otros idiomas y tiempo real.

<a id="zh"></a>
## 简体中文

请比较 extended-ab.wav 的第三音和 compact-wide-ab.wav 的第一音。每个文件按全长匹配均方根电平，先播放 A，静音半秒后播放 B。若 ç 最后 5 毫秒弱于前 5 毫秒，B 最多补偿 3 dB。进入元音时按等功率混合气流声和有声激励。after/mix.wav 包含两个声部。

以两端较轻的一端为基准，在元音开始前 10 毫秒至开始后 40 毫秒之间用 5 毫秒窗口测量音量下陷。12 例来自原始文件，另有 108 例直接改变渲染器的 MIDI 音高及决定噪声的声部 ID。每位歌手测试五个音高、两种 ID，未发现下陷加深，估计音高误差小于 0.24 Hz。恢复合成及局部编辑主旋律的结果与完整合成一致。尚未试听或验证其他语言和实时处理。
