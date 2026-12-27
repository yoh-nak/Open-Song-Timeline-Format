# Offline breath layers · 48 kHz mono s16le

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/breath-layer.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/breath-layer.md) [![Español](../../../../../images/nav/lang-es.svg)](breath-layer.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/breath-layer.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/breath-layer.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Example](../../../../../../examples/sdk/offline-singing/inhale_preview.py) · [Test](../../../../../../examples/sdk/offline-singing/check_breath_layer.py) · [DSP](../../../../../../sdk/python/src/ostf_sdk/_breath.py)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/check_inhale_preview.py build/breath-review-407
python -B examples/sdk/offline-singing/check_breath_layer.py build/breath-review-407
~~~

~~~python
# Worker thread. Supply explicit busy intervals in absolute 48 kHz frames.
pcm, conflicts = score_breath_layer(score, voice_id, first, count, occupied=busy)
~~~

~~~text
193 ms at −40 dBFS RMS        Energy centroid
before.wav    inhale          82.60 ms
after.wav     inhale          91.96 ms
exhale.wav    exhale          69.62 ms
air.wav       isolated        before → after → exhale
~~~

## ja

最初のコマンドには新規出力先を指定します。2番目で同じ歌唱・音量・位置の比較 WAV を作ります。吸気は共鳴帯域を広げ、息の強さに不規則な動きを加えました。呼気は早く立ち上がり、高域を抑えます。語尾の息は continuous.py の歌唱に含めたままです。音の重心は自然さの指標ではありません。

score_breath_layer は明示した breathEvents を優先し、その声部に指定が一つでもあれば任意の preview を抑止します。強度ゼロは無音です。重なるイベントは入力順で先着を採用し、後続を occupied として返します。占有区間はホストが指定します。10秒以内の各イベントを全長生成してから切り出します。最大60秒の出力です。制御用ワーカー専用で、再生コールバックでは使用できません。既存のレイヤーへ再加算しないでください。

## en

Use a fresh output directory. The second command compares identical dry vocals and placement. Wider resonances and irregular airflow shape intake. Exhalation peaks earlier with reduced treble. Continuous vocal release stays unchanged. Centroid is not a listening score. Any explicit event suppresses the optional preview for the voice. Zero means silence. First event wins overlaps, reported as occupied. Supply busy intervals. Worker only, up to 10 seconds per event and 60 seconds per window. Render once per layer.

## es

Use una carpeta nueva. La segunda orden compara la misma voz y posición. La inhalación usa resonancias más amplias y flujo irregular. La exhalación adelanta el máximo y reduce agudos. La cola vocal se conserva. El centro de energía no evalúa la naturalidad. Un evento explícito desactiva la vista previa de la voz. Cero indica silencio. Gana el primer evento y se informa del solapamiento. Indique intervalos ocupados. Solo fuera del hilo de audio, 10 s por evento y 60 s por ventana. No duplique la capa.

## zh

使用新目录。第二条命令比较相同干声和位置。吸气采用较宽共鸣和不规则气流，呼气峰值更早且高频较弱。保留原有尾音。能量重心不代表自然度。声部有显式事件时禁用预览。零强度静音。重叠时保留先出现的事件并报告冲突。请提供占用区间。仅在工作线程使用，每个事件最长10秒，每个窗口最长60秒。避免重复叠加。
