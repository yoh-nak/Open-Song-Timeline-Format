# /me/ · /mo/ · offline-singing/0.2 · --rest-air-span

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rest-air-span.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rest-air-span.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-air-span.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rest-air-span.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rest-air-span.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_rest_air_span.py) · [Rest edge](vowel-rest-edge.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_rest_air_span.py air
~~~

~~~text
48 kHz     /me/   | silence | /e/ MIDI 66
Compact, first 10 ms RMS after rest (dBFS)
gap (ms)     100      150      200      250
             −27.56   −30.27   −33.40   −35.01
100 ms gap, normalized correlation at one nominal period
                off → on /e/     off → on /o/
compact          .828 → .961       .809 → .961
extended         .844 → .961       .819 → .959
~~~

## ja

参照CLIで `--rest-entry` に `--rest-air-span` を加えると、短い休符明けの母音で息の割合を減らし、声を早く立ち上げます。20 ms以下と250 ms以上の休符では従来の重みを維持します。チェックポイントは `+rest-entry/2` に変わるので再合成してください。

Windows x64、CPython 3.12.14。「め・え」「も・お」の2音色で100 msと725 msの休符を試験。40区間が通し合成と一致し、725 msでは従来のPCMと一致しました。上段の中間値は合成リクエストの時刻を変更して測定。相関は声の周期性の目安です。`air/e/compare.html` と `air/o/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--rest-air-span` to `--rest-entry` in the reference CLI for a more voiced, less airy vowel onset after a short rest. The original weights remain for gaps up to 20 ms and from 250 ms. Rebuild checkpoints for `+rest-entry/2`.

Windows x64, CPython 3.12.14. Two profiles, Japanese /me/ then /e/ and /mo/ then /o/, 100 and 725 ms gaps. Forty excerpts matched full renders. The 725 ms case preserved legacy PCM. Intermediate levels above use renderer timing probes. Correlation indicates periodicity. Level-matched pairs in `air/e/compare.html` and `air/o/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--rest-air-span` a `--rest-entry` en la CLI de referencia para iniciar la vocal con más voz y menos aire tras una pausa breve. Se conservan los pesos anteriores hasta 20 ms y desde 250 ms. Regenere los puntos de control para `+rest-entry/2`.

Windows x64, CPython 3.12.14. Dos perfiles, /me/ seguido de /e/ y /mo/ seguido de /o/ en japonés, pausas de 100 y 725 ms. Los 40 fragmentos coincidieron con la síntesis completa. A 725 ms se conservó el PCM anterior. Los niveles intermedios se midieron variando los tiempos del motor. La correlación indica periodicidad. Pares nivelados en `air/e/compare.html` y `air/o/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--rest-entry` 添加 `--rest-air-span`，减少短休止后元音起音的气声比例，让有声音更快出现。休止不超过20毫秒或达到250毫秒时保持原有权重。请为 `+rest-entry/2` 重建检查点。

Windows x64、CPython 3.12.14。两种音色演唱日语 /me/ 后接 /e/ 和 /mo/ 后接 /o/，休止100和725毫秒。40个片段与完整合成一致，725毫秒时与原PCM一致。表中间值通过改变渲染请求的时间测得。相关性反映周期性。可在 `air/e/compare.html` 和 `air/o/compare.html` 比较音量匹配的样本。听感、DAW和实时运行尚未验证。
