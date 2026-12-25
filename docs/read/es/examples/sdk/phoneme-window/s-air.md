# /s/ → /ɯ/, /i/ · --s-air-overlap

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-air.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-air.md) [![Español](../../../../../images/nav/lang-es.svg)](s-air.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-air.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-air.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_air.py) · [--short-s-air](short-s-air.md) · [formant-bank/1](formant-bank.md) · [Pitch](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_s_air.py build/air-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH → absolute `sdk/python/src`

```python
from check_formant_bank import BANK, PIN, bank_route
import json, subprocess
cmd, binding = bank_route(BANK, PIN)
cmd.append("--s-air-overlap")
msg = dict(protocol="offline-singing/0.2", operation="capabilities")
caps = json.loads(subprocess.check_output(cmd, input=json.dumps(msg).encode()))
assert caps["sAirOverlap"] and caps["singerBinding"] == binding
assert caps["range"]["stateFormat"] == "glottal-state-le+sair/1"
```

`glottal-formants-file-sair/1` · Windows x64 · CPython 3.12.14 · 48000 Hz · mono s16le · [12000,252480)

```text
sí   /s/                         /i/
     109104 ─────────────────── 109200 ────────────────── 109344
       −2 ms                      0                       +3 ms
air    100% ──────────────────── 72% ───────────────────── 0%
PCM                 109152 ├── RMS 2 ms ──┤ 109248
```

| Edit | /s/ → /ɯ/ RMS off → on | /s/ → /i/ RMS off → on | /i/ frame |
|---|---:|---:|---:|
| — | 525 → 1489 | 704 → 1991 | 108000 |
| −35 cents | 525 → 1489 | 711 → 1994 | 108000 |
| +25 ms | 525 → 1489 | 542 → 1642 | 109200 |
| −35 cents, +25 ms | 525 → 1489 | 703 → 1695 | 109200 |

## en

Use a fresh directory. This optional plain glottal file route carries high-pass noise into a contiguous IPA vowel on the same lyric unit and resolved note. Both events must last at least 10 ms. The vowel uses a copy of the noise state. Keep the new checkpoint format separate. In eight comparisons raw RMS over ±1 ms moved closer to the preceding /s/ (−10 to −2 ms). Only [−2,+3) ms changed. The lower stem was unchanged. A vowel-only resume reproduced 143280 frames exactly. Maximum absolute pitch error was 0.717 cents for 16 autocorrelation windows of 30 ms centered 15/20/30/60 ms into /i/. Compare before-matched.wav and after-matched.wav at RMS 2200 with both edits fixed. No listening, DAW or realtime test.

## ja

新しい出力先で実行します。外部母音表を使う基本の声門音源で選べる処理です。同じ歌詞単位とノートに属するIPAの /s/ と母音が連続し、どちらも10ミリ秒以上なら、摩擦音の生成状態を複製して母音の冒頭に重ねます。再開状態は従来版と分けます。8か所で境界前後各1ミリ秒の未調整RMSが、直前の /s/（−10～−2ミリ秒）に近づきました。変化は境界前2ミリ秒から後3ミリ秒までで、下声は不変です。母音から再開した143,280フレームも一致しました。/i/ の開始後15・20・30・60ミリ秒を中心とした30ミリ秒の自己相関推定で、16区間の最大絶対誤差は約0.717セントです。比較用の before-matched.wav と after-matched.wav は音程・時刻の編集を共通にして RMS 2200 に揃えています。聴感・DAW・実時間処理は未検証です。

## es

Use una carpeta nueva. La opción del motor glotal básico con tabla externa copia el estado del ruido de /s/ al inicio de la vocal IPA contigua. Ambos eventos deben durar al menos 10 ms y compartir unidad y nota. Separe los estados de reanudación. En ocho comparaciones el RMS sin ajustar de ±1 ms se acercó al de /s/ entre −10 y −2 ms. Solo cambió [−2,+3) ms. La segunda voz no cambió. Al reanudar en la vocal coincidieron 143280 cuadros. Error máximo de 0,717 cents en 16 ventanas de autocorrelación de 30 ms centradas a 15/20/30/60 ms de /i/. Compare before-matched.wav y after-matched.wav con ambas ediciones y RMS 2200. Sin escucha, DAW ni tiempo real.

## zh

使用新目录。基础声门音源加载外部元音表后可选择此功能。相邻的 IPA /s/ 与元音须属于同一歌词单元和音符，且各长至少10毫秒。复制摩擦声状态用于元音开头，恢复状态须分版本保存。8处边界前后各1毫秒的原始 RMS 都更接近之前的 /s/（−10 至 −2 毫秒）。仅 [−2,+3) 毫秒改变，下声部不变。从元音恢复的143280帧完全一致。在 /i/ 开始后15、20、30、60毫秒为中心的16个30毫秒自相关窗口中，最大绝对误差约0.717音分。比较 before-matched.wav 和 after-matched.wav，音高和时间编辑相同，RMS 为2200。未验证听感、DAW 或实时处理。
