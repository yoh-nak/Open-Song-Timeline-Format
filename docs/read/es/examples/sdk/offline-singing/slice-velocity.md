# offline-singing/0.2 · paired-velocity-range/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/slice-velocity.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/slice-velocity.md) [![Español](../../../../../images/nav/lang-es.svg)](slice-velocity.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/slice-velocity.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/slice-velocity.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Sender](../../../../../../examples/sdk/offline-singing/slice_velocity.py) · [Receiver](../../../../../../examples/sdk/offline-singing/receive_velocity.mjs) · [Checks](../../../../../../examples/sdk/offline-singing/check_slice_velocity.py)

~~~powershell
$d="examples/sdk/offline-singing"
$part=python -B -X utf8 "$d/slice_velocity.py" transfer $pin 86237 119037 replay part
node "$d/receive_velocity.mjs" part $part replay rebuilt-part.wav
$copy=python -B -X utf8 "$d/slice_velocity.py" transfer $pin 86237 119037 stored copy
node "$d/receive_velocity.mjs" copy $copy stored saved-part.wav
python -B -X utf8 "$d/check_slice_velocity.py" transfer
~~~

~~~text
Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 48000 Hz mono s16le
parent [28800,191280)    absolute frames    start inclusive, end exclusive
          86237    86400         100800           118800    119037
            |--------+--------------+----------------+---------)
                     join        100 → 80 BPM       join
output [86237,119037) · 32800 frames · 65600 bytes per PCM file
plan.json + parent.json + trusted SHA-256 of plan.json
  stored + stored.wav
  replay + edited.ostf + base.pcm + lead.pcm
~~~

## ja

[結合](cache-velocity.md#ja)

先に[全体の受信例](receive-velocity.md#ja)で transfer と $pin を作ります。送信側は全体の保存音声を照合し、開始位置と終了位置を絶対フレームで指定して区間を書き出します。受信側には該当区間の素材だけを渡します。replay ではスコアと全体の発音時刻を保持し、強弱の変化を元の音符の途中から計算します。開始位置は plan.json の pcm.startFrame にあります。WAV の先頭をこの位置に配置します。区間端にはフェードを加えません。

2通りの歌手配置と2経路で各19区間を逆順に受信しました。1フレームの区間と余韻を含め、時刻順に連結したPCMが全体と一致しました。範囲外、空区間、経路や親計画の不一致を拒否します。同一Windows環境での強弱の再現例です。歌声の再合成、聴感、実機DAW、リアルタイム動作は未評価です。

## en

[Cache](cache-velocity.md#en)

Create transfer and $pin with the [full example](receive-velocity.md#en). The sender verifies the full stored audio and exports an absolute frame range. Only the requested audio travels. Replay retains the score and original gate times so the envelope continues mid-note. Place WAV sample zero at pcm.startFrame from plan.json. No edge fades are added.

Two voice assignments and two modes each received 19 ranges in reverse order. Ordered PCM including single frames and the tail matched the whole render. Empty or out-of-bounds ranges, wrong modes and stale parent plans fail. This is gain replay on one Windows host. Voice regeneration, listening, DAWs and real-time operation remain untested.

## es

[Caché](cache-velocity.md#es)

Cree transfer y $pin con el [ejemplo completo](receive-velocity.md#es). El emisor verifica el audio guardado y exporta un intervalo de cuadros absolutos. Solo se envía el audio solicitado. Replay conserva la canción y los tiempos originales para continuar la envolvente dentro de la nota. Coloque la primera muestra WAV en pcm.startFrame de plan.json. No se añaden fundidos.

Se recibieron 19 intervalos en orden inverso por cada combinación de dos repartos y dos modos. El PCM ordenado, incluidos cuadros individuales y la cola, coincidió con el total. Se rechazaron intervalos vacíos o fuera de rango, modos incorrectos y planes originales distintos. Solo se reprodujo la ganancia en un equipo Windows. Sin evaluar nueva síntesis, escucha, DAW ni tiempo real.

## zh

[缓存](cache-velocity.md#zh)

先按[完整接收示例](receive-velocity.md#zh)生成 transfer 和 $pin。发送端验证完整保存音频并按绝对帧导出区间。仅传输所需区间的音频。replay 保留歌曲和原始发音时刻，从音符中间继续计算力度包络。将 WAV 首个采样放在 plan.json 的 pcm.startFrame 处。区间边缘不加淡入淡出。

两种声部分配和两种模式各逆序接收19段。按时间拼接后，含单帧区间和尾音的 PCM 与完整结果一致。拒绝空区间、越界、错误模式及不匹配的原计划。仅在一台 Windows 设备上重现增益。尚未评估人声重新合成、听感、真实 DAW 和实时运行。
