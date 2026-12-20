# Offline singing 0.2 · --glottal --velar-k

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/velar-k.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/velar-k.md) [![Español](../../../../../images/nav/lang-es.svg)](velar-k.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/velar-k.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/velar-k.md)

[Español](#es)


[「ぱたか」の反復 / Repeated stops / Oclusivas repetidas / 重复塞音](stop-clock.md)

[IPA t · 歯茎破裂音 / Alveolar stop / Oclusiva alveolar / 齿龈塞音](alveolar-t.md)

[IPA kʲ · 口蓋化 / Palatalization / Palatalización / 腭化](palatal-k.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_velar_k.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「きみのこえ」の「き」「こ」を、実効値をそろえた silence.wav（未対応の k を無音化）と voice.wav で聴き比べられます。voice/mix.wav は母音を歌う下声付きです。

時刻付き IPA k の前半で息を止め、後半の最大32ミリ秒に破裂音と息を入れます。次の母音に応じて破裂音の響きを変え、母音の開始後も最大12ミリ秒かけて声へ移ります。仮名からの発音推定や「き」の口蓋化は含みません。自然さは未試聴です。

<a id="en"></a>
## English

Compare き and こ in きみのこえ on RMS-matched silence.wav (unsupported k silenced) and voice.wav. The mix in voice/mix.wav adds lower vowel harmony.

Timed IPA k starts with closure. A vowel-conditioned burst and airflow occupy up to the last 32 ms of the second half. Air blends into voicing for up to 12 ms after vowel onset. Kana inference and palatalization of き are outside this example. Listening evaluation is pending.

<a id="es"></a>
## Español

Compare き y こ en きみのこえ con el nivel RMS igualado en silence.wav (k no admitida, silenciada) y voice.wav. La mezcla voice/mix.wav añade una voz grave con vocales.

La k del AFI con tiempos explícitos empieza con un cierre. La explosión adaptada a la vocal y el aire ocupan hasta 32 ms al final de la segunda mitad. El aire se mezcla con la voz hasta 12 ms tras el inicio de la vocal. El ejemplo no deduce la pronunciación del kana ni palataliza き. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 silence.wav（不支持的 k 静音）和 voice.wav 中「きみのこえ」的「き」和「こ」。voice/mix.wav 加入了低声部元音和声。

标明时间的 IPA k 先闭塞，再在后半段的末尾用最多 32 毫秒发出随元音变化的爆破声和气流声。元音开始后最多用 12 毫秒过渡到发声。此示例未实现假名读音推断和「き」的腭化。尚未听评。

### 48 kHz · frame · PCM s16le RMS

```text
           k                 burst           vowel
ki       21000 ──────────── 22500 ▇▅▃▂────── 24000
ko      150000 ─────────── 154464 ▇▅▄▃───── 156000

RMS      closure (10 ms)    burst (5 ms)     air (last 10 ms)
ki              0               3851             1677
ko              0               4104             2595
```

### PowerShell · voice.ostf → silence.wav / voice.wav / voice/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_velar_k.py $r
```
