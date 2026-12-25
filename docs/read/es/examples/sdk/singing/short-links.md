# i → y → ɛ · 25 ms

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/short-links.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/short-links.md) [![Español](../../../../../images/nav/lang-es.svg)](short-links.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/short-links.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/short-links.md)

[Español](#es)


[CV · 25 ms](short-cv.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_short_links.py) · [Host](../../../../../../examples/sdk/singing/refresh.py) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [F0](curve-links.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_short_links.py build/short-links24
python -X utf8 examples/sdk/singing/preview.py build/short-take --score build/short-links24/short.ostf --tracks lower --timed-ipa --independent-attacks --vowel-link lower lower.2 lower.3 100 --vowel-link lower lower.3 lower.4 100
```

```python
# examples/sdk/singing
from check_short_links import source, CAST, LINKS
from refresh import PreviewSession
pcm, report = PreviewSession().render(source(24), CAST, timed_ipa=True, vowel_links=LINKS)
limits = [(r["right"], r["frameCount"]) for r in report["vowelLinks"] if r["vowelCenterLimited"]]
assert limits == [("lower.3", 240), ("lower.4", 240)]
```

```text
lower.3                  78000                      78600
                         |──────── 600 frames ──────────|
previous                 |→ 200  |  200 /y/     | 200 →|
adjusted                 |→120 |    360 /y/       |120→|
                               78120            78480

MIDI 48 − 50 cents       previous      adjusted
warm                         +9.661       −0.014 cents
bright                       +9.615       −0.033 cents
```

Windows x64 · CPython 3.12.14 · 24 kHz mono PCM16 · RMS 3000

## en

Compare warm-before.wav with warm.wav, or the bright pair. The short /y/ starts at 1.125 s in the excerpts. The table estimates local pitch error from the same central 15 ms of solo PCM. The control reconstructs the former one-third limit. These measurements do not rate intelligibility.

Between two host links, the preview aims to leave three cycles at the lowest written pitch including the cents curve, before optional vibrato. Each transition keeps up to 5 ms inside this vowel even when three cycles cannot fit. Shorter requests never grow. The report flags any additional shortening with `vowelCenterLimited`. The score and MIDI gates stay intact. Six durations, four successive links, pitch edits and partial renders tested. No listening or DAW test.

## ja

warm-before.wav と warm.wav、または bright の組で聴き比べられます。短い /y/ は抜粋の1.125秒からです。表は単独声部の中央15ミリ秒から推定した音高誤差です。比較用の音声は旧処理の3分の1上限を再現しました。聞き取りやすさは未評価です。

ホスト指定の連結に挟まれた母音では、音程曲線を含む最低音高で3周期分を残すことを目指します。追加のビブラートは計算に含めません。3周期に足りないときも、この母音内に前後各5ミリ秒までの移行時間を確保し、元の指定が短い場合は延長しません。追加で短縮した連結には報告の `vowelCenterLimited` が付きます。スコアとMIDIの音符長は変えません。6種類の長さ、4連結、音高編集、途中合成を確認しました。試聴と実DAWは未検証です。

## es

Compare warm-before.wav con warm.wav o el par bright. La /y/ breve empieza a los 1,125 s. La tabla estima el error de altura en los mismos 15 ms centrales de la voz aislada. El control reproduce el límite anterior de un tercio. No se evaluó la inteligibilidad.

Entre dos enlaces se intenta reservar tres ciclos a la altura mínima escrita, incluida la curva de cents y antes del vibrato. Aunque no quepan, se conservan hasta 5 ms por lado dentro de la vocal, sin alargar solicitudes breves. El informe marca las reducciones adicionales con `vowelCenterLimited`. Las notas del archivo y del MIDI se mantienen. Se comprobaron seis duraciones, cuatro enlaces seguidos, ediciones y tramos parciales. Sin escucha ni DAW.

## zh

比较 warm-before.wav 和 warm.wav 或 bright 组。短元音 /y/ 从片段的 1.125 秒开始。表中音高误差来自单声部相同的中央 15 毫秒。对照音频复现原来的三分之一上限。尚未评估可懂度。

两个宿主连接之间的元音按包含音分曲线的最低音高尝试保留三个周期，不计额外颤音。即使不足三个周期，仍在该元音内为前后各保留最多 5 毫秒的过渡，不延长更短的请求。报告以 `vowelCenterLimited` 标记额外缩短的连接。原始音符和 MIDI 时长保持不变。已验证六种时长、四个连续连接、音高编辑和区间合成。未试听或验证实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
