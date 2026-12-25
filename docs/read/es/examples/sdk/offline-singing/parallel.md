# offline-singing/0.2 · parallel_vowels.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/parallel.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/parallel.md) [![Español](../../../../../images/nav/lang-es.svg)](parallel.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/parallel.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/parallel.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_parallel_vowels.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [DSP](../../../../../../examples/sdk/offline-singing/continuous.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/approach_preview.py" audition
python -B -X utf8 "$d/check_parallel_vowels.py" audition
python -B -X utf8 "$d/negotiate.py" --strict audition/preview.ostf denied python "$d/parallel_vowels.py" --singer compact
# exit 2 · unsupported-phoneme · 2 voices · 8 events
python -B -X utf8 "$d/negotiate.py" --strict --ipa-map audition/parallel/map.json --mix audition/preview.ostf approved python "$d/parallel_vowels.py" --singer compact
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48000 Hz mono s16le · tail 480 frames
formants-{compact,extended}-parallel/1 · formant-state-le/1+vowel-blend/1
frame 87491 · lower · |F0(+20 ms) − F0(−11 ms)| cents
                  wideband           low pass         peak Δ RMS (10 ms)
extended          113.46 → 23.10     65.42 → 27.54      +3.22 dB
compact            98.57 → 20.40     47.11 → 25.09      +3.11 dB
audition/parallel/ · {A,B}-{sweep,parallel}.wav · 148584 frames · RMS 2048 ± 0.1
A = compact lead + extended lower    B = extended lead + compact lower
~~~

## ja

[短い母音の比較](brief.md#ja)

[同じ試聴スコア](approach.md#ja)で、母音の共鳴周波数を動かす従来版と、前後の母音を別々に響かせて混ぜる選択式の処理を比べます。先読みは30から48ミリ秒に変わります。短い母音では混合が無効になる場合があります。compact の置換は生成された map.json を確認して明示的に指定します。既存の保存音声や再開状態とは別の処理です。

4本で差分合成と全体合成のPCMが一致し、音素境界の発振位相は従来版と同じでした。表は下声の上昇前後2点の推定音程差です。全体の実効値をそろえた試聴版にも局所的な音量差があります。聴感、言語別の明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Brief vowels](brief.md#en)

Compare the [same preview score](approach.md#en) with moving resonances or an optional blend of two vowel filters. Lookahead changes from 30 to 48 ms. Short vowels may skip blending. Review and explicitly supply the generated map.json for compact. Keep stored audio and resume states separate between profiles.

Four partial renders matched full PCM. Oscillator phase matched the original at phoneme boundaries. The table compares two F0 estimates around one lower rise. Local level differences remain despite matched overall RMS. Listening, language intelligibility, DAWs and real-time use remain untested.

## es

[Vocales breves](brief.md#es)

Compare la [misma pista de prueba](approach.md#es) con resonancias móviles o mezcla opcional de dos filtros vocálicos. La anticipación pasa de 30 a 48 ms. Las vocales cortas pueden omitir la mezcla. Revise y proporcione expresamente map.json para compact. Mantenga separados el audio y los estados de cada perfil.

Cuatro síntesis parciales coincidieron con el PCM completo. La fase del oscilador coincidió en los límites fonéticos. La tabla compara dos estimaciones de F0 de una subida inferior. Persisten diferencias locales de nivel pese al ajuste RMS global. Sin evaluar escucha, inteligibilidad por idioma, DAW ni tiempo real.

## zh

[短元音](brief.md#zh)

对[同一试听文件](approach.md#zh)比较移动共振峰和可选的双元音滤波器混合处理。前瞻由30变为48毫秒。短元音可能跳过混合。使用 compact 时请核对并明确提供生成的 map.json。不同配置的音频和恢复状态应分开保存。

四份局部合成 PCM 与完整合成一致，音素边界的振荡器相位与原版相同。表中比较下声部一次上行前后两个时点的基频估计值。整体 RMS 匹配后仍有局部音量差。尚未评估听感、各语言清晰度、实际 DAW 和实时运行。
