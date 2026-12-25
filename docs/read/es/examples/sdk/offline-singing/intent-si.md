# offline-singing/0.2 · intent_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/intent-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/intent-si.md) [![Español](../../../../../images/nav/lang-es.svg)](intent-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/intent-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/intent-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/intent_si.py) · [Monitor](../../../../../../examples/sdk/offline-singing/support_si.py) · [Velocity](../../../../../../examples/sdk/offline-singing/velocity_host.py) · [Verification](../../../../../../examples/sdk/offline-singing/check_intent_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/intent_si.py" phrases
python -B -X utf8 "$d/check_intent_si.py" phrases
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · mono s16 48000 Hz
phrases/{original,reverse}/prior.wav → lifted.wav    RMS 2048 ±0.1
supported.wav [28800,191280)     support.json  softNotes / vowelSupport
lead.5    velocity 48   −6 dB      lower.7   velocity 64   −4 dB
lead.5 + lower.5   MIDI 69   linear cents   100800 (−60) → 105000 (+60)
frame            101640         102900         104160
target cents        −36              0            +36
observed   −36.51…−36.35   −1.22…−0.53   +33.98…+35.83
~~~

## ja

[弱音](soft-si.md#ja)

[強弱の編集](remix-si.md#ja)

[高音補正](support-si.md#ja)を使うとき、ホストが同じフォルダーの paired.ostf と合成要求の SHA-256 を照合し、不一致なら停止します。エンジンにはピッチカーブを渡します。弱音はホストが処理し、高音補正の対象から外します。参照例の規則では velocity が1〜95なら (velocity−96)/8 dB、96〜127なら減衰なしです。30 ms以上の整列した単一母音に前後10 msのランプを使います。velocityDeviation は未対応です。

各フォルダー内で強弱と高音補正の適用前後を比較できます。減衰はランプを除く声部単独で誤差0.001 dB未満です。表の音程は自己相関による12点の測定です。コーラスを100800フレームから再合成した結果と全体合成が一致しました。共通コードを使う参照実装2本での検証です。聴感、言語別の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Soft /s/](soft-si.md#en)

[Remix](remix-si.md#en)

With [high note support](support-si.md#en), the host requires paired.ostf to match the request SHA-256. The engine receives pitch curves. The host excludes soft notes from boosts. This example applies (velocity−96)/8 dB for 1–95 and no attenuation for 96–127. It needs a single aligned vowel of at least 30 ms with 10 ms ramps. It rejects velocityDeviation.

Compare the files within each folder before and after both changes. Stem attenuation error excluding ramps was below 0.001 dB. Pitch uses 12 autocorrelation probes. Resuming backing at frame 100800 matched full output. The two reference processes share code. Listening, language intelligibility, third-party products, DAWs and real-time operation remain untested.

## es

[/s/ suave](soft-si.md#es)

[Remezcla](remix-si.md#es)

Con el [refuerzo de agudos](support-si.md#es), el anfitrión exige que el SHA-256 de paired.ostf coincida con la solicitud. El motor recibe las curvas de tono. El anfitrión excluye las notas suaves del refuerzo. El ejemplo aplica (velocity−96)/8 dB entre 1 y 95, sin atenuación de 96 a 127. Requiere una sola vocal alineada de al menos 30 ms con rampas de 10 ms. Rechaza velocityDeviation.

Compare los archivos de cada carpeta antes y después de ambos ajustes. Error de atenuación por voz inferior a 0,001 dB sin rampas. Se midió el tono en 12 puntos por autocorrelación. Reanudar en el cuadro 100800 coincidió con la síntesis completa. Los procesos comparten código. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[弱音](soft-si.md#zh)

[力度编辑](remix-si.md#zh)

使用[高音补偿](support-si.md#zh)时，宿主要求 paired.ostf 的 SHA-256 与请求一致。引擎接收音高曲线，宿主跳过弱音的增益补偿。示例对1至95采用 (velocity−96)/8 dB，96至127不衰减。要求单个对齐元音至少30毫秒，首尾各渐变10毫秒。拒绝 velocityDeviation。

在各目录内比较两项处理前后的文件。除渐变外，单声部衰减误差小于0.001 dB。通过自相关测量12个音高点。从第100800帧恢复的和声与完整合成一致。两个参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
