# す ah sí 雨 est · offline-singing/0.2 · --light-reattack

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/light-reattack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/light-reattack.md) [![Español](../../../../../images/nav/lang-es.svg)](light-reattack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/light-reattack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/light-reattack.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [Switch test](../../../../../../examples/sdk/offline-singing/check_light_reattack.py) · [Pitch test](../../../../../../examples/sdk/offline-singing/check_light_pitch.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_light_reattack.py syllables
python -B -X utf8 examples/sdk/offline-singing/check_light_pitch.py syllables
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
--reattack=a.lead.3 --light-reattack=a.lead.3
frame         154560         156000         157536
              sí /i/        | 雨 /y/
              ← overlap     | recovery →
4 ms RMS dip at boundary vs mean dB at ±40 ms
                      regular → light
extended                 8.81 → 4.39 dB
compact-wide             8.83 → 4.42 dB
syllables/comparison/compare.html
~~~

## ja

[「sí」の立ち上がり](s-i-rise.md#ja) に続く「雨」を軽く歌い直す例です。参照CLIの `--reattack` と同じ到着音素IDを `--light-reattack` に指定します。複数指定できます。未選択のIDはエラーになり、対象外の境界に新しい区切りは入りません。エンジンIDが変わるため再合成してください。

/y/ を直接歌える2音色で通常の歌い直しと比較しました。母音の重なりを含めて境界の30 ms前から32 ms後までの範囲外は同一です。Compactでは明示した /y/ → /i/ の近似と通常の区切りを維持しました。3音色で途中合成12区間が通し合成と一致しました。指定IPAでの試験です。聞き分けや自然さ、実DAW、リアルタイムは未評価です。

## en

After [the onset of sí](s-i-rise.md#en), give 雨 a lighter reattack. Repeat the arriving phone ID from `--reattack` in `--light-reattack` on the reference CLI. Multiple IDs are allowed. An unselected ID is an error and ineligible boundaries gain no new articulation. Render under the changed engine ID.

The comparison uses regular versus light reattacks for two native /y/ profiles. Including vowel overlap, PCM outside −30 to +32 ms was identical. Compact kept the explicit /y/ to /i/ approximation and regular reattack. Twelve excerpts across three profiles matched full renders. Only authored IPA was tested. Intelligibility, naturalness, DAW and real-time use are unverified.

## es

Tras [el inicio de sí](s-i-rise.md#es), suavice la rearticulación de 雨. Repita el ID del fonema entrante de `--reattack` en `--light-reattack` en la CLI de referencia. Se admiten varios ID. Un ID no seleccionado produce un error y no se añaden ataques en límites no aptos. Vuelva a sintetizar con el nuevo ID del motor.

Se compararon ataques normales y suaves en dos perfiles con /y/ nativa. El PCM fuera de −30 a +32 ms se conservó. Compact mantuvo la aproximación explícita de /y/ a /i/ y el ataque normal. Doce fragmentos de tres perfiles coincidieron con la síntesis completa. Solo se probó el IPA indicado. Sin evaluar inteligibilidad, naturalidad, DAW ni tiempo real.

## zh

在[“sí”的起音](s-i-rise.md#zh)之后，让“雨”轻柔地重新起音。在参考 CLI 的 `--light-reattack` 中指定与 `--reattack` 相同的后一个音素 ID。可指定多个 ID。未选中的 ID 会报错，不符合条件的边界不会增加起音。请使用新引擎 ID 重新合成。

在两种直接支持 /y/ 的音色上比较普通和轻柔起音。包含元音重叠在内，边界前 30 ms 至后 32 ms 之外的 PCM 不变。Compact 保留明确指定的 /y/ 到 /i/ 的近似和普通起音。三种音色的 12 个片段与完整合成一致。仅验证指定 IPA，尚未评估可辨性、自然度、实际 DAW 或实时运行。
