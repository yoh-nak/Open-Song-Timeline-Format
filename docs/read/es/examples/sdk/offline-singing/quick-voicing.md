# Offline singing 0.2 · --glottal --quick-voicing

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/quick-voicing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/quick-voicing.md) [![Español](../../../../../images/nav/lang-es.svg)](quick-voicing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/quick-voicing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/quick-voicing.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_quick_voicing.py) · [IPA ɯ](unrounded-ku.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「かくすかげ」の「く・す・か」は母音が各41.67 msです。--quick-voicing は --glottal と併用し、短い母音に残る息の時間をこの例では12 msから6.25 msに縮めます。比較音源は変更前、変更後の順に2回繰り返します。各区間の実効値をそろえ、切り口の5 msだけフェードしました。

表の時刻は、音符の周期だけずらした波形との正規化相関を8 ms窓で測り、1 ms刻みで4回続けて0.95を上回った最初の窓の開始位置です。母音開始を0とします。声帯振動の正確な開始時刻は測っていません。冒頭10 msの実効値も増えました。自然さと聞き取りやすさは未評価です。

<a id="en"></a>
## English

In かくすかげ the vowels in く, す and か each last 41.67 ms. With --glottal, --quick-voicing shortens residual air from 12 to 6.25 ms in this example. Excerpts play before then after, twice, with matched RMS and 5 ms fades at the cuts.

Measure normalized correlation at the written pitch period in 8 ms windows spaced 1 ms apart. Time is the first window start relative to vowel onset with four consecutive readings above 0.95. This proxy does not locate the first glottal pulse. First 10 ms RMS also increased. Naturalness and intelligibility remain unrated.

<a id="es"></a>
## Español

Las vocales de く, す y か en かくすかげ duran 41,67 ms. Con --glottal, --quick-voicing reduce el aire residual de 12 a 6,25 ms en este ejemplo. Se escucha dos veces el par antes y después, con nivel eficaz igualado y fundidos de 5 ms en los cortes.

Se mide la correlación normalizada con un desfase de un período de la nota en ventanas de 8 ms cada 1 ms. El tiempo desde el inicio de la vocal corresponde a la primera ventana de cuatro seguidas por encima de 0,95. No indica el primer pulso glótico. También aumentó el nivel eficaz de los primeros 10 ms. Falta evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

「かくすかげ」中「く、す、か」的元音各持续 41.67 ms。--quick-voicing 配合 --glottal，将本例残留气声从 12 ms 缩短到 6.25 ms。先播放调整前再播放调整后，重复两次。片段已匹配有效值，切口各有 5 ms 淡入淡出。

以音符的一个周期为延迟量，每隔 1 ms 用 8 ms 窗口测量归一化相关性。表中时间是连续四次超过 0.95 的首个窗口相对元音起点的位置，不能确定声门首次振动的时刻。前 10 ms 的有效值也有所上升。尚未进行自然度和听辨评估。

```text
shadow.ostf · 48 kHz · 120 → 60 BPM
                        extended                 compact-wide
      frame       window ms    RMS s16le     window ms    RMS s16le
く    36000        5 → 2      3249 → 5395      3 → 1      3809 → 6184
す    42000        4 → 3      6638 → 6825      4 → 2      6891 → 7171
か    48000        4 → 3      4988 → 6976      4 → 3      4350 → 6135

extended-ab.wav       A B A B      extended/mix.wav
compact-wide-ab.wav   A B A B      compact-wide/mix.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_quick_voicing.py quick-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_quick_voicing.py quick-output
```
