# offline-singing/0.2 · checkpoint_batch.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/batch-pcm.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/batch-pcm.md) [![Español](../../../../../images/nav/lang-es.svg)](batch-pcm.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/batch-pcm.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/batch-pcm.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/checkpoint_batch.py) · [Two voices](../../../../../../examples/sdk/offline-singing/check_repeat_fall.py) · [Single interval](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_repeat_fall.py repeat-test
~~~

~~~text
checkpoint_batch.py FOLDER INDEX RANGES.json DEST ENGINE [ARGS...]
RANGES.json = [[155040,203040],[104544,108000],[149040,155040],
               [108000,149040],[203040,203520],[154800,155280],[149040,155040]]
DEST/0/excerpt.wav  DEST/0/excerpt.json  …  DEST/6/
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · 100 BPM
104544    108000               149040      155040             203040   203520
| A4    → A3                   | 125 ms    | A4             → A3          |
|                              |   rest    |                              |
                 10 ms RMS crest (dB), bridge → adaptive
extended        2.98 → 2.06                               3.12 → 1.95
compact         0.83 → 0.83                               4.61 → 2.55
repeat-test/compare.html
~~~

## ja

[下降フレーズ](sweep-fall.md#ja) を休符の前後で確認する外部ホスト例です。保存済みレンダーのフォルダー、声部番号（0始まり）、絶対フレームの半開区間を並べたJSON、新規出力先、信頼できるエンジンの起動コマンドを指定します。重なる区間と隣接区間をまとめ、各まとまりを1回合成します。重複も含めて入力順にWAVとJSONを保存します。診断は合成範囲全体に対応します。空の指定、PCM本体外の区間、能力やPCMの不一致はエラーです。余韻は指定できません。

2設定で各2回、7区間を1回の合成にまとめ、計28区間が保存済みの全曲合成と一致しました。休符途中からの再開4件も一致しました。90 BPMへのテンポ編集後に末音を半音上げると、主旋律を再利用し、下声部だけ部分合成しました。両声部とミックスは新規合成と一致しました。聴感、実DAW、リアルタイムは未評価です。

## en

This external host checks [descending phrases](sweep-fall.md#en) around a rest. Supply a saved render folder, zero-based stem index, JSON list of absolute half-open frame ranges, new destination and trusted engine command. Each overlapping or adjacent group gets one render. WAV and JSON outputs preserve input order and duplicates. Diagnostics cover the full context. Empty lists, ranges outside the PCM body including the tail, capability changes and PCM differences fail.

Two profiles and two runs each yielded 28 matching clips in four groups of seven. Four independent mid-rest resumes matched. After the 90 BPM edit, raising the last note one semitone reused the lead and partially rendered the lower voice. Both stems and mix matched fresh renders. Listening, DAW and real-time use remain untested.

## es

Este anfitrión externo comprueba [descensos](sweep-fall.md#es) separados por una pausa. Indique carpeta de síntesis, índice desde cero, lista JSON de intervalos absolutos en cuadros con fin excluido, destino nuevo y comando de motor fiable. Cada grupo de intervalos contiguos o superpuestos se sintetiza una vez. Los WAV y JSON conservan orden y duplicados. Los diagnósticos abarcan el contexto. Se rechazan listas vacías, intervalos fuera del cuerpo PCM incluida la cola y diferencias de capacidades o PCM.

Con dos perfiles y dos ejecuciones por perfil coincidieron los 28 fragmentos en cuatro grupos de siete y cuatro reanudaciones dentro de la pausa. Tras cambiar a 90 BPM y luego subir la última nota un semitono, se reutilizó la voz principal y se sintetizó parcialmente la grave. Ambas voces y la mezcla coincidieron con la síntesis completa. Faltan pruebas de escucha, DAW y tiempo real.

## zh

此外部宿主示例检查休止前后的[下行乐句](sweep-fall.md#zh)。依次指定已保存的合成目录、从零开始的声部序号、绝对帧左闭右开区间JSON列表、新目录及可信引擎命令。相邻或重叠区间每组合成一次。WAV和JSON保留输入顺序和重复项。诊断涵盖整个上下文。拒绝空列表、超出PCM主体的区间（含余音）、能力或PCM不一致的结果。

两种配置各测试两次，四组各七段共28段及四次休止中途续算均与完整结果一致。变速至90 BPM后再将末音提高半音，主唱复用，仅对低声部局部合成。两声部和混音与重新合成一致。尚未评估听感、实际DAW及实时运行。
