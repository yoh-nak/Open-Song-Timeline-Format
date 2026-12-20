# Offline singing 0.2 · --reentry-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/reentry-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/reentry-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](reentry-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/reentry-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/reentry-slide.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/mixed_entries.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_reentry_slide.py) · [IPA](mixed-entries.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「sí 雨」が IPA 代替で i → i になる箇所を聴き比べます。down-step.wav と down.wav は同じ down.ostf から作った音量調整済みの下行例です。上行は up-step.wav と up.wav、二声は down/mix.wav と up/mix.wav です。

歌い直しの声量の谷を残し、境界の前後24 msずつで音程を移します。対象は歌い直し指定のある1オクターブ以内の移行です。どちらかのノートにピッチカーブがあれば自動移行を適用しません。図はPCMから推定した音程です。自然さは未試聴です。

<a id="en"></a>
## English

Compare the i → i approximation of sí 雨. The RMS-matched descending pair down-step.wav and down.wav comes from down.ostf. For the ascent use up-step.wav and up.wav. Both parts are in down/mix.wav and up/mix.wav.

The level dip is preserved while pitch moves over 24 ms on either side. Only marked re-entries within one octave qualify. A pitch curve on either note disables the automatic slide. The figure shows PCM pitch estimates. Listening quality remains unassessed.

<a id="es"></a>
## Español

Compare la aproximación i → i de sí 雨. Los archivos down-step.wav y down.wav de down.ostf tienen el mismo nivel RMS. Para el ascenso use up-step.wav y up.wav. Las mezclas están en down/mix.wav y up/mix.wav.

Se mantiene la bajada de nivel y se modifica el tono durante 24 ms a cada lado del límite. Solo se aplica a ataques marcados con intervalos de hasta una octava y sin curvas de tono en ambas notas. La figura muestra estimaciones a partir del PCM. No se ha evaluado la naturalidad percibida.

<a id="zh"></a>
## 简体中文

请比较「sí 雨」近似映射为 i → i 的位置。down.ostf 生成的下行示例 down-step.wav 和 down.wav 已匹配均方根电平。上行示例为 up-step.wav 和 up.wav。双声部混音为 down/mix.wav 和 up/mix.wav。

保留重新起声时的音量下降，音高在边界前后各 24 毫秒内过渡。仅用于已标记且音程不超过八度的重新起声。任一音符有音高曲线时不应用自动滑音。下图为 PCM 音高估计值。尚未评估听感自然度。

### 48 kHz · frame 156000 · Hz

```text
ms              −18       −9        0       +9      +18
down-step     523.21   523.23   503.03   493.80   493.85
down          521.95   517.06   508.54   500.29   495.44
up-step       523.21   523.23   540.88   554.18   554.36
up            524.46   529.36   538.42   546.91   552.55
```

### PowerShell · down.ostf / up.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_reentry_slide.py $r
python examples/sdk/offline-singing/mixed_entries.py "$r/down.ostf" "$r/replay" --reentry-slide
```
