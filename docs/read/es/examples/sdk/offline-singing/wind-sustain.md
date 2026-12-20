# OSTF 6.0.0 · offline-singing/0.2 · ひゅう ひゅう

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wind-sustain.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wind-sustain.md) [![Español](../../../../../images/nav/lang-es.svg)](wind-sustain.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wind-sustain.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wind-sustain.md)

[Español](#es)


[低い長母音 / Low sustained vowels / Vocales graves sostenidas / 低音延音](low-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-song.md) · [Host](../../../../../../examples/sdk/offline-singing/wind_song.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_wind_sustain.py) · [Vowel onset](settle-entry.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/wind_song.py wind-held --sustain
python examples/sdk/offline-singing/check_wind_sustain.py held-ab
```

```text
wind.ostf · 48 kHz
                  27696 → 30000          39696 → 42000
ひゅ        /ɯ/ ─────────── う    ひゅ /ɯ/ ─────────── う
extended       D4    ↗     F4          E4    ↗     F4
compact-wide   F3    ↗     A3          G3    ↗     A3

held-ab/duet-ab.wav · extended-ab.wav · compact-wide-ab.wav
A 0–4.41 s   | 0.50 s |   B 4.91–9.32 s
A = separate · B = --sustain
```

| Frame | Voice | Max Δ pitch · semitones / 10 ms · A → B | RMS range · B · dB |
|---:|---|---:|---:|
| 30000 | extended | 1.91 → 0.85 | 0.88 |
| 42000 | extended | 0.67 → 0.30 | 0.12 |
| 30000 | compact-wide | 2.98 → 1.12 | 0.85 |
| 42000 | compact-wide | 1.65 → 0.64 | 0.29 |

<a id="ja"></a>
## 日本語

新しいフォルダーを指定します。wind-held は主旋律を3種類のシンガーで歌わせます。held-ab は全長の RMS を揃え、同じ声で別々に歌う場合と伸ばす場合を比較します。冒頭の2回の「ひゅう」で音程の段差や声の弱まりを聴き比べます。

--sustain はこのスコアの各声部で指定した2組だけに --carry-vowel を渡します。代替前の IPA が連続する /ɯ/ であることを確認します。音符の境界前 48 ms で音程を移し、歌詞や音素の時刻は維持します。指定を省くと従来の歌い方です。

表は時刻の前 60 ms から後 30 ms まで 10 ms ごとに周期から推定した音程の最大変化と、前 60 ms から後 40 ms までの 20 ms ごとの RMS の最大差です。最初の母音の音量補正は移行の冒頭 3 ms を参照するため、移行前に PCM16 で最大1段階の差がありました。未試聴です。

<a id="en"></a>
## English

Use new folders. wind-held switches among three lead singers. In held-ab the same singers perform separate and sustained vowels at matched overall RMS. Listen for pitch steps and dips in the opening two ひゅう sounds.

Only the two selected pairs per voice with contiguous authored /ɯ/ before fallback receive --carry-vowel. Pitch approaches the next note over 48 ms without moving phones. Omit --sustain for separate units. The table shows maximum local period-based pitch changes sampled every 10 ms from −60 to +30 ms and the range of five 20 ms RMS windows starting at −60 ms. Onset leveling reads 3 ms of the slide, changing earlier PCM16 by at most one count here. Listening pending.

<a id="es"></a>
## Español

Use carpetas nuevas. wind-held cambia entre tres cantantes principales. En held-ab compare los dos primeros ひゅう con las mismas voces y RMS global igualado. Escuche si hay saltos de tono o caídas de nivel.

Solo los dos pares elegidos por voz con /ɯ/ contiguas antes de la sustitución reciben --carry-vowel. El tono cambia durante 48 ms sin mover los fonemas. Sin --sustain se cantan por separado. La tabla muestra el cambio máximo de tono estimado por período cada 10 ms de −60 a +30 ms y el rango RMS de cinco ventanas de 20 ms desde −60 ms. El ajuste inicial lee 3 ms de la transición y cambia las muestras anteriores en una unidad PCM16 como máximo. Escucha pendiente.

<a id="zh"></a>
## 简体中文

请使用新目录。wind-held 切换三种主唱。held-ab 以相同歌手和匹配的全段 RMS 对比独立发音与延音。请听开头两次「ひゅう」是否有音高突变或音量下降。

每个声部仅对指定的两组原始 IPA 连续 /ɯ/ 使用 --carry-vowel，判断在音素替换前进行。音高在音符边界前 48 毫秒内过渡，音素时刻不变。省略 --sustain 则分开发音。表中列出从 −60 到 +30 毫秒每隔 10 毫秒按周期估算的最大音高变化和从 −60 毫秒开始的五个 20 毫秒窗口的 RMS 极差。起音调整参考了过渡的前 3 毫秒，此前的 PCM16 最多相差一个单位。尚未试听。
