# --quiet-closure · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/closure.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/closure.md) [![Español](../../../../../images/nav/lang-es.svg)](closure.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/closure.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/closure.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Timing](latency.md) · [Test](../../../../../../examples/sdk/phoneme-window/check_quiet_closure.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_quiet_closure.py build/closure-demo
```

`continuous.py --glottal --quiet-closure` · `compare.wav` A → 250 ms → B  
`levels.json` · [MIDI, IPA, durationFrames, tailFrames, maxStepA, maxStepB, relativeDbA, relativeDbB]

```text
             -48 ms       -24 ms      -10 ms       0   +2 ms
reference      |=============|                     |=====| release RMS
gain           1───────────────────────╲___________|──────── 0…−4 dB
```

| RMS · first 2 ms of release | A | B |
|---|---:|---:|
| voice.lead · dBFS | −39.136 | −40.378 |
| voice.lower · dBFS | −42.233 | −42.233 |
| max relative dB · 270 probes | −23.95 | −27.48 |

MIDI 40/48/55/60/69/76 × /a i ɛ o ɯ/ × 5760/5871/5999 frames × 240/480/960 tail frames

## en

A is the default and B adds the option. For a final IPA vowel lasting at least 80 ms and ending at the note and render boundary, attenuate strong ringing above −28 dB relative to the vowel. The last 10 ms ease into at most 4 dB attenuation. Requires 12 ms lookahead. Skips final breath and active vowel end balancing. 106 of 270 probes had a quieter release. The maximum adjacent sample step from 2 ms before the end through the tail never increased and the overall peak remained 297. Both restarts matched. One synthetic profile. No listening, DAW or realtime assessment.

## ja

Aは従来処理、Bは補正ありです。ノートと合成本体の終端が一致する80ミリ秒以上の最後のIPA母音で、余韻の出だしが母音本体に対して−28 dBを超える場合に抑えます。最後の10ミリ秒で最大4 dBまで滑らかに減衰します。先読みは12ミリ秒以上必要です。終端の息や母音終端のレベル補正が有効な場合は除きます。270条件中106条件で余韻が弱まりました。終端の2ミリ秒前から余韻の末尾までの隣接サンプルの最大差は全条件で増加せず、全体の最大値は前後とも297でした。2声部とも途中再開の波形が一致しました。試験用の1音源のみで、聴感、DAW、リアルタイム動作は未評価です。

## es

A usa el ajuste anterior y B añade la opción. Para una vocal IPA final de al menos 80 ms que termina con la nota y el cuerpo de la síntesis, se atenúa la resonancia superior a −28 dB respecto de la vocal. La reducción gradual alcanza hasta 4 dB en los últimos 10 ms. Requiere 12 ms de anticipación. Se omiten la respiración final y el equilibrado activo de la vocal. En 106 de 270 casos bajó la cola. Desde 2 ms antes del final hasta terminar la cola, el salto máximo entre muestras nunca aumentó y el máximo global siguió en 297. Coincidieron ambas reanudaciones. Una voz sintética, sin escucha, DAW ni pruebas en tiempo real.

## zh

A 为原处理，B 启用补偿。对于与音符和合成主体同时结束、长度至少 80 毫秒的末尾 IPA 元音，若尾音起始相对元音主体高于 −28 dB，则在最后 10 毫秒平滑衰减，最多 4 dB。需要至少 12 毫秒前瞻。跳过末尾气息和已启用的元音末端电平平衡。270 项中 106 项尾音减弱。自结束前 2 毫秒至尾音结束，各项相邻样本最大差均未增加，总最大值仍为 297。两声部恢复合成的波形均一致。只测一个合成音源，未评估听感、DAW 或实时运行。
