# Offline singing 0.2 · --glottal --phrase-dynamics --rest-dynamics

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rest-dynamics.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rest-dynamics.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-dynamics.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rest-dynamics.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rest-dynamics.md)

[Español](#es)


[休符と息継ぎ / Breath recovery / Recuperación del aliento / 休止与换气](wind-breath.md)

[長いフレーズの強弱 / Long phrase dynamics / Dinámica de frases largas / 长乐句的强弱](long-breath.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_rest_dynamics.py) · [Vowel entry](rest-entry.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ああ、あまい」の3番目の「あ」を gap-25-control.wav と gap-25.wav で比較できます。two-control.wav と two.wav には125ミリ秒と50ミリ秒の休符があります。各組の主旋律は同じスコアで実効値をそろえました。二声版は two/mix.wav です。

休符の両側の歌詞単位が同じ phraseId を持つ場合、20ミリ秒まではフレーズの強弱をそのまま進めます。20〜250ミリ秒では休符が長いほど新たな歌い出しに近づけます。250ミリ秒以上、または別フレーズなら強弱をリセットします。声帯と共鳴の状態は休符で切り、無音を保ちます。

表は音量調整前の母音開始80〜120ミリ秒後の実効値です。0ミリ秒は連続発音の対照です。自然さは未試聴です。

<a id="en"></a>
## English

Compare the third あ in ああ、あまい in gap-25-control.wav and gap-25.wav. The pair two-control.wav and two.wav includes 125 ms and 50 ms rests. Each pair shares a score and matched lead RMS. Hear both parts in two/mix.wav.

For units sharing a phraseId, the phrase envelope continues through rests up to 20 ms. From 20 to 250 ms, longer gaps progressively favor a fresh attack. A different phrase or a rest of at least 250 ms resets the envelope. The oscillator and resonators reset during rests, preserving silence.

The table measures lead RMS 80–120 ms after vowel onset before matching. Zero is a contiguous control. Perceived naturalness remains untested.

<a id="es"></a>
## Español

Compare la tercera あ de ああ、あまい en gap-25-control.wav y gap-25.wav. El par two-control.wav y two.wav incluye pausas de 125 y 50 ms. Cada par comparte la partitura y el nivel RMS de la voz principal. Escuche ambas voces en two/mix.wav.

Para unidades con el mismo phraseId, la dinámica continúa durante pausas de hasta 20 ms. Entre 20 y 250 ms, una pausa más larga favorece un nuevo ataque. La dinámica se reinicia al cambiar de frase o tras una pausa de al menos 250 ms. El oscilador y los resonadores se reinician para conservar el silencio.

La tabla mide el RMS entre 80 y 120 ms desde el inicio de la vocal antes del ajuste. Cero indica continuidad. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

请对比 gap-25-control.wav 与 gap-25.wav 中「ああ、あまい」的第三个「あ」。two-control.wav 和 two.wav 包含 125 和 50 毫秒两次停顿。每组主唱使用同一份乐谱，RMS 已对齐。双声部音频为 two/mix.wav。

歌词单元具有相同的 phraseId 时，停顿不超过 20 毫秒会延续乐句力度。停顿从 20 增至 250 毫秒时，力度逐渐接近重新起唱。超过或等于 250 毫秒，或切换乐句时，力度重置。振荡器和共振器在停顿时重置，保留静音。

下表为电平对齐前元音开始后 80 至 120 毫秒的主唱 RMS。零表示连续发音。尚未进行听感评价。

### 48 kHz · RMS (dBFS) · control → rest-dynamics

```text
gap (ms)    +80 … +120 ms
   0        -12.52 → -12.52
  25        -14.43 → -12.22
 125        -14.26 → -13.00
 250        -14.26 → -14.26
```

### PowerShell · gap-25.ostf / two-rests.ostf → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_rest_dynamics.py $r
```
