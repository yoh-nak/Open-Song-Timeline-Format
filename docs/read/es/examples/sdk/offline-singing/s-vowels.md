# offline-singing/0.2 · s_vowels.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](s-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-vowels.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/s_vowels.py) · [Cycle blend](../../../../../../examples/sdk/offline-singing/bend_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_s_vowels.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/s_vowels.py" syllables
python -B -X utf8 "$d/check_s_vowels.py" syllables
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
あ sí え sa い se お so う su · 100 → 80 BPM · resume 100800
syllables/{original,reverse}/paired.ostf → prior.wav / syllables.wav
48000 Hz mono s16 [28800,191280) · RMS 2048 ±0.1 · syllables.json
IPA  blended   phase RMS (degrees)    mean |pitch − target| (cents)
sa     4/4       0.401 → 0.516            17.495 → 16.908
se     4/4       5.507 → 1.325            16.680 → 15.145
so     3/4       5.758 → 1.692            16.635 → 15.588
su     4/4       2.685 → 0.880            15.503 → 14.607
~~~

## ja

[母音順](rotate-s.md#ja)

[母音の強弱補正](contour-si.md#ja)を同じ歌詞単位の /s/ に続く /a e o u/ に広げた。先行子音を保持し、母音の最初の15 msだけを対象にする。5 msごとの実効値が元の声部から5%を超えて変わる場合は元に戻す。下声の /so/ 1音は entryLevel で見送り、候補の実効値を candidateRms に保存。冒頭10 msの実効値比は0.99882〜1.00008。

二声の配役を交換し、部分合成と全体のPCMが一致。表には見送りも含む。/sa/ 4音で位相差が増えた。18.75 ms地点を中心とする15 ms幅の推定で音程差が増えたのは1音。共通コードのオフライン例で、聴感、言語全般、実機DAW、リアルタイムは未評価。

## en

[Rotation](rotate-s.md#en)

Extend [onset shaping](contour-si.md#en) to /a e o u/ immediately after /s/ in the same lyric unit. Preserve the leading consonant and process only the first 15 ms of the vowel. Restore the stem if any 5 ms RMS differs by over 5%. One lower /so/ reverted with entryLevel and candidateRms. First 10 ms RMS ratios ranged from 0.99882 to 1.00008.

Swapped two parts and matched resumed to full PCM. Figures include the bypass. Phase deviation rose on all four /sa/ notes. Pitch deviation rose on one note using a 15 ms window centered at 18.75 ms. Shared offline code only. Listening, general language support, DAWs and real time untested.

## es

[Rotación](rotate-s.md#es)

El [ajuste inicial](contour-si.md#es) llega a /a e o u/ tras /s/ en la misma unidad de letra. Conserva la consonante y procesa solo los primeros 15 ms de la vocal. Si el RMS de algún tramo de 5 ms cambia más del 5%, recupera la señal original. Se restauró un /so/ grave con entryLevel y candidateRms. Razón RMS inicial de 10 ms entre 0,99882 y 1,00008.

Con dos voces intercambiadas coincidieron el PCM parcial y el completo. La tabla incluye la restauración. Aumentó la desviación de fase en los cuatro /sa/ y la de tono en una nota con ventana de 15 ms centrada en 18,75 ms. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[轮换](rotate-s.md#zh)

将[起音调整](contour-si.md#zh)扩展到同一歌词单元中紧随 /s/ 的 /a e o u/。保留先行辅音，只处理元音前 15 ms。任一 5 ms 区间的均方根变化超过 5% 时恢复原声部。下声部一个 /so/ 恢复原音，记录 entryLevel 和 candidateRms。前 10 ms 均方根比为 0.99882 至 1.00008。

交换双声部后局部与完整合成 PCM 一致。表格包含恢复原音的情况。四个 /sa/ 的相位偏差增大。以 18.75 ms 为中心、窗口宽 15 ms 时，一个音符的音高偏差增大。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
