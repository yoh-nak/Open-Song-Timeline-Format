# gap_plan · --isolated-s-rise

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/gaps.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/gaps.md) [![Español](../../../../../images/nav/lang-es.svg)](gaps.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/gaps.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/gaps.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_region_gaps.py) · [--short-s-rise](rise.md) · [Timing](edge.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · extended · offline-singing/0.2 · mono 48 kHz s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_region_gaps.py build/gap-demo
```

`render_score_region(..., gap_plan=False) → (region, audit)` · `region["stems"][voiceId]["gaps"]`

```text
origin 12000    preview [60000,80000)
leftEventId     a.lead.1      rightEventId s.lead.2
frame              61500     66000     70500          76500
original        ɑ────────────|         |s─────────────|a
release         ɑ──|                   |s─────────────|a
release + onset ɑ──|         |s───────────────────────|a
```

| RMS dBFS | 0–6 ms | 6–12 ms | 12–18 ms |
|---|---:|---:|---:|
| Original /s/ attack | −24.16 | −22.76 | −23.70 |
| --glottal --isolated-s-rise | −35.55 | −24.46 | −23.70 |

## en

Use a new folder. With gap_plan=True, startFrame/endFrame bound the full gap between consecutive phonemes. offsetFrames/frameCount describe its visible slice. nonzeroFrames and peakAbsS16 measure only that stem slice. Exclude pre-roll and final padding. The harmony continued through the silent lead gap. After reset, ease the /s/ gain for up to 12 ms or one quarter gate, whichever is shorter. Two partial edits matched fresh output, four seeks reused both stems and two restarts matched. Matched comparison.wav plays original then eased on identical edited timing. No listening, commercial DAW or realtime test.

## ja

新しい出力先を使います。gap_plan=True では、隣接する音素間の全区間を startFrame/endFrame、試聴範囲内の位置と長さを offsetFrames/frameCount で返します。nonzeroFrames と peakAbsS16 はその声部の切り出し部分だけを測ります。先頭の余白と末尾の無音補完は除きます。主旋律が無音でもコーラスは鳴っていました。発声状態がリセットされた /s/ は12ミリ秒と音素長の4分の1の短い方で立ち上げます。差分編集2件が全体合成と一致し、位置変更4件で両声部を再利用し、途中再開2件が一致しました。comparison.wav は同じ編集後の発音時刻で実効値を合わせ、元の立ち上がり、補正後の順です。聴感、市販DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Con gap_plan=True, startFrame/endFrame delimitan el hueco entre fonemas y offsetFrames/frameCount indican la parte visible. nonzeroFrames y peakAbsS16 miden solo ese recorte de la voz. Se excluyen los márgenes inicial y final. El coro continuó durante el silencio principal. Tras reiniciar la voz, /s/ entra en 12 ms como máximo, limitado a un cuarto del fonema. Dos ediciones y dos reinicios exactos, cuatro desplazamientos sin síntesis. comparison.wav conserva los tiempos editados y compara el ataque original y el suavizado con RMS igualado. Sin escucha, DAW comercial ni tiempo real.

## zh

使用新目录。gap_plan=True 时，startFrame/endFrame 表示相邻音素间的完整间隔，offsetFrames/frameCount 表示试听范围内的部分。nonzeroFrames 和 peakAbsS16 仅测量该声部的片段，排除开头预留和尾部补零。主声部静音时和声仍在发声。重置后 /s/ 渐入最长 12 毫秒且不超过音素时长的四分之一。两次差分编辑和两次恢复完全一致，四次定位复用两个声部。comparison.wav 使用相同的编辑后时序，匹配 RMS，先原版后柔化版。未做听评、商业 DAW 或实时测试。
