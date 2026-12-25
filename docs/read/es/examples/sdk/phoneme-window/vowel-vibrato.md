# --spread-vowel-level · /m i a i/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/vowel-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/vowel-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/vowel-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/vowel-vibrato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_vowel_vibrato.py) · [--guard-vowel-level](vowel-pairs.md) · [Host](phrase-vibrato.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono 48 kHz s16le · みあい · 5.25 Hz · ±32 cents

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_vowel_vibrato.py build/vowel-vibrato-demo
```

```text
--curve-join --curved-vowel-level → --spread-vowel-level
−30 ms    −25     −20                         −5       0 ms
| measure | adjust | power compensation ──────| guard | next IPA
```

| Profile | IPA | Max 5 ms change before → after (dB) | 20 ms RMS Δ after (dB) | Pitch after (cent/E4) |
|---|---|---:|---:|---:|
| extended | i → a | 0.375 → 0.375 | −0.298 | 67.94 |
| extended | a → i | 0.968 → 0.846 | +0.444 | 21.24 |
| compact | i → a | 0.803 → 0.765 | −0.811 | 68.44 |
| compact | a → i | 1.538 → 1.520 | +0.358 | 22.15 |

## en

Use a new directory. Each *-ab.wav plays the baseline, half a second of silence and the opt-in result at matched RMS. Only outgoing blends with matching linear pitch endpoints qualify. The engine evaluates 10 ms RMS windows every millisecond and retains a correction only if it reduces the largest change over 5 ms without clipping. The measured 20 ms level difference across each boundary changed by less than 0.001 dB. Audio and state matched full synthesis at four restarts. Only two vowel pairs and two reference profiles measured. No listening, commercial DAW or realtime tests.

## ja

新規出力先で実行します。各比較WAVは実効値を合わせ、従来の音声、0.5秒の無音、オプション適用後の順に収録しています。直線補間の絶対音高が境界で一致する場合に前の母音の末尾を調整します。10 msの実効値を1 ms間隔で測り、5 ms離れた窓の最大変化が小さくなり、音割れを起こさない場合だけ適用します。境界前後各20 msの音量差の変化は全例で0.001 dB未満でした。4回の途中再開で音声と内部状態が全体合成と一致しました。測定は2種類の母音接続と参照シンガー2種に限ります。試聴、商用DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. Cada WAV contiene el original, 0,5 s de silencio y el resultado con RMS igualado. Solo se ajusta la vocal saliente si las curvas lineales coinciden en altura. Se mide el RMS de 10 ms cada milisegundo. Se acepta la corrección si disminuye el cambio máximo en 5 ms sin saturación. La diferencia entre ventanas de 20 ms a ambos lados cambió menos de 0,001 dB. Cuatro reanudaciones conservaron audio y estado. Dos transiciones y dos voces de referencia. Sin pruebas auditivas, de DAW comercial ni en tiempo real.

## zh

使用新目录。比较 WAV 先播放原音，静音 0.5 秒后播放处理结果，已匹配 RMS。仅当线性曲线边界音高一致时调整前一元音。每毫秒测量 10 ms 的 RMS，仅在 5 ms 内最大变化减小且无削波时采用。边界两侧各 20 ms 的电平差变化小于 0.001 dB。四次恢复的音频和状态均与完整合成一致。仅测试两种元音过渡和两种参考声音。未做听评、商用 DAW 或实时测试。
