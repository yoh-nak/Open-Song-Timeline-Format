# Offline singing 0.2 · --glottal --phrase-dynamics --vowel-entry --rest-entry

[高音の立ち上がり / High vowel entries / Ataques agudos / 高音起音](voiced-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](continuous.py) · [Test](check_rest_entry.py) · [Release](short-rest.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ああ、あまい」の3番目の「あ」を、休符が47ティックの ticks-47-control.wav と ticks-47.wav、48ティックの ticks-48-control.wav と ticks-48.wav で比較できます。各組は同じスコアで主旋律の実効値をそろえています。48ティックはこの位置で50ミリ秒です。

休符が20〜100ミリ秒、母音自体が50〜125ミリ秒の範囲で、立ち上がりに息を混ぜる割合を滑らかに変えます。曲頭では母音の長さだけを使います。休符の長さは再開用データに保存します。

表は合成器に直接フレーム数を指定し、母音の最初の10ミリ秒を音量調整前に測った結果です。上段は母音を200ミリ秒、下段は休符を125ミリ秒に固定しています。聴感上の自然さは未評価です。

<a id="en"></a>
## English

Listen to the third あ in ああ、あまい. Compare ticks-47-control.wav with ticks-47.wav and ticks-48-control.wav with ticks-48.wav. Each pair uses the same score with matched lead RMS. At this tempo 48 ticks equal 50 ms.

The aspirated onset blends in over rests of 20–100 ms and vowel lengths of 50–125 ms. Only vowel length applies at song start. The checkpoint stores the gap length for resumed rendering.

The table measures the first 10 ms before matching in direct renderer tests. The top rows use a 200 ms vowel and the bottom rows a 125 ms gap. Perceived naturalness remains untested.

<a id="es"></a>
## Español

Escuche la tercera あ de ああ、あまい. Compare ticks-47-control.wav con ticks-47.wav y ticks-48-control.wav con ticks-48.wav. Cada par comparte la partitura y el nivel RMS. A este tempo 48 ticks equivalen a 50 ms.

El aire del ataque aumenta gradualmente para pausas de 20 a 100 ms y vocales de 50 a 125 ms. Al principio de la canción solo se usa la duración de la vocal. Se guarda la pausa para reanudar la síntesis.

La tabla mide los primeros 10 ms antes del ajuste en pruebas directas del sintetizador. Las filas superiores usan una vocal de 200 ms y las inferiores una pausa de 125 ms. Falta evaluar la naturalidad de oído.

<a id="zh"></a>
## 简体中文

请听「ああ、あまい」中第三个「あ」。对比 ticks-47-control.wav 和 ticks-47.wav，再对比 ticks-48-control.wav 和 ticks-48.wav。每组使用相同的乐谱，主唱 RMS 已对齐。在此速度下 48 tick 等于 50 毫秒。

停顿从 20 增至 100 毫秒、元音长度从 50 增至 125 毫秒时，起音中的气声比例平滑增加。歌曲开头只考虑元音长度。检查点保存停顿长度，以便恢复合成。

表中为直接指定采样帧数时，电平对齐前元音前 10 毫秒的测量值。上半部分固定元音为 200 毫秒，下半部分固定停顿为 125 毫秒。尚未进行听感评价。

### 48 kHz · 10 ms RMS (dBFS) · control → rest-entry

```text
gap frames     2399    -17.1699 → -20.1433
               2400    -34.6483 → -20.1473
               2401    -34.6483 → -20.1515

vowel frames   4799    -17.1699 → -25.7960
               4800    -31.7293 → -25.8060
               4801    -31.7293 → -25.8128
```

### PowerShell · ticks-47.ostf / ticks-48.ostf → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_rest_entry.py $r
```
