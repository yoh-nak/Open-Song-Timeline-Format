# OSTF 6.0.0 · offline-singing/0.2 · --short-hold-attack

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-hold.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-hold.md) [![Español](../../../../../images/nav/lang-es.svg)](short-hold.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-hold.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-hold.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[再発音の強さをそろえる / Even pulses / Pulsos uniformes / 均匀再起音](even-hold.md)

[Example](../../../../../../examples/sdk/offline-singing/check_short_hold.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--hold-attack](hold-attack.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_hold.py short-demo
~~~

~~~text
み /mi/ G4   48 kHz   start 21000   135000 + 480 frames
/m/ 21000 | /i/ 24000 | pulse 30000 | pulse 30000 + 25 × ticks | end 156000
--hold-attack vowel.1 --hold-attack vowel.2 --short-hold-attack

4 ms RMS change (dB)     compact             extended
ticks      ms           first   second      first   second
 96        50.00         0.00    0.00        0.00    0.00
120        62.50        −0.55   −0.54       −0.55   −0.55
144        75.00        −1.98   −1.98       −1.99   −1.98
168        87.50        −3.80   −3.77       −3.81   −3.78
191        99.48        −4.79   −4.72       −4.81   −4.75
192       100.00        −4.79   −4.74       −4.81   −4.75

compact.wav / extended.wav
0.00 s   62.5 | 75 | 87.5 ms     2.10 s silence     2.60 s   62.5 | 75 | 87.5 ms
         original                                             short pulses
~~~

<a id="ja"></a>
## 日本語

「み」の母音を同音高の3音に分け、中央の音の前後で軽く歌い直す。--hold-attack と併用する任意指定。隣り合う母音の短い方が50ミリ秒以下なら声を弱めず、100ミリ秒まで徐々に深く長く弱める。100ミリ秒以上は従来どおり。表は各境界直後の4ミリ秒を、弱めていない音声と比較した値。

新しい出力先で実行する。比較は全体のRMSをそろえ、各例の冒頭600ミリ秒を末尾10ミリ秒のフェード付きで収録。中間音声はメモリで処理する。75ミリ秒の両境界から再開したPCMと状態が全体合成に一致した。日本語「み」の主声のみ。聴感、他言語、リアルタイム動作は未検証。

<a id="en"></a>
## English

Split the vowel in み across three G4 notes and lightly articulate both ends of the middle note. This optional example flag requires --hold-attack. The shorter adjacent vowel controls the dip. At or below 50 ms there is no dip. Depth and duration grow smoothly to the original response at 100 ms and above. The table compares the first 4 ms at each boundary with unattenuated audio.

Use a new directory. Each RMS-matched pair contains 600 ms excerpts with a 10 ms exit fade. Intermediate audio stays in memory. At 75 ms, resuming at either boundary reproduced full PCM and checkpoints. Only the Japanese lead syllable み was tested. Listening quality, other languages and real time remain untested.

<a id="es"></a>
## Español

La vocal de み ocupa tres notas sol4. Se marcan ambos extremos de la nota central. La opción requiere --hold-attack. Si la vocal adyacente más corta dura 50 ms o menos, no se atenúa. La profundidad y duración aumentan hasta recuperar la respuesta original a los 100 ms. La tabla compara los primeros 4 ms de cada límite con la voz sin atenuar.

Usa una carpeta nueva. Los pares con RMS igualado incluyen fragmentos de 600 ms con fundido final de 10 ms. El audio intermedio queda en memoria. Con 75 ms, ambas reanudaciones reprodujeron el PCM y los estados completos. Solo se probó la voz principal japonesa en み. Faltan escucha, otros idiomas y tiempo real.

<a id="zh"></a>
## 简体中文

把「み」的元音分为三个 G4 音符，在中间音符两端轻轻重新起音。此选项需配合 --hold-attack。相邻元音中较短者不超过 50 毫秒时不衰减，随后逐渐增加衰减深度与时间，达到 100 毫秒时恢复原有处理。表中比较每个边界后 4 毫秒与未衰减声音的差值。

请使用新目录。比较音频整体 RMS 匹配，每段截取开头 600 毫秒，末尾淡出 10 毫秒。中间音频仅保存在内存中。中间音符为 75 毫秒时，从两个边界恢复的 PCM 和状态均与完整合成一致。仅测试日语主声部「み」，尚未验证听感、其他语言和实时性能。
