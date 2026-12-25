# offline-singing/0.2 · negotiate.py · pcmDifference

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/pitch-dependency.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/pitch-dependency.md) [![Español](../../../../../images/nav/lang-es.svg)](pitch-dependency.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/pitch-dependency.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/pitch-dependency.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Test](../../../../../../examples/sdk/offline-singing/check_pitch_dependency.py) · [Engine](../../../../../../examples/sdk/offline-singing/parallel_vowels.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" gates
python -B -X utf8 "$d/check_graded_s.py" gates/mixed-lengths.ostf pickup
python -B -X utf8 "$d/check_pitch_dependency.py" pickup/pickup.ostf comparison
Get-Content comparison/compact/edited/0.report.json
~~~

~~~text
Windows x64 · CPython 3.12.14 · mono s16le · 48000 Hz · --graded-s
absolute       19128       26520        26880                    54240
replaced       [             /s/        | /i/ →                    )
lead.2 pitch                            −200 → 0 cents
voice          first change   exclusive end   changedFrameCount
compact  70         26525          54237            27684
extended 70         26531          54239            27677
compact  69         26889          54239            27342
lower                null           null                0
comparison/{compact,extended}/{base,edited}.wav · RMS 2048 ± 0.1
~~~

## ja

[休符前の母音の減衰](rest-release.md#ja)

[子音の補正](graded-s.md#ja)が母音の音程編集で変わる例です。negotiate.py の --reuse で以前の声部を検証した場合、partial と reused の各報告に pcmDifference が加わります。余音を含むPCMの最初の差から最後の差の直後までを絶対フレームの半開区間 [startFrame, endFrame) で示します。changedFrameCount は区間内で実際に異なるフレームだけを数えます。同一なら両端は null、全体合成では項目を省略します。比較音声の音量調整前に測ります。

両歌手の編集と取り消しで主旋律の差分合成と下声の再利用が全体合成に一致しました。MIDI 69では先行子音に差が出ません。replacedFrames は安全に置換した範囲です。PCM差から聴感差や音源の分離は判定できません。実機DAW、リアルタイム、聴感は未評価です。

## en

[Vowels before rests](rest-release.md#en)

A pitch edit can alter [preceding consonant gain](graded-s.md#en). With --reuse, negotiate.py adds pcmDifference to partial and reused reports after checking the previous stem. Absolute [startFrame, endFrame) spans the first through last unequal PCM frame including the tail. changedFrameCount counts only differing frames. Identical audio has null endpoints. Full renders omit the field. Measurement precedes audition gain.

For both singers the edited and reverted lead, reused lower voice and mixes matched full renders. The MIDI 69 pickup stayed identical. replacedFrames describes the safe replacement interval. PCM differences establish neither audibility nor isolation. DAWs, real-time use and listening remain untested.

## es

[Vocales antes de silencios](rest-release.md#es)

Editar el tono puede alterar la [ganancia de la consonante anterior](graded-s.md#es). Con --reuse, negotiate.py añade pcmDifference a los informes partial y reused tras verificar la voz anterior. El intervalo absoluto [startFrame, endFrame) abarca las diferencias de PCM incluida la cola. changedFrameCount cuenta solo los fotogramas distintos. Si coinciden, ambos límites son null. La síntesis completa omite el campo. Se mide antes de igualar el volumen.

En ambas voces de cantante, la edición, la reversión, la voz inferior reutilizada y las mezclas coincidieron con la síntesis completa. La consonante de MIDI 69 quedó idéntica. replacedFrames indica el intervalo sustituido. La diferencia no prueba audibilidad ni aislamiento. Sin evaluar DAW, tiempo real ni escucha.

## zh

[休止前的元音](rest-release.md#zh)

编辑音高可能改变[前置辅音增益](graded-s.md#zh)。使用 --reuse 时，negotiate.py 验证原声部后，在 partial 和 reused 报告中加入 pcmDifference。绝对帧区间 [startFrame, endFrame) 从首个差异覆盖到最后一个差异，包含尾音。changedFrameCount 只计算不同的帧。相同时两端为 null，完整合成省略此字段。测量在试听音量匹配前进行。

两位歌手的编辑、撤销、复用的下声部和混音均与完整合成一致。MIDI 69 的前置辅音未变。replacedFrames 表示安全替换范围。PCM 差异不能证明可听性或音源分离。尚未评估实际 DAW、实时运行和听感。
