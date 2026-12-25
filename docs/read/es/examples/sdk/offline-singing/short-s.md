# offline-singing/0.2 · short_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-s.md) [![Español](../../../../../images/nav/lang-es.svg)](short-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/short_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_short_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/short_s.py" edges
python -B -X utf8 "$d/check_short_s.py" edges
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
edges/{8,16}/{24,80}/{original,reverse}/{0,-9,-18}/
joined.wav → supported.wav / inside.wav · RMS 2048 · inside.json
/so sa su/       o          s  a          s  u
WAV              2.250         2.350         2.450 s
ticks   /s/ ms   frames    changed samples outside /s/ vs joined (raw)
 8       6.25      300     5590 → 0
16      12.50      600     5516 → 0
24 mixes · 12 corrected phones · 8 full/resumed pairs
~~~

## ja

[子音の高域比](band-s.md#ja)

[3音節の補正](chain-s.md#ja)を短い /s/ で比較。新規出力先を指定する。supported は子音の前後各10 msまで補正し、inside は子音の内側だけで増幅する。上表は試験全体の合計。各試聴ファイルの音量をそろえる前に比較した。

両端を元の値に保ち、16回の二分探索で補正量を求める。上限は3 dBと16ビットの余裕。通常は75または96フレームで滑らかに変化させ、目標に届かないときだけ48フレームも試す。音節別の調整に対する低下は補正した12か所で約3 dB。共通コードの2声例。自然さ、聞き取りやすさ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Fricative balance](band-s.md#en)

Compare [three-syllable support](chain-s.md#en) on short /s/ sounds in a fresh directory. Supported extends 10 ms on each side. Inside applies gain only within the phone. The table counts samples across all tests before matching playback levels.

Keep both endpoints unchanged. Use 16 bisection steps with a 3 dB ceiling and s16 headroom. Try a 48-frame fade only when 75 or 96 frames miss the target. The 12 corrected phones measured about 3 dB below per-syllable processing. Two voices with shared code. Naturalness, intelligibility, general language support, DAWs and real time untested.

## es

[Balance espectral](band-s.md#es)

Compare el [ajuste de tres sílabas](chain-s.md#es) con /s/ breves en una carpeta nueva. Supported abarca 10 ms a cada lado. Inside solo amplifica dentro del fonema. La tabla suma las muestras de todas las pruebas antes de igualar los niveles de escucha.

Se conservan ambos extremos. Se usan 16 pasos de bisección con límite de 3 dB y margen s16. Solo se prueban 48 muestras si las rampas de 75 o 96 no alcanzan el objetivo. Los 12 fonemas corregidos quedaron unos 3 dB por debajo del ajuste por sílaba. Dos voces con código común. Sin evaluar naturalidad, inteligibilidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[辅音高频占比](band-s.md#zh)

在新目录中使用短 /s/ 比较[三音节补偿](chain-s.md#zh)。Supported 向两端各延伸 10 ms，Inside 仅在音素内部增加增益。表中合计所有测试在统一试听音量前发生变化的采样数。

保留两端采样值，采用 16 次二分搜索，增益受 3 dB 和 s16 余量限制。仅当 75 或 96 帧渐变未达到目标时尝试 48 帧。12 个补偿音素比逐音节处理低约 3 dB。两个声部共用代码。未评估自然度、清晰度、通用语言支持、实际 DAW 或实时性能。
