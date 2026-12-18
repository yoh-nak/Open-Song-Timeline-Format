# Scoped offline generation · Core 6.0.0

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)
Machine-assisted guide · 機械支援 · Traducción asistida · 机器辅助

<a id="ja"></a>
## 日本語

空のクリップを選び、既存のコードを保ったまま伴奏を試すための開発用サンプルです。
[Python](scoped.py) が提案を作り、[JavaScript](review.mjs) が個別の生成APIで再計算します。
下図の F は2小節で1個です。前後の旋律に最も近い和音構成音を境界に置きます。
[受入試験](test_scoped.py) は2案を比較し、B案を一括適用して元のバイト列に戻します。

<a id="en"></a>
## English

Select empty clips to propose accompaniment while retaining the existing chords.
[Python](scoped.py) proposes edits. [JavaScript](review.mjs) recomputes each part independently.
One F chord spans both bars. Boundary pitches use the nearest triad tone to each adjacent melody note.
The [acceptance test](test_scoped.py) compares two options, applies B once and restores the original bytes.

<a id="es"></a>
## Español

Selecciona clips vacíos para proponer acompañamiento sin cambiar los acordes.
[Python](scoped.py) genera las propuestas y [JavaScript](review.mjs) recalcula cada parte.
Un acorde de fa abarca ambos compases. En los extremos se elige la nota de la tríada más cercana a la melodía contigua.
La [prueba](test_scoped.py) compara dos opciones, aplica B en un paso y recupera los bytes originales.

<a id="zh"></a>
## 简体中文

选择空片段，在保留原有和弦的前提下生成伴奏候选。[Python](scoped.py) 提出候选，
[JavaScript](review.mjs) 独立重算各声部。一个 F 和弦持续两个小节，边界音选择最接近相邻旋律的三和弦音。
[测试](test_scoped.py) 比较两种方案，一次应用 B，再撤销并恢复原始字节。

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
See [fixture and host calls](test_scoped.py) and the [original two-bar score](../phrase-two-bars.ostf).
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
The example rejects 5/4 inside the selection, partial bars, stale inputs and conflicting occupied clips.
Limits are 65,536 request bytes and 262,144 score bytes. Contract violations raise ValueError or SDK errors.
The receiver is a test host for trusted local requests. No DAW, audio rendering or subjective listening test is involved.
