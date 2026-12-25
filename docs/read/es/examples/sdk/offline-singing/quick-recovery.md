# sí 雨 y · offline-singing/0.2 · --quick-recovery

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/quick-recovery.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/quick-recovery.md) [![Español](../../../../../images/nav/lang-es.svg)](quick-recovery.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/quick-recovery.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/quick-recovery.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/check_reattack_core.py) · [Test](../../../../../../examples/sdk/offline-singing/check_quick_recovery.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_quick_recovery.py recovery-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · recovery-test/compare.html
                         short vowel      /i/ start       max fall (dB)
extended /i y i/   100    42.50 ms         113640          1.321 → 1.026
                    90    45.83 ms         113800          1.003 → 0.659
compact  /i i i/   100    42.50 ms         113640          0.981 → 0.684
                    90    45.83 ms         113800          0.912 → 0.758
~~~

## ja

[短い母音の音量補正](quick-level.md#ja) に `--quick-recovery` を加えます。`--quick-level` が必須です。軽く歌い直す指定で、60 ms未満の母音から60 msを超える母音に移るとき、後続母音の最初の32 msを読み、局所的に強い部分を最大1.6 dB抑えます。別のエンジンIDで先読みは1536フレーム増えます。既定の出音と状態形式v3は維持します。

表は後続母音の4〜20 msから1 ms刻みで測った4 ms RMSが、その後8 ms以内に下がる最大幅です。先頭28 ms以外のPCM、途中再開12件、テンポ編集後の2声部とミックスは各対照と一致しました。音量を合わせた比較試聴は未評価です。実DAW、リアルタイム、各言語の聞き取りは未検証です。

## en

Add `--quick-recovery` to the required [--quick-level](quick-level.md#en). On marked light reattacks from a vowel under 60 ms into one over 60 ms, inspect its first 32 ms and reduce early peaks by up to 1.6 dB. A distinct engine ID adds 1536 lookahead frames. Defaults and v3 state stay unchanged.

The table shows the largest fall within 8 ms in 4 ms RMS sampled every millisecond starting 4–20 ms into the last vowel. PCM outside its first 28 ms, 12 resumes and both edited stems and mix matched their controls. Matched listening, language intelligibility, DAW and real-time use remain untested.

## es

Añada `--quick-recovery` a [--quick-level](quick-level.md#es), obligatorio. En un ataque suave marcado de una vocal de menos de 60 ms a otra de más de 60 ms, se leen los primeros 32 ms y se atenúan los picos hasta 1,6 dB. Otro ID de motor añade 1536 cuadros de anticipación. Se conservan el estado v3 y los valores predeterminados.

La tabla mide la caída máxima en 8 ms del RMS de 4 ms cada milisegundo desde los 4–20 ms de la última vocal. Coincidieron el PCM fuera de los primeros 28 ms, 12 reanudaciones, ambas voces editadas y la mezcla con sus controles. Faltan pruebas de escucha nivelada, inteligibilidad, DAW y tiempo real.

## zh

在必需的 [--quick-level](quick-level.md#zh) 上添加 `--quick-recovery`。当标记为轻起音的连接从不足60 ms的元音过渡到超过60 ms的元音时，读取后一个元音的前32 ms，局部峰值最多衰减1.6 dB。引擎ID改变，增加1536帧前瞻。默认输出和v3状态格式不变。

表中从最后一个元音的第4至20 ms每毫秒测量一次4 ms RMS，记录随后8 ms内的最大降幅。前28 ms之外的PCM、12次续算、变速后的两个声部和混音均与各自对照一致。尚未评估等响度试听、各语言可懂度、实际DAW及实时运行。
