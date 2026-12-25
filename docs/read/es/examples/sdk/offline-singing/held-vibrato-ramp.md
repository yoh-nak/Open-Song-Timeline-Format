# /mi/ · offline-singing/0.2 · --held-vibrato-ramp

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/held-vibrato-ramp.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/held-vibrato-ramp.md) [![Español](../../../../../images/nav/lang-es.svg)](held-vibrato-ramp.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/held-vibrato-ramp.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/held-vibrato-ramp.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_held_vibrato_ramp.py) · [Single nucleus](nucleus-vibrato.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_held_vibrato_ramp.py held
~~~

~~~text
48 kHz       120 BPM             60.01 BPM
frame   21000 24000    30000   36000 38400          52797
one       /m/ |------------------/i/------------------|
three     /m/ |---/i/----|------/i/----|-----/i/------|
lead pitch (cents relative to MIDI 79), 28797 frames
             --vibrato-join       + --held-vibrato-ramp
compact      −0.032…+0.136         −21.910…+13.113
extended     −0.039…+0.188         −21.967…+13.071
~~~

## ja

「み」を複数の音符に分けても、同じ母音を伸ばす間は合計時間に応じてビブラートを深くします。参照CLIの `--vibrato-join` に `--held-vibrato-ramp` を追加します。標準の開始設定で400〜600 msの間に深くなります。ピッチカーブ付きの音符と再発音は連結しません。エンジンIDが変わるため再合成してください。

Windows x64、CPython 3.12.14。2種類のシンガーで同音高の1音と3音を比較し、500 msと約600 msで主旋律のPCMが一致しました。8区間の再開結果と状態も一致。長さの編集時は主旋律を全体合成し、下声を再利用しました。`held/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--held-vibrato-ramp` to `--vibrato-join` in the reference CLI. A connected vowel uses cumulative duration, with a 400–600 ms depth ramp at default onset. Scored pitch curves and reattacks interrupt the run. Render again for the changed engine ID.

Windows x64, CPython 3.12.14. Two profiles, Japanese /mi/, one versus three same-pitch notes. Lead PCM matched at 500 ms and near 600 ms. Eight resumes matched audio and state. A length edit rerendered the entire lead and reused the lower stem. Compare level-matched pairs in `held/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--held-vibrato-ramp` a `--vibrato-join` en la CLI de referencia. La profundidad crece entre 400 y 600 ms de duración acumulada con el inicio predeterminado. Las curvas de tono y los nuevos ataques interrumpen la unión. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Dos perfiles, /mi/ en japonés, una nota frente a tres del mismo tono. PCM principal idéntico a 500 ms y cerca de 600 ms. Ocho reanudaciones idénticas en audio y estado. Al editar la duración se sintetizó toda la voz principal y se reutilizó la grave. Pares nivelados en `held/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--vibrato-join` 添加 `--held-vibrato-ramp`。默认起振设置下，颤音深度随连续元音的累计时长在400至600毫秒之间渐增。已有音高曲线和重新起音会中断连接。引擎标识改变后需重新合成。

Windows x64、CPython 3.12.14。两个音色分别用一个和三个同音高音符演唱日语 /mi/。500毫秒及接近600毫秒时主旋律PCM一致。8次恢复的音频和状态一致。编辑时长后重新合成整个主旋律，复用低声部。可在 `held/compare.html` 比较音量匹配的样本。听感、DAW和实时运行尚未验证。
