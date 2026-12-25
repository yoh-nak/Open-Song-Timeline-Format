# compare_slide_pitch · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/slide-region.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/slide-region.md) [![Español](../../../../../images/nav/lang-es.svg)](slide-region.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/slide-region.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/slide-region.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/region_pitch.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_slide_region.py) · [Held](held-region.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · /mi/ · MIDI 69 → 72 → 69 · 120 → 60 BPM

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_slide_region.py build/slide-region-demo
```

`compare_slide_pitch(reference, performed, voice, left_id, right_id) -> dict`

`compare_slide_pitch(dry, wet, "voice.lead", "vowel.0", "vowel.1")` · dry/wet = (region, audit) · render_score_region(event_plan=True)

| boundaryFrame | extended Δ cents | compact-wide Δ cents |
|---:|---:|---:|
| 60000 | +20.672 | +20.252 |
| 108000 | −19.473 | −18.972 |

## en

Use a new directory. Keep all host settings identical except vibrato depth (0 and 100%). A different source, singer binding, PCM layout or event plan raises ValueError. Use contiguous notes on one sustained vowel, MIDI 65–81, 1–4 semitones, no pitch curve. A 12 ms window estimates pitch every 5 ms from −60 to +30 ms. The table shows wet minus dry at the boundary. Missing differenceCents means unresolved pitch. No listening, DAW or realtime tests.

## ja

新しい出力先を使い、ホスト側でビブラート深さ（0、100%）以外の設定を揃えます。スコア、音源の割り当て、PCM形式・区間、音素イベントが異なると ValueError です。同じ母音を伸ばす連続音で、MIDI 65～81、音程差1～4半音、ピッチカーブなしに限定します。境界の60ミリ秒前から30ミリ秒後まで、5ミリ秒ごとに12ミリ秒窓で測定します。表は境界でのビブラートありとなしの推定音高差です。測れない場合は differenceCents を省略します。聴感・実DAW・実時間動作は未検証です。

## es

Use una carpeta nueva. Cambie solo la profundidad del vibrato (0 y 100%). Si cambian la fuente, la voz asignada, el formato o tramo PCM o los eventos se genera ValueError. Use una vocal continua, MIDI 65–81, 1–4 semitonos y sin curva de tono. Se estima el tono cada 5 ms entre −60 y +30 ms con ventanas de 12 ms. La tabla indica la diferencia con y sin vibrato en el límite. Sin estimación se omite differenceCents. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。宿主仅改变颤音深度（0 和 100%）。源文件、音源绑定、PCM 格式或区间、音素事件不一致时抛出 ValueError。限同一持续元音的连续音符，MIDI 65–81，相差 1–4 个半音，无音高曲线。从边界前 60 毫秒到后 30 毫秒，每隔 5 毫秒用 12 毫秒窗口测量。表中为边界处有无颤音的估计音高差。无法估计时省略 differenceCents。未验证听感、实际 DAW 或实时运行。
