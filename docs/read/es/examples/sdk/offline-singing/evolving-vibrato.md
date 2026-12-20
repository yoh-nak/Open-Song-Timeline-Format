# OSTF 6.0.0 · offline-singing/0.2 · --evolving-vibrato

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/evolving-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/evolving-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](evolving-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/evolving-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/evolving-vibrato.md)

[Español](#es)


[二声の揺れと音量 / Duet vibrato / Vibrato a dúo / 二声部颤音](vibrato-duet.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_evolving_vibrato.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Note joins](vibrato-join.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_evolving_vibrato.py evolving-demo
~~~

~~~text
split.ostf · /mi/ · G5 · 120 → 60 BPM · 48 kHz
extended.wav / compact.wav · RMS
0      --vibrato-join     2.8125   3.3125   + --evolving-vibrato   6.125 s
├──────────────────────────┤        ├─────────────────────────────────┤

contours.json · PCM · peak-to-peak cents / 250 ms
/i/ + ms        500   750  1000  1250  1500  1750  2000  2250
extended base   44.4  44.5  44.5  44.3  44.6  44.5  44.6  44.6
extended vary   31.7  40.4  46.4  45.3  41.1  37.7  41.6  48.3
compact base    44.5  44.6  44.6  44.2  44.6  44.4  44.6  44.5
compact vary    31.6  40.4  46.2  45.2  41.1  37.7  41.6  48.4
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。各 WAV は「み」を伸ばした同じ主旋律の比較です。前半は従来の揺れ、後半は数周期かけて深まり、速さも変化します。実験用の --evolving-vibrato には --vibrato が必要です。音符をまたいで維持するには --legato と --vibrato-join も指定します。

母音開始から最初の260 ms は同一です。上図は10 ms ごとに PCM から推定した音高の最大値と最小値の差です。測定区間の平均偏差は両設定の新しい音で1セント未満でした。1音と3音の合成、途中2か所からの再開、末尾を F5 に変えた部分合成がそれぞれ全体合成と一致しました。全音にピッチカーブを指定した場合は切り替えても同一です。聴感は未評価です。

<a id="en"></a>
## English

Use a new folder. Each WAV compares the same held /mi/ with the original motion first, then a gradual buildup and changing rate. This experiment requires --vibrato. Add --legato and --vibrato-join to span notes.

The first 260 ms of /i/ matched. Each span uses pitch estimated from PCM every 10 ms. Mean signed error was under one cent in magnitude for both revised takes. A single note, three joined notes and two restarts agreed. Editing the final note to F5 matched a fresh render. Explicit curves on all notes gave identical audio across modes. No listener ratings.

<a id="es"></a>
## Español

Use una carpeta nueva. Cada WAV compara el mismo /mi/ sostenido, primero con el vibrato original y después con profundidad progresiva y velocidad variable. La prueba requiere --vibrato. Añada --legato y --vibrato-join para enlazar notas.

Los primeros 260 ms de /i/ coinciden. Se estimó el tono del PCM cada 10 ms. El error medio con signo fue inferior a un cent en valor absoluto en ambas tomas nuevas. Coincidieron una nota, tres notas enlazadas y dos reinicios. La edición final a F5 reprodujo la síntesis completa. Con curvas explícitas en todas las notas el audio no cambió. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请指定新目录。每个 WAV 先播放原版长音 /mi/，再播放深度渐增、速度变化的版本。实验需要 --vibrato。跨音符延续时还需 --legato 和 --vibrato-join。

/i/ 的前 260 ms 完全相同。每隔 10 ms 从 PCM 估计音高，两种新录音的平均有符号偏差绝对值均小于 1 音分。单音、三个相连音符和两处恢复合成的结果一致。将末音改为 F5 后，局部合成与完整合成一致。所有音符都有明确音高曲线时，两种模式的音频相同。尚未进行听感评价。
