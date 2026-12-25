# offline-singing/0.2 · Leading audio

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/leading-audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/leading-audio.md) [![Español](../../../../../images/nav/lang-es.svg)](leading-audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/leading-audio.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/leading-audio.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Single selection](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py) · [Batch](../../../../../../examples/sdk/offline-singing/checkpoint_batch.py) · [Test](../../../../../../examples/sdk/offline-singing/check_leading_audio.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_repeat_fall.py repeat-test
python -B -X utf8 examples/sdk/offline-singing/check_leading_audio.py repeat-test pickup-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le
absolute frame    21000                24000                 28800
lead              | /s/                 | vowel                |
lower             | 3000 silent frames  | vowel                |
pickup-test/{extended,compact}/{revised,edit}/{0,1}/excerpt.wav
delayed.ostf      [21001,24000) → context [21000,96000) → first vowel 108000
~~~

## ja

[複数区間の合成](batch-context.md#ja) と単一区間の合成で、PCM本体の先頭から最初の音素までを指定できます。以前は再開点がないためエラーでした。元の要求の先頭から `resume` なしで合成し、指定した部分だけを切り出します。ホストは無音と決めつけず、保存済みPCMと照合します。最初の音素の開始位置からは従来どおり再開点を使います。

2設定、編集前後の2声部で、一括指定40件と単独指定16件が一致しました。主旋律の子音が62.5 ms先行します。別のスコアでは、先読み内に音素がない場合も2,999フレームが一致しました。音素がない要求を拒否された場合は既定でエラーです。[保存音声の利用](empty-playback.md#ja)を選べます。再開済みの入力から過去には戻れません。PCM本体外と余韻は対象外です。聴感、実DAW、リアルタイムは未評価です。

## en

The [batch](batch-context.md#en) and single-selection hosts now accept PCM body frames before the first phoneme. Previously this failed for lack of a checkpoint. Render from the original PCM origin without `resume`, slice the selection and compare with saved PCM. The host does not assume silence. At the first onset, normal checkpoint use resumes.

Forty batch selections and sixteen independent excerpts matched across two profiles, two voices and original and edited scores. The lead consonant starts 62.5 ms early. A separate score matched 2,999 frames with no phonemes in lookahead. Rejection of empty lists fails by default. See [verified playback](empty-playback.md#en). A resumed input cannot supply earlier audio. Tails and frames outside the body remain excluded. Listening, DAW and real-time use remain untested.

## es

La [síntesis por lotes](batch-context.md#es) y la individual admiten cuadros del cuerpo PCM anteriores al primer fonema. Antes faltaba un punto de control. Se sintetiza desde el origen sin `resume`, se recorta la selección y se compara con el PCM guardado sin asumir silencio. En el primer ataque se vuelve a usar el punto de control.

Coincidieron 40 selecciones por lotes y 16 individuales en dos perfiles y dos voces antes y después de editar. La consonante se adelanta 62,5 ms. En otro ejemplo coincidieron 2999 cuadros sin fonemas en la anticipación. El rechazo de listas vacías da error por defecto. Véase [reproducción verificada](empty-playback.md#es). No se puede retroceder desde una solicitud reanudada. Se excluyen cola y cuadros externos. Faltan pruebas de escucha, DAW y tiempo real.

## zh

[批量](batch-context.md#zh)和单段合成均支持首个音素前的PCM主体帧。此前因缺少检查点而报错。现在从原始PCM起点开始，不传 `resume`，截取选区后与已保存PCM核对，不假定静音。到达首个音素时恢复使用检查点。

两种配置、两个声部在编辑前后的40个批量选区和16个独立片段均一致。主唱辅音提前62.5 ms。另一份示例在前瞻内没有音素时也匹配了2999帧。拒绝空列表时默认报错。可选用[已验证回放](empty-playback.md#zh)。续算请求不能回到之前的帧。不含余音及主体外的帧。尚未评估听感、实际DAW和实时运行。
