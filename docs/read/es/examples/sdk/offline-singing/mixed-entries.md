# Offline singing 0.2 · mixed_entries.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mixed-entries.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mixed-entries.md) [![Español](../../../../../images/nav/lang-es.svg)](mixed-entries.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mixed-entries.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mixed-entries.md)

[Español](#es)


[円唇母音と短い高音 / Rounded vowels and short high notes / Vocales redondeadas y agudos breves / 圆唇元音与短高音](rounded-line.md)

[4言語の鼻音 / Mixed-language nasals / Nasales en cuatro idiomas / 四种语言的鼻音](mixed-nasal.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/mixed_entries.py) · [Test](../../../../../../examples/sdk/offline-singing/check_mixed_entries.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA](../../../../../../examples/sdk/offline-singing/compact.json) · [Index](README.md)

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

### --line · [check_mapped_line.py](../../../../../../examples/sdk/offline-singing/check_mapped_line.py) · [8 notes](vowel-level.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mapped_line.py demo
python examples/sdk/offline-singing/mixed_entries.py demo/line.ostf demo/compact --line compact
python examples/sdk/offline-singing/mixed_entries.py demo/line.ostf demo/extended --line extended
~~~

~~~text
line.ostf · 48 kHz · 120 → 60 BPM
frame       108000       126000       144000       162000
lead        sí           雨           y            ah
MIDI        68           71           67           64
extended    i            y            i            ɑ
compact     i            i            i            a
compact.wav · RMS matched · map only / map + re-entry
            0.500 s      0.875 s      2.500 s      2.875 s
            雨           y            雨           y
10 ms RMS · mean(−60,+60 ms) − center · dB
sí → 雨      1.17 → 10.51
雨 → y       0.11 → 10.27
20 ms Hann · cents relative to the interval midpoint
ms          −36   −18    −9     0    +9   +18   +36
sí → 雨     −150  −130   −80   +10  +100  +140  +150
雨 → y      +200  +160   +80   −10  −110  −170  −200
~~~

日本語 · compact.wav で「sí・雨・y」の区切りを聴き比べます。2声の出力は compact/mix.wav と extended/mix.wav です。--line compact は明示した近似で異なる母音が同じ音になった場合に歌い直しを指定します。連続する別の歌詞とノートが対象で、変換後の狭母音は両側50 ms以上、ほかは100 ms以上必要です。--line extended は元のIPAを使います。近似後も「雨」は /i/ で、/y/ の再現、声調、聴き取りやすさは未検証です。

English · Compare the boundaries of “sí 雨 y” in compact.wav. Both parts are in compact/mix.wav and extended/mix.wav. With --line compact, distinct source vowels sharing one explicit mapped sound prompt re-entry on contiguous separate lyrics and notes. Both gates must last at least 50 ms for mapped close vowels or 100 ms otherwise. --line extended uses the original IPA. Compact still sings /i/ for 雨. Reproduction of /y/, tone and intelligibility remain unverified.

Español · Compara los límites de «sí 雨 y» en compact.wav. Las mezclas están en compact/mix.wav y extended/mix.wav. Con --line compact, si dos vocales distintas coinciden tras una aproximación explícita, se marca un nuevo ataque en notas y letras distintas contiguas. Ambas deben durar al menos 50 ms para vocales cerradas de destino o 100 ms en los demás casos. --line extended usa el IPA original. Compact mantiene /i/ para 雨. No se han verificado /y/, el tono léxico ni la inteligibilidad.

简体中文 · 请在 compact.wav 中比较“sí 雨 y”的音节边界。双声部混音见 compact/mix.wav 和 extended/mix.wav。使用 --line compact 时，若不同元音经显式近似后变成同一音，主机会为相邻且歌词和音符均不同的音节标记重新起音。映射后的闭元音两侧各需至少 50 毫秒，其他元音各需至少 100 毫秒。--line extended 使用原始 IPA。Compact 仍将“雨”唱为 /i/，尚未验证 /y/ 的还原、声调或歌词可懂度。
