# Breath release · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/breath.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/breath.md) [![Español](../../../../../images/nav/lang-es.svg)](breath.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/breath.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/breath.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [PCM](../../../../../../examples/sdk/singing/check_breath.py) · [±1 tick](../../../../../../examples/sdk/singing/check_breath_edits.py) · [60–80 ms](../../../../../../examples/sdk/singing/check_breath_threshold.py) · [m/n · ɯ → ɑ](../../../../../../examples/sdk/singing/check_linked_breath.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/singing/check_breath.py build/breath24
python -B -X utf8 examples/sdk/singing/check_linked_breath.py
python -B -X utf8 examples/sdk/singing/check_breath_threshold.py
python -B -X utf8 examples/sdk/singing/check_breath_edits.py
python examples/sdk/singing/preview.py build/take-breath --score build/breath24/phrase.ostf --tracks lead --dynamics lead 6 10 --vibrato lead 5.5 25 --breath lead 180 0.9
```

`--breath TRACK MS AMOUNT` · 20–400 ms · 0–1 · plan.json → previewBreath → TRACK → durationMs, amount

```text
frame      83805       88125  90000               115680       120000
voice ─────┬───────────┐      ┌───────────────────┬────────────┐
           ╰─ 180 ms ──╯ rest                     ╰─ 180 ms ───╯
```

Windows x64 · CPython 3.12.14 · normalized autocorrelation near the note period · [−40, −12) ms

| dry → breath | E4 | D4 |
|---|---|---|
| warm | 1.000 → 0.335 | 1.000 → 0.290 |
| bright | 0.999 → 0.084 | 0.999 → 0.221 |

PreviewSession · singer / 歌手 / cantante / 歌手 · 180 ms

| lead | rendered frames / 再合成フレーム / fotogramas procesados / 重合成帧数 | PCM = full / 全体一致 / igual al total / 与全量一致 |
|---|---:|---|
| warm → bright | 95100 | ✓ |
| bright → bright | 0 | ✓ |
| bright → warm | 95100 | ✓ |

## en

Air noise now follows the track and absolute frame. The filter still restarts at each release. Rebuild cached previews with breath enabled. Moving the end by ±1 tick (25 frames) gave a normalized correlation of 0.99996–0.99999 for the isolated air component over 20 ms of overlap, compared with −0.224–0.149 using the previous seed. These 16 comparisons measure edit stability only.

The final vowel duration controls the strength near the cutoff. Previously the full requested amount switched on at 60 ms. The amount is now zero through 60 ms, half at 70 ms and unchanged from 80 ms onward. This also applies when requesting a 20 ms effect. The release still fits in the last third. In 64 PCM comparisons with vibrato and dynamics, the RMS difference from dry at 70 ms was 49.94–50.07% of the previous difference. This ratio does not measure perceived loudness.

A linked consonant or a change of vowel now resets the available release duration. Previously the final breath could reach into the preceding syllable. Splitting the same vowel still preserves a single noise stream. With a 180 ms request, 31.25, 60.42 and 150 ms final vowels used 0, 483 and 1200 frames respectively. In 18 checks with vibrato, dynamics and pitch curves, PCM before the release matched the dry control.

Compare dry and breath WAVs at fixed volume (RMS 3000). Voicing blends into vowel-filtered turbulence before a rest or track end. The mix is a linear blend coefficient. Limit the effect to the last third of the final connected vowel and skip spans below 20 ms. Omission or zero preserves PCM. Invalid values, duplicate or unselected tracks fail before output. Only preview audio and plan change. Reduced periodicity does not establish naturalness. Listening and DAW tests pending.

## ja

息のノイズはトラックと絶対フレーム位置で決まり、フィルターは語尾ごとに初期化します。息を有効にして保存したプレビューキャッシュは再生成してください。語尾を±1ティック（25フレーム）動かし、重なる20 msから息成分を取り出すと、正規化相関は旧方式の−0.224～0.149から0.99996～0.99999になりました。16条件で編集時の波形の安定性を測定したもので、聴感は未評価です。

以前は最後の母音が60ミリ秒に達すると、息の混合量が一度に指定値まで上がっていました。現在は母音長60ミリ秒までは息を加えず、70ミリ秒で指定値の半分、80ミリ秒以上で指定値どおりになります。息の長さを20ミリ秒に指定しても、強さは母音長を基準に決まります。息は末尾3分の1以内に収まります。ビブラートと強弱を併用した64条件のうち、母音長70ミリ秒で息の有無によるPCM差分の実効値は従来の49.94〜50.07%でした。体感音量の比率は未評価です。

連結中も、子音が入った場合や母音が変わった場合は、最後の母音の開始から息に使える長さを計算します。以前は前の音節まで息が混ざることがありました。同じ母音を分割した場合は息の流れを保ちます。180ミリ秒を指定したとき、母音長31.25・60.42・150ミリ秒に対し、息の区間は順に0・483・1200フレームでした。ビブラート・強弱・ピッチカーブを併用した18条件で、息の区間より前は息を加えない場合とPCMが一致しました。

dry と breath のWAVは実効値を3000に揃えています。休符直前とトラック末尾で母音の響きを持つ息に移ります。混合量は線形の係数です。効果は最後の連続した母音の末尾3分の1以内に限り、20ミリ秒未満なら省きます。省略または混合量0でPCMを維持し、不正値、重複、未選択トラックは出力前に拒否します。プレビュー音声と計画だけが変わります。表は周期性の変化を示します。自然さの聴感評価と実DAWは未検証です。

## es

El ruido de aire depende de la pista y de la posición absoluta en muestras. El filtro se reinicia en cada final. Regenere la caché de las vistas previas con aire. Al mover el final ±1 tick (25 muestras), la correlación normalizada del aire aislado en 20 ms comunes pasó de −0.224–0.149 a 0.99996–0.99999. Las 16 comparaciones solo miden la estabilidad al editar.

Antes el aire entraba de golpe al alcanzar 60 ms de vocal final. Ahora la mezcla es nula hasta 60 ms, llega a la mitad a 70 ms y al valor solicitado desde 80 ms, incluso si se piden 20 ms de aire. Se mantiene el límite del último tercio. En 64 pruebas PCM con vibrato y dinámica, a 70 ms la diferencia RMS respecto a la voz sin aire fue el 49,94–50,07 % de la anterior. No mide sonoridad percibida.

Una consonante enlazada o un cambio de vocal reinicia el cálculo de la duración disponible. Antes el aire podía alcanzar la sílaba anterior. Dividir una misma vocal conserva el flujo de aire. Con 180 ms solicitados, las vocales finales de 31,25, 60,42 y 150 ms recibieron 0, 483 y 1200 muestras respectivamente. En 18 pruebas con vibrato, dinámica y curvas de tono, el PCM previo coincidió con el control sin aire.

Compare los WAV dry y breath al mismo volumen (RMS 3000). Antes de una pausa o al final de la pista, la voz se mezcla con aire filtrado por la vocal. El coeficiente es lineal. Se usa como máximo el último tercio de la vocal ligada y se omiten tramos menores de 20 ms. Omitir la opción o usar cero conserva el PCM. Se rechazan valores inválidos, pistas duplicadas o no seleccionadas antes de escribir. Solo cambia el audio y el plan de la vista previa. La periodicidad no mide la naturalidad. Faltan pruebas auditivas y en DAW.

## zh

气声噪声由音轨和绝对帧位置决定，滤波器仍在每个尾音开始时重置。请重新生成启用气声的预览缓存。将尾音终点移动 ±1 tick（25 帧），在重叠的 20 ms 内提取气声，归一化相关系数从 −0.224～0.149 提高到 0.99996～0.99999。16 组对比仅衡量编辑稳定性，未评估听感。

此前末元音达到60毫秒时气声混合量会直接升至设定值。现在末元音不超过60毫秒时不加气声，70毫秒时采用设定值的一半，80毫秒起采用设定值。即使请求20毫秒气声，也按元音时长调整，仍限于末尾三分之一。在结合颤音和力度的64组PCM测试中，70毫秒时相对无气声版本的差值有效值为旧版的49.94%至50.07%。这不是主观响度测量。

连接中遇到辅音或元音变化时，从最后一个元音开始重新计算可用时长，避免尾气声延伸至前一音节。同一元音分段时仍保持气流连续。请求180毫秒时，末元音长31.25、60.42和150毫秒对应0、483和1200帧。结合颤音、力度和音高曲线的18组测试中，气声区间之前的PCM均与无气声对照一致。

请以固定音量比较 dry 和 breath 音频（均方根3000）。在休止前和音轨末尾，歌声逐渐混入经元音滤波的气声。混合量为线性系数。效果最多覆盖最后一个连续元音的后三分之一，不足20毫秒则跳过。省略或混合量为零时保留原始PCM。无效值、重复或未选轨道在输出前报错。仅改变预览音频和计划。周期性变化不能证明自然度，尚未听评或在实际 DAW 测试。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
