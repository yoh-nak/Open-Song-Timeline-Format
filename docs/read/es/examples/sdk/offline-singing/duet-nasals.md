# OSTF 6.0.0 · offline-singing/0.2 · /m/ /n/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/duet-nasals.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/duet-nasals.md) [![Español](../../../../../images/nav/lang-es.svg)](duet-nasals.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/duet-nasals.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/duet-nasals.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_duet_nasals.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Stops](duet-bursts.md) · [Score](harmony-phase.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_duet_nasals.py nasals-demo
python examples/sdk/offline-singing/duet_preview.py nasals-demo/compact --nasal-entries
python examples/sdk/offline-singing/duet_preview.py nasals-demo/compact --nasal-entries --stop-bursts
~~~

~~~text
JA + ES · 120 → 100 → 80 BPM · 48 kHz · start 21600 · length 211680
minimum dB         な /n/            み /m/            Mi /m/
relative frame     0                 6000              120480
extended           −5.62 → −2.62     −2.84 → −1.47     −1.26 → −0.71
compact            −5.62 → −2.62     −2.85 → −1.46     −1.46 → −0.80

extended.wav / compact.wav    original 4.41 s | 0.50 s | nasals 4.41 s
*-combined.wav                original 4.41 s | 0.50 s | nasals + stops 4.41 s
~~~

<a id="ja"></a>
## 日本語

同じ位置で重なる先行鼻音のうち、二声で打ち消しが起きた区間だけを補正する。表は各声部の振幅を半分にしたときのパワーの和を基準に、20ミリ秒の窓を5ミリ秒ずつ移して測った最小値。位置は出力先頭から数える。主声ごとに9か所を調べ、extended は4か所、compact は3か所を補正した。compact で「Mi」の下声を2半音上げると補正が外れ、差分合成と全体合成が一致した。補正の上限が3 dBのため、冒頭の「な」には約2.62 dBの減衰が残る。比較用WAVは全体のRMSをそろえた。自然さと歌詞の聞き取りやすさは未試聴。

<a id="en"></a>
## English

Use a fresh demo directory. The optional preview reads two verified offline-mix/1 receipts. --nasal-entries writes nasals.wav. Adding --stop-bursts writes consonants.wav. Do not combine either with vowel modes. Invalid plans or mismatched receipts raise ValueError. The original mix, score and checkpoints stay unchanged.

Both voices must share an explicit supported IPA /m/ or /n/ gate immediately before a supported vowel on the same note in each voice. Measure the mean mix against (left power + right power)/4 in 20 ms windows every 5 ms plus the last full window. Skip shorter gates, complete nulls and windows with either stem below 100 RMS in PCM16 units. Require at least one loss of 1 dB. Subtract a 0.5 dB margin, limit recovery to 3 dB and available headroom, interpolate in dB and fade the correction at both edges over 5 ms. The table shows three minimum levels relative to independent power. No listening, external engine or real-time evaluation.

<a id="es"></a>
## Español

Para /m/ y /n/ simultáneas, la tabla muestra la desviación mínima frente a la suma de potencias de las voces a media amplitud. Se midieron ventanas de 20 ms cada 5 ms. De nueve nasales por voz principal se ajustaron cuatro con extended y tres con compact. Al subir dos semitonos la voz grave en «Mi» con compact, la corrección dejó de aplicarse y el cálculo parcial coincidió con el completo. Cada comparación presenta el original primero y conserva el nivel RMS. Quedan pendientes la escucha y las pruebas en tiempo real.

<a id="zh"></a>
## 简体中文

对同时出现的 /m/ 和 /n/，以两声部振幅各减半后的功率之和为基准，每隔 5 毫秒测量 20 毫秒窗口。表中列出最小偏差。每种主唱各有九处鼻音，extended 调整了四处，compact 调整了三处。使用 compact 时，将「Mi」的低声部提高两个半音后，该处不再需要补偿。局部合成与完整合成一致。对比音频先播放原版，两段均方根电平一致。听感、歌词清晰度及实时性能尚未验证。
