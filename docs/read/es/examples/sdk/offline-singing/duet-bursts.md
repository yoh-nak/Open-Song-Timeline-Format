# OSTF 6.0.0 · offline-singing/0.2 · /k/ /t/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/duet-bursts.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/duet-bursts.md) [![Español](../../../../../images/nav/lang-es.svg)](duet-bursts.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/duet-bursts.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/duet-bursts.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_duet_bursts.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Score](harmony-phase.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_duet_bursts.py bursts-demo
python examples/sdk/offline-singing/duet_preview.py bursts-demo/compact --stop-bursts
~~~

~~~text
harmony.ostf · JA + ES · 120 → 100 → 80 BPM · start 21600 · 211680 frames at 48 kHz
relative frame       65761 /k/ か      165145 /t/ to      173665 /k/ ca
extended (dB)        −1.381 → 0.000   −1.500 → 0.000    −0.562 → 0.000
compact  (dB)        −1.290 → 0.000   −1.529 → 0.000    −0.612 → 0.000

closure ≥5 ms  | 0.5 ms rise · 4.5 ms hold | 3 ms fade | unchanged
extended.wav / compact.wav      original 4.41 s | 0.50 s | preview 4.41 s
*-detail.wav                    original 1.70 s | 0.50 s | preview 1.70 s
~~~

<a id="ja"></a>
## 日本語

二声の先行子音が同じ位置で重なると、破裂の瞬間だけ弱くなることがある。表は破裂後5ミリ秒のミックスのパワーを、各声部を半分の音量にしたときのパワーの和と比較した値。0 dBはその基準と同じ強さを示す。主声ごとに6か所のうち3か所を補正し、ほかのサンプルは元のミックスと一致した。時刻は出力先頭からのフレーム数。比較用WAVは全体のRMSをそろえ、元の音、補正後の順で収録した。歌詞の聞き取りやすさと自然さは未試聴。

<a id="en"></a>
## English

Use a new demo directory. The second command reads two verified offline-mix/1 stems and writes bursts.wav alongside mix.wav. This optional preview runs separately from --vowels-only and --phrase-ends. Unsupported or mismatched stops stay dry. Invalid receipts or clocks raise ValueError. No score, request, stem, checkpoint or SDK change.

Both voices must have the same explicit, supported IPA /k/ or /t/ gate ending on a note with a supported vowel. After at least 240 samples within ±64 PCM16 units, detected releases must agree within 24 frames. For the first 240 frames, compare mean-mix power to (left power + right power)/4. Correct losses over 0.5 dB only when each RMS is at least 100 and the mix has nonzero energy. Taper the correction within 384 frames, capped at 2 dB and available headroom. The table rounds deviations to 0.001 dB. RMS matching applies only to comparison WAVs. The final lower note edit matched a full render. Listening, other languages, external engines and real-time use remain untested.

<a id="es"></a>
## Español

En dos voces con /k/ o /t/ anticipadas y coincidentes, la mezcla puede perder energía durante la explosión. La tabla compara los primeros 5 ms con la suma de potencias de las voces a media amplitud. Las posiciones son relativas al inicio del audio. Se corrigieron tres de seis casos por voz principal, con un límite de 2 dB. Las comparaciones tienen el mismo nivel RMS y presentan primero el original. Quedan pendientes las pruebas de escucha y de tiempo real.

<a id="zh"></a>
## 简体中文

两声部的先行辅音 /k/ 或 /t/ 同时释放时，混音中的爆破声可能减弱。表中以两声部振幅各减半后的功率之和为基准，比较释放后 5 毫秒的功率。帧位置相对于输出起点。每种主唱的六处中有三处得到补偿，增益上限为 2 dB。对比音频先播放原版，再播放调整版，两段均方根电平一致。尚未验证听感、歌词清晰度和实时性能。
