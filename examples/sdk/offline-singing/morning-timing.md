# offline-singing/0.2 · 青い朝 · morning_timing.py

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](morning_timing.py) · [Checks](check_morning_timing.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/blue_morning.py" morning
python -B -X utf8 "$d/morning_pitch.py" morning glide
python -B -X utf8 "$d/morning_timing.py" glide timing
python -B -X utf8 "$d/check_morning_timing.py" glide timing
python -B -X utf8 "$d/morning_timing.py" timing minimum --minimum
python -B -X utf8 "$d/check_morning_timing.py" timing minimum --minimum
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,500880) · 100 → 80 BPM · resume 172800
timing/{original,reverse}/compare.wav · RMS 2048 per take
0             9.835   10.335          20.170 s
| fixed.wav   | 0.5 s | timed.wav     |
timing/fixed.ostf → timing/timed.ostf
                       gate
half (ms) = 32 + 8 × |Δ MIDI| − 6 × sin²(π × phrase position)
Δ MIDI   n   half (ms)      mean |F0(+15 ms) − F0(−15 ms)| (cents)
  1      4   34.375–35                 26.96 →  33.35
  2     20   40.625–47.5              102.23 →  94.27
  3      8   50–55                    166.19 → 137.16
  4      2   59.375                   253.20 → 189.37

minimum/{original,reverse}/compare.wav
0             9.835   10.335          20.170 s
| timed.wav   | 0.5 s | minimum.wav   |
Δ MIDI   n   half (ms)      mean |F0(+15 ms) − F0(−15 ms)| (cents)
  1      4   45–46.875                 33.35 →  21.78
  2     20   45–47.5                   94.27 →  91.37
  3      8   50–55                    137.16 → 137.17
  4      2   59.375                   189.37 → 189.44
~~~

## ja

`--minimum` は片側44 ms以上になるよう4等分した区間を整数tickへ切り上げる。指定しない場合は従来通り。下声の半音上昇は3.900秒と14.235秒、主声の半音下降は7.575秒と17.910秒で比較できる。34か所中14か所で移行を延長。半音4か所すべてで変化幅が減少し、全体では8か所で増加。境界の平均絶対偏差は10.14 → 10.04セント、14か所で増加。両配役で途中合成と全体のPCMが一致。聴感は未評価。

[固定版](morning-pitch.md#ja)と新しい出力先を使用。4半音下降を8.325秒と18.660秒付近で比較。連続母音の移行を音程差が大きいほど長く、フレーズ中央ほど短くする。120 ms以上の休符で区切り、実時間で位置を計算。片側を4等分し各区間を整数tickに丸める。既存のカーブと音素は維持。

声部別の30 ms自己相関で測定。変化幅が増えたのは半音4か所と2半音1か所。境界での中間音程からの平均絶対偏差は11.15 → 10.14セント、34か所中11か所は増加。前後80 msの指定音程との差は最大0.019セント未満。両配役で途中合成と全体のPCMが一致。共通コード、手入力の日本語IPA、compactの /ɯ/ → /u/ 代替。聴感、明瞭さ、言語全般、実機DAW、リアルタイムは未評価。

## en

Optional `--minimum` rounds the 44 ms floor per side up to four equal whole-tick steps. Default timing is unchanged. Compare the lower semitone rise at 3.900 and 14.235 s and lead fall at 7.575 and 17.910 s. Fourteen of 34 transitions lengthened. All four semitone changes narrowed. Eight widths increased overall. Mean absolute midpoint error went from 10.14 to 10.04 cents, increasing at 14 gates. Both resumed casts matched full PCM. Listening pending.

Use the [fixed version](morning-pitch.md#en) and fresh directories. Compare the four-semitone descent near 8.325 and 18.660 s. Adjacent vowel transitions lengthen with interval size and shorten near phrase centers. Measure elapsed time between rests of at least 120 ms. Round each quarter of a half-transition to whole ticks. Preserve authored curves and phones.

Per-stem 30 ms autocorrelation showed wider changes at all four semitone moves and one whole tone. Mean absolute midpoint error at the gate went from 11.15 to 10.14 cents, increasing at 11 of 34 gates. Error at ±80 ms stayed below 0.019 cent. Both resumed casts matched full PCM. Shared code, manual Japanese IPA and compact /ɯ/ to /u/ substitution. Listening, clarity, general language support, DAWs and real time untested.

## es

La opción `--minimum` redondea hacia arriba el mínimo de 44 ms por lado en cuatro pasos iguales de ticks enteros. Sin cambios por defecto. Compare el ascenso de semitono de la voz grave en 3,900 y 14,235 s y el descenso principal en 7,575 y 17,910 s. Se alargaron 14 de 34 transiciones. Disminuyeron los cuatro cambios de semitono. En total aumentaron ocho cambios. El error absoluto medio del punto medio pasó de 10,14 a 10,04 cents y aumentó en 14 casos. Ambas síntesis parciales coincidieron con el PCM completo. Escucha pendiente.

Use la [versión fija](morning-pitch.md#es) y carpetas nuevas. Compare el descenso de cuatro semitonos en 8,325 y 18,660 s. Las transiciones entre vocales duran más en saltos grandes y menos en el centro de la frase. Se mide el tiempo entre pausas de al menos 120 ms y se redondea cada cuarto de cada lado a ticks enteros. Se conservan curvas originales y fonemas.

La autocorrelación de 30 ms por voz mostró aumentos en los cuatro saltos de semitono y en uno de tono entero. El error absoluto medio en el límite respecto al punto medio pasó de 11,15 a 10,14 cents y aumentó en 11 de 34 casos. Error inferior a 0,019 cents a ±80 ms. Ambas síntesis parciales coincidieron con el PCM completo. Código común, IPA japonés manual y sustitución de /ɯ/ por /u/ en compact. Sin evaluar escucha, claridad, idiomas en general, DAW ni tiempo real.

## zh

可选参数 `--minimum` 将每侧 44 ms 的下限按四个等长整数 tick 步长向上取整。默认行为保持不变。对比低声部半音上行（3.900 和 14.235 秒）及主声部半音下行（7.575 和 17.910 秒）。34 处中有 14 处延长，四处半音变化幅度均减小。总体有 8 处幅度增大。交界平均绝对偏差由 10.14 降至 10.04 音分，14 处增大。两种分配下续算与完整合成 PCM 一致。听感待评估。

使用[固定时长版](morning-pitch.md#zh)和新目录。对比 8.325 和 18.660 秒附近的四个半音下行。相邻元音的音程越大，过渡越长，越接近乐句中心则越短。按至少 120 ms 的停顿分句，根据实际时间计算位置。每侧四等分后分别取整到 tick。保留原有曲线和音素。

各声部用 30 ms 自相关测量。四处半音和一处全音的变化幅度增大。交界处与中间音高的平均绝对偏差由 11.15 降至 10.14 音分，34 处中有 11 处增大。前后 80 ms 的偏差均低于 0.019 音分。两种分配下续算与完整合成 PCM 一致。共用代码，手工标注日语 IPA，compact 将 /ɯ/ 映射为 /u/。未评估听感、清晰度、通用语言支持、实际 DAW 或实时性能。
