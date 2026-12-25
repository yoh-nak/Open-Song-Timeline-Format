# --rest-s-air-clock · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/rest-s-clock.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/rest-s-clock.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-s-clock.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/rest-s-clock.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/rest-s-clock.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_rest_s_clock.py) · [stem-patch/1](stem-patch.md) · [Edit](rest-s-edit.md) · [Phase](rest-s-phase.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · restSAirClock · -restsairclock/1

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_rest_s_clock.py build/rest-s-clock-demo
```

`--glottal --sibilant --s-release --rest-s-phase --rest-s-air-clock`

| /se/ · MIDI 52 · /s/ 500 → 300 frames | last Δ off | last Δ on | changed frames off → on |
|---|---:|---:|---:|
| extended | 220911 | 98015 | 143716 → 7726 |
| compact-wide | 220922 | 99036 | 143742 → 7369 |

## en

Use a new directory. This optional flag requires --rest-s-phase. At a fresh pre-note /s/ the next breath sequence is keyed to voice and absolute vowel frame. Start the energy follower at its normal fresh value. The table counts PCM differences caused by shortening /s/ from vowel frame 76500 onward. The hiss tail can change with vowel-dependent balancing. From the next note at 124500 both renders matched, although the energy state still differed there. Never infer reusable states from matching samples. Incremental edit and undo matched full renders. Connected controls stayed unchanged. The two previews per singer compare consonant lengths with the option on. No listening, DAW or realtime tests.

## ja

新しい出力先を使います。任意の補正には --rest-s-phase が必要です。開始時または休符後の先行 /s/ で、次の息成分を声部IDと母音開始フレームに合わせ、音量追跡値を通常の初期値に戻します。表は子音を短くしたとき、母音開始76500以降でPCMが異なる最後のフレームと差のあるフレーム数です。母音に合わせた音量調整により摩擦音の末尾は変わる場合があります。次のノート開始124500以降の波形は一致しましたが、そこでの音量追跡値には差がありました。波形だけでは状態の再利用を判断できません。編集と取り消しの差分合成が全体合成と一致し、連続発音の対照例は変わりませんでした。試聴用はどちらも補正を有効にし、子音長を比較します。聴感、実DAW、実時間動作は未検証です。

## es

Use una carpeta nueva. La opción requiere --rest-s-phase. Tras una /s/ inicial aislada se fija el ruido de la vocal según la voz y la posición absoluta y se reinicia el nivel de energía. La tabla mide diferencias PCM al acortar /s/ desde el inicio de la vocal en 76500. La fricción final puede cambiar por el ajuste a la vocal. Desde la nota siguiente en 124500 el PCM coincidió, aunque el estado de energía aún difería. No deduzca la reutilización del estado solo del PCM. Edición y deshacer coincidieron con la síntesis completa. El control ligado no cambió. Las copias comparan dos duraciones con la opción activa. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。该选项要求 --rest-s-phase。在开头或休止后的先行 /s/ 结束时，根据声部和元音绝对起始帧确定气声序列，并恢复能量跟踪初值。表中为缩短 /s/ 时从元音起点 76500 开始的最后差异帧和差异帧数。摩擦音尾部可能随元音电平调整。下一音符起点 124500 之后的 PCM 一致，但该处能量状态仍不同。不能仅凭波形判断状态能否复用。编辑和撤销的增量合成均与完整合成一致，连音对照不变。试听文件均开启此选项，比较两种辅音长度。未验证听感、实际 DAW 或实时运行。
