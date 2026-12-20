# Offline singing 0.2 · --glottal --phrase-dynamics --vowel-entry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-entry.md)

[Español](#es)


[母音の歌い直し / Rearticulation / Rearticulación / 元音再起音](reattack.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vowel_entry.py) · [Dynamics](dynamics.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ああ、あまい」の最初と3つ目の「あ」を、実効値をそろえた direct.wav と entry.wav で比較できます。冒頭と50ミリ秒以上の空白後に、100ミリ秒以上の母音から始まる場合だけ、最大42ミリ秒かけて息から声へ移ります。下声は同一です。

図は音量調整前の差です。125ミリ秒の空白後に効果を確認し、25ミリ秒の空白後と子音から始まる別の例で従来の波形との一致を確認しました。自然さは未試聴です。

<a id="en"></a>
## English

Compare the first and third a in ああ、あまい on RMS-matched direct.wav and entry.wav. A bare vowel lasting at least 100 ms at the start or after at least 50 ms of silence blends air into voice for up to 42 ms. The lower voice stays identical.

The chart shows differences before matching. The effect appeared after a 125 ms gap. PCM matched the control after a 25 ms gap and on a separate consonant-led phrase. Listening evaluation is pending.

<a id="es"></a>
## Español

Compare la primera y la tercera a de ああ、あまい en direct.wav y entry.wav con el nivel RMS igualado. Una vocal inicial de al menos 100 ms al principio o tras un silencio de 50 ms o más pasa del aire a la voz en un máximo de 42 ms. La voz grave se conserva.

La figura muestra las diferencias antes de igualar niveles. El efecto apareció tras 125 ms de silencio. Tras una pausa de 25 ms y en otra frase con consonante inicial, el PCM coincidió con el control. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 direct.wav 和 entry.wav 中「ああ、あまい」的第一个和第三个 a。开头或至少 50 毫秒静音后，若直接以长度至少 100 毫秒的元音起唱，则用最多 42 毫秒从气声过渡到发声。低声部保持一致。

图中为调整电平前的差值。125 毫秒停顿后测到变化。25 毫秒停顿后以及另一段辅音起唱的短句中，PCM 与对照一致。尚未听评。

### 48 kHz · Δ RMS (entry / direct) · Δ F0 (80–130 ms)

```text
frame    24000         60000        102000    108000
IPA      | a           | a          | 125 ms  | a
0–10 ms    −16.29 dB                            −17.48 dB
80–130 ms   +0.12 dB                             +0.15 dB
Δ F0        −0.029 ct                            −0.003 ct
```

### PowerShell · amai.ostf → direct.wav / entry.wav / entry/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_vowel_entry.py $r
```

glottal-entry-state-le/1 · lookaheadFrames = 12480 · latencyFrames = 0 · tailFrames = 480
