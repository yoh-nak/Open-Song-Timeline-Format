# --gap-s-join · V → /s/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/join-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/join-s.md) [![Español](../../../../../images/nav/lang-es.svg)](join-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/join-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/join-s.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_gap_s_join.py) · [--short-vowel-s](body-s.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--gap-s-rise](gap-s.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · mono 48 kHz s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_gap_s_join.py build/join-demo
```

```text
--glottal --isolated-s-rise --short-s-rise --gap-s-rise --gap-s-join
score          ɑ                  | s              | i
frame           102832    103408  103600           105600
excitation      fade      settle
probes          a i e o u ɑ × MIDI 48 60 72 79 × 2
```

| First 3 ms | Max Δ dB before | Max Δ dB after | /ɑ/ voiced tail change dB |
|---|---:|---:|---:|
| compact-wide | 14.36 | 0.75 | −46.29 |
| extended --sibilant | 25.05 | 1.65 | −44.33 |

## en

Use a new folder. Ease the vowel source over at most 16 ms including up to 4 ms for decay before a contiguous pre-note s in a different unit. Keep the first half intact. The table compares connected and one-frame-gap RMS for 2000-frame s. All 48 differences shrank. For two /ɑ/ probes the test traces the first 144 samples before compression, separating the voiced tail from added noise. The largest noise difference was below 1e−14. Closing the 25-frame score gap rendered the whole lead again and reused harmony. Six exact restarts. Matched WAVs play previous then new. No listening, intelligibility, DAW or realtime tests.

## ja

新しい出力先を使います。別の歌詞単位の先行子音 /s/ に直接つながる母音の後半で、最長16ミリ秒かけて励振を弱めます。最後の最大4ミリ秒は共鳴が収まる時間です。表は2000フレームの /s/ の冒頭3ミリ秒について、連続発音と1フレーム休符で実効値がどれだけ違うかを比較したものです。48条件すべてで差が縮まりました。/ɑ/ の2例では圧縮前の144サンプルを追跡し、母音の残りと追加された摩擦音を分けました。摩擦音の最大絶対差は1e−14未満です。スコア上の25フレームの休符を閉じた場合は主旋律を全体再合成し、コーラスを再利用しました。途中再開6件が一致しました。比較WAVは実効値を合わせた従来、新設定の順です。聴感、明瞭度、DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Se reduce la excitación en la segunda mitad de la vocal antes de una s anticipada contigua de otra unidad, hasta 16 ms con hasta 4 ms de caída libre. Se compara el RMS inicial de 3 ms entre enlace y pausa de una muestra para s de 2000 muestras. Las 48 diferencias bajaron. En dos pruebas de /ɑ/ se separaron voz y ruido antes de la compresión durante 144 muestras. El cambio absoluto del ruido fue inferior a 1e−14. Al cerrar una pausa de 25 muestras se regeneró la voz principal y se reutilizó el coro. Seis reinicios exactos. WAV anterior y nuevo con RMS igualado. Sin escucha, inteligibilidad, DAW ni tiempo real.

## zh

使用新目录。元音直接连接另一歌词单元的提前发音 s 时，在元音后半段用最长 16 毫秒减弱激励，其中最多 4 毫秒用于共鸣衰减。对 2000 帧的 s 比较连读和一帧停顿时前 3 毫秒 RMS 的差异，48 项均减小。两项 /ɑ/ 测试中跟踪压缩前 144 个采样，分离元音残留与附加摩擦音，摩擦音最大绝对变化低于 1e−14。消除 25 帧间隔时重新合成整个主声部并复用和声。六次恢复一致。WAV 匹配 RMS，先旧后新。未测听感、清晰度、DAW 或实时处理。
