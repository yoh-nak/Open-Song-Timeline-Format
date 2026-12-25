# --shared-boundary-resume · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/joint-edit.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/joint-edit.md) [![Español](../../../../../images/nav/lang-es.svg)](joint-edit.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/joint-edit.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/joint-edit.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_joint_pickup_edit.py) · [rest-edge/1](rest-resume.md) · [offline-singer/1](bound-singer.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [pitch_edit](pitch-edit.md) · [Timing](boundaries.md) · [Python](../../../../../../sdk/python/src/ostf_sdk/_singing_checkpoints.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_joint_pickup_edit.py build/joint-pickup-demo
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_joint_pickup_edit import changes, command, inputs, render

(ipa, xsampa), _ = inputs()
edges, edit = changes(xsampa, 18, -24, -48)
cmd = command("compact-wide") + ["--shared-boundary-resume"]
with TemporaryDirectory() as tmp:
    reports, audit = render(xsampa, Path(tmp)/"preview", cmd, inspect_only=True,
                            boundaries=edges, pitch_edit=edit)
    assert audit["pitchEdit"]["firstPhoneFrame"] == 210516
    assert audit["pitchEdit"]["pointFrame"] == 211668
    assert audit["boundaryMoves"][1]["toFrame"] == 211956
```

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · IPA / X-SAMPA  
`range.mode = "bounded-lookahead/1"` · `range.boundaryReuse = "shared-edge/1"` · `timing.lookaheadFrames = 1440`

```text
compact-wide · /a/ → /n/ → /a/
199572    200148       201588             209373      210516   211668   211956
   │←576→│               ├──── /a/ ──────────┼──────────┤─── /n/ ──┼───────┤ /a/
 resume  replace    200148 + 1440         first Δ             +48 cents
```

| singer | resume | replacedFrames [start,end) | first Δ | firstPhoneFrame | pointFrame |
|---|---:|---|---:|---:|---:|
| extended | 51672 | [52248,290520) | 62047 | 63336 | 63768 |
| compact-wide | 199572 | [200148,290520) | 209373 | 210516 | 211668 |
| duet lead | 60000 | [100560,252480) | 107905 | 102000 | 108000 |

## en

Experimental Python host and engine capability. Pass boundaries and pitch_edit bound to the same original bytes, then reuse the prior render directory. The engine must support a positive bounded lookahead and restoring state before a changed phone pair. A shared boundary must remain contiguous in ticks and frames. Subtract lookahead from the onset of the left phone and verify the overlap before replacing the suffix through the tail. Gaps, changed assignment, missing capability or no safe earlier checkpoint require a full render for timing changes. A mismatched overlap raises an error. Four incremental edits and two undos matched full PCM and states. A separate duet at origin 12000 reused the lower voice and matched all three WAVs. Compare before-matched.wav and after-matched.wav at RMS 2200. No listening, DAW, realtime or other engine test.

## ja

Python参照ホストとエンジンの試験機能です。boundaries と pitch_edit を同じ原本に結び付けて渡し、reuse に前回の合成先を指定します。エンジンには正の先読み長と変更音素対より前の保存状態を復元する機能が必要です。共有境界は変更前後ともティックとフレームの両方で連続する必要があります。左音素の開始から先読み分を引き、重複部分の一致を確認して余韻まで差し替えます。休符の移動、割り当て変更、機能未対応、安全な再開点がない場合の時刻編集は全体合成になります。重複部分が一致しなければエラーです。差分合成4件と取り消し2件で全体合成のPCMと保存状態が一致しました。開始位置12000の二声では下声を再利用し、3つのWAVが一致しました。before-matched.wav と after-matched.wav はRMS 2200です。試聴、実DAW、実時間、他社エンジンは未検証です。

## es

Capacidad experimental del anfitrión y motor Python. Vincule boundaries y pitch_edit a los mismos bytes originales y pase la carpeta anterior a reuse. Se requiere anticipación positiva acotada y recuperación del estado previo al par. Los límites deben seguir siendo contiguos en ticks y cuadros. Se resta la anticipación al inicio del fonema izquierdo y se comprueba el solapamiento antes de reemplazar hasta la cola. Los cambios de pausas o asignación, la falta de capacidad o de un estado seguro exigen regenerar la voz completa al editar tiempos. Un solapamiento distinto produce un error. Cuatro ediciones y dos reversiones reprodujeron PCM y estados. Un dúo con origen 12000 reutilizó la voz inferior y coincidieron los tres WAV. Compare before-matched.wav y after-matched.wav a RMS 2200. Sin escucha, DAW, tiempo real ni otros motores.

## zh

Python 参考宿主和引擎的实验功能。将 boundaries 与 pitch_edit 绑定到同一原始字节，并将上次输出目录传给 reuse。引擎须支持正值有界前瞻和恢复音素对之前的状态。共享边界在修改前后均须在 tick 与帧上连续。从左侧音素起点减去前瞻长度，检查重叠部分后替换至尾音。休止移动、分配改变、未声明能力或无安全恢复点时，时间编辑会重算整个声部。重叠不一致将报错。4 次增量编辑和 2 次撤销均与完整合成的 PCM 和状态一致。起点 12000 的二重唱复用低声部，三个 WAV 均一致。对比 before-matched.wav 和 after-matched.wav，RMS 2200。未测听感、真实 DAW、实时处理或其他引擎。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
