# eau · offline-singing/0.2 · --cycle-release=vowel

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-release.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score and test](../../../../../../examples/sdk/offline-singing/check_vowel_release.py) · [External excerpts](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_vowel_release.py vowel-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · G4
E−50 ms                 E−14 ms       E−5 ms    E         E+10 ms
| reference 5 ms |       | gain ramp    | 5 ms | tail          |
                                  balanced → vowel (dB)
                                   extended        compact
/o/ 100 BPM                        25.52 → 23.77    26.58 → 24.10
/o/  90 BPM edit                   25.30 → 23.76    26.03 → 23.77
6 ms spread                         4.79 →  2.42     5.20 →  2.13
vowel-test/compare.html
~~~

## ja

[音域別の減衰](register-release.md#ja) の条件を引き継ぎ、別のエンジンIDで `--cycle-release=vowel` を選べます。語尾の母音が弱まりすぎる場合と響きが残る場合に、波形から補正量を決めます。250〜600 Hzの範囲内で、基準と末尾の5 ms RMSの差が23±0.75 dBを外れた分を最大2.5 dB補正します。終了14 ms前から利得を滑らかに変え、余韻まで保ちます。数値は試作の設定です。

上2行は「eau」の音量低下です。最下段は再開状態を固定し、最後の母音だけを変えた内部試験での最大値と最小値の差です。6 ms窓でExtendedは /a e i o u ɑ ɯ y/、Compactは /a e i o u/ を測定しました。外部プロセスの末尾50 ms、再開した余韻、編集後の両声部とミックスは全曲合成と一致しました。聴感、言語別の明瞭度、実DAWとリアルタイムは未評価です。

## en

With the [register release](register-release.md#en) prerequisites, select `--cycle-release=vowel` under a distinct engine ID. Within 250–600 Hz, correct the part of the measured 5 ms RMS drop outside 23±0.75 dB, by up to 2.5 dB. Gain ramps from 14 ms before the gate end and holds through the tail. These are experimental settings.

The first rows show the drop for “eau”. The last row is the range of drops using 6 ms windows with fixed incoming state and only the final vowel changed. Extended covers /a e i o u ɑ ɯ y/ and Compact /a e i o u/. External final 50 ms excerpts, resumed tails, edited stems and mix matched full renders. Listening, intelligibility, DAW and real-time use remain untested.

## es

Con los requisitos del [ajuste por registro](register-release.md#es), use `--cycle-release=vowel` con otro ID. Entre 250 y 600 Hz se corrige hasta 2,5 dB la parte de la caída RMS de 5 ms fuera de 23±0,75 dB. La ganancia cambia desde 14 ms antes del fin y se mantiene en la cola. Son ajustes experimentales.

Las primeras filas miden «eau». La última compara el máximo y el mínimo en ventanas de 6 ms cambiando solo la vocal final con estado inicial fijo. Extended incluye /a e i o u ɑ ɯ y/ y Compact /a e i o u/. Coincidieron los últimos 50 ms externos, las colas reanudadas, las voces editadas y la mezcla con la síntesis completa. Faltan pruebas de escucha, inteligibilidad, DAW y tiempo real.

## zh

沿用[音域衰减](register-release.md#zh)的前提，选择独立引擎ID的 `--cycle-release=vowel`。在250至600 Hz内，对5 ms RMS降幅超出23±0.75 dB的部分最多校正2.5 dB。增益在结束前14 ms开始平滑变化并保持至余音结束。参数为实验值。

前两行是“eau”的降幅。最后一行固定初始状态，仅改变末尾元音，比较6 ms窗口降幅的极差。Extended覆盖 /a e i o u ɑ ɯ y/，Compact覆盖 /a e i o u/。外部进程的最后50 ms、续算尾音、编辑后的声部和混音均与完整合成一致。尚未评估听感、语言清晰度、实际DAW及实时运行。
