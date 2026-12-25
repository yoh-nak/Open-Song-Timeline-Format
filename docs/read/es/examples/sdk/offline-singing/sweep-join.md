# 雨 → eau · offline-singing/0.2 · --sweep-level=joined

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sweep-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sweep-join.md) [![Español](../../../../../images/nav/lang-es.svg)](sweep-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sweep-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sweep-join.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host and test](../../../../../../examples/sdk/offline-singing/check_sweep_join.py) · [External excerpts](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_sweep_join.py join-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · A4 → B4
B−80 ms       B−60 ms            B−6 ms        B             B+30 ms
| reference   |                    | ramp      | recovery     |
                                5 ms RMS peak above reference (dB)
                 B (frame)       extended /y o/      compact /i o/
100 BPM          203040          4.97 → 2.80         5.25 → 3.31
 90 BPM edit     203200          4.87 → 2.68         5.16 → 3.39
join-test/compare.html
~~~

## ja

[母音の切り替え](swept-level.md#ja) で音程が上がる場合、値なしの `--sweep-level` を `--sweep-level=joined` に変更すると、次の母音まで補正が続きます。直前の母音の最後の5 msと安定部分を比べ、1.75 dBを超える上昇分を最大2.5 dBまで抑えます。境界の6 ms前から補正を引き継ぎ、境界後30 msで元の利得に戻します。使用条件は従来と同じです。

別のエンジンIDと状態形式 `+sweep-join/1` を使います。補正量は0.01 dB単位の1バイトです。以前の再開データは再生成してください。表は境界前10 msから後30 msまでの最大値です。外部プロセスの8区間とテンポ編集後の両声部・ミックスが全曲合成と一致しました。比較試聴、言語別の明瞭度、実DAWとリアルタイムは未評価です。

## en

Under the [same prerequisites](swept-level.md#en), replace bare `--sweep-level` with `--sweep-level=joined` to carry attenuation across rising transitions. Compare the last 5 ms to the steady outgoing vowel. Reduce the excess above 1.75 dB by up to 2.5 dB. Blend into the correction over the last 6 ms and return to unity over the next 30 ms.

Regenerate checkpoints for the new engine ID and `+sweep-join/1` state with one byte in 0.01 dB units. Peaks cover −10 to +30 ms. Eight external excerpts, edited stems and mix matched full renders. Listening, intelligibility, DAW and real-time use remain untested.

## es

Con los [mismos requisitos](swept-level.md#es), sustituya `--sweep-level` por `--sweep-level=joined` para mantener la atenuación durante el ascenso. Compare los últimos 5 ms con la vocal estable. Se reduce hasta 2,5 dB el exceso sobre 1,75 dB. El ajuste entra en los últimos 6 ms y vuelve a ganancia unidad en 30 ms.

Regenere los puntos de control para el nuevo ID y estado `+sweep-join/1` con un byte en unidades de 0,01 dB. Los picos cubren de −10 a +30 ms. Ocho fragmentos externos, las voces editadas y la mezcla coincidieron con la síntesis completa. Faltan pruebas de escucha, inteligibilidad, DAW y tiempo real.

## zh

沿用[相同条件](swept-level.md#zh)，将 `--sweep-level` 改为 `--sweep-level=joined`，在上行转换时保持衰减。对比前一元音最后5 ms与稳定段，对超过1.75 dB的部分最多衰减2.5 dB。在末尾6 ms逐渐引入补偿，并在后续30 ms恢复原增益。

新引擎ID和 `+sweep-join/1` 状态增加一个以0.01 dB为单位的字节，需重新生成检查点。峰值范围为−10至+30 ms。外部进程的8个片段、变速后的声部和混音均与完整合成一致。尚未评估听感、语言清晰度、实际DAW及实时运行。
