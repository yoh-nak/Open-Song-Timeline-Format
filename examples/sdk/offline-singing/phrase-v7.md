# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v7

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](continuous.py) · [Score and IPA choices](wind_song.py) · [Host](negotiate.py) · [Test](check_phrase_v7.py) · [v6](phrase-v6.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v7.py wind-test
py -3 examples/sdk/offline-singing/check_phrase_v7.py wind-test --verify
```

| A | B | B expanded |
|---|---|---|
| `connected_singer(profile)` + `--phrase-v6` | `connected_singer(profile)` + `--phrase-v7` | A + `--timed-vibrato --final-breath --breath-fade --balanced-breath --m-closure --n-fundamental --close-support --close-join --ni-bridge --ni-balance --ni-range --wide-m --descending-no` |

| WAV · A → 0.5 s → B | Lead | Lower | Bend error at frame 60000 (cent) · lead / lower |
|---|---|---|---|
| `wind-ab.wav` | compact | extended | −0.061 / +0.014 |
| `wind-swap-ab.wav` | extended | compact | −0.092 / +0.031 |

| 48 kHz · frame | 21600 | 24000 | 60000 | 166200 | 169800 | 196800 | 229200 | 232800 | 233280 |
|---|---|---|---|---|---|---|---|---|---|
| BPM | 120 | 120 | 100 | 100 | 100 | 80 | 80 | 80 | 80 |
| IPA / PCM | /ç/ | /ɯ/ or /u/ | +20 cent | /m/ | /a/ | /i/ | /k/ | note end | PCM end |

## ja

「ひゅうひゅうと かぜがうたうよ Oh, tu es ma musique」を新しい出力先に合成します。例のエンジンでフレーズ設定を一つ選びます。曲に必要な子音は両版とも `connected_singer` で有効にします。compact の未対応9音素を `diagnostics*.json` に記録し、スコアにある日本語 /ɯ/ → /u/、フランス語 /y/ → /u/、/ɛ/ → /e/ をその声部だけで使います。発音の区別は一部失われます。

音量を合わせた上声は `voice0*-ab.wav`、下声は `voice1*-ab.wav` です。下声の変化はわずかです。個別指定とのPCM一致、下声の最終音を2半音上げた差分と全曲合成の一致を確認しました。音程は表の1地点で測定しました。自然さの試聴、他社エンジン、リアルタイムは未検証です。

## en

Render into a new directory. Choose one phrase option in the example engine. Both versions use `connected_singer` for the song's consonants. `diagnostics*.json` identifies nine unsupported events on compact. Only that part uses the score's lossy Japanese /ɯ/ → /u/ and French /y/ → /u/, /ɛ/ → /e/ alternatives.

Compare RMS-matched lead `voice0*-ab.wav` and lower `voice1*-ab.wav`. Lower changes are slight. Expanded flags gave identical PCM. Raising the last lower note two semitones gave identical partial and full renders. Pitch was sampled at one point. Listening, external engines and realtime remain untested.

## es

Use una carpeta nueva y una sola opción de frase. Ambas versiones activan las consonantes con `connected_singer`. Los nueve eventos incompatibles de compact aparecen en `diagnostics*.json`. Solo esa voz usa las alternativas con pérdida del archivo, /ɯ/ → /u/ en japonés y /y/ → /u/, /ɛ/ → /e/ en francés.

Compare la melodía `voice0*-ab.wav` y la voz grave `voice1*-ab.wav` con niveles RMS igualados. La voz grave cambia poco. Las opciones explícitas produjeron el mismo PCM. Al subir dos semitonos la última nota grave coincidieron la síntesis parcial y la completa. Se midió la afinación en un punto. Quedan pendientes la escucha, otros motores y el tiempo real.

## zh

请使用新目录并选择一个乐句选项。两版均用 `connected_singer` 启用所需辅音。`diagnostics*.json` 记录 compact 不支持的九个音素事件。仅此声部使用原文件提供的有损替代读音，日语 /ɯ/ → /u/，法语 /y/ → /u/、/ɛ/ → /e/。

可比较均方根电平匹配的高声部 `voice0*-ab.wav` 和低声部 `voice1*-ab.wav`。低声部变化很小。逐项设置生成了相同的 PCM。低声部末音升高两个半音后，局部合成与完整合成一致。只在表中一个位置测量了音高。尚未试听或验证外部引擎及实时合成。
