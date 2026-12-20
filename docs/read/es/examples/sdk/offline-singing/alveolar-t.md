# Offline singing 0.2 · --glottal --alveolar-t

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/alveolar-t.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/alveolar-t.md) [![Español](../../../../../images/nav/lang-es.svg)](alveolar-t.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/alveolar-t.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/alveolar-t.md)

[Español](#es)


[「ぱたか」の反復 / Repeated stops / Oclusivas repetidas / 重复塞音](stop-clock.md)

[IPA t͡s · 破擦音 / Affricate / Africada / 塞擦音](affricate-ts.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_alveolar_t.py) · [IPA k](velar-k.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

実効値をそろえた kaka.wav（かか）と kata.wav（かた）の2音目を比較できます。「きみのうた」の末尾は silence.wav で未対応の t を無音化し、song.wav で t を発音します。song/mix.wav は下声付きです。

時刻付き IPA t の後半の最大22ミリ秒に破裂音と息を入れます。図は破裂直後5ミリ秒の高域成分の割合です。どちらの母音も78000フレームで始まります。「ち」「つ」の破擦音や仮名からの自動変換は含みません。聞き分けや自然さは未試聴です。

<a id="en"></a>
## English

Compare the second syllables of RMS-matched kaka.wav and kata.wav. For きみのうた, silence.wav silences unsupported t and song.wav renders it. The mix in song/mix.wav includes lower harmony.

Timed IPA t releases a burst and airflow in up to the last 22 ms of its second half. The chart compares high-band shares in the first 5 ms of each burst. Both vowels start at frame 78000. The example excludes affricates for ち and つ and automatic kana conversion. Listening evaluation is pending.

<a id="es"></a>
## Español

Compare la segunda sílaba de kaka.wav y kata.wav con el nivel RMS igualado. En きみのうた, silence.wav silencia la t no admitida y song.wav la sintetiza. La mezcla song/mix.wav incluye la voz grave.

La t del AFI con tiempos explícitos incluye explosión y aire durante un máximo de 22 ms al final de la segunda mitad. La figura compara la proporción de energía aguda en los primeros 5 ms de cada explosión. Las dos vocales empiezan en el fotograma 78000. No se incluyen las africadas de ち y つ ni la conversión automática del kana. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 kaka.wav 和 kata.wav 的第二个音节。在「きみのうた」中，silence.wav 将不支持的 t 静音，song.wav 合成 t。song/mix.wav 加入了低声部。

带时间的 IPA t 在后半段末尾最多用 22 毫秒产生爆破声和气流声。图中为爆破后前 5 毫秒的高频能量占比。两个元音均在第 78000 帧开始。未包含「ち」「つ」的塞擦音及假名自动转换。尚未听评。

### 48 kHz · 4 ≤ f < 12 kHz / 0 < f < 24 kHz · Hann 5 ms

```text
    burst frame     high band                   vowel F0 (100–200 ms)
ka      76464       █████             22.83%    349.23 Hz
ta      76944       ████████████████  80.36%    349.23 Hz
```

### PowerShell · kaka.ostf / kata.ostf / song.ostf → WAV / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_alveolar_t.py $r
```
