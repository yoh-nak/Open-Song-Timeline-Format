# /s/ · MIDI 48–84 · --s-vowel-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-register.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-register.md) [![Español](../../../../../images/nav/lang-es.svg)](s-register.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-register.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-register.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_register.py) · [--s-bend-level](s-bend.md) · [--short-s-air](short-s-air.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_s_register.py build/s-register-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH → absolute `sdk/python/src`

```python
from check_short_s_air import capabilities
caps = capabilities("--s-air-overlap", "--short-s-air", "--s-vowel-level")
assert caps["engineId"] == "glottal-formants-file-sair-level/1"
assert caps["sVowelLevel"] and caps["range"]["stateFormat"] == "glottal-state-le+sair/2"
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le · 48 kHz  
`levels.json` · /s/ 400 frames · vowel 144 ms · a i u e o ɯ ɑ y ɛ  
Δ dB = 20 log₁₀(RMS[4,24) / RMS[50,80)) · ms

```text
/s/ │ vowel · ms
    0   3    8         22        44     50         80
    │   └───╱──────────╲──────────┘      └── RMS ───┘
    │    └── 4–24 ms RMS ─┘
MIDI   48   55   60   65   69   74   79   84
Δ PCM   5    0    3    2    4    4    6    7   /9
```

| Δ dB | off | on |
|---|---:|---:|
| min · 72 | −2.501 | −1.898 |
| max · 72 | +1.586 | +1.236 |
| duet · す · 65 | +1.992 | +1.045 |
| duet · sí · 74 | −1.176 | −1.176 |

## en

Use a new directory. Add the three flags to the file-backed glottal route. Retain separate engine IDs for cached PCM. For an adjacent vowel without a pitch curve, compare the opening with its own sustained tone. Apply at most −1.25 to +1.75 dB between 3 and 44 ms, fading in the effect over 80–120 ms of vowel duration. The /s/ and its first 3 ms of overlap stay intact. Of 72 synthetic pairs, 31 changed and resumed exactly. The largest pitch estimate shift was 0.043 cents using 30 ms autocorrelation near the expected period, centered 24 ms after onset. This cannot rule out octave errors. The independent receiver confirmed unchanged duet targets. Compare before-matched.wav and after-matched.wav at RMS 2200. No listening, DAW or realtime test.

## ja

新しい出力先を指定し、外部母音表を使う声門音源に上記3オプションを追加します。PCMキャッシュはエンジンID別に扱います。/s/ に続くピッチ曲線のない母音で、出だしと同じ母音の持続部を比較します。補正範囲は開始後3～44ミリ秒、最大で−1.25～＋1.75 dBです。母音の長さが80ミリ秒以下なら補正せず、120ミリ秒まで徐々に効きを強めます。/s/ と母音冒頭3ミリ秒の重なりは維持します。合成した72例中31例で波形が変わり、その31例すべてで母音からの再開結果が一致しました。開始後24ミリ秒を中心とする30ミリ秒の自己相関で、補正前後の推定音高の変化は最大約0.043セントでした。想定周期付近の探索なのでオクターブ誤りは判定できません。二声の音程指示は独立した受け側でも一致しました。比較用の before-matched.wav と after-matched.wav は RMS 2200 です。聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva y las tres opciones con la tabla externa. Separe la caché por motor. Si la vocal tras /s/ carece de curva de tono, compare su inicio con la parte sostenida. El ajuste de −1,25 a +1,75 dB entre 3 y 44 ms aumenta para duraciones de 80 a 120 ms. Se conservan /s/ y los primeros 3 ms. De 72 pares sintéticos cambiaron 31 y los 31 se reanudaron exactamente. Variación máxima del tono estimado de 0,043 cents por autocorrelación de 30 ms centrada a los 24 ms cerca del periodo esperado. No descarta errores de octava. El receptor independiente confirmó los objetivos del dúo. Compare before-matched.wav y after-matched.wav a RMS 2200. Sin escucha, DAW ni tiempo real.

## zh

使用新目录，为外部元音表声门音源添加上述三个选项。按引擎标识区分 PCM 缓存。对 /s/ 后没有音高曲线的元音，比较起始与持续部分。在3至44毫秒内最多调整−1.25至+1.75 dB，元音长度从80到120毫秒逐步增加作用。保留 /s/ 和元音开头3毫秒。72个合成例中31个发生变化，全部31个从元音恢复后完全一致。以起音后24毫秒为中心做30毫秒自相关，估计音高最大变化约0.043音分。仅在预期周期附近搜索，不能排除八度错误。独立接收端核对了双声部音高目标。比较 before-matched.wav 和 after-matched.wav，RMS 为2200。未验证听感、DAW 或实时处理。
