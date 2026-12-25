# offline-singing/0.2 · remix_si.py --then

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/legato-velocity.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/legato-velocity.md) [![Español](../../../../../images/nav/lang-es.svg)](legato-velocity.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/legato-velocity.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/legato-velocity.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/remix_si.py) · [Envelope](../../../../../../examples/sdk/offline-singing/support_si.py) · [Test](../../../../../../examples/sdk/offline-singing/check_legato_velocity.py) · [Score](../../../../../../examples/sdk/offline-singing/swap_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/swap_si.py" duet
python -B -X utf8 "$d/remix_si.py" duet/original lead clip.lead lead.1 48 joined --then lead.2 48 --then lead.3 32 --then lead.4 64 --then lead.5 72 --then lead.6 32
python -B -X utf8 "$d/check_legato_velocity.py" duet
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
joined/separate.wav → joined/after.wav    RMS 2048 ±0.1
joined/edited.ostf + joined/remix.json    joined/monitor.wav
lead stem gain dB over ±1 ms relative to the same stem before velocity
frame    velocity    original               reverse
 57600   48 → 48     −0.038 → −6.000        −0.033 → −6.000
 86400   32 → 64     −0.088 → −6.094        −0.054 → −6.075
118800   72 → 32     −0.061 → −5.430        −0.045 → −5.472
~~~

## ja

[再現](receive-velocity.md#ja)

[単音の編集](remix-si.md#ja)に --then NOTE VELOCITY を追加して同じクリップの複数の音を編集します。対象音の重複、変更なしの指定、1〜127以外の値は拒否します。選択した弱音の母音が直接接するときだけ、境界の前後10 msで減衰量をdB単位で滑らかにつなぎます。子音や休符を越えません。separate.wav と after.wav は同じ強弱指定でつなぎ方だけが異なります。before.wav は編集前です。

スコアに保存するのは velocity です。つなぎ方はホストの処理なので、再現には remix.json の edits と同じ処理が必要です。2通りとも再ミックス時にエンジンを起動せず、新規の全体合成に同じ処理を施したPCMと一致しました。共通コードを使う参照実装での検証です。聴感、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Replay](receive-velocity.md#en)

Extend the [single edit](remix-si.md#en) with --then NOTE VELOCITY in the same clip. Duplicate targets, unchanged values and velocities outside 1–127 fail. Only touching selected soft vowels interpolate attenuation in dB over ±10 ms. Gaps and consonants separate the ramps. Compare separate.wav and after.wav for identical velocities. The original is before.wav.

The score stores velocity. Reproducing the host envelope requires the edits from remix.json and the same processing. Both engine-free remixes matched fresh renders with that processing. The reference processes share code. Listening, third-party products, DAWs and real-time operation remain untested.

## es

[Recrear](receive-velocity.md#es)

Amplíe la [edición individual](remix-si.md#es) con --then NOTE VELOCITY en el mismo clip. Se rechazan destinos repetidos, valores sin cambios y velocidades fuera de 1–127. Solo se interpola la atenuación en dB durante ±10 ms entre vocales suaves seleccionadas que se tocan. Las pausas y consonantes separan las rampas. Compare separate.wav y after.wav con idénticas velocidades. El original es before.wav.

El archivo guarda velocity. Para reproducir la envolvente se necesitan edits de remix.json y el mismo proceso. Ambas remezclas sin motor coincidieron con síntesis completas procesadas igual. Los procesos comparten código. Sin evaluar escucha, terceros, DAW ni tiempo real.

## zh

[重放](receive-velocity.md#zh)

在[单音编辑](remix-si.md#zh)后添加 --then NOTE VELOCITY，编辑同一片段中的多个音符。拒绝重复目标、未变化的值以及1至127之外的力度。仅在所选弱音的元音直接相接时，在边界前后各10毫秒内按分贝平滑插值。休止和辅音会中断连接。比较力度相同的 separate.wav 与 after.wav。before.wav 为编辑前版本。

文件保存 velocity。重现宿主包络需要 remix.json 中的 edits 和相同的处理。两种分配均无需启动引擎即可重新混音，且与经过相同处理的完整合成一致。两个参考进程共享部分代码。尚未评估听感、第三方产品、真实 DAW 和实时运行。
