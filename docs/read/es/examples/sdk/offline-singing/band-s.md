# offline-singing/0.2 · band_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/band-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/band-s.md) [![Español](../../../../../images/nav/lang-es.svg)](band-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/band-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/band-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/band_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_band_s.py) · [DFT](../../../../../../examples/sdk/offline-singing/measure_band_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/band_s.py" timbre
python -B -X utf8 "$d/short_s.py" edges
python -B -X utf8 "$d/check_band_s.py" timbre edges
python -B -X utf8 "$d/measure_band_s.py" timbre
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
timbre/{57,69}/{eau,uoe}/{original,reverse}/{0,-9,-18}/
joined.wav → inside.wav / band.wav · RMS 2048 · band.json
/se sa su/ or /su so se/ · 6.25 ms /s/ ending 2.350 and 2.450 s
MIDI n, n−2, n · 24 mixes + 24 earlier mixes · 16 full/resumed pairs

|Δ relative band level| vs joined (dB)     inside → band
Hz          MIDI n     phones    mean             max
4000–10000  57/69        21      0.219 → 0.126    0.569 → 0.360
4000–10000  81           12      0.173 → 0.094    0.395 → 0.230
5000–9000   57/69        21      0.182 → 0.113    0.467 → 0.540
~~~

## ja

[2帯域の補正](dual-s.md#ja)

新規出力先で[短い子音](short-s.md#ja)と比較。補正量の誤差を優先し、0.001 dB以内を同等として、合唱の子音全体に対する4〜10 kHz帯の割合が元に近いフェードを選ぶ。40フレームの候補は最初と最後の8フレームで変化速度を滑らかに調整する。補正は最大3 dB。音量をそろえる前の子音外PCMは保持した。

全33か所で40フレームが選ばれ、固定40フレームに対する利点は未確認。選択に使わない5〜9 kHz帯を試聴WAVの矩形窓DFTで測ると、18か所で差が縮まり3か所で拡大。共通コードの2声例。自然さ、明瞭さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Dual band](dual-s.md#en)

Compare [short consonants](short-s.md#en) in fresh directories. Prioritize gain accuracy, treating errors within 0.001 dB as equal. Then minimize the change in the 4–10 kHz share of the whole mixed consonant. The 40-frame candidate eases the gain slope over the first and last eight frames. Boost is capped at 3 dB. Outside-phone PCM stayed intact before monitor gain.

All 33 corrections chose 40 frames. No advantage over fixed 40 frames was shown. A separate rectangular-window DFT of monitor WAVs at 5–9 kHz found 18 smaller deviations and three larger ones. Shared two-voice code. Naturalness, intelligibility, general language support, DAWs and real time untested.

## es

[Dos bandas](dual-s.md#es)

Compare [consonantes breves](short-s.md#es) en carpetas nuevas. Se prioriza la precisión de la ganancia, considerando equivalentes los errores de hasta 0,001 dB. Después se minimiza el cambio de la proporción de 4–10 kHz en la consonante mezclada. La rampa de 40 muestras suaviza la pendiente en las ocho primeras y últimas. Máximo 3 dB. Se conserva el PCM exterior antes de normalizar.

Los 33 ajustes eligieron 40 muestras. No se demostró ventaja frente a usar siempre 40. Una DFT independiente con ventana rectangular de los WAV a 5–9 kHz mostró 18 desviaciones menores y tres mayores. Dos voces con código común. Sin evaluar naturalidad, inteligibilidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[双频段](dual-s.md#zh)

在新目录中比较[短辅音](short-s.md#zh)。优先保证增益精度，将 0.001 dB 以内的误差视为相同，再尽量减少混音辅音中 4–10 kHz 占比的变化。40 帧方案在首尾各 8 帧平滑改变增益斜率。增益不超过 3 dB，统一试听音量前保留音素外 PCM。

33 处均选用 40 帧，未证实优于固定 40 帧。另用矩形窗 DFT 测量试听 WAV 的 5–9 kHz 频段，18 处偏差减小，3 处增大。两个声部共用代码。未评估自然度、清晰度、通用语言支持、实际 DAW 或实时性能。
