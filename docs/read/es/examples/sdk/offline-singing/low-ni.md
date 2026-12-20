# OSTF 6.0.0 · offline-singing/0.2 · --low-ni-opening

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/low-ni.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/low-ni.md) [![Español](../../../../../images/nav/lang-es.svg)](low-ni.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/low-ni.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/low-ni.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[「なみのね、me mece」の接続 / Japanese and Spanish releases / Enlaces en japonés y español / 日西混合发音](wave-release.md)

[Example](../../../../../../examples/sdk/offline-singing/check_low_ni.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score and timing](linked-nasals.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_low_ni.py low-demo
~~~

~~~text
low.ostf · 48 kHz · みみに、みみに · 120 → 100 BPM
lower E3    /n/ 64320                    /i/ 67200
before           |-----------|----28 ms----|
after            |------|------42.5 ms-----|
E3 period ≈ 291 frames · 5 ms = 240 frames
peak adjacent RMS step (dB)    full cycles, phase 0     fixed 5 ms
compact                        1.311 → 1.019            2.495 → 2.525
extended                       1.193 → 0.927            2.452 → 2.487

compact-lower.wav / compact-duet.wav / extended-lower.wav / extended-duet.wav
--ni-opening 1.16 s | silence 0.50 s | --ni-opening --low-ni-opening 1.16 s
/i/          0.95 s                                 2.61 s
~~~

<a id="ja"></a>
## 日本語

下声の最後の「に」を聴き比べる。新しい出力先で実行し、前後のRMSをそろえたWAVを使う。接続例の任意指定で --ni-opening が必要。移行はノート音高の7周期を目安に最長44ミリ秒、閉じた区間は16ミリ秒以上とした。第2倍音が鼻音の最低共振周波数を下回ると延長を減らす。

母音開始の2600フレーム前から1200フレーム後までに収まる声帯振動の周期を測った。D3、E3、F3、G3、A3の2プロファイルで、区切る位相を0、¼、½、¾周期と変えた全40通りで隣り合う周期の最大音量差が縮小した。E3の固定5ミリ秒窓では逆にわずかに増加した。C3、C4、42.5ミリ秒の鼻音、25セントのカーブではPCMは不変。E3の母音から再開したPCMと状態は全体合成に一致した。日本語のこの例のみ。聴感、他言語、リアルタイムは未検証。

<a id="en"></a>
## English

Compare the last ni in the lower part. Use a new directory for the RMS-matched pairs. This example option requires --ni-opening. It targets seven periods of the written pitch, capped at 44 ms with at least 16 ms closed. Extension tapers when the second harmonic falls below the lowest nasal resonance.

Measure complete glottal cycles within 2600 frames before and 1200 frames after vowel onset. At D3, E3, F3, G3 and A3, the largest adjacent cycle level step fell for both profiles at all four phase origins (0, ¼, ½, ¾). Fixed 5 ms steps increased slightly at E3. C3, C4, the 42.5 ms nasal and the 25-cent curve retained identical PCM. Resuming at E3 reproduced full PCM and states. Japanese fixture only. Listening, other languages and real time are untested.

<a id="es"></a>
## Español

Compara el último ni de la voz grave. Usa una carpeta nueva para los pares con RMS igualado. Esta opción requiere --ni-opening. Busca siete períodos de la nota con un máximo de 44 ms y al menos 16 ms de cierre. La extensión disminuye cuando el segundo armónico queda por debajo de la resonancia nasal más baja.

Se midieron ciclos glóticos completos desde 2600 tramas antes hasta 1200 después del inicio de la vocal. En re3, mi3, fa3, sol3 y la3 el máximo salto entre ciclos bajó en ambos perfiles con cuatro fases iniciales (0, ¼, ½, ¾). Con ventanas fijas de 5 ms aumentó ligeramente en mi3. Do3, do4, la nasal de 42,5 ms y la curva de 25 cents conservaron el PCM. La reanudación en mi3 reprodujo PCM y estados completos. Solo se midió este ejemplo japonés. Faltan escucha, otros idiomas y tiempo real.

<a id="zh"></a>
## 简体中文

比较低声部最后一个「に」。使用新目录输出整体 RMS 匹配的音频。此选项需要 --ni-opening。按音符音高的七个周期安排过渡，最长 44 毫秒，闭合至少 16 毫秒。第二谐波低于鼻音最低共振频率时缩短延长量。

测量元音开始前 2600 帧至开始后 1200 帧内的完整声门周期。D3、E3、F3、G3、A3 两种配置在四种起始相位（0、¼、½、¾）下的相邻周期最大音量差均减小。固定 5 毫秒窗口下 E3 的差值略有增加。C3、C4、42.5 毫秒鼻音和 25 音分曲线的 PCM 不变。从 E3 元音恢复的 PCM 和状态与完整合成一致。仅测量本日语示例，听感、其他语言和实时性能尚未验证。
