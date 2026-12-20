# Offline singing 0.2 · --glottal --phrase-dynamics --short-rest

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-rest.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-rest.md) [![Español](../../../../../images/nav/lang-es.svg)](short-rest.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-rest.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-rest.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_short_rest.py) · [Phrase dynamics](phrase-join.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ああ、あまい」の2番目の「あ」を聞き比べます。25ミリ秒の休符は gap-25-control.wav と gap-25.wav、125ミリ秒は gap-125-control.wav と gap-125.wav です。同じスコアで主旋律の実効値をそろえました。二声版は gap-25/mix.wav と gap-125/mix.wav です。

次の音素が対応する IPA で、間隔が250ミリ秒未満なら、休符が短いほど手前の有声音の減衰を短く浅くします。語尾の息遣いを有効にした場合は息も弱めます。単独での先読みは510ミリ秒です。休符前の母音は最後の最大3ミリ秒で波形をゼロに戻します。長い休符でも同様です。休符の無音と次の発音時刻、曲末の処理は保ちます。

図は音量調整前の主旋律で、発音終了の100〜60ミリ秒前に測った実効値です。0ミリ秒は連続発音の対照です。音素時刻を変えた場合は主旋律を全体再合成します。時刻を固定した音程変更では差分合成と全体合成を比較します。自然さは未試聴です。

<a id="en"></a>
## English

Listen to the second あ in ああ、あまい. Compare gap-25-control.wav with gap-25.wav and gap-125-control.wav with gap-125.wav. Each lead pair shares a score with matched RMS. Hear both parts in gap-25/mix.wav and gap-125/mix.wav.

For a positive gap under 250 ms before supported IPA, shorter rests give the preceding voiced sound a shorter, shallower fade with less optional breath. This option requires 510 ms of lookahead by itself. Silence and the next onset are preserved. Before any rest, including a long one, the last up to 3 ms of a vowel taper to zero. The final release is unchanged.

The chart measures lead RMS 100–60 ms before the gate ends, before matching. Zero is a contiguous control. Moving a phone boundary rerenders the full lead. The test compares incremental and fresh mixes after a pitch edit at fixed timing. Listening remains untested.

<a id="es"></a>
## Español

Escuche la segunda あ de ああ、あまい. Compare gap-25-control.wav con gap-25.wav y gap-125-control.wav con gap-125.wav. Cada par comparte la partitura y el nivel RMS. Las dos voces están en gap-25/mix.wav y gap-125/mix.wav.

Si hay una pausa menor de 250 ms antes de un símbolo IPA admitido, cuanto menor sea la pausa, más breve y suave será la atenuación del sonido sonoro anterior. También disminuye el aire opcional. Esta opción por sí sola anticipa 510 ms. Conserva el silencio y el inicio siguiente. Antes de cualquier pausa, incluso larga, la vocal llega a cero en los últimos 3 ms como máximo. El final de la canción no cambia.

El gráfico mide el RMS antes del ajuste, entre 100 y 60 ms antes del fin del sonido. Cero indica continuidad. Cambiar los límites de un fonema vuelve a sintetizar la voz principal completa. Con tiempos fijos, se comparan las mezclas incremental y completa tras editar el tono. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

请听「ああ、あまい」的第二个「あ」。对比 gap-25-control.wav 和 gap-25.wav，再对比 gap-125-control.wav 和 gap-125.wav。每组主唱使用相同的乐谱，RMS 已对齐。双声部音频为 gap-25/mix.wav 和 gap-125/mix.wav。

当下一个音素为支持的 IPA 且停顿不足 250 毫秒时，停顿越短，前一个浊音的衰减时间和幅度越小。启用尾音气声时也会减少气声。此选项单独需要 510 毫秒前瞻。保留静音和下一次发音的起点。休止前的元音在末尾最多 3 毫秒内渐弱至零，长休止也如此。曲末处理不变。

下图为电平对齐前，发音结束前 100 至 60 毫秒的主唱 RMS。零表示连续发音。移动音素边界会重新合成整个主唱声部。固定时间修改音高时，测试会比较增量合成与完整合成的混音。尚未进行听感评价。

### 48 kHz · RMS (dBFS) · control → short-rest

```text
gap (ms)   silent frames      −100 … −60 ms
   0                0        -12.52 → -12.52
  25             1200        -19.14 → -12.35
 125             6000        -19.33 → -15.07
 250            12000        -18.87 → -18.87
```

### PowerShell · gap-25.ostf / gap-125.ostf → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_short_rest.py $r
```

### shortrest2 · [check_rest_edge.py](../../../../../../examples/sdk/offline-singing/check_rest_edge.py)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/offline-singing/check_rest_edge.py rest-edge-demo
~~~

~~~text
extended.ostf = compact.ostf · 48 kHz · signed PCM16
frame  114000         118056   118200                 130200
       | y · /i/        | 3 ms | silence · 250 ms     | ah
gap (ms)        25     125     150       200        250        300
last sample before silence · shortrest → shortrest2
extended       0→0     0→0    −8→0     −27→0      −28→0      −28→0
compact        0→0     0→0   −72→0    −249→0     −258→0     −258→0

extended.wav / compact.wav · RMS matched
0.20 s · control → silence      1.40 s · shortrest2 → silence
~~~

日本語 · 「y」の末尾に注目してください。表は音量調整前の最後のサンプル値です。休符なし、25 ms、125 msでは音声全体が一致しました。休符後の「ah」は全条件で一致しました。旧キャッシュは無効です。段差が聞こえるかは未評価です。

English · Listen at the end of “y”. Values are the final samples before RMS matching. Entire renders matched at 0, 25 and 125 ms. The following “ah” matched in all cases. Earlier renders are invalidated. Audibility of the step is untested.

Español · Escucha el final de «y». La tabla muestra la última muestra antes de igualar el nivel RMS. Con 0, 25 y 125 ms coincidió todo el audio. «ah» coincidió en todos los casos. Se invalida la caché anterior. Falta comprobar si se oye el salto.

简体中文 · 请听“y”的末尾。表中是匹配 RMS 前的最后一个采样值。间隔为 0、25 和 125 毫秒时，整段音频一致。所有情况下后面的“ah”均保持一致。旧缓存失效。尚未试听确认能否听出跳变。
