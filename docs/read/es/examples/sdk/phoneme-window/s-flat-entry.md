# --s-flat-entry · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-flat-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-flat-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](s-flat-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-flat-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-flat-entry.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_flat_entry.py) · [--s-i-offset-crest](s-i-offset-crest.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · sFlatEntry · -sflatentry/1 → [-sflatentry/2](short-flat-entry.md)

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_s_flat_entry.py build/s-flat-demo
```

`--glottal --sibilant --soft-onset --s-release --s-onset-level --s-i-entry --s-i-rise --s-i-cycle-crest --s-i-bend-crest --s-i-offset-crest --s-flat-entry`

| /s/ 60 ms · MIDI 52, 60, 64, 72 · extended + compact-wide | PCM ≠ plain · off | PCM ≠ plain · on |
|---|---:|---:|
| /a/ | 6/8 | 0/8 |
| /e/ | 6/8 | 0/8 |
| /i/ | 8/8 | 0/8 |
| /o/ | 6/8 | 0/8 |
| /u/ | 6/8 | 0/8 |

## en

Use a new directory. The optional flag requires --s-i-offset-crest and excludes --s-curve-tract. Keep the pitch lane and blend onset gains using the largest absolute linear offset in the first 80 ms. Weight is 1 at zero, 0.5 at 5 cents and zero from 10 cents. The table counts isolated vowel mismatches against absent pitch lanes. All 40 rising 36-cent probes were unchanged. Additional MIDI 60 checks covered /a/ and /i/ up to ±10 cents. On modified mixed.ostf, both /si/ renders matched the no-lane lead and mix and restarted exactly. Preview RMS 2000. No listening, DAW or realtime tests.

## ja

新しい出力先を使います。任意の補正には --s-i-offset-crest が必要で、--s-curve-tract とは併用できません。線形のピッチカーブを保存したまま、母音の最初の80ミリ秒における音程差の絶対値の最大に応じて、固定音の立ち上がり処理を適用します。0セントで等倍、5セントで半分、10セント以上でゼロです。表は水平線とカーブ省略時で波形が異なる単独試験の件数です。36セント上昇する40条件では追加補正による変化はありませんでした。MIDI 60 の /a/ と /i/ では±10セントまでの小さなずれも確認しました。変更したスコアの /si/ で両音源とも主声部とミックスがカーブ省略時と一致し、母音からの再合成も一致しました。試聴用はRMS 2000です。聴感、実DAW、実時間動作は未検証です。

## es

Use un directorio nuevo. La opción requiere --s-i-offset-crest y excluye --s-curve-tract. Se mantiene la curva lineal y se pondera el ataque según la desviación absoluta máxima en los primeros 80 ms. El peso es 1 a cero, 0,5 a 5 cents y cero desde 10 cents. La tabla cuenta diferencias entre una curva plana y la ausencia de curva. Las 40 subidas de 36 cents no cambiaron. Se comprobaron /a/ e /i/ hasta ±10 cents en MIDI 60. En la canción modificada, la voz principal y la mezcla de /si/ coincidieron con la versión sin curva en ambas voces. La reanudación fue exacta. Copias RMS 2000. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。此选项要求 --s-i-offset-crest，不能与 --s-curve-tract 同用。保留线性音高曲线，按前 80 毫秒内最大绝对音高偏差调整起音处理权重。零音分为 1，5 音分为 0.5，10 音分及以上为零。表中统计水平曲线与无曲线时波形不同的案例。40 个上升 36 音分的案例不变。另测 MIDI 60 下 /a/ 和 /i/ 的 ±10 音分范围。修改后的歌曲中，两种音源的 /si/ 主声部和混音与无曲线版本一致，从元音恢复也一致。试听副本 RMS 2000。未验证听感、实际 DAW 或实时运行。
