# /mi/ · offline-singing/0.2 · --wide-held-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wide-held-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wide-held-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](wide-held-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wide-held-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wide-held-slide.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_wide_held_slide.py) · [Held vibrato](held-vibrato-ramp.md) · [--held-offset-slide](../phoneme-window/held-offset-slide.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_wide_held_slide.py wide
~~~

~~~text
48 kHz     120 BPM               60 BPM
frame      24000       30000    36000 38400           52800
MIDI       66  ────╱   79  ───────╲   66  ∿∿∿∿∿∿∿
glide           62.5 ms         72 ms
max oscillator step (cents/frame)     off       on
66 → 79                              1300      0.650
79 → 66                              1300      0.565 (upper bound)
~~~

## ja

参照CLIで `--held-vibrato-ramp` に `--wide-held-slide` を加えると、一つの歌詞の同じIPA母音を伸ばす間、6半音を超える移行に最長72 msを使います。上限は18半音、直前の母音の半分までです。休符、再発音、指定済みピッチカーブにはこの拡張を適用しません。エンジンIDが変わるので再合成してください。

Windows x64、CPython 3.12.14。日本語「み」の13半音の上下を2音色で合成。下降後のWAVで音程の振れ幅は33.77、33.85セントでした。途中再開4区間のPCMと状態が一致。中間音をMIDI 78に編集すると主旋律を全体合成し、下声を再利用しました。1〜19半音は移行判定を試験。`wide/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--wide-held-slide` to `--held-vibrato-ramp` in the reference CLI. A continuous IPA vowel in one lyric unit can take up to 72 ms for intervals above six semitones, capped at 18 semitones and half the preceding vowel. Gaps, reattacks and authored pitch curves exclude the extension. Render anew for the changed engine ID.

Windows x64, CPython 3.12.14. Two profiles sang Japanese /mi/ up and down 13 semitones. Post-fall WAV pitch spans were 33.77 and 33.85 cents. Four resumes matched PCM and state. Changing the middle note to MIDI 78 rerendered the entire lead and reused the lower voice. Eligibility tested over 1–19 semitones. Level-matched pairs in `wide/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--wide-held-slide` a `--held-vibrato-ramp` en la CLI de referencia. En una misma vocal IPA de una unidad de letra, los intervalos de más de seis semitonos admiten hasta 72 ms. Límites de 18 semitonos y la mitad de la vocal anterior. Se excluyen pausas, nuevos ataques y curvas de tono escritas. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Dos perfiles cantaron /mi/ en japonés con subida y bajada de 13 semitonos. Oscilación en el WAV tras la bajada de 33,77 y 33,85 cents. Cuatro reanudaciones idénticas en PCM y estado. Al cambiar la nota central a MIDI 78 se sintetizó la voz principal completa y se reutilizó la grave. Criterios probados de 1 a 19 semitonos. Pares nivelados en `wide/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--held-vibrato-ramp` 添加 `--wide-held-slide`。同一歌词单元中持续相同IPA元音时，超过6个半音的过渡最长72毫秒，限18个半音和前一元音时长的一半。休止、重新起音和已有音高曲线不应用此扩展。引擎标识改变后需重新合成。

Windows x64、CPython 3.12.14。两种音色演唱日语 /mi/，上行和下行各13个半音。下降后WAV音高变化范围为33.77和33.85音分。4次恢复的PCM和状态一致。中间音改为MIDI 78后重新合成整个主旋律，复用低声部。测试了1至19个半音的适用条件。`wide/compare.html` 提供音量匹配的样本。听感、DAW和实时运行尚未验证。
