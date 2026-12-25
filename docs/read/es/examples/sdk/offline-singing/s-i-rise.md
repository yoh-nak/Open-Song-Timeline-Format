# す ah sí 雨 est · offline-singing/0.2 · --s-i-rise

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-i-rise.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-i-rise.md) [![Español](../../../../../images/nav/lang-es.svg)](s-i-rise.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-i-rise.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-i-rise.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [Switch test](../../../../../../examples/sdk/offline-singing/check_mixed_si.py) · [Pitch sweep](../../../../../../examples/sdk/offline-singing/probe_mixed_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mixed_si.py si-test
python -B -X utf8 examples/sdk/offline-singing/probe_mixed_si.py si-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
                 /s/       | /i/ MIDI 72
frame            102000    108000   108048          108864
                                     | gain taper → 0 dB |
Max rise over 4 ms (4 ms RMS windows, 0.5 ms hop), dB
extended        8.45 → 6.90
compact-wide    6.43 → 5.44
compact         6.43 → 5.44
MIDI probe      57 60 64 67 69 72 76 79 81 84
si-test/comparison/compare.html
~~~

## ja

[先行する /s/](open-s-release.md#ja) に続く /i/ の立ち上がりを整えます。参照CLIで `--s-i-entry` と前提設定に `--s-i-rise` を加えて再合成してください。/s/ が30 ms、/i/ が60 msを超え、指定ピッチカーブがない場合に、冒頭の急な上昇を最大3 dB抑えます。既定では無効です。

5言語の指定IPAで、子音、母音の最初の1 ms、18 ms以降と再開用データは補正前と一致しました。途中合成12区間は通し合成と一致しました。追加試験では30条件のうち26条件で最大上昇幅が縮小し、残りは同じでした。上記HTMLで音量を揃えた主旋律と二声ミックスを比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Smooth /i/ after [anticipatory /s/](open-s-release.md#en). Add `--s-i-rise` to `--s-i-entry` and its prerequisites in the reference CLI and render again. With /s/ longer than 30 ms and /i/ longer than 60 ms without an explicit pitch curve, attenuate a steep onset by up to 3 dB. Off by default.

For five tagged IPA examples, consonant PCM, the first millisecond of the vowel, audio from 18 ms onward and checkpoints stayed identical. Twelve excerpts matched full renders. The additional probe reduced maximum rise in 26 of 30 cases with the remainder unchanged. HTML offers matched leads and duets. Listening, DAW and real-time use are unverified.

## es

Suaviza el inicio de /i/ tras una [/s/ anticipada](open-s-release.md#es). Añada `--s-i-rise` a `--s-i-entry` y sus requisitos en la CLI de referencia y vuelva a sintetizar. Para /s/ de más de 30 ms e /i/ de más de 60 ms sin curva explícita se atenúa el ataque brusco hasta 3 dB. Desactivado por defecto.

En cinco ejemplos IPA se conservaron la consonante, el primer milisegundo de la vocal, el audio desde 18 ms y los estados de reanudación. Doce fragmentos coincidieron con la síntesis completa. El aumento máximo disminuyó en 26 de 30 casos adicionales y se mantuvo en el resto. HTML con voces principales y dúos nivelados. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

平滑[提前发出的 /s/](open-s-release.md#zh) 后的 /i/ 起音。在参考 CLI 的 `--s-i-entry` 及其前置选项上添加 `--s-i-rise` 并重新合成。当 /s/ 超过 30 ms、/i/ 超过 60 ms 且没有指定音高曲线时，最多衰减突起的起音 3 dB。默认关闭。

五种语言的指定 IPA 示例中，辅音、元音首毫秒、18 ms 后的音频和恢复状态均保持一致。12 个片段与完整合成一致。额外 30 项测试中 26 项最大上升幅度减小，其余不变。HTML 提供主旋律和双声部等响度比较。尚未评估听感、实际 DAW 或实时运行。
