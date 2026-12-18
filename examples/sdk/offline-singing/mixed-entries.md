# Offline singing 0.2 · mixed_entries.py

[4言語の鼻音 / Mixed-language nasals / Nasales en cuatro idiomas / 四种语言的鼻音](mixed-nasal.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](mixed_entries.py) · [Test](check_mixed_entries.py) · [Score](mixed.ostf) · [IPA](compact.json) · [Index](README.md)

<a id="ja"></a>
## 日本語

「す ah sí 雨 est」の主旋律を extended から compact に切り替えます。元のスコアは保ち、主旋律だけに下表の近似を適用します。異なる母音が同じ音になったとき、別の歌詞とノートが連続していて両方が100 ms以上なら、後の母音を軽く歌い直します。下声部は extended のままです。

試験用の mixed-rest.ostf には ah の前に125 msの休符があります。音量をそろえた extended.wav、merged.wav（近似のみ）、separate.wav（歌い直しあり）で「sí 雨」を比較します。二声は separate/mix.wav です。時刻付きIPAの例です。自動発音、声調、歌詞の聞き取りや自然さは未評価です。

<a id="en"></a>
## English

Switch the lead of す ah sí 雨 est from extended to compact. Only the lead uses the approximations below. When distinct source vowels map to one vowel, the host marks a gentle re-entry on contiguous, distinct lyrics and notes lasting at least 100 ms each. The score stays intact and the lower part stays extended.

The test adds a 125 ms rest before ah in mixed-rest.ostf. Compare sí 雨 in RMS-matched extended.wav, merged.wav (mapping only) and separate.wav (with re-entry). Hear both parts in separate/mix.wav. This timed IPA example does not evaluate automatic pronunciation, lexical tone, intelligibility or naturalness.

<a id="es"></a>
## Español

Cambie la voz principal de す ah sí 雨 est de extended a compact. Solo esa voz usa las aproximaciones de la tabla. Si dos vocales distintas pasan a ser iguales, se suaviza el nuevo ataque cuando las notas y sílabas son distintas, contiguas y duran al menos 100 ms cada una. Se conservan el archivo original y la voz grave extended.

La prueba añade una pausa de 125 ms antes de ah en mixed-rest.ostf. Compare sí 雨 en extended.wav, merged.wav (solo sustituciones) y separate.wav (con nuevo ataque), con igual nivel RMS. La mezcla está en separate/mix.wav. No se evalúan pronunciación automática, tonos léxicos, inteligibilidad ni naturalidad.

<a id="zh"></a>
## 简体中文

将「す ah sí 雨 est」的主旋律从 extended 切换到 compact。仅主旋律使用下表的近似替换。若不同元音映射为相同元音，且对应的歌词单元和音符各不相同、连续、元音各持续至少 100 毫秒，则第二个元音轻柔地重新起声。原文件保持不变，低声部继续使用 extended。

测试在 mixed-rest.ostf 的 ah 前加入 125 毫秒休止。请比较均方根电平一致的 extended.wav、merged.wav（仅替换）与 separate.wav（重新起声）中的「sí 雨」。双声部混音为 separate/mix.wav。本例使用定时 IPA，未评估自动注音、声调、可懂度或自然度。

### IPA · compact

| ja | en | es | zh | fr |
|---|---|---|---|---|
| ɯ → u | ɑ → a | i → i | y → i | ɛ → e |

### 雨 · frame 156000 · 48 kHz · PCM16 RMS · 0–4 ms

```text
merged    ████████████████  6058.07
separate  ██████            2245.10  (−8.62 dB)
```

### PowerShell · mixed.ostf → WAV / mixed-rest.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/mixed_entries.py examples/sdk/offline-singing/mixed.ostf "$r-original"
python examples/sdk/offline-singing/check_mixed_entries.py $r
```
