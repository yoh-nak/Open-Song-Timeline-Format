# Scoped offline generation · Core 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/scoped-generation/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/scoped-generation/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/scoped-generation/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/scoped-generation/README.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)
Machine-assisted guide · 機械支援 · Traducción asistida · 机器辅助

<a id="ja"></a>
## 日本語

空のクリップを選び、既存のコードを保ったまま伴奏を試すための開発用サンプルです。
[Python](../../../../../../examples/sdk/scoped-generation/scoped.py) が提案を作り、[JavaScript](../../../../../../examples/sdk/scoped-generation/review.mjs) が個別の生成APIで再計算します。
下図の F は2小節で1個です。前後の旋律に最も近い和音構成音を境界に置きます。
[受入試験](../../../../../../examples/sdk/scoped-generation/test_scoped.py) は2案を比較し、B案を一括適用して元のバイト列に戻します。

<a id="en"></a>
## English

Select empty clips to propose accompaniment while retaining the existing chords.
[Python](../../../../../../examples/sdk/scoped-generation/scoped.py) proposes edits. [JavaScript](../../../../../../examples/sdk/scoped-generation/review.mjs) recomputes each part independently.
One F chord spans both bars. Boundary pitches use the nearest triad tone to each adjacent melody note.
The [acceptance test](../../../../../../examples/sdk/scoped-generation/test_scoped.py) compares two options, applies B once and restores the original bytes.

<a id="es"></a>
## Español

Selecciona clips vacíos para proponer acompañamiento sin cambiar los acordes.
[Python](../../../../../../examples/sdk/scoped-generation/scoped.py) genera las propuestas y [JavaScript](../../../../../../examples/sdk/scoped-generation/review.mjs) recalcula cada parte.
Un acorde de fa abarca ambos compases. En los extremos se elige la nota de la tríada más cercana a la melodía contigua.
La [prueba](../../../../../../examples/sdk/scoped-generation/test_scoped.py) compara dos opciones, aplica B en un paso y recupera los bytes originales.

<a id="zh"></a>
## 简体中文

选择空片段，在保留原有和弦的前提下生成伴奏候选。[Python](../../../../../../examples/sdk/scoped-generation/scoped.py) 提出候选，
[JavaScript](../../../../../../examples/sdk/scoped-generation/review.mjs) 独立重算各声部。一个 F 和弦持续两个小节，边界音选择最接近相邻旋律的三和弦音。
[测试](../../../../../../examples/sdk/scoped-generation/test_scoped.py) 比较两种方案，一次应用 B，再撤销并恢复原始字节。

```text
Source Tick        1920           3360           4800
             Intro | Verse                       | Outro
               4/4 | 3/4          | 6/8          | 4/4
Harmony            | F ------------------------- |
MIDI pitch      71 | 72 ...                  65  | 66
```

### Run / 実行 / Ejecutar / 运行

From the repository root with the locked TypeScript dependencies installed and Python 3.12 on PATH (PowerShell).

```powershell
npm --prefix sdk/typescript run build
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/test_scoped.py
```

### Draft operation · example.org/scoped-generation-v1

Internal example only. No SDK export, registered operation or file format change.
Use `request(context) -> bytes` and `propose(source: bytes, revision: str, wire: bytes) -> dict`.
See [fixture and host calls](../../../../../../examples/sdk/scoped-generation/test_scoped.py) and the [original two-bar score](../../../../../../examples/sdk/phrase-two-bars.ostf).
The negotiated Tools revision is 1, target `core-selection`, feature `edit-transaction`.
The original request accompanies each result as `request.input`.

| Input | Checked meaning |
| --- | --- |
| revision, sha256 | Host revision and exact UTF-8 Core bytes |
| section, key, meters, chords | Entire selected section object, song key, meter map and authored chords including durations |
| start, end | Half-open Source Tick interval within a single section, whole bars only |
| parts, roles | Either `["chords"]` or a nonempty subset of melody, bass, rhythm. Each role binds a track and a clip ID per absolute bar start. Rhythm slots are kick, snare, hat in order. |
| seed | Unsigned 32-bit integer. Pin both SDK builds and this adapter revision for replay. |

`changes` lists affected intervals and the chord path or role, track and clip IDs.
`score` is detached UTF-8 text. `resultSha256` binds its bytes. Keep both candidates outside the live document.
The second process checks the local request, recomputes the output and commits one snapshot only after review.
Undo restores the original bytes with a fresh revision. This in-memory example assumes a single writer.

Fixed natural tonic, major or minor, no scale rows or key changes. One empty clip per targeted bar and role.
Chord-only generation needs four empty bars in one meter. Pitched parts require one triad covering each entire bar.
Part generation supports up to 32 bars with 4/4, 3/4 or 6/8 changes at bar boundaries.
The v1 operation rejects 5/4 inside the selection, partial bars, stale inputs and conflicting occupied clips.
Limits are 65,536 request bytes and 262,144 score bytes. Contract violations raise ValueError or SDK errors.
The receiver is a test host for trusted local requests. No DAW, audio rendering or subjective listening test is involved.

## Grouped bars · example.org/scoped-generation-v2

日本語　5/4 と 7/8 では、各小節の開始 Tick に拍のまとまりを指定します。下図は同じ F コードを保ったまま、メロディーとベースの長さ、キックとスネアの位置を変えた例です。指定がない場合は補いません。コードだけの生成には v1 を使います。

English · Bind each 5/4 and 7/8 bar start to its groups. The held F stays in place while melody and bass gates and alternating kick/snare attacks follow the groups. Missing groups fail. Use v1 for chords alone.

Español · Indica los grupos al inicio de cada compás de 5/4 y 7/8. El acorde de fa se mantiene mientras cambian las duraciones de melodía y bajo y los ataques alternos de bombo y caja. Se rechazan los grupos ausentes. Usa v1 para generar solo acordes.

简体中文　为每个 5/4 和 7/8 小节的起始 Tick 指定分组。保持 F 和弦不变，旋律和贝斯的时值、底鼓和军鼓交替起音的位置随分组变化。缺少分组会被拒绝。仅生成和弦时使用 v1。

```text
Source Tick · 480 PPQ
            1920       3360    4320    4800    5280       6000
             |  3 × ♩   | 2 × ♩ | 2 × ♪ | 2 × ♪ |  3 × ♪   |
             |       5/4        |           7/8            |
Harmony      | F ------------------------------------------|
```

Add `"groups":{"1920":[3,2],"4320":[2,2,3]}` to the input in [grouped_fixture](../../../../../../examples/sdk/scoped-generation/test_scoped.py).
The wrapper negotiates operation v2 on Tools revision 1. Keys are decimal absolute Source Ticks. Values count denominator units. Every selected odd bar requires exactly one entry and no other entry is allowed. Each group has two or three units. 7/8 requires even PPQ. Grouping never changes the authored meter map. Without this field v1 remains unchanged.

The [Python adapter](../../../../../../examples/sdk/scoped-generation/grouped.py) and [JavaScript receiver](../../../../../../examples/sdk/scoped-generation/grouped.mjs) use the [standalone timing source](../../../sdk/grouped-meter/README.md) plus repository-internal validation and JSON append helpers. These examples require the repository checkout. No public SDK signature or Core schema changed. Only kick and snare sound in grouped bars. All three role slots must still resolve. One triad must cover each pitched bar. Host comparison covers one part or all three, with two seeds and a single in-memory Undo.

<a id="group-chords"></a>
## Chord changes · example.org/scoped-generation-v3

日本語　5/4の後半でFからDmに移り、7/8の最後のまとまりでB♭に移ります。各グループの開始Tickに、スコアにあるコードのIDを指定します。小節をまたいで伸ばすDmには同じIDを繰り返します。グループ途中の変更は拒否します。

English · Move from F to Dm in the second group of 5/4 and to B♭ in the last group of 7/8. Bind each group start to the existing chord ID. Repeat the Dm ID across the bar line. A change inside a group fails.

Español · Pasa de fa a re menor en el segundo grupo de 5/4 y a si bemol en el último de 7/8. Indica el ID del acorde existente al inicio de cada grupo. Repite el ID de re menor al cruzar la barra de compás. Se rechazan los cambios dentro de un grupo.

简体中文　在 5/4 的第二组从 F 转到 Dm，在 7/8 的最后一组转到 B♭。为每组的起始 Tick 指定已有的和弦 ID。跨小节延续的 Dm 重复使用同一 ID。组内的和弦变化会被拒绝。

```text
Source Tick   1920    3360   | 4320   4800   5280   | 6000
Chord         F       Dm     | Dm     Dm     B♭     |
Melody MIDI   72      69     | 69     62     70     |
Bass MIDI     41      45     | 38     45     46     |
```

[changes_fixture and test_group_chords](../../../../../../examples/sdk/scoped-generation/test_scoped.py) · 480 PPQ, seed 1. Add this field alongside v2 groups for melody or bass, optionally with drums.

```json
{"chordIds":{"1920":"f","3360":"dm","4320":"dm","4800":"dm","5280":"bb"}}
```

Each decimal absolute group start must occur in the map, including held chords. One structured triad must cover the entire group. IDs must be unique in the score. Missing, extra or mismatched bindings, gaps and overlaps fail before Apply. The melody uses the first and last groups’ own triads for neighboring notes. Other meters keep the whole-bar rule. Tools revision 1 requires v3 support for this field. Omit it for v2 with a single triad per bar. No automatic downgrade or score conversion.

<a id="staged"></a>
## Staged arrangement · example.org/staged-arrangement-v1

日本語　[段階型API](../../../../../../examples/sdk/scoped-generation/staged.py) で構成とトラック役割を選び、その構成のコード進行を決めてから各パートの演奏を比較します。下図では C1 を2小節保ち、3小節目の途中で C2 から C3 に移ります。C1〜C4 はコードの順番を示します。ブリッジのメロディーだけを作り直す場合は、差し替えるノートIDを指定します。[実行例](../../../../../../examples/sdk/scoped-generation/test_staged.py) は外部AIの代わりに固定応答を使います。適用前検証の結果は別のスコアです。

English · Choose the structure and track roles in the [staged API](../../../../../../examples/sdk/scoped-generation/staged.py), select the progression, then compare performances by part. C1–C4 denote chord order. C1 lasts two bars and C3 starts inside bar three. Authorize specific note IDs to regenerate the bridge melody. The [examples](../../../../../../examples/sdk/scoped-generation/test_staged.py) use a fixture provider. Preflight returns a detached score.

Español · Elige la estructura y las funciones de las pistas con la [API por etapas](../../../../../../examples/sdk/scoped-generation/staged.py), después la progresión y las interpretaciones. C1–C4 indican el orden de los acordes. C1 dura dos compases y C3 empieza dentro del tercero. Indica los ID de las notas para regenerar la melodía del puente. Los [ejemplos](../../../../../../examples/sdk/scoped-generation/test_staged.py) usan respuestas simuladas. La verificación devuelve una copia independiente.

简体中文　通过[分阶段接口](../../../../../../examples/sdk/scoped-generation/staged.py)先选曲式和音轨角色，再选和弦进行，最后比较各声部的演奏。C1–C4 表示和弦顺序。C1 持续两小节，C3 在第三小节内开始。仅重生成桥段旋律时须指定可替换的音符 ID。[示例](../../../../../../examples/sdk/scoped-generation/test_staged.py)使用模拟响应。应用前验证返回独立的乐曲文件。

```text
480 PPQ · 4/4
Source Tick    1920       3840       5760   6480    7680        9600
Structure      | Verse                | Bridge                    |
Chords         | C1 ------------------| C2  | C3    | C4          |
Regeneration   | unchanged            | melody only               |
```

Run from the checkout with Python 3.12 and SDK 1.1.27 source on PYTHONPATH.

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/test_staged.py
```

```python
# From examples/sdk/scoped-generation with the SDK source on PYTHONPATH
from staged import Arrangement
from test_staged import inputs

source, context = inputs(create=True)
session = Arrangement(source, context)
for stage in ["structure", "harmony", *context["parts"]]:
    proposal = session.offer(stage, {"seed": 1})
    session.choose(proposal["id"])
preview = session.preflight(source, context["revision"], context["use"])
print(preview["resultSha256"])
```

### Host API and replay

Internal Python reference API, Tools revision 1, target `core-selection`. Existing v1–v3 calls remain available. This requires the source checkout and does not add an SDK export, ABI or Core field.

| Call | Contract |
| --- | --- |
| `Arrangement(source: bytes, context: dict, host=CAPS)` | Immutable standalone Core 6.0.0 base. Pass host capabilities for negotiation. |
| `offer(stage, settings, *, provider=None, generate=None) -> dict` | Pick a template layout, then harmony, then any requested part. Local generation uses an unsigned 32-bit seed. A host callback receives UTF-8 Tools request bytes and returns a JSON payload. |
| `choose(cid) -> None` | Select one retained ID. Changing structure invalidates harmony and all parts. Changing harmony invalidates all parts. Sibling parts remain independent. |
| `candidate(cid) -> dict` / `restore(item) -> dict` | Save ordinary JSON and restore in parent order, choosing each parent first. The host must retain the original bytes, context and trusted selected IDs. Hashes identify content and do not authenticate a provider. |
| `preflight(source, revision, use) -> dict` | Check the chosen lineage, permitted use, exact base and scope, then return detached score bytes, selected IDs, changes and digests. The host owns Apply and Undo. |

The [input fixture](../../../../../../examples/sdk/scoped-generation/test_staged.py) supplies a revision and SHA-256, template ID, allowed section layouts and role-to-track/clip bindings, fixed natural tonic and mode, meter map, odd-meter groups, half-open Source Tick range, allowed parts, harmony policy, permitted replacements and intended use. A new layout requires an empty section range and explicit addSections. Reuse preserves authored chords, including holds across the range edges. Create uses explicit durations in ticks. The local recipe needs four regular bars and four chords. Existing or externally proposed progressions can use other counts. The selected chord sequence must cover the entire range without gaps or overlaps.

Both paths retain `{id, request, payload}`. The request includes upstream IDs and payloads, settings, provider ID/version, optional allowedUses, existing section and chord maps, PPQ and relevant clips for part generation. The callback receives musical material. Only connect an authorized provider and keep credentials outside settings. Capture model revision, prompt, decoding options and seed when applicable. Replaying saved output does not imply a remote model can reproduce it.

Structure payloads select an allowed layout. Harmony payloads are ordered Core triads. Each part returns one row per bar with absolute start, velocity 1–127 and one index per requested window. Indices 0–2 address triad tones or the three assigned drum slots. Pitched gates split at chord changes. Drums keep their own pulse. Unsupported dependencies, missing selections, changed source, prohibited usage or nonmatching note lists fail before returning a score. Unknown candidate IDs raise KeyError. Invalid musical requests raise ValueError or SDK errors. Whole bars only, up to 32 bars and 64 pitched windows per bar. Replace only complete simple clip note lists explicitly authorized by ID. Ambiguous shared IDs are rejected conservatively. No network, actual AI service, DAW or audio rendering is exercised.

<a id="staged-review"></a>
## Staged review · Tools revision 1

日本語　Python で選んだ2組の候補を JavaScript で再構成します。3パートの例では50音のうちメロディー17音に差がありました。既存コードに合わせた例では10音中5音、ブリッジだけを作り直した例では9音中9音が変わりました。比較後はB案だけを一括適用し、Undoで元のスコアのバイト列に戻します。Windows のメモリ内参照ホストで検証しました。実DAWと外部AI接続は未検証です。

English · JavaScript rebuilds both Python selections. The three-part example changes 17 melody events out of 50. The existing-chord example changes 5 of 10. Regenerating just the bridge changes all 9 targeted events. Apply B once and undo to restore the original bytes. Windows in-memory reference hosts only. No live AI or DAW test.

Español · JavaScript reconstruye las dos selecciones de Python. Cambian 17 de 50 eventos en el arreglo de tres partes, 5 de 10 con los acordes existentes y los 9 de la melodía del puente. Se aplica B en un paso y se recuperan los bytes originales al deshacer. Pruebas en memoria en Windows, sin DAW ni servicio de IA real.

简体中文　JavaScript 重新构建 Python 选出的两组方案。三声部示例的 50 个音中有 17 个旋律音发生变化。保留和弦时为 10 个音中的 5 个，仅重生成桥段时为全部 9 个目标音。一次应用 B 后，撤销可恢复原始字节。只在 Windows 内存参考宿主中验证，未连接真实 DAW 或 AI 服务。

```text
Source Tick 1920 · existing harmony · melody velocity
A   81   |================    |
B   95   |=================== |
```

[Python sender](../../../../../../examples/sdk/scoped-generation/test_staged_review.py) · [JavaScript receiver](../../../../../../examples/sdk/scoped-generation/staged-review.mjs) · [Apply and Undo checks](../../../../../../examples/sdk/scoped-generation/check-staged-review.mjs)

```powershell
npm --prefix sdk/typescript run build
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/test_staged_review.py
```

- `Arrangement.export_record(cid) -> bytes` returns the exact ASCII JSON used for the ID. Keep IDs in a trusted host selection. Pass records as a map from ID to the original JSON string. Do not reserialize it. Hashes do not authenticate a sender.
- `new ReviewHost(source, revision)` copies the Core bytes. `review(context, selected, records, use)` takes the receiving host's authorized context and IDs. Only selected records are read. It rebuilds the score without calling the provider. The immutable review handle reports the result digest and per-clip counts.
- `compare(a,b)` returns section and chord change flags and changed generated events keyed by track and absolute Source Tick. Each event carries before and after values, including duration, velocity and pitch or drum slot. A missing side is null. This is a comparison between two candidate arrangements.
- `apply(handle)` commits one checked snapshot. `undo()` restores one previous snapshot. Both invalidate outstanding handles and advance the revision. `snapshot()` returns a copy of source bytes and the current revision. Stale, foreign or edited handles and invalid selected records raise errors without changing the score.
- Run in a source checkout with SDK 1.1.27. This example uses internal modules. It adds no public export or file format. The fourth case changes both the layout and progression. The provider fixture exercises saved output only.

<a id="saved-session"></a>
## Saved arrangement · staged-session/1

日本語　初回に元スコア、候補と選択条件をホスト側のSQLiteに保存します。別プロセスで2案を比較し、B案を適用しました。再起動後のUndoで元のバイト列を復元し、履歴とシードを読み戻しました。v1では適用とUndoは各1回です。保存先はOSTFPの外にあります。

English · Save the original score, choices and context in a host-owned SQLite file outside OSTFP. A new process compared A and B and another applied B. After restart, Undo restored the exact input bytes and retained the history and seed. Version 1 allows one Apply and one Undo.

Español · Guarda el original, las propuestas y el contexto en SQLite fuera del OSTFP. Otros procesos compararon A y B y aplicaron B. Tras reiniciar, deshacer recuperó los bytes originales y conservó el historial y la semilla. La versión 1 permite una aplicación y un deshacer.

简体中文　原始乐曲、候选方案和上下文保存在 OSTFP 之外的宿主 SQLite 文件中。新进程比较 A 和 B，另一进程应用 B。重启后撤销可恢复原始字节，并保留历史和种子。版本 1 可应用一次、撤销一次。

```text
SQLite version      1                    2                   3
Score revision     r17       Apply B    r17:1      Undo     r17:1:2
Score bytes         original  -------->  B          ------>  original
History             []                   [apply]             [apply, undo]
```

[Storage adapter](../../../../../../examples/sdk/scoped-generation/saved-arrangement.mjs) · [Process commands](../../../../../../examples/sdk/scoped-generation/saved-session.mjs) · [Restart and failure tests](../../../../../../examples/sdk/scoped-generation/test_saved_session.py)

```powershell
npm --prefix sdk/typescript run build
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/test_saved_session.py
```

Use `new SavedArrangement(path, project)` with a fresh key for the first review. See staged-session/2 below for subsequent rounds. Call `close()` in a finally block. These methods return promises.

| Call | Result |
| --- | --- |
| `saveCandidates(source, context, selections, records)` | Save 1–16 named selections and their exact candidate records. The checkpoint limit is 4 MiB. |
| `open(use)` | Read storage version, score revision, base64 score, digest, selected IDs and history. Read again after a lost acknowledgement. |
| `candidate(use, name, stage)` | Read one saved stage including provider, settings and payload. |
| `compare(use, left, right)` | Rebuild both named selections and return the version, result digests and musical differences. |
| `apply(use, version, name, expectedDigest)` | Recheck the selected result and atomically save it with the choice and revision. |
| `undo(use, version)` | Replay the saved Apply, restore the original score and retain both events with a fresh revision. |

Windows CLI reference with Node.js 24.19.0 and SDK 1.1.27 source. Concurrent different choices produced one winner. An injected receipt failure rolled back the write. Missing receipts, corrupted checkpoint bytes and stale operations were rejected. The host trusts its local database and initial authorization. Receipts detect inconsistent writes and do not authenticate a database owner. The file contains musical material and provider settings in plain form. Keep credentials out. No live AI, DAW, power-loss or cross-platform test.

<a id="saved-rounds"></a>
## Partial regeneration · staged-session/2

日本語　全体の編曲を採用し、ブリッジのメロディー、ベースの順に再生成します。各操作の間で再起動しても、3回のUndoと3回のRedoで各スコアをバイト単位で復元できます。Undo後に別案を採用すると、旧案は履歴に残り、Redoの対象から外れます。

English · Apply an arrangement, then regenerate only the bridge melody and then the bridge bass. Across process restarts, three Undo and three Redo operations restored each score byte for byte. Applying an alternative after Undo keeps the displaced candidate in history but removes it from Redo.

Español · Aplica el arreglo y regenera primero la melodía y después el bajo del puente. Tras reiniciar entre operaciones, tres pasos de deshacer y tres de rehacer restauraron cada versión byte por byte. Al aplicar otra opción después de deshacer, la opción anterior queda en el historial, fuera de la ruta de rehacer.

简体中文　先应用完整编曲，再依次重生成桥段的旋律和贝斯。每次操作后重启进程，连续撤销三次、重做三次，均逐字节恢复对应版本。撤销后若应用另一方案，旧候选仍保存在历史中，但不能再重做。

```text
                   Apply         Apply             Apply
Original  <---->  Arrangement  <---->  Bridge melody  <---->  Bridge bass
                  round 0             round 1              round 2
          Undo ←                                         → Redo
```

[Receiver](../../../../../../examples/sdk/scoped-generation/saved-arrangement.mjs) · [Separate-process tests](../../../../../../examples/sdk/scoped-generation/test_saved_session.py)

- Reuse the original session key. Build a new Python Arrangement from the latest decoded score, revision and digest. Explicitly list the allowed note IDs in the replacement scope.
- `stage(use, version, context, selections, records)` saves the next round without changing the score. Use its new storage version for comparison and Apply. A new stage supersedes pending selections. A stale version or mismatched score revision or digest fails.
- `undo(use, version)` and `redo(use, version)` move one applied edit at a time. Both close pending reviews and advance the score revision. Stage alone does not cut the redo path. Only Apply does.
- `candidate(use, name, stage, round)` reads the original candidate by zero-based round, including displaced branches. Omit round for the latest staged choices. These are not necessarily the currently applied selection.
- Existing v1 records remain readable. The first successful Stage or Redo upgrades the checkpoint within the same SQLite namespace. Older readers cannot reopen the upgraded record. No Core or OSTFP change.
- Up to 128 history events and 4 MiB total per key. Stage, Apply, Undo and Redo each consume one event. A write exceeding either bound fails. Start a fresh key from the latest score before reaching the limit. Full replay is intended for short histories.

<a id="motif"></a>
## Motif and accompaniment · local patterns v1

日本語　4小節のスコアで、最初の2小節に「ド・ミ・ソ・ミ」を繰り返し、最後を「ド・ソ・ミ・ド」に変えます。3小節目の途中でAmからGに移ると、ベースはGのルートを弾きます。ドラムはコード変更に合わせて打ち直さず、拍を保ちます。この例でセクション境界の旋律の跳躍は8半音から5半音になりました。聴感評価は行っていません。

English · Repeat C–E–G–E twice and answer with C–G–E–C in the last bar. When Am moves to G inside bar three the bass lands on G while drums keep the pulse. In this example the melodic leap into the bridge changes from eight semitones to five. No listening assessment.

Español · Repite do–mi–sol–mi dos veces y responde con do–sol–mi–do en el último compás. Al pasar de Am a G en el tercer compás, el bajo toca sol y la batería mantiene el pulso. En este ejemplo el salto al puente pasa de ocho a cinco semitonos. Sin evaluación auditiva.

简体中文　前两小节重复两次 C–E–G–E，末小节以 C–G–E–C 回应。第三小节中途从 Am 转到 G 时，贝斯落在 G，鼓保持原拍点。本例进入桥段时的旋律跳进由八个半音变为五个半音。未进行听感评测。

```text
Source Tick    1920         3840         5760  6480     7680          9600
Chords         | C                       | Am   G       | C            |
Melody A       | 64 67 60 64 | 64 67 60 64 | 72 76 67 71 74 | 64 67 60 64 |
Melody B       | 60 64 67 64 | 60 64 67 64 | 69 72 67 71 67 | 60 67 64 60 |
```

[Generate A and B](../../../../../../examples/sdk/scoped-generation/motif_demo.py) · [Pattern rules](../../../../../../examples/sdk/scoped-generation/patterns.py) · [Replay checks](../../../../../../examples/sdk/scoped-generation/test_patterns.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/motif_demo.py OUT
npm --prefix sdk/typescript run build
python examples/sdk/scoped-generation/test_patterns.py
```

Use an empty output directory. Compare baseline.ostf and answer.ostf at 480 PPQ, 112 BPM, starting at Tick 1920. The first bar is reserved for the intro. The demo writes detached scores only.

Pass these optional settings to the existing Python Arrangement.offer after selecting structure and harmony. Keep the returned candidate ID for choose. Omit pattern to preserve the original recipe. No new wire fields outside settings, public SDK exports or installation requirements.

| Part | Example settings | Rule |
| --- | --- | --- |
| melody | `{"seed":1,"pattern":"motif-v1","motif":[0,1,2,1],"variation":"answer","ending":"root"}` | Supply 2–8 indices into each active triad. Default motif is shown. The default answer alternates by section and two-bar block. It varies interior notes on grids of at least three attacks. Use repeat to disable this variation. The default ending is motif. Root ends on the last chord root. |
| bass | `{"seed":1,"pattern":"root-approach-v1"}` | Start bars and chords on their roots. Alternate root and fifth, choosing a close approach tone when a free attack precedes a chord change. |
| rhythm | `{"seed":1,"pattern":"backbeat-v1"}` | Kick on the first pulse, then alternate snare and hat. The pulse follows the meter or explicit odd-meter groups. |

The melody uses the nearest available triad tone to an unambiguous adjoining note at the selection edges. The following note takes precedence over the requested ending. Internal section entries use the previous generated pitch. The fixed register and triads limit available pitches. Unsupported patterns, extra pattern settings and invalid indices raise ValueError. The seed controls bar velocity and breaks variation ties. Pattern names and settings travel with the selected records. Replay uses retained performance choices.

<a id="timed-parts"></a>
## Rests and offbeats · example.org/staged-arrangement-v2

日本語　4小節のモチーフを使い、音の位置と長さだけを変えます。最初の小節では2拍目の音を半拍遅らせ、3拍目を越えて保持します。3拍目には新しい音を置きません。3パートの発音数は50から43に変わりました。音高とベロシティは残した音ごとに同じです。

English · Change only the timing of the four-bar motif. Delay the second attack by half a beat, sustain it across beat three and skip the third attack. The three parts move from 50 attacks to 43. Retained notes keep their pitches and velocities.

Español · Cambia solo la posición y duración de las notas del motivo de cuatro compases. Retrasa medio tiempo el segundo ataque, mantenlo durante parte del tercer tiempo y omite el tercer ataque. Las tres partes pasan de 50 ataques a 43. Las notas conservadas mantienen altura y velocidad.

简体中文　仅改变四小节动机的起音位置和时长。第二拍延后半拍起音，持续到第三拍内，第三拍不再起音。三个声部的起音总数从 50 变为 43。保留音符的音高和力度不变。

```text
480 PPQ · first bar · offsets in ticks
Beat             1          2          3          4
Window           0          480        960        1440
Straight         0–480      480–960    960–1440   1440–1920
Offbeat          0–360      720–1320   ·          1440–1800
```

[Demo](../../../../../../examples/sdk/scoped-generation/rhythm_demo.py) · [Python](../../../../../../examples/sdk/scoped-generation/staged.py) · [JavaScript](../../../../../../examples/sdk/scoped-generation/staged-review.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_rhythm_demo.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/rhythm_demo.py OUT
npm --prefix sdk/typescript run build
python examples/sdk/scoped-generation/test_rhythm_demo.py
```

Use an empty directory for straight.ostf and offbeat.ostf. Both scores start the selection at Source Tick 1920. The first melody bar uses `"1920":[[0,360],[240,600],null,[0,360]]` inside settings.gates.

- Provide every selected bar keyed by absolute Source Tick. Each entry matches one request window. Pitched windows split at chord changes, drum windows follow the meter. The pair contains integer delay from the window start and positive gate length in ticks. Null suppresses an attack without cutting a sustained note. A completely silent bar is allowed.
- The attack starts inside its own window. A gate may span later windows within the bar but must end before or at the next attack. Pitched gates cannot cross a chord change. Invalid timing raises ValueError or a receiver assertion. Retained IDs use the original window index. Indices still cover silent slots. Timing is applied after pitch choice.
- The host supplies timing for either local or provider choices. Part requests with gates require v2 on Tools revision 1. Omit gates to retain v1. Structure and harmony stay on v1. No automatic downgrade, SDK export, schema change or new package. The checkout example uses SDK 1.1.27.

<a id="groove"></a>

## Automatic groove

Choose structure and harmony first. Offer one melody, bass or rhythm candidate at a time. At 480 PPQ the second eighth moves from tick 240 to 288. Only the final pulse of each selected section gets a drum fill.

構成とコード進行を選び、メロディ、ベース、ドラムの候補をパートごとに作ります。480 PPQでは拍の裏が240から288ティックに移ります。ドラムのフィルは選んだセクションの最終拍だけに入ります。

Elige la estructura y la armonía. Genera una propuesta por parte para melodía, bajo o batería. A 480 PPQ la segunda corchea pasa del tick 240 al 288. Solo el último pulso de cada sección seleccionada lleva un redoble.

先选定曲式和和弦进行，再分别为旋律、贝斯和鼓生成候选。以480 PPQ为例，后半拍从240移到288 tick。只在所选段落的最后一拍加入鼓花。 The four-bar drum part goes from 32 to 36 attacks. The receiver checks the grid before applying the selection and can undo it.

```text
480 PPQ       1       &       2       &       3       &       4
50%           0      240     480     720     960    1200    1440  1680
60% + fill    0      288     480     768     960    1248    1440  1584  1728  1824
```

[Demo](../../../../../../examples/sdk/scoped-generation/groove_demo.py) · [Python](../../../../../../examples/sdk/scoped-generation/groove.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/staged-review.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_groove.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
npm --prefix sdk/typescript run build
python examples/sdk/scoped-generation/groove_demo.py EMPTY_DIRECTORY
python examples/sdk/scoped-generation/test_groove.py
```

`Arrangement.offer_groove(role, seed, *, swing=50, fill=True) -> dict` returns a detached candidate. Call `session.choose(item["id"])` before preflight. Use an enabled `melody`, `bass` or `rhythm` role, an unsigned 32-bit seed, integer swing 50–75 and boolean fill. Invalid settings or insufficient tick resolution raise ValueError. Swing affects 3/4 and 4/4. The 6/8 pulses retain three subdivisions. Explicit groups determine accents in 5/4 and 7/8. Fill affects drums only. Pitched gates respect chord boundaries.

For SDK 1.1.27 checkout examples, pitched parts retain v2 gates. Subdivided drums require `example.org/staged-arrangement-v3` on Tools revision 1 with `settings.drumGrid` and resolved gates. A missing capability raises SdkError. Existing v1/v2 proposals keep their timing. No new SDK export. Machine-assisted text.

<a id="inset"></a>

## Inside a verse

Keep the full existing section in the layout. Set start and end to whole-bar boundaries inside that section and use harmony=reuse. Bind only selected clips and list every replaceable note ID in replace. The two seeds move the second attack by 240 ticks. The melody meets both neighbors by a semitone. The held F chord continues, with no drum fill at the edit boundary.

構成には既存セクション全体を渡します。start と end はその中の小節境界に合わせ、harmony=reuse を指定します。対象クリップだけを割り当て、置換を許可する音符IDをすべて replace に列挙します。2案は2音目の位置が240ティック異なり、どちらも前後の音と半音でつながります。Fコードは伸ばしたまま、選択範囲の終端にフィルは入りません。

 Both hosts replayed one 6/8 bar within a verse and restored the original with Undo.

```text
Verse / F    1920       3360             4800         6720
Meter        3/4      | 6/8            | 4/4
MIDI A           71   | 72     65      | 66
MIDI B           71   | 72   65        | 66
Tick A                  3360   4320
Tick B                  3360 4080
```

[Python](../../../../../../examples/sdk/scoped-generation/inset_demo.py) · [Tests](../../../../../../examples/sdk/scoped-generation/test_groove.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/staged-review.mjs)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/inset_demo.py
```

SDK 1.1.27 checkout example. The selected clips must be empty or fully replaceable. A note crossing the selection boundary in a target clip, missing permission or altered section fails preflight. Existing whole-section proposals keep their wire format. Machine-assisted text.

<a id="held-edges"></a>

## Held notes

The 6/8 edit preserves notes from other clips crossing either edge. Only the available interval [3600,4560) is used. Touching a held note is allowed. Overlapping it by one tick fails preflight.

6/8の小節の両端をまたぐ別クリップの音符を残し、空いている区間 [3600,4560) だけを使います。前の音が終わる位置で次の音を鳴らせます。1ティックでも重なる案は適用前に拒否します。

```text
6/8        3360   3600        3990    4080     4320   4560    4800
MIDI 71  ---------)
A                 [72---------)                [65----)
B                 [72---------)       [65-------------)
MIDI 66                                                [---------
```

[Python](../../../../../../examples/sdk/scoped-generation/inset_demo.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/grouped.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_groove.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/inset_demo.py
```

For one selected bar, `Arrangement.offer_groove` intersects melody and bass gates with the free interval. A covered attack becomes a rest. If nothing fits, generation raises ValueError. Other clips stay read-only, including disabled notes. Interior notes in other clips and partial replacement of a target clip remain unsupported. The receiver independently checks v2 gates against the source. Older receivers may reject the edit. No new SDK export. Machine-assisted text.

<a id="infill"></a>

## Fill around retained notes

Keep every note in the target clip. In this 6/8 bar, the original A at ticks 3840–4200 stays in place. Both phrases start at 3600. The last note starts at 4320 or 4200 and stops at 4560.

```text
Tick     3600    3840        4200    4320    4560
A        [72----)[69--------)        [65----)
B        [72----)[69--------)[65------------)
```

[Python](../../../../../../examples/sdk/scoped-generation/inset_demo.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/staged-review.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_groove.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/inset_demo.py --infill
```

保持する全音符のIDをクリップ内の順に指定します。置換との併用はできません。各発音予定の中で最も長い空き区間を使い、同じ長さなら早い方を選びます。音符の配列には末尾に追記し、演奏順は開始位置で決まります。

Set `template.layouts[0].roles.melody.keepNoteIds = ["anchor"]` in the selected layout. Supply all 1–64 existing note IDs in clip order, omit that clip from `replace`, and use `harmony="reuse"`. Call `offer_groove` for one melody or bass bar. Each planned gate keeps its longest free interval, earliest on ties. An occupied gate becomes a rest. No available attack, stale IDs, conflicting permissions or overlap fail with ValueError. The receiver checks the retained notes independently. New notes append in storage order. Use start ticks for playback.

Tools revision 1 requires `example.org/staged-arrangement-v4` for this option. A missing capability raises SdkError. Omit the field for v1–v3. SDK 1.1.27 reference hosts only. Machine-assisted text.

The second fixture keeps two notes across the F to G change at tick 4200. New notes use [3600,3840) and [4200,4380).

`python examples/sdk/scoped-generation/test_groove.py GrooveTests.test_two_retained_notes_and_chord_change`

<a id="multi-infill"></a>

## Across bars

Keep one D across the change from 5/4 to 7/8. Both bars point to one clip. The D minor chord lasts from 3360 to 5280. Only bars receiving new notes appear in the change list.

5/4から7/8に変わる小節線をまたぐレを1音のまま残します。両小節は同じクリップを指定します。Dmは3360から5280まで持続し、新しい音が入る小節だけが変更一覧に載ります。

```text
Meter     5/4 (3+2)             | 7/8 (2+2+3)
Ticks     1920   3360    4080  4320  4560       5280    6000
Chord     F      Dm-----------------------------Bb
MIDI 62                  [-----------)
New A                                4560 4800  5280
New B                                4560 5040  5280
```

[Python](../../../../../../examples/sdk/scoped-generation/multi_infill.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/staged-review.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_groove.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/scoped-generation/multi_infill.py
```

Map all selected bar starts to one clip spanning the selection. Supply its original `keepNoteIds` once, in storage order, with reused harmony. Use 2–32 whole bars and timed melody or bass. A bar covered by retained notes can remain silent. At least one new attack is required across the selection. A different clip per bar, stale IDs or overlapping attacks fail validation. Tools revision 1 requires `example.org/staged-arrangement-v5` for this option. Single-bar infill stays on v4. Older hosts reject v5 without downgrading. SDK 1.1.27 reference hosts only. Machine-assisted text.

<a id="ensemble-infill"></a>

## Melody and bass

Compare melody A with bass B against melody B with bass A. Both preserve the original D notes. A rejected bass must leave the entire score unchanged.

メロディAとベースB、メロディBとベースAを比較します。両パートのレは元の長さで残ります。ベースが検査に通らない場合、メロディも含めスコア全体を変更しません。

```text
Source ticks    retained D     AB attack     BA attack
Melody          [4080,4560)    4800          5040
Bass            [3360,4800)    4800          5040
```

[Python](../../../../../../examples/sdk/scoped-generation/ensemble_infill.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/saved-arrangement.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_groove.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
npm --prefix sdk/typescript run build
python examples/sdk/scoped-generation/ensemble_infill.py
```

```python
ids = {"melody": melody_a["id"], "bass": bass_b["id"]}
review = session.preflight_parts(source, revision, use, ids)
```

`Arrangement.preflight_parts(source, revision, use, selections) -> dict` は構成と和声を選択後、指定した全パートの候補IDを一括検証します。成功時も失敗時も選択中の案は変わりません。戻り値は preflight と同じ形式です。

The method validates one complete combination after structure and harmony selection. Supply the original Core bytes, revision, usage condition and one retained candidate ID per requested role. The detached result has the same score, selection IDs, changes and digests as `preflight`. The active choices are unchanged on success and failure. Missing, extra, unknown, mismatched or stale choices raise ValueError. Existing callers can keep using `choose` and `preflight`. This SDK 1.1.27 checkout example reuses staged-arrangement-v5 for both parts. Machine-assisted text.

<a id="retry-part"></a>

## Retry one part

Reopen the saved duet, retain the melody and generate only a bass alternative. Each step starts a new Node process. Compare the two pending choices before applying one. Undo restores the source. Redo restores the applied score.

保存した2パートの案を開き、メロディの候補IDを保ってベースだけを作り直します。操作ごとにNode.jsを起動し直して元案と比較し、選んだ案を適用します。Undoで元のスコア、Redoで適用後のスコアに戻ります。

```text
SQLite 1   ab          structure 1   harmony 1   melody A   bass B
SQLite 2   original    structure 1   harmony 1   melody A   bass B
           variation   structure 1   harmony 1   melody A   bass seed 3
SQLite 3   apply variation
SQLite 4   undo
SQLite 5   redo
```

[Python](../../../../../../examples/sdk/scoped-generation/retry_part.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/saved-arrangement.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_saved_session.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
npm --prefix sdk/typescript run build
python examples/sdk/scoped-generation/retry_part.py
```

`SavedArrangement.stagePart(use, expectedVersion, name, role, id, raw)` returns a Promise of the updated session summary. 保存版の番号とスコアのリビジョンは別に管理します。未適用の案に限り、差し替えるパートの候補1件を渡せます。登録時は候補IDと生成元、比較・適用時は音符の内容も検査します。

For a pending selection, pass the checkpoint version string, saved name, requested role, SHA-256 ID and exact UTF-8 candidate record string. The receiver builds a new staged-session/2 round with original and variation. The previous round remains accessible by number. The score revision stays fixed until apply.

Wrong use, stale version, changed parents or context, invalid ID, wrong role and closed selections reject the Promise. Registration checks identity and lineage. Compare and apply still validate musical content. Existing stage and v1/v2 readers remain available. SDK 1.1.27 checkout example only. Machine-assisted text.

<a id="recall"></a>

## Recall an earlier take

Regenerate bass, then melody. Compare the latest combination with the earlier bass-only change. Recalling a take preserves both rounds and leaves the score untouched until apply.

ベース、メロディの順に再生成し、最新案とベースだけを変えた途中の案を比較します。呼び戻しても過去の候補は残り、適用までスコアは変わりません。

```text
Round 0    ab          melody A    bass B
Round 1    variation   melody A    bass seed 3
Round 2    variation   melody 4    bass seed 3
Round 3    current     melody 4    bass seed 3
           recalled    melody A    bass seed 3
```

[Python](../../../../../../examples/sdk/scoped-generation/recall_demo.py) · [Node.js](../../../../../../examples/sdk/scoped-generation/saved-arrangement.mjs) · [Tests](../../../../../../examples/sdk/scoped-generation/test_saved_session.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
npm --prefix sdk/typescript run build
python examples/sdk/scoped-generation/recall_demo.py
```

```js
const history = await session.choices(use);
const pair = await session.recall(use, history.version, "variation", 1, "variation");
const diff = await session.compare(use, "current", "recalled");
await session.apply(use, pair.version, "recalled", diff.right);
```

`SavedArrangement.choices(use)` returns a Promise with version, pending and rounds. Round 0 is the initial selection. 履歴番号は0から始まります。保存版の番号が古い場合や、スコアのリビジョン、変更範囲、使用条件が異なる場合は再比較できません。

Each entry lists its revision, source digest, selection IDs and whether its context matches the pending round. Compatibility alone gives no approval to apply.

`SavedArrangement.recall(use, expectedVersion, currentName, priorRound, priorName)` returns a Promise of the updated summary. Use an earlier zero-based round number and the current checkpoint version. A stale version, closed selection, different context, unknown selection, identical pair or damaged record rejects the request. Apply rechecks the result digest. Existing staged-session/2 readers can replay the new comparison as a normal round. The existing 128-event and 4 MiB checkpoint limits apply. SDK 1.1.27 checkout example only. Machine-assisted text.

<a id="mixed-history"></a>
## Candidate origins

`SavedArrangement.origins(use, name, round?) → Promise<{version, round, name, revision, sha256, use, stages}>`

Inspect a saved arrangement before comparing takes. The optional round starts at 0 and defaults to the latest. Each stage shows its ID, operation, provider version, seed and permitted uses. A missing provider list falls back to the project use. Unknown rounds or names, damaged IDs, mismatched parents or context and denied uses reject the query. Prompts and notes stay in the full record. These declarations prove neither rights nor model identity. Apply still checks the selected result. Machine-assisted text.

[Python + Node.js · SDK 1.1.27](../../../../../../examples/sdk/scoped-generation/mixed_history.py) · SQLite · offline

```js
const saved = await session.origins(use, "mixed", 0);
console.log(saved.stages.bass.provider.id, saved.stages.bass.seed); // fixture.ai 7
```

```text
0  mixed       melody (local, 1) + bass (fixture.ai, 7)
1  variation   melody (local, 4) + bass (fixture.ai, 7)
2  recalled    melody (local, 1) + bass (fixture.ai, 7) → Apply → Undo
```
