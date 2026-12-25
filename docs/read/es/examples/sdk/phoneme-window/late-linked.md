# --late-linked-core · IPA

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/late-linked.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/late-linked.md) [![Español](../../../../../images/nav/lang-es.svg)](late-linked.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/late-linked.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/late-linked.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_late_linked.py) · [--local-late-core](local-late-core.md) · [Metric](linked-vowels.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · extended / compact

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_late_linked.py build/late-vowels-demo
```

```text
--linked-vowel-core → --late-linked-core
fast.ostf     いまい    i | m      a          | i
frame                   60000  61200      62800
mai mie mou sai sue seo × MIDI 57 / 64 × 2 profiles × 4 timing patterns
ticks @ 60 BPM / 960 PPQ    12/24/48   24/32/20   36/40/24   16/28/64
```

| Direct probes | Baseline | Enabled |
|---|---:|---:|
| Median harmonic distance | 0.1272 | 0.0251 |
| Closer to control | — | 96 / 96 |
| Changed first or last 6 ms of short vowel | — | 16 / 96 |
| Max absolute sample difference (first / last 6 ms) | — | 2 / 151 |

## en

Use a new directory. With matching linear pitch, allow distinct IPA vowels in the same lyric unit when the first vowel starts inside its explicitly assigned note. The host need not resend the preceding consonant on resume. A delayed vowel after silence can also qualify. In these probes the consonant and next vowel were byte-identical. Subsequent level processing changed some vowel margins. Maximum absolute change of the 6 ms exit level difference was 0.058 dB or less. Six score restarts matched PCM and state. Each WAV plays baseline and enabled versions with matched RMS. No intelligibility, commercial DAW or realtime tests.

## ja

新規出力先で実行します。同一歌詞単位の異なるIPA母音が直線補間で同じ音高に接続し、前の母音が明示的に割り当てられた音符の途中から始まる場合にも対応します。再開時に子音を送り直す必要はありません。無音後の遅い入りも対象になり得ます。96条件で子音と次の母音の波形は変わりませんでした。後段の音量処理で短母音の両端に差が出た例もあり、境界前後各6 msの音量差の変化は最大0.058 dB未満でした。スコアからの途中再開6回で音声と内部状態が一致しました。比較WAVは従来方式、適用後の順で実効値を揃えています。聞き取りやすさの試聴評価、商用DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. Se admiten vocales IPA distintas de una misma unidad con curvas lineales coincidentes cuando la primera empieza dentro de su nota explícita. No se reenvía la consonante al reanudar. También puede aplicarse tras silencio. La consonante y la vocal siguiente no cambiaron. El ajuste posterior afectó algunos bordes de la vocal corta. El cambio de la diferencia de nivel en ventanas de 6 ms fue inferior a 0,058 dB. Seis reanudaciones conservaron audio y estado. Cada WAV compara ambas versiones con RMS igualado, original primero. Sin pruebas de inteligibilidad, DAW comercial ni tiempo real.

## zh

使用新目录。同一歌词单元的不同 IPA 元音以匹配的线性音高相接时，支持前一元音在明确指定的音符内部起音。恢复时无需重发辅音，静音后延迟起音也可能适用。辅音和下一元音的波形保持不变。后续电平处理影响了部分短元音边缘，边界两侧各 6 ms 的电平差变化小于 0.058 dB。六次恢复均保持音频和状态一致。比较 WAV 先原版后新版，已匹配 RMS。未做听辨、商用 DAW 或实时测试。
