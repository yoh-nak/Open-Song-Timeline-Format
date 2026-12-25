# offline-singing/0.2 · --cycle-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cycle-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cycle-release.md) [![Español](../../../../../images/nav/lang-es.svg)](cycle-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cycle-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cycle-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host and test](../../../../../../examples/sdk/offline-singing/check_cycle_release.py) · [Range requests](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_cycle_release.py cycle-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · /i/ A3
E−2400        E−1920       E−1527       E−864       E         E+480
| reference   |              | revised     | base     | tail      |
3 → 15 dB below reference, ms         100 BPM       90 BPM edit
extended                            8.5 → 13.5      7.0 → 15.0
compact                             8.0 → 13.0      7.0 → 14.0
cycle-test/compare.html
~~~

## ja

[主旋律が先に終わる例](chain-exit.md#ja) の下声部で、長い母音がPCM本体の終端Eまで続く場合を扱います。`--cycle-release` は `--phrase-dynamics` が必須で、`--final-breath` と併用できません。既定は無効です。音符と同時に終わるピッチカーブなしの母音で、300〜500 msの長さに応じて減衰時間を18 msから最大7周期分（上限36 ms）まで延ばします。エンジンIDが変わります。

表はEの50〜40 ms前を基準に、5 ms RMSを0.5 ms刻みで測った最初のしきい値通過時刻の差です。テンポ変更は母音の前にあります。外部プロセスの末尾50 ms、途中再開の余韻、編集後の2声部とミックスは全曲合成と一致しました。比較試聴、各言語の明瞭度、実DAWとリアルタイムは未評価です。

## en

The lower voice in the [two-part example](chain-exit.md#en) holds a vowel to PCM body end E. Optional `--cycle-release` needs `--phrase-dynamics` and excludes `--final-breath`. It changes the engine ID. For a vowel ending with its note without an authored pitch curve, lengths from 300 to 500 ms progressively extend the 18 ms release toward seven cycles, capped at 36 ms.

The table compares first crossings using 5 ms RMS every 0.5 ms relative to 50–40 ms before E. Tempo edits precede the vowel. External final 50 ms excerpts, resumed tails, edited stems and mix matched full renders. Matched listening, intelligibility, DAW and real-time use remain untested.

## es

La voz grave del [ejemplo](chain-exit.md#es) sostiene la vocal hasta el fin E del PCM principal. La opción `--cycle-release` requiere `--phrase-dynamics`, excluye `--final-breath` y cambia el ID. Si la vocal termina con la nota sin curva de tono, entre 300 y 500 ms de duración se amplía la caída de 18 ms hasta siete ciclos, con límite de 36 ms.

Se miden los primeros cruces con RMS de 5 ms cada 0,5 ms respecto a 50–40 ms antes de E. El tempo cambia antes de la vocal. Coincidieron los últimos 50 ms externos, las colas reanudadas, las voces editadas y la mezcla con la síntesis completa. Faltan pruebas de escucha nivelada, inteligibilidad, DAW y tiempo real.

## zh

[双声部示例](chain-exit.md#zh)的低声部持续到PCM主体结束位置E。可选的 `--cycle-release` 需要 `--phrase-dynamics`，不能与 `--final-breath` 同用，引擎ID会变化。无音高曲线且与音符同时结束的元音，时长从300增至500 ms时，衰减从18 ms逐渐延长至最多七个周期，上限36 ms。

以E前50至40 ms为基准，每0.5 ms测量5 ms RMS，比较首次越过两个阈值的时间差。变速发生在元音之前。外部进程的末尾50 ms、续算尾音、编辑后的声部与混音均与完整合成一致。尚未评估等响度试听、语言清晰度、实际DAW及实时运行。
