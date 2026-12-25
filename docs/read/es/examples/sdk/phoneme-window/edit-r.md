# render_score_region · pitch_edit · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/edit-r.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/edit-r.md) [![Español](../../../../../images/nav/lang-es.svg)](edit-r.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/edit-r.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/edit-r.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_trill_edit.py) · [RegionCache](cache.md) · [Edit JSON](pitch-edit.md) · [Region](score-region.md) · [--trill-curve](curve-r.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono 48 kHz s16le · compact ↑ / extended ↓ · IPA / X-SAMPA

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_trill_edit.py build/edit-demo
```

`xsampa_host.render_score_region(source, default, start, end, *, singer_bindings, ..., event_plan=False, pitch_edit=None) → (region or None, audit)`

```text
clip tick 1320 → song tick 2280   ↑ −100 → +100 cents   ↓ +100 → −100 cents
frame            71664   73200  74100    76800      81000        92280
voice.lead                 r               o
render(reuse=…)    [================================================)
region                            [===================)
audit.pitchEdit            firstPhoneFrame  pointFrame
```

## en

Pass the same version 1 edit to review and region preview. It selects one authored point by original byte digest, IDs, clip tick and previous cents. A stale digest, point or review raises ValueError before synthesis. No score write-back. The region host renders full context then crops. Its event plan keeps the anticipatory trill separate from the score curve starting at the vowel. In all four cases the partial file render matched fresh PCM and checkpoints, harmony was reused, and both preview stems and mix matched the 6900-frame slice. Twelve refusals. Matched WAVs play before then after. No listening, commercial DAW or realtime test.

## ja

確認と区間試聴に同じ版1の編集指定を渡します。元バイト列のダイジェスト、各ID、クリップ内ティック、変更前のセント値で既存の制御点を選びます。入力、制御点、確認結果が古い場合は合成前に ValueError を返します。原本は変更しません。区間試聴は全体を合成して切り出します。先行する巻き舌と母音から始まるスコアのカーブを区別します。全4条件でファイルの差分合成は全体合成のPCMと再開状態に一致し、コーラスを再利用しました。試聴用の2声部とミックスも6900フレームの切り出しと一致しました。不正な指定12件を拒否しました。実効値を合わせたWAVは編集前、編集後の順です。聴感、市販DAW、リアルタイムは未検証です。

## es

Use la misma edición de versión 1 al revisar y previsualizar. El resumen de los bytes originales, los identificadores, el tick local y los cents previos seleccionan un punto existente. Datos, punto o revisión obsoletos generan ValueError antes de sintetizar. El original se conserva. Se sintetiza todo y se recorta, separando la vibrante anticipada de la curva de la vocal. En cuatro casos el PCM parcial y los estados coincidieron con la síntesis completa, se reutilizó el coro y las dos voces y la mezcla coincidieron con el recorte de 6900 muestras. Doce rechazos. WAV antes y después con RMS igualado. Sin escucha, DAW comercial ni tiempo real.

## zh

审核和区间试听使用同一份版本 1 编辑请求。通过原始字节摘要、各项 ID、片段内 tick 和原音分值定位已有控制点。源文件、控制点或审核过期时，合成前返回 ValueError，原件不变。区间试听先完整合成再裁剪，区分提前发音的颤音与元音开始处的曲线。四种条件下差分合成的 PCM 和恢复状态与完整合成一致，和声复用，两个声部及混音均与裁剪的 6900 帧一致。拒绝十二项无效请求。WAV 匹配 RMS，先编辑前再编辑后。未做听评、商业 DAW 或实时测试。
