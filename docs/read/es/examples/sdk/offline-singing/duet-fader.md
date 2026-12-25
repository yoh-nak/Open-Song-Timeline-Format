# offline-singing/0.2 · duet_fader.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/duet-fader.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/duet-fader.md) [![Español](../../../../../images/nav/lang-es.svg)](duet-fader.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/duet-fader.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/duet-fader.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[PCM](../../../../../../examples/sdk/offline-singing/duet_fader.py) · [Test](../../../../../../examples/sdk/offline-singing/check_duet_fader.py) · [Input](duet-vowel-gain.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/sustain_preview.py" sustain
python -B -X utf8 "$d/check_sustain_preview.py" sustain
python -B -X utf8 "$d/duet_vowel_gain.py" sustain
python -B -X utf8 "$d/duet_fader.py" sustain
python -B -X utf8 "$d/check_duet_fader.py" sustain
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz s16 mono
sustain/{A,B}/{leveled,focused}.wav · 248019 frames · RMS 2048 ± 0.1
A = extended lead + compact lower    B = compact lead + extended lower
lead RMS − lower RMS (dB)       300–500 ms from each onset
A leveled        −2.17    +0.75    −6.31    −5.54    +0.31
B leveled        −1.24    −1.26    −6.55    −4.89    +1.65
A/B focused      +2.00    +2.00    +2.00    +2.00    +2.00
220–270 / 520–570 ms     A +1.36…+2.38    B +1.30…+2.27
~~~

## ja

[/s/ から /i/ への移行](duet-si.md#ja)

[入力](duet-vowel-gain.md#ja)の母音補正後に下声だけを最大9 dB下げ、200 msで滑らかにつなぎます。休符では等倍に戻します。両声部の開始と終了が一致する600 ms以上の音符専用で、1フレームずれると拒否します。全体合成と差分合成後の全声部から同じカーブを得ました。強弱を付ける前に一度決めたカーブを固定し、後から下声に加えた±3 dBは10区間で誤差0.002 dB未満でした。元の録音に含まれる強弱は補正の影響を受けます。音量差は聞き取りやすさの評価ではありません。実機DAW、言語別の聴感、リアルタイム動作は未検証です。

## en

[Transition into /i/](duet-si.md#en)

After [vowel leveling](duet-vowel-gain.md#en), attenuate only the lower voice by up to 9 dB with smooth 200 ms transitions and unity in rests. Requires shared gates of at least 600 ms. A one-frame offset fails. Full and assembled partial stems produced identical curves. Freeze the curve before adding dynamics. Later ±3 dB lower-voice moves were preserved within 0.002 dB across ten windows. Dynamics baked into calibration audio can change. RMS separation does not establish intelligibility. Listening by language, actual DAWs and real time remain untested.

## es

[Transición a /i/](duet-si.md#es)

Tras [nivelar las vocales](duet-vowel-gain.md#es), se atenúa solo la voz grave hasta 9 dB con transiciones suaves de 200 ms y ganancia unitaria en los silencios. Las notas deben coincidir en ambos extremos y durar al menos 600 ms. Se rechaza un desfase de una muestra. La síntesis completa y la parcial ensamblada dieron curvas idénticas. Al fijar la curva antes de añadir dinámica, los cambios posteriores de ±3 dB en la voz grave se conservaron con error inferior a 0,002 dB en diez intervalos. La dinámica grabada puede cambiar. La diferencia RMS no mide la inteligibilidad. Sin pruebas de escucha por idioma, DAW real ni tiempo real.

## zh

[过渡到 /i/](duet-si.md#zh)

[元音音量调整](duet-vowel-gain.md#zh)后，只衰减低声部，最多9 dB，平滑过渡200毫秒，休止时恢复单位增益。两声部音符起止须一致，时长至少600毫秒，偏移一帧即拒绝。完整合成与局部合成拼接后得到相同曲线。先固定曲线再添加强弱，十个区间内低声部后加的±3 dB变化误差均小于0.002 dB。原始录音中的力度可能受影响。RMS差值不能证明歌词清晰度。尚未验证各语言听感、真实DAW与实时运行。
