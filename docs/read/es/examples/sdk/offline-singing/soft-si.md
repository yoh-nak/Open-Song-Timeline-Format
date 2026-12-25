# offline-singing/0.2 · soft_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/soft-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/soft-si.md) [![Español](../../../../../images/nav/lang-es.svg)](soft-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/soft-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/soft-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host and score](../../../../../../examples/sdk/offline-singing/soft_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_soft_si.py) · [Vowel gain](../../../../../../examples/sdk/offline-singing/support_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/soft_si.py" soft
python -B -X utf8 "$d/check_soft_si.py" soft
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
soft/{original,reverse}/vowels.wav → syllables.wav   RMS 2048 ±0.1
linked.wav [28800,191280)   dynamics.json   mixRanges [start,end)
absolute frames     96720     97200        100800       101280
tempo (BPM)                  100              | 80
IPA                  /i/       |    /s/       |     /i/
lead dB              −6            −6.3             −9
lower dB             −6            −4.2             −6
mix RMS change [97680,100320)   original −4.947 dB   reverse −5.318 dB
first changed frame             original 96587       reverse 96589
~~~

## ja

[子音の強弱](adaptive-si.md#ja)

[母音の強弱](intent-si.md#ja)を先行する /s/ にも反映する試聴例です。スペイン語の /si/ で同じノートと歌詞単位に結び付いた30 ms以上の /s/ が /i/ に接するとき、子音中央の減衰量を母音のdB指定の70%に設定します。隣接する弱い母音があればその末尾から移行します。なければ子音の先頭から10 msかけて変化させます。両方式とも声部の音量調整後に重なる子音を再処理します。

表は音量合わせ前の値です。ミキサーが前後を参照するため、更新には声部の開始時刻より早く変化し得る mixRanges を使います。差のない区間が480フレーム以下ならまとめます。2通りでコーラスを100800フレームから再合成し、全体合成と一致しました。母音中央の推定音程も両方式で一致しました。70%は試聴用の選択です。共通コードを使う参照実装で、聴感、言語別の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Adaptive /s/](adaptive-si.md#en)

Extend [vowel dynamics](intent-si.md#en) to an adjacent Spanish IPA /s/ of at least 30 ms sharing the /i/ note and lyric unit. The friction core uses 70% of the vowel attenuation in dB. Transition from the preceding soft vowel if contiguous, otherwise fade in over 10 ms. Both comparisons recompute overlapping sibilant control after stem gain.

Measurements precede listening normalization. Use mixRanges because context analysis can affect earlier samples. Unchanged gaps up to 480 frames are merged. Both backing resumes at frame 100800 matched full synthesis. Center vowel pitch estimates matched across treatments. The 70% setting is experimental. The reference processes share code. Listening, intelligibility by language, third-party products, DAWs and real-time use remain untested.

## es

[/s/ adaptable](adaptive-si.md#es)

Aplique la [dinámica vocal](intent-si.md#es) a una /s/ española contigua de al menos 30 ms con la misma nota y unidad de letra que /i/. La fricción central recibe el 70% de la atenuación en dB. Se parte de la vocal suave contigua o se entra en 10 ms. Ambas variantes recalculan la sibilancia tras ajustar las voces.

Las medidas preceden al ajuste de escucha. Use mixRanges porque el análisis puede afectar muestras anteriores. Se unen huecos sin cambios de hasta 480 cuadros. Ambas reanudaciones en el cuadro 100800 coincidieron con la síntesis completa. El tono central estimado coincidió entre variantes. El 70% es experimental. Los procesos comparten código. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[辅音力度](adaptive-si.md#zh)

将[元音力度](intent-si.md#zh)扩展到与 /i/ 相邻、同一音符及歌词单元且至少30毫秒的西班牙语 /s/。摩擦音中央采用元音分贝衰减量的70%。从相邻弱元音末尾过渡，否则在起始10毫秒内渐入。两种处理均在声部增益调整后重新计算重叠齿音。

表中数值在试听音量匹配前测量。分析可能影响更早的采样，更新时使用 mixRanges。合并不超过480帧的未变化间隔。两次从第100800帧恢复的和声均与完整合成一致。两种处理的元音中点音高估计一致。70%为试验值。两个参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
