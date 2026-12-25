# sí 雨 y · offline-singing/0.2 · --quick-light

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/quick-light.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/quick-light.md) [![Español](../../../../../images/nav/lang-es.svg)](quick-light.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/quick-light.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/quick-light.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score generator](../../../../../../examples/sdk/offline-singing/check_reattack_core.py) · [Chain test](../../../../../../examples/sdk/offline-singing/check_quick_light.py) · [Scope test](../../../../../../examples/sdk/offline-singing/check_quick_limits.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_quick_light.py quick-test
python -B -X utf8 examples/sdk/offline-singing/check_quick_limits.py quick-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 960 ticks/quarter
tick               2952       2964             3012
BPM                60           | 100 (edit 90) | 60
frame              111600       112200          113640 (edit 113800)
MIDI      75       | 68                         | 75
duration           42.50 ms (edit 45.83 ms)
next lower note    155040 → 155200 frames
maximum oscillator change per sample, cents
100 BPM            700 → 0.647
90 BPM             0.600 with --quick-light
quick-test/compare.html
~~~

## ja

[短い音節の歌い直し](brief-light.md#ja) と `--reattack-core` に `--quick-light` を追加すると、明示した軽い区切りに限り、隣接する狭母音の最短時間を50 msから40 msに広げます。参照CLIの再開形式は `+brief-reattack/2` になります。従来の設定と保存データを分けて再合成してください。スコアは変換不要です。

「sí 雨 y」の2音色で中間音の中央3分の1が指定音高を保ち、途中再開12件が通し合成と一致しました。テンポ編集では両声部を再合成し、各声部とミックスが新規合成と一致しました。100 BPMのExtendedでは後ろの境目が母音中央より8.16 dB低くなりました。上記HTMLで比較できます。指定IPAのみの試験で、聴感、実DAW、リアルタイムは未評価です。

## en

Add `--quick-light` to [brief light reattacks](brief-light.md#en) and `--reattack-core` to extend only explicitly marked light boundaries between close vowels from a 50 ms minimum to 40 ms. The reference CLI uses `+brief-reattack/2` for resume data. Re-render separately from earlier cached results. No score migration is needed.

Both profiles held the written pitch through the central third of the middle note. Twelve resumptions matched full renders. The tempo edit rendered both voices again and both stems and the mix matched a fresh render. At 100 BPM the second extended boundary was 8.16 dB below the vowel center. HTML provides matched comparisons. Only supplied IPA was tested. Listening, DAW and real-time use are unverified.

## es

Añada `--quick-light` a las [rearticulaciones breves](brief-light.md#es) y a `--reattack-core`. Solo los límites suaves marcados entre vocales cerradas pasan de 50 a 40 ms de duración mínima. La CLI de referencia usa `+brief-reattack/2` para reanudar. Vuelva a sintetizar por separado sin convertir la partitura.

Ambos perfiles mantuvieron el tono escrito en el tercio central. Doce reanudaciones coincidieron con la síntesis completa. Al editar el tempo se sintetizaron ambas voces de nuevo y las pistas y la mezcla coincidieron con una síntesis nueva. A 100 BPM, el segundo límite de Extended quedó 8,16 dB bajo el centro de la vocal. HTML con niveles igualados. Solo IPA indicado. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在[短音节轻柔起音](brief-light.md#zh)和 `--reattack-core` 上添加 `--quick-light`。仅对明确指定的闭元音之间的轻柔起音，将最短时长从 50 ms 降至 40 ms。参考 CLI 使用 `+brief-reattack/2` 恢复数据。请与原缓存分开重新合成，无需转换曲谱。

两种音色都在中间音符的中央三分之一保持指定音高。12 次恢复合成与完整合成一致。编辑速度后重新合成两个声部，各声部和混音均与全新合成一致。100 BPM 时 Extended 的第二处边界比元音中心低 8.16 dB。HTML 提供等响度比较。仅测试指定 IPA，尚未评估听感、实际 DAW 或实时运行。
