# /s/ · 6–10 ms · --short-s-air

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/short-s-air.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/short-s-air.md) [![Español](../../../../../images/nav/lang-es.svg)](short-s-air.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/short-s-air.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/short-s-air.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_short_s_air.py) · [--s-vowel-level](s-register.md) · [--s-air-overlap](s-air.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_short_s_air.py build/short-air-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH → absolute `sdk/python/src`

```python
from check_short_s_air import capabilities
caps = capabilities("--s-air-overlap", "--short-s-air")
assert caps["engineId"] == "glottal-formants-file-sair/2"
assert caps["range"]["stateFormat"] == "glottal-state-le+sair/2"
```

Windows x64 · CPython 3.12.14 · mono s16le · 48 kHz · MIDI 69 · a i u e o ɯ ɑ y ɛ  
`matrix.json` · 9 × 2 × 9 · frames ∈ {240,288,289,336,384,432,479,480,528}

```text
min(s, vowel)      288      336      384      432      480 frames
                    6        7        8        9       10 ms
overlap /1          0        0        0        0      100 %
overlap /2          0       15.6     50       84.4    100 %
```

| 479 → 480 frames | /1 · abs Δ RMS | /2 · abs Δ RMS |
|---|---:|---:|
| /s/ | 907.76–1013.01 | 40.31–50.21 |
| vowel | 944.83–977.50 | 0.05–0.10 |

## en

Use a new directory. For the plain file-backed glottal route, add both flags. The shorter event sets the overlap weight on both sides. The checkpoint stores the number of frames above 288, capped at 192. Keep /1 and /2 caches separate. The table compares raw RMS over ±1 ms at a fixed junction, varying one duration while holding the other at 600 frames. All 162 vowel resumes matched. A one-frame rest, another unit or note, or a namespace prevented overlap in 36 probes. Compare before-matched.wav and after-matched.wav from short.ostf at RMS 2200. The two /s/ gates last 400 frames. Synthetic tests only. No listening, DAW or realtime evidence.

## ja

新しい出力先を指定し、外部母音表を使う基本の声門音源で両方のオプションを有効にします。子音と母音の短い方に応じて境界の前後で同じ割合を使います。再開状態には288フレームを超えた分を最大192まで保存します。/1 と /2 のキャッシュは分けます。表は片側を600フレームに固定し、もう片側を1フレーム延ばしたときの境界前後各1ミリ秒の未調整RMSの差です。母音からの再開は162例で一致しました。1フレームの休符、別の歌詞単位、別ノート、名前空間の指定がある36例で追加処理は働きませんでした。short.ostf の2つの /s/ は各400フレームです。比較用の before-matched.wav と after-matched.wav は RMS 2200 に揃えています。合成例での測定で、聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva y ambas opciones en la ruta glotal básica con tabla externa. El evento más corto fija el peso a ambos lados. El estado guarda los cuadros que exceden 288 hasta un máximo de 192. Separe las cachés /1 y /2. La tabla compara el RMS sin ajustar en ±1 ms al variar una duración y fijar la otra en 600 cuadros. Las 162 reanudaciones coincidieron. Un silencio de un cuadro, otra unidad, otra nota o un espacio de nombres impidieron el solapamiento en 36 pruebas. Compare before-matched.wav y after-matched.wav de short.ostf a RMS 2200. Ambas /s/ duran 400 cuadros. Sin escucha, DAW ni tiempo real.

## zh

指定新目录，在外部元音表的基础声门音源中同时启用两个选项。较短事件决定边界两侧的混合权重。恢复状态保存超出288帧的部分，最多192帧。分开保存 /1 和 /2 缓存。表中固定一侧600帧，另一侧延长一帧，比较边界前后各1毫秒的原始 RMS。162次从元音恢复均一致。36个含一帧休止、不同歌词单元、不同音符或命名空间的测试均未叠加气流声。short.ostf 中两个 /s/ 各400帧，比较用 before-matched.wav 和 after-matched.wav 均为 RMS 2200。未验证听感、DAW 或实时处理。
