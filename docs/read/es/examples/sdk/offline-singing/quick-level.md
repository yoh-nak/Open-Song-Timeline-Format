# sí 雨 y · offline-singing/0.2 · --quick-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/quick-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/quick-level.md) [![Español](../../../../../images/nav/lang-es.svg)](quick-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/quick-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/quick-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score generator](../../../../../../examples/sdk/offline-singing/check_reattack_core.py) · [Chain test](../../../../../../examples/sdk/offline-singing/check_quick_level.py) · [Scope test](../../../../../../examples/sdk/offline-singing/check_quick_gain_state.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_quick_level.py level-test
python -B -X utf8 examples/sdk/offline-singing/check_quick_gain_state.py level-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz
               | /i/      | /y/ or /i/   | /i/
100 BPM                   111600          113640
 90 BPM                   111600          113800
5 ms RMS dip vs center of middle vowel, dB
                            left             right
extended       100 BPM      5.97 → 5.97      8.16 → 5.91
                90 BPM      5.81 → 5.81      8.46 → 6.45
compact        100 BPM      5.04 → 4.36      3.50 → 3.50
                90 BPM      5.41 → 4.82      4.05 → 4.05
level-test/compare.html
~~~

## ja

[短い母音の歌い直し](quick-light.md#ja) に `--quick-level` を追加し、別のエンジンIDで再合成します。明示した軽い区切りで、短い方の母音が40 ms以上60 ms未満の場合、直前の母音の音量低下に応じて境目の前後9 msを最大2.5 dB補います。追加の先読みは432フレームです。再開形式 `+brief-reattack/3` は補正量を0.01 dB単位で1バイトに保存します。旧形式と混用できません。

2音色で100 BPMの発振周波数は補正前後で一致しました。途中再開12件とテンポ編集後の各声部・ミックスは通し合成と一致しました。上記HTMLは100 BPMでの主旋律の音量を揃えた比較です。指定IPAの範囲での検証で、聴感、実DAW、リアルタイムは未評価です。

## en

Add `--quick-level` to [short vowel reattacks](quick-light.md#en) and render with the new engine ID. For explicit light boundaries with a shorter vowel of 40 to under 60 ms, the outgoing level drop controls up to 2.5 dB of support within 9 ms either side. This adds 432 frames of lookahead. Resume format `+brief-reattack/3` stores one byte in 0.01 dB units. Earlier states are incompatible.

Oscillator traces matched at 100 BPM on both profiles. Twelve resumes and both stems and mix after the tempo edit matched fresh renders. HTML provides level-matched leads at 100 BPM. Only supplied IPA was tested. Listening, DAW and real-time use are unverified.

## es

Añada `--quick-level` a las [rearticulaciones breves](quick-light.md#es) y vuelva a sintetizar con el nuevo ID. Si la vocal más corta dura de 40 a menos de 60 ms, la caída previa determina un refuerzo de hasta 2,5 dB durante 9 ms a cada lado del límite suave marcado. Se añaden 432 fotogramas de anticipación. El formato `+brief-reattack/3` guarda un byte en unidades de 0,01 dB y es incompatible con estados anteriores.

Ambos perfiles conservaron la frecuencia del oscilador a 100 BPM. Doce reanudaciones, las dos voces y la mezcla tras editar el tempo coincidieron con síntesis completas. El HTML compara melodías niveladas a 100 BPM. Solo IPA indicado. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在[短元音重新起音](quick-light.md#zh)基础上添加 `--quick-level`，使用新引擎 ID 重新合成。指定轻柔起音时，若较短元音时长在 40 ms 以上且不足 60 ms，则根据前一个元音的电平下降，在边界两侧各 9 ms 内最多提升 2.5 dB。额外前瞻 432 帧。恢复格式 `+brief-reattack/3` 用一个字节以 0.01 dB 为单位保存补偿量，与旧状态不兼容。

两种音色在 100 BPM 时振荡器频率保持一致。12 次恢复合成、编辑速度后的两个声部及混音与完整合成一致。HTML 提供 100 BPM 主旋律等响度对比。仅测试指定 IPA，尚未评估听感、实际 DAW 或实时运行。
