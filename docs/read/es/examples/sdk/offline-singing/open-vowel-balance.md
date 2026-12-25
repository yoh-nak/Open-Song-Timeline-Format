# す ah sí 雨 est · offline-singing/0.2 · --open-vowel-balance

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/open-vowel-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/open-vowel-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](open-vowel-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/open-vowel-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/open-vowel-balance.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [Switch test](../../../../../../examples/sdk/offline-singing/check_mixed_ah.py) · [Sweep](../../../../../../examples/sdk/offline-singing/probe_mixed_ah.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mixed_ah.py ah-test
python -B -X utf8 examples/sdk/offline-singing/check_mixed_open_mid.py mixed-test
python -B -X utf8 examples/sdk/offline-singing/probe_mixed_ah.py mixed-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
frame     60000     72050     84050             102000        108000
lead       | ah       +400c    0c                 | s (125 ms) | i
MIDI       | 81                                                | 72
20 ms RMS range, dB · 5 ms hop · window starts 200–600 ms into ah
extended        /ɑ/     9.77 → 5.21
compact-wide    /ɑ/     1.70 → 1.61
compact + map   /a/    13.20 → 7.71
ah-test/comparison/compare.html
~~~

## ja

[混在言語の音色切り替え](open-mid-balance.md#ja) と同じ5言語のスコアで英語の「ah」を変更しました。参照CLIの `--mid-vowel-balance` に `--open-vowel-balance` を加え、新しいエンジンIDで再合成します。ノートと同時に始まり、ノート内で終わる100 ms超の /ɑ/ と /a/ が対象です。音程の段差には `--mid-vowel-curve --mid-vowel-step` も使います。

3音色で /s/ 以降の音声は補正前後で一致しました。途中合成12区間は通し合成と一致しました。上記HTMLで主旋律と二声の音量を揃えて比較できます。後ろの2コマンドは別の保存済みリクエストを使う試験です。線形・段階補間の±200、±400セントで24条件中20条件の音量差が縮まり、下降4条件で最大0.15 dB増えました。指定IPAのみを検証し、聴感、実DAW、リアルタイムは未評価です。

## en

Change the English “ah” in the [five-language singer switch](open-mid-balance.md#en). Add `--open-vowel-balance` to `--mid-vowel-balance` in the reference CLI and render with the new engine ID. Applies to /ɑ/ and /a/ lasting over 100 ms, starting with the note and ending within its gate. The step example also uses `--mid-vowel-curve --mid-vowel-step`.

All three profiles retained identical PCM from /s/ onward. Twelve excerpts matched full renders. HTML contains level-matched leads and duets. The last two commands probe separate saved requests. Across linear and stepped ±200 and ±400 cent changes, 20 of 24 ranges narrowed and four falls widened by up to 0.15 dB. Only supplied IPA was tested. Listening, DAW and real-time use are unverified.

## es

Se modifica “ah” en el [ejemplo de cinco idiomas](open-mid-balance.md#es). Añada `--open-vowel-balance` a `--mid-vowel-balance` en la CLI de referencia y vuelva a sintetizar con el nuevo ID. Para /ɑ/ y /a/ de más de 100 ms desde el inicio de la nota hasta su final o antes. El ejemplo usa además `--mid-vowel-curve --mid-vowel-step`.

En los tres perfiles el PCM desde /s/ fue idéntico. Doce fragmentos coincidieron con la síntesis completa. HTML con voz principal y dúos a igual volumen. Los dos últimos comandos prueban otras solicitudes guardadas. Con ±200 y ±400 cents lineales y escalonados, el rango disminuyó en 20 de 24 casos y aumentó hasta 0,15 dB en cuatro descensos. Solo se verificó el IPA indicado. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在[五种语言切换音色的示例](open-mid-balance.md#zh)中修改英语“ah”。在参考 CLI 的 `--mid-vowel-balance` 上添加 `--open-vowel-balance`，使用新引擎 ID 重新合成。适用于与音符同时开始、在音符内结束且超过 100 ms 的 /ɑ/ 和 /a/。阶梯示例还使用 `--mid-vowel-curve --mid-vowel-step`。

三种音色从 /s/ 起的 PCM 均保持一致。12 个片段与完整合成一致。HTML 提供主旋律和双声部等响度对比。最后两条命令测试另一组保存的请求。在线性和阶梯 ±200、±400 音分的 24 种条件中，20 种电平范围缩小，4 种下降条件增加最多 0.15 dB。仅测试指定 IPA，未验证听感、实际 DAW 或实时运行。
