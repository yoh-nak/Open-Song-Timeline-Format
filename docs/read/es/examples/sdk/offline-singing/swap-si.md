# offline-singing/0.2 · swap_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/swap-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/swap-si.md) [![Español](../../../../../images/nav/lang-es.svg)](swap-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/swap-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/swap-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/cross_s.py) · [Monitor](../../../../../../examples/sdk/offline-singing/swap_si.py) · [Verification](../../../../../../examples/sdk/offline-singing/check_swap_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/swap_si.py" comparison
python -B -X utf8 "$d/check_swap_si.py" comparison
python -B -X utf8 "$d/check_cross_s.py" comparison/original
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
comparison/{original,reverse}/
direct.wav → joined.wav    RMS 2048 ±0.1
mix.wav → monitor.wav      [28800,191280)     bridges.json
                        compact stem RMS ±0.5 ms      first 5 ms of /i/
original  voice.lower   180–454 → 599–749             6341–10292 → 5649–6831
reverse   voice.lead    247–458 → 608–856             4413–9731 → 4430–6365
~~~

## ja

[短い母音](register-si.md#ja)

[二声の接続](cross-s.md#ja)で合成処理の割り当てを入れ替えます。各フォルダー内の direct.wav と joined.wav を聴き比べてください。連続する IPA /si/ で境界の1 msのRMSが直前の摩擦音の35%未満の場合などに、4〜10 kHzの摩擦音を短く重ね、強い母音の出だしを和らげます。処理範囲は境界の2 ms前から12 ms後までです。元の声部と発音時刻を保持します。

表は補正対象の声部単独の値です。20か所中10か所を処理し、両方でコーラスの100800フレームからの再合成が全体合成と一致しました。日本語 /ɯ/ は compact で /u/ に近似します。共通コードを使う参照実装での測定です。聴感、言語別の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Short notes](register-si.md#en)

Swap the [two routes](cross-s.md#en). Compare direct.wav and joined.wav within each folder. For eligible contiguous IPA /si/ with 1 ms boundary RMS below 35% of preceding friction, blend a short 4–10 kHz tail and ease strong vowel attacks. Only the monitor changes from 2 ms before to 12 ms after the boundary. Original stems and clocks remain intact.

The table measures the affected stem alone. Ten of 20 boundaries changed. Both backing resumes at frame 100800 matched full synthesis. Compact approximates Japanese /ɯ/ as /u/. The reference processes share code. Listening, intelligibility by language, third-party products, DAWs and real-time operation remain untested.

## es

[Notas cortas](register-si.md#es)

Invierta las [dos rutas](cross-s.md#es). Compare direct.wav y joined.wav en cada carpeta. En /si/ contiguas aptas con RMS de 1 ms inferior al 35% de la fricción previa, se añade una cola breve de 4 a 10 kHz y se suavizan los ataques fuertes. Solo cambia la mezcla de escucha entre 2 ms antes y 12 ms después. Se conservan las pistas y los tiempos.

La tabla mide la voz procesada. Cambiaron 10 de 20 transiciones. Ambas reanudaciones en el cuadro 100800 coincidieron con la síntesis completa. Compact aproxima /ɯ/ japonesa con /u/. Los procesos comparten código. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[短音符](register-si.md#zh)

交换[两条路由](cross-s.md#zh)。在每个目录内比较 direct.wav 和 joined.wav。符合条件的连续 IPA /si/ 若边界1毫秒的 RMS 低于前段摩擦音的35%，则叠加短暂的4至10 kHz摩擦音尾部，并减弱过强的元音起音。仅在边界前2毫秒至后12毫秒内调整监听混音，保留原声部和时间。

表中数值仅针对处理的声部。20处中处理了10处，两次从第100800帧恢复的和声均与完整合成一致。Compact 将日语 /ɯ/ 近似为 /u/。两个参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
