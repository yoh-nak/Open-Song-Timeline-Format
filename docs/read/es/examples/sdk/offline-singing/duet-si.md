# offline-singing/0.2 · duet_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/duet-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/duet-si.md) [![Español](../../../../../images/nav/lang-es.svg)](duet-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/duet-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/duet-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[PCM](../../../../../../examples/sdk/offline-singing/duet_si.py) · [Test](../../../../../../examples/sdk/offline-singing/check_duet_si.py) · [Input](duet-fader.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/sustain_preview.py" sustain
python -B -X utf8 "$d/check_sustain_preview.py" sustain
python -B -X utf8 "$d/duet_vowel_gain.py" sustain
python -B -X utf8 "$d/duet_fader.py" sustain
python -B -X utf8 "$d/duet_si.py" sustain
python -B -X utf8 "$d/check_duet_si.py" sustain
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz s16 mono
sustain/{A,B}/{focused,soft-si}.wav · 248019 frames · RMS 2048 ± 0.1
A = extended lead + compact lower    B = compact lead + extended lower
absolute frames   127385              129432          131832    132792   133032
lead              | /s/                 | ramp          | Hann 20 ms | fade | /i/
lower             | /a/ or /ɑ/                                              | /i/
WAV time          1.954 s               1.997 s         2.047 s             2.072 s
Δ dB (soft-si − focused)      2–4 kHz     4–6 kHz     6–10 kHz
lead before mix                −0.771      −1.705      −3.952
A WAV                          −0.253      −1.690      −3.953
B WAV                          −0.293      −1.699      −3.950
~~~

## ja

[外部エンジンでの /si/](engine-si.md#ja)

[2声の入力](duet-fader.md#ja)。同じ音符のIPA /s/ が /i/ に直接つながる場合に、主旋律の摩擦音の末尾最大75 msを対称5タップで滑らかにします。60 ms以下は対象外、90 msまで段階的に適用します。組み立て済みの声部を使い、母音、下声、先頭の /s/ はミックス前に保持。全体合成と差分合成で一致しました。2配役の同じ摩擦音を測定し、各母音の開始400 ms後も20 msずつ比較しました。聴感、言語別の明瞭度、実機DAW、リアルタイム動作は未検証です。

## en

[External engine /si/](engine-si.md#en)

[Duet input](duet-fader.md#en). Smooth up to the last 75 ms of lead IPA /s/ directly before /i/ on the same note with five symmetric taps. Skip durations up to 60 ms and increase the effect through 90 ms. Use assembled stems. Vowels, backing and initial /s/ are unchanged before mixing. Full and resumed results matched. Both casts share the measured friction source. The test also compares 20 ms starting 400 ms into each vowel. Listening, language intelligibility, actual DAWs and real time remain untested.

## es

[Motor externo /si/](engine-si.md#es)

[Entrada del dúo](duet-fader.md#es). Se suavizan hasta los últimos 75 ms de la /s/ IPA principal justo antes de /i/ en la misma nota con cinco coeficientes simétricos. Sin efecto hasta 60 ms, aumenta hasta 90 ms. Se usan pistas ensambladas. Las vocales, la voz grave y la /s/ inicial no cambian antes de mezclar. Coincidieron la síntesis completa y la parcial. Ambos repartos comparten la fuente de fricción medida. También se comparan 20 ms desde los 400 ms de cada vocal. Sin pruebas auditivas, de inteligibilidad por idioma, DAW real ni tiempo real.

## zh

[外部引擎 /si/](engine-si.md#zh)

[二重唱输入](duet-fader.md#zh)。同一音符的主旋律IPA /s/ 紧接 /i/ 时，使用对称五抽头滤波器平滑末尾最多75毫秒。时长不超过60毫秒时跳过，到90毫秒逐步增强。处理拼接完成的声部，混音前保留元音、低声部和开头的 /s/。全曲和局部合成结果一致。两种分工共用被测摩擦声源。另比较每个元音开始400毫秒后的20毫秒。尚未验证听感、各语言清晰度、真实DAW和实时运行。
