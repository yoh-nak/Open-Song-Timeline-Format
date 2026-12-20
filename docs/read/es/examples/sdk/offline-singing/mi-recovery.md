# OSTF 6.0.0 · offline-singing/0.2 · --mi-recovery

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mi-recovery.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mi-recovery.md) [![Español](../../../../../images/nav/lang-es.svg)](mi-recovery.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mi-recovery.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mi-recovery.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[二行の歌唱 / Two sung lines / Dos frases cantadas / 两行演唱](phrase-v1.md)

[Example](../../../../../../examples/sdk/offline-singing/check_mi_recovery.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [me](me-recovery.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mi_recovery.py mi-demo
~~~

~~~text
--mi-recovery requires --nasal-m --nasal-reentry --mi-opening
mi.ostf · なみのね、me mece · 48 kHz · 21600 + 83000 frames + 480 tail
/m/ 29600 → 120 to 80 BPM at 30800 → /i/ 32600
RMS rise inside /m/ (10–25 to 40–55 ms)       /i/ PCM pitch (40–90 ms)
compact lead       6.251 → 4.780 dB              +0.023 cent
compact lower      3.950 → 3.070 dB              −0.039 cent
extended lead      5.140 → 3.669 dB              −0.019 cent
extended lower     4.155 → 3.085 dB              −0.060 cent

RMS matched WAVs       1.739 s      0.500 s      1.739 s
compact-lead.wav       off          silence      on
extended-lead.wav      off          silence      on
switch-duet.wav        compact ×2   silence      extended lead + compact lower
/m/                    0.167 s                   2.406 s
~~~

<a id="ja"></a>
## 日本語

新しいフォルダにスコアと試聴用WAVを出力する。主声の2本は「み」の出だしを比較する。短い休符の後、/m/ 内の音量上昇が3 dBを超えた分だけ既存の減衰を最大2 dB浅くする。mirecovery2 では45ミリ秒を超える短い子音にも最大1.2 dBの補助を使える。表は音量合わせ前の測定値。二声のWAVは両方とも補正を有効にし、後半だけ主声を切り替えた。下声は再利用し、切替後のミックスは全体合成に一致。聴感は未評価。

<a id="en"></a>
## English

The new folder contains the score and three WAVs. The lead pairs compare the onset of mi. After a short rest, the engine reduces existing attenuation by up to 2 dB for the part of the /m/ rise above 3 dB. With mirecovery2, short consonants above 45 ms can receive up to 1.2 dB of support. Measurements precede matching. Both duet halves enable recovery. Only the lead changes. Reusing the lower voice matched a fresh mix. Listening is pending.

<a id="es"></a>
## Español

La nueva carpeta contiene el archivo OSTF y tres WAV. Compare el inicio de «mi» en las voces principales. Tras una pausa breve, se reduce la atenuación hasta 2 dB según el exceso de subida sobre 3 dB en /m/. Con mirecovery2, las consonantes breves de más de 45 ms pueden recibir hasta 1,2 dB de apoyo. La tabla precede al ajuste de RMS. Ambas mitades del dúo usan la corrección. Solo cambia la voz principal. Reutilizar la voz grave dio la misma mezcla que la síntesis completa. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

新文件夹包含 OSTF 和三个 WAV 文件。主唱音频比较「み」的起音。短休止后，根据 /m/ 内音量上升超过 3 dB 的部分，将原有衰减减少最多 2 dB。mirecovery2 可为超过 45 毫秒的短辅音提供最多 1.2 dB 的补偿。表中数据在 RMS 匹配前测量。二声部音频前后均开启调整，只切换主唱。复用低声部得到的混音与完整合成一致。尚未进行听感评价。
