# --delayed-nasal-release · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/delayed-nasal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/delayed-nasal.md) [![Español](../../../../../images/nav/lang-es.svg)](delayed-nasal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/delayed-nasal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/delayed-nasal.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_delayed_nasal.py) · [CV](cv-opening.md) · [delayednasal2 · 96](../phoneme-window/nasal-range.md) · [delayednasal4 · 60](../phoneme-window/nasal-tempo.md) · [48](../phoneme-window/nasal-legato.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/check_delayed_nasal.py build/delayed-nasal-demo
```

Windows x64 · CPython 3.12.14 · mono 48 kHz · /m n s/ × /a i/ × MIDI 60, 67, 72  
--glottal + (--nasal-m or --nasal-n) · A/B with --delayed-vowel-balance

```text
     note                 /m n/                  /a/
      │   body RMS              peak RMS          │        vowel RMS
      │   ├──────────┤           ├──────┤         │         ├──────┤
   −62.5 −60       −30    −24   −15    −5         0        60     100 ms
                           └──── gain ≤ 0 dB ─────┘
```

Δ dB = 20 log₁₀(RMS[−10, 0 ms) / RMS[60, 100 ms))

| MIDI 72 | IPA | Δ dB | + --delayed-nasal-release |
|---|---|---:|---:|
| extended | ma | 3.19 | 1.12 |
| extended | na | 2.85 | 0.81 |
| compact-wide | ma | 2.63 | 0.55 |
| compact-wide | na | 2.27 | 0.22 |

## en

For an uncurved note starting inside IPA /m n/ followed immediately by /a/ in the same unit and note, the last 24 ms fade down and back by up to 2.5 dB as peak/body rises from 8 to 11 dB. A new engine ID reserves 24 ms extra lookahead. Four of 36 changed. All vowels and four restarts at /m/ or /a/ matched the respective controls or full renders exactly. At −10 ms the pitch estimate changed by at most 0.061 cents for /m/ and was unavailable for /n/. Compare before-matched.wav and after-matched.wav per singer at RMS 2200. No listening, DAW or realtime test.

## ja

音程カーブのないノートがIPAの /m n/ の途中で始まり、同一ノート・同一歌詞単位の /a/ が直結する場合に使います。鼻音の前半に対するピークが8～11 dBの間で補正量を増やし、末尾24ミリ秒内で最大2.5 dB抑えて元に戻します。エンジンIDを分け、先読みを24ミリ秒増やします。36例中4例が変化し、全母音は補正前と一致しました。/m/ または /a/ から再開した4件のPCMと保存状態は全体合成と一致しました。母音の10ミリ秒前の推定音程の変化は /m/ で最大0.061セント、/n/ は推定不能でした。各声の before-matched.wav と after-matched.wav はRMS 2200です。試聴、実DAW、実時間は未検証です。

## es

Para notas sin curva que empiezan dentro de /m n/ IPA con /a/ inmediata en la misma unidad y nota, la atenuación crece hasta 2,5 dB al subir el pico relativo de 8 a 11 dB y vuelve a cero en los últimos 24 ms. El motor usa otro ID y anticipa 24 ms más. Cambiaron 4 de 36 casos. Las vocales coincidieron con el control y los cuatro reinicios en /m/ o /a/ reprodujeron audio y estados. A −10 ms el tono estimado varió hasta 0,061 cents en /m/ y no se pudo medir en /n/. Compare before-matched.wav y after-matched.wav por voz con RMS 2200. Sin escucha, DAW ni tiempo real.

## zh

无音高曲线的音符在 IPA /m n/ 中开始，同一音符和歌词单元内紧接 /a/ 时，若鼻音峰值相对前段从 8 升至 11 dB，则在末尾 24 毫秒内最多衰减 2.5 dB 并恢复。独立引擎 ID 增加 24 毫秒前瞻。36 例中 4 例变化，全部元音与原波形一致。从 /m/ 或 /a/ 恢复的 4 次音频和状态均与完整渲染一致。−10 毫秒处 /m/ 估计音高变化最大 0.061 音分，/n/ 无法估算。各声线的 before-matched.wav 和 after-matched.wav 均为 RMS 2200。未测听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
