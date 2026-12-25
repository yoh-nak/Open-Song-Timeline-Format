# す ah sí 雨 est · offline-singing/0.2 · --open-s-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/open-s-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/open-s-release.md) [![Español](../../../../../images/nav/lang-es.svg)](open-s-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/open-s-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/open-s-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [Switch test](../../../../../../examples/sdk/offline-singing/check_mixed_s_release.py) · [High note](../../../../../../examples/sdk/offline-singing/check_open_s_fall.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mixed_s_release.py join-test
python -B -X utf8 examples/sdk/offline-singing/check_mixed_ah.py fall-test --fall
python -B -X utf8 examples/sdk/offline-singing/check_open_s_fall.py fall-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
frame       101712        101856         102000        102144
            |   last 6 ms of ah          | s (125 ms) → i
                          | 3 ms RMS     | 3 ms RMS
dBFS                       off → on       unchanged
extended        /ɑ/     −31.05 → −27.15    −26.80
compact-wide    /ɑ/     −35.62 → −33.70    −33.52
compact + map   /a/     −33.85 → −29.22    −28.06
join-test/comparison/compare.html
~~~

## ja

参照CLIで `--soft-s --linked-s-release` に `--open-s-release` を加え、新しいエンジンIDで再合成します。別の歌詞単位の /s/ が次のノートに先行する場合、100 msを超える /ɑ/ と /a/ の末尾を補います。最後の9 msで音量が段階的に落ち、最後の3 msが /s/ の冒頭より0.5 dBを超えて弱い場合に、最後の6 msだけを最大5 dB持ち上げます。

3音色とも /s/ 以降は同一で、途中合成12区間が通し合成と一致しました。上記HTMLで主旋律と二声ミックスを比較できます。[高音からの下降](open-relative.md#ja) の保存済みリクエストではExtendedの境界の音量差が6.69から2.24 dBに縮小し、他の2音色は同一でした。指定IPAの試験で、聴感、実DAW、リアルタイムは未評価です。

## en

Add `--open-s-release` to `--soft-s --linked-s-release` in the reference CLI and render under the new engine ID. It supports /ɑ/ or /a/ longer than 100 ms before an anticipatory /s/ in a different lyric unit. When levels fall across the last three 3 ms windows and the last is over 0.5 dB below the start of /s/, lift only the last 6 ms by up to 5 dB.

All three profiles preserved PCM from /s/ onward. Twelve excerpts matched full renders. The HTML compares matched leads and duets. For saved [high falling requests](open-relative.md#en), the extended boundary difference fell from 6.69 to 2.24 dB and the other two profiles were unchanged. Only authored IPA was tested. Listening, DAW and real-time use are unverified.

## es

Añada `--open-s-release` a `--soft-s --linked-s-release` en la CLI de referencia y vuelva a sintetizar con el nuevo ID. Para /ɑ/ o /a/ de más de 100 ms antes de una /s/ anticipada de otra unidad, si el nivel cae en tres ventanas de 3 ms y la última queda más de 0,5 dB por debajo del inicio de /s/, se elevan solo los últimos 6 ms hasta 5 dB.

Los tres perfiles conservaron el PCM desde /s/. Doce fragmentos coincidieron con la síntesis completa. HTML con voces principales y dúos nivelados. En las [solicitudes descendentes](open-relative.md#es), la diferencia de Extended bajó de 6,69 a 2,24 dB y los otros perfiles no cambiaron. Solo se probó el IPA indicado. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在参考 CLI 的 `--soft-s --linked-s-release` 上添加 `--open-s-release`，用新引擎 ID 重新合成。针对另一歌词单元提前发出的 /s/ 前超过 100 ms 的 /ɑ/ 或 /a/，如果最后三个 3 ms 窗口的电平连续下降，且末窗比 /s/ 起始弱超过 0.5 dB，则仅在最后 6 ms 内最多提升 5 dB。

三种音色从 /s/ 起的 PCM 保持不变。12 个片段与完整合成一致。HTML 提供主旋律和双声部等响度比较。在[高音下降请求](open-relative.md#zh)中，Extended 的边界电平差从 6.69 降至 2.24 dB，其余两种音色不变。仅测试指定 IPA，尚未评估听感、实际 DAW 或实时运行。
