# --phrase-vibrato-depth PHRASE_ID PERCENT · --phrase-vibrato-rate PHRASE_ID HZ · --phrase-vibrato-onset-ms PHRASE_ID MS

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-depth.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-depth.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-depth.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-depth.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-depth.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/offline-singing/check_phrase_depth.py) · [Vibrato](vibrato.md) · [10 ms](gap-tail.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/check_phrase_depth.py build/phrase-depth-demo
python -B examples/sdk/offline-singing/check_phrase_duet.py build/phrase-duet-demo
python -B examples/sdk/offline-singing/check_phrase_onset.py build/phrase-onset-demo
```

```text
--glottal --vibrato --vibrato-rate 5 --vibrato-depth 60
--phrase-vibrato-depth straight 0 --phrase-vibrato-depth expressive 100
--phrase-vibrato-depth bend 100
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · extended · 48 kHz mono · MIDI 72 · /o/ 1.6 s → 25 ms → /sa/

| phraseId | % | PCM · (max − min)/2 · cents |
|---|---:|---:|
| straight | 0 | 0.193 |
| inherit | 60 | 13.378 |
| expressive | 100 | 22.296 |
| bend | 100 | +99.787 → −0.014 (200 → 1250 ms) |

[Duet](../../../../../../examples/sdk/offline-singing/check_phrase_duet.py) · [OSTF](../../../../../../examples/sdk/offline-singing/mixed.ostf) · ending · 120 → 60 BPM · startFrame 12000 · [204000, 300000)

```text
--singer extended --glottal --vibrato --vibrato-depth 60 --vibrato-rate 5 --phrase-vibrato-depth ending 100 --phrase-vibrato-rate ending 6.5
--singer compact-wide --glottal --vibrato --vibrato-depth 60 --vibrato-rate 5 --phrase-vibrato-depth ending 45 --phrase-vibrato-rate ending 4.5
```

| voice | MIDI | % | Hz | PCM · Hz | PCM · cents |
|---|---:|---:|---:|---:|---:|
| lead | 69 | 60 | 5 | 5.006 | 13.57 |
| lead | 69 | 100 | 5 | 5.004 | 22.49 |
| lead | 69 | 100 | 6.5 | 6.497 | 22.13 |
| lead | 71 | 100 | 6.5 | 6.497 | 22.25 |
| lower | 57 | 45 | 4.5 | 4.498 | 10.27 |

[Onset test](../../../../../../examples/sdk/offline-singing/check_phrase_onset.py) · extended · MIDI 72 · /o/ → 25 ms → /sa/

```text
--glottal --vibrato --nucleus-vibrato --vibrato-rate 5 --vibrato-onset-ms 240
--phrase-vibrato-onset-ms shortEarly 100 --phrase-vibrato-onset-ms shortLate 360
--phrase-vibrato-onset-ms early 100 --phrase-vibrato-onset-ms late 360
```

| phraseId | /o/ ms | onset ms | first PCM Δ ms | peak abs cents |
|---|---:|---:|---:|---:|
| shortEarly | 500 | 100 | 105.271 | 7.915 |
| shortLate | 500 | 360 | 362.375 | 6.336 |
| early | 800 | 100 | 103.875 | 22.300 |
| late | 800 | 360 | 360.708 | 22.361 |
| inherit | 800 | 240 | 241.958 | 22.309 |

## en

Onset accepts whole milliseconds from 100 to 360 with the same phrase restrictions as depth. It overrides the voice onset for each eligible vowel. The first nonzero modulation occurred one frame after the specified time. PCM Δ compares against zero depth. The 350 ms vowel and the written bend stayed unchanged, as did the rests and following syllables. The short vowels use --nucleus-vibrato and end before their notes.

Rate overrides accept 4–7 Hz with the same phrase restrictions as depth. Each command above belongs to a separate voice. Unspecified phrases retain the voice rate or the engine default. The duet uses 25 ms pitch windows and upward crossings. Changing depth or rate rebuilt the lead and reused the lower stem. A subsequent MIDI 69 → 71 edit resumed at frame 156000, replacing [202560, 300480) including lookahead and tail. Stems and mix matched fresh rendering.

Repeat the flag with distinct lyric phrase IDs on the routed voice. Requires --vibrato and excludes --vibrato-join. Values are 0–100 percent of automatic depth. Other phrases inherit the voice value. Unknown IDs fail at render. Period estimates use 30 ms windows every 10 ms from 550 to 1420 ms. The last row measures two points on an authored bend. Its waveform and the inherited phrase stayed identical with overrides. Adding --gap-tail-shape changed only the final 10 ms of each /o/. No listening, DAW or realtime test.

## ja

開始位置は深さと同じ指定条件で100～360の整数ミリ秒を指定します。フレーズ内の対象母音ごとに声部の開始設定を上書きします。内部の揺れは指定時刻の1フレーム後に初めてゼロ以外の値を取りました。PCM Δ は深さ0％の音声との最初の差です。350ミリ秒の母音、手書きの音程変化、休符、後続音は不変でした。短音の試験では --nucleus-vibrato を使い、ノート終了前に母音を終えています。

速さは深さと同じ指定条件で4～7 Hzを指定します。上の2行はそれぞれ別の声部に渡します。未指定のフレーズは声部の速さかエンジンの既定値を使います。二重唱では25ミリ秒の窓で推定した音程が基準を上回る周期を測りました。深さや速さの変更時は主旋律を全体合成し、下声を再利用しました。続くMIDI 69→71の編集では156000フレーム目から合成を再開し、先読みと余韻を含む [202560, 300480) を置き換えました。両声部とミックスは新規合成と一致しました。

声部に含まれる歌詞フレーズのIDごとに自動ビブラートの深さを0～100％で指定します。--vibrato が必要です。--vibrato-join との併用やIDの重複はできません。未指定箇所は声部の値を引き継ぎ、存在しないIDは合成時に拒否します。母音開始550～1420ミリ秒後の波形から10ミリ秒間隔で30ミリ秒の窓を使って周期を推定しました。最終行は手書きの音程変化の2時点です。手書き部分と設定継承部分の波形は指定前後で一致しました。--gap-tail-shape の追加による変化は各 /o/ の最後の10ミリ秒以内でした。試聴、実DAW、実時間は未検証です。

## es

El inicio admite enteros de 100 a 360 ms con las mismas restricciones que la profundidad. Sustituye el ajuste de voz para cada vocal apta. La modulación comenzó una muestra después del instante indicado. PCM Δ mide la primera diferencia frente a profundidad cero. La vocal de 350 ms, la curva escrita, las pausas y la sílaba siguiente no cambiaron. Las vocales breves terminan antes que sus notas y usan --nucleus-vibrato.

La frecuencia admite 4–7 Hz con las mismas restricciones que la profundidad. Use una línea por voz. Las frases sin ajuste heredan la frecuencia de la voz o del motor. Se midieron cruces ascendentes con ventanas de 25 ms. Cambiar profundidad o frecuencia regeneró la voz principal y reutilizó la grave. Tras editar MIDI 69 → 71 se reanudó en la muestra 156000 y se reemplazó [202560, 300480). Las voces y la mezcla coincidieron con la síntesis completa.

Repita la opción con identificadores de frase distintos de la voz elegida. Requiere --vibrato y excluye --vibrato-join. La profundidad automática admite 0–100 %. Las demás frases heredan el valor de la voz. Un ID desconocido impide la síntesis. Se estimó el período en ventanas de 30 ms cada 10 ms entre 550 y 1420 ms. La última fila mide dos puntos de la curva escrita. Esa frase y la heredada conservaron su onda. --gap-tail-shape solo cambió los últimos 10 ms de cada /o/. Sin escucha, DAW ni tiempo real.

## zh

起点为 100 至 360 的整数毫秒，限制与深度相同。乐句内每个符合条件的元音都使用该设置覆盖声部默认值。调制在指定时刻后一帧首次非零。PCM Δ 表示与零深度波形的首次差异。350 毫秒元音、手绘曲线、停顿与后续音节均未改变。短元音先于音符结束并使用 --nucleus-vibrato。

速度可设置为 4–7 Hz，限制与深度相同。上面两行分别用于两个声部。未指定时继承声部或引擎的默认速度。二重唱使用 25 毫秒窗口估计音高并测量向上过零周期。调整深度或速度时重建主声部，复用低声部。随后将 MIDI 69 改为 71，从第 156000 帧恢复合成，替换 [202560, 300480)。两声部及混音均与完整合成一致。

按声部内不同的歌词乐句 ID 重复设置自动颤音深度，范围为 0–100%。需要 --vibrato，不能同时使用 --vibrato-join。未指定的乐句继承声部设置，未知 ID 在合成时拒绝。元音开始后 550 至 1420 毫秒，每隔 10 毫秒用 30 毫秒窗口估计周期。末行测量手绘音高曲线上的两个点。手绘和继承设置的乐句波形保持一致。添加 --gap-tail-shape 仅改变各 /o/ 最后 10 毫秒以内的波形。未验证听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
