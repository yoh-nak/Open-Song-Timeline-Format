# OSTF multi-rests 0.25.0-rc.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/multi-rests/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/multi-rests/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/multi-rests/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/multi-rests/README.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [API](#api)

Machine-assisted guide / 機械支援 / Traducción asistida / 机器辅助

<a id="ja"></a>
## 日本語

[再生中の小節の前で休みを分割](#split-playhead) · 複小節休符を現在の小節の直前で分け、前後をそれぞれ2小節以上のまとまりとして表示します。 0.25.0-rc.1 · 候補。1パートの固定演奏順。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[再生中の小節を開く](#reveal-playhead) · 複小節休符から再生中の小節を開き、前後で2小節以上続く休みをまとめ直します。 0.23.0-rc.1 · 候補。1パートの固定演奏順。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[複小節休符の再生位置](#rest-playhead) · 演奏順の Tick から、保存済みの複小節休符の何小節目にいるかを取得します。 [0.22.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.22.0-rc.1) · 公開プレビュー。1パート、固定の演奏順に限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[再生位置から音符を探す](#playhead) · 再生中の声部で、タイのどの音符を強調表示するかを小節・譜表・イベント ID から判断できます。 [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · 公開プレビュー。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[反復時の発音位置を確認](#phrase-visits) · 選択した声部の音符が演奏順のどこで鳴るかを、元の音符 ID と再生 Tick で確認できます。 0.18.0-rc.1 · 候補。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズの移調](#transpose-phrase) · 指定した声部の和音と後続音を半音単位でまとめて移調します。タイ、強弱記号、他声部と調号を保ちます。 [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · 公開プレビュー。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズの伸縮](#stretch-phrase) · 選択範囲の始点を固定し、音の長さと間隔を同じ比率で伸縮します。整数 Tick に収まらない場合は変更しません。 0.16.0-rc.1 · 候補。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズ削除](#delete-phrase) · 1声部の和音と後続音をまとめて削除し、後続の小節や他声部の位置を保ちます。空いた小節は指定範囲で複小節休符にまとめられます。 0.15.0-rc.1 · 候補。1パート限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズ移動](#move-phrase) · 0.14.0-rc.1 候補。上声部の和音と次の音を間隔ごと移動します。元の範囲と重なっても音符 ID と下声部を保ち、小節線でタイを付け直します。 (Python SDK 1.1.27, Windows x64 CLI)

[フレーズを複製する](#phrase) · 0.13.0-rc.1 候補。公開 Python SDK 1.1.27 の参照例です。先頭の休みを含めて三和音と後続音をまとめて複製し、音の間隔と下声を保ちます。複製先の範囲に同じ声部の音があれば、操作全体を拒否します。実DAWでは未検証です。

[音符や和音を複製する](#copy) · 0.12.0-rc.1。公開 Python SDK 1.1.27 の参照例です。上声の三和音を別の位置に複製すると、元の音と下声を保ったまま、複製先の小節線にタイが3本付きます。強弱記号は元の位置だけに残ります。実DAWでは未検証です。

[音符と和音の開始位置を移動する](#move) · 0.11.0-rc.1。公開 Python SDK 1.1.27 の参照例です。上声の三和音を小節線にまたがる位置へ動かすと、3音にタイが付きます。下声は元の位置に残り、後ろの2小節は長休符のままです。実DAWでは未検証です。

[和音の各音に別々の音高を指定する](#revoice) · 0.10.0-rc.1。公開 Python SDK 1.1.27 の参照例です。ド・ミ・ソのミを残し、ドをラに、ソをファに一度で変更できます。音の高低が入れ替わっても、タイと強弱記号は元の音符IDに結び付きます。実DAWでは未検証です。

[和音の一部を移調する](#transpose-tones) · 0.9.0-rc.1。公開 Python SDK 1.1.27 の参照例です。ド・ミ・ソのミとソを同時に3半音上げると、ド・ソ・ラ♯になります。タイ、強弱記号、後続の長休符を保ちます。実DAWでは未検証です。

[和音から複数の音を削除する](#delete-tones) · 0.8.0-rc.1。公開 Python SDK 1.1.27 の参照例です。三和音からミとソを一度に削除しても、ドのタイと強弱記号は残ります。全音を削除して範囲を指定すると、全声部が休む小節を長休符にまとめます。実DAWでは未検証です。

[和音に音を追加する](#add-tone) · 0.7.0-rc.1。公開 Python SDK 1.1.27 の参照例です。小節線をまたぐレにファ♯を重ねると、両方にタイが付きます。声部と表示先の譜表を引き継ぎ、後ろの長休符を保ちます。実DAWでは未検証です。

[和音の移調と音価変更](#chord) · 0.6.0-rc.1。公開 Python SDK 1.1.27 を使う参照例です。上声のミを選んでド・ミ・ソを長2度上げ、小節線を越えて伸ばすと、レ・ファ♯・ラの各音にタイが付きます。下声と後ろの3小節の長休符は保たれます。実DAWでは未検証です。

[Source Tick での小節展開と音符の変更](#change) · 0.5.0-rc.1。単体で指定区間と重なる長休符の小節を展開できます。公開 Python SDK 1.1.27 を使う参照例では、開始位置を保ったまま音高と長さを変更できます。下声の音を伸ばすとタイが付き、後ろの2小節は長休符のままです。実際のDAWでは未検証です。

[選択範囲の再グループ化と音符削除](#delete)を0.4で追加しました。全声部が休む区間を選択範囲内でまとめ直し、拍子変更や反復で区切ります。既存の長休符の一部だけを選んだ場合は範囲を広げてください。公開Python SDK 1.1.27を使う参照例では、履歴がなくても声部と音符のIDで1音を削除できます。削除だけなら元の区切りを保ち、範囲を指定した場合だけ再グループ化します。入力音に付いた強弱記号を失う場合は編集を拒否します。

0.3の[小節の展開と音符入力](#entry)では、編集する小節だけを長休符から外します。残りが2小節以上なら長休符を保ち、1小節なら通常の全小節休符を表示します。展開は単体で使えます。音符入力の参照例には公開Python SDK 1.1.27が必要です。入力音の開始を含み終了を含まないSource Tick範囲を指定します。展開と入力はまとめて取り消せます。

DAWのパート譜で複小節休符を提案します。Python 3.11以上でこのフォルダーを開き、下の例を実行します。読取APIはスコアを変更しません。先頭小節のSource Tickを明示し、候補の小節IDと原本のSHA-256を照合して表示してください。反復後の位置を渡さないでください。保存済みの区切りは保持します。

0.2の[編集API](#edit)では、表示する候補だけを選んで別のスコア候補を作れます。範囲を変えるには、元の小節ID列を remove に、新しい列を add に指定します。分割・結合も1回の操作として取り消せます。採用前に原本の一致を確認し、採用後は再読込してください。旧拡張は事前に明示的な移行が必要です。

図の数字は記譜順の添字です。弱起と下声部に音のある小節は除外し、拍子変更と反復の境界で区切ります。4区間をまとめても11小節、21個の休符、1音が残ります。音の位置は原本で10080、反復後で16800です。

公開仕様OSTF 6.0.0で個々の休符、拍子、反復、演奏順を保存できます。複小節休符の表示には開発版D6-113を使います。公開仕様向けに表示を外すと範囲ごとに警告します。MusicXML 4.0では範囲を往復できますが、記号の描き分けは失われます。往復例では元スコアのIDと演奏計画を保持します。別の楽曲や小節の対応が未確認のデータは比較しないでください。

<a id="en"></a>
## English

[Split a rest before the playing bar](#split-playhead) · Divide a saved rest at the start of the playing measure. Each side must retain at least two bars. 0.25.0-rc.1 · Candidate. One part, fixed visits. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Reveal the playing measure](#reveal-playhead) · Open the playing bar in a saved multi-measure rest. Keep remaining runs of two or more grouped. 0.23.0-rc.1 · Candidate. One part, fixed visits. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Follow a multi-measure rest](#rest-playhead) · Locate the current bar within a saved rest group by Performance Tick. [0.22.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.22.0-rc.1) · Public preview. One part, fixed visits. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Locate sounding notes](#playhead) · Find the measure, staff and current tied fragment for each sounding note in a voice. [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · Public preview. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Inspect repeated notes](#phrase-visits) · Find the playback positions of a written selection by voice, retaining note IDs and visit IDs. 0.18.0-rc.1 · Candidate. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Transpose a phrase](#transpose-phrase) · Shift chords and later notes by whole semitones in one voice. Keep ties, dynamics, other voices and the key signature. [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · Public preview. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Stretch a phrase](#stretch-phrase) · Scale durations and spacing around the fixed selection start. Reject fractional ticks. 0.16.0-rc.1 · Candidate. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Delete a phrase](#delete-phrase) · Erase a chord and later notes in one voice. Keep later bars and other voices in place. Optionally group the empty bars into multi-measure rests. 0.15.0-rc.1 · Candidate. One part. No DAW or rendering test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Move a phrase](#move-phrase) · 0.14.0-rc.1 candidate. Shift a chord and the following note together, even across their old positions. Keep IDs, spacing and the lower voice. Rebuild ties at barlines. (Python SDK 1.1.27, Windows x64 CLI)

[Copy a phrase](#phrase) · 0.13.0-rc.1 candidate. The Python SDK 1.1.27 example copies a triad and a later note with their leading silence and spacing. The bass stays in place. A note anywhere in the destination voice within the target range blocks the entire edit. No DAW tested.

[Copy a note or chord](#copy) · 0.12.0-rc.1. The Python SDK 1.1.27 example copies a triad across a barline with three new ties. The original notes, bass and dynamics stay in place. No DAW tested.

[Move a note or chord](#move) · 0.11.0-rc.1. The Python SDK 1.1.27 example moves an upper triad across a barline. All three notes get ties, the bass stays in place and the following two bars stay grouped. No DAW tested.

[Assign individual chord pitches](#revoice) · 0.10.0-rc.1. The Python SDK 1.1.27 example holds E in C–E–G while moving C to A and G to F in one edit. Ties and dynamics follow note IDs across pitch crossings. No DAW tested.

[Transpose selected chord members](#transpose-tones) · 0.9.0-rc.1. In the Python SDK 1.1.27 example, raising E and G together by three semitones changes C–E–G to C–G–A♯. Ties, dynamics and the following grouped rest remain intact. No DAW tested.

[Delete several chord members](#delete-tones) · 0.8.0-rc.1. In the Python SDK 1.1.27 example, deleting E and G together preserves the ties and dynamic on C. Delete all members and specify a range to group bars silent in all voices. No DAW tested.

[Add a chord member](#add-tone) · 0.7.0-rc.1. In the Python SDK 1.1.27 example, add F♯ to a D crossing the barline. Both pitches have ties on the same display staff and in the same voice. The following grouped rest stays intact. No DAW tested.

[Transpose and resize a chord](#chord) · 0.6.0-rc.1. In the Python SDK 1.1.27 example, select E to raise C–E–G by two semitones and extend it across a barline. D–F♯–A each get a tie. The lower voice and a three-bar rest remain intact. No DAW tested.

[Reveal by Source Tick and change a note](#change) · 0.5.0-rc.1. The standalone tool reveals grouped bars in a selection. The Python SDK 1.1.27 example changes pitch and duration at a fixed onset. Extending the lower note adds one tie and leaves two bars grouped. No DAW tested.

Version 0.4 adds [selection regrouping and note deletion](#delete). Regroup silent runs across all voices inside the selection, splitting at meter and repeat boundaries. Include the whole of each touched group. The optional Python SDK 1.1.27 example deletes one attack by voice and note ID without prior history. Existing boundaries stay intact unless a regroup range is given. A dependent dynamic prevents deletion.

The 0.3 [bar reveal and note entry](#entry) operation exposes only selected measures. Remaining runs of at least two bars stay grouped. A single bar shows its full rest. Reveal works independently. The optional note-entry example uses the published Python SDK 1.1.27 and a half-open Source Tick interval. Undo restores the entire original in one step.

Run the examples in this folder with Python 3.11 or later. Supply the first written measure’s Source Tick. Match the source digest and measure IDs before displaying suggestions in a part. Saved boundaries stay intact. Inspection makes no edits.

The 0.2 [editing API](#edit) stages selected groups as a separate score. For a resize, remove the complete old sequence of IDs and add the new one. A split or merge is one undo step. Check source identity before adoption and inspect again afterwards. Explicitly migrate legacy extensions first.

The figure uses written indices. The pickup and lower-voice note interrupt silence. A meter change and repeat edges split runs. The score retains 11 measures, 21 rests and one attack at source tick 10080, performed at 16800.

Published OSTF 6.0.0 carries the individual rests, meter, repeats and play order. Grouped display requires development amendment D6-113. Flattening reports each lost range. MusicXML 4.0 preserves the tested groups but the symbol choice is lost on return. The example retains IDs and the performance plan in the original score. Compare only host-aligned copies of the same music.

<a id="es"></a>
## Español

[Dividir un silencio antes del compás actual](#split-playhead) · Divida el silencio al inicio del compás en reproducción. Cada lado debe conservar al menos dos compases. 0.25.0-rc.1 · Candidato. Una parte y visitas fijas. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Mostrar el compás en reproducción](#reveal-playhead) · Abra el compás actual de un silencio guardado. Los tramos de dos o más compases siguen agrupados. 0.23.0-rc.1 · Candidato. Una parte y visitas fijas. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Seguir un silencio de varios compases](#rest-playhead) · Localice el compás actual dentro de un silencio guardado a partir del tick de reproducción. [0.22.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.22.0-rc.1) · Versión preliminar pública. Una parte y visitas fijas. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Localizar notas en reproducción](#playhead) · Identifique el compás, el pentagrama y el fragmento de cada nota ligada que suena en una voz. [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · Versión preliminar pública. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Consultar notas repetidas](#phrase-visits) · Localice cada aparición de las notas de una voz en la reproducción mediante los identificadores de nota y de visita. 0.18.0-rc.1 · Candidato. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Transportar una frase](#transpose-phrase) · Transporte los acordes y las notas siguientes de una voz por semitonos. Conserve las ligaduras de prolongación, los matices, las demás voces y la armadura. [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · Versión preliminar pública. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Estirar o comprimir una frase](#stretch-phrase) · Ajuste las duraciones y los intervalos de tiempo sin mover el inicio de la selección. Se rechazan los ticks fraccionarios. 0.16.0-rc.1 · Candidato. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Borrar una frase](#delete-phrase) · Borre un acorde y notas posteriores de una voz sin desplazar los compases ni las demás voces. Puede agrupar los compases vacíos en silencios de varios compases. 0.15.0-rc.1 · Candidato. Una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Mover una frase](#move-phrase) · Candidato 0.14.0-rc.1. Desplace un acorde y la nota siguiente incluso sobre su posición anterior. Se conservan los identificadores, la separación y la voz inferior. Las ligaduras de prolongación se recalculan en las barras de compás. (Python SDK 1.1.27, Windows x64 CLI)

[Copiar una frase](#phrase) · Candidato 0.13.0-rc.1. El ejemplo con el SDK de Python 1.1.27 copia una tríada y una nota posterior conservando el silencio inicial y la separación. El bajo se mantiene. Si hay una nota en el intervalo de destino de la misma voz, se rechaza toda la operación. Sin prueba en una DAW.

[Copiar una nota o un acorde](#copy) · 0.12.0-rc.1. El ejemplo con el SDK de Python 1.1.27 copia una tríada sobre una barra de compás con tres ligaduras de prolongación. Las notas originales, el bajo y la dinámica se mantienen en su lugar. Sin prueba en una DAW.

[Mover una nota o un acorde](#move) · 0.11.0-rc.1. En el ejemplo con el SDK de Python 1.1.27, al mover la tríada superior sobre una barra de compás, las tres notas reciben ligaduras de prolongación. El bajo queda en su sitio y los dos compases siguientes siguen agrupados. Sin prueba en una DAW.

[Asignar alturas individuales a un acorde](#revoice) · 0.10.0-rc.1. El ejemplo con el SDK de Python 1.1.27 mantiene mi en do–mi–sol y cambia do por la y sol por fa en una operación. Las ligaduras y la dinámica conservan su vínculo con cada nota aunque cambie el orden de las alturas. Sin prueba en una DAW.

[Transportar notas seleccionadas de un acorde](#transpose-tones) · 0.9.0-rc.1. En el ejemplo con el SDK de Python 1.1.27, subir mi y sol tres semitonos a la vez transforma do–mi–sol en do–sol–la♯. Se conservan las ligaduras, la dinámica y el silencio de varios compases que sigue. Sin prueba en una DAW.

[Eliminar varias notas de un acorde](#delete-tones) · 0.8.0-rc.1. En el ejemplo con el SDK de Python 1.1.27, al borrar mi y sol a la vez se conservan las ligaduras y la dinámica de do. Al borrar todas las notas del acorde, indique un rango para agrupar los compases en silencio en todas las voces. Sin prueba en una DAW.

[Añadir una nota al acorde](#add-tone) · 0.7.0-rc.1. En el ejemplo con el SDK de Python 1.1.27, al añadir fa♯ a un re que cruza la barra de compás, ambas notas quedan ligadas en la misma voz y pentagrama. Se conserva el silencio de varios compases que sigue. Sin prueba en una DAW.

[Transportar un acorde y cambiar su duración](#chord) · 0.6.0-rc.1. En el ejemplo con el SDK de Python 1.1.27, seleccione mi para subir do–mi–sol dos semitonos y prolongar el acorde hasta el compás siguiente. Re, fa♯ y la reciben una ligadura cada uno. Se conservan la voz inferior y el silencio de tres compases. Sin prueba en una DAW.

[Desplegar por Source Tick y modificar una nota](#change) · 0.5.0-rc.1. La herramienta independiente despliega los compases agrupados que toca la selección. El ejemplo con el SDK de Python 1.1.27 cambia la altura y la duración sin mover el inicio. Al prolongar la voz inferior se añade una ligadura de prolongación y quedan dos compases agrupados. Sin prueba en una DAW.

La versión 0.4 añade [reagrupación y borrado de notas](#delete). Agrupa silencios de todas las voces solo dentro de la selección y separa cambios de compás y repeticiones. Incluya los grupos completos. El ejemplo con Python SDK 1.1.27 elimina una nota por voz e identificador sin historial. Solo reagrupa si se indica un intervalo. Una dinámica vinculada impide borrar la nota.

La [apertura e inserción de notas](#entry) de 0.3 separa los compases elegidos. Conserva grupos de dos o más y deja el silencio normal en un compás aislado. La apertura es independiente. El ejemplo de inserción requiere el SDK de Python 1.1.27 y usa ticks de origen con fin excluido. Una sola acción deshace ambos cambios.

Use Python 3.11 o posterior en esta carpeta. Indique el tick de origen del primer compás escrito. Compruebe el resumen SHA-256 y los identificadores antes de mostrar las propuestas. La lectura conserva los grupos existentes y no modifica la partitura.

La [API de edición](#edit) 0.2 prepara una copia con los grupos elegidos. Para cambiar el intervalo, quite la secuencia de identificadores anterior y añada la nueva. La división o unión se deshace en un solo paso. Compruebe el original antes de aceptar y vuelva a leer el resultado. Migre primero la extensión antigua de forma explícita.

La figura usa índices escritos. Se excluyen la anacrusa y el compás con una nota en la voz inferior. El cambio de compás y las repeticiones separan grupos. Se mantienen 11 compases, 21 silencios y un ataque en el tick 10080 del original, 16800 al reproducir.

OSTF 6.0.0 conserva los silencios, el compás, la repetición y el orden de ejecución. La agrupación requiere D6-113 en desarrollo. Se avisa por cada grupo perdido. MusicXML 4.0 conserva los grupos probados, pero se pierde la selección de símbolos. El ejemplo mantiene los identificadores y el plan en el original. Compare solo copias alineadas.

<a id="zh"></a>
## 简体中文

[在当前小节前拆分休止符](#split-playhead) · 在正在演奏的小节起点拆分多小节休止符，两侧各保留至少两个小节。 0.25.0-rc.1 · 候选版。仅限一个分谱及固定演奏顺序。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[展开当前演奏的小节](#reveal-playhead) · 从多小节休止符中展开正在演奏的小节，保留前后连续两个或更多小节的分组。 0.23.0-rc.1 · 候选版。仅限一个分谱及固定演奏顺序。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[跟踪多小节休止符](#rest-playhead) · 根据演奏 Tick 确定当前位于已保存的多小节休止符中的第几小节。 [0.22.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.22.0-rc.1) · 公开预览版。仅限一个分谱及固定演奏顺序。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[定位正在演奏的音符](#playhead) · 按播放位置查找指定声部的音符所在的小节、谱表和延音线连接的当前音符。 [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · 公开预览版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[检查反复演奏位置](#phrase-visits) · 按声部查看选中音符在演奏顺序中的位置，保留原音符 ID 和访问 ID。 0.18.0-rc.1 · 候选版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[乐句移调](#transpose-phrase) · 以半音为单位移动单个声部的和弦和后续音符，保留延音线、力度记号、其他声部和调号。 [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · 公开预览版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[伸缩乐句](#stretch-phrase) · 固定选区起点，按相同比例调整音长与间隔。若出现非整数 Tick，则取消操作。 0.16.0-rc.1 · 候选版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[删除乐句](#delete-phrase) · 删除一个声部的和弦与后续音符，保持后续小节和其他声部的位置。可将空小节合并为多小节休止符。 0.15.0-rc.1 · 候选版。仅限单个分谱。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[移动乐句](#move-phrase) · 0.14.0-rc.1 候选版。一起移动和弦与后续音符，允许与原范围重叠。保留音符 ID、间隔和低声部，跨小节时重新生成延音线。 (Python SDK 1.1.27, Windows x64 CLI)

[复制乐句](#phrase) · 0.13.0-rc.1 候选版。Python SDK 1.1.27 示例保留开头的休止和音符间隔，同时复制三和弦与后续音符。低声部保持不变。目标范围内同一声部已有音符时拒绝整次操作。尚未在实际 DAW 中测试。

[复制音符或和弦](#copy) · 0.12.0-rc.1。Python SDK 1.1.27 示例将高声部的三和弦复制到跨小节的位置，副本有三条延音线。原音符、低声部和力度记号保留在原处。尚未在实际 DAW 中测试。

[移动音符或和弦](#move) · 0.11.0-rc.1。Python SDK 1.1.27 示例将高声部的三和弦移动到跨小节的位置，三个音各有一条延音线。低声部的位置保持不变，后两小节仍合并显示。尚未在实际 DAW 中测试。

[分别指定和弦中各音的音高](#revoice) · 0.10.0-rc.1。Python SDK 1.1.27 示例中，保留 C–E–G 中的 E，同时把 C 改为 A、G 改为 F。音高顺序改变后，延音线和力度记号仍与原音符 ID 关联。尚未在实际 DAW 中测试。

[移调和弦中的选定音符](#transpose-tones) · 0.9.0-rc.1。Python SDK 1.1.27 示例中，将 E 和 G 同时升高三个半音，C–E–G 变为 C–G–A♯。延音线、力度记号和后面的多小节休止符均保留。尚未在实际 DAW 中测试。

[同时删除和弦中的多个音](#delete-tones) · 0.8.0-rc.1。Python SDK 1.1.27 示例中，同时删除 E 和 G 后，C 的延音线和力度记号仍然保留。删除整个和弦并指定范围后，仅合并所有声部都休止的小节。尚未在实际 DAW 中测试。

[向和弦添加音符](#add-tone) · 0.7.0-rc.1。Python SDK 1.1.27 示例中，给跨小节的 D 加上 F♯，两个音各有一条延音线。新增音沿用原声部及显示谱表，后面的多小节休止符保持不变。尚未在实际 DAW 中测试。

[和弦移调与时值调整](#chord) · 0.6.0-rc.1。Python SDK 1.1.27 示例中，选中 E，将 C–E–G 上移两个半音并延长至下一小节。D、F♯、A 各有一条延音线，低声部和后面的三小节休止符保持不变。尚未在实际 DAW 中测试。

[按 Source Tick 展开小节并修改音符](#change) · 0.5.0-rc.1。独立工具可展开与选区相交的多小节休止符所涵盖的小节。Python SDK 1.1.27 示例可在保持起点的同时更改音高和时值。延长低声部音符后会添加一条延音线，后两个小节仍合并显示。尚未在实际 DAW 中测试。

0.4 版新增[选区重新分组和删除音符](#delete)。仅在选区内合并所有声部都休止的区间，遇到拍号变化或反复边界时分开。选区必须完整包含所涉及的旧分组。使用 Python SDK 1.1.27 的示例可在没有历史记录时按声部和音符 ID 删除单个音符。默认保留原分组，只有指定范围才重新分组。存在关联力度记号时拒绝删除。

0.3 的[展开小节和输入音符](#entry)只展开所选小节。剩余连续两个以上小节仍然分组，单独小节显示整小节休止符。展开功能可独立使用。可选的输入示例需要 Python SDK 1.1.27，源 Tick 范围包含起点、不包含终点。一次撤销可恢复原文件。

在本目录用 Python 3.11 或更高版本运行示例。传入首个书写小节的源 Tick。显示建议前核对原文件的 SHA-256 和小节 ID。读取保留已有分组，不修改乐谱。

0.2 的[编辑接口](#edit)将所选分组写入候选副本。调整范围时，在 remove 中指定原来的完整小节 ID 序列，在 add 中指定新序列。拆分或合并可以一次撤销。采用前核对原文件，采用后重新读取。请先显式迁移旧扩展。

图中使用书写顺序索引。排除弱起和低声部有音符的小节，按拍号变化和反复边界分组。保留 11 个小节、21 个休止符和一个音符。源位置为 10080，反复展开后为 16800。

公开的 OSTF 6.0.0 保存单独休止符、拍号、反复和演奏顺序。分组显示需要开发版 D6-113。每个丢失的分组都会得到诊断。MusicXML 4.0 能保留测试中的范围，但返回时会丢失符号样式。示例在原文件中保留 ID 与演奏计划。只比较已对齐的同一作品。

~~~text
PPQ 480   pickup   |: 4/4      3/4      :| 3/4
index        0     |  1   2  | 3   4    | 5   6  | 7  | 8   9  10 |
upper        r     |  r   r  | r   r    | r   r  | r  | r   r   r |
lower        r     |  r   r  | r   r    | r   r  | C3 | r   r   r |
display      r     | [  2  ] | [ 2 ]    | [ 2 ]  |    | [   3   ] |
Source Tick  0       480       4320       7200    10080 11520      15840
~~~

<a id="api"></a>
## API

[OSTF 6.0.0](../../../../../sdk/multi-rests/acceptance.ostf) · [D6-113](../../../../../sdk/multi-rests/preview.ostf) · [MusicXML 4.0](../../../../../sdk/multi-rests/acceptance.musicxml) · [Probe](../../../../../sdk/multi-rests/check.py) · [Source](../../../../../sdk/multi-rests/multi_rests.py)

~~~sh
python multi_rests.py --origin-tick 0 < acceptance.ostf
python multi_rests.py --origin-tick 0 --target ostf-6.0.0 < preview.ostf
python check.py
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rests, compare_display, compare_musicxml

base = Path("acceptance.ostf").read_bytes()
saved = Path("preview.ostf").read_bytes()
xml = Path("acceptance.musicxml").read_bytes()
report = inspect_rests(base, origin_tick=0)
assert [len(c["measureIds"]) for c in report["candidates"]] == [2, 2, 2, 3]
assert len(compare_display(saved, base, origin_tick=0)) == 4
assert compare_musicxml(saved, xml, origin_tick=0, direction="to-xml") == []
~~~

- `inspect_rests(source: bytes, *, origin_tick: int, target: str = "d6-113") -> dict` returns protocol `ostf.multi-rests/0.1`. The other target is `ostf-6.0.0`. It predicts loss of saved groups when exporting individual rests. Candidates are unsaved display options for both targets.
- `compare_display(before: bytes, after: bytes, *, origin_tick: int) -> list[dict]` finds saved ranges missing after reopening, including changed endpoints. Use the same part, PPQ and stable IDs.
- `compare_musicxml(score: bytes, xml: bytes, *, origin_tick: int, direction: str) -> list[dict]` checks ranges in one aligned MusicXML 4.0 score-partwise part with one XML measure per written measure. Use `to-xml` after export or `from-xml` after import. Uncompressed UTF-8 only, no DTD or staff-specific measure styles. The host must establish correspondence. Equal counts alone do not prove it.
- All regions use ordered `measureIds` and half-open Source Ticks `[startTick,endTickExclusive)`. The report separates `saved` and `candidates`. Each row in `measures` includes `blocked` (excluded), `cutBefore` (can start here), and `voices` keyed by voice ID. For example, `VOICE_MISMATCH` can identify a lower voice with `NOT_REST`, while `METER_CHANGE` splits a run. A lone eligible bar reports `TOO_SHORT`.
- `OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS` reports each missing group. `MUSICXML.MULTIPLE_REST_SYMBOL_STYLE_LOSS` reports [use-symbols=yes](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/multiple-rest/) on import even if the range survives. Typography, page layout and unrelated XML fields are outside this check.
- Scope is one contiguous part in a standalone OSTF 6.0.0 score with Notation 1.0.0, explicit voices, integral measure ticks and a matching Core meter map. Use already validated scores. One full visible measure rest per voice is required. The former SDK extension 1.0.0 is readable. Mixed or inconsistent groups are rejected. The reader does not infer silence from audio, rewrite projects, render notation or validate all OSTF semantics.
- Inputs are limited to 8 MiB each and 65536 voice-measure pairs. Invalid or unsupported inputs raise ValueError. The CLI reads OSTF bytes on stdin and returns JSON on stdout, exit 2 for rejected scores. Python standard library only. Windows build 22621 with Python 3.12.14 was tested. No DAW host test.

The fixture probe checks MusicXML notes, rests, voice timing, meter, repeat traversal and display ranges before reapplying only the display to the retained original. It is a reference example for this fixture. SDK 1.1.27 can read D6-113 even though its display semantics are not guaranteed by published OSTF 6.0.0. The independent unit has its own version.

<a id="edit"></a>
## Editing · 0.2.0-rc.1

[Python and CLI](../../../../../sdk/multi-rests/edit_rests.py) · [Acceptance host](../../../../../sdk/multi-rests/check_edits.py) · [Features](../../../../../sdk/multi-rests/FEATURES.tsv)

~~~text
Index           1   2      3   4     5   6    7     8   9  10
Select          [ 2 ]      r   r     r   r    C3    [   3   ]
Resize          [ 2 ]      r   r     r   r    C3    r   [ 2 ]
Undo            [ 2 ]      r   r     r   r    C3    [   3   ]
Source Tick                                         11520 12960 → 15840
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rests
from edit_rests import stage_rests

source = Path("acceptance.ostf").read_bytes()
report = inspect_rests(source, origin_tick=0)
first, _, _, last = [row["measureIds"] for row in report["candidates"]]
selected = stage_rests(source, report, add=[first, last])
current = selected.redo(source)
updated = inspect_rests(current, origin_tick=0)
resize = stage_rests(current, updated, remove=[last], add=[last[1:]])
assert resize.undo(resize.after) == current
assert selected.undo(current) == source
~~~

~~~text
stage_rests(source: bytes, report: dict, *, remove=(), add=()) -> RestEdit
RestEdit.before: bytes     RestEdit.after: bytes
RestEdit.undo(current: bytes) -> bytes
RestEdit.redo(current: bytes) -> bytes
~~~

Pass the complete unmodified D6-113 inspection report. Each item in remove or add is an ordered list of consecutive measure IDs. Remove an exact saved group, then add any valid disjoint ranges of at least two measures. Omit add to clear just the selected groups. All checks complete before a candidate is returned. Reopen after adoption. Each history item retains both byte snapshots in memory. The host compares the current bytes and swaps the candidate in its own transaction.

~~~sh
python edit_rests.py request.json < acceptance.ostf > candidate.ostf
python check_edits.py
~~~

A manual edit request has keys report (required), remove and add (optional), using the same arrays as Python. For reveal, pass only report and reveal. The CLI writes candidate bytes to stdout. Use a new path and adopt only on exit 0. Rejected edits return exit 2 and a JSON error on stderr. Maximum request size is 32 MiB. The source and candidate each have an 8 MiB limit.

Python raises ValueError. STALE_SOURCE, STALE_REPORT, STALE_UNDO and STALE_REDO require a fresh review. PREVIEW_REQUIRED rejects public-only export requests. MIGRATE_LEGACY_FIRST prevents implicit migration. NOT_SAVED, NONCONTIGUOUS, TOO_SHORT, OVERLAP and the reader's boundary and voice codes identify invalid selections. PROTECTED_SPAN, REFERENCED_SPAN and ID_COLLISION conservatively refuse data loss or ambiguous references. Generated IDs use the zero-based first written index for SDK compatibility. Changing the first measure replaces the span. Rebind selections by measure ID after reviewing the result.

Only the standalone notation spans array is edited. Separators may change within the array. Untouched span tokens and all existing fields outside it keep their original encoding. No project rebinding, general MusicXML editor, DAW rendering, audio edits or automatic adoption. Use a validated score without external span dependencies.

### Changes and evidence

0.2.0-rc.1 adds opt-in D6-113 editing and snapshot history to the unchanged 0.1 reader. No SDK installation or native ABI is required. The programs import only Python standard-library modules and local files. Windows x64 build 22621, Python 3.12.14 CLI and Python host only. A separate comparison against the published Python SDK 1.1.27 reproduced four canonical edits byte for byte. This does not establish general SDK compatibility. Other systems and DAWs remain untested.

<a id="entry"></a>
## Reveal bars and enter a note · 0.3.0-rc.1

[Standalone editor](../../../../../sdk/multi-rests/edit_rests.py) · [Optional Python host](../../../../../sdk/multi-rests/note_entry.py) · [Host test](../../../../../sdk/multi-rests/check_note_entry.py)

~~~text
stage_reveal(source: bytes, report: dict, measure_ids: list[str]) -> RestEdit
stage_note_entry(source: bytes, report: dict, *, voice_id: str, note_id: str,
                 pitch: int, start_tick: int, end_tick_exclusive: int) -> RestEdit
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rests
from edit_rests import stage_reveal

src = Path("preview.ostf").read_bytes()
report = inspect_rests(src, origin_tick=0)
selection = ["bar:2", "bar:8"]
edit = stage_reveal(src, report, selection)
remaining = inspect_rests(edit.after, origin_tick=0)["saved"]
assert [g["measureIds"] for g in remaining] == [
    ["bar:3", "bar:4"], ["bar:5", "bar:6"], ["bar:9", "bar:10"]]
assert edit.undo(edit.after) == src
~~~

The edit CLI also accepts a JSON object with the original report and a reveal array of IDs. Each ID must be unique and inside a saved group. Multiple groups may be selected together. INVALID_SELECTION, UNKNOWN_MEASURE, DUPLICATE_SELECTION or NOT_SAVED abort the entire request. Combining reveal with add or remove is INVALID_REQUEST. The 0.1 report and 0.2 manual edit requests are unchanged.

### Optional note-entry host

Install [ostf_sdk_development-1.1.27-py3-none-any.whl](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.27/ostf_sdk_development-1.1.27-py3-none-any.whl) in a separate Python environment for this example only. Run `python check_note_entry.py` from this directory. The independent inspection and reveal tests require no SDK.

~~~py
from pathlib import Path
from multi_rests import inspect_rests
from note_entry import stage_note_entry

src = Path("preview.ostf").read_bytes()
edit = stage_note_entry(src, inspect_rests(src, origin_tick=0),
                        voice_id="lower-voice", note_id="inserted",
                        pitch=55, start_tick=12960, end_tick_exclusive=13440)
assert edit.undo(edit.after) == src
~~~

~~~text
Piano example in check_note_entry.py · PPQ 480 · 4/4
index            1    2    3   |  4    |  5    |  6    7
before           [                7                    ]
[9120, 9600)     [    3    ]   |   G3  | [     3       ]
[9120,10080)     [    3    ]   |   G3 ─── G3   | [  2  ]
~~~

The example uses public SDK 1.1.27 preview operations read_notation_multi_measure_rests, stage_notation_melody and stage_piano_score. Supply an exact SDK melody or piano score with Source Tick origin 0, a saved D6-113 group, an existing written voice ID, a unique Core note ID and an integer sounding MIDI pitch from 0 to 127. Both endpoints must follow the SDK grid. One note may span several bars inside one group. Repeat visits do not create extra Core notes. Keep the original until the final proposal is accepted. No partially opened score is returned on failure.

ValueError codes include UNSUPPORTED_SDK, UNSUPPORTED_ORIGIN, INVALID_TICKS, INVALID_PITCH, INVALID_NOTE_ID, DUPLICATE_NOTE_ID, UNKNOWN_VOICE and OUTSIDE_GROUP. GROUP_MISMATCH, PLAYBACK_MISMATCH, MISSING_WRITTEN_NOTE or UNRELATED_CHANGE reject unexpected rewrites. SDK validation errors, including unsupported inputs and off-grid positions, propagate as SdkError. The example is outside the SDK exports. No general-purpose note editor, DAW integration or additional MusicXML conversion is included.

<a id="delete"></a>
## Selection regrouping and note deletion · 0.4.0-rc.1

[Standalone regrouping](../../../../../sdk/multi-rests/edit_rests.py) · [Optional SDK host](../../../../../sdk/multi-rests/note_entry.py) · [Acceptance cases](../../../../../sdk/multi-rests/check_note_entry.py)

~~~text
stage_regroup(source: bytes, report: dict, measure_ids: list[str]) -> RestEdit
stage_note_delete(source: bytes, report: dict, *, voice_id: str, note_id: str,
                  regroup: list[str] | None = None) -> RestEdit
~~~

~~~python
from pathlib import Path
from edit_rests import stage_regroup
from multi_rests import inspect_rests

base = Path("acceptance.ostf").read_bytes()
report = inspect_rests(base, origin_tick=0)
ids = [row["measureId"] for row in report["measures"]]
edit = stage_regroup(base, report, ids)
assert edit.after == Path("preview.ostf").read_bytes()
assert edit.undo(edit.after) == base
~~~

Pass at least two consecutive measure IDs in written order. The CLI accepts exactly report and regroup, for example a regroup array of ["bar:1", "bar:2", "bar:3", "bar:4"]. This replaces internal display breaks with the longest valid silent runs. It never expands the selection. A partial overlap with a saved group returns PARTIAL_GROUP. A display-only request that makes no change returns UNCHANGED_SELECTION. The inspection report, source digest, transaction and CLI error contracts above still apply.

The following optional example uses the same public SDK wheel as note entry. Only the resulting score bytes are needed to delete the note after reopening.

~~~py
from pathlib import Path
from multi_rests import inspect_rests
from note_entry import stage_note_entry, stage_note_delete

src = Path("preview.ostf").read_bytes()
saved = stage_note_entry(src, inspect_rests(src, origin_tick=0),
                         voice_id="lower-voice", note_id="temporary",
                         pitch=55, start_tick=12960, end_tick_exclusive=13440).after
deleted = stage_note_delete(saved, inspect_rests(saved, origin_tick=0),
                            voice_id="lower-voice", note_id="temporary",
                            regroup=["bar:8", "bar:9", "bar:10"])
assert deleted.after == src
assert deleted.undo(deleted.after) == saved
~~~

Use the Core note ID, not a written tie fragment. Deletion restores rest notation in the selected voice. Without regroup, existing groups are left alone. An explicit range must cover every bar touched by the attack, or OUTSIDE_SELECTION is returned. If the range already has the requested grouping the deletion still succeeds. No intermediate candidate escapes. NOTE_NOT_IN_VOICE rejects mismatched IDs. DEPENDENT_NOTATION or UNRELATED_CHANGE prevents an unsafe rewrite. The example accepts the same exact SDK score scope and origin as note entry.

~~~text
Two voices · PPQ 480 · five 4/4 bars · source onset 3840
Index              0    1     2     3    4
Before             r    r   C5/G2   r    r
Delete C5         [  2   ]    G2   [  2   ]
Delete G2         [          5            ]
Undo twice         r    r   C5/G2   r    r
~~~

The two-voice test explicitly regroups all five bars after each deletion. The same suite checks a single chord member, a tied attack across two bars, a repeated passage and a protected dynamic. Windows x64 CPython 3.12.14 only. The standalone editor has no SDK dependency. Note deletion uses the optional released SDK 1.1.27 operations listed above. No new SDK export, wire format, DAW host test or release of the earlier candidates is implied.

<a id="change"></a>
## Reveal by time and edit a sounding note · 0.5.0-rc.1

The earlier ID-based operations remain available. For a timeline selection use
**stage_reveal_ticks(source: bytes, report: dict, start_tick: int, end_tick_exclusive: int) -> RestEdit**.
The CLI accepts only report and revealTicks together, for example an array [10080, 12960] for revealTicks.
The interval uses written Source Tick before repeats. It must be nonempty and within the score (INVALID_TICKS).
Only intersecting saved groups are edited (NO_GROUP_IN_RANGE if none). A single remaining bar displays its original rest.

~~~python
from pathlib import Path
from edit_rests import stage_reveal_ticks
from multi_rests import inspect_rests
src = Path("preview.ostf").read_bytes()
report = inspect_rests(src, origin_tick=0)
edit = stage_reveal_ticks(src, report, 10080, 12960)
assert inspect_rests(edit.after, origin_tick=0)["saved"][-1]["measureIds"] == ["bar:9", "bar:10"]
assert edit.undo(edit.after) == src
~~~

Optional [host example](../../../../../sdk/multi-rests/note_entry.py) using the same one-part SDK 1.1.27 subset as note entry at origin 0.
**stage_note_change(source: bytes, report: dict, *, voice_id: str, note_id: str, pitch: int | None = None, end_tick_exclusive: int | None = None, regroup: list[str] | None = None) -> RestEdit**.
Pass the Core ID and voice. Omitted values retain the old pitch or end.
Use a MIDI pitch from 0 to 127 and an absolute end after the onset on the SDK grid.
Shortening leaves newly silent bars separate unless you supply the full selection of measure IDs for regrouping.

~~~py
from pathlib import Path
from note_entry import stage_note_change
from multi_rests import inspect_rests
src = Path("preview.ostf").read_bytes()
edit = stage_note_change(src, inspect_rests(src, origin_tick=0),
    voice_id="lower-voice", note_id="low", pitch=50, end_tick_exclusive=12000)
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

~~~text
Source Tick    10080       11520       12960       14400       15840
bar ID             7           8           9          10
before         | C3        |[            3                       ]|
after          | D3      ~ | D3  rest  |[           2            ]|
Core low       [10080, 12000)   one attack / 発音は1回
~~~

Reject unchanged edits (UNCHANGED_NOTE), invalid pitch or time (INVALID_PITCH, INVALID_TICKS),
conflicts within one voice (NOTE_OVERLAP, DUPLICATE_PITCH, CHORD_DURATION) and extensions across repeat or navigation cuts (PLAYBACK_BOUNDARY).
Refresh a stale report (STALE_SOURCE). SDK grid errors raise SdkError. Unrelated rewrites fail with UNRELATED_CHANGE.
The example changes Core and notation together. Display alone uses the D6-113 preview rules above.
No change to published OSTF 6.0.0 or SDK exports.

<a id="chord"></a>
## Change a chord in one edit · 0.6.0-rc.1

Optional [Python host example](../../../../../sdk/multi-rests/note_entry.py) with the published OSTF Python SDK 1.1.27.
**stage_chord_change(source: bytes, report: dict, *, voice_id: str, note_id: str, semitones: int = 0, end_tick_exclusive: int | None = None, regroup: list[str] | None = None) -> RestEdit**

Select any Core note ID in a chord. All 2–8 notes at that onset in that voice move by the same signed number of semitones.
The absolute exclusive end in Source Tick defaults to the old end. Onset and IDs stay fixed.
Use stage_note_change as before for a single pitch. Its CHORD_DURATION guard still applies.
The origin, SDK grid, optional regroup selection and stale report rules are the same as [single-note edits](#change).

~~~py
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_chord_change
notes = [sdk.CoreNotePlacement(k, 1440, 1920, p) for k, p in zip("ceg", (60, 64, 67))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 1440, 1920, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(1, 5)]).copy_bytes()
edit = stage_chord_change(src, inspect_rests(src, origin_tick=0),
    voice_id="voice", note_id="e", semitones=2, end_tick_exclusive=2400)
assert sdk.read_notation_multi_measure_rests(edit.after) == ((2, 5),)
assert edit.undo(edit.after) == src
~~~

~~~text
Source Tick         1440     1920     2400         3840
before              C E G    |[         4 bars                 ]
after               D F♯ A   | D F♯ A   rest       |[  3 bars  ]
                      3 ties across the barline
lower voice         C3       | rest                | ...
~~~

NOT_A_CHORD rejects a single note. INVALID_SEMITONES rejects non-integers including booleans.
INVALID_PITCH rejects the entire edit if any result falls outside MIDI 0–127.
UNCHANGED_NOTE, NOTE_OVERLAP and PLAYBACK_BOUNDARY leave the input untouched.
In the separate two-bar repeat test, ending at 3840 keeps all three attacks together at 1440 and 5280 on playback. Extending to 4080 fails.
This is a reference example only. The independent CLI, SDK exports and published OSTF 6.0.0 remain unchanged.

<a id="add-tone"></a>
## Add one pitch to a note or chord · 0.7.0-rc.1

**stage_chord_add(source: bytes, report: dict, *, voice_id: str, note_id: str, new_note_id: str, pitch: int) -> RestEdit**

Use the optional [Python host example](../../../../../sdk/multi-rests/note_entry.py) with OSTF Python SDK 1.1.27.
Select an existing Core note by voice and ID. Supply a fresh Core ID and a distinct MIDI pitch from 0 to 127.
The new note inherits the selected note's onset, full duration, voice and display staff, including cross-staff placement.
One Core attack can produce several tied fragments. Existing markings stay on their original notes.

~~~py
from pathlib import Path
from multi_rests import inspect_rests
from note_entry import stage_note_change, stage_chord_add, stage_note_delete

def read(data):
    return inspect_rests(data, origin_tick=0)

src = Path("preview.ostf").read_bytes()
held = stage_note_change(src, read(src), voice_id="lower-voice", note_id="low",
                         pitch=50, end_tick_exclusive=12000).after
pair = stage_chord_add(held, read(held), voice_id="lower-voice", note_id="low",
                       new_note_id="third", pitch=54)
assert read(pair.after)["saved"] == read(held)["saved"]
assert pair.undo(pair.after) == held
assert stage_note_delete(pair.after, read(pair.after), voice_id="lower-voice",
                         note_id="third").after == held
~~~

~~~text
Source Tick     10080         11520     12000       12960
new F♯3         F♯3         ~ | F♯3
held D3         D3          ~ | D3        rest      | [2 bars]
~~~

Use a fresh report after each edit (STALE_SOURCE). UNKNOWN_VOICE and NOTE_NOT_IN_VOICE identify selection errors.
INVALID_NOTE_ID, DUPLICATE_NOTE_ID, INVALID_PITCH and DUPLICATE_PITCH reject invalid input.
CHORD_FULL rejects a ninth note. SDK restrictions on identifiers and rhythm still apply (SdkError).
UNRELATED_CHANGE rejects edits that rewrite unrelated score data.
The same single-part, origin-zero scope as [note changes](#change) applies.
The standalone CLI and published SDK exports are unchanged. D6-113 remains a preview.

<a id="delete-tones"></a>
## Delete selected chord members · 0.8.0-rc.1

**stage_chord_delete(source: bytes, report: dict, *, voice_id: str, note_ids: list[str], regroup: list[str] | None = None) -> RestEdit**

In a score editor, select two to eight Core note IDs with the same onset and end in one voice.
Selection order is immaterial. All tied fragments of each selected pitch disappear in one undoable edit.
For one pitch keep using [stage_note_delete](#delete). This [reference example](../../../../../sdk/multi-rests/note_entry.py)
requires the published Python SDK 1.1.27 and the same one-part, origin-zero score subset as note entry.
The standalone CLI, SDK exports and published OSTF 6.0.0 remain unchanged.

~~~py
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_chord_delete
notes = [sdk.CoreNotePlacement(k, 1440, 4320, p) for k, p in zip("ceg", (60, 64, 67))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(3, 6)]).copy_bytes()
report = inspect_rests(src, origin_tick=0)
one = stage_chord_delete(src, report, voice_id="voice", note_ids=["e", "g"])
assert one.undo(one.after) == src and one.redo(src) == one.after
silent = stage_chord_delete(src, report, voice_id="voice", note_ids=["c", "e", "g"],
                            regroup=[f"bar:{i}" for i in range(6)])
assert sdk.read_notation_multi_measure_rests(silent.after) == ((0, 6),)
~~~

~~~text
Bar ID                 0       1       2      3    4    5
Before               CEG  ~  CEG  ~  CEG    [     3     ]
Delete E and G         C  ~    C  ~    C    [     3     ]
Delete all             r       r       r    [     3     ]
Delete all + regroup [                6                 ]
~~~

Each row starts from the same score. Pass all touched bars and complete intersecting groups in regroup.
Omitting it preserves existing rest groups. A sounding lower voice prevents grouping that bar.
INVALID_SELECTION rejects an invalid list or count. DUPLICATE_SELECTION, INVALID_NOTE_ID,
NOTE_NOT_IN_VOICE and DIFFERENT_CHORDS reject inconsistent selections. Refresh stale reports (STALE_SOURCE).
DEPENDENT_NOTATION or UNRELATED_CHANGE stops the entire edit if notation cannot be preserved.
The [regrouping rules](#delete) still apply, including OUTSIDE_SELECTION and PARTIAL_GROUP.

<a id="transpose-tones"></a>
## Transpose selected chord members · 0.9.0-rc.1

**stage_chord_transpose(source: bytes, report: dict, *, voice_id: str, note_ids: list[str], semitones: int) -> RestEdit**

Use this [Python example](../../../../../sdk/multi-rests/note_entry.py) to change upper voices within a chord while holding its bass.
Select two to eight distinct Core note IDs sharing one voice, onset and end. The signed integer
shift applies to all selected pitches simultaneously. IDs, Source Tick positions and durations stay fixed.
The SDK spells MIDI 70 as A♯4 in this fixture. The example does not provide enharmonic spelling controls.

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_chord_transpose
notes = [sdk.CoreNotePlacement(k, 1440, 4320, p) for k, p in zip("ceg", (60, 64, 67))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(3, 6)]).copy_bytes()
edit = stage_chord_transpose(src, inspect_rests(src, origin_tick=0),
    voice_id="voice", note_ids=["e", "g"], semitones=3)
result = json.loads(edit.after)["tracks"][0]["clips"][0]["notes"]
assert {n["id"]: n["pitch"] for n in result} == {"c": 60, "e": 67, "g": 70}
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

~~~text
Source Tick       1440    1920    3840   4320        5760
G4 + 3            A♯4   ~ A♯4   ~ A♯4
E4 + 3            G4    ~ G4    ~ G4
C4 held           C4    ~ C4    ~ C4     rest        [3 bars]
~~~

Moving into a pitch vacated by another selected member is allowed. Landing on an unselected
member fails with DUPLICATE_PITCH. INVALID_PITCH rejects any result outside MIDI 0–127.
INVALID_SEMITONES rejects non-integers including booleans. Zero returns UNCHANGED_NOTE.
The [selection errors](#delete-tones) and STALE_SOURCE checks apply. No partial edit is returned.
Use [stage_note_change](#change) for one pitch and [stage_chord_change](#chord) to resize a whole chord.
This one-part, origin-zero example requires Python SDK 1.1.27. The CLI, SDK exports and published
OSTF 6.0.0 remain unchanged. D6-113 remains a preview.

<a id="revoice"></a>
## Assign individual chord pitches · 0.10.0-rc.1

**stage_chord_revoice(source: bytes, report: dict, *, voice_id: str, pitches: dict[str, int]) -> RestEdit**

Map two to eight Core note IDs from the same voice, onset and end to absolute MIDI pitches.
The final pitches are checked together, so swapping two notes works in either input order.
Omitted notes stay at their original pitches. Timing, voice and Core IDs stay fixed.
When pitches cross, match ties by ID and endpoints because the SDK can reorder the spans array.

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_chord_revoice
notes = [sdk.CoreNotePlacement(k, 1440, 4320, p) for k, p in zip("ceg", (60, 64, 67))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(3, 6)]).copy_bytes()
edit = stage_chord_revoice(src, inspect_rests(src, origin_tick=0),
                           voice_id="voice", pitches={"c": 69, "g": 65})
notes = json.loads(edit.after)["tracks"][0]["clips"][0]["notes"]
assert {n["id"]: n["pitch"] for n in notes} == {"c": 69, "e": 64, "g": 65}
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

~~~text
Core ID   Before      After by Source Tick
                       1440   1920   3840   4320
c         C4           A4  ~  A4  ~  A4     end
e         E4           E4  ~  E4  ~  E4     end
g         G4           F4  ~  F4  ~  F4     end
~~~

INVALID_SELECTION rejects the wrong container or count. INVALID_PITCH rejects non-integers,
booleans and pitches outside 0–127. DUPLICATE_PITCH rejects collisions within the mapping
or with an unselected member. UNCHANGED_NOTE rejects a complete no-op.
The [selection errors](#delete-tones), stale report checks and SDK score restrictions apply.
UNRELATED_CHANGE rejects changes to span content. No intermediate edit is returned.
Use [stage_chord_transpose](#transpose-tones) for a shared interval or [stage_note_change](#change) for one note.
This [one-part reference example](../../../../../sdk/multi-rests/note_entry.py) requires Python SDK 1.1.27 and origin 0.
The CLI, SDK exports and published OSTF 6.0.0 remain unchanged. D6-113 remains a preview.

<a id="move"></a>
## Move a note or chord · 0.11.0-rc.1

**stage_note_move(source: bytes, report: dict, *, voice_id: str, note_id: str, start_tick: int, regroup: list[str] | None = None) -> RestEdit**

For a timeline drag, pass the absolute written Source Tick at the destination before repeats.
Select one Core ID to move every note at that onset in its voice. IDs, pitches and durations stay fixed.
The old location receives rests where needed. Only grouped bars intersecting the new half-open
interval are opened. To regroup silent bars explicitly, include both locations and every intersecting
saved group in the [selection](#delete). The move and display changes share one undo step.

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_note_move
notes = [sdk.CoreNotePlacement(k, 1440, 1920, p) for k, p in zip("ceg", (60, 64, 67))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 1440, 1920, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(1, 5)]).copy_bytes()
edit = stage_note_move(src, inspect_rests(src, origin_tick=0),
                       voice_id="voice", note_id="e", start_tick=3600)
assert sdk.read_notation_multi_measure_rests(edit.after) == ((3, 5),)
assert len([s for s in json.loads(edit.after)["notation"]["spans"] if s["kind"] == "tie"]) == 3
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

~~~text
Source Tick     1440   1920          3600  3840  4080    5760        9600
Upper before    CEG    |[                  4 bars                     ]
Upper after     rest   |             CEG ~ | CEG  rest   |[  2 bars   ]
Bass            C3     | rest              |             |
~~~

In the pickup fixture a 480-tick attack moved to 4080 crosses the meter change at 4320.
It plays at 4080 and 10800 with the original visit plan. PLAYBACK_BOUNDARY rejects moves
across a repeat, visit edge or navigation cut. NOTE_OVERLAP rejects a destination touching
another note in the same voice except at an exclusive endpoint. INVALID_TICKS rejects
non-integers and out-of-score positions. UNCHANGED_NOTE rejects a zero move. Refresh
STALE_SOURCE reports. SDK grid errors raise SdkError. UNRELATED_CHANGE guards other notation.
This [Python example](../../../../../sdk/multi-rests/note_entry.py) uses the one-part, origin-zero subset of SDK 1.1.27.
The standalone CLI, SDK exports and published OSTF 6.0.0 are unchanged. D6-113 remains a preview.

<a id="copy"></a>
## Copy a note or chord · 0.12.0-rc.1

**stage_note_copy(source: bytes, report: dict, *, voice_id: str, note_id: str, start_tick: int, new_ids: dict[str, str]) -> RestEdit**

Choose any member of a chord to duplicate its entire onset in the same voice.
Pass the absolute written Source Tick and a mapping from every source Core note ID
to a fresh Core ID. For one note the mapping has one entry. The copy retains pitches,
duration and each member's display staff. Ties are rebuilt at the destination.
Dynamics and other marks stay on the original anchors. This operation copies sounding notes,
without duplicating directions or manual engraving choices.

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_note_copy
notes = [sdk.CoreNotePlacement(k, 1440, 1920, p) for k, p in zip("ceg", (60, 64, 67))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 1440, 1920, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(1, 5)]).copy_bytes()
edit = stage_note_copy(src, inspect_rests(src, origin_tick=0),
    voice_id="voice", note_id="e", start_tick=3600,
    new_ids={"c": "c2", "e": "e2", "g": "g2"})
assert sdk.read_notation_multi_measure_rests(edit.after) == ((3, 5),)
assert len([s for s in json.loads(edit.after)["notation"]["spans"] if s["kind"] == "tie"]) == 3
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

~~~text
Source Tick      1440   1920       3600   3840   4080     5760       9600
Upper before     CEG    |[                 4 bars                     ]
Upper after      CEG    |          CEG  ~ | CEG    rest   |[  2 bars  ]
Bass             C3     | rest            |               |
~~~

INCOMPLETE_ID_MAP rejects missing or extra members. INVALID_NOTE_ID rejects empty or non-string
IDs and DUPLICATE_NOTE_ID rejects reused note IDs, including IDs in other voices.
The [move rules](#move) apply to time bounds, the SDK grid and playback boundaries.
NOTE_OVERLAP also covers overlap with the original. Adjacent endpoints are allowed.
Refresh STALE_SOURCE reports. UNRELATED_CHANGE protects existing score content.
The [Python example](../../../../../sdk/multi-rests/note_entry.py) uses the one-part, origin-zero subset of SDK 1.1.27.
No standalone CLI, SDK export or published OSTF 6.0.0 changes. D6-113 remains a preview.

<a id="phrase"></a>
## Copy a phrase · 0.13.0-rc.1

**stage_phrase_copy(source: bytes, report: dict, *, voice_id: str, source_start_tick: int, source_end_tick_exclusive: int, start_tick: int, new_ids: dict[str, str]) -> RestEdit**

Use a half-open range of written Source Ticks in one voice. The destination starts at start_tick,
including leading silence. The complete destination must be silent in this voice, including gaps
and trailing silence. Supply one fresh ID for each Core note, including all chord members.
The original notes, directions and dynamics stay in place. Pitches, durations and display staves
are copied. Only bars touched by new notes open. Ties are regenerated at the new positions.

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_phrase_copy
notes = [sdk.CoreNotePlacement(k, 480, 960, p) for k, p in zip("ceg", (60, 64, 67))]
notes.append(sdk.CoreNotePlacement("d", 3840, 4320, 62))
base = sdk.stage_notation_melody(9, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 7200, 7680, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(4, 9)]).copy_bytes()
edit = stage_phrase_copy(src, inspect_rests(src, origin_tick=0), voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=4800, start_tick=8880,
    new_ids={"c": "c2", "e": "e2", "g": "g2", "d": "d2"})
notes = json.loads(edit.after)["tracks"][0]["clips"][0]["notes"]
assert [a["start"] for a in notes[4:]] == [9360, 9360, 9360, 12720]
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

~~~text
Source Tick    start    C E G         D       exclusive end
Original           0      480      3840           4800
Copy            8880     9360     12720          13680
~~~

EMPTY_SELECTION rejects silence. PARTIAL_NOTE rejects cuts through sounding notes, including ties.
NOTE_OVERLAP protects the destination. INVALID_TICKS rejects invalid bounds. PLAYBACK_BOUNDARY
rejects crossing repeat, visit or navigation cuts. The [single-onset copy](#copy) ID rules, SDK
grid errors and stale report checks apply. No intermediate edit is returned.
This [reference example](../../../../../sdk/multi-rests/note_entry.py) requires Python SDK 1.1.27, origin zero and a single part.
The standalone CLI and SDK exports are unchanged. D6-113 grouping remains a preview.

<a id="move-phrase"></a>
## Move a phrase · 0.14.0-rc.1

`note_entry.stage_phrase_move(source: bytes, report: dict, *, voice_id: str, source_start_tick: int, source_end_tick_exclusive: int, start_tick: int, regroup: list[str] | None = None) -> RestEdit`

Optional Python example for one part using D6-113 preview data. No new SDK export or file field.
Unlike [copy](#phrase), move keeps the original IDs. The destination starts at the new position
of the selection's left edge, including leading silence. All positions are integer Source Ticks.
Only bars receiving notes need to open. Pass contiguous measure IDs covering all changed bars
to recompute rest groups, or omit regroup to leave newly empty bars open.

移動先は先頭の休みを含む選択範囲の左端です。下の例では上声部の4音が小節線をまたぎます。
The four upper notes cross barlines after the move. The bass stays at tick 7200.

Las cuatro notas superiores cruzan barras de compás. El bajo permanece en el tick 7200.

移动后，高声部的四个音符跨越小节线。低声部仍从第 7200 Tick 开始。

~~~text
Source Tick     C E G      D     bass    ties
[0,4800)          480    3840    7200      0
[8880,13680)     9360   12720    7200      4
~~~

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_phrase_move
notes = [sdk.CoreNotePlacement(k, 480, 960, p) for k, p in zip("ceg", (60, 64, 67))]
notes.append(sdk.CoreNotePlacement("d", 3840, 4320, 62))
base = sdk.stage_notation_melody(9, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 7200, 7680, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(4, 9)]).copy_bytes()
edit = stage_phrase_move(src, inspect_rests(src, origin_tick=0), voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=4800, start_tick=8880)
notes = json.loads(edit.after)["tracks"][0]["clips"][0]["notes"]
assert [a["start"] for a in notes] == [9360, 9360, 9360, 12720]
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
assert [a["id"] for a in notes] == list("cegd")
~~~

Refresh the report after each edit (STALE_SOURCE). Reject invalid bounds (INVALID_TICKS),
a zero offset (UNCHANGED_NOTE), empty or clipped selections (EMPTY_SELECTION, PARTIAL_NOTE),
an unselected attack anywhere in the destination voice span (NOTE_OVERLAP), crossing a repeat
or visit edge (PLAYBACK_BOUNDARY), incomplete regroup coverage (OUTSIDE_SELECTION)
or unrelated notation changes (UNRELATED_CHANGE). No DAW or renderer was exercised.

<a id="delete-phrase"></a>
## Delete a phrase · 0.15.0-rc.1

`note_entry.stage_phrase_delete(source: bytes, report: dict, *, voice_id: str, source_start_tick: int, source_end_tick_exclusive: int, regroup: list[str] | None = None) -> RestEdit`

Optional Python reference example. Use the current report for the original bytes.
Select complete attacks in one voice by integer Source Tick, including the left edge and excluding the right.
Delete their written fragments and ties together. Omit regroup to leave newly empty measures open.
To recompute groups, supply contiguous measure IDs covering the affected bars.
Existing single-note and chord deletion calls stay unchanged. No new SDK export or schema field.

上声部の三和音と次の単音を消すと、第4小節の低音を挟んで休みが二つに分かれます。
After erasing the upper phrase, the bass in bar 4 separates two groups of rests.

~~~text
Bar         1   2   3   4   5   6   7   8   9
Upper      CEG  -   D   -   -   -   -   -   -
Lower       -   -   -   C   -   -   -   -   -
Regroup    [ 3 bars ]   C  [     5 bars      ]
~~~

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_phrase_delete
notes = [sdk.CoreNotePlacement(k, 480, 960, p) for k, p in zip("ceg", (60, 64, 67))]
notes.append(sdk.CoreNotePlacement("d", 3840, 4320, 62))
base = sdk.stage_notation_melody(9, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 7200, 7680, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(4, 9)]).copy_bytes()
report = inspect_rests(src, origin_tick=0)
edit = stage_phrase_delete(src, report, voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=4800,
    regroup=[m["measureId"] for m in report["measures"]])
assert sdk.read_notation_multi_measure_rests(edit.after) == ((0, 3), (4, 9))
assert json.loads(edit.after)["tracks"][1] == json.loads(src)["tracks"][1]
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

A stale report (STALE_SOURCE), invalid bounds (INVALID_TICKS), empty selection (EMPTY_SELECTION),
clipped attack (PARTIAL_NOTE), repeat or visit boundary (PLAYBACK_BOUNDARY), unsupported
dependent marks (DEPENDENT_NOTATION), unrelated changes (UNRELATED_CHANGE) or insufficient
regroup coverage (OUTSIDE_SELECTION) abort the edit. See [tests](../../../../../sdk/multi-rests/check_note_entry.py).

<a id="stretch-phrase"></a>
## Stretch a phrase · 0.16.0-rc.1

`note_entry.stage_phrase_stretch(source: bytes, report: dict, *, voice_id: str, source_start_tick: int, source_end_tick_exclusive: int, target_end_tick_exclusive: int, regroup: list[str] | None = None) -> RestEdit`

Optional Python reference example. Use a fresh report for the original bytes. Select complete attacks
in one voice by integer Source Ticks [L, R). Set the new exclusive end T within the score.
Each start and end x becomes L + (x - L) × (T - L) / (R - L), including leading silence in the scale.
Core note IDs and pitches stay fixed. Ties are rebuilt. Other voices and the tempo map stay in place.
Omit regroup to leave newly empty bars open, or provide contiguous measure IDs covering all changed bars.
Existing move and copy calls keep their signatures. No file migration or new SDK export.

上声部の音の長さと間隔を2倍にしても、下声部の低音は7200 Tick のままです。
Doubling the upper phrase keeps the bass at tick 7200. The D opens bar 5, leaving bars 6–9 grouped.

~~~text
Source Tick      C E G          D             bass
[0,4800)         480..960       3840..4320    7200..7680
[0,9600)         960..1920      7680..8640    7200..7680
~~~

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_phrase_stretch
notes = [sdk.CoreNotePlacement(k, 480, 960, p) for k, p in zip("ceg", (60, 64, 67))]
notes.append(sdk.CoreNotePlacement("d", 3840, 4320, 62))
base = sdk.stage_notation_melody(9, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 7200, 7680, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(4, 9)]).copy_bytes()
report = inspect_rests(src, origin_tick=0)
edit = stage_phrase_stretch(src, report, voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=4800, target_end_tick_exclusive=9600)
tracks = json.loads(edit.after)["tracks"]
assert [n["start"] for n in tracks[0]["clips"][0]["notes"]] == [960, 960, 960, 7680]
assert tracks[1] == json.loads(src)["tracks"][1]
assert sdk.read_notation_multi_measure_rests(edit.after) == ((5, 9),)
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

Reject non-integral note boundaries (FRACTIONAL_TICK), invalid bounds (INVALID_TICKS),
unchanged length (UNCHANGED_NOTE), empty or clipped selections (EMPTY_SELECTION, PARTIAL_NOTE),
other attacks anywhere in the target span of this voice (NOTE_OVERLAP), repeat or visit edges
(PLAYBACK_BOUNDARY), stale reports (STALE_SOURCE), insufficient regroup coverage (OUTSIDE_SELECTION)
or unrelated changes (UNRELATED_CHANGE). The SDK may also reject unsupported written durations.
See [tests](../../../../../sdk/multi-rests/check_note_entry.py).

<a id="transpose-phrase"></a>
## Transpose a phrase · 0.17.0-rc.1

`note_entry.stage_phrase_transpose(source: bytes, report: dict, *, voice_id: str, source_start_tick: int, source_end_tick_exclusive: int, semitones: int) -> RestEdit`

Optional Python reference example. Use a fresh report for the original bytes, with Source Tick origin 0.
Select complete attacks in one voice within [source_start_tick, source_end_tick_exclusive).
Positive integers raise pitch and negative integers lower it. The SDK writes the pitches for all tied
fragments. Spelling follows the SDK. There is no key change or enharmonic spelling control.
For selected members of a single chord, keep using stage_chord_transpose. No SDK export or schema change.

上声部だけを全音上げると、ド・ミ・ソはレ・ファ♯・ラに、次のレはミになります。下声部のドは変わりません。
Raise only the upper voice by two semitones. The triad becomes D, F-sharp and A, followed by E. The bass stays on C.

~~~text
Source Tick      480          3840       7200 (bass)
Original         C4 E4 G4     D4         C3
+2 semitones     D4 F#4 A4    E4         C3
~~~

~~~py
import json
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import stage_phrase_transpose
notes = [sdk.CoreNotePlacement(k, 480, 960, p) for k, p in zip("ceg", (60, 64, 67))]
notes.append(sdk.CoreNotePlacement("d", 3840, 4320, 62))
base = sdk.stage_notation_melody(9, notes, allow_chords=True,
    lower_voice=[sdk.CoreNotePlacement("bass", 7200, 7680, 48)]).copy_bytes()
src = sdk.stage_notation_multi_measure_rests(base, [(4, 9)]).copy_bytes()
report = inspect_rests(src, origin_tick=0)
edit = stage_phrase_transpose(src, report, voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=4800, semitones=2)
tracks = json.loads(edit.after)["tracks"]
assert [n["pitch"] for n in tracks[0]["clips"][0]["notes"]] == [62, 66, 69, 64]
assert tracks[1] == json.loads(src)["tracks"][1]
assert sdk.read_notation_multi_measure_rests(edit.after) == ((4, 9),)
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

Reject stale reports (STALE_SOURCE), unknown voices (UNKNOWN_VOICE), invalid bounds (INVALID_TICKS),
empty or clipped selections (EMPTY_SELECTION, PARTIAL_NOTE), repeat or visit edges (PLAYBACK_BOUNDARY),
non-integer or zero steps (INVALID_SEMITONES, UNCHANGED_NOTE) and any pitch outside 0–127 (INVALID_PITCH).
A mismatched Core pitch (PLAYBACK_MISMATCH), missing written note (MISSING_WRITTEN_NOTE) or other
score change (UNRELATED_CHANGE) aborts the whole edit. See [tests](../../../../../sdk/multi-rests/check_note_entry.py).

<a id="phrase-visits"></a>
## Inspect repeated notes · 0.18.0-rc.1

`note_entry.inspect_phrase_visits(source: bytes, report: dict, *, voice_id: str, source_start_tick: int, source_end_tick_exclusive: int, plan_id: str, performance_start_tick: int, performance_end_tick_exclusive: int, max_checks: int) -> list[sdk.CoreVisitNote]`

Read-only Python reference example. Use a fresh report with Source Tick origin 0.
Select complete written attacks in one voice, then query a half-open performance window in
an explicit orderedFinite plan. Both ranges use integer ticks and exclude the right edge.
An overlapping gate retains its full start and end. No hits returns an empty list.
The SDK check budget applies to read_core_visit_note_window. No new SDK export or schema change.

楽譜上の四和音は1つです。2回目の途中を指定しても、発音開始は 5280 Tick として返ります。
The same written chord sounds twice. A window inside the second pass returns the original onset at 5280.

~~~text
                 start    end (exclusive)    pitches
Source            1440    3840               60 64 67 71
visit:0           1440    3840               60 64 67 71
visit:1           5280    7680               60 64 67 71
~~~

~~~py
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import inspect_phrase_visits
notes = [sdk.CoreNotePlacement(k, 1440, 3840, p)
         for k, p in zip(("c", "e", "g", "seventh"), (60, 64, 67, 71))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True).copy_bytes()
src = sdk.stage_notation_repeats(base, [(0, 2, 2)]).copy_bytes()
hits = inspect_phrase_visits(src, inspect_rests(src, origin_tick=0), voice_id="voice",
    source_start_tick=1440, source_end_tick_exclusive=3840, plan_id="notation-repeat",
    performance_start_tick=5281, performance_end_tick_exclusive=5282, max_checks=100000)
assert sorted(h.note.pitch for h in hits) == [60, 64, 67, 71]
assert all(h.visit_id == "visit:1" and h.performance_start_tick == 5280 for h in hits)
~~~

STALE_SOURCE, UNKNOWN_VOICE, INVALID_TICKS, EMPTY_SELECTION, PARTIAL_NOTE and PLAYBACK_BOUNDARY
follow the [phrase selection rules](#transpose-phrase). Invalid performance windows raise
INVALID_PERFORMANCE_TICKS. Inconsistent Core attacks raise PLAYBACK_MISMATCH. SDK errors for
unsupported plans, invalid arguments and exhausted budgets propagate. A written edit affects
all visits, even when the query shows only one. See [tests](../../../../../sdk/multi-rests/check_note_entry.py).

<a id="phrase-quantize"></a>
## Snap note onsets to a grid · クオンタイズ · Cuantizar inicios · 量化起点

- **日本語**　選択した1声部の完全な発音を、スコア先頭を原点とする Source Tick グリッドにそろえます。中間点は後ろに丸め、音の長さ・音高・IDを保ちます。選択外にはみ出す移動、別の発音との重なり、反復・Visit境界を含む選択は拒否します。
- **English**　Snap complete attacks in one voice to the nearest Source Tick grid point, measured from tick zero. Ties between grid points round forward. The candidate keeps note lengths, pitches and IDs. It rejects partial notes, movement outside the selection, overlapping attacks and selections across repeat or Visit boundaries.
- **Español**　Ajusta los ataques completos de una voz a la cuadrícula de ticks de origen desde el tick cero. Los empates se redondean hacia delante. Conserva duración, altura e ID. Rechaza notas parciales, salidas de la selección, superposiciones y selecciones que cruzan límites de repetición o de visita.
- **简体中文**　将一个声部中完整的发音对齐到以零刻为原点的源时间刻网格。等距时向后取整，保留音长、音高与 ID。拒绝不完整音符、越出选区、发音重叠以及跨越反复或访问边界的选区。

```python
from ostf_sdk import CoreNotePlacement, stage_notation_melody
from multi_rests import inspect_rests
from note_entry import stage_phrase_quantize

source = stage_notation_melody(3, [CoreNotePlacement("a", 480, 960, 60)]).copy_bytes()
edit = stage_phrase_quantize(
    source, inspect_rests(source, origin_tick=0), voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=1920, grid_ticks=960,
)
assert edit.undo(edit.after) == source
```

Expected onset / 開始位置 / Inicio esperado / 预期起点: 960 ticks. Verified with the SDK 1.1.27 Python wheel. This reference produces a standalone candidate for a supported Core score. / 対応する単体Coreの候補を作る参照例です。 / Ejemplo de candidato Core autónomo. / 此示例生成独立 Core 候选。

<a id="phrase-quantize-strength"></a>
### Quantize strength · クオンタイズ強度 · Intensidad de cuantización · 量化强度

- **日本語**　`strength_percent` に 0〜100 の整数を指定します。既定値の 100 は最寄りのグリッド点、50 は元の位置とグリッド点の中間です。補正後の位置を最寄りの Tick に丸め、ちょうど中間の場合は時間軸の後ろ側を採ります。全音が同じ位置にとどまる場合は `UNCHANGED_NOTE`、範囲外や整数以外は `INVALID_STRENGTH` です。
- **English**　Set `strength_percent` to an integer from 0 to 100. The default of 100 reaches the grid and 50 moves halfway. Round the resulting position to the nearest tick, with ties toward the later tick. No movement returns `UNCHANGED_NOTE`. Invalid values return `INVALID_STRENGTH`.
- **Español**　Usa un entero entre 0 y 100 en `strength_percent`. El valor predeterminado 100 ajusta a la cuadrícula y 50 mueve hasta la mitad. Redondea al tick más cercano y, en caso de empate, al posterior. Sin movimiento devuelve `UNCHANGED_NOTE`. Los valores no válidos devuelven `INVALID_STRENGTH`.
- **简体中文**　`strength_percent` 接受 0 至 100 的整数。默认值 100 移至网格点，50 移至中点。结果取最近的时间刻，等距时取较晚的时间刻。位置不变时返回 `UNCHANGED_NOTE`。无效值返回 `INVALID_STRENGTH`。

```python
import json

partial = stage_phrase_quantize(
    source, inspect_rests(source, origin_tick=0), voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=1920, grid_ticks=960,
    strength_percent=50,
)
assert json.loads(partial.after)["tracks"][0]["clips"][0]["notes"][0]["start"] == 720
assert partial.undo(partial.after) == source
```

<a id="phrase-quantize-swing"></a>
### Swing quantize · スウィング付きクオンタイズ · Cuantización con swing · 摇摆量化

- **日本語**　`swing_percent` は連続する2グリッドの中で裏拍を置く位置です。整数の50〜75を指定し、既定の50では等間隔です。75では裏拍をペアの4分の3に移し、表拍の位置は保ちます。位置は最寄りのTickに丸め、同距離なら後ろを採ります。補正強度はその後に適用します。元スコアの記譜グリッドで表現できない候補は拒否します。
- **English**　Set `swing_percent` to an integer from 50 to 75. It places the offbeat within each two-step grid pair. The default 50 is straight. At 75 the offbeat is three quarters into the pair and the pair boundaries stay fixed. Round to the nearest tick and choose the later tick on ties. Strength blends toward that grid. The supported notation grid must represent the resulting notes.
- **Español**　`swing_percent` coloca el contratiempo en cada par de pasos. Acepta enteros de 50 a 75. El valor 50 mantiene la cuadrícula recta y 75 sitúa el contratiempo a tres cuartos del par. Se elige el tick posterior en caso de empate. La intensidad se aplica después. La cuadrícula de notación debe poder representar las notas.
- **简体中文**　`swing_percent` 指定每对网格步的反拍位置，接受 50 到 75 的整数。默认 50 为等距，75 将反拍移到每对步长的四分之三处。等距时取较晚的 tick，再应用量化强度。记谱网格必须能表示所得音符。

```python
import json
from ostf_sdk import CoreNotePlacement, stage_notation_melody
from multi_rests import inspect_rests
from note_entry import stage_phrase_quantize

source = stage_notation_melody(2, [CoreNotePlacement("a", 960, 1200, 60)]).copy_bytes()
edit = stage_phrase_quantize(
    source, inspect_rests(source, origin_tick=0), voice_id="voice",
    source_start_tick=0, source_end_tick_exclusive=1920, grid_ticks=960,
    swing_percent=75,
)
note = json.loads(edit.after)["tracks"][0]["clips"][0]["notes"][0]
assert (note["start"], note["duration"]) == (1440, 240)
assert edit.undo(edit.after) == source
```

The selection, overlap and repeat safeguards apply to the final candidate. Out-of-range values or a rounded offbeat that coincides with the next pair give `INVALID_SWING`. / 選択範囲・重複・反復の検査も適用します。指定値が範囲外か、裏拍が丸めで次のペアの先頭と重なる場合は `INVALID_SWING` です。

<a id="playhead"></a>
## Locate sounding notes · 0.20.0-rc.1

`note_entry.inspect_playhead(source: bytes, report: dict, *, voice_id: str, plan_id: str, performance_tick: int, max_checks: int) -> list[dict]`

Read-only Python example for a notation editor. Use a fresh report at Source Tick origin 0 and an explicit
orderedFinite plan. Supply one nonnegative integer Performance Tick below 2^53 − 1. The SDK check
budget applies to read_core_visit_note_window. Each active written note returns visitId, performanceTick,
sourceTick, voiceId, staffId, measureId, noteId, eventId and pitch. Intervals exclude their end.
Silence returns []. Grace notes are excluded. This resolves score gates, without modelling audio tails.
For a written selection over a time window, keep using [inspect_phrase_visits](#phrase-visits).
No SDK export or schema change.

2回目の演奏で小節線に達すると、同じ音符 ID のまま強調する記譜イベントが切り替わります。
On the second pass, the highlighted event switches at the barline while the Core note ID stays fixed.

~~~text
Performance Tick    Source Tick     Measure    Note    Event
5759                1919            bar:0      c       event:c:0
5760                1920            bar:1      c       event:c:1
7680                3840            (silent)
~~~

~~~py
import ostf_sdk as sdk
from multi_rests import inspect_rests
from note_entry import inspect_playhead
notes = [sdk.CoreNotePlacement(k, 1440, 3840, p)
         for k, p in zip(("c", "e", "g", "seventh"), (60, 64, 67, 71))]
base = sdk.stage_notation_melody(6, notes, allow_chords=True).copy_bytes()
src = sdk.stage_notation_repeats(base, [(0, 2, 2)]).copy_bytes()
report = inspect_rests(src, origin_tick=0)
def locate(tick):
    return inspect_playhead(src, report, voice_id="voice", plan_id="notation-repeat",
                            performance_tick=tick, max_checks=100000)
for tick, fragment in [(5759, 0), (5760, 1)]:
    hits = locate(tick)
    assert len(hits) == 4
    row = next(h for h in hits if h["noteId"] == "c")
    assert row["eventId"] == f"event:c:{fragment}" and row["sourceTick"] == tick - 3840
assert locate(7680) == []
~~~

STALE_SOURCE, UNKNOWN_VOICE and INVALID_PERFORMANCE_TICKS reject invalid requests.
PLAYBACK_MISMATCH, MISSING_WRITTEN_NOTE or AMBIGUOUS_WRITTEN_NOTE prevent an uncertain highlight.
SDK errors for unsupported scores, plans and budgets propagate. See [tests](../../../../../sdk/multi-rests/check_note_entry.py).

<a id="rest-playhead"></a>
## Follow a multi-measure rest · 0.22.0-rc.1

`multi_rests.inspect_rest_playhead(source: bytes, *, origin_tick: int, plan_id: str, performance_tick: int) -> dict | None`

Standalone Python reader. Use the first written bar's Source Tick as origin_tick. Performance Tick
starts at zero and follows a named orderedFinite plan with fixed realization, consecutive ordinals
from zero and empty visit parts. Each visit uses one sourceRange. End ticks are exclusive.
The result carries visitId, performanceTick, sourceTick, measureId, tickInMeasure, measureIds,
measureCount and one-based measureNumberInRest. None means outside a saved group or beyond the plan.
Unsaved candidates never become display groups. No edit, migration or SDK installation is needed.
Use [inspect_playhead](#playhead) for sounding note fragments.

弱起の後の2小節休みは、反復で再び1小節目から数えます。元の小節と休符は変わりません。
The two-bar rest after the pickup starts counting again on the repeat. Written bars and rests stay intact.

~~~text
Performance Tick   Visit     Source Tick    Measure    Position
 480               visit:0       480        bar:1       1 / 2
2400               visit:0      2400        bar:2       2 / 2
7200               visit:1       480        bar:1       1 / 2
9120               visit:1      2400        bar:2       2 / 2
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rest_playhead
score = Path("preview.ostf").read_bytes()
def locate(t):
    return inspect_rest_playhead(score, origin_tick=0, plan_id="notation-repeat", performance_tick=t)
assert [locate(t)["measureNumberInRest"] for t in (480, 2400, 7200, 9120)] == [1, 2, 1, 2]
assert locate(7200)["sourceTick"] == 480
assert locate(16800) is None
~~~

Invalid ticks raise INVALID_INTEGER. An absent or ambiguous plan raises UNKNOWN_PLAN.
UNSUPPORTED_PLAN, UNSUPPORTED_VISIT and VISIT_OUT_OF_RANGE reject unsupported routing or
invalid spans, even in later visits. Existing inspect_rests validation applies. See [tests](../../../../../sdk/multi-rests/check.py).

<a id="reveal-playhead"></a>
## Reveal the playing measure · 0.23.0-rc.1

`edit_rests.stage_reveal_playhead(source: bytes, report: dict, *, plan_id: str, performance_tick: int) -> RestEdit`

Standalone Python 3.11+ example. Use a fresh D6-113 report and an integer Performance Tick
in a fixed orderedFinite plan. The [rest cursor](#rest-playhead) identifies the written measure.
The edit opens it on **all visits**. A single remaining bar is displayed normally.
The source and its playback order stay intact. Use edit.after for the candidate and refresh
the report before the next edit. Existing Source Tick calls are unchanged. No file migration is required
for native preview groups.

3小節休みの先頭を開くと、残る2小節はまとまったままです。反復の2回目から開いた小節は1回目にも反映されます。
Opening the first bar leaves two grouped bars. Opening a repeated bar on its second pass also changes the first pass.

~~~text
Performance Tick    18240     19680     21120
Written measure     bar:8     bar:9     bar:10
Before              [       3 bars          ]
After               single    [   2 bars    ]
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rests, inspect_rest_playhead
from edit_rests import stage_reveal_playhead
src = Path("preview.ostf").read_bytes()
report = inspect_rests(src, origin_tick=0)
edit = stage_reveal_playhead(src, report, plan_id="notation-repeat", performance_tick=18240)
hit = inspect_rest_playhead(edit.after, origin_tick=0, plan_id="notation-repeat", performance_tick=19680)
assert (hit["measureNumberInRest"], hit["measureCount"], hit["sourceTick"]) == (1, 2, 12960)
assert edit.undo(edit.after) == src and edit.redo(src) == edit.after
~~~

For the JSON CLI, put `"revealPlayhead": {"planId": "notation-repeat", "performanceTick": 18240}`
beside `"report"` in request.json. Run `python edit_rests.py request.json < preview.ostf > opened.ostf`
in a shell with binary redirection. A failed request exits with code 2 and produces no score bytes.

NO_GROUP_AT_PLAYHEAD covers ungrouped bars, unsaved candidates and the plan end. Invalid ticks,
unknown plans and unsupported visits follow the reader errors. STALE_SOURCE and STALE_REPORT
reject outdated input. PREVIEW_REQUIRED and MIGRATE_LEGACY_FIRST prevent implicit conversions.
Do not combine revealPlayhead with another action (INVALID_REQUEST). See [tests](../../../../../sdk/multi-rests/check_edits.py).

<a id="split-playhead"></a>
## Split before the playing bar · 0.25.0-rc.1

`edit_rests.stage_split_playhead(source: bytes, report: dict, *, plan_id: str, performance_tick: int) -> RestEdit`

Use a fresh D6-113 report and a nonnegative integer Performance Tick in a fixed orderedFinite plan.
The split occurs at the start of the current written measure, including when the cursor is inside it.
The same change appears on every visit. The selected measure starts the second group.
To open the measure itself instead, use [stage_reveal_playhead](#reveal-playhead).
No SDK installation or file migration is required for native preview groups.

反復のどちらで操作しても、第3小節目の直前で4小節休みが2小節ずつに分かれます。
Either pass yields the same two pairs. The original rests and performance plan are preserved.

~~~text
Written ID        bar:3    bar:4    bar:5    bar:6
Pass 1 Tick        4320     5760     7200     8640
Pass 2 Tick       10080    11520    12960    14400
Before           [            4 bars              ]
After            [    2 bars     ] [    2 bars    ]
~~~

~~~python
import json
from pathlib import Path
from multi_rests import inspect_rests
from edit_rests import stage_rests, stage_split_playhead
# Make a test plan that repeats all four silent bars together.
doc = json.loads(Path("acceptance.ostf").read_bytes())
del doc["notation"]["navigation"]
for visit, (start, length) in zip(doc["performancePlans"][0]["visits"], [(0, 10080), (4320, 11520)]):
    visit["sourceRange"] = dict(start=start, duration=length)
src = json.dumps(doc).encode()
def report(data):
    return inspect_rests(data, origin_tick=0)
bars = ["bar:3", "bar:4", "bar:5", "bar:6"]
grouped = stage_rests(src, report(src), add=[bars]).after
edit = stage_split_playhead(grouped, report(grouped), plan_id="notation-repeat", performance_tick=12960)
assert [g["measureIds"] for g in report(edit.after)["saved"]] == [bars[:2], bars[2:]]
assert edit.undo(edit.after) == grouped and edit.redo(grouped) == edit.after
~~~

The JSON CLI accepts `"splitPlayhead": {"planId": "notation-repeat", "performanceTick": 12960}`
alongside the report for the grouped input in this example. Use only one action per request.
REST_SIDE_TOO_SHORT rejects either side below two measures. NO_GROUP_AT_PLAYHEAD covers ordinary
bars and the end of the plan. The same freshness, plan, migration and target errors apply as for
[reveal](#reveal-playhead). Invalid combinations return INVALID_REQUEST and no score bytes.
See [tests](../../../../../sdk/multi-rests/check_edits.py).
