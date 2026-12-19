# OSTF 6.0.0 · offline-singing/0.2 · --reattack-core

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[同じ高さの三音節 / Equal pitches / Notas del mismo tono / 同音高音节](unison-core.md)

[Engine](continuous.py) · [Example](check_reattack_core.py) · [Short syllables](brief-reattack.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_reattack_core.py core-demo
~~~

~~~text
chain.ostf · す / ah / sí / 雨 / y · 48 kHz mono PCM16
frame        108000          111600          114600          118800
              | sí · 75 ms    | 雨 · 62.5 ms  | y · 87.5 ms   |
MIDI         75              68              75
extended.wav / compact.wav · RMS matched
0 s                  0.60 s       1.10 s                 1.70 s
| off                | silence    | on                   |
  0.30 s · 雨                       1.40 s · 雨

colour.wav · extended · same pitch treatment in both halves
0.30 s · 30 ms transition     1.40 s · 20.83 ms transition
5 probes at −8, −4, 0, +4, +8 ms · range (max − min)
H4/H6 · 20 ms Hann        4.37 → 0.23 dB
RMS   · 10 ms             1.04 → 0.40 dB

20 ms Hann · 5-cent grid · pitch error relative to MIDI 68 (cents)
ms from centre           −10    −6    0    +6   +10
extended off             +35   +15   +5   +25   +60
extended on                0     0    0     0   +10
compact off              +40   +15   +5   +25   +55
compact on                 0     0    0     0    +5
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定し、「sí」「雨」「y」の短い連続音を聴き比べてください。後半では中央の母音の少なくとも3分の1を指定音程に充てます。--brief-reattack と併用する任意の設定です。前後に明示的なスライドがある場合だけ中央の音程移動を縮め、音節境界での傾きを保ちます。ノートや音素の時刻は変えません。

colour.wav では音程の処理を固定し、中央の /y/ から次の /i/ へ響きが変わる時間だけを比較します。参照エンジンの repeatcore2 では異なる母音への移行を最後の3分の1以内に収めます。以前の repeatcore の合成結果は再利用しません。表は音色と音量の変動幅で、母音を聞き分けられるかは未評価です。

extended は /i y i/、compact は /i i i/ です。両歌手で二つの境界からの再開と三音目の半音編集が全合成に一致しました。表は5言語のIPA付き試験スコアの主声を測った結果です。聴感、発音精度、自動読み付け、外部接続、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Choose a new directory. Compare “sí”, “雨” and “y” in the two halves. The second reserves at least one third of the middle vowel for its written pitch. This optional setting requires --brief-reattack. Only a vowel between two explicit slides gets shorter pitch ramps, preserving the slope at both boundaries and the note and phoneme times.

In colour.wav both halves use the same pitch treatment. Listen for when /y/ changes to /i/. The repeatcore2 engine limits the transition to the final third and invalidates previous repeatcore renders. The ranges measure variation in colour and level. Perceptual vowel discrimination remains untested.

Extended uses /i y i/ and compact uses /i i i/. Both profiles matched full renders at two resumes and after an incremental semitone edit to the third note. The table measures the lead of a five-language IPA fixture. Listening, pronunciation accuracy, automatic readings, external engines, conversion and real-time use remain untested.

<a id="es"></a>
## Español

Elige una carpeta nueva. Compara «sí», «雨» e «y» en ambas mitades. La segunda reserva al menos un tercio de la vocal central para la altura escrita. Esta opción requiere --brief-reattack. Solo se acortan las transiciones de una vocal entre dos deslizamientos explícitos, manteniendo la pendiente en los límites y los tiempos de notas y fonemas.

En colour.wav ambas mitades usan el mismo tratamiento del tono. Escucha cuándo cambia /y/ a /i/. El motor repeatcore2 limita la transición al último tercio e invalida las síntesis de repeatcore. Los rangos miden la variación del timbre y del nivel. La discriminación auditiva de las vocales sigue sin evaluarse.

Extended usa /i y i/ y compact usa /i i i/. En ambas voces, dos reanudaciones y la edición incremental de un semitono en la tercera nota coincidieron con la síntesis completa. La tabla mide la voz principal de un ejemplo con IPA en cinco idiomas. Quedan sin evaluar escucha, pronunciación, lectura automática, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录，对比两段中连续的「sí」「雨」「y」。后半段为中间元音保留至少三分之一的时长来维持指定音高。此可选功能依赖 --brief-reattack。仅在元音前后均有明确滑音时缩短其音高过渡，保留边界处的斜率和音符、音素的时刻。

colour.wav 的两段使用相同的音高处理。请对比 /y/ 变为 /i/ 的时刻。repeatcore2 引擎将过渡限制在最后三分之一内，不复用原 repeatcore 合成结果。表中为音色与音量的变化范围，尚未评估听觉上的元音辨识度。

extended 使用 /i y i/，compact 使用 /i i i/。两位歌手在两个边界恢复合成及将第三音降低半音后的增量合成均与完整合成一致。表中数据来自五种语言 IPA 测试示例的主声部。尚未评估听感、发音准确度、自动注音、外部引擎、格式转换和实时运行。

## 片側の音程移行 / One moving interval / Un intervalo móvil / 单侧变音

[Example](check_single_slide.py) · [Engine](continuous.py) · repeatcore4

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_single_slide.py slide-demo
~~~

~~~text
in.ostf     sí 61 ↗ 雨 68 → y 68
out.ostf    sí 68 → 雨 68 ↘ y 61
in.wav / out.wav · RMS matched · 50 ms · extended
0.30 s · repeatcore3 control     1.40 s · repeatcore4
20 ms Hann · 5 cents · t = −10, −6, 0, +6, +10 ms
MIDI         max |cents| · 50 ms     62.5 ms
61 68 68                 85 → 25     45 →  0
75 68 68                 70 → 20     35 →  0
68 68 61                 75 → 25     55 → 10
68 68 75                 65 → 15     60 → 10
~~~

日本語 · 片側が同音でも、歌い直しに挟まれた母音の中央3分の1を本来の音程に保ちます。「雨」の中央付近で推定した音程と MIDI 68 の差の最大値です。旧キャッシュは無効です。自然さの聴感評価は未実施です。

English · With one level interval, the middle third between marked reattacks now holds the written pitch. Values are peak estimated deviations from MIDI 68 near the center of 雨. Old renders are invalidated. Naturalness awaits listening tests.

Español · Aunque dos notas sean iguales, el tercio central entre reataques mantiene el tono escrito. Se indica la desviación máxima estimada respecto a MIDI 68 cerca del centro de 雨. Se invalida la caché anterior. Falta evaluar la naturalidad de oído.

简体中文 · 即使一侧音高不变，两次标记的重新起音之间也会在中间三分之一保持原音高。表中为“雨”中心附近相对 MIDI 68 的最大估计偏差。旧缓存失效。尚未试听评估自然度。
