# --lip-join · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/lip-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/lip-join.md) [![Español](../../../../../images/nav/lang-es.svg)](lip-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/lip-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/lip-join.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_lip_join.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short /ɸ/](brief-lip.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · /ɑ/ → /ɸ/ → /i/ · frame 107000

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_lip_join.py build/lip-join-demo
```

| Singer | Δ RMS [−2, 0) ms | Δ RMS [0, 2) ms | Changed PCM within |
|---|---:|---:|---|
| extended | +4.40 dB | +8.985 dB | [106712, 107288) |
| compact-wide | +6.80 dB | +9.38 dB | [106712, 107288) |

## en

Use a new directory. Add `--lip-join` to `--brief-lip --phrase-air` with the prerequisites in the test. A vowel of at least 24 ms directly before /ɸ/ (over 12 and under 42 ms) can share 6 ms of filtered noise on each side. Both halves use the same frame clock. The new `+lip-join/1` checkpoint stores one extra byte for the preceding vowel. Regenerate old caches. Raw PCM changes are shown above. Compare the whole-file RMS 2000 previews. Restart at the fricative matched, and gaps of 1, 48 and 960 frames disabled the overlap. No listening, DAW or realtime tests.

## ja

出力先は新しいディレクトリにします。試験例の前提設定で `--brief-lip --phrase-air` に `--lip-join` を追加します。24ミリ秒以上の母音から12ミリ秒超42ミリ秒未満の /ɸ/ に直接つながるとき、境界の両側6ミリ秒ずつに同じ時間軸の摩擦音を重ねます。`+lip-join/1` は直前の母音を示す1バイトを再開状態に追加します。旧キャッシュは再生成します。表は正規化前の差で、比較用WAVは全区間のRMSを2000に揃えました。摩擦音からの再開は全体合成と一致し、1、48、960フレームの休符では補正されませんでした。試聴、実DAW、実時間動作は未評価です。

## es

Use un directorio nuevo. Añada `--lip-join` a `--brief-lip --phrase-air` con los requisitos del ejemplo. Tras una vocal de al menos 24 ms seguida sin pausa de /ɸ/ de más de 12 y menos de 42 ms, se superponen 6 ms de ruido filtrado a cada lado con el mismo reloj. El estado `+lip-join/1` añade un byte para la vocal anterior. Regenere la caché. La tabla usa el PCM original y los WAV de comparación tienen RMS global 2000. El reinicio en la fricativa coincidió y las pausas de 1, 48 y 960 fotogramas desactivaron la superposición. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。按测试配置在 `--brief-lip --phrase-air` 后添加 `--lip-join`。至少 24 毫秒的元音直接接时长大于 12 且小于 42 毫秒的 /ɸ/ 时，在边界两侧各叠加 6 毫秒使用同一时钟的滤波噪声。`+lip-join/1` 恢复状态增加一个字节以标记前面的元音。旧缓存需重新生成。表中为原始 PCM 差异，对比 WAV 的全文件 RMS 为 2000。从擦音起点恢复的结果一致，间隔 1、48、960 帧时未叠加。未评估听感、实际 DAW 或实时运行。
