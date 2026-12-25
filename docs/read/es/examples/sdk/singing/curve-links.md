# IPA · ɯ → ɑ · cents

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/curve-links.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/curve-links.md) [![Español](../../../../../images/nav/lang-es.svg)](curve-links.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/curve-links.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/curve-links.md)

[Español](#es)


[ɑ → y · +2 dB](join-level.md) · [25 ms](short-links.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_curve_links.py) · [Host](../../../../../../examples/sdk/singing/refresh.py) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [IPA](timed-ipa.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_curve_links.py build/curve-join24
python -X utf8 examples/sdk/singing/preview.py build/curve-take --score build/curve-join24/curves.ostf --tracks lead lower --timed-ipa --independent-attacks --vowel-link lead lead.a lead.1 120 --vowel-link lower lower.a lower.1 120
```

```python
# examples/sdk/singing
from check_curve_links import source, CAST, LINKS
from refresh import PreviewSession
pcm, report = PreviewSession().render(source(), CAST, timed_ipa=True, vowel_links=LINKS)
assert [(r["startFrame"], r["frameCount"]) for r in report["vowelLinks"]] == [(28560, 2880)] * 2
```

```text
MIDI                    ɯ            →           ɑ
lead                 69 + 100 cents  |  71 − 100 cents
lower                57 + 100 cents  |  59 − 100 cents
frames           28200     29280   30000    30720   31800
lead PCM         69.921    69.973  69.998   70.000  70.000
lower PCM        58.000    58.000  58.000   58.000  58.000
```

Windows x64 · CPython 3.12.14 · 24 kHz PCM16 · [10500,54000) · RMS 3000

## en

Link two touching vowels while preserving authored pitch outside the transition. The example uses a linear bend on the lead and steps on the lower part. The table estimates pitch from each solo. Compare separate.wav and linked.wav at 0.8125 s in the excerpts. The CLI renders the full score.

In the transition the active curve follows song time. The opposite side holds its nearest sounding value. A missing curve contributes zero cents. Blend both offsets with the same smoothstep as the MIDI pitch glide, then apply optional vibrato once. A step at the exclusive end is outside the note. Editing the second curve can change the preceding vowel. The session refreshes the connected block. MIDI contains neither curve nor link. No listening, DAW or real-time test.

## ja

音程曲線を持つ隣接母音をつなぎます。主旋律は直線補間、低声部は段階変化です。表は各声部の波形から推定した音高です。separate.wav と linked.wav は抜粋の先頭から0.8125秒で「す」から「ah」へ移ります。CLI例は曲全体を出力します。

連結中は発音中のノートの曲線を曲の時刻に沿って読み、反対側は境界に最も近い発音フレームの値を保ちます。曲線がない側は0セントです。両側の補正値をノートの音程移行と同じ滑らかな比率で混ぜ、ビブラートはその後に一度だけ加えます。終了位置ちょうどの段階変化は直前の音に含めません。後ろの曲線を編集すると前の母音も変わり得るため、連結した区間を再合成します。移行区間外では元の曲線を使います。MIDIには曲線と連結設定を保存しません。聴感、実DAW、リアルタイムは未検証です。

## es

Enlace dos vocales contiguas. La melodía usa una curva lineal y la voz grave, escalones. La tabla estima la altura de cada voz por separado. Compare separate.wav y linked.wav a los 0,8125 s. La CLI genera la canción completa.

Durante el enlace, la curva activa sigue el tiempo de la canción. La otra mantiene el valor sonoro más cercano. Sin curva se usan cero cents. Se mezclan ambas correcciones con la misma transición suave de la altura MIDI y se aplica el vibrato una sola vez. El escalón en el extremo final exclusivo no cuenta. Fuera del enlace se respeta la curva original. Editar la segunda curva puede afectar a la vocal anterior, por lo que se recalcula el bloque enlazado. MIDI omite curvas y enlaces. Sin escucha, DAW ni tiempo real.

## zh

连接带音高曲线的相邻元音。主声部采用线性插值，低声部采用阶梯变化。表中音高从各声部的波形单独估算。对比 separate.wav 和 linked.wav 中 0.8125 秒处的连接。命令行示例输出整首歌。

连接期间，当前音符的曲线按歌曲时间推进，另一侧保持离边界最近的发音帧数值。缺少曲线时使用零音分。两侧偏移采用与 MIDI 音高滑动相同的平滑权重，最后仅叠加一次颤音。终点处的阶梯变化不计入当前音符。连接区间外保持原曲线。修改后一个音符的曲线可能影响前一个元音，因此会重新合成整个连接区间。MIDI 不保存曲线和连接设置。未试听或验证实际 DAW 和实时运行。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
