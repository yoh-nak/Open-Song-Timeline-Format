# OSTF 6.0.0 · offline-singing/0.2 · まなびばで

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/manabi.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/manabi.md) [![Español](../../../../../images/nav/lang-es.svg)](manabi.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/manabi.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/manabi.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_manabi.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Voiced opening](b-opening.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_manabi.py manabi-demo
~~~

~~~text
manabi.ostf     ま      な      び      ば      で
IPA             ma      na      bi      ba      de
consonant       22600   34800   37700   43500   49800
vowel           24000   36000   42000   48000   54000
48 kHz · 120 → 60 BPM · PCM 22600 + 67400 + 480 tail
extended.wav / compact-wide.wav / duet.wav   A → 500 ms → B (equal RMS)

distance to held vowel · A → B
                      な /a/          び /i/          ば /a/
duration             35.42 ms        31.25 ms        37.50 ms
extended          0.1534 → 0.0375  0.1649 → 0.0360  0.0869 → 0.0200
compact-wide      0.1695 → 0.0496  0.0276 → 0.0121  0.1581 → 0.0978
~~~

<a id="ja"></a>
## 日本語

B は /b/ と /d/ の前で口を閉じ始めるタイミングを遅らせ、短い母音の響きを保つ。音素の開始と終了は変えない。比較用の別合成では次の子音を40 ms遅らせ、同じ音高で伸ばした母音を作った。表の値が小さいほど、その母音と倍音の分布が近い。歌詞の聞き取りやすさや自然さは未評価。

<a id="en"></a>
## English

B delays the tract transition without moving the IPA gates. Each reference resumes at the same vowel checkpoint and delays the next closure by 40 ms. Over the original vowel, compare unit-normalized Hann-windowed harmonic amplitudes by Euclidean distance, up to harmonic 18 or 3600 Hz, whichever comes first. Smaller means closer to the held vowel. No listener ratings.

--stop-vowel-core requires --bilabial-b, --alveolar-d or --velar-g. For contiguous uncurved IPA vowels before these enabled stops, shorten the transition toward 30% of the vowel while retaining at least 9 ms and 2.5 cycles if available. Gates of 60 ms or more are unchanged. The score uses /b/ and /d/. The /ɡ/ case is a renderer probe only. The engine ID changes. No new lookahead, state fields or score migration.

<a id="es"></a>
## Español

B retrasa la transición hacia /b/ y /d/ sin mover los límites de los fonemas. Para la referencia se alarga cada vocal 40 ms a la misma altura. Una distancia menor indica mayor semejanza entre las amplitudes armónicas de la vocal breve y la sostenida. No se ha evaluado la inteligibilidad ni la naturalidad.

<a id="zh"></a>
## 简体中文

B 延迟了向 /b/ 和 /d/ 过渡的起点，音素时刻不变。参考音在相同音高下将元音延长 40 ms。表中数值越小，短元音的谐波幅度分布就越接近延长的元音。尚未进行歌词清晰度和自然度的听感评估。
