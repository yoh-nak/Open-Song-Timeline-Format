# isolated-vowel/1 · --final-rest-resize

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/rest-resize.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/rest-resize.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-resize.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/rest-resize.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/rest-resize.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/offline-singing/reuse.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_rest_resize.py) · [--final-rest-pitch](rest-pitch.md) · [Node.js](mix-resize.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · offline-mix/2 · 48 kHz mono s16le · extended + compact-wide

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_rest_resize.py build/rest-resize-demo
```

```text
--shared-boundary-resume --rest-boundary-resume --final-rest-resize
finalRestResize = "isolated-vowel/1"
IPA  a i u e o ɛ
12000         156000              192000        202560    204000
| reuse ......| resume ...........| rest .......| replace | ɛ ..........|
              |<------ verify 46560 frames ---->|
```

| Lower ɛ | MIDI | ticks | Target Hz | Estimated Hz | Stem end | Node remix [start,end) |
|---|---:|---:|---:|---:|---:|---|
| Edit | 64 | 1080 | 329.63 | 328.77 | 258480 | [204002,258480) |
| Undo | 57 | 720 | 220 | 220.18 | 240480 | [204002,252480) |

## en

Use a fresh directory. The opt-in reference host can restart before a final single vowel after a rest longer than lookahead. Only note pitch and length with matching phone end may change. No final pitch curve. Other edits fall back to normal planning. A mismatched overlap aborts. For resized partial renders previousFrameCount includes release and replaces pcmDifference. Replace through the new end and discard the old tail. Both stems, states and mix matched full synthesis. Node also reconstructed both edits. Period estimates use integer lags near target over 100 ms starting 200 ms into ɛ. No listening, speed, commercial DAW or realtime tests.

## ja

新規の出力先で実行します。参照ホストでこの機能を有効にすると、先読み時間より長い休符の後に単独の母音がある場合に途中から再開できます。最終音の音程と長さ、対応する音素の終了位置だけを変更できます。最終音にピッチカーブがある場合などは通常の判定に戻ります。照合区間が一致しなければ処理を中止します。長さが変わる部分合成ではpcmDifferenceに代えて余韻込みの旧フレーム数previousFrameCountを返します。新しい末尾まで置換し、旧末尾は破棄します。両声部、再開状態、ミックスは全体合成と一致し、Node.jsで編集と取り消しを復元できました。ɛの開始200 ms後から100 ms間で目標付近の整数サンプル周期を推定しました。試聴、処理速度、商用DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. La opción permite reanudar antes de una vocal final aislada tras una pausa mayor que la anticipación. Solo pueden cambiar tono y duración de la nota y el fin del fonema, sin curva final. Para otros casos rige la planificación habitual. Si el solapamiento difiere se aborta. En síntesis parcial con cambio de longitud, previousFrameCount incluye la cola anterior y sustituye a pcmDifference. Descarte la cola antigua. Voces, estados y mezcla coinciden con la síntesis completa. Node reconstruyó edición y reversión. Se estimó el periodo en muestras enteras cerca del objetivo durante 100 ms desde 200 ms tras iniciar ɛ. Sin pruebas auditivas, de velocidad, DAW comercial ni tiempo real.

## zh

使用新目录。开启选项后，若休止长于前瞻时间，可在末尾单独元音之前恢复。只允许改变末音的音高、长度和对应音素的结束位置，不支持末音音高曲线。其他情况沿用常规判断。重叠区不符则中止。变长部分合成用包含旧尾音的 previousFrameCount 代替 pcmDifference，须丢弃旧尾部。声部、状态和混音与完整合成一致。Node 成功恢复编辑及撤销结果。从 ɛ 开始后 200 ms 起取 100 ms，在目标附近估计整数采样周期。未做听评、速度、商用 DAW 或实时测试。
