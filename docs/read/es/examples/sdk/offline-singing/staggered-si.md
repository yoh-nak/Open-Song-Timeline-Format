# offline-singing/0.2 · connected_mix.py --voice-ends

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/staggered-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/staggered-si.md) [![Español](../../../../../images/nav/lang-es.svg)](staggered-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/staggered-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/staggered-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score and host](../../../../../../examples/sdk/offline-singing/staggered_si.py) · [Mixer](../../../../../../examples/sdk/offline-singing/connected_mix.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_staggered_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/staggered_si.py" staggered
python -B -X utf8 "$d/connected_mix.py" staggered --voice-ends
python -B -X utf8 "$d/check_staggered_si.py" staggered
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · offline-mix/2
staggered/staggered.ostf   PPQ 960   100 → 80 BPM at frame 100800
absolute frames         origin   first note    body end    end incl. tail
lead                     28800        28800      190800        191280
lower                    28800        38400      166800        167280
lower rests              [93600,103200)   [118800,130050)
mix.wav                  28800 + 162480 frames · 48 kHz s16 mono
staggered/balance/{lead}-{lower}/{before,after}.wav   RMS 2048 ± 0.1
~~~

## ja

[重なる子音](paired-s.md#ja)

[2声ミックス](connected-mix.md#ja)で声部の終端が異なる場合は `--voice-ends` を指定します。スコアとPCM開始位置は共通です。下声の先頭200 msは無音で、主旋律の500 ms前に終わります。各声部の余韻480フレームを保持し、短い声部の後はゼロで埋め、除数2を維持します。補正は下声の音素が重なる部分だけに適用します。配置記録 placement.json の stems は声部ごとに本体と余韻込みの長さを示す参照例専用データです。

音程編集では下声を103200から再合成し、主旋律を再利用。4配役で全合成と一致しました。1 ms刻みの10 ms窓で最大音量低下が20箇所中11箇所で縮小、9箇所は差が0.001 dB以内でした。聴感、実機DAW、リアルタイム動作は未検証です。

## en

[Overlapping consonants](paired-s.md#en)

Use `--voice-ends` for [duets](connected-mix.md#en) with different ends. The score and PCM origin must match. Backing starts after 200 ms of silence and ends 500 ms early. Keep both 480-frame tails, pad after the shorter output and retain divisor two. Only overlapping backing phone spans receive correction. The example-only placement.json stems list gives body and total lengths.

Editing backing pitch resumed at 103200 and reused the lead. Four casts matched full renders. Peak adjacent 10 ms drops at 1 ms hops decreased at 11 of 20 entries and differed by at most 0.001 dB at nine. Listening, real DAWs and real time remain untested.

## es

[Consonantes superpuestas](paired-s.md#es)

Use `--voice-ends` para [dúos](connected-mix.md#es) con finales distintos. Deben coincidir el archivo de origen y el inicio PCM. La segunda voz entra tras 200 ms de silencio y termina 500 ms antes. Se conservan las colas de 480 muestras, se completa con ceros la pista corta y se mantiene el divisor dos. Solo se corrigen los intervalos con fonemas superpuestos. En el ejemplo, stems en placement.json indica la longitud del cuerpo y la total.

La edición de tono reanudó la segunda voz en 103200 y reutilizó la principal. Los cuatro repartos coincidieron con la síntesis completa. Con ventanas de 10 ms y paso de 1 ms, la caída máxima disminuyó en 11 de 20 entradas y cambió como máximo 0,001 dB en nueve. Sin evaluar escucha, DAW real ni tiempo real.

## zh

[重叠辅音](paired-s.md#zh)

[二重唱](connected-mix.md#zh)的声部结束位置不同时使用 `--voice-ends`。源文件和PCM起点须相同。低声部静音200毫秒后进入，提前500毫秒结束。保留各480帧尾音，短声部结束后补零，除数保持为2。只在低声部音素重叠时校正。示例专用 placement.json 的 stems 分别记录主体和含尾音的总长度。

修改低声部音高后从103200帧恢复并复用主旋律。四种分配均与完整合成一致。以1毫秒步长测量相邻10毫秒窗口，20处中11处最大降幅减小，9处差异不超过0.001 dB。尚未验证听感、真实DAW和实时运行。
