# OSTF 6.0.0 · offline-singing/0.2 · --reattack-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/reattack-support.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/reattack-support.md) [![Español](../../../../../images/nav/lang-es.svg)](reattack-support.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/reattack-support.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/reattack-support.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[音程を変える再発音 / Sliding reattack / Reataque con deslizamiento / 滑音与重新起音](reattack-slide-support.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_reattack_support.py) · [Mapping](../../../../../../examples/sdk/offline-singing/mixed_entries.py) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_reattack_support.py mapped-demo
~~~

~~~text
mixed.ostf · す / ah / sí / 雨 / est · 48 kHz mono PCM16 · [21000,252480)
compact · ja ɯ→u · en ɑ→a · es i→i · zh y→i · fr ɛ→e
compare.wav    compact off 4.8225 s | silence 0.5 s | compact on 4.8225 s
switch.wav     extended    4.8225 s | silence 0.5 s | compact on 4.8225 s
focus.wav      compact off 1.2500 s | silence 0.5 s | compact on 1.2500 s
               sí → 雨 at 0.500 s                     sí → 雨 at 2.250 s

frame 156000 · MIDI 79                   off           on
fundamental dip vs ±48 ms               30.18 dB      8.31 dB
RMS · 10 ms                            −25.76 dBFS  −21.88 dBFS
peak |Δ cents| on · 25 probes per window
−500…−260 ms            0…240 ms              500…740 ms
 22.49                  0.43                  22.27
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。focus.wav で「sí」と「雨」の境目を聴き比べてください。compact は中国語の /y/ を /i/ に近似します。後半は音高が一致する狭母音の共鳴を保ちながら、音量を下げて二つ目の音節を発音し直します。ビブラートも改めて立ち上げます。既定では無効で、--curve-join と --reattack による音節指定が必要です。

switch.wav の前半は /y/ を扱える extended です。比較音源は各組のRMSを合わせました。5言語のIPA付きスコアで時刻と歌詞を保持し、三境界での再開と半音編集の差分合成が全合成と一致しました。発音の正しさや自然さの聴取評価、自動読み付け、外部エンジン、変換、リアルタイムは未検証です。

<a id="en"></a>
## English

Use a new directory. Listen at the two “sí” to “雨” transitions in focus.wav. Compact approximates Mandarin /y/ with /i/. The second half keeps close-vowel resonance at equal pitch while retaining the dip for a separate attack and restarting vibrato. The option defaults off and needs --curve-join and a marked --reattack.

In switch.wav the first singer, extended, supports /y/. Each pair is RMS matched. This five-language IPA fixture preserved timing and lyrics. Three resumes and an incremental semitone edit matched full renders. Listening quality, pronunciation accuracy, automatic readings, external engines, conversion and real-time use remain untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Compara las transiciones de «sí» a «雨» en focus.wav. Compact aproxima la /y/ del mandarín con /i/. La segunda mitad conserva la resonancia de la vocal cerrada a igual altura, mantiene la bajada de volumen para separar las sílabas y reinicia el vibrato. La opción está desactivada por defecto y requiere --curve-join y una marca --reattack.

En switch.wav la primera voz, extended, admite /y/. Cada par tiene el mismo RMS. El ejemplo con IPA en cinco idiomas conservó tiempos y letra. Tres reanudaciones y una edición incremental de un semitono coincidieron con la síntesis completa. Quedan sin evaluar naturalidad, pronunciación, lectura automática, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。在 focus.wav 中对比两次从「sí」到「雨」的过渡。compact 用 /i/ 近似普通话的 /y/。后半段在音高相同的情况下保留闭元音共鸣，同时降低音量以区分音节，并重新引入颤音。此选项默认关闭，需要 --curve-join 和 --reattack 标记。

switch.wav 前半段使用支持 /y/ 的 extended。各组均匹配 RMS。五种语言的 IPA 示例保留了时间和歌词。三个边界的恢复合成和半音编辑后的增量合成均与完整合成一致。尚未评估听感、发音准确度、自动注音、外部引擎、格式转换和实时运行。
