# Conversion worker v1 · C++20 ↔ Python

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Wire protocol](#wire) · [採用条件](#comparison)

[Worker](../../../sdk/python/src/ostf_sdk/conversion_worker.py) · [C++20](../../../sdk/python/src/ostf_sdk/conversion_example.cpp) · [Launcher](../../../sdk/python/src/ostf_sdk/conversion_demo.py) · [Cases](cases.json) · [Tests](../../../sdk/python/tests/test_conversion_worker.py)

```text
host / ホスト                                    one worker / 1変換1プロセス
  snapshot + options  ── preview ────────────►  decode → project → reopen
  review              ◄─ lossy + candidate ──  retain exact bytes
  current snapshot    ── acceptLoss ─────────►  compare request + source
  compare and save    ◄─ ok + same bytes ─────  exit
  cancel / close      ───────────────────────►  discard
```

<a id="ja"></a>
## 日本語

これは作業ブランチの開発版です。SDK 1.1.28と同じ版番号が表示されるため、専用の仮想環境にこのブランチのwheelを入れ、最初に別プロセスで `capabilities` を確認します。主旋律とコーラスの区別はホストで解決し、スコアのトラックIDを渡します。選択しない場合は全トラックを対象にします。保存先の選択、欠落の承認、編集中の状態との照合、保存とプロジェクト反映はホストが担当します。処理中はUIとオーディオスレッドを塞がないでください。

次の例で `--accept-loss` は試験用の明示承認です。実装時は `warnings`、`report.notPreserved` と候補を提示し、同じプロセスに確定か取消を返してください。対応外の機能が必要なら既存経路を維持し、不正入力を互換経路で自動再試行しないでください。実測はWindows x64の独立したC++20例です。macOS arm64とStudio本体での結合・再生は未検証です。

<a id="en"></a>
## English

Install this branch's wheel in an isolated environment. The version string still reads 1.1.28. Probe capabilities in a separate process. Resolve singer roles in the host and send track IDs in the Core score. Omit the selection for all tracks. Run outside UI and audio threads. Review losses and warnings before returning a decision to the same process. The example's explicit approval is for fixtures. The host owns the dialog, current project revision, save and adoption. Keep the existing route for unsupported features. Windows x64 standalone client tested. No Studio or macOS arm64 integration result.

<a id="es"></a>
## Español

Instale el wheel de esta rama en un entorno aislado. La versión sigue indicando 1.1.28. Consulte las capacidades en otro proceso. El anfitrión identifica melodía y coros mediante los identificadores de pista de Core. Sin selección se usan todas las pistas. Revise las pérdidas antes de confirmar en el mismo proceso. La aprobación del ejemplo solo sirve para pruebas. El anfitrión conserva la selección de archivos, el control de cambios y el guardado. Mantenga la ruta anterior para casos no admitidos. Se probó un cliente independiente en Windows x64. Studio y macOS arm64 quedan sin verificar.

<a id="zh"></a>
## 简体中文

在独立环境安装此分支的 wheel。版本号仍为 1.1.28，请先用单独进程查询能力。宿主负责区分主唱和合唱并传入 Core 轨道标识，省略选择表示全部轨道。在同一进程中核对损失后确认或取消。示例中的批准仅用于测试。文件选择、当前项目版本检查、保存及应用均由宿主负责。不支持的功能保留原有路径。仅验证了 Windows x64 独立客户端，未验证 Studio 集成及 macOS arm64。

### Installed example / インストール後の実行

Use a CPython 3.11+ environment and a C++20 compiler. Tested with CPython 3.12.14 and MSVC 14.44 on Windows x64. No JUCE, Python headers, repository paths, shells inside the worker or CLI output parsing are needed. The wheel includes the source and launcher. The host must provide a trusted Core input. Vocal exports additionally require the [pinned LibreSVIP 2.9.3 environment](../singing/requirements-exchange-win312.txt) with its dependencies and trusted codecs. DAWproject uses the standard library. No automatic installation or network access is required by the protocol.

```powershell
# Developer PowerShell with the candidate environment active
$cpp = python -c "import ostf_sdk,pathlib; print(pathlib.Path(ostf_sdk.__file__).with_name('conversion_example.cpp'))"
cl /nologo /std:c++20 /EHsc /utf-8 "$cpp" /Fe:client.exe
python -m ostf_sdk.conversion_demo ./client.exe
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 dawproject@1.0 --velocity 92 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe notes.dawproject dawproject@1.0 ostf@6.0.0 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 svp@100 --track lead --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 vsqx@4 --track upper --track lower --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 ustx@0.6 --accept-loss
```

The input files above are independent host inputs. The demo only keeps bytes in memory and checks equality. Omit the last flag to cancel. For a POSIX build use `c++ -std=c++20 "$cpp" -o client` and pass `./client` to the same module. This build path is unverified. In a native app start the worker directly with binary pipes and call `exchange::call(std::istream&, std::ostream&, const std::string&, const Bytes&) -> Reply` with serialized JSON and bytes. Parse `Reply.json` with the host's JSON library. Use `Reply.bytes` only after reviewing the full response and status. The launcher is a test harness for a trusted executable.

## Additional profiles / 追加プロファイル / Perfiles adicionales / 新增配置

**日本語**　Windows x64の作業版で試験しています。既存の単音変換はそのまま使えます。歌声は `voices-v1` を指定し、主旋律とコーラスを役割または声部IDで選びます。DAWproject用の `arrangement@1` は編集可能な中間表現です。ホストはトラック、ミキサーと素材をプロジェクトへ対応付けてください。Studio本体・macOS・歌声編集ソフトでの再生は未確認です。既存の経路を残してください。

**English**　On the Windows x64 branch build select voices by ID with `voices-v1`. Use `arrangement@1` for editable DAWproject data. Hosts map tracks, mixer and assets. Keep the existing route until application, macOS and editor verification.

**Español**　En la rama probada en Windows x64, elija voces por ID con `voices-v1`. El anfitrión asigna pistas, mezclador y recursos de `arrangement@1` al proyecto. Conserve la ruta anterior hasta verificar la aplicación, macOS y los editores.

**简体中文**　在 Windows x64 开发分支上，用 `voices-v1` 按 ID 选择声部。宿主负责将 `arrangement@1` 的音轨、混音和素材映射到工程。应用、macOS 和编辑器尚未验证，请保留原有路径。

<a id="voice-input"></a>
### voices-import-v1

<a id="shared-vocal-notes"></a>
#### Unassigned notes · 声が未指定の音符 · Notas sin voz · 未分配声部的音符

- EN · On tracks with multiple voices, keep unassigned notes in a separate lane, omit them with a warning or stop export. Shared notes stay in each assigned voice.
- 日本語　複数の声を使うトラックでは、声が未指定の音符を別声部に残す、警告して除く、書き出しを止める、のいずれかを選べます。複数の声を指定した音符は各声に残ります。
- ES · En pistas con varias voces, conserve las notas sin voz en una línea aparte, omítalas con aviso o detenga la exportación. Cada voz conserva las notas compartidas.
- 中文　在多声部轨道中，可将未指定声部的音符另存为独立声部、警告后省略或停止导出。共享音符保留在每个指定声部中。

For built-in SVP 113, VSQX 4 and USTX 0.6 export check the route's
`vocalUnassignedPolicies` before using this optional field. With
`profile=voices-v1` and `parts=all|lead|chorus`, set
`options.vocalTrackSnapshot.tracks[trackId].unassignedNotes` to
`include` (existing behavior), `exclude` or `reject`. Keep the snapshot
bound to the exact Core bytes. A single declared voice still owns all
its notes. Zero-voice tracks retain their existing classification.
After voice and part filters, `report.unassignedNotes` counts source notes
on opted-in tracks (`included`, `excluded`) before repeat expansion.
Exclusion adds `EXCLUDED_UNASSIGNED` and a loss in `notPreserved`.
Rejection returns unsupported `UNASSIGNED_VOICE` at the note with no output.
Invalid values return `VOCAL_POLICY`. Without this field the report is unchanged.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_vocal_unassigned_policy`.
In [shared_fixture](check_vocal_lanes.py), n1 belongs to both voices.
With `shared_route(fmt, data, "exclude")` the lead sings n0/n1 (la),
the chorus hums n1/n2 (m), and n3 is omitted. With `include`, n3 adds a
third line. Timing is unchanged, so the existing timing figures still apply.

<a id="vocal-source-overlap"></a>
#### Vocal timing · 声部の振り分け · Distribución de voces · 声部分配

- EN · Allocate monophonic lanes before rounding endpoints. At 960 PPQ two notes overlapping by one tick need separate lanes even if they meet at 480 PPQ.
- 日本語　出力用に時刻を丸める前に声部を振り分けます。960 PPQで1ティック重なる音は、480 PPQで境界が一致しても別の声部に残ります。
- ES · Las voces se separan antes del redondeo. Un solapamiento de un tick a 960 PPQ conserva dos voces aunque los extremos coincidan a 480 PPQ.
- 中文　先分配声部，再对时间取整。960 PPQ 下重叠一个刻度的音符，即使在 480 PPQ 下首尾相接，也会保留在两个声部。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_vocal_source_overlap`.
Use [short_overlap](check_vocal_lanes.py) with `voices-v1` and `parts=all`.
The intervals [0,480), [479,720), [720,960) produce two lines with pitches
[32,34] and [33]. With `touching=True` the second note starts at 480 and all
three notes fit on one line. SVP 113 uses blicks, VSQX 4 and USTX 0.6 use
480 PPQ. In the latter two, `ROUNDED_OVERLAP` points to the first affected
note when the output grid hides an overlap. Re-preview earlier exports:
lane numbering can change, and an extra line can now exceed the VSQX
16-line limit (`LANES`). Zero-length rounded notes still fail with
`COLLAPSED_NOTE`. The pitch and timing diagrams remain applicable.

- EN · USTX 0.6 uses explicit JSON separators so a host's compact default encoder does not change the file digest.
- 日本語　USTX 0.6のJSON区切り文字を明示し、ホストが空白を省く設定でも同じファイルを出力します。
- ES · USTX 0.6 fija los separadores JSON para evitar cambios en el archivo cuando el anfitrión omite espacios.
- 中文　USTX 0.6 明确指定 JSON 分隔符，宿主使用紧凑编码时也能保持输出文件一致。

[Lane limits · 声部数 · Límites de voces · 声部上限](check_vocal_lanes.py) · `python examples/sdk/conversion-host/check_vocal_lanes.py`

| Format | voices-v1 maxTracks | maxLanes (both directions) |
|---|---:|---:|
| SVP 113 | 8192 | 8192 |
| USTX 0.6 | 8192 | 8192 |
| VSQX 4 | 64 | 16 |

`python examples/sdk/conversion-host/check_vocal_lanes.py --full`

`python -m ostf_sdk.conversion_demo CLIENT INPUT.ostf ostf@6.0.0 svp@113 --parts all --large-media`

- EN · For explicit parts check `laneReport` first. Use [expanded](check_vocal_lanes.py) with the original score to recover each voice. When either the detailed list (through 512) or runs (above 512) exceed the budget, laneRefs-v1 uses four Base64 characters per line. SVP 113 accepts 8 MiB in large-media-v1, including export from OSTFP.
- JA · parts 指定時は laneReport を先に確認します。通常の一覧（512声まで）や連続区間（513声以上）が大きすぎる場合は、laneRefs-v1 が1声をBase64の4文字で表します。元のスコアと expanded 関数で各声部を復元できます。large-media-v1 は OSTFP からの書出を含め SVP 113 側で 8 MiB まで扱えます。
- ES · Con parts, consulte primero laneReport. Si la lista (hasta 512 voces) o los grupos (desde 513) exceden el límite, laneRefs-v1 usa cuatro caracteres Base64 por voz. Use expanded con la partitura original. SVP 113 admite 8 MiB en large-media-v1, también desde OSTFP.
- ZH · 指定 parts 时先检查 laneReport。列表（最多 512 声部）或连续分组（从 513 声部起）过大时，laneRefs-v1 用四个 Base64 字符表示一个声部。使用 expanded 和原始乐谱恢复对应关系。large-media-v1 支持最大 8 MiB 的 SVP 113，包括从 OSTFP 导出。

`python -m ostf_sdk.conversion_demo CLIENT INPUT.ostfp ostfp@2.0.0 svp@113 --parts all --large-media`



**EN** Overlapping notes may use several lines per track. Check maxLanes before conversion. If the split exceeds that count the entire proposal is refused. Check frame and report limits separately.

**日本語** 同時に鳴る音は複数の声部に分かれます。変換前に maxLanes を確認してください。分割後に上限を超えると候補を返しません。ファイルとレポートの容量上限もそれぞれ確認してください。

**ES** Las notas simultáneas pueden dividirse en varias voces. Consulte maxLanes antes de convertir. Si se supera el límite se rechaza toda la propuesta. Compruebe también los límites del informe y del archivo.

**中文** 同时发声的音符会分为多个声部。转换前请检查 maxLanes。超过上限时不生成候选文件。还需检查文件和报告的大小限制。

[Reader](../../../sdk/python/src/ostf_sdk/_vocal_import.py) · `svp@113` / `vsqx@4` / `ustx@0.6` → `ostf@6.0.0`

```json
{"v":1,"op":"preview","source":"vsqx@4","target":"ostf@6.0.0","options":{}}
```

```sh
python -m ostf_sdk.conversion_demo ./client.exe vocals.vsqx vsqx@4 ostf@6.0.0 --accept-loss
python compare_daw.py candidate.dawproject saved.dawproject
```

- 日本語　歌唱を編集用のスコアに取り込みます。全声部を対象とし、トラック指定はできません。各形式で2声204音の歌詞・音高・開始・長さを往復し、VSQXではベロシティも照合。予備小節を除いた拍子とテンポの変更はSDKで1920 tickに戻ります。歌手、発音、調声、ミックス、ID、末尾の無音、区切りは保持しません。原本を残し、警告を確認してから採用してください。
- English · Import all voices into an editable score. Each format matched two voices and 204 notes including lyrics, pitch, onset and length, plus velocity for VSQX. The SDK restores the VSQX meter and tempo change at tick 1920 after removing the count-in. Keep originals and review losses before acceptance.
- Español · Importe todas las voces a una partitura editable. Cada formato conservó dos voces y 204 notas con letra, altura, inicio y duración, además de velocidad en VSQX. Tras quitar el compás previo, el SDK recuperó ambos cambios en el tick 1920. Conserve los originales y revise las pérdidas de cantante, fonemas, ajustes, mezcla, identificadores, silencio final y agrupación.
- 简体中文 · 全部声部导入可编辑的乐谱。每种格式核对两声部 204 音的歌词、音高、起点和时长，VSQX 另核对力度。去掉预备小节后，SDK 将变拍与变速还原至 1920 tick。请保留原件，确认歌手、发音、调声、混音、标识、结尾静音及分组的损失。

| Input | Accepted layout · 対応範囲 · Alcance · 范围 |
|---|---|
| SVP 113 | JSON + optional NUL, 1 mainGroup/track, no offsets or library, exact PPQ 480…960000, generated title |
| VSQX 4 | UTF-8, 480 PPQ, 1 preMeasure, 1 vsPart/track, no CC or WAV |
| USTX 0.6 | 480 PPQ, 1 ordered part/track, one JSON value per top-level key on the same line, no wave parts |

Up to 4 MiB (8 MiB for SVP 113 in large-media-v1), 8192 monophonic tracks (16 for VSQX), 8192 notes. Omit `trackIds`. Re-encoding must match tracks, events, tempos and bar-aligned meters. Review `VOCAL_NOTES_ONLY` and `report.notPreserved` for discarded singer, phonemes, tuning, mixer, identifiers, grouping and trailing silence. Use fallback for `PART_LAYOUT` or `OFF_GRID`. Reject invalid `PART_BOUNDS`. The VSQX third-party risk below remains.

[DAWproject comparison](compare_daw.py) uses trusted flat fixtures only. On Windows x64 an independent native test executable reopened and saved both SDK outputs from `arrangement-zip@1`. The 1-lane and 9-lane cases matched 2 and 2049 notes including duplicates, pitch, channel, attack and release velocity at 7 bits, clip enable, position and duration rounded to 960 PPQ, and the one WAV by SHA-256. XML formatting and mixer floats can differ. This does not verify live project mapping, undo, macOS or application integration.

<a id="vocal-package"></a>
### OSTFP → SVP 113 / VSQX 4 / USTX 0.6 · vocalTrackSnapshot

A host can export an unsaved track name or vocal assignment without unpacking the project. Check `vocalPackageSha256: true` on the selected `voices-v1` route. For example, with the actual selected track ID and original archive bytes, send the following snapshot inside `options` alongside `parts`.

```python
from hashlib import sha256

def vocal_options(archive, track_id):
    snapshot = dict(packageSha256=sha256(archive).hexdigest(),
                    tracks={track_id: dict(vocal=True, name="Session Vocal")})
    return dict(profile="voices-v1", parts="all", vocalTrackSnapshot=snapshot)
```

`packageSha256` covers all OSTFP bytes, including ZIP metadata. A malformed value gives `invalid/VOCAL_PACKAGE_DIGEST`. A change gives `stale/VOCAL_PACKAGE_CHANGED` before extraction. Reconfirm the live selection with a new preview. If supplied too, `sourceSha256` must still match the exact embedded Core bytes. A mismatch gives `stale/VOCAL_SOURCE`. Older clients may keep sending only the Core digest, leaving the archive check to the host. Core-only input requires the Core digest alone. The report returns `vocalPackageChecked: true` only after the archive check. Report fields `sourceSha256` and `scoreSha256` identify the input archive and embedded score. Session audio and mixer settings remain outside this export.

日本語 · 編集中の歌唱トラック名や分類を渡す際、OSTFP全体のハッシュで対象を確認できます。スコアのハッシュも渡すと両方を照合します。再梱包後は選択内容を確認し直してください。

Español · Para exportar nombres o asignaciones vocales sin guardar, compruebe el resumen del archivo OSTFP. Si envía también el del documento Core, se comprueban ambos. Confirme de nuevo la selección tras volver a empaquetar.

简体中文 · 导出未保存的歌唱轨道名称或分类时，可核对整个 OSTFP 的摘要。同时提供 Core 摘要时会核对两者。重新打包后请再次确认选择。

Run [check_vocal_package.py](check_vocal_package.py) with the development SDK. It compares four notes from the same track via Core and OSTFP 1.2 or 2.0 in each format.

<a id="voice-parts"></a>
### voices-v1 · all / lead / chorus

```python
from hashlib import sha256
from ostf_sdk import conversion_worker as worker

def export_selection(core_bytes, track_id, target="svp@113"):
    snapshot = dict(sourceSha256=sha256(core_bytes).hexdigest(),
                    tracks={track_id: dict(vocal=True, name="回答")})
    request = dict(source="ostf@6.0.0", target=target,
                   options=dict(profile="voices-v1", parts="all", vocalTrackSnapshot=snapshot))
    return worker.prepare(request, core_bytes)
```

CLI · `--parts all --vocal-track-snapshot JSON` · [test_live_vocal_tracks](../../../sdk/python/tests/test_conversion_worker.py)

- EN · Add a live backing track without dropping the saved lead. A declared voice name takes priority. A rename alone adds no singer. Rebuild the snapshot after edits.
- JA · 保存済みの主旋律を残して、編集中のコーラスを追加します。声部名があれば優先します。名前を変えただけでは歌声に分類しません。編集後は対応表を作り直します。
- ES · Añada un coro sin quitar la melodía principal guardada. Tiene prioridad el nombre de voz declarado. Cambiar el nombre no añade una voz. Actualice los datos después de editar.
- ZH · 保留已保存的主旋律并添加编辑中的和声轨。已声明的声部名优先。仅修改名称不会添加歌声。编辑后请重新生成映射。

[Implementation](../../../sdk/python/src/ostf_sdk/_vocal_arrangement.py) · [Fixture](../singing/voices.ostf) · [Tests](../../../sdk/python/tests/test_conversion_worker.py) · [External comparison](check_external.py)

- 日本語　同じトラックで歌う主旋律とコーラスを分けて書き出します。同じ音符を複数の歌手に割り当てた場合、各声部の歌詞を優先し、指定がない場合に限り共通の歌詞を使います。歌手の指定がない音は別の声部として警告します。音源や調声は引き継ぎません。
- English · Export lead and backing voices separately even on a shared track. Per-voice words override unscoped lyrics on shared notes. On multi-voice tracks, unassigned notes form a separate line with a warning. Voice banks and tuning are excluded.
- Español · Exporte la voz principal y los coros por separado aunque compartan pista. La letra de cada voz tiene prioridad sobre la común. En pistas con varias voces, las notas sin asignar forman una línea aparte con aviso. Se excluyen bancos de voz y ajustes de afinación.
- 简体中文 · 同一轨道的主唱与伴唱可分别导出。共用音符优先使用各自声部的歌词，未指定时才使用通用歌词。多声部轨道中未分配的音符单独成行并提示。不包含音源和调声。

```json
{"v":1,"op":"preview","source":"ostf@6.0.0","target":"svp@113","options":{"profile":"voices-v1","parts":"lead","primaryTrackId":"lead"}}
```

```sh
python -m ostf_sdk.conversion_demo ./client.exe ../singing/voices.ostf ostf@6.0.0 svp@113 --parts lead --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe ../singing/voices.ostf ostf@6.0.0 vsqx@4 --parts chorus --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe ../singing/voices.ostf ostf@6.0.0 ustx@0.6 --parts all --primary-track lead --accept-loss
python check_external.py --score input.ostf --prefix combined --parts lead.svp chorus.svp
```

Probe `parts` on the voices-v1 route. Omit it to keep the existing single-owner policy. Supported source editions and target clocks are unchanged. The part selector is also available for supported score projections from OSTFP. Recheck the current score and selection on acceptance. The example client confirms equality and never saves a project.

1. Set `parts` to `all`, `lead` or `chorus`. An optional `primaryTrackId` overrides the song's primary melody ID for this request. Otherwise, absent that ID, use the first lead or melody track. The only voice on a primary track is lead. With multiple voices, lead or melody roles and a first unlabelled voice on that track are lead. Without a primary track, lead or melody voice roles qualify. Other eligible voices are chorus. No pitch-based classification.
2. Explicit `trackIds` also nominate pitched tracks for export. Without that selection use voices, lyrics, primary track or vocal/backing track roles. Omit drums, fixed triggers and inactive notes. Further restrict by `voiceIds` only when all requested voices should contribute to the selected part. No match returns `NO_NOTES` or `EMPTY_VOICE`.
3. Use performance note IDs and scoped lyric links to assign shared notes. For a multi-voice track, an unassigned line is lead on the primary track and chorus elsewhere. Review `SHARED_NOTE`, `JOINED_LYRICS`, `UNASSIGNED_VOICE` and exclusion warnings. A scoped unit must belong to the voice document. A link spanning included and excluded notes returns `PARTIAL_ALIGNMENT` to avoid shifting syllables.
4. Up to 8192 output notes after expansion, 8192 monophonic lines (16 for VSQX). When present, `report.lanes` gives `trackId`, nullable `voiceId`, `part` and one-based `line` within the voice. These IDs belong to the host report and cannot be inferred from imported files.

| Windows x64 · source | Lead · 主旋律 | Chorus · コーラス | All · 全声部 |
|---|---:|---:|---:|
| Core 6.0.0 fixture, all three formats | 8 | 16 | 24 |
| Core 5.1.0 external comparison | 194 | 10 | 204 |
| Core 5.2.0 shared singing / humming track | 2 | 2 | 4 |

The external check uses trusted local combined.svp, combined.vsqx and combined.ustx files. Separate SVP files matched directly. VSQX and USTX subsets matched the corresponding tracks of the checked combined export. Also checked active takes, reversed note IDs and melisma in the 5.2.0 examples. This measures note and lyric exchange. Playback, live selection state, voice models and macOS remain unverified.

### voices-v1

```json
{"v":1,"op":"preview","source":"ostf@6.0.0","target":"svp@113","options":{"profile":"voices-v1","voiceIds":["v.lead"],"fallbackLyric":"la"}}
```

```sh
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 svp@113 --voice v.lead --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 vsqx@4 --voices-v1 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 ustx@0.6 --voices-v1 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe arrangement.json arrangement@1 dawproject@1.0 --accept-loss
```

[Score](../singing/voices.ostf) · [Editable arrangement](arrangement.json) · [Encoder](../../../sdk/python/src/ostf_sdk/_vocal_arrangement.py)

- Match source, target **and profile** in capabilities. Route limits supersede legacy top-level clock and track limits. The built-in encoder accepts projections of standalone OSTF 5.1.0, 5.2.0, 5.4.0 and 6.0.0. No edition upgrade, full schema validation or take resolution. Pass resolved enabled clips. With Core 6.0.0, omitting the profile for VSQX and USTX still selects LibreSVIP.
- Up to 8192 input tracks and output lines for SVP 113 and USTX 0.6, or 64 input tracks and 16 output lines for VSQX 4, integer PPQ 1–1,000,000. Optional top-level `trackIds` narrows the selection before `voiceIds`. Use explicit tracks when there are no declared voices. Voice assignment uses performance and alignment references, then a unique voice on the track. Overlaps open additional monophonic lines. Equal groups pair in time order where timestamps exist, otherwise unit order. Unequal groups concatenate text then use hyphens. Missing words use pronunciation, then hum “m” or fallback. No singer, tuning or phoneme transfer. VSQX uses placeholder “a” and velocity default 64.
- Step tempo, meter at bar boundaries. Start and end round independently to nearest tick, ties up. SVP 113 uses 705600000 blick per beat and trailing NUL. VSQX 4 and USTX 0.6 use 480 PPQ. VSQX adds one initial measure and centi-BPM rounding. USTX writes `time_signatures` for LibreSVIP 2.9.3. The reference file used singular `time_signature`. Collapsed notes and mid-bar changes are unsupported.
- **注意**　VSQXで拍子が変わる場合は `METER_READER_RISK` を確認してください。4/4から3/4への変更と同時にテンポを変えた例で、先頭小節を除く変更位置は1920 tickですがLibreSVIP 2.9.3では2400 tickでした。互換性を要する場合は既存経路を維持してください。
- Reader caveat / Precaución / 注意　VSQX 4/4 → 3/4, 1920 → 2400 ticks in LibreSVIP 2.9.3. Keep fallback / Mantenga la ruta anterior / 保留原有路径. SVP reader adds a bar to later meter and tempo events. USTX reader adds 1920 ticks to later tempos.

### arrangement@1

```json
{"v":1,"op":"preview","source":"dawproject@1.0","target":"arrangement@1","options":{"resolveNotes":true}}
```

- Reverse source and target and omit options to export. This UTF-8 JSON structure is a worker payload, outside OSTF Core. `version` is integer 1, `title` a string or null, `project` an ordered tree of `[element, stringAttributes, children]`, `assets` a map of safe audio/*.wav member names to base64 PCM WAV bytes. All four keys are required. See the [field whitelist](../../../sdk/python/src/ostf_sdk/_arrangement_archive.py). Max 64 assets, 4 MiB aggregate expanded members, 4 MiB per frame including JSON/base64 expansion, depth below 24. No filesystem extraction. Re-encoding changes ZIP layout and XML formatting.
- Preserve channel, velocity and release, clip offsets, loops, referenced Notes, markers, mixer and linear or held pan and held tempo points. Optional `resolveNotes` materializes note loops and shared references, clips gates to the window and converts seconds on Clips through the tempo map. Limit 32768 source visits plus expanded events. The [example](arrangement.json) repeats its one stored note at beats 2 and 4. Unit changes, reference removal and excluded notes are losses. The default profile excludes FLAC/AIFF. See normalizeAudio below. No general plug-in graph or complete XSD validation at runtime. The host still needs to bind the tree to live state.
- ホストは `project` の各要素を「要素名・文字列属性・子要素の配列」として読みます。`assets` のWAVとトラックの関連付け、保存承認、編集中データへの反映はホスト側です。`resolveNotes` を省くとループ・参照を保持し、指定すると音符を展開します。元のループ構造は失われます。

### Windows x64 evidence

CPython 3.12.14, MSVC C++20, [49 worker tests](../../../sdk/python/tests/test_conversion_worker.py), 10 CLI tests, 51 installed-client transactions with optional codecs and 5 render tests. Optional LibreSVIP 2.9.3 independently reopened three exports. [External comparator](check_external.py) accepts trusted local files only. Run `python check_external.py --score input.ostf --prefix reference --schemas XSD_DIR a.dawproject b.dawproject` with reference.svp, reference.vsqx and reference.ustx in the emitted subset. External files are not redistributed.

<a id="mix-loop"></a>
### DAWproject 1.0 · mixer and audio loops

[Fixture](mixer.json) · [Comparison](check_mixer.py) · [Worker tests](../../../sdk/python/tests/test_conversion_worker.py)

- 日本語　トラックとマスターの音量、ミュート、ソロ、パンの直線・段階補間を保持します。音声ループの再生位置が必要な場合は下の2項目を指定してください。元のクリップを残したまま最大256区間を返します。区間を個別に鳴らす場合は、元のループを重ねて再生しないでください。
- English · Preserve track and master levels, mute, solo and linear or held pan. Request both options below to plan up to 256 audio intervals without changing the clip. Play either the source loop or the intervals once.
- Español · Se conservan volumen de pistas y salida, silencio, solo y panorama lineal o escalonado. Las dos opciones devuelven hasta 256 intervalos sin modificar el clip. Reproduzca el bucle original o los intervalos una sola vez.
- 简体中文 · 保留轨道与主输出音量、静音、独奏、线性或阶梯声像。使用下方两个选项可得到最多 256 个播放区间，原片段保持不变。请避免同时播放原循环和展开后的区间。

```json
{"op":"preview","v":1,"source":"dawproject@1.0","target":"arrangement@1","options":{"normalizeAudio":true,"resolveAudioLoops":true}}
```

```sh
python check_mixer.py --write cases
python -m ostf_sdk.conversion_demo ./client.exe cases/loop.dawproject dawproject@1.0 arrangement@1 --resolve-audio-loops --accept-loss
python check_mixer.py --saved saved-mixer.dawproject saved-loop.dawproject
```

Use a new directory for the first command. The last command takes trusted copies saved independently with the loop materialized. The demo flag sets both options. Probe `panInterpolation`, `volumeUnits` and the input route options for `arrangement@1` or `arrangement-zip@1`. Existing clients can omit the loop option. A normalized import then still rejects loops with `AUDIO_LOOP`. The unmodified tree remains available through ordinary import for supported WAVs.

`report.mixer` counts channels including masters, master strips, dB levels, linear and held pan points and mixed pan curves. Follow each Target parameter ID to the channel Pan. Preserve per-point modes or keep the existing route on `MIXED_PAN_INTERPOLATION`. Tempo points require hold. Negative gain values are accepted only in decibels. No effects or graph rendering.

Loop offsets and bounds are seconds on the sample grid. An offset at or after loop end wraps into the loop. An earlier intro plays once. The final interval stops at the transport-derived duration rounded to the nearest sample. `LOOP_GRID` rejects fractional source frames, `AUDIO_RANGE` rejects an out-of-bounds region, `AUDIO_WINDOWS` limits all clips together. Apply clip fades once at the outer boundaries. The reported windows do not bake in fades, gain, mute or pan.

Windows x64, installed wheel, independent native read and resave, both XML schemas checked on SDK output. Track −6 dB and master −3 dB matched after conversion to linear gain within 0.000001. Routing to master, mute, solo, normalized pan 0.25 → 0.8 at beats 0 and 3 matched. The 24 kHz loop crosses 120 → 90 BPM at beat 4.

| Start beat · 開始拍 · Pulso · 起拍 | Source frame · 素材位置 · Origen · 源帧 | Frames · 長さ · Duración · 帧数 | Resaved ticks · 再保存 · Guardado · 重存 (960 PPQ) |
|---:|---:|---:|---:|
| 3.990 | 48 | 96 | 3830–3838 |
| 3.998 | 24 | 120 | 3838–3846 |
| 4.006 | 24 | 120 | 3846–3853 |

Source offsets matched and both endpoints of each interval matched after rounding to ticks. This comparison does not verify rendered sound or live host state.

<a id="clip-render"></a>
### DAWproject 1.0 · PCM24 clip export

[Renderer](../../../sdk/python/src/ostf_sdk/_clip_render.py) · [Sample comparison](check_clip_render.py) · [Worker tests](../../../sdk/python/tests/test_conversion_worker.py)

- 日本語　音声クリップを選んでトリム、ゲイン、拍単位のフェード、秒単位のループを24ビットWAVに反映し、DAWprojectに埋め込みます。別のクリップが同じ素材を使うときは元のWAVも残します。設定は後から個別に編集できなくなるため原本を保管し、飽和と末尾の無音を確認してください。音程と時間の変更は[追加指定](#clip-warp)を参照してください。
- English · Select audio clips for a portable DAWproject with trims, gain, beat fades and second-based loops printed to 24-bit WAV. Keep originals for editable settings. Other references retain the source WAV. Check for clipping and padded silence. See [pitch and timing](#clip-warp) for optional edits.
- Español · Aplique recortes, ganancia, fundidos en pulsos y bucles en segundos a los clips elegidos y guárdelos en WAV de 24 bits dentro del DAWproject. Las demás referencias conservan el WAV original. Guarde los ajustes originales y revise la saturación y el silencio final. Véase [tono y tiempo](#clip-warp).
- 简体中文 · 选择音频片段，将裁切、增益、按拍淡入淡出及按秒循环写入 24 位 WAV 并嵌入 DAWproject。其他片段引用的原始 WAV 保留。请另存原始编辑参数并检查削波和尾部补零。参见[音高与时间](#clip-warp)。

```sh
python check_clip_render.py --write prints
python -m ostf_sdk.conversion_demo ./client.exe prints/source.json arrangement@1 dawproject@1.0 --render-clip "$(cat prints/edit.json)" --accept-loss
python check_clip_render.py --saved independently-saved.dawproject
```

Run from this example directory in a POSIX shell with the installed wheel and compiled client. Use a new directory for the first command. The last command takes a trusted independent resave of `prints/rendered.dawproject`. The Python fixture is portable, and the [installed check](check_installed.py) passes the JSON argument directly on Windows.

Probe `renderClips` in the export route options. The frame body remains the editable arrangement JSON or the opt-in `arrangement-zip@1` bundle. Omit the option for ordinary archive export. The default frame ceiling is 4 MiB. Only a worker launched with `--large-media` advertises 76 MiB, with separate route limits.

```python
from hashlib import sha256

edit = dict(clip=0, sourceSha256=sha256(wav_bytes).hexdigest(), gainDb=-6)
request = dict(v=1, op="preview", source="arrangement@1", target="dawproject@1.0",
               options=dict(renderClips=[edit]))
```

- Use 1–64 distinct zero-based Clip indices in XML document order including note clips. Select audio only. Bind each to the SHA-256 of its complete WAV bytes. A mismatched digest returns stale with `ASSET_CHANGED`. Recheck the entire current input and edits at acceptance. Cancel discards the staged candidate.
- Mono or stereo PCM16/24, original sample rate. Use beat placement, seconds for content and beat fades. Optional `gainDb` defaults to 0, range −100 (silence) to +24. The optional positive integer `sourceFrames` limits the source after playStart for non-loop clips. The timeline duration sets the output length. Start and end round separately to sample frames. Unused output frames are zero. Sample-aligned loop bounds use an exclusive end. Fades multiply across the entire clip using the step tempo map. Keep clip enable and mixer state separate.
- `report.renderedClips` identifies each clip, sample rate, frame count, WAV SHA-256, padded frames and clipped channel samples. Check `RENDERED_CLIPS` and `PCM_CLIPPED`. Rendered clips start at source frame zero without repeated loop or fade attributes. Matching output assets share a digest path. Original handles, edit controls and WAV metadata can be lost.
- Reject fractional frame positions beyond 0.000001 frame (`SOURCE_GRID`), incompatible loop trim (`LOOP_TRIM`), unsupported edit keys (`EDIT`) and oversized output (`RENDER_BYTES`). Large mode budgets 16 MiB per WAV and 64 MiB combined. Keep the existing path for effects, unsupported mappings, clocks or larger assets.
- Windows x64 · 24 kHz mono test ramp, −6 dB, beats 3.75–4.375 crossing 120 → 90 BPM, 0.5-beat fade-in and 0.125-beat fade-out. All 9000 samples matched the independent calculation within one PCM24 unit. Both XML schemas passed. A standalone native reader saved the embedded WAV byte-for-byte. Live playback and macOS remain unverified.

<a id="clip-warp"></a>
### DAWproject 1.0 · clip pitch and timing

[Timing](../../../sdk/python/src/ostf_sdk/_clip_warp.py) · [C++20 source](../../../sdk/python/src/ostf_sdk/clip_stretch.cpp) · [Dependency hashes and build](build_clip_stretch.py) · [Measurement](check_clip_warp.py)

- 日本語　通常の速度変更では音程も変わります。指定区間の移調と音程を保った伸縮には、別途ビルドする任意モジュールを使用します。切り取り後の素材を移調し、時間位置を変更してからゲインとフェードを適用します。出力は編集を反映した24ビットWAVです。後で修正できるように素材と編集設定を残してください。
- English · Rate changes also change pitch. Build the optional module for regional transposition or pitch-preserving stretch. Transpose trimmed samples, map time, then apply gain and fades. Keep source assets and edit settings alongside the printed PCM24 WAV.
- Español · Al cambiar la velocidad también cambia el tono. Compile el módulo opcional para transponer regiones o estirar manteniendo el tono. Tras recortar, se transpone, se ajusta el tiempo y se aplican ganancia y fundidos. Conserve el original y los ajustes junto al WAV de 24 bits.
- 简体中文 · 普通变速也会改变音高。分段移调及保调变速需要另行构建可选模块。先裁切并移调，再映射时间，最后应用增益和淡入淡出。请在输出 24 位 WAV 后保留原素材及编辑参数。

Add fields to one `renderClips` edit. The following uses the digest of the complete original WAV. Beat units are quarter notes. The normalized coordinates are fractions, independent of PPQ.

```python
from hashlib import sha256

edit = dict(clip=0, sourceSha256=sha256(wav_bytes).hexdigest(),
            pitchRanges=[dict(start=0, end=0.5, semitones=3)],
            warp=dict(cycleBeats=3, markers=[[0.5, 0.25]], preservePitch=True))
```

| Field | Contract |
|---|---|
| `pitchRanges` | Up to 4096 sorted, non-overlapping ranges on the trimmed source. Start and end in [0,1], end exclusive, integer semitones −24…24. Crossfade both edges for up to 5 ms. |
| `warp.cycleBeats` | Positive duration of one pass, minimum 0.000001 beat. Zero or omitted plays at native rate. |
| `warp.markers` | Up to 128 pairs of timeline and source fractions strictly increasing between implicit [0,0] and [1,1]. Requires a cycle. Linear between markers. |
| `warp.phase`, `warp.loop` | Initial cycle fraction 0…1 and repeat flag. Defaults 0 and false. Use the trimmed source for repetitions. Remove native loopStart and loopEnd before selecting this mapping. |
| `warp.leadingBeats`, `warp.limitBeats` | Initial silence and optional one-shot limit from source onset. Defaults zero. A positive limit cannot be combined with loop. |
| `warp.preservePitch` | Defaults false. True requires cycleBeats and the native module. Each pass restarts processing at the loop boundary. |

Query export route capabilities for `rateWarp`, `pitchRanges`, `preservePitch` and `stretchBackend`. Use the original route on `STRETCH_REQUIRED` or unsupported clocks. Reject overlapping pitch ranges, reversed markers, sub-sample ranges and duplicate loop controls. No automatic substitution of a rate change for requested pitch preservation. The native path accepts 8000–192000 Hz, up to 4096 DSP passes per request. Across selected clips the timing path permits 32 × 2²⁰ source channel samples. DSP work is capped at 128 × 2²⁰ channel samples counting the processed range or whole source per warp pass plus a quarter-second allowance per pass. Output byte ceilings still apply.

Review `PRINTED_TIMING` and `report.renderedClips` fields `leadingFrames`, `paddedFrames` (tail only), `pitchRanges` (active count), `pitchPreserved` (warp mode) and `nativeStretch`. The output retains the resulting samples. The original timing controls and interval boundaries cannot be recovered from that WAV.

#### Optional local build

Use a fresh writable virtual environment with the branch wheel. No native library or third-party headers are included. The wheel contains the C++ source. Run from this example directory with an x64 MSVC C++20 developer prompt on Windows. Supply a trusted [Signalsmith Stretch](https://github.com/Signalsmith-Audio/signalsmith-stretch) 1.3.2 header tree with [Linear](https://github.com/Signalsmith-Audio/linear) under `signalsmith-linear`. The build script verifies exact bytes for all three headers and both MIT notices before compiling. It places the module and notices beside the SDK in that environment. Retain both notices when redistributing. The worker loads only its package-local module. Start a fresh worker after installation. Do not take library paths from project files.

```sh
python check_clip_warp.py --write rate-test --client ./client.exe
python build_clip_stretch.py PATH_TO_PINNED_HEADERS
python check_clip_warp.py --write native-test --client ./client.exe --native
```

Each measurement needs a new directory. The client runs preview and acceptance. The example also writes the independently generated candidate for inspection. The C++ source and compiler invocation for macOS are unverified.

| Windows x64 · synthetic stereo 24 kHz | Frames | Left Hz | Right Hz |
|---|---:|---:|---:|
| Native-rate source | 24000 | 440 | 660 |
| Three beats at 120 BPM, rate change | 36000 | 293.64 | 440 |
| +12 semitones | 24000 | 880 | 1320 |
| Three beats, marker [0.5,0.25], preserve pitch | 36000 | 440 | 660 |

Frequency estimates use positive zero crossings away from the edges. All three outputs passed both XML schema checks and retained identical WAV bytes after independent native resave. On the same machine, a separate reference build of the audio core used the same headers, default preset, seed 0 and 256-frame blocks. For +12 semitones the maximum absolute float difference over 48000 channel samples was 1.49 × 10⁻⁸ (0.125 PCM24 unit). Both 72000-sample warp outputs matched exactly. This comparison covers these signals and settings only. Full session playback, plug-in graphs and live host integration remain unverified.

<a id="clip-tree"></a>
### DAWproject 1.0 · nested Clips

[Example](check_clip_tree.py) · [Implementation](../../../sdk/python/src/ostf_sdk/_clip_tree.py)

Run `python examples/sdk/conversion-host/check_clip_tree.py` with the development wheel installed.
Use this when a repeated section begins halfway through a note or ends halfway through a warped recording.
Keep options empty to retain editable references, empty beat clips and loops.
Check `nestedClips`, `emptyBeatClips`, `warpLoops` and `maxClipLevels` before requesting expansion.
The same preview works with target `arrangement-zip@1` in large mode.

```json
{"v":1,"op":"preview","source":"dawproject@1.0","target":"arrangement@1","options":{"resolveClipTiming":true,"resolveNotes":true,"normalizeAudio":true}}
```

- Preview first. `FLATTENED_CLIPS` means containers, loop structure, timeline IDs, references and unused media can disappear. Review the new clip indices before calling `renderClips`. Keep the original. Use the existing loss approval and digest checks.
- The three (start, duration) pairs in beats are (2, 1), (3.5, 1.5), (6.5, 1.5). Repitch at 24 kHz prints 24000 and 18000 frames. Windows x64. No external DAW playback claim.
- Eight container levels including the outer Clips list and its nested Lanes. 32768 visits to containers, clips and passes, 4 MiB expansion budget. Cycles return invalid/CLIP_CYCLE. Excess depth or work returns limit/CLIP_DEPTH or EXPANSION. A nested seconds list accepts Audio or [seconds notes](#nested-second-gates) with explicit contentTimeUnit="seconds" or [beat notes](#nested-note-seconds) with explicit contentTimeUnit="beats". Another list inside that clock is unsupported (NESTED_CLOCK). Empty clips allow beat time, duration, name and enable only. Existing timing and preview diagrams still apply to each expanded window.

#### Track routing

A repeated phrase may contain an answering voice assigned to another track.
Check `nestedLanes`, `directLaneNotes` and `laneTrackRouting` on the arrangement route.
Use the same preview above with `resolveClipTiming` and `resolveNotes` enabled.
Omit `normalizeAudio` for notes alone. Read `report.clipTiming` for optional counts
`nestedLanes` (clip placements), `directNotes` (lists) and `trackOverrides` (explicit timeline assignments).
A child inherits the current track unless its own track ID takes precedence.
Existing destinations keep their original clips. A track with no outside lane gets a new lane if needed.
Preview `ROUTED_LANES` before accepting the loss of grouping, references and local positions.
No options preserves the editable tree. Older workers without these flags should keep the original path.

| Independent fixture | Test track | Response track |
|---|---|---|
| `lanes()` | Key 60 at beats 2, 3.5, 6.5 | Key 67 at the same positions |
| `direct()` | Same plus key 72 at beat 9 for 0.5 beat | Same, assigned by Notes |

Windows x64 · The three repeated gate lengths are 1, 1.5 and 1.5 beats. Both examples use the same window diagram as the clip example. Run the script above to verify both. A broken track ID is invalid. Unassigned nested content (`MISSING_TRACK`), conflicting warp and audio tracks (`WARP_TRACK`) and nested automation without explicit approval (`LANE_CONTENT`) block expansion. Preserve the input and use editable mode.

日本語 · 親のトラックを引き継ぎ、子の指定を優先します。2トラックで6音と7音を照合しました。展開するとグループ分けが失われます。入れ子の自動化を保持するにはオプションを省略します。

Español · La pista explícita del hijo tiene prioridad sobre la heredada. Se comprobaron dos pistas con 6 y 7 notas. La expansión pierde la agrupación. Omita las opciones para conservar la automatización anidada.

中文 · 默认继承父轨，子级指定的轨道优先。已核对双轨的 6 音和 7 音示例。展开后分组丢失。省略选项可保留嵌套自动化。

<a id="lane-pan"></a>
#### Nested pan automation

[Run the two examples](check_lane_pan.py) with `python examples/sdk/conversion-host/check_lane_pan.py`.
Use this when a repeated phrase needs its local pan changes in a reader that only plays automation on the main timeline.
Check `nestedPanModes` and `options` on the import route. Both arrangement targets support this request.

```json
{"v":1,"op":"preview","source":"dawproject@1.0","target":"arrangement@1","options":{"resolveClipTiming":true,"resolveLaneAutomation":true,"resolveNotes":true}}
```

The demo flags are `--resolve-clip-timing --resolve-lane-automation --resolve-notes`. The note flag is optional.
No options preserves the editable curves. Approve `MATERIALIZED_PAN` only after reviewing the flattened timeline.
The original grouping and disabled windows cannot be recovered from it.
The report under `clipTiming` counts `panTargets`, `panWindows`, `panPoints` and `disabledPanWindows`.
Pan refers to the target parameter ID, even if another lane carries the clip. Each normalized curve starts at local beat zero.
One target supports a single interpolation mode. At a loop boundary the next pass starts immediately.
At a gap the channel's static value applies. A linear curve must meet its neighbor continuously and return to that base at the end.
Generated points share the clip expansion budget.

| Windows x64, two tracks | First trimmed pass | Repeat | Gap and final placement |
|---|---|---|---|
| Hold, 8 points | Beat 2 at 0.75 | Beat 3 at 0.25, beat 4 at 0.75 | Base 0.5 at beat 5, restart at 6, reset at 8 |
| Linear, 11 points | Beat 2 interpolated to 0.5 | Beats 3–5 from 0.5 through 0.75 and 0.25 to 0.5 | Base through beat 6, return to 0.5 at beat 8 |

Overlaps with differing values or slopes and existing outer automation for the target return `AUTOMATION_CONFLICT`.
Other unsupported cases include unknown targets (`AUTOMATION_TARGET`), no matching track base (`AUTOMATION_BASE`), mixed modes or a missing initial point (`AUTOMATION_SHAPE`), discontinuous linear joins (`AUTOMATION_JUMP`) and time collisions after serialization (`AUTOMATION_GRID`).
Retain the source on any failure. This checks stored curves, not audible playback.

日本語 · 反復するフレーズのパンを曲全体の位置に展開します。ステップ8点、直線11点を確認しました。空白では元のパンに戻ります。既存の変化と競合する場合や直線がつながらない場合は停止します。編集用には原本を保持してください。

Español · El panorama de la frase repetida se lleva a la línea de tiempo. Se verificaron 8 puntos escalonados y 11 lineales. Los huecos recuperan el valor del canal. Los conflictos y saltos lineales detienen la operación. Conserve el original.

中文 · 将重复乐句的声像映射到全曲时间轴。已核对 8 个阶跃点和 11 个线性点。空白处恢复声道原值。遇到冲突或线性跳变时停止。请保留原件。

<a id="lane-volume"></a>
#### Preserve or print volume changes

[Run the independent sample check](check_lane_volume.py) with
`python examples/sdk/conversion-host/check_lane_volume.py`. Use this when a destination plays WAV clips but skips volume curves.

1. Without options the arrangement retains editable control points. The preview reports `VOLUME_AUTOMATION` and counts in `report.mixer.volumeCurves` and `volumePoints`. Keep this copy.
2. For nested curves use `resolveClipTiming` and `resolveLaneAutomation` as above. Match the parameter ID and unit. Check `nestedVolumeUnits` and `matchingAutomationOverlap`. The modes are hold or continuous linear, starting at beat zero. Identical overlapping functions merge only when their values and slopes agree throughout the intersection. Review `MATERIALIZED_VOLUME`, `MERGED_AUTOMATION` and the optional `clipTiming` counts `volumeWindows`, `volumePoints`, `volumeTargets`, `disabledVolumeWindows` and `mergedTargets`. Conflicts stop the transaction.
3. To print, query `printVolumeUnits` on the export route. Use the following options on the resolved JSON or ZIP. The clip index and SHA-256 refer to the resolved clip and its exact embedded WAV. Replace the placeholder. The C++ demo accepts `--render-volume-automation` alongside `--render-clip`.

```json
{"renderVolumeAutomation":true,"renderClips":[{"clip":0,"sourceSha256":"<WAV SHA-256>"}]}
```

Only regular audio tracks without incoming channels qualify. Select every audio clip on every automated volume track, including muted clips. Omission returns `VOLUME_COVERAGE`. A missing curve returns `NO_VOLUME_CURVE`. Each curve uses one mode. For `linear` units the factor is 0–16. For `decibel` units the range is −100 to +24 dB. Interpolation uses the authored units before converting dB to gain. Normalized volume has no fixed mapping to gain and returns `VOLUME_UNIT` on print. Out-of-range values return `VOLUME_RANGE`. Master or hybrid tracks return `VOLUME_TRACK`. Multiple curves for a parameter return `AUTOMATION_CONFLICT`.

The curve gives absolute gain. The renderer combines it with clip gain and fades at each output sample, removes the printed curve and sets the track level to unity. Check `PRINTED_VOLUME`, each `renderedClips[].printedVolume` and `clippedSamples` before accepting. Keep the original for edits. The print contains no bus processing or pan mix.

| 24 kHz mono fixture | First 3000 frames | Next 4000 frames |
|---|---|---|
| Tempo | 120 BPM | 90 BPM |
| Hold | Unity | 0.25 or −12 dB |
| Linear interpolation | Unity to 0.25 or −12 dB | Return to unity |

Windows x64 · All four combinations matched the independent PCM24 formula exactly. The beat-4 boundary is frame 3000. Each JSON and ZIP route also survived a native resave and reimport. This checks samples, not the sound of an entire mix.

日本語 · 音量の制御点を読まないソフトに渡すときは、編集用の原本を残して音量をWAVに反映します。同じ区間で値と傾きが一致する制御だけを統合します。対象トラックの全音声クリップを指定してください。反映後は音量を等倍に戻して二重適用を防ぎます。4例で計28,000サンプルを照合しました。

Español · Conserve la copia editable. Para lectores que omiten curvas de volumen, seleccione todos los clips de audio de las pistas automatizadas y aplique el volumen al WAV. Solo se unen tramos con igual valor y pendiente. Se restablece la ganancia unitaria. Coincidieron 28 000 muestras en cuatro casos.

中文 · 请保留可编辑原件。若目标软件忽略音量曲线，请选择相关轨道的全部音频片段，将音量写入 WAV。仅在重叠区间的值和斜率均相同的情况下合并。写入后恢复单位增益，避免重复应用。四个示例共 28000 个采样一致。

For shared recordings, check `nestedAudioSeconds`, `nestedAudioLoops`, `secondsFades` and `containerFades` on the route. Keep the editable input and request the preview above for playback. A seconds fade also requires `resolveClipTiming` before rendering. The report counts explicitly marked clips under `clipTiming.secondsFades` when present. Use the new indices after expansion. The same timing diagram applies to every pass.

- `shared_seconds()` places a half-second clip at 120 and 90 BPM. Its lengths are 1 and 0.75 beats. Each 125 ms fade becomes 0.25 and 0.1875 beats respectively.
- `faded_audio()` starts inside a raw loop. At 24 kHz the four source windows start at frames 12000, 6000, 6000 and 6000. Their lengths are 6000, 12000, 12000 and 6000 frames. Only touching edges inherit fades. The longer of coincident parent and child fades wins, capped at the visible span. Internal joins have no inherited fade.
- Windows x64, both arrangement routes, step tempo. These checks compare placement and envelopes. They do not establish full mix equivalence.

日本語 · 同じ0.5秒の音声を120・90 BPMに配置すると1拍・0.75拍です。125ミリ秒のフェードは0.25拍・0.1875拍になります。端が一致するときだけ長い方のフェードを区間内で適用します。秒単位の入れ子は音声専用です。

Español · A 120 y 90 BPM, medio segundo ocupa 1 y 0,75 pulsos. Los fundidos de 125 ms ocupan 0,25 y 0,1875 pulsos. Solo se hereda el mayor fundido en los extremos coincidentes, limitado al segmento. Las listas anidadas en segundos solo admiten audio.

中文 · 在 120 和 90 BPM 下，同一段半秒的音频分别占 1 和 0.75 拍，125 毫秒的淡入淡出分别占 0.25 和 0.1875 拍。仅在边界重合时取较长的淡入淡出，范围不超过片段长度。秒制嵌套列表仅支持音频。

日本語 · 入れ子・空クリップ・反復を編集用に残すにはオプションを省略します。展開時は最大8階層です。原本を保持し、警告と展開後の番号を確認してください。音符3件と24 kHzの音声2区間を照合します。

Español · Sin opciones se conservan los clips anidados, vacíos y repetidos. Hasta ocho niveles. Conserve el original y revise las advertencias e índices tras expandir. Se verifican tres notas y dos segmentos a 24 kHz.

中文 · 省略选项可保留嵌套、空片段与循环。最多八层。保留原件并核对展开后的警告和编号。示例验证三个音符与两段 24 kHz 音频。

<a id="clip-timing"></a>
### DAWproject 1.0 · Warps, references and playStop

[Implementation](../../../sdk/python/src/ostf_sdk/_daw_timing.py) · [Comparison](check_daw_timing.py) · [Tests](../../../sdk/python/tests/test_conversion_worker.py)

- 日本語　編集を続ける場合はオプションを省略し、ワープ点・共有参照・再生終了位置を残します。再生用の区間が必要なら `resolveClipTiming` を指定します。音声は同じ素材を参照したまま、クリップごとに使う区間を計算します。音符はループ途中から始まる音の残りも取り出せます。編集情報を音声化すると元のワープ点は復元できないため原本を残してください。
- English · Omit options for editable timing. Request `resolveClipTiming` for playback bounds. Shared clips keep one asset and receive separate source intervals. Note expansion includes partial gates. Retain the original before printing the mapping to PCM.
- Español · Sin opciones se conservan los puntos, las referencias y el fin de reproducción. Con `resolveClipTiming` se calculan los intervalos por clip sin duplicar el audio. La expansión incluye las notas que ya sonaban al empezar el bucle. Guarde el original antes de generar PCM.
- 简体中文 · 不传选项可保留变速点、共享引用及播放终点。指定 `resolveClipTiming` 后，各片段单独计算播放区间，仍共用音频素材。音符循环可保留起点前已发音的剩余部分。写入 PCM 前请保留原件。

```json
{"v":1,"op":"preview","source":"dawproject@1.0","target":"arrangement@1","options":{"resolveClipTiming":true,"normalizeAudio":true,"resolveNotes":true}}
```

```sh
python check_daw_timing.py --write timing --client ./client.exe
python -m ostf_sdk.conversion_demo ./client.exe timing/source.dawproject dawproject@1.0 arrangement@1 --resolve-clip-timing --normalize-audio --resolve-notes --accept-loss
python check_daw_timing.py --write stretched --native --client ./client.exe
python check_daw_timing.py --write comparison --saved independently-printed.dawproject
```

Use new directories. Add `--native` for a stretch comparison with the [optional processor](#clip-warp). The external reader must open source.dawproject and print its two clips. The last command compares decoded stereo WAV samples, beat positions and frame counts. It fails above two PCM24 units. It takes a trusted test file only.

- Probe `embeddedWarps`, `audioReferences`, `playStop` and the input route option `resolveClipTiming` on both editable profiles. With no options the round trip preserves supported XML fields and WAV bytes. ZIP layout and XML formatting can change.
- Request timing resolution before editing shared sources. This expands references to Audio or Warps, removes copied IDs and keeps the File path shared. The source timeline stays addressable. `playStop` minus `playStart` sets the playable duration capped by the clip duration when both exist. For second-based placement specify content units. Beat/second conversion follows held tempo changes. Inspect `report.clipTiming` counts, `CLIP_TIMING_RESOLVED` and `report.notPreserved` before accepting. Repeated content with playStop is unsupported.
- Use `normalizeAudio` with timing resolution for `report.audioWindows`. A warped window identifies the trimmed source in frames. Its `warp` describes cycle length in beats, pitch preservation and normalized interior markers. Interpolate at both trim boundaries, then round source endpoints to frames. The source frame count can differ from the rendered length.
- A Warps timeline must contain one Audio followed by at least two strictly increasing Warp points, with beats on the timeline and seconds in source content. The map must span the visible clip. Use repitch (default) or stretch. Unknown algorithms and extrapolation are unsupported. At most 128 interior markers per visible range, 32768 visited warp points, 4 MiB expanded reference XML and 256 reported windows per operation. The response header ceiling also applies.
- On export of a resolved project, select the clip index and WAV digest through [renderClips](#clip-render). The SDK derives the trim and mapping. A second warp or sourceFrames override returns `WARP_CONFLICT`. Without a native processor the stretch map can still be preserved, but printing it returns `STRETCH_REQUIRED`. Invalid order, uncovered intervals and invalid source bounds return `WARP_ORDER`, `WARP_COVERAGE` or `WARP_RANGE`.
- For note clips, `resolveNotes` plays an intro once, wraps offsets past loop end and clips each gate at both ends of every pass. The first pass can begin partway through a note. Shared note content is materialized within the existing expansion limit.

| Windows x64 · stereo 24 kHz | Source frames [start, end) | Rendered frames | Max PCM24 delta, repitch / stretch |
|---|---:|---:|---:|
| Beat 1 · 2 beats at 120 BPM | [2000, 18000) | 24000 | 1 / 1 |
| Beat 4 · 3 beats at 90 BPM | [0, 24000) | 48000 | 0 / 1 |

The independent native file test and the SDK each printed the source. Both source and output passed Project.xsd and MetaData.xsd in both modes. For the note fixture with loop [1,3), the stored offsets 0, 1.5 and 3.5 produced matching onsets and lengths in all three cases. These results exclude the live application and macOS.

Studio test output comparison on disk, separate from the independent SDK fixtures. The 5.1.0 score member at 960 PPQ yielded 194 lead and 10 backing notes. Track names, integer onset, duration, pitch, lyrics, clock maps and VSQX velocity matched in all applicable files. No byte identity claim across encoders. Two DAWproject archives with 2 and 2049 notes preserved the model and one 192044-byte WAV exactly. Both regenerated archives passed Project.xsd and MetaData.xsd. The live application, session mix mapping, unsaved edits, macOS arm64, editor playback and product integration remain unverified. Keep existing handling where limits apply and until live integration is verified.

<a id="midi"></a><a id="midi.ja"></a><a id="midi.es"></a><a id="midi.zh"></a>
### MIDI events / MIDIイベント / Eventos MIDI / MIDI 事件

- 日本語　`smf@0` または `smf@1` と `midi-events@1` を双方向に変換します。歌詞のない演奏、テンポ、拍子、チャンネルとコントローラーも扱います。時刻は絶対tickです。ホストで発音開始と終了を対応付けてください。SysExは未解釈のまま保持し、機器には送信しません。
- English　Exchange SMF 0 or 1 with ordered absolute-tick events. Hosts pair note starts and ends. SysEx is opaque and never sent.
- Español　Intercambia SMF 0 o 1 con eventos ordenados en pulsos absolutos. El anfitrión asocia inicios y finales. SysEx se conserva sin transmitirlo.
- 简体中文　SMF 0 或 1 与按绝对 tick 排序的事件互转。宿主负责配对音符起止。保留 SysEx 原始内容，不发送到设备。

[Example](midi.json) · [Implementation](../../../sdk/python/src/ostf_sdk/_midi_events.py)

```json
{"v":1,"op":"preview","source":"smf@1","target":"midi-events@1"}
```

Reverse the pair for writing, keeping the same format. No options. Payload fields are integer `version=1`, `format=0|1`, `ppq=1..32767` and `tracks`, an array of ordered event arrays. Each event carries integer `tick`, integer `status` and lowercase hex `data` excluding delta, status and length. Only status 255 also requires integer `meta`. Preserve equal-tick ordering, final end-of-track and raw text bytes. One track for format 0, 1–256 for format 1, 65536 events total, 4 MiB frames including JSON. Running status expands. SMPTE and format 2 are unsupported. No semantic note pairing, playback, MIDI port or direct Core conversion. The existing [vocal MIDI example](../singing/import-smf.md) handles a different subset. Its 452-byte running-status sample re-encoded as 476 bytes and reimported to identical score bytes.

<a id="notation-project"></a>

<a id="adopted-part"></a>

<a id="paired-tab"></a>
### TAB · MusicXML / MXL / PDF

- English · Add the following object to the adopted part before preview. Supply one or two treble voices and every written string and fret. The first string appears at the top. Import accepts reindented SDK pairs and reports serialization changes. Retain the tuning report. Playback is unverified.
- 日本語　プレビュー前に採用譜面に次の設定を加えます。ト音記号の1～2声で各音符に弦とフレットを指定します。最上段が第1弦です。SDKの併記譜は字下げや改行が変わっていても全要素を照合し、再出力で書式が変わる場合は警告します。調弦とカポはレポートにだけ残るのでホストで保持します。再生は未検証です。
- Español · Añada estos valores a la parte adoptada antes de la vista previa. Una o dos voces en clave de sol, con cuerda y traste en cada nota. La primera cuerda queda arriba. Se admite la sangría modificada y se avisa del cambio de formato. Conserve el informe con la afinación y la cejilla. Reproducción sin verificar.
- 中文 · 预览前将以下设置加入已采用声部。高音谱号一至两个声部，每个音符指定弦号和品位。第一弦在最上方。可核对缩进或换行改变的双谱表，并提示重新导出的格式变化。请保留报告中的调弦和变调夹信息。未验证播放。

```python
options["adoptedPart"]["tablature"] = dict(openStrings=[64, 59, 55, 50, 45, 40], capoFret=2)
```

Protocol 1 · `--adopted-part` takes the entire selection as JSON. Use 4–12 integer open MIDI keys (12–119, before capo) in string-number order, capo 0–12. No pitch sorting. Fret 0–36 is relative to capo. Written MIDI key must equal open key + capo + fret. Remove the optional object for the previous single-staff output. Repeat preview after any change.

Invalid settings return TAB_SETTINGS, TAB_CAPO or TAB_TUNING. Unsupported positions or pitch conflicts return TAB_POSITION or TAB_PITCH at the selected event. TAB_STAFF, TAB_NOTE and TAB_MEASURE reject unsupported layouts. Existing target limits still apply. MusicXML 4.0 uses alternate staff 2 with reversed tuning lines, voice 2 for one voice or voices 3 and 4 for two voices, with a full bar rewind before each additional voice. ALTERNATE_STAFF identifies the paired output. Import reconstructs both staves from the primary staff. After a byte mismatch it compares the complete ordered XML tree, including attributes and exact parsed leaf text. After the checked defaults below, only whitespace between elements and XML serialization choices such as attribute order, UTF-8 BOM, empty tag spelling and line endings may differ. Comments, processing instructions, extra elements or changed alternate notes are outside this comparison. TAB_MISMATCH refuses conflicting data. A conflict never authorizes dropping the other staff. The original single staff passes the usual projection check. `report.alternateStaffChecked` compares serialized durations, pitches and positions. Check the target reader for doubled playback. PDF uses the same positions without duplicating lyrics.

<a id="pitched-instrument"></a>
#### MusicXML / MXL · pitched instrument · 有音高楽器 · instrumento melódico · 有音高乐器

- English · One pitched part may share one named instrument and MIDI channel across both voices. PDF retains the printed part name only.
- 日本語　音高のある1パートで各声部に同じ楽器とMIDIチャンネルを指定できます。PDFにはパート名を印刷し、演奏用の楽器指定は含めません。
- Español · Las voces de una parte melódica pueden compartir instrumento y canal MIDI. El PDF imprime el nombre de la parte y omite el enrutamiento.
- 中文　一个有音高声部中的两条声线可共用乐器和 MIDI 通道。PDF 只印分谱名称，不保存路由。

<a id="mixed-percussion"></a>
#### Mixed percussion · 打楽器を含む楽譜 · Percusión en conjunto · 含打击乐的总谱

- English · Use a separate one-voice part for each drum kit. Channel 10 and the note mapping control playback. Staff position and x heads are independent.
- 日本語　打楽器セットごとに1声のパートを用意します。再生には第10チャンネルとMIDIノート番号を使い、五線上の位置と×符頭を別に保持します。
- Español · Use una parte de una voz por batería. El canal 10 y la nota MIDI controlan el sonido. La posición y la cabeza en aspa se conservan por separado.
- 中文　每套鼓使用单独的单声部分谱。播放使用第 10 通道及 MIDI 音符编号，谱面位置和叉形符头单独保留。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_mixed_percussion Worker.test_separate_percussion_slots`.
[Sample generator](check_notation_drums.py) · `mixed(drums_first=False, assigned=True)`.
The first part uses channel 3 and the second uses channel 10.
MusicXML keys 37 and 43 become local MIDI notes 36 and 42.
In a combined score, `p2:drum36` belongs only to part 2. The same key in
part 3 uses `p3:drum36`. Instrument IDs must be unique across the XML.
Check `report.percussionInstruments` for the total. A cross-part slot link
blocks export. Select a part by its saved track IDs for XML or MXL.
<a id="percussion-print"></a>
#### Percussion PDF · 打楽器譜の印刷 · PDF de percusión · 打击乐谱 PDF

- English · Select the written kit part for one five-line staff with a percussion clef. Playback mappings stay in the original score.
- 日本語　採用した打楽器パートを選ぶと、打楽器記号の五線譜を出力します。音色と再生用の割り当ては元のスコアに残ります。
- Español · Seleccione la parte de batería para imprimir un pentagrama con clave de percusión. El mapa de reproducción se conserva en el original.
- 中文　选择已采用的打击乐分谱，输出带打击乐谱号的五线谱。播放映射保留在原始文件中。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_adopted_kit_pdf`.
The [print_example fixture](check_notation_drums.py) uses 8 bars, 12 ordinary heads,
20 crosses and 8 simultaneous pairs. The written F4 is in the bottom space and
G5 above the top line. The existing staff positions apply independently of playback.
Use `adoptedPart` and target `score-pdf@1` for simultaneous hits. Review
`report.percussionInstruments`, `report.crossHeads`, `report.chordCount` (when present)
and `PRINT_NO_ROUTING` before accepting. One mapped percussion voice, 3/4 or 4/4,
whole through sixteenth, A3–C6 display coordinates. Long cross heads use an open outline.

<a id="kit-sixteenths"></a>
- English · The kit can show sixteenth notes and rests. Adjacent undotted heads alternate sides of a shared stem.
- 日本語　打楽器譜では16分音符・16分休符に対応します。隣り合う付点なしの符頭は、共通の符幹の左右に交互に配置します。
- Español · La batería admite semicorcheas y sus silencios. Las cabezas contiguas sin puntillo alternan a ambos lados de la plica.
- 中文　打击乐谱支持十六分音符和休止符。相邻的无附点符头交替置于共用符干两侧。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_fast_kit_pdf`.
Use `fast_example()` in [the kit fixture](check_notation_drums.py).
Read `report.sixteenthEvents` (including rests and individual heads),
`report.displacedHeads` and `report.beamGroups` when present.
The eight bars contain 144 sixteenth events, 16 displaced heads and 16 double-beam groups.
<a id="kit-mixed-beams"></a>
- English · Mixed eighths and sixteenths share a primary beam. Simultaneous hits share one stem. A short secondary beam follows the written hook direction.
- 日本語　8分音符と16分音符が混在する連桁に対応します。同時打ちは1本の符幹にまとめ、短い連桁の向きは譜面の指定に従います。
- Español · Las corcheas y semicorcheas comparten la barra principal. Los golpes simultáneos comparten plica. La barra parcial sigue la dirección escrita.
- 中文　八分音符和十六分音符共用第一道符杠，同时击打的音符共用一根符干。短符杠沿用原谱方向。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_beamed_kit_chords`.
The [beam_example fixture](check_notation_drums.py) uses the same part selection
as the previous example. Check `report.beamGroups` (32), `report.beamedChords`
(32) and `report.beamHooks` (8 backward hooks). In the first beat of each bar
a dotted eighth chord leads to a sixteenth. Only the first head carries
beam marks in MusicXML. Ordinary single hits keep their previous positions.
Coincident heads and adjacent whole or dotted heads are unsupported.
Keep the original when the preview fails.

<a id="kit-offbeat"></a>
- English · A sixteenth, an eighth and a sixteenth fit in one beat. The middle kit hit keeps one head and one playback attack.
- 日本語　1拍に16分・8分・16分音符を並べたとき、中央の打楽器の8分音符を分割せず、1打のまま保持します。
- Español · En un pulso con semicorchea, corchea y semicorchea, la corchea de percusión conserva una sola cabeza y un solo ataque.
- 中文　同一拍内的十六分、八分、十六分音符组合中，打击乐的八分音符保留一个符头和一次击打。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_offbeat_kit_hits`.
The [beam_example(offbeat=True) fixture](check_notation_drums.py) has 136 kit hits
over eight bars. At 480 PPQ the first beat has two simultaneous hits at tick 0,
one at tick 120 lasting 240 ticks and one at tick 360 lasting 120 ticks.
Both hook directions are retained (8 each). No beams are added if absent.
On earlier builds the middle hit could split during rhythm review and cause
rejection. Reopen the original XML or MXL to use this support. No migration or
change to pitched tie rules is needed. This applies to exact undotted hits
within a measure. Tied kit notes and tuplets remain outside this example. The single-hit staff positions are unchanged.

No kit lyrics, ties, TAB or playback data in this print profile.

<a id="assigned-parts"></a>
- English · Each of 1–8 pitched parts may have its own channel or omit the assignment. Both voices in a part share it.
- 日本語　音高のある1～8パートに個別の楽器とチャンネルを割り当てられます。未指定のパートも保持します。同じパートの2声は共通の設定です。
- Español · Cada una de las 1–8 partes melódicas puede tener su propio canal o quedar sin asignar. Ambas voces de la parte comparten el canal.
- 中文　1–8 个有音高分谱可分别指定乐器和通道，也可留空。同一分谱的两条声线共用设置。

For multiple parts read `report.pitchedInstruments` with one-based `part`,
`id`, `name` and `channel` for each assigned part only. Match IDs, even
when names coincide. Pass the saved score digest and exact track IDs to
`adoptedPart` to export just that part. Single-part output keeps the existing
`pitchedInstrument` field. The legacy OSTFP 1.2 route allows eight tracks total.
The example `assigned_parts(raw, (None, 16))` leaves part 1 unassigned and
routes both voices of part 2 to channel 16. Test with
`python sdk/python/tests/test_conversion_worker.py Worker.test_assigned_parts`.

Worker v1 maps one score-instrument and its matching midi-instrument to
`notation.instruments`, `parts[0].instrumentIds` in notation and each track's
`midi = {"mode":"singleChannel","channel":16}`. Read `report.pitchedInstrument`
(id, name, channel) on import and export. An explicit pitched channel 10
does not imply percussion. PDF reports PRINT_NO_ROUTING. Keep the source
and use the existing editor for multiple instruments per part, program changes or
independent routing within a part (PITCHED_INSTRUMENT, ROUTING). MIDI_CHANNEL rejects
numbers outside 1–16. This scope applies to the worker, including OSTFP
1.2 and 2.0. The standalone CLI is unchanged.

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_pitched_instrument
```

The shared `pitched(xml, channel)` fixture in [check_adopted_tab_voices.py](check_adopted_tab_voices.py)
checks channels 1, 10 and 16. The existing TAB illustration still applies
because routing leaves the printed pitches and strings unchanged.

<a id="duration-only"></a>
#### MusicXML / MXL · duration · 音価 · duración · 时值

- English · With explicit voices the worker can recover missing graphic note and rest values from exact durations. A missing capo on the alternate staff means zero. Check the warnings before saving.
- 日本語　声部が明記され、音価の種類がない音符・休符は、長さから正確に表せる場合だけ補います。TABのカポ欄がない場合は0として照合します。保存前に警告を確認してください。
- Español · Con voces explícitas se completan figuras y silencios solo si la duración es exacta. Sin cejilla indicada se comprueba el valor cero. Revise los avisos antes de guardar.
- 中文 · 已指定声部但缺少音符或休止符类型时，仅按可精确表示的时长补全。指板谱省略变调夹时按零核对。保存前请查看提示。

[Example](check_adopted_tab_voices.py) · [Worker.test_duration_only_tab](../../../sdk/python/tests/test_conversion_worker.py) · Windows x64 · C++20 · 960 divisions per quarter

```python
import runpy
from ostf_sdk import conversion_worker as worker
sample = runpy.run_path("examples/sdk/conversion-host/check_adopted_tab_voices.py")
score = sample["fixture"](moving=True, phrasing=True, tied_chords=True, multiple_words=True, fingering=True)
selection = sample["choice"](score)
selection["tablature"] = dict(openStrings=[66, 61, 57, 52, 47, 42], capoFret=0)
xml = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=selection)), score)[1]
short = sample["duration_only"](xml, 2)
meta, candidate = worker.prepare(dict(source="musicxml@4.0", target=worker.CORE), short)
assert meta["report"]["inferredTypeCount"] == 188
```

| Warning | Report field | Example |
|---|---|---|
| INFERRED_NOTE_TYPES | inferredTypeCount, firstInferredType | 188 written values across both staves |
| PAIRED_NOTATION_DEFAULTS | pairedDefaultStems, defaultVerseCount | 148 stem directions, 11 verse numbers |
| IMPLICIT_ZERO_CAPO | implicitZeroCapo | true |
| TAB_DIVISIONS_NORMALIZED | pairedSourceDivisions | 960 → 480 |

Only values on the checked 480 PPQ grid with an exact plain, dotted or double-dotted spelling from whole through 16th are candidates. Existing notation replay limits still apply. NOTE_VALUE rejects ambiguous values, explicit dots without a type, and missing types in tuplets. Paired rescaling requires one fixed divisions value and no offset elements. TAB_DIVISIONS rejects fractional rewinds and unsupported grids. Explicit conflicting markings remain subject to comparison. Keep the unchanged original separately.

If `report.xmlFormattingChanged` is true, `XML_FORMATTING_CHANGED` warns that re-export will use the SDK serialization. `report.reconstructedXmlSha256` identifies the reconstructed uncompressed XML. Retain original bytes separately. Use the same explicit `projectId` when comparing OSTFP results because default IDs derive from input bytes. [Worker.test_reserialized_tab](../../../sdk/python/tests/test_conversion_worker.py) compares both inputs on six routes with the [reserialized example](check_adopted_tab_voices.py). These are controlled variations, without third-party editor testing.

For XML/MXL → Core 6 or OSTFP 1.2/2.0, TAB_SETTINGS_IN_REPORT means that the returned score contains one or two written voices with positions. Save `report.tablature` with its revision and original bytes. Tuning and capo are absent from the score itself. On re-export use a fresh binding and set `options["adoptedPart"]["tablature"] = report["tablature"]`. See [six round trips](../../../sdk/python/tests/test_conversion_worker.py) in `Worker.test_paired_tab_readback`. Arbitrary third-party TAB layouts are outside this profile.

[check_adopted_tab_voices.py](check_adopted_tab_voices.py) · MusicXML 4.0 / MXL · 480 PPQ

- English · Include both track IDs. While the lower voice holds A3 on string 4, the upper voice can use strings 1–3. Reusing string 4 before release returns TAB_STRING_BUSY. Each voice supports single-note ties and a short plain first verse. The two lyric lines sit 13 pt apart. [PDF](../score-pdf/README.md#two-voices)
- 日本語　両方のトラックIDを指定します。下声が第4弦のA3を伸ばす間、上声は第1～3弦を使えます。第4弦を途中で使うと TAB_STRING_BUSY で停止します。各声部の単音にタイと1番の短い歌詞を付けられます。歌詞は上下13ポイント間隔の2行です。 [PDF](../score-pdf/README.md#two-voices)
- Español · Incluya ambos identificadores de pista. Mientras la voz grave sostiene A3 en la cuarta cuerda, la superior usa las cuerdas 1–3. Si se solapan en la cuarta, se devuelve TAB_STRING_BUSY. Cada voz admite ligaduras en notas individuales y una primera estrofa breve. Las líneas se separan 13 puntos. [PDF](../score-pdf/README.md#two-voices)
- 中文 · 指定两个轨道 ID。低声部在第 4 弦持续 A3 时，高声部可用第 1 至 3 弦。提前复用第 4 弦返回 TAB_STRING_BUSY。各声部的单音支持延音线和简短的第一段歌词。两行歌词相距 13 点。 [PDF](../score-pdf/README.md#two-voices)

[check_adopted_tab_chords.py](check_adopted_tab_chords.py) · C4 E4 G4 · capo 2 · 4/4 · 480 PPQ

| Pitch / 音高 / Altura / 音高 | C4 | E4 | G4 |
|---|---:|---:|---:|
| String / 弦 / Cuerda / 弦 | 3 | 2 | 1 |
| Fret / フレット / Traste / 品 | 3 | 3 | 1 |

- English · The three notes advance time once. One quarter chord plus three quarters gives a 1920-tick backup. A repeated string fails with TAB_STRING_BUSY.
- 日本語　和音は1回だけ時間を進めます。四分音符の和音と続く四分音符3つで、TAB譜の開始前に1920ティック戻します。同じ弦の重複は TAB_STRING_BUSY で停止します。
- Español · El acorde cuenta una vez. Una negra en acorde y tres negras más requieren retroceder 1920 tics. Repetir una cuerda produce TAB_STRING_BUSY.
- 中文 · 和弦只推进一次时间。一个四分和弦加三个四分音符，第二谱表前回退 1920 刻度。重复使用同一弦时返回 TAB_STRING_BUSY。

`Worker.test_paired_chord_readback` checks six exact round trips on Windows x64. [PDF limits](../score-pdf/README.md#paired-chords).

Run [check_adopted_tab.py](check_adopted_tab.py) with the installed SDK and PDF extra. The second part starts on string 1, fret 0 at F♯4.

<a id="notation-source"></a>

### notationParts · C++20 → sourceSha256 + scoreSha256

```sh
python -m ostf_sdk.conversion_demo ./client.exe ../score-pdf/meadow.ostf ostf@6.0.0 notationParts --track melody
python check_notation_client.py ./client.exe
```

Rebuild the bundled client before using the read-only query. Omit `--track` to list all parts. The second command requires the PDF and WAV backends and tests a Unicode file name with MSVC. Use the JSON response from `exchange::call` in native applications. The example writes the query response to stderr.

When `capabilities.notationParts.sourceSha256` is true, copy both hashes into `options.adoptedPart`. The optional `sourceSha256` binds the exact file, including ZIP metadata. The required `scoreSha256` binds the original score. A malformed outer digest gives `invalid/SOURCE_DIGEST`. On `stale/PART_SOURCE_CHANGED`, rediscover and ask the editor to confirm the current selection. Older hosts can omit the outer digest and compare files locally.

日本語 · 照会時のファイル全体とスコアのハッシュを両方渡します。ZIPだけが変わっても照会をやり直し、採用譜面を再確認します。旧版ではホストがファイル全体を照合します。

Español · Envíe los dos resúmenes de la consulta. Si cambia incluso solo el ZIP, repita la consulta y confirme la parte elegida. En versiones anteriores el anfitrión compara el archivo completo.

简体中文 · 传入查询返回的文件和乐谱摘要。即使只有 ZIP 发生变化，也应重新查询并确认所选分谱。旧版由宿主核对整个文件。

<a id="notation-track"></a>

### trackId → adoptedPart · MusicXML / MXL / PDF

When `capabilities.notationParts.trackId` is true, either voice selects the entire written part. Compare the IDs and revision with the editor again before accepting. Older workers require the complete `trackIds` list.
日本語 · 上声と下声のどちらを選んでも採用譜面の両声を書き出します。確定前に編集画面のIDと改訂を再確認します。旧版には全トラックのIDを渡します。
Español · Cualquiera de las voces selecciona la parte entera. Compruebe los identificadores y la revisión antes de aceptar. En versiones anteriores envíe la lista completa.
简体中文 · 任选一个声部即可导出整份分谱。确认前请再次核对编辑器的标识和修订版。旧版需要完整的轨道列表。

```python
from check_adopted_part import inspect_parts, worker
from check_adopted_tab_voices import fixture

data = fixture()
track = "p2:lower"
catalog = inspect_parts(worker.CORE, data, track_id=track)
part, = catalog["parts"]
assert part == dict(partId="p2:part", trackIds=["p2:melody", "p2:lower"])
choice = dict(partId=part["partId"], revision="edit-8", trackId=track, sourceSha256=catalog["sourceSha256"],
              scoreSha256=catalog["scoreSha256"])
meta, xml = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0",
                                options=dict(adoptedPart=choice)), data)
assert meta["report"]["partTrackIds"] == part["trackIds"]
```

Use the written profile `melody` / `voice` and optional `lower` / `lower-voice` with the part prefix for multipart scores. Extra tracks in a single part or a mismatched track return `unsupported/PART_TRACKS`. Keep the host path available. Sending both selectors returns `invalid/ADOPTED_PART`. A change after preview returns `stale/PREVIEW_CHANGED`.

<a id="notation-parts"></a>

### notationParts · Core / OSTFP → partId + trackIds

Use a separate protocol 1 request. Check `capabilities.notationParts.sources`
and send the exact current score or project bytes, at most 4 MiB.
For example, use `{"v":1,"op":"notationParts","source":"ostfp@2.0.0"}`.
Check the response status before reading the list. Match the editor's
confirmed IDs, including **all** tracks of a multi-voice part.

```python
from check_adopted_part import fixture, inspect_parts, worker

score, expected = fixture()
catalog = inspect_parts(worker.CORE, score)
part, = [p for p in catalog["parts"] if p["partId"] == "p2:part"
         and p["trackIds"] == ["p2:melody"]]
choice = dict(part, scoreSha256=catalog["scoreSha256"], revision="edit-8")
for target in ("musicxml@4.0", "mxl@4.0", "score-pdf@1"):
    request = dict(source=worker.CORE, target=target, options=dict(adoptedPart=choice))
    _, output = worker.prepare(request, score)
    assert output == worker.prepare(dict(source=worker.CORE, target=target), expected)[1]
```

Use ReportLab 4.4.10 for this PDF example. The fixture's second part changes
the first written pitch and fingering. For real saves use preview and approval
on a fresh worker, checking the current revision, IDs and bytes again.
No rendering or selection occurs during discovery. The digest of an OSTFP
archive is distinct from the score digest. The existing notation examples
still apply because discovery uses the same written part splitter as export.

- EN · Match the editor's adopted part against the returned IDs. Stop on a mismatch. The nine test exports matched the standalone part byte for byte.
- 日本語 · 楽譜編集画面で採用されたパートと全トラックのIDを照会結果と照合します。一致しなければ保存を止めます。3入力から3形式への9件で、選択パート単独の出力とバイト単位で一致しました。
- Español · Compruebe la parte adoptada y todas sus pistas por ID. Detenga la exportación si difieren. Las nueve salidas coincidieron byte a byte con la parte aislada.
- 简体中文 · 按 ID 核对编辑器已采用的分谱及其全部轨道。不一致时停止保存。九项输出均与单独导出的分谱逐字节一致。

### adoptedPart · MusicXML / MXL / PDF

- 日本語　トラックの楽譜編集で採用した譜面を各形式の共通の出力元にします。ホストは未保存の採用済み編集を含むスコアを渡し、試聴中の候補や演奏データから作った代替譜を出力しません。確定時に採用状態を読み直してください。PDFが表現できない場合は出力を止めます。
- English · Send the written part adopted in the track editor, including unsaved accepted edits. Use the same source for each format. Exclude auditioned candidates and automatic performance reconstructions. Recheck the adoption at acceptance and stop on unsupported PDF notation.
- Español · Envíe la partitura adoptada en el editor de la pista, incluidos los cambios aceptados sin guardar. Use la misma fuente en cada formato. Excluya pruebas y reconstrucciones automáticas. Compruebe la selección al confirmar y detenga la salida si PDF no admite la notación.
- 中文 · 所有格式均使用轨道编辑器中已采用的谱面，包含已采用但未保存的修改。排除试听候选及自动重建的谱面。确认时重新检查采用状态。PDF 不支持该记谱时停止导出。

[check_adopted_part.py](check_adopted_part.py) · [API](../../../sdk/API_REFERENCE.md) · `--adopted-part` (JSON) · Windows x64 · ReportLab 4.4.10 for PDF.

```python
from hashlib import sha256
# score_bytes is the current Core score or the exact score member inside OSTFP.
options = dict(adoptedPart=dict(scoreSha256=sha256(score_bytes).hexdigest(),
                                revision="edit-8", partId="p2:part", trackIds=["p2:melody"]))
```

Use the actual written part and all bound tracks from the checked SDK profile. Replace the example IDs and revision with the editor's current values. Preview each target separately and resend the current bytes and options to accept. Review `EXCLUDED_PARTS`. The host owns adoption, file approval and rendering fallback decisions. PDF remains one treble voice. Pixel-identical editor layout is outside this profile.

```sh
python examples/sdk/conversion-host/check_adopted_part.py
```

### notation-project-v1

`python -m ostf_sdk.conversion_demo CLIENT edited.ostfp ostfp@1.2.0 musicxml@4.0 --lyric-source phrases --phrase-unit p1:unit:0:0 青 --phrase-unit p1:unit:0:1 空 --accept-loss`

- EN · In an edited copy of the choir example, the first displayed phrase is now 青空. Choose `phrases` and give one text per unit in the changed phrase. `units` retains the sung syllables instead. `readings` renders pronunciation as visible text, falling back to the sung text. Keep the original for the alternate text and phonetics.
- 日本語 · 合唱例の1番の表示歌詞を「青空」に変更した場合、`phrases` と歌唱単位ごとの「青」「空」を指定します。`units` を選ぶと元の歌唱用の文字を使います。`readings` は読みがあれば読みを、なければ歌唱用の文字を表示します。別の表記や発音情報を残すには原本を保管してください。
- ES · Si la primera frase visible del coro cambia a 青空, elija `phrases` y asigne 青 y 空 a sus unidades. `units` usa el texto cantado. `readings` muestra la pronunciación o, si falta, el texto cantado. Conserve el original para las demás representaciones.
- 中文 · 合唱示例的第一段显示歌词改成「青空」后，选择 `phrases` 并分别指定「青」「空」。`units` 使用原演唱文字。`readings` 将读音显示为歌词，无读音时使用演唱文字。请保留原文件中的其他写法和发音信息。

`python -m ostf_sdk.conversion_demo CLIENT edited.ostfp ostfp@1.2.0 musicxml@4.0 --sync-lyrics --sync-note-set --accept-loss`

- EN · Use `syncLyrics` to copy edited plain text from aligned singing units into written verses. Add `syncNoteSet` for inserted notes. Review changed and added lyrics and keep the original phrase grouping in the source project. Distinct pronunciation data blocks this projection.
- 日本語 · `syncLyrics` で音符に割り当てた歌詞の文字を楽譜に反映します。音符も追加したときは `syncNoteSet` を併用します。変更数と追加数を確認し、元のフレーズ区分が残る原本を保管してください。読み仮名や発音記号を別に持つ場合は書き出しを止めます。
- ES · Use `syncLyrics` para trasladar el texto editado de las unidades cantadas a las estrofas. Añada `syncNoteSet` para notas insertadas. Revise los recuentos y conserve el proyecto con sus frases originales. La pronunciación separada impide esta conversión.
- 中文 · 用 `syncLyrics` 将音符绑定的演唱文本更新到乐谱。插入音符时同时启用 `syncNoteSet`。请核对修改及新增数量，保留原工程中的分句。单独的读音或音标会阻止此次导出。

`python -m ostf_sdk.conversion_demo CLIENT edited.ostfp ostfp@1.2.0 musicxml@4.0 --sync-note-set --accept-loss`

- EN · With `syncNoteSet`, adding a note before a sung chord keeps the lyric on the original chord member. Review `insertedNotes` and `removedNotes`. The SDK refuses to guess where a deleted note's lyric should go. Keep the original project.
- 日本語 · `syncNoteSet` を指定すると、歌詞付きの和音の前に音符を追加しても、歌詞は元の和音の同じ音に残ります。`insertedNotes` と `removedNotes` で増減を確認してください。削除された音符を歌詞が参照している場合は変換を止めます。原本は保管してください。
- ES · Con `syncNoteSet`, insertar una nota antes de un acorde cantado conserva la letra en su nota original. Revise `insertedNotes` y `removedNotes`. Si la letra apunta a una nota eliminada, la conversión se detiene. Conserve el original.
- 中文 · 启用 `syncNoteSet` 后，在带歌词的和弦前插入音符时，歌词仍绑定在和弦中原来的音上。请核对 `insertedNotes` 和 `removedNotes`。若歌词仍指向已删除的音符，转换将停止。请保留原件。

`python -m ostf_sdk.conversion_demo CLIENT edited.ostfp ostfp@1.2.0 mxl@4.0 --sync-note-timing --accept-loss`

- EN · To use playback starts and durations, set `syncNoteTiming`. A 480-tick note moved from tick 0 to 240 with its end fixed becomes a 240-tick rest and a 240-tick note. Ties and rest grouping can change. Review `retimedNotes`. Add `--sync-note-pitches` for simultaneous pitch edits. Keep the original.
- 日本語 · `syncNoteTiming` を指定すると演奏側の開始位置と長さを反映します。例えば冒頭の四分音符の終わりを固定して開始を240 tick遅らせると、八分休符と八分音符になります。タイや休符の区切りが変わるため、原本を残し、変更音数 `retimedNotes` と結果を確認してください。音高も変更した場合は `--sync-note-pitches` を併用します。
- ES · Active `syncNoteTiming` para aplicar inicios y duraciones. Retrasar 240 ticks el inicio de una negra de 480 sin mover su final produce un silencio de corchea y una corchea. Revise las ligaduras, los silencios y `retimedNotes`. Añada `--sync-note-pitches` para cambios de altura. Conserve el original.
- 中文 · 设置 `syncNoteTiming` 可应用演奏起点和时长。将开头 480 tick 的四分音符起点推迟 240 tick，终点不变，会得到八分休止符和八分音符。请保留原件，核对连音线、休止符和 `retimedNotes`。同时修改音高时加上 `--sync-note-pitches`。

`python -m ostf_sdk.conversion_demo CLIENT edited.ostfp ostfp@1.2.0 musicxml@4.0 --sync-note-pitches --accept-loss`

- EN · To use edited playback pitches in the exported notation, opt in with `syncNotePitches`. A single change can update several tied events. Review both counts. Use only with the generated untransposed subset without key signatures or attribute changes.
- 日本語 · 演奏用の音高を楽譜に反映する場合は `syncNotePitches` を指定します。1音の変更でタイ付き音符をまとめて更新するため、音数と記譜イベント数を確認してください。調号・移調・途中の属性変更がないSDK生成分が対象です。
- ES · Active `syncNotePitches` para aplicar las alturas editadas a la partitura. Revise el número de notas y eventos ligados. Solo para partituras generadas sin armadura, transposición ni cambios de atributos.
- 中文 · 指定 `syncNotePitches` 可把演奏音高的修改反映在乐谱中。一个音可能对应多个连音线事件，请核对两项计数。仅支持生成时无调号、移调和属性变更的子集。

`python examples/sdk/conversion-host/check_notation_project.py`

`python -m ostf_sdk.conversion_demo CLIENT examples/sdk/musicxml-playback/choir-input.musicxml musicxml@4.0 ostfp@1.2.0 --project-id choir --accept-loss`

- EN · Use a score-only OSTFP 1.2 or 2.0 project to exchange a choir part, lyrics and written notation via MusicXML 4.0 or MXL. The 1.2 projection assigns channels by part and velocity 80. Changed channels or velocities block the return conversion. Compare against the SDK’s normalized export. Retain the original file.
- 日本語 · MusicXML 4.0またはMXLの合唱譜を、歌詞と記譜情報を含むスコアだけのOSTFP 1.2または2.0として渡せます。1.2ではパート順にチャンネルを割り当て、音の強さを80にします。変更された場合は再書出を止めます。往復結果はSDKの標準書出と照合します。原本も保管してください。
- ES · Intercambie coro, letra y notación entre MusicXML 4.0 o MXL y un OSTFP 1.2 o 2.0 con solo la partitura. En 1.2 se asignan canales por parte y velocidad 80. Cambiarlos impide la exportación de vuelta. Compare con la salida normalizada del SDK y conserve el original.
- 中文 · 可通过 MusicXML 4.0 或 MXL 与仅含乐谱的 OSTFP 1.2 或 2.0 交换合唱谱、歌词和记谱信息。1.2 按声部分配通道，力度设为 80。修改这些值后将停止回转。往返结果与 SDK 标准导出对比，请保留原文件。

### notation-v1

`python examples/sdk/conversion-host/check_notation_harmony.py` · [Chord reference](../musicxml-playback/roundtrip.md#guide) · [移調とコード](../musicxml-playback/roundtrip.md#guide.ja) · [Acordes y transposición](../musicxml-playback/roundtrip.md#guide.es) · [和弦与移调](../musicxml-playback/roundtrip.md#guide.zh)

`python -m ostf_sdk.conversion_demo CLIENT INPUT.musicxml musicxml@4.0 ostfp@2.0.0 --chord-reference concert`


`python examples/sdk/conversion-host/check_notation_transpose.py` · [Transposing parts](../musicxml-playback/roundtrip.md#guide) · [移調楽器](../musicxml-playback/roundtrip.md#guide.ja) · [Instrumentos transpositores](../musicxml-playback/roundtrip.md#guide.es) · [移调乐器](../musicxml-playback/roundtrip.md#guide.zh)

`python examples/sdk/conversion-host/check_notation_keys.py` · [Key changes](../musicxml-playback/roundtrip.md#guide) · [調号と転調](../musicxml-playback/roundtrip.md#guide.ja) · [Cambios de tonalidad](../musicxml-playback/roundtrip.md#guide.es) · [调号和转调](../musicxml-playback/roundtrip.md#guide.zh)

`python examples/sdk/conversion-host/check_notation_symbols.py` · [Chord symbols and sections](../musicxml-playback/roundtrip.md#guide) · [コードとセクション](../musicxml-playback/roundtrip.md#guide.ja) · [Acordes y secciones](../musicxml-playback/roundtrip.md#guide.es) · [和弦与段落](../musicxml-playback/roundtrip.md#guide.zh)

`python examples/sdk/conversion-host/check_notation_tempos.py` · [Tempo changes](../musicxml-playback/roundtrip.md#guide) · [テンポ変更](../musicxml-playback/roundtrip.md#guide.ja) · [Cambios de tempo](../musicxml-playback/roundtrip.md#guide.es) · [速度变化](../musicxml-playback/roundtrip.md#guide.zh)

`python examples/sdk/conversion-host/check_notation_clock.py` · [Opening beat and divisions](../musicxml-playback/roundtrip.md#guide) · [冒頭の速度と分解能](../musicxml-playback/roundtrip.md#guide.ja) · [Pulso y divisiones](../musicxml-playback/roundtrip.md#guide.es) · [起始速度和时值单位](../musicxml-playback/roundtrip.md#guide.zh)

<a id="host-tempo"></a>
#### Opening tempo supplied by a host

[Installed C++20 test](check_tempo.py) · Run `python examples/sdk/conversion-host/check_tempo.py ./client.exe`.

```json
{"v":1,"op":"preview","source":"musicxml@4.0","target":"ostf@6.0.0","options":{"fallbackBpm":120}}
```

The same option works for `mxl@4.0`. Check that the route advertises `fallbackBpm` first. The demo flag is `--fallback-bpm 120`. Without it, import still requires an opening tempo. This option does not apply to export or the standalone score CLI. The host chooses a quarter-note tempo for rehearsal when none is printed or encoded. Only use integer BPM from 1 through 1000. Other values return invalid/TEMPO at `/options/fallbackBpm`.

Only a document without direction, sound or metronome elements qualifies. Existing tempo wins and malformed directions remain errors. Preview shows `ASSUMED_OPENING_TEMPO` and `report.assumedOpeningBpm` only when applied. Re-export makes that tempo explicit. Retain the source because the original absence of a mark cannot be recovered from the converted score. sourceSha256 covers the original input bytes. For MXL, musicXmlSha256 covers the original inner XML. The existing notation figure still applies because the written durations do not change.

日本語 · 冒頭テンポのない合唱の楽譜を練習用に取り込む例です。ホストが120 BPMを指定したときだけ補完し、警告を確認してから確定します。元の96 BPMは維持します。書き戻すと補完したテンポが記載されます。

Español · Para ensayar una partitura sin tempo, el anfitrión puede indicar 120 BPM. Revise el aviso antes de aceptar. Se respetan los 96 BPM originales. La exportación escribe el tempo añadido.

中文 · 导入无速度标记的合唱乐谱时，主机可指定 120 BPM。确认前请检查警告。原有的 96 BPM 保持不变。导出时会写入补充的速度。

- 日本語　`ostf@6.0.0` と `musicxml@4.0` または `mxl@4.0` を往復できます。`score-pdf@1` はト音記号1声の印刷用書き出し専用です。PDF認識・編集データ保持は対象外です。
- English　Exchange MusicXML or MXL with Core. Print a single treble voice to PDF. No PDF recognition.
- Español　Intercambia MusicXML o MXL con Core. Exporta una voz en clave de sol a PDF. Sin reconocimiento PDF.
- 简体中文　MusicXML 或 MXL 与 Core 互转。PDF 只导出高音谱号单声部，不识别 PDF。

```sh
python -m ostf_sdk.conversion_demo ./client.exe choir-input.musicxml musicxml@4.0 ostf@6.0.0 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe score.ostf ostf@6.0.0 mxl@4.0 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe meadow.ostf ostf@6.0.0 score-pdf@1 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe midi.json midi-events@1 smf@1 --accept-loss
```

[Choir](../musicxml-playback/choir-input.musicxml) · [Print input](../score-pdf/meadow.ostf) · [Bindings](../../../sdk/python/src/ostf_sdk/_notation_worker.py)

Only XML and MXL import accept the optional host tempo above. Use the [existing MusicXML profile](../musicxml-playback/export.md) for 1–8 aligned parts with up to two voices each, XML or single-score MXL input up to 1 MiB. Accept regenerated IDs and clip layout. Check `projectionChecked`. The [PDF profile](../score-pdf/README.md) supports 1–64 bars of 3/4 or 4/4 and reports `structureChecked`. The target suffix denotes worker profile version. SDK extra pins ReportLab 4.4.9. Local worker ran with 4.4.10. Absent or other versions give `CODEC_REQUIRED`. Tested a one-page 16-bar PDF and two-voice XML/MXL on Windows x64. No live application, editor or macOS evidence.

<a id="score-midi"></a><a id="score-midi.ja"></a><a id="score-midi.es"></a><a id="score-midi.zh"></a>
### Score MIDI / スコアとMIDI / Partitura y MIDI / 乐谱与 MIDI

**日本語**　スコアから直接 SMF 0・1 を作成し、SMF から新しい Core 6.0.0 スコアを作成できます。読み込みでは元トラックとチャンネルの組ごとに分割します。同じ音高の重複は既定で拒否します。開始順に終了させる場合だけ `overlap=fifo` を指定してください。チャンネル10をドラムとして扱う場合も明示します。歌詞やメタデータはイベント経路で別途保持してください。

**English**　Write SMF 0/1 directly from scores or build a new Core 6.0.0 score per file. Pair notes within each track and channel. Overlaps of the same pitch require explicit first-in-first-out pairing. Preserve raw lyrics separately through the event route.

**Español**　Convierta la partitura a SMF 0/1 o cree una partitura Core 6.0.0. Se agrupa por pista y canal. Los solapamientos de la misma altura requieren selección FIFO. Conserve la letra mediante la ruta de eventos.

**简体中文**　将乐谱导出为 SMF 0/1，或从 MIDI 按轨道和通道配对音符，生成 Core 6.0.0。重叠同音需明确选择 FIFO。歌词请通过事件接口另存。

[Implementation](../../../sdk/python/src/ostf_sdk/_score_midi.py) · [Independent fixture](../singing/voices.ostf)

```json
{"v":1,"op":"preview","source":"ostf@6.0.0","target":"smf@1","trackIds":["lead"],"options":{"channels":{"lead":1},"missingVelocity":92}}
```

```json
{"v":1,"op":"preview","source":"smf@0","target":"ostf@6.0.0","options":{"overlap":"fifo","drumChannels":[10]}}
```

- Match `score-midi-v1` by direction. Export reads resolved 5.1.0, 5.2.0, 5.4.0 and 6.0.0 projections. Import writes 6.0.0. No general edition conversion. Limits include PPQ 1–32767, 64 score tracks, 65536 wire events, 4 MiB per frame. Export needs an explicit duration at most 268435455 ticks. Use the event route for exact text bytes, arbitrary meta events and SysEx.
- Channel precedence is event, explicit track map, track MIDI channel, then one-based track index or 10 for drums. Disabled material is omitted. Notes use order 0 for off and 2 for on. Controls default to 1. Supported controls include pressure, program, pitch bend, controller and mode. Step BPM rounds to integer microseconds per quarter. Absent initial import clock defaults to 120 BPM and 4/4 where needed.
- `overlap` defaults to `reject`. Explicit `fifo` emits `AMBIGUOUS_GATE` for overlaps. FIFO cannot recover arbitrary nested same-key gates. Check the preview before accepting. A missing end, orphan end or zero length is invalid. Default `drumChannels` is empty. Drum slots use custom MIDI mappings. Imported titles, IDs, routing, same-tick control order, clip layout, audio and expression may differ. Import checks generated Core with the SDK inspector. Export reopens and compares the wire events.
- Run `python check_external.py --performance input.ostf` to compare a resolved score with channels and drum channel 10. Windows x64, PPQ 960, eight tracks, 1914 notes each way in each format. Compared channel, key, start, duration and both velocities exactly as a multiset with FIFO selected. This checks the SDK against the original score, without launching Studio.

<a id="midi-selection"></a>
#### Note selection · 選択中の音符 · Selección de notas · 选中的音符

[Byte comparison](check_midi_notes.py) · [API](../../../sdk/API_REFERENCE.md)

```json
{"version":1,"ppq":960,"notes":[{"startTick":960,"endTick":1440,"pitch":60,"velocity":105},{"startTick":480,"endTick":960,"pitch":60}]}
```

```sh
python -m ostf_sdk.conversion_demo ./client.exe notes.json midi-notes@1 smf@1 --accept-loss
python examples/sdk/conversion-host/check_midi_notes.py
```

- EN · Send a temporary note list without saving a score. One SMF 1 track starts with 480 ticks of rest. At tick 960 the release precedes the next attack. The track ends at 1440. Channel defaults to 1, velocity to 92. Overlapping unisons on one channel are refused.
- JA · 編集中の音符をスコアの保存前に渡せます。SMF 1の1トラックを書き出し、冒頭の480ティックは休みます。960ティック目では前の音を止めてから同音を鳴らし、1440ティック目で終了します。既定はチャンネル1、ベロシティ92です。同じチャンネルで同音が重なる場合は停止します。
- ES · Envíe las notas sin guardar la partitura. La pista SMF 1 comienza con 480 ticks de silencio. En el tick 960 se apaga la nota antes del nuevo ataque. Termina en 1440. Canal 1 y velocidad 92 por defecto. Se rechazan unísonos superpuestos en un canal.
- ZH · 无需保存乐谱即可发送编辑中的音符。SMF 1 单轨开头休止 480 tick，第 960 tick 先结束再重发同音，第 1440 tick 结束。默认通道 1、力度 92。同通道重叠同音将被拒绝。

<a id="midi-extent"></a>
### SMF 0/1 · includeEventEnds / runningStatus

A performance can continue past its last clip. For example, [check_midi_tracks.py](check_midi_tracks.py) releases a note at tick 8000 and lifts the pedal at 8160. Without a saved duration the end of each MIDI track is 8161, including a single part without a conductor.

```json
{"v":1,"op":"preview","source":"ostfp@1.2.0","target":"smf@1","options":{"includeEventEnds":true,"runningStatus":true,"meterBytes":[1,96],"keepEmptyTracks":true,"allowEmptyPerformance":true,"defaultChannel":1}}
```

- Check the export route options. Missing `timeline.duration` triggers `DERIVED_DURATION`. With `includeEventEnds: true` a saved end is a lower bound. Check `EXTENDED_DURATION` when it grows. The calculation includes sections, meter, tempo, key, chords, scales, clips, notes and MIDI events across the score, even muted or unselected placements. Clip-local ticks are added to clip start. Point events without duration count for one tick. Check `report.scoreExtentTick` and final `report.endTick`. A shorter requested end returns `TRUNCATION`. Out-of-range endpoints return `RANGE` and an empty extent returns `NO_EXTENT`.
- `runningStatus: true` permits omission of repeated channel status bytes within a track. Meta and SysEx events reset the sequence. Check `report.runningStatus` and decoded events. Both switches default to false, require booleans (`OPTION`) and correspond to `--include-event-ends` and `--running-status`. Preserve these options through acceptance.
- 日本語 · 曲長の省略時は全トラックから曲末を計算します。指定済みの曲長を越える音符やペダル操作も残すには includeEventEnds を有効にします。ランニングステータスで連続する同じ命令の種類を示すバイトを省略できます。
- Español · Si falta la duración, se calcula el final con todas las pistas. Active includeEventEnds para conservar notas y pedal más allá del final declarado. runningStatus permite omitir bytes de estado repetidos.
- 简体中文 · 未指定曲长时，根据全部轨道计算结束位置。启用 includeEventEnds 可保留超出原曲长的音符和踏板操作。runningStatus 可省略重复的状态字节。

<a id="midi-part"></a>
### SMF 0/1 · endTick

- 日本語　追加したクリップに合わせて曲末の空白を延ばすには、元のスコアと同じPPQで終了位置を指定します。単独パートでも全曲でも音符や演奏情報は動きません。追加クリップの音は含みません。
- English · To align trailing silence with a longer clip, pass the absolute end in score ticks. Only end-of-track events move, including on a single part. No added clip content is exported.
- Español · Para ajustar el silencio final a un clip más largo, indique el final absoluto en ticks de la partitura. Solo se mueve el fin de cada pista, incluso al exportar una sola parte. No se añade el contenido del clip.
- 简体中文　用乐谱的绝对 tick 指定较长片段的结束位置。整曲与单轨导出都只移动轨道结束事件，不移动音符，也不加入新片段的内容。

`score-midi-v1` · Set `options.endTick` or `--end-tick` to an integer between the [effective score end](#midi-extent) and 268435455 inclusive. Omit it to retain that end. Check `report.endTick` when supplied and `EXTENDED_END` for added silence. Invalid ticks return `invalid/END_TICK`. Shortening returns `unsupported/TRUNCATION`. Resubmit the current end at acceptance. A changed end invalidates the preview. Existing note and clock examples retain their original positions.

[check_midi_tracks.py](check_midi_tracks.py) · PPQ 960 · 7680 → 11520 ticks · SMF 0, SMF 1 and one part.

```sh
python check_midi_tracks.py
python -m ostf_sdk.conversion_demo ./client.exe ../singing/voices.ostf ostf@6.0.0 smf@1 --end-tick 11520 --accept-loss
```

### SMF 1 · trackOnly

- 日本語　選んだトラックを既存の曲に取り込むときは、`--track-only` で演奏トラックを1本だけ渡せます。ノート位置、トラック名、曲末の空白を残し、曲名とテンポ・拍子を省きます。新しい曲として読み込む場合は、元のテンポと拍子を含む通常の書き出しを使ってください。
- English · Use `--track-only` to place a single performance track into an existing song. The track name, positions and trailing silence remain. The song title, tempo and meter are omitted. Keep the conductor when the receiving project needs the original clock.
- Español · Use `--track-only` para llevar una pista a una canción existente. Se conservan el nombre de la pista, las posiciones y el silencio final. Se omiten título, tempo y compás. Conserve la pista directora si necesita el reloj original.
- 简体中文 · 将单轨演奏导入现有歌曲时，可使用 `--track-only`。保留轨名、位置和末尾空白，省略曲名、速度和拍号。需要原始速度和拍号时请保留指挥轨。

```json
{"v":1,"op":"preview","source":"ostf@6.0.0","target":"smf@1","trackIds":["t1"],"options":{"trackOnly":true,"channels":{"t1":7}}}
```

[Independent test](check_midi_tracks.py) · Windows x64 · 960 PPQ

| Tick | Event | MIDI channel |
|---|---|---|
| 0 | Program 12 | 7 from the track map |
| 480 | CC 64, then note 67 on | 16 from the event, then 7 |
| 1920 | Note 67 off, velocity 32 | 7 |
| 4320–5760 | Note 68, release velocity 33 | 3 from the note |
| 7680 | End of track | — |

```sh
python check_midi_tracks.py
python -c "import check_midi_tracks as t; open('parts.ostf','xb').write(t.fixture())"
python -m ostf_sdk.conversion_demo ./client.exe parts.ostf ostf@6.0.0 smf@1 --track t1 --track-only --channel t1 7 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe parts.ostf ostf@6.0.0 smf@1 --default-channel 1 --meter-bytes 1 96 --keep-empty-tracks --accept-loss
```

Check the target route's options before use. All switches default to off.

- `trackOnly` requires SMF 1 and exactly one selected track (`TRACK_ONLY`). Its clock still undergoes source validation. Check `CONDUCTOR_OMITTED`, `report.conductorOmitted` and `report.smfTracks`. The latter counts physical tracks including the conductor if present. The score reader uses 120 BPM and 4/4 when these events are absent (`DEFAULT_CLOCK`).
- `keepEmptyTracks` retains named empty enabled tracks in full SMF 1 export. Do not combine with `trackOnly` (`OPTION`). By default at least one performance event is required (`NO_PERFORMANCE`).
- `allowEmptyPerformance=true` on export permits a timing template. Review `EMPTY_PERFORMANCE` and `report.emptyPerformance`. Use `keepEmptyTracks` for named SMF 1 tracks. With `trackOnly` the selected empty part has only a name and end tick. Score import still requires performance. See [clock and part comparisons](check_midi_tracks.py).
  - JA · テンポと拍子だけを渡す場合に指定します。SMF 1 で空のトラック名も残すには keepEmptyTracks を併用します。trackOnly では名前と終了位置だけを渡します。スコアへの読込には演奏が必要です。
  - ES · Permite exportar el tempo y el compás sin interpretación. En SMF 1, keepEmptyTracks conserva las pistas vacías. Con trackOnly solo se guardan nombre y final. La importación requiere interpretación.
  - ZH · 允许仅导出速度和拍号。SMF 1 可加 keepEmptyTracks 保留空轨。trackOnly 仅保留空轨名称和结束位置。导入为乐谱仍需演奏事件。

  `python -m ostf_sdk.conversion_demo CLIENT INPUT.ostf ostf@6.0.0 smf@1 --allow-empty-performance --keep-empty-tracks`

  `python -m ostf_sdk.conversion_demo CLIENT SNAPSHOT.ostf ostf@5.2.0 smf@1 --track t1 --track-only --channel t1 7`

  - EN · Capture current notes and channel choices together. An explicit event channel 1 wins over the selected track channel 7. Without an event channel the same note uses 7. Restart preview if either input changes.
  - JA · 編集中の音符とチャンネル設定を同時に取得します。音符に1が指定されていれば1、未指定ならトラックで選択した7を使います。どちらかが変わったら再プレビューしてください。
  - ES · Capture las notas y los canales actuales juntos. El canal explícito 1 de la nota prevalece. Si se omite, se usa el canal 7 de la pista. Repita la vista previa si cambia algún dato.
  - ZH · 同时获取当前音符和通道设置。音符明确指定通道 1 时优先使用 1，未指定时使用所选轨道通道 7。任一输入变化时重新预览。

- `defaultChannel` (1–16) replaces only the melodic index fallback. In single-track mode it defaults to 1. Drum fallback remains 10. Event channels precede `channels`, then track MIDI channel and fallback. Repeat `--channel ID NUMBER` for distinct selected IDs.
- `meterBytes` sets the last two bytes of each time signature event, MIDI clocks per click and notated 32nd notes per quarter, each 1–255. Default `[24,8]`. Invalid pairs and use with `trackOnly` return `METER_BYTES`. Score import drops non-default click parameters (`METRONOME_LOSS`). Use the MIDI event exchange to preserve those bytes.

<a id="midi-project"></a>

### MIDI → OSTFP · 演奏のプロジェクト化 · Proyecto MIDI · MIDI 工程

`python examples/sdk/conversion-host/check_midi_project.py`

`python -m ostf_sdk.conversion_demo CLIENT take.mid smf@1 ostfp@1.2.0 --project-id take-1 --project-title Band --pad-to-bar --drum-channel 10 --overlap retrigger --omit-channel-mode --max-parts 15 --max-controls 60000 --accept-loss`

- EN · Use SMF 0 or 1 to create a score-only OSTFP 1.2 (5.2) or 2.0 (6.0). Give the opening section a title. Optional padding uses the first meter. At 480 PPQ in 4/4 the example extends 30 ticks to 1920 without moving note ends. Verify host editing support separately.
- 日本語 · SMF 0/1からスコアだけのOSTFP 1.2（5.2）または2.0（6.0）を作り、曲名を冒頭セクションに使います。小節末まで延ばす設定では冒頭の拍子を使います。例は480 PPQの4/4で、音の終わりを動かさず曲末を30 tickから1920 tickに延ばします。ホストでの編集可否は別途確認してください。
- ES · SMF 0/1 crea un OSTFP 1.2 (5.2) o 2.0 (6.0) solo con la partitura. El título nombra la sección inicial. El ajuste opcional usa el primer compás. A 480 PPQ y 4/4 el final pasa de 30 a 1920 ticks sin alargar las notas. Compruebe la edición en el anfitrión.
- 中文 · 将 SMF 0/1 转为仅含乐谱的 OSTFP 1.2（5.2）或 2.0（6.0）。标题用于首段。可按起始拍号补齐小节。示例为 480 PPQ、4/4 拍，结尾从 30 tick 延长至 1920 tick，音符时长不变。宿主编辑能力需另行确认。

<a id="midi-performance"></a>

### MIDI retrigger · 同音の再発音 · Reataque · 同音再触发

`python examples/sdk/conversion-host/check_midi_performance.py`

`--overlap retrigger --drum-channel 10 --omit-channel-mode --max-parts 2 --max-notes 3 --max-controls 5`

`{"options":{"overlap":"retrigger","drumChannels":[10],"omitChannelMode":true,"maxParts":2,"maxNotes":3,"maxControls":5}}`

- EN · In SMF 0/1 the repeated pitch at tick 10 ends the first note. Releases at ticks 20 and 30 close the second note and produce an extra-release warning. Both notes last 10 ticks. Only the requested projection drops CC 120–127. Exceeding any selected limit stops import.
- 日本語 · SMF 0/1で同じ音を10 tick後に弾き直すと、そこで最初の音が終わります。20 tickで次の音が終わり、30 tickの余分な消音は警告になります。両方とも長さは10 tickです。CC 120～127の省略は指定時のみです。指定上限を超えると取込を中止します。
- ES · En SMF 0/1 el reataque en el tick 10 corta la primera nota. El apagado en 20 cierra la segunda y el de 30 genera un aviso. Ambas duran 10 ticks. Se omiten CC 120–127 solo a petición. Superar un límite detiene la importación.
- 中文 · SMF 0/1 在第 10 tick 再次起音时结束前音。第 20 tick 结束后音，第 30 tick 的多余关音会触发警告。两个音均持续 10 tick。仅按要求省略 CC 120–127。超过指定上限时停止导入。

<a id="midi-chords"></a>

### MIDI chord markers · コード記号 · Marcadores de acordes · 和弦标记

`python examples/sdk/conversion-host/check_midi_chords.py` · `--chord-marker-track Harmony` · `{"options":{"chordMarkerTrack":"Harmony"}}`

#### multiChannelChords

- 日本語　複数チャンネルの伴奏にコード記号を付けるときは、トラック名と下記のオプションを指定します。各マーカーと同時に始まる音の長さが一致する場合に限り、コードを1件復元します。読込後はチャンネル別に分かれるため、再書出時は読込結果のパートIDをまとめて指定できます。各パートは別々の1チャンネルを使用します。元の個別のパート名は残りません。
- English · For a backing track spanning channels, pass the name and switch below. All notes starting at a marker must have the same length. Import creates one chord per marker and one part per channel. For SMF 1 re-export, group the returned part IDs. Each part must use a distinct single channel. Individual names are lost.
- Español · Para una pista con varios canales, indique el nombre y la opción siguiente. Las notas que empiezan en cada marcador deben durar lo mismo. Se importa un acorde por marcador y una parte por canal. Al exportar a SMF 1, agrupe los ID de las partes importadas. Cada parte debe usar un solo canal distinto. Se pierden los nombres individuales.
- 中文 · 多通道伴奏请指定轨名和下列选项。每个标记处同时起音的音符必须等长。导入时每个标记只生成一个和弦，按通道拆轨。再次导出 SMF 1 时可按返回的声部 ID 合并。各声部必须使用不同的单一通道。各自的名称不会保留。

`--chord-marker-track Harmony --multi-channel-chords` · `{"options":{"chordMarkerTrack":"Harmony","multiChannelChords":true}}`

[check_midi_chords.py](check_midi_chords.py) · SMF 1 → SMF 0/1 fixtures → Core 6 / OSTFP 1.2 / 2.0 · `Harmony / Ch 1`, `Harmony / Ch 7` · 480, 4320 ticks · 1440 ticks each. Review `CHORD_TRACK_SPLIT` and `report.chordTrackChannels`. Different gate lengths stop conversion with `CHORD_DURATION`.

`report.chordPartIds` → `options.chordPartIds` · 2–16 · `CHORD_PARTS_MERGED`. Use IDs from this import and verify the current selection. With `--track-only`, repeat `--track` for the same IDs. Other tracks remain separate on full export.

```python
# imported is the SMF import response. score_bytes is its Core 6 output.
from ostf_sdk import conversion_worker as worker
ids = imported["report"]["chordPartIds"]
options = dict(chordMarkerTrack="Harmony", multiChannelChords=True, chordPartIds=ids)
request = dict(source=worker.CORE, target="smf@1", options=options)
preview, midi_bytes = worker.prepare(request, score_bytes)
```

`--chord-marker-track Harmony --multi-channel-chords --chord-part t1.1 --chord-part t1.7` · [check_midi_chords.py](check_midi_chords.py) compares the merged performance bytes for both SMF inputs through Core 6 and OSTFP 1.2/2.0. The existing note timing illustration still applies.

#### Single channel · default

- EN · For a backing part with Dm7 and Bbmaj7/D, use the same exact, unique single-channel track name both ways. SMF 1 writes a marker immediately before the note attack. SMF 0/1 reads its duration from simultaneous notes of equal length. IDs regenerate. Without this option markers stay metadata and score chords are lost on export.
- 日本語 · Dm7とBbmaj7/Dを伴奏と一緒に渡すには、往復とも1チャンネルのトラックを重複のない名前で指定します。SMF 1では発音直前にマーカーを書き、SMF 0/1では同時に始まる同じ長さの音からコードの長さを復元します。IDは再生成します。未指定時はマーカーをコードとして読まず、書出時にコード情報が失われます。
- ES · Para acompañar con Dm7 y Bbmaj7/D, indique en ambos sentidos el nombre único de una pista de un canal. SMF 1 escribe el marcador justo antes del ataque. SMF 0/1 toma la duración de notas simultáneas de igual longitud. Se regeneran los ID. Sin la opción se ignoran los marcadores y se pierden los acordes al exportar.
- 中文 · 往返转换 Dm7 和 Bbmaj7/D 伴奏时，请指定同名单通道轨，轨名必须唯一。SMF 1 在起音前写入标记，SMF 0/1 从同时起音且等长的音符恢复和弦时长。重新生成 ID。未指定时不解析标记，导出时丢失和弦信息。

<a id="chordpro"></a><a id="chordpro.ja"></a><a id="chordpro.es"></a><a id="chordpro.zh"></a>
### ChordPro

- 日本語　`--document-id` で歌詞文書を選びます。`--lyric-source` の既定は `phrases`。音符ごとにコードと歌詞を並べるには `units`、読みを表示するには `readings` を使います。歌詞単位の開始位置を優先し、なければ最初の有効な対応音符に合わせます。読みが欠ける場合は停止します。
- English　Select a document with `--document-id`. Keep `--lyric-source phrases` for the original layout or choose `units` for interleaved chords and words or `readings` for pronunciation as text. Unit start overrides the earliest active linked note. Missing readings stop export.
- Español　Elija el documento con `--document-id`. Use `--lyric-source phrases` por defecto, `units` para intercalar palabras y acordes o `readings` para mostrar la pronunciación. El inicio de la unidad tiene prioridad sobre la primera nota activa enlazada. Si falta una lectura, se detiene la exportación.
- 简体中文　用 `--document-id` 选择歌词文档。`--lyric-source` 默认为 `phrases`，可选 `units` 将歌词与和弦交错排列，或选 `readings` 显示读音。优先使用单元起点，否则采用最早的关联有效音符。缺少读音时停止导出。

`lead-sheet-v1` · Core 5.1/5.2/5.4/6 or OSTFP 1.1/1.2/1.4/2 (score only). Set `options.lyricSource` and `options.documentId`. Read `report.lyricSource`, `phrases`, `units` and `unaligned`. Untimed units follow the bars with `UNALIGNED_TEXT`. Unit modes lose phrase layout. `MISSING_READING` identifies the missing pronunciation. Duplicate IDs in lyric collections and dangling alignment unit references now fail. Existing bar diagrams still apply.

```sh
python -m ostf_sdk.conversion_demo ./client.exe ../singing/voices.ostf ostf@6.0.0 chordpro@1 --document-id lite.lyrics --lyric-source units --accept-loss
python check_chordpro.py ./client.exe
```

#### displaySnapshot · lead-sheet-v1

- 日本語　編集中の歌詞を出力するには、選んだ文書の表示フレーズ全件を渡します。空配列は歌詞を出さない指定です。保存済みの歌詞には戻りません。入力全体のハッシュを使い、確定時に現在の一覧を再送します。
- English　Send the complete displayed list for the selected document, including unsaved changes. An empty list suppresses lyrics. Hash the entire input and resubmit the current list at acceptance.
- Español　Envíe todas las frases visibles del documento seleccionado, incluidos los cambios sin guardar. Una lista vacía suprime la letra. Calcule el hash de toda la entrada y reenvíe la lista actual al confirmar.
- 简体中文　传入选中文档的全部显示短句，包括未保存的修改。空列表表示不输出歌词。计算整个输入的哈希值，确认时重新发送当前列表。

`options.displaySnapshot` or `--display-snapshot` accepts a JSON object. In [check_chordpro.py](check_chordpro.py), the host builds the following value from the current Core or complete OSTFP bytes.

```python
from hashlib import sha256
snapshot = dict(sourceSha256=sha256(data).hexdigest(), documentId="lite.lyrics",
                phrases=[dict(id="live", start=0, text="更新")])
options = dict(documentId=snapshot["documentId"], displaySnapshot=snapshot)
```

Use `lyricSource=phrases` (default). The snapshot must name the selected document. Include at most 512 entries within the 65,536-byte request and response headers. IDs must be unique and cannot belong to another document. Use absolute nonnegative score ticks below 2⁵³. Equal starts retain list order after the chord. Only displayed text and starts are projected. Saved lyrics are excluded (`DISPLAY_REPLACED`, `report.displaySnapshot=true`). Empty lyrics without chords still fail. A different source returns `stale/DISPLAY_SOURCE`, changed acceptance returns `stale/PREVIEW_CHANGED`. Omit the snapshot for the saved layout.


- 日本語　コード、セクション、主歌詞のフレーズを小節ごとに書き出します。位置のない歌詞は末尾にまとめます。最初のテンポと拍子のみをヘッダーに記録します。
- English　Write chord labels and primary lyric phrases by bar. Untimed text follows the timed lines. Only the initial meter and tempo go in the header.
- Español　Exporta acordes y frases principales por compás. Las frases sin posición van al final. Solo incluye el tempo y compás iniciales.
- 简体中文　按小节导出和弦与主要歌词，未定位的歌词放在末尾。仅记录初始速度和拍号。

[Writer](../../../sdk/python/src/ostf_sdk/_chordpro.py) · `ostf@6.0.0` → `chordpro@1` and the three earlier score projections above. The suffix is a worker profile version. Optional `options.documentId` overrides the primary lyric document. Warnings include removed delimiters and excluded documents. Blank chord labels are unsupported. UTF-8 output is a lead sheet, with no precise note durations or voicings. The structural check counts brackets. A 5.1.0 sample produced 55 chords, 32 primary phrases and passed the expected chord and Japanese phrase adjacency check. No editor or reverse-import verification.

<a id="pcm"></a><a id="pcm.ja"></a><a id="pcm.es"></a><a id="pcm.zh"></a>
### PCM audio / 音声素材 / Audio PCM / PCM 音频

- 日本語　信頼済みの16・24ビット整数PCM素材を WAV、FLAC、AIFF の間で変換します。DAWproject内の素材は `normalizeAudio` でWAVに展開し、使用開始フレームと長さを返します。曲全体のミックス書き出しやエフェクトの描画は含みません。
- English　Transcode trusted integer PCM assets. Optional DAWproject normalization returns clip frame windows. No mix rendering or effects.
- Español　Convierte audio PCM entero de confianza. La normalización de DAWproject devuelve intervalos en muestras. No genera mezclas ni efectos.
- 简体中文　转换可信的整数 PCM 素材。DAWproject 可选规范化返回片段的起始帧和长度。不渲染混音和效果。

[Codec](../../../sdk/python/src/ostf_sdk/_pcm_exchange.py) · [Archive handling](../../../sdk/python/src/ostf_sdk/_arrangement_archive.py)

```json
{"v":1,"op":"preview","source":"dawproject@1.0","target":"arrangement@1","options":{"normalizeAudio":true}}
```

```sh
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 chordpro@1 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe song.mid smf@1 ostf@6.0.0 --overlap fifo --drum-channel 10 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe sound.flac flac@1 wav@1 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe input.dawproject dawproject@1.0 arrangement@1 --normalize-audio --accept-loss
```

- Install the optional `audio` extra. [SoundFile 0.13.1](https://pypi.org/project/soundfile/0.13.1/) is BSD-3-Clause and uses LGPL libsndfile. Neither library is bundled in the SDK wheel. Windows x64 verification used CPython 3.12.14, libsndfile 1.2.2, NumPy 2.3.5, cffi 2.1.1 and pycparser 3.12. A missing codec returns `CODEC_REQUIRED`. Verify `codecInstalled` or `audioCodecInstalled` before use.
- Six directed pairs between `wav@1`, `flac@1` and `aiff@1`. No options. Mono or stereo integer PCM16/24 at the original rate up to 384 kHz. Both frame bytes and the int32 working projection must fit 4 MiB. Decoded integer samples, rate, subtype and channel count are compared on reopen. Container metadata, cue points and loop metadata are excluded.
- DAWproject import with `normalizeAudio` accepts simple audio or media member names and converts FLAC/AIFF to WAV. Missing transport defaults to 120 BPM and 4/4. Missing track channels default to regular. Metadata XML can be absent. For second-based audio across a tempo change include [resolveClipTiming](#clip-timing). The older normalization path requires fixed tempo. Beat positions use the step tempo map. Source offsets use seconds. See `report.audioWindows` for zero-based clip index, startBeat, startFrame, frameCount and sampleRate. Maximum 256 windows. Loop expansion requires the explicit option below. No external paths or resampling. JSON with base64 assets must fit one frame. Without the option the original archive constraints apply.
- Both widths passed all six conversions. A 48000 Hz fixture with 2400 frames produced startBeat 2, startFrame 480 and frameCount 1920 after FLAC and AIFF import. Original samples were compared exactly. No application integration, macOS arm64 or playback claim.

<a id="packaged"></a><a id="packaged.ja"></a><a id="packaged.es"></a><a id="packaged.zh"></a>
### OSTFP score projection / スコアの取り出し / Extracción de la partitura / 提取乐谱

- 日本語　OSTFPのマニフェストで参照されたスコアを元のバイト列のまま取り出し、直接変換することもできます。素材・セッション・関連文書は変換先に移りません。新しいスコア単体のパッケージを作る場合はプロジェクトIDを渡します。編集中のプロジェクトを保存する処理には使わないでください。
- English　Extract the unchanged declared score or pass it directly to a worker converter. Assets, live state and companions are excluded. A new package requires a project ID and contains only the score. Keep full project saves separate.
- Español　Extrae la partitura declarada sin cambios o la convierte directamente. Excluye recursos, sesión y documentos asociados. El paquete nuevo requiere un ID y solo contiene la partitura. No sustituye el guardado del proyecto.
- 简体中文　按清单原样提取乐谱或直接转换。素材、会话及关联文档不会转移。新建仅含乐谱的包需提供项目 ID。请单独保存完整工程。

[Worker](../../../sdk/python/src/ostf_sdk/_package_conversion.py) · [Package API](../../../sdk/python/src/ostf_sdk/_package.py)

| Package | Score | Operations |
|---|---|---|
| `ostfp@1.1.0` | `ostf@5.1.0` | Score extraction and conversion |
| `ostfp@1.2.0` | `ostf@5.2.0` | Score extraction and conversion |
| `ostfp@1.4.0` | `ostf@5.4.0` | Extract, convert, package score |
| `ostfp@2.0.0` | `ostf@6.0.0` | Extract, convert, package score |

```sh
python -m ostf_sdk.conversion_demo ./client.exe voices.ostf ostf@6.0.0 ostfp@2.0.0 --project-id demo --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe project.ostfp ostfp@2.0.0 ostf@6.0.0 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe project.ostfp ostfp@1.1.0 svp@113 --accept-loss
```

- Creation uses `options.projectId` and optional `options.title` with SDK `package_score`. Extraction takes no options. Probe the exact source, target and profile. Direct exports accept the corresponding score options. VSQX and USTX use the built-in voice profile. Project conversion never consults external paths. Keep the full original archive for adoption and cancellation. `report.sourceSha256` binds the whole input, `scoreSha256` identifies the extracted bytes and `scorePath` identifies the declared member.
- The SDK checks ZIP structure, CRC, MIME, declared edition pair and score digest within 4 MiB archive and aggregate expansion limits and 256 members. Versions 1.4 and 2.0 additionally use `open_project`. The older pairs only provide a bounded extraction with `LEGACY_PROJECTION`. They do not certify resource or companion validity. Missing digests or inconsistent declarations are rejected. No version rewriting.
- Windows x64. Exact score bytes in 17 local legacy packages. One 1.1.0 file was also passed directly through the installed C++ example for score extraction, SMF 0 and 1, ChordPro, SVP 113, VSQX 4 and USTX 0.6. Independent 1.4 and 2.0 round trips, modified digest rejection and stale archive rejection are covered by [worker tests](../../../sdk/python/tests/test_conversion_worker.py). Application integration and macOS arm64 remain unverified.

<a id="large"></a><a id="large.ja"></a><a id="large.es"></a><a id="large.zh"></a>
### Large media / 大容量素材 / Archivos grandes / 大型素材

- 日本語　大容量の素材を扱う場合だけホストがワーカーとクライアントを `--large-media` で起動します。既定の4 MiB制限は変わりません。DAWprojectの編集用ZIPではWAVを個別に格納します。編集後は素材のSHA-256も更新してください。プレビューと確定で元の入力全体を照合します。
- English　Start both processes with `--large-media` for larger inputs. The default stays at 4 MiB. Store WAV files separately in the editable ZIP. Update their SHA-256 after edits. Acceptance compares the entire source.
- Español　Inicie ambos procesos con `--large-media` para archivos grandes. El límite predeterminado sigue en 4 MiB. El ZIP editable contiene los WAV por separado. Actualice sus SHA-256 tras editar. La confirmación comprueba el original completo.
- 简体中文　处理大文件时用 `--large-media` 启动两端。默认仍为4 MiB。可编辑 ZIP 单独保存 WAV。编辑后更新 SHA-256。确认时比对完整原始输入。

```sh
python -m ostf_sdk.conversion_demo ./client.exe --large-media
python -m ostf_sdk.conversion_demo ./client.exe project.dawproject dawproject@1.0 arrangement-zip@1 --large-media --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe edited.zip arrangement-zip@1 dawproject@1.0 --large-media --accept-loss
python examples/sdk/conversion-host/check_large.py ./client.exe
```

For a custom host launch `python -m ostf_sdk.conversion_worker --large-media`, probe `resourceProfile=large-media-v1` and check each route's `maxInputBytes` and `maxOutputBytes` before sending data. The C++ overload `exchange::call(in, out, json, bytes, true)` accepts the larger transport frames. Requests cannot enable this profile. Use one dedicated process per preview and decision. Data is buffered in memory. Reserve space for source, snapshot, decoded data and output copies. No files are extracted to disk. Closing the pipes discards the candidate.

| Direction | Maximum input → output | Additional bounds |
|---|---|---|
| DAWproject ↔ arrangement-zip@1 | 76 → 76 MiB | 64 WAV members, each ≤16 MiB and ≤8388608 frames, 64 MiB combined, XML ≤4 MiB each, model JSON ≤8 MiB |
| OSTFP 2.0 ↔ DAWproject ↔ OSTFP 1.2 (production-daw-v1) | 76 → 76 MiB | WAV ≤16 MiB each, ≤64 MiB total, 256 regions |
| OSTFP → SVP 113 | 76 → 8 MiB | Extracted score ≤4 MiB |
| OSTFP → score or other direct export | 76 → 4 MiB | Aggregate expanded members ≤76 MiB, score and manifest ≤4 MiB each, 256 members |
| SMF → score or ordered events | 16 → 16 MiB | 65536 events, ordinary reverse JSON input limits still apply |
| WAV / FLAC / AIFF pairs | 16 → 16 MiB | Decoded PCM ≤16 MiB, ≤8388608 frames |
| Core → SVP 113 / SVP 113 → Core 6 | 4 → 8 / 8 → 4 MiB | 8192 notes, 8192 lines |
| Other routes | 4 → 4 MiB | Existing route limits apply |

`arrangement-zip@1` contains `arrangement.json` with the same model as `arrangement@1`. Each asset value is the lowercase SHA-256 of a separate WAV member at that key. The exact member set, digest, file structure and clip references are verified. Options `resolveNotes` and `normalizeAudio` remain import-only. The original and edited ZIP have distinct byte identities.

[Limits](../../../sdk/python/src/ostf_sdk/_media_limits.py) · [Boundary fixture](check_large.py) · Windows x64, MSVC C++20. Four 16 MiB WAVs round-tripped byte-exactly with preview, acceptance and cancellation. Rejected a 16 MiB + 2 byte member. Checked 16 MiB WAV to FLAC and 5 MiB MIDI and OSTFP fixtures. Two existing DAWproject archives passed both XSDs after re-export. No live application or macOS test.

<a id="render"></a><a id="render.ja"></a><a id="render.es"></a><a id="render.zh"></a>
### Stereo export / ステレオ音声書き出し / Exportación estéreo / 立体声导出

- 日本語　ホストがミックスしたステレオ音声をファイルに変換します。左・右交互のリトルエンディアン32ビット浮動小数点を渡してください。プレビュー結果はホストの一時領域に保持します。確定時に同じ版と音声を再送して、出力のダイジェストを照合してから保存します。音源・エフェクトの実行、保存先の選択と反映はホストが担当します。
- English　The host supplies its rendered stereo mix. Stage the preview privately. Confirm the same revision and audio, verify the digest, then save. The host owns synthesis, effects and publication.
- Español　El anfitrión entrega la mezcla estéreo y guarda la vista previa temporalmente. Confirme la misma revisión y audio, coteje el resumen y guarde. La síntesis y los efectos corresponden al anfitrión.
- 简体中文　宿主提供已混合的立体声，暂存预览。确认时重发相同版本与音频，核对摘要后保存。宿主负责合成、效果及最终保存。

[Worker](../../../sdk/python/src/ostf_sdk/render_worker.py) · [C++20 client](../../../sdk/python/src/ostf_sdk/conversion_example.cpp) · [Installed check](check_render.py) · [Tests](../../../sdk/python/tests/test_render_worker.py)

Install the optional `render` extra with [PyAV 16.0.1](https://pypi.org/project/av/16.0.1/) (BSD-3-Clause). FFmpeg and individual encoders have their own license terms. No codec binaries are bundled with the SDK. Check the deployment's build and capabilities. Windows x64 verification used CPython 3.12.14 and libavcodec 62.11.100. No macOS or application verification.

```sh
python -m ostf_sdk.render_demo ./client.exe mix.f32le wav@1 48000 24 --accept-loss
python -m ostf_sdk.render_demo ./client.exe mix.f32le aac-m4a@1 48000 192 --accept-loss
python examples/sdk/conversion-host/check_render.py ./client.exe
```

The example consumes the encoded bytes and prints the metadata without writing an output file. A consuming host must stage them and verify SHA-256. The C++ client feeds blocks of 512 frames, including the final partial block. Never run pipe I/O on a real-time audio thread.

```text
host                         python -m ostf_sdk.render_worker
preview + revision       →   validate route and report nextFrame
block + float32 stereo   →   encode into private temporary file
                         ←   lossy + sourceSha256 + outputSha256
read + offset            →   return up to 1 MiB until empty
acceptLoss + revision    →   repeat source blocks for freshness
                         ←   ok + matching metadata, or stale
```

Use the [v1 frame layout](#wire) on dedicated pipes. Start a separate worker for each query and transaction. No filesystem paths cross the boundary. The source is interleaved stereo little-endian float32 at the declared rate. No implicit resampling. A 1 GiB temporary output limit and a 120,000,000 frame input limit apply. A private temporary file may require equivalent free disk space.

1. Send `{"v":1,"op":"capabilities"}`. Select a target with a non-empty quality list. Rates are 44100 or 48000 Hz, Opus 48000 only. WAV 16/24 integer or 32 float, AIFF and FLAC 16/24 integer. Ogg Vorbis, Opus, MP3 and AAC in M4A use target kbps from the returned list. Actual bitrate can vary.
2. Start with `{"v":1,"op":"preview","revision":"r1","target":"wav@1","frames":48000,"rate":48000,"quality":24}`. For each `ok` with `nextFrame`, submit `{"v":1,"op":"block","at":0}` using the requested absolute position and 1–65536 frames of body bytes. Reject nonfinite samples. Report excursions above full scale. The last block returns `lossy` after decoding the file for rate, channel count and duration. Quantization, lossy compression and decoded length differences have distinct warning codes.
3. Send `{"v":1,"op":"read","offset":0}` at consecutive byte offsets, including one final read at outputBytes that returns an empty body. Hash and hold the candidate. Check the open project revision again. Repeat the original request with `op=acceptLoss` and supply the current source blocks again. The final `ok` identifies the exact retained preview. No second encode occurs. Discard on `stale`, error, EOF, timeout or cancellation. Send `{"v":1,"op":"cancel"}` instead of a pending block, read or decision. Closing the worker also discards pending data.
4. The host can spool a deterministic source snapshot if synthesis varies, but it must check freshness against the actual live project before publication. Never use an old snapshot after edits. Keep existing routes for missing codecs or unsupported settings.

Measured on a 4801-frame stereo impulse fixture at 48 kHz. WAV, AIFF, FLAC, MP3 and Opus decoded to 4801 frames. At 192 kbps Vorbis decoded to 4801 and AAC to 5120. Both containers reported 4801 presentation frames. Inspect `presentationFrames`, `decodedFrames`, `trailingFrames` and `DECODED_LENGTH_DELTA`. Reject truncation, lossless length changes and padding above 2048 frames. AAC末尾の319フレームは再生長に含めません。 Los 319 cuadros de relleno AAC quedan fuera de la presentación. AAC 末尾的 319 帧填充不计入播放长度。 These checks do not establish gapless editor playback or equivalence between encoders. A separate three-minute silent 24-bit WAV test matched 8640000 frames and the staged digest at acceptance.

<a id="wire"></a>
## Protocol 1

<a id="identify-json"></a>

**JSON source selection · JSONの形式判定 · Identificación de JSON · JSON 格式识别**

The extension alone cannot distinguish the three version 1 models.
Use the existing [protocol 1](#protocol-1) frames and a fresh transaction
for each request below. Supply the original bytes, including whitespace.
The C++ example host reads paths. The worker receives no paths.

| Input | Required top-level fields | Example target |
|---|---|---|
| `midi-notes@1` | version, ppq, notes | `smf@1` |
| `midi-events@1` | version, ppq, format, tracks | `smf@0` or `smf@1` matching format |
| `arrangement@1` | version, title, project, assets | `dawproject@1.0` |

1. Send `{"v":1,"op":"capabilities"}`. Check `identifyJson.sources` and the directed routes. Include all three input kinds when filtering the menu. Fall back to explicit selection if the operation is absent.
2. Send `{"v":1,"op":"identifyJson"}` with at most 4 MiB of UTF-8 JSON, even with `--large-media`. Expect status `ok`, no output bytes, a versioned `source`, `sourceSha256` and `envelopeOnly=true`.
3. Use that source and copy its digest to `identifiedSha256` on the preview. Check that the target is offered for this source. Keep the digest on acceptance, including when the host reads the input again. Discard stale results. Unknown or conflicting input must never be guessed as an arrangement. See the [errors](../../../sdk/API_REFERENCE.md).

```cpp
auto result = exchange::call(in, out, R"({"v":1,"op":"identifyJson"})", input);
// Decode result.json with the host JSON parser. Preview on a fresh worker.
```

Run from this directory with a built C++20 client. These calls compare
the preview and confirmed bytes. They do not publish files.

```sh
python -m ostf_sdk.conversion_demo ./client.exe midi.json auto-json smf@1 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe arrangement.json auto-json dawproject@1.0 --accept-loss
```

- EN · The note selection from [check_midi_notes.py](check_midi_notes.py) produced 45 SMF bytes. Identification checks the envelope. The preview validates each note.
- 日本語 · [選択音符の例](check_midi_notes.py)は45バイトのSMFになりました。形式判定ではJSONの外形を調べ、プレビューで各音符を検証します。判定時と異なる入力は再確認してください。
- Español · La [selección de notas](check_midi_notes.py) generó 45 bytes SMF. Se identifica la estructura del JSON y la vista previa valida cada nota.
- 简体中文 · [所选音符示例](check_midi_notes.py)生成了 45 字节的 SMF。先识别 JSON 结构，再在预览时校验每个音符。

<a id="format-kinds"></a>

**Format selection · 対応形式の照会 · Selección de formatos · 格式筛选**

- EN · A MIDI editor can request only the formats it recognizes. Check both endpoints and codec availability before displaying a route.
- 日本語 · MIDI編集ソフトで扱える形式だけを照会できます。入力・出力両方の版とコーデックの有無を確認してから表示します。
- Español · Un editor MIDI puede consultar sus formatos conocidos. Compruebe las versiones de ambos extremos y el códec.
- 简体中文 · MIDI 编辑器可只查询已知格式。显示前检查输入和输出版本及编解码器。

Send this protocol 1 header with zero payload bytes. Expect the same
`formatKinds` and only routes between the requested kinds. For example,
`midi-notes@1` → `smf@1` remains available in full discovery and is absent here.

```json
{"v":1,"op":"capabilities","formatKinds":["smf","midi-events"]}
```

Use the same framing and limits as below. Omit the array for all routes or
send an empty array for none. Older workers can reject the field. In that
case query without it and check both endpoints locally. The filter does
not authorize a conversion or change any preview. See
[parameter and error details](../../../sdk/API_REFERENCE.md).


Run `python -m ostf_sdk.conversion_worker` with a trusted interpreter and dedicated binary pipes. No paths, prompts or project writes cross this boundary. Drain stderr separately. Frame lengths are unsigned 32-bit big-endian byte counts. A request is `headerBytes | payloadBytes | UTF-8 JSON | raw bytes`. A response prefixes that layout with `statusCode` (also uint32). Read exact lengths. The JSON header is 1–65,536 bytes and the default raw body is 0–4,194,304 bytes. The opt-in large media profile above sets route-specific body limits. Reject truncation, unknown protocol or status, inconsistent counts, unexpected bodies, duplicate keys and size violations. Treat lost pipes, timeouts, bad frames and abnormal process exit as failures. A host should limit concurrent jobs and terminate a blocked worker after its own deadline. The demo uses 90 seconds. Use one worker per transaction and serialize writes to its input. A host must never issue a second preview in a pending session.

- Send `{"v":1,"op":"capabilities"}` with no payload. The response reuses the binding identity from `describe_capabilities()` and reports the worker's own directed routes, allowed options, limits and per-target codec availability. This process exits. Missing module, version mismatch or unavailable codec means keep the existing route.
- Start another process. Send the Core or DAWproject bytes with a header such as `{"v":1,"op":"preview","source":"ostf@6.0.0","target":"dawproject@1.0","trackIds":["lead"],"options":{"missingVelocity":92}}`. The source and target encode direction and exact versions. Explicit track IDs must be distinct and present. Output follows source order. Import takes all lanes. Export velocity defaults to 100 unless an integer from 1 through 127 is supplied. These defaults apply to the original note routes. See the additional profiles above.
- Each supported route is a potentially lossy projection. Status 1 returns the complete candidate and its scope. The report includes `sourceSha256`, `outputSha256`, `profile`, `projectionChecked`, track and note counts, PPQ, meter, tempo and `notPreserved`. Warnings describe observed exclusions, defaults or the first affected pronunciation unit. Diagnostics have `code` and `path` (input JSON pointer, ZIP member with XML location, request field or `/` for a document-wide issue). These are representative locations, not a complete semantic audit.
- After approval, send the same request with only `op` changed to `acceptLoss` and fresh source bytes. Exact input and equivalent options are required. The pending candidate belongs to this single session. The worker returns the retained bytes, never reruns export, then exits. Verify byte identity and the host's own revision again before publishing. No token is transferable across sessions. External mixer state, selected takes, assets and edits outside the bytes are the host's responsibility.
- Send `{"v":1,"op":"cancel"}` without data or close stdin to discard the pending result. No acceptance after cancellation. Mid-codec cancellation is cooperative at the transaction boundary. For immediate stop kill the process and discard all candidate bytes. A forced exit can leave private codec temporary files. Use an isolated temporary directory and clean it on exit.

| Code | JSON status | Host action |
|---|---|---|
| 0 | ok | Capability response or accepted output |
| 1 | lossy | Review candidate and reported omissions |
| 2 | unsupported | Keep existing route or report missing capability |
| 3 | invalid | Correct malformed input or request |
| 4 | failed | Report execution failure, keep project unchanged |
| 5 | stale | Discard and preview current snapshot |
| 6 | cancelled | Discard |
| 7 | limit | Refuse oversized request or response |

<a id="comparison"></a>
## 適用範囲と採用条件 / Adoption matrix

[SDK 1.1.28 source](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/79bc4952583accfb0d1d65a9db8c9f11f8637ecc) and [develop used for comparison](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/fd2bb7129558c3afb429ea58487efdd58248b164) share the same three note conversion modules. Both use file-based CLI commands with separate preview and approval calls. Neither offers this byte worker or a corresponding C/C++ conversion entry point. Only the working branch adds the v1 calls. The Studio comparison is a source review at `01a66d06b764ddf8aaab3f73e0be284e6b709227`, independent of integration status.

| 方向 | SDK 1.1.28 / develop | Studioの既存経路 | v1の採用条件 |
|---|---|---|---|
| DAWproject 1.0 → Core 6.0.0 | `import-dawproject` | `readDawProject` は960 PPQ、最大15トラック、秒・拍、ループ、共有クリップ、テンポ・拍子変化、マーカー、パン、音声を扱う | `dawproject@1.0` → `ostf@6.0.0`。最大8トラックの音符のみ。受け側が480 PPQを許容する場合 |
| Core → DAWproject 1.0 | `export-dawproject` | `writeDawProject` はSessionMix、チャンネル、リリース速度、複数クリップ、WAVなどを扱う | 逆方向の指定。欠落を承認でき、外部ミキサー等が不要な場合だけ。Studioと既定ベロシティを合わせるなら92を指定 |
| Core → SVP | `convert-vocal`、既定100 | `writeSynthV` は113、末尾NUL、拍子・テンポ変化、重なる音の声部分割 | 従来は `svp@100`。追加経路は `voices-v1` で113。1拍705600000 blick |
| Core → VSQX | `convert-vocal`、VSQ4、言語ID 0 | `writeVocalProject` はVSQ4、発音欄に固定値を置く | `vsqx@4`。480 PPQ、4/4のプリメジャー1小節、パート開始1920。歌詞を保持し、発音欄の一致は要求しない場合 |
| Core → USTX | `convert-vocal`、0.6 | `writeVocalProject` は0.6、480 PPQ、歌唱パートとテンポ・拍子列 | `ustx@0.6`。480 PPQの音高・歌詞・発音区間だけでよい場合。キー構成や歌手・音素処理の互換性は未確認 |

### 従来の5経路の制約

Coreは単体スコアのみです。OSTFP全体や編集途中のテイクはホスト側で解決してください。一定テンポ（0超〜1000 BPM）、冒頭から4/4、弱起なし、480 PPQ換算で1000万tick以内、入力1〜8トラック、各選択トラック1〜2048音が対象です。Coreの時刻は480 PPQへ整数で換算できるものだけです。DAWprojectは保存またはDeflateの2メンバー、各XML最大4 MiB、全長クリップ1個、チャンネル0、MIDIベロシティ1〜127に制限します。元のクリップ配置、識別子、音声、ミキサー、デバイス、自動制御は保持しません。テンポ変化やループを含むプロジェクトは既存経路に残します。

歌声は信頼できる入力から、1トラック1声・単音・1音に歌詞1単位を取り出します。主旋律・コーラスの推測はしません。共有トラックや声部分割、代替音節、複数音への歌詞配分は[声部選択](#voice-parts)を参照してください。発音・調声・歌手の保持が必要なら既存経路を使います。SVP 100の読込、VPR、VSQ、USTはワーカーv1の対象外です。MusicXML・MXL・PDFは追加経路を参照してください。

### Earlier evidence at 7a59c221

Studio source review at the commit above covered `src/ui/DawProject.cpp`, `src/ui/SynthVExport.cpp`, `tests/dawproject_tests.cpp` and `tests/synthv_export_tests.cpp`. Studio tests were read only. No Studio binary or source was changed.

[Fixtures](cases.json) use [three voices](../singing/voices.ostf). Mutation paths use zero-based indexes, appending at the array length. Compare integer ticks, pitch, gate, lyrics, track order, MIDI velocity and confirmed bytes exactly. DAWproject beat input allows 0.5 × 10⁻¹⁸ beat error and the normalized velocity multiplied by 127 must be within 10⁻¹² of its integer step. Compare lyric text after decoding. No acoustic tolerance or playback claim.

| Windows x64 installed candidate | Checked outcome |
|---|---|
| DAWproject out and back | 3 tracks, 24 notes, 960 → 480 PPQ, 96 BPM, 3840 ticks, velocity 92 |
| SVP 100 | lead, 8 notes, first pitch 62, native blick times |
| VSQX 4 | upper and lower, 16 notes, first pitches 65 and 50, note times relative to premeasure |
| USTX 0.6 | all three, 24 notes, first pitches 62, 65 and 50, part offsets included |
| C++20 | Exact preview and acceptance on all five routes, cancellation and rejection of SVP 113 |
| Worker tests | Eight tests with optional codecs enabled, including malformed input, clock changes, stale bytes, changed selection, unsupported options, one-tick boundary and simulated engine failure |

For a source checkout with the candidate installed, run `python examples/sdk/conversion-host/check_installed.py ./client.exe` and `python sdk/python/tests/test_conversion_worker.py` with `OSTF_RUN_VOCAL_WORKER=1`. To also validate the worker archive against both XSDs, install lxml in the test environment and set `OSTF_DAWPROJECT_XSD` to the directory containing `Project.xsd` and `MetaData.xsd` linked from the [existing example](../note-exchange.md). The Windows check used lxml 6.1.1. The [1.1.28 CLI comparison](../check_dawproject_cli.py) used a local wheel from the tagged source, including both DAWproject XSD checks and [six vocal round trips](../check_vocal_cli.py). These are separate from host acceptance. Next verify the host's fallback routing, cancellation, unchanged open project on failure, editor import and macOS arm64.

<a id="score-daw"></a>
## score-daw-v1

### [Note loops · 音符の繰り返し · Bucles de notas · 音符循环](check_daw_note_loops.py)

<a id="daw-loop-window"></a>
#### DAWproject · Intro before a loop · 反復前の先行音 · Entrada antes del bucle · 循环前的引子

- 日本語　先行音があるときは、書き出すクリップの左端だけを広げ、反復の開始位置は元のままにします。取り込んだ後で反復を復元する場合は、出力バイト列と開始位置・周期の対応表を一緒に保持してください。
- English · A pickup extends the exported clip to the left without moving the loop. Keep the returned bytes with the verified start and period map to restore the loop.
- Español · La anacrusa adelanta el inicio del clip sin mover el bucle. Guarde los bytes devueltos junto con el mapa de inicios y períodos para restaurarlo.
- 中文　提前音使片段左边界提前，循环起点保持不变。请同时保存返回的字节和已核对的起点与周期映射，以便恢复循环。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_daw_pickup_loop`
with the [mixed fixture](check_production_daw.py) using `fixture(pickup=True)`.
At 960 PPQ, clip c01 begins at tick 3840. Export via `--production-daw --note-loop c01 960`.
The output clip begins at 3360 and repeats the half-open interval [0.5, 1.5)
in local beats. The pickup sounds once. The table shows absolute song ticks.

| Event | Source | After two DAWproject 1.0 ↔ OSTFP 2.0 passes |
|---|---|---|
| Pickup | 3360 | 3360 |
| Repeated attacks | 4080, 5040, 6000 | 4080, 5040, 6000 |

For production import use `--resolve-note-loops --ppq 960`. With
`noteLoopWindows` on both routes, pass the resulting
`report.noteLoopWindowSnapshot` unchanged as `options.noteLoopSnapshot`
or `--note-loop-snapshot JSON`. The generated clip ID maps to
`{"startTick":480,"periodTicks":960}`. Keep the latest snapshot after each
import. Without the map, notes stay expanded. The original clip boundary is not restored.

<a id="local-seconds-automation"></a>
#### Clip automation · クリップ内のオートメーション · Automatización del clip · 片段内自动化

- 日本語　秒単位のパンと音量を、クリップの配置ごとにトラックの制御点に変換します。テンポの変化をまたぐ直線には制御点を追加します。共有編集には展開前の原本を残してください。
- English · Each clip placement maps local pan and gain to track points. Linear ramps gain a point at interior tempo changes. Preserve the original for linked edits.
- Español · Cada posición convierte el panorama y el volumen locales en puntos de pista. Las rampas lineales añaden un punto en cada cambio de tempo interior. Conserve el original para editar las copias juntas.
- 中文　逐次将片段的声像和增益转换为轨道控制点。线性变化跨越变速位置时会补点。保留原件以便联动编辑。

Check `localSecondsAutomation`. Add `--resolve-lane-automation` to the [production import options](#seconds-automation).
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_local_seconds_automation Worker.test_local_seconds_passes`.
The [local_seconds_fixture](check_production_daw.py) places the same two curves at beats 2 and 5. At 960 PPQ the tempo changes at beat 3 from 120 to 87.5 BPM.
The linear case reports two local curves, four windows and two inserted points. The hold case omits the inserted row.

| Local seconds | First tick | Second tick | Pan | Gain (dB) |
|---|---|---|---|---|
| 0 | 1920 | 4800 | −0.25 | −6 |
| 0.5 (inserted) | 2880 | — | 0.25 | −10 |
| 0.75 | 3230 | 5850 | 0.5 | −12 |
| 1 | 3580 | 6200 | −0.25 | −6 |

Review `AUTOMATION_SECONDS_RESOLVED` before accepting. Export writes track points in beats. Use `arrangement@1` without timing resolution to preserve shared clip editing.

<a id="seconds-automation"></a>
#### Automation in seconds · 秒単位のオートメーション · Automatización en segundos · 秒单位自动化

- 日本語　音量とパンの直線変化がテンポ変更をまたぐときは、変更位置に制御点を補います。値を保持する区間では追加しません。秒指定を残すには原本か、時間を展開していない編曲データを保管します。
- English · A linear gain or pan ramp gains a point at each interior tempo change. Held values need no extra points. Keep the original or unresolved arrangement for editing in seconds.
- Español · Las rampas de volumen o panorama añaden un punto en cada cambio de tempo interior. Los valores sostenidos no lo necesitan. Conserve el original para editar en segundos.
- 中文　音量或声像线性变化跨越速度变化时，在变速处补点。保持值的区间无需补点。保留原件可继续按秒编辑。

Check `secondsAutomation` on DAWproject 1.0 import. Use `--production-daw --resolve-clip-timing --gain-automation --ppq 960` for OSTFP 1.2 or 2.0 and `--production-daw --gain-automation` for export.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_seconds_automation Worker.test_seconds_automation_guards Worker.test_seconds_automation_routing`.
[seconds_automation_fixture](check_production_daw.py) changes from 120 to 87.5 BPM at 1.5 s.
The linear case reports two inserted points. Both explicit Points seconds and inherited lane seconds produce the same values.

| Seconds | Tick | Pan | Gain (dB) |
|---|---|---|---|
| 0.5 | 960 | −0.75 | −12 |
| 1.5 | 2880 | 0 | −6 |
| 2.5 | 4280 | +0.75 | 0 |

Review `AUTOMATION_SECONDS_RESOLVED` before accepting. Re-export uses beat positions.
The hold case contains only the first and last rows. For local curves see [clip automation](#local-seconds-automation).

<a id="mixed-note-layout"></a>
#### Notes and automation in one child lane · 子レーンの音符と制御曲線 · Notas y curvas en un subgrupo · 子轨音符与曲线

- 日本語　音符クリップ一覧の位置と曲線の順序を保存します。音符はOSTFPから生成します。複数の一覧は下記の照合条件を確認してください。
- English · Restore one inline note list in its original order among curves. Notes come from OSTFP. See the matching rules for multiple lists.
- Español · Se conserva la posición de una lista de clips entre las curvas. Las notas proceden del OSTFP. Consulte los criterios para varias listas.
- 中文　恢复单个音符片段列表与曲线的原有顺序。音符来自 OSTFP。多个列表的匹配规则见下文。

Check `mixedNoteEnvelopeLayouts` and use the [note envelope options](#note-envelope-layout).
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_mixed_note_envelope_layouts Worker.test_mixed_note_envelope_guards`.
For `mixed_note_envelope_fixture(nested=True, last=True)` the child lane is `phraseControls / phraseContent`.

| Source order | Snapshot | Output clock |
|---|---|---|
| Pan | Points | 0.5 → 2.5 s |
| Volume | Points | 0.5 → 2.5 s |
| Clips | NoteGroup | beats |

`NoteGroup` is an empty snapshot marker. It never enters project.xml.
A duplicate or populated marker returns `LAYOUT_ENVELOPE`. With unmatched clip lists,
keep the source for editing when `LAYOUT_UNAVAILABLE` reports flattening.

<a id="branched-note-layout"></a>
#### Sibling references · 音符参照の分岐 · Referencias hermanas · 同级引用

- 日本語　同じ親の子クリップから、同じ音符群や別トラックの音符群を参照できます。各枝の末端は音符参照で、少なくとも1度は親の再生範囲に入る必要があります。共有元は全音符を保持してください。
- English · Siblings can share one source or reference notes on different tracks. Each branch must end in a reference reached during playback. Keep each source intact.
- Español · Los clips hermanos pueden compartir una fuente o enlazar notas de distintas pistas. Cada rama debe terminar en una referencia alcanzada durante la reproducción. Conserve las fuentes completas.
- 中文　同级片段可共享音符源，也可引用其他轨道的音符。各分支末端必须是播放范围内可到达的引用。请保留完整音符源。

Check `branchedNoteReferences` and use the [shared note options](#linked-note-layout).
Return the full snapshot to the same worker. A branch contains placements and source bindings only.
For `branched_note_fixture(window="loop")` the reference count stays constant as the playback expands.

| mode | Generated clips | Restored references |
|---|---:|---:|
| plain | 6 | 2 |
| trim | 6 | 2 |
| loop | 7 | 2 |

An unreachable leaf can produce `LAYOUT_UNAVAILABLE` during import or `LAYOUT_NOTE_BRANCH` on export.
A changed playback sequence returns `LAYOUT_NOTE_REPLAY`. For inline siblings see [mixed notes](#mixed-reference-branches).
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_branched_note_layouts Worker.test_uneven_note_branches Worker.test_branched_note_guards`.

<a id="mixed-reference-branches"></a>
#### Mixed notes · 直書きと参照の混在 · Notas mixtas · 混合音符

- 日本語　共有フレーズと直接書いた音符を同じ親クリップに配置できます。親が再生範囲を制限する場合は下の表を参照してください。
- English · Place shared phrases alongside inline notes. See the table below for trimmed parents.
- Español · Combine frases compartidas y notas propias. Consulte la tabla para los recortes.
- 中文　共享乐句和内嵌音符可共用父片段。裁剪时请参阅下表。

Check `mixedReferenceBranches` on DAWproject 1.0 import to OSTFP 1.2 or 2.0.
Use the [shared note options](#linked-note-layout) and return the snapshot unchanged.
Use `Notes` with no attributes or only `timeUnit="beats"`. For clip cursors see [child clip windows](#inline-note-windows). For a complete pass the snapshot stores an
`InlineNotes` visit index. It is never written into DAWproject XML.

| mixed_branch_fixture | Expanded visits | Restored reference clips |
|---|---:|---:|
| default | 2 | 1 |
| window="loop", mode="loop" | 7 | 1 |
| window="head" | partial inline clip | LAYOUT_UNAVAILABLE |

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_mixed_reference_branches Worker.test_mixed_reference_guards`.

<a id="partial-note-visits"></a>
#### Partial visits · 部分再生からの復元 · Pasadas parciales · 部分播放

- 日本語　`partialInlineVisits` が有効なら、全音符がそれぞれ一度でも最初から最後まで再生されれば、別々の回から元の位置に戻せます。常に途中で切れる音符や一度も鳴らない音符がある場合は原本を保持してください。
- English · With `partialInlineVisits`, recover each complete gate from its first intact occurrence. Keep the original if a note is always cut or never reached.
- Español · Con `partialInlineVisits` se recupera cada nota de su primera pasada completa. Conserve el original si alguna nota siempre queda cortada u oculta.
- 中文　启用 `partialInlineVisits` 后，从各音符首次完整播放的位置恢复音符。若有音符始终被截断或隐藏，请保留原件。

Use the [mixed note options](#mixed-reference-branches). Keep the snapshot unchanged.
`partial_note_fixture()` plays the later note first. The worker reads both gates from OSTFP.
Offsets and positions are in beats. Visits and ordinals start at zero.

| Original onset · 元の位置 · Inicio · 起点 | Visit · 再生回 · Pasada · 播放次序 | Local onset | Offset | Duration |
|---:|---:|---:|---:|---:|
| 0.125 | 3 | 0.125 | 0 | 0.25 |
| 0.625 | 1 | 0.125 | 0.5 | 0.25 |

A missing intact gate produces `LAYOUT_UNAVAILABLE`. A repeated selection produces
`LAYOUT_NOTE_POSITION`. The worker checks the reconstructed selections and lane playback
before returning bytes. Run `python sdk/python/tests/test_conversion_worker.py Worker.test_partial_note_visits Worker.test_partial_note_guards`.

<a id="inline-note-windows"></a>
#### Child clip windows · 子クリップの再生範囲 · Intervalos de clips hijos · 子片段播放范围

- 日本語　同じ親に参照と直書きの音符がある場合、子の再生開始・終了位置とループを保持します。長さを省略した場合は終了位置と開始位置の差で再生し、書き戻しでも長さを省略します。既定では親の範囲を適用する前に、子の初回再生範囲に全音符が収まる必要があります。
- English · Keep the local start, stop and loop of an inline clip beside a reference. An omitted duration plays for stop minus start and remains omitted on export. By default every gate must fit in the first child pass before parent clipping.
- Español · Junto a una referencia se conservan el inicio, el fin y el bucle del clip local. Si falta la duración se usa la diferencia entre fin e inicio y se omite al exportar. Por defecto, todas las notas deben caber en la primera pasada del hijo antes del recorte del padre.
- 中文　与引用并列的内嵌片段可保留播放起止位置及循环。省略时长时按终点减起点播放，导出时仍省略时长。默认情况下，在父片段裁剪之前，所有音符须完整落在子片段的第一次播放范围内。

Check `inlineNoteWindows` on the import route. Use the [mixed note options](#mixed-reference-branches)
and return the original snapshot. The [partial visit rule](#partial-note-visits) also applies.
For `inline_window_fixture` the two gates start at 2.125 and 2.625 beats and last 0.25 beats.

| window | playStart | playStop | duration | loopStart / loopEnd | Expanded branch visits |
|---|---:|---:|---:|---|---:|
| bounded | 2 | 2.875 | 1 | — | 2 |
| split-derived | 2 | 3 | — | — | 4 |
| split-loop | 2 | 2.875 | 2 | 2 / 3 | 4 |

When a child window cuts or hides a gate, retain the original on `LAYOUT_UNAVAILABLE`.
A changed window that cuts a restored note returns `LAYOUT_NOTE_REPLAY`.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_inline_note_windows Worker.test_inline_note_window_guards`.

<a id="split-branch-windows"></a>
#### Separate passes · 反復ごとに分割 · Separar pasadas · 按循环分割

- 日本語　同じ親に共有参照を含む複数の音符クリップがあるとき、子のループを一回ずつ編集できます。ループしない子は再生終了位置で切り、親の範囲と重ならない回は作りません。無音の末尾を残したい場合は既定の設定を使ってください。
- English · Edit each child loop pass separately in a note branch containing a reference. A non-looping child ends at its playback stop. Disjoint visits are omitted. Keep the default to preserve silent tails.
- Español · Edite cada vuelta por separado en una rama de notas con referencia. Los hijos sin bucle se cortan al final de la reproducción. Se omiten las pasadas fuera del intervalo. Para mantener el silencio final use la configuración predeterminada.
- 中文　当同一父片段下的多个音符片段包含引用时，可逐次编辑子片段循环。非循环子片段在播放终点截断，不生成与父范围无交集的片段。若需保留尾部静音，请使用默认设置。

Check the import route's `options` for `splitBranchNoteWindows`. Pass these options to the worker for DAWproject 1.0 → OSTFP 1.2 or 2.0.

```json
{"profile":"production-daw-v1","ppq":960,"resolveClipTiming":true,"resolveNotes":true,"splitBranchNoteWindows":true}
```

For the C++20 demo use `--production-daw --ppq 960 --resolve-clip-timing --resolve-notes --split-branch-note-windows`.
Return the unchanged `audioLayoutSnapshot` on export. The worker checks the same boundaries during replay.
Use the original path on `LAYOUT_NOTE_BRANCH` when no eligible branch exists or the mapping is incomplete.
Rendering is excluded. The switch only affects captured beat-based reference branches.

| inline_window_fixture | Default clips | Split clips | Start and length in ticks at 960 PPQ |
|---|---:|---:|---|
| bounded | 2 | 2 | 2880 + 120, 2880 + 720 |
| split | 4 | 3 | 2880 + 360, 3360 + 720, 3840 + 480 |
| loop | 2 | 3 | 3840 + 720, 4320 + 960, 5280 + 960 |

Counts refer to the branch. Read `report.splitBranchNoteWindows.leaves` and `.clips` for the source and expanded totals.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_split_branch_note_windows Worker.test_split_branch_window_guards`.

<a id="standalone-note-windows"></a>
#### Independent clips · 単独クリップ · Clips independientes · 独立片段

- 日本語　共有参照を使わないクリップのループを一回ずつ編集できます。再生位置を指定した単独クリップと、親にまとめた音符クリップが対象です。書き戻しには変換時のスナップショットをそのまま使います。末尾の無音を保ちたい場合は既定の設定を使ってください。
- English · Edit individual passes of a local loop. Use a direct clip with playback cursors or nested note clips without references. Return the unchanged snapshot when exporting. Keep the default to retain silent tails.
- Español · Edite cada vuelta de un clip local con posiciones de reproducción o de clips anidados sin referencias. Devuelva la instantánea sin cambios al exportar. La opción predeterminada conserva el silencio final.
- 中文　可逐次编辑本地循环，适用于指定播放位置的独立片段或无引用的嵌套音符片段。导出时原样返回快照。若需保留尾部静音，请使用默认设置。

Check for `splitInlineNoteWindows` in the DAWproject 1.0 → OSTFP 1.2 or 2.0 route options.
Use the [separate passes example](#split-branch-windows) with the following options.

```json
{"profile":"production-daw-v1","ppq":960,"resolveClipTiming":true,"resolveNotes":true,"splitInlineNoteWindows":true}
```

For the C++20 demo use `--production-daw --ppq 960 --resolve-clip-timing --resolve-notes --split-inline-note-windows`.
Add `splitBranchNoteWindows` only to split shared branches too. Each selected category requires an eligible
tree. See [nested sources](#nested-shared-sources) for a parent containing both categories. Keep the original on `LAYOUT_NOTE_BRANCH`. Use beat notes with complete gates in at least one [eligible pass](#later-note-loop-visits). Direct placements in seconds require explicit beat content. The unchanged `audioLayoutSnapshot`
binds restoration to the imported package and is limited to 16,384 bytes.

| standalone_note_fixture | Local leaves | Expanded local clips | Restored references |
|---|---:|---:|---:|
| window="bounded" | 1 | 1 | 0 |
| window="loop" | 1 | 2 | 0 |
| window="split", nested=True | 1 | 2 | 0 |

Read `report.splitInlineNoteWindows.leaves` and `.clips`. Run `python sdk/python/tests/test_conversion_worker.py Worker.test_standalone_note_windows Worker.test_standalone_and_shared_windows`.

<a id="later-note-loop-visits"></a>
#### Later loop passes · 後の周回から音符を復元 · Vueltas posteriores · 后续循环

- 日本語　ループの途中から再生し、最初の音符が短くなっても、次の周回に音符全体が残っていれば元の位置と長さに戻せます。親の再生範囲を適用した後、各音符が少なくとも一度は最初から最後まで鳴る必要があります。別々の周回の断片は結合しません。
- English · Enter a loop partway through a note and recover its full gate from a later pass. Each note must play in full at least once after parent clipping. Separate fragments are never joined.
- Español · Al empezar dentro de una nota, se recupera su duración completa de una vuelta posterior. Cada nota debe sonar completa al menos una vez tras el recorte del padre. No se unen fragmentos.
- 中文　若从音符中途开始循环，可从后续循环恢复完整音符。父片段裁剪后，每个音符至少须完整播放一次。不会拼接不同轮次的片段。

Check the import capability `laterNoteLoopVisits`. Use [splitInlineNoteWindows](#standalone-note-windows)
for local notes or [splitBranchNoteWindows](#split-branch-windows) for a clip beside a shared reference.
Return the unchanged snapshot to the same worker. A start beyond the loop end wraps for playback.
Export keeps the original start. Retain the original on `LAYOUT_NOTE_BRANCH`.

`later_visit_fixture(start="2.25", length="1.125")` uses the loop [2, 3) at 960 PPQ.
The first note starts at beat 2.125 and lasts 240 ticks. The second starts at 2.625.

| Note · 音符 · Nota · 音符 | First pass (ticks) | Second pass (ticks) | Restored duration (ticks) |
|---|---:|---:|---:|
| 1 | 120 | 240 | 240 |
| 2 | 240 | 0 | 240 |

At 1079 ticks instead of 1080, the first note has no complete visit.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_later_note_loop_visits Worker.test_later_note_loop_guards`.

<a id="shared-note-loop-sources"></a>
#### Looping sources · 共有元のループ · Fuentes en bucle · 共享源循环

- 日本語　共有元をループ再生し、同じ音符群を別トラックから異なる範囲で参照できます。共有元は直接配置し、各音符が少なくとも一度は共有元で最初から最後まで鳴る必要があります。元のスナップショットと未変更の OSTFP を使って書き戻すと、音符群は一つに戻ります。
- English · Loop a directly placed phrase and reference its notes from another track with a different playback window. Each gate must play in full at least once in the source. Export the unchanged OSTFP with its original snapshot to restore one shared group.
- Español · Repita una frase colocada directamente y use sus notas en otra pista con otro intervalo. Cada nota debe sonar completa al menos una vez en la fuente. Exporte el OSTFP sin cambios con su instantánea original para recuperar un solo grupo compartido.
- 中文　可循环播放直接放置的乐句，并在另一轨道以不同区间引用其音符。每个音符须在源片段中至少完整播放一次。使用未修改的 OSTFP 和原始快照导出，即可恢复同一组共享音符。

Check `sharedNoteLoopSources` on the DAWproject 1.0 → OSTFP 1.2 or 2.0 import route.
Use `splitInlineNoteWindows` for the source and add `splitBranchNoteWindows` for its references.

```json
{"profile":"production-daw-v1","ppq":960,"resolveClipTiming":true,"resolveNotes":true,"splitInlineNoteWindows":true,"splitBranchNoteWindows":true}
```

For the C++20 demo use `--production-daw --ppq 960 --resolve-clip-timing --resolve-notes --split-inline-note-windows --split-branch-note-windows`.
Return the unchanged `audioLayoutSnapshot`. A `sourceId` row identifies a single shared source.
The worker checks all placements against their expanded playback before returning bytes.

| shared_loop_fixture | Source visits | Reference visits | Restored references |
|---|---:|---:|---:|
| start="0", mode="plain" | 2 | 1 | 1 |
| start="1.5", mode="trim" | 3 | 1 | 1 |
| start="1.5", mode="loop" | 3 | 3 | 1 |

On `LAYOUT_NOTE_BRANCH` or `LAYOUT_NOTE_CONFLICT`, retain the original.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_shared_note_loop_sources Worker.test_shared_note_loop_guards`.

<a id="nested-shared-lanes"></a>
#### Beat lanes inside clips · クリップ内のレーン · Carriles dentro de clips · 片段内的轨道容器

- 日本語　同じ親の別レーンにある音符群を他のトラックから参照しても、元のレーン順と参照先を復元します。子は親のトラックを継承し、拍単位で配置してください。親と同じトラックの明示指定も復元します。一部またはすべての音符を別の音符トラックに振り分けても、中間スコアと再出力でクリップの読込順を保ちます。
- English · Separate beat lanes keep their order and shared note IDs even when referenced from another track. Children may inherit or explicitly name the owner. Routing some or all visits to a populated note track preserves encounter order in the intermediate score and on export.
- Español · Los carriles en pulsos conservan su orden y los identificadores de notas aunque otra pista los use. Los hijos pueden heredar o nombrar la misma pista. Al enviar parte o todas las notas a otra pista con notas, se conserva el orden de lectura en la partitura intermedia y al exportar.
- 中文　按拍排列的子容器可保留顺序与共享音符标识，其他音轨也可引用。子容器可继承或显式指定同一音轨，将部分或全部音符分配到已有音符的另一音轨时，中间文件和导出文件均保留读取顺序。

Check `nestedSharedNoteLanes` on the DAWproject 1.0 production import route before using
the [nested source options](#nested-shared-sources). Each `Clip` may contain one nonempty
`Lanes` grouping nonempty `Lanes` or `Clips`. The groups accept optional `timeUnit="beats"`. Check `explicitOwnerNoteTracks` before
using explicit `track` attributes on these groups. For example, `lane_source_fixture(explicit=True,
pair=True, cross=True)` uses two sources on the same owner and references from a second track.
A group naming `customOwner` can bind to `strip1` in the opaque snapshot and become `track1`
when the writer regenerates IDs. Leave absent attributes absent. Check `routedNoteWindows` for the following case.

With `routed_note_fixture(cross=True, mode="trim")`, use both split options and keep
`audioLayoutSnapshot` unchanged. Three visits remain on the parent and three precede
the four local clips on the destination. With `fully=True`, all six precede those clips.
Check `routedArrangementOrder` and `fullyRoutedNoteWindows` on the import route.
Older snapshots without `arrangementOrder` still replay local clips first.

Check `adjacentRoutedNoteWindows` before using `adjacent_routed_fixture(cross=True)`.

- 日本語　すべての音符を別トラックに送る親クリップが連続しても、元の順番と参照先を復元します。スナップショットは変更せずに渡してください。
- English · Consecutive parents routing all notes to another track retain order and references. Return the snapshot unchanged.
- Español · Los clips padre consecutivos que envían todas sus notas a otra pista conservan el orden y las referencias. Devuelva la instantánea sin cambios.
- 中文　连续的父片段将全部音符发送到另一音轨时保留顺序和引用。请原样传回快照。

The opaque snapshot records destination ranges and lane order. For a fully routed parent
before local clip index `j`, the binding is `-1-j-gapOffset`. The optional `gapOffset`
counts earlier fully routed parents on that strip. Two parents before the first clip
use targets `-1` and `-2` and offsets zero (omitted) and one. Earlier snapshots with
only distinct gaps still decode without offsets. The snapshot cannot supply note events.
The 16 KiB limit still applies. Keep the original on audio targets, invalid positions
(`LAYOUT_NOTE_POSITION`) or failed replay. The playback window diagram still applies
because the gate times do not change.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_routed_note_windows Worker.test_fully_routed_note_windows Worker.test_adjacent_routed_note_windows Worker.test_routed_note_guards`
for 288 cases plus three consecutive parents and malformed snapshot checks.

<a id="empty-note-destinations"></a>
#### Empty note tracks · 空の音符トラック · Pistas de notas vacías · 空音符轨

- 日本語　親クリップの音符を2つのトラックに送ります。振り分け先のトラックにレーンがない場合、空のレーンがある場合、空のクリップ一覧がある場合を区別して書き戻します。
- English · Send the parent's notes to two tracks. Export distinguishes an absent arrangement lane, an empty lane and an empty clip list.
- Español · Envíe las notas del clip padre a dos pistas. La exportación distingue un carril ausente, uno vacío y una lista de clips vacía.
- 中文　将父片段的音符分配到两条音轨。导出时区分没有编排容器、空容器和空片段列表。

Check `emptyNoteDestinations` on the DAWproject 1.0 production import route. Use the
[split options](#nested-shared-lanes) and the unchanged snapshot. With
`multi_route_fixture(destination="absent")`, both note tracks exist in `Structure`.
The third track receives the second note group during import. On export it keeps
its track definition and receives the notes through the parent again.

The snapshot records `routeLanes` by strip ID only for missing lanes (`absent`) and
plain empty lanes (`empty`). A lane with an empty `Clips` list retains that list.
No track is inferred from a missing ID. Keep the original on `LAYOUT_NOTE_POSITION`
or `LAYOUT_NOTE_CONFLICT`. The latter prevents removal of local clips or automation.
The playback window diagram still applies because the gate times do not change.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_multiple_note_destinations Worker.test_empty_note_destination_guards`
for 192 round trips with OSTFP 1.2 and 2.0 and invalid snapshot cases.

<a id="note-destination-layouts"></a>
#### Automation on destination tracks · 振り分け先のオートメーション · Automatización de destino · 目标音轨自动化

- 日本語　振り分け先にパンや音量の変化だけがある場合は、空のクリップ一覧を追加しません。2つの音符グループの間にカーブがある場合も順番を保ちます。音量は入出力の両方で `gainAutomation` を有効にしてください。
- English · Keep curve-only destinations free of empty clip lists. Preserve curves between two local note groups. Enable `gainAutomation` in both directions for volume.
- Español · Las pistas con solo curvas se conservan sin listas de clips vacías. Se respeta el orden de las curvas entre dos grupos de notas. Active `gainAutomation` en ambos sentidos para el volumen.
- 中文　仅有自动化曲线的目标音轨不会增加空片段列表。两个音符组之间的曲线保持原顺序。音量曲线需在导入和导出时均启用 `gainAutomation`。

Check `noteDestinationLayouts` on the DAWproject 1.0 production import route.
Use the [split settings](#nested-shared-lanes), enable `resolveLaneAutomation` on import
and `gainAutomation` in both directions. Pass the unchanged `audioLayoutSnapshot` on export.
In `curve_route_fixture(destination="mixed", before=True)`, two local note clips precede
incoming notes. During export the worker checks each group's size and digest against
the score, then puts pan and volume between the original groups. It stores no note
events in `routeGroups`. The snapshot limit remains 16 KiB.

Use direct nonempty beat groups containing plain notes and linear pan or dB volume.
Keep the original on `LAYOUT_NOTE_GROUP` or `LAYOUT_NOTE_CONFLICT`. The timing diagrams
still apply because these changes affect placement and grouping only.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_note_destination_layouts Worker.test_note_destination_layout_guards`
for 192 cases and invalid snapshots.

<a id="nested-note-destinations"></a>
#### Nested destination lanes · 振り分け先の子レーン · Carriles de destino anidados · 目标音轨子容器

- 日本語　振り分け先の子レーンにある音符グループとパン・音量のカーブを元の位置に戻します。他のトラックから届く音符は、元からあるグループの音符数に含めません。
- English · Restore local note groups with their pan and volume curves in child lanes. Incoming clips from another track do not count towards local group sizes.
- Español · Se restauran los grupos de notas y las curvas de panorama y volumen en los carriles secundarios. Los clips de otra pista no se cuentan como clips locales.
- 中文　恢复子容器中的音符组及声像和音量曲线。来自其他音轨的片段不计入本地分组。

Check `nestedNoteDestinationLayouts` on the DAWproject 1.0 production import route.
Use both split options and the [automation settings](#note-destination-layouts).
In `nested_destination_fixture(depth=2, separate=True, before=True)`, the destination
already has two clips in separate child lanes. Export first returns incoming clips
to their original parent and then checks both local groups against the score.
Keep the original on `LAYOUT_NOTE_GROUP` or `LAYOUT_ENVELOPE`. Pass the original
snapshot unchanged. The 16 KiB cap and playback window diagram still apply because
the grouping does not change the note gates.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_nested_note_destination_layouts Worker.test_nested_destination_guards`.
The tests cover one or two levels, shared or separate child lanes, linear pan and
dB volume, 96 round trips across OSTFP 1.2 and 2.0, and malformed snapshots.

<a id="local-clip-clocks"></a>

**Second-based clips · localNoteClipClocks**

Check `localNoteClipClocks` on both production routes. In the [empty clip example](#local-markers),
use `case.local_clip_clock_fixture(content="seconds", inherited=True)`.
Pass `resolveClipTiming=True, resolveNotes=True, projectId="clock-check"`
alongside `preserveEmptyClips=True` on import. Keep the snapshot intact on export.
Use a stable host project ID on reimport for byte comparison. The default ID derives
from the input bytes. Use a separate beat list for empty markers or set `inline=True` for a seconds list containing both notes and markers.
Check `mixedNoteClipClocks` on both routes before using
`case.local_clip_clock_fixture(content=("beats", "seconds"), inherited=True, inline=True)`.
An empty interval between the two clips inherits seconds and has no note clock.
The example below still shows the gate conversion for the second-based notes. Check `LAYOUT_UNAVAILABLE` before accepting the projection.

| 960 PPQ | Start | 120 → 87.5 BPM | End |
|---|---:|---:|---:|
| s | 1.25 | 1.5 | 2.1 |
| tick | 2400 | 2880 | 3720 |

- EN · With a fixed project ID, 256 round trips preserved the entire OSTFP package, including both marker placements.
- 日本語 · プロジェクトIDを固定し、空クリップを拍単位の別グループに置く場合と、秒指定の音符グループに含める場合の計256条件でOSTFP全体が一致しました。
- Español · Con un ID fijo y los clips vacíos separados o junto a las notas, los 256 casos conservaron el paquete OSTFP completo.
- 简体中文 · 固定工程 ID 后，空片段单独分组或与音符混排的 256 个测试均保留完整 OSTFP 字节。

- EN · The tempo-cut test maps each end of the note separately. A duration of 0.85 seconds spans 1320 ticks and returns to 0.85 seconds.
- 日本語 · 秒指定のクリップ内で音符に拍または秒を指定できます。テンポ変更をまたぐ試験では開始と終了を別々に換算し、0.85秒の音符が1320ティックを経て0.85秒に戻ります。
- Español · Las notas usan pulsos o segundos. Al convertir ambos extremos por separado, una nota de 0,85 segundos pasa por 1320 ticks y recupera su duración.
- 简体中文 · 秒单位片段中的音符可用拍或秒。变速测试分别换算起止位置，0.85 秒的音符转换为 1320 刻度后恢复原时长。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_local_clip_clocks Worker.test_local_clip_guards Worker.test_local_clip_tempo_cut
```

<a id="local-clocks"></a>

**Automation in seconds · localNoteCurveClocks**

Check `localNoteCurveClocks` on both production routes. In the [empty clip example](#local-markers)
use `case.local_curve_fixture(single=True, clock="inherited", gain=True)`,
`settings = dict(profile="production-daw-v1", gainAutomation=True)` and pass
`resolveClipTiming=True` alongside `preserveEmptyClips=True` on import only.
Expect two `restoredLocalNoteGroups`, four `restoredLocalNoteCurves` and six `restoredEmptyClips`.
Keep the original and the entire snapshot. The seconds warning still applies
to the OSTFP projection alone and to changes in point count or tick rounding.

| Pan | Start | Tempo change | End |
|---|---:|---:|---:|
| s | 0.25 | 1.5 | 2.7 |
| 960 PPQ | 480 | 2880 | 4560 |
| BPM | 120 | 87.5 | 87.5 |

- EN · In the boundary test, a linear pan ramp gains a point at the tempo change. Pan inherits seconds while the clips and gain explicitly use beats. Reimport preserves the session bytes.
- 日本語 · 境界試験ではパンはレーンの秒指定を継承し、音符と音量には拍を指定します。直線補間を保つためテンポ変更点に制御点が増え、再読込後のセッションはバイト単位で一致します。
- Español · En la prueba de cambio de tempo, el panorama hereda segundos y los clips y la ganancia usan pulsos. Se añade un punto para conservar la rampa lineal. La sesión reimportada conserva sus bytes.
- 简体中文 · 变速测试中声像继承秒单位，片段与增益明确使用拍。变速处增加一个控制点以保持线性变化，重新导入后会话字节一致。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_local_curve_clocks Worker.test_local_clock_guards Worker.test_local_seconds_tempo_boundary
```

<a id="local-curves"></a>

**Automation around beat lists · localNoteCurves**

Check `localNoteCurves` on both routes. In the [empty clip example](#local-markers),
replace the input with `case.local_curve_fixture(slot=1, gain=True)` and use
`settings = dict(profile="production-daw-v1", gainAutomation=True)`.
Check `result["report"]["restoredLocalNoteCurves"] == 4`.
Keep the session and snapshot together. A malformed position or a mismatch
with the available curves fails with `LAYOUT_NOTE_CURVE`.
The existing timing figure applies because moving a curve in XML sibling order
does not change its beat positions.

- EN · Two tracks each place normalized pan and decibel gain between two note lists. Use slot 0 or 2 to place both before or after the lists.
- 日本語 · 2トラックの各音符グループの間にパンと音量を配置します。拍単位でパンは正規化値、音量はdBです。位置を0か2にすると先頭か末尾に移ります。
- Español · En cada pista, el panorama normalizado y la ganancia en dB van entre dos grupos de notas. Use 0 o 2 para situarlos al principio o al final.
- 简体中文 · 每轨两组音符之间放置归一化声像和分贝增益曲线。用 0 或 2 可改到开头或末尾。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_local_note_curves Worker.test_local_curve_guards
```

<a id="local-groups"></a>

**Multiple beat lists · localNoteGroups**

Check `localNoteGroups` on both routes before using the example below.
Use `local_marker_fixture(count=3, both=True, grouped=True)` and check
`result["report"]["restoredLocalNoteGroups"] == 4` alongside the six empty clips.
Keep `preserveEmptyClips=True` even for groups without empty clips.
The snapshot stores each boundary as a child count and an explicit-unit flag.
Return it unchanged. Reject `LAYOUT_NOTE_GROUP` and review `LAYOUT_UNAVAILABLE`
if padding or unsupported lane contents prevent reconstruction.

- EN · Two direct beat lists per track retain their order and unit declarations. The existing timing figure applies because group boundaries do not move notes.
- 日本語 · 通常の音符トラックごとに拍単位の2組を復元し、順序と単位指定の有無を保ちます。音符の位置は変わりません。
- Español · Se conservan el orden y las unidades de dos grupos en pulsos por pista sin mover las notas.
- 简体中文 · 每条普通音符轨恢复两组以拍计时的片段，保留顺序和单位声明，音符位置不变。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_local_note_groups Worker.test_local_group_guards Worker.test_local_groups_without_markers
```

<a id="local-markers"></a>

**Empty clips on ordinary note tracks · localNoteMarkers**

Use `local_marker_fixture(count=3, both=True)` from `check_production_daw.py`.
Check `localNoteMarkers` on both routes. This in-memory example uses the
`convert` helper in `sdk/python/tests/test_conversion_worker.py`. Add
`examples/sdk/conversion-host` and `sdk/python/tests` to the Python import path.
No split or note reference options are required.

```python
import check_production_daw as case
from test_conversion_worker import convert, worker

data = case.local_marker_fixture(count=3, both=True)
settings = dict(profile="production-daw-v1")
target = "ostfp@2.0.0"
preview, package = convert(dict(source=worker.DAW, target=target,
    options=dict(settings, ppq=960, preserveEmptyClips=True)), data)
snapshot = preview["report"]["audioLayoutSnapshot"]
result, restored = convert(dict(source=target, target=worker.DAW,
    options=dict(settings, audioLayoutSnapshot=snapshot)), package)
assert result["report"]["restoredEmptyClips"] == 6
```

The host retains the original and checks warnings before acceptance.
`preserveEmptyClips` defaults to false. It covers direct beat lists with
inline notes on one or more tracks. A different track may use routed notes.
Do not enable region rendering. Return `noteMarkers` as part of the unchanged
snapshot, keeping its 16 KiB limit. A stale package returns `LAYOUT_SOURCE`.
Check `LAYOUT_UNAVAILABLE` for unsupported layouts or metadata loss.
The existing marker timing example still applies to these silent intervals.

- EN · Each track keeps three empty clips, including names and enable states. The report counts only the local markers.
- 日本語 · トラック間の参照がない通常の音符トラックでも、空クリップの位置、長さ、名前、有効・無効を保ちます。例では各トラック3個、計6個を復元します。復元数は通常トラック分です。
- Español · Cada pista conserva tres clips vacíos con nombre y estado. El informe cuenta los seis clips locales.
- 简体中文 · 普通音符轨道无需跨轨引用即可保留空片段的位置、时长、名称和启用状态。报告统计两条轨道共六个本地空片段。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_local_note_markers Worker.test_local_marker_guards Worker.test_local_and_routed_markers
```

<a id="repeated-tail"></a>

**Repeated empty clip names · routedNoteTailAttributeIndices**

Check `routedNoteTailAttributeIndices` on both production routes. Use
`repeated_marker_fixture(destination="seconds", depth=2, mode="loop",
group=True, seconds=True, parent_loop=True, forward=True, cross=True)`
with the [marker settings](#routed-markers). Return the unchanged snapshot.
If ordinary compression cannot fit the row, `tailAttributeIndices` selects
one entry per marker from a shared list of name and enable combinations.
Indices start at zero. The snapshot and inflation limits remain 16 KiB
and 64 KiB. Timing is unchanged. For the 24 labels below, the indexed
snapshot occupied 2572 bytes versus 150330 bytes for plain escaped JSON.

- EN · Two 1024-character names and three enable states (absent, true, false) give six combinations. Each occurs four times. If names still do not fit, check `LAYOUT_UNAVAILABLE` and keep the original.
- 日本語 · 1024文字の名前2種類と有効・無効・指定なしの3状態を組み合わせ、6種類を各4回使います。配置情報は150,330バイトから2,572バイトになりました。収まらない場合は警告を確認し、原本を保持してください。
- Español · Dos nombres de 1024 caracteres y tres estados forman seis combinaciones, cada una repetida cuatro veces. La captura pasó de 150330 a 2572 bytes. Conserve el original si aparece una advertencia.
- 简体中文 · 两个1024字符的名称与三种状态构成六种组合，各重复四次。布局信息从150330字节降至2572字节。出现警告时请保留原件。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_repeated_marker_attributes Worker.test_repeated_marker_guards Worker.test_routed_note_attribute_budget
```

<a id="compact-tail"></a>

**Long empty clip names · routedNoteTailAttributesZlib**

Check `routedNoteTailAttributesZlib` on both production routes before using
`routed_markers_fixture(named=True, long_names=True, destination="seconds",
depth=2, mode="loop", group=True, seconds=True, parent_loop=True, forward=True,
cross=True)` with [the marker settings](#routed-markers). Pass the snapshot
back unchanged. Its limit remains 16 KiB. If necessary, a reference row can
use `tailAttributesZlib` instead of `tailAttributes`. The payload is base64
of one zlib stream containing compact UTF-8 JSON. The total inflated payload
is limited to 64 KiB. Conflicting fields, invalid streams and excessive size
fail with `LAYOUT_TAIL_ATTRIBUTES`. No timing positions change.

- EN · Three repetitive 1024-character labels reduced the snapshot from 20527 to 2194 bytes in this example. Compression depends on the text.
- 日本語 · 同じ文字列を繰り返す1024文字の名前3個で、配置情報が20,527バイトから2,194バイトになりました。圧縮率は名前によって変わります。
- Español · Con tres nombres repetitivos de 1024 caracteres, la captura pasó de 20527 a 2194 bytes. La compresión depende del texto.
- 简体中文 · 三个各含1024个字符的重复名称使布局信息从20527字节降至2194字节。压缩率取决于文本。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_compact_routed_note_attributes Worker.test_compact_routed_note_guards Worker.test_routed_note_attribute_budget
```

<a id="routed-attributes"></a>

**Empty clip names and enable flags · routedNoteTailAttributes**

Use `routed_markers_fixture(named=True, destination="seconds", group=True, seconds=True)`
with [the same timing and split settings](#routed-markers). Require
`routedNoteTailAttributes` on the production import route. Return the unchanged
`audioLayoutSnapshot` to the matching export worker. If any marker carries
metadata, the default `tailAttributes` form has one object per marker in list order.
For repeated entries see [shared attributes](#repeated-tail). Only
`name` and `enable` are allowed. Incorrect counts, unknown fields or invalid
values fail with `LAYOUT_TAIL_ATTRIBUTES`. The timing table below still
applies because these clips contain no notes.

- EN · Preserve Unicode, absent and empty names and explicit enable flags. If the snapshot still exceeds 16 KiB after [compression](#compact-tail) the worker warns with `LAYOUT_UNAVAILABLE` and retries with enable flags, then placement alone. Keep the original file.
- 日本語 · 日本語の名前、名前の省略と空文字の違い、明示した有効・無効を保ちます。[圧縮](#compact-tail)後も配置情報が16 KiBを超えると警告を出し、名前を省いて有効・無効を残し、それでも収まらなければ配置だけで再試行します。原本を保持してください。
- Español · Se distinguen nombres omitidos y vacíos y se conserva el estado activo. Si tras la [compresión](#compact-tail) se superan 16 KiB, se avisa y se reintenta con los estados y después solo con las posiciones. Conserve el original.
- 简体中文 · 区分未设置的名称与空字符串，保留启用状态。[压缩](#compact-tail)后布局仍超过16 KiB时会发出警告，先保留启用状态重试，再仅保留位置重试。请保留原件。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_routed_note_tail_attributes Worker.test_routed_note_attribute_budget Worker.test_routed_note_marker_guards
```

<a id="routed-markers"></a>

**Multiple empty clips · routedNoteTailMarkers**

Use `routed_markers_fixture(destination="seconds", group=True, seconds=True)`
in `check_production_daw.py` with the [single marker settings](#routed-tail).
Select `destination="single"` to test generated end padding instead.
Require `routedNoteTailMarkers` before import and pass the unchanged
`audioLayoutSnapshot` (16 KiB maximum) to the matching export worker.
For multiple clips the worker stores `tailMarkers` in document order.
The existing timing example applies because no notes are added.

| Clip / クリップ / Clip / 片段 | Start tick / 開始 / Inicio / 开始 | Length / 長さ / Duración / 时长 |
| --- | ---: | ---: |
| 1 | 1200 | 480 |
| 2 | 6720 | 960 |
| 3 | 6240 | 240 |

- EN · Keep list order even when start times differ. At 960 PPQ these three empty clips occupy a separate beat list after a seconds list. See [names and enable flags](#routed-attributes). Off-grid starts can fail with `OFF_GRID`. Invalid positions fail with `LAYOUT_NOTE_POSITION`.
- 日本語 · 開始時刻順に並べ替えず、元のリスト順で復元します。960 PPQの例では秒単位のリストの後に拍単位の空クリップ3個が続きます。[名前と有効・無効](#routed-attributes)も保持します。ティックに合わない開始位置は拒否します。
- Español · Se conserva el orden original de los tres clips vacíos a 960 PPQ. La lista en pulsos sigue a la lista en segundos. Revise las advertencias si los clips tienen nombre.
- 简体中文 · 在960 PPQ下按原顺序恢复三个空片段。拍单位列表位于秒单位列表之后。若空片段带有名称，请检查布局警告。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_routed_note_tail_markers Worker.test_routed_note_marker_guards
```

<a id="routed-tail"></a>

**Empty clip on a routed source · routedNoteTailTicks**

Use the [seconds fixture](#nested-seconds) with `group=False, seconds=False`
or `group=True, seconds=True`. Check the import route for
`routedNoteTailTicks` and use the matching export worker. Save the original
`audioLayoutSnapshot` with its source digest. With both split options enabled,
one empty clip carrying only time and duration can be restored when another
track extends beyond it. For a beat list the marker retains its index. For
a seconds list it follows in a separate beat list. The timing example below
is unchanged because this clip contains no notes.

- EN · At 960 PPQ the marker starts at tick 6720 and lasts 960 ticks. The score ends at 10580. An invalid interval fails with `LAYOUT_NOTE_POSITION`. Older snapshots can still reorder generated padding.
- 日本語 · 960 PPQで開始6720、長さ960ティックの空クリップを、曲の終端10580ティックとは別に復元します。秒単位のリストでは直後の拍単位のリストに戻します。範囲外の指定は拒否します。
- Español · A 960 PPQ se recupera un clip vacío de 960 ticks desde el tick 6720 aunque la obra termine en 10580. Tras una lista en segundos se usa una lista en pulsos.
- 简体中文 · 在960 PPQ下恢复从6720开始、长960个时钟单位的空片段，乐曲终点仍为10580。秒单位列表后使用单独的拍单位列表。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_routed_note_tail_ticks Worker.test_nested_lane_seconds Worker.test_nested_source_tail_position
```

<a id="nested-seconds"></a>

**Child lane in seconds · nestedNoteSeconds**

Use `plain_destination_fixture(destination="seconds", depth=2)` in
`check_production_daw.py`. Require `nestedNoteSeconds` on the production
DAWproject import route. Use `resolveLaneAutomation`, `resolveClipTiming`,
`resolveNotes` and 960 PPQ. Enable both split options for the routed fixture
only. Return the original `audioLayoutSnapshot` on export. Scope is one
inline group inheriting seconds from its immediate lane, without local
curves, cut gates or loops. Positions are reconstructed from score ticks.
Conflicting units can return `NOTE_SECONDS_CLOCK`. See [empty end markers](#routed-tail) for
the separate beat list. Keep the source for fallback.

| Gate / 音符 / Nota / 音符 | Seconds / 秒 / Segundos / 秒 | Tick at 960 PPQ |
| --- | ---: | ---: |
| Start / 開始 / Inicio / 开始 | 0.5 | 960 |
| 120 → 87.5 BPM | 1.5 | 2880 |
| End / 終了 / Fin / 结束 | 2.0 | 3580 |

- EN · Map onset and release separately. The first note spans 2620 ticks.
- 日本語 · 子レーンの音符群1組が秒単位を継承する例です。テンポ変更をまたぐ音符は開始と終了を別々に換算し、長さは2620ティックになります。別トラックの[末尾の空クリップ](#routed-tail)も照合します。
- Español · Un grupo hereda segundos. Al convertir inicio y fin por separado, la nota dura 2620 ticks. Se comprueba el [clip vacío](#routed-tail).
- 简体中文 · 单组音符继承秒单位。起止时间分别换算，得到2620个时钟单位。同时核对[末尾空片段](#routed-tail)。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_nested_lane_seconds Worker.test_standalone_nested_seconds Worker.test_single_nested_note_guards
```

<a id="single-note-group"></a>

**One child group · singleNestedNoteGroup**

Use [the nested lane options](#plain-note-groups) with
`plain_destination_fixture(destination="single", depth=2)` or
`destination="explicit"` for an explicit beat clock. Require
`singleNestedNoteGroup` on import, even with only one group. Pass the
unchanged snapshot to export. The existing timing diagram applies because
incoming visits do not count toward the local group. A missing partition
fails with `LAYOUT_ENVELOPE`, a changed digest with `LAYOUT_NOTE_GROUP`.

- EN · Inspect the preview before saving. A child lane ID can cause `LAYOUT_UNAVAILABLE`. Keep the original for fallback. For inherited seconds see [nestedNoteSeconds](#nested-seconds).
- 日本語 · 子レーンに音符群が1つだけでも元の位置に戻せます。子レーンのIDなどで配置を保持できない場合は、プレビューの警告と対象位置を確認し、原本を残して従来の経路を使います。秒単位の継承は[専用の例](#nested-seconds)を参照してください。
- Español · Se recupera un solo grupo hijo. Revise la advertencia de ubicación si el carril tiene ID y conserve el original. Consulte [segundos heredados](#nested-seconds).
- 简体中文 · 可还原子轨中的单个音符组。子轨有标识时请检查预览中的布局警告和位置，保留原件。参见[继承秒单位](#nested-seconds)。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_single_nested_note_group Worker.test_single_nested_note_guards
```

<a id="plain-note-groups"></a>

**Nested notes without curves · nestedNoteGroupsWithoutAutomation**

Use `plain_destination_fixture(destination="siblings", depth=2)` from
`check_production_daw.py` with the [parent and child settings](#mixed-depth-groups).
Omit `gainAutomation` when there are no gain curves. Keep `resolveLaneAutomation`
for nested lane expansion. Check the import capability before passing the
unchanged `audioLayoutSnapshot` to the matching export worker. The existing
timing diagram applies because grouping leaves note positions unchanged.

- EN · Two beat groups can sit on sibling lanes or a parent and child. Reordering unequal partitions fails with `LAYOUT_NOTE_GROUP`. Empty branches or seconds in the layout fail with `LAYOUT_ENVELOPE`.
- 日本語 · カーブがなくても子レーンの展開を指定します。兄弟レーンまたは親子レーンにある拍単位の音符群を復元します。異なる音符群の入れ替えや空の枝、秒単位への変更は拒否します。
- Español · Active la expansión de carriles incluso sin curvas. Se recuperan dos grupos en pulsos en carriles hermanos o padre e hijo. Se rechazan el intercambio de grupos distintos, ramas vacías y segundos.
- 简体中文 · 即使没有曲线也须启用子轨展开。支持同级或父子轨道上的两组拍单位音符。拒绝调换不同分组、空分支和改用秒单位的布局。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_plain_destination_groups Worker.test_plain_destination_guards
```

<a id="mixed-depth-groups"></a>

**Parent and child note groups · mixedDepthNoteGroups**

Use the [nested destination options](#nested-note-destinations) with
`mixed_depth_fixture(direct_last=True, outer_curves=False)` in
`check_production_daw.py`. Require `mixedDepthNoteGroups` on the selected
production import route. Enable `resolveLaneAutomation`, `resolveNotes`,
`resolveClipTiming`, `splitBranchNoteWindows` and `splitInlineNoteWindows`
at 960 PPQ and `gainAutomation` both ways. Return the unchanged
`audioLayoutSnapshot` (16 KiB maximum). The timing diagram still applies.
Only the placement of groups changes. A mismatched partition must be rejected.

- EN · A beat group directly on the destination may precede or follow a child lane. Restore the original order, omitted beat units and linear pan and dB volume on the owning lane.
- 日本語 · 同じトラックの直下と子レーンに音符群があるとき、元の順序と拍単位の省略を保ち、直線補間のパンと音量（dB）を元のレーンに戻します。配置情報は編集せずに返してください。
- Español · Se conservan el orden de los grupos de notas del padre y del hijo, la unidad de pulsos implícita y las curvas lineales de panorama y volumen en dB en su carril original. Devuelva la captura sin cambios.
- 简体中文 · 保留父子轨道中音符组的顺序和省略的拍单位，将线性声像和音量（dB）曲线还原到原轨道。请原样传回布局快照。

```sh
python sdk/python/tests/test_conversion_worker.py Worker.test_mixed_depth_note_groups Worker.test_mixed_depth_guards
```

The outer placement may use seconds with beat content. If preview rejects the layout
(`LAYOUT_NOTE_BRANCH`) or the restored notes differ (`LAYOUT_NOTE_REPLAY`), keep the input.
Pass the unchanged snapshot back on export. The existing visit and gate diagrams still apply.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_nested_shared_lanes Worker.test_nested_lane_guards`.
The [fixture](check_production_daw.py) `lane_source_fixture(pair=True, cross=True)` places two
sources in separate lanes. The test compares lane order, references and reimported score and
session bytes across 96 combinations with OSTFP 1.2 and 2.0.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_explicit_owner_note_tracks Worker.test_owner_note_track_remap`
to repeat the matrix with explicit owners and check ID regeneration and rejection of another strip.

<a id="nested-shared-sources"></a>
#### Nested shared sources · 親クリップ内の共有元 · Fuentes compartidas anidadas · 嵌套共享源

- 日本語　親クリップに複数の音符群を置き、別のトラックから個別に参照できます。共有元の各音符は親の再生範囲内で少なくとも一度は最後まで鳴る必要があります。元のスナップショットと未変更の OSTFP を使って書き戻してください。
- English · Put multiple note groups in a parent clip and reference them separately from another track. Each note must play in full at least once within its parent. Export the unchanged OSTFP with the original snapshot.
- Español · Coloque varios grupos de notas en un clip padre y haga referencia a cada uno desde otra pista. Cada nota debe sonar completa al menos una vez dentro del padre. Exporte el OSTFP sin cambios con la instantánea original.
- 中文　父片段可包含多个音符组，另一轨道可分别引用它们。每个源音符须在父片段播放范围内至少完整播放一次。请使用原始快照和未修改的 OSTFP 导出。

Check `nestedSharedNoteSources` on the import route. Use both options from
[looping sources](#shared-note-loop-sources). Keep `audioLayoutSnapshot` opaque.

- 日本語　同じ親に共有元と参照先を置いた場合、分岐側の設定だけでも分割できます。両方の設定を使っても、同じ音符クリップを二重に数えません。
- English · For a source and reference inside the same parent, the branch option alone suffices. Selecting both options counts each clip once.
- Español · Si la fuente y la referencia tienen el mismo padre, basta con la opción de ramas. Al activar ambas opciones cada clip se cuenta una sola vez.
- 中文　共享源和引用位于同一父片段时，仅需启用分支选项。两项同时启用也不会重复计数。

For `nested_source_fixture(siblings=True)`, `splitBranchNoteWindows` counts the whole tree.
With no independent clips, `splitInlineNoteWindows` reports zero leaves and clips when selected.

`nested_source_fixture(pair=True, parent_loop=True)` restores two groups inside the same parent.
The source clip list may use seconds. Nested note content uses beats.

| Source · 共有元 · Fuente · 共享源 | Leaf index | Expanded source clips | Restored references |
|---|---:|---:|---:|
| sharedNotes | 0 | 4 | 1 |
| otherNotes | 1 | 4 | 1 |

The worker checks each source ID, placement and expanded playback before returning bytes.
On `LAYOUT_NOTE_POSITION`, `LAYOUT_NOTE_REPLAY` or `LAYOUT_NOTE_BRANCH`, keep the original.
A single regenerated empty end marker can retain its position among beat clips.
Its length follows the score duration. Arbitrary empty intervals are outside this check.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_nested_shared_sources Worker.test_nested_source_guards Worker.test_nested_source_tail_position Worker.test_shared_source_siblings`.

<a id="parent-note-windows"></a>
#### Parent playback · 親クリップの再生範囲 · Reproducción del contenedor · 父片段播放范围

- 日本語　親クリップで参照先の先頭や末尾を切り詰めたり、途中からループしたりできます。共有元は全音符を保持してください。書出時に隣のクリップまで含めて照合します。
- English · A parent can trim the beginning or end of a reference or start inside a loop. Keep the source intact. Export checks adjacent clips as well.
- Español · El contenedor puede recortar el principio o el final de la referencia o empezar dentro de un bucle. Mantenga la fuente completa. La exportación comprueba también los clips adyacentes.
- 中文　父片段可裁剪引用的开头或结尾，也可从循环内部开始播放。请保留完整音符源。导出时还会核对相邻片段。

Check `parentNoteWindows` and use the [shared note options](#linked-note-layout) with the same worker.
Keep the complete snapshot. The SDK counts the generated clips for each placement before saving the mapping.
For `placed_note_fixture(depth=1, mode="plain")` the referenced clip starts at local beat 1 and spans 3 beats.

| window | Parent playback in beats | Generated clips |
|---|---|---|
| head | Start at 1.75 | 1 |
| tail | End at 2.5 | 1 |
| loop | Start at 1.25, repeat 1 to 2.5 | 3 |

Replaying a changed number of clips can return `LAYOUT_NOTE_REPLAY`. Overlapping spans return `LAYOUT_NOTE_CONFLICT`.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_parent_note_windows Worker.test_parent_note_window_guards`.

<a id="placed-note-layout"></a>
#### Nested placements · 入れ子の参照配置 · Referencias anidadas · 嵌套引用

- 日本語　既定では共有元を直接配置し、参照側を入れ子にできます。外側のクリップ一覧が秒単位でも、内側の音符は拍単位を維持します。複数の子を持つ場合は音符参照の分岐を参照してください。
- English · By default, keep the complete source directly on a track. The reference may be nested. Outer lists can use seconds while inner notes stay in beats. See sibling references for parents with multiple children.
- Español · Por defecto, la fuente completa va directamente en la pista. La referencia puede estar anidada. La lista exterior admite segundos y las notas conservan los pulsos. Para varios hijos, consulte las referencias hermanas.
- 中文　默认将完整音符源直接放在轨道上，引用可以嵌套。外层列表可用秒，内部音符仍按拍计时。多个子片段请参阅同级引用。

Check `nestedNoteReferenceLayouts` and `secondsNoteReferenceLayouts` on the import route.
Use the [shared note options](#linked-note-layout) and keep the complete snapshot.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_placed_note_layouts Worker.test_linked_note_layouts`.
For `placed_note_fixture(depth=2, seconds=True)` the tempo changes from 120 to 87.5 BPM at beat 3.

| Placement | Start | Length |
|---|---|---|
| Outer clip | 1.5 s | ≈ 2.742857 s |
| Inner parent | 0 beats relative | 4 beats |
| Reference | 1 beat relative | 3 beats |

The reference starts at beat 4. Export replays the normalized lane and compares note gates and placement at session PPQ.
A shifted parent that changes playback returns `LAYOUT_NOTE_REPLAY`. Empty end markers remain on a separate beat list.
Keep the original for trimmed sources, inline notes never played in full or notes timed internally in seconds.

<a id="linked-note-layout"></a>
#### Shared notes · 音符の共有参照 · Notas compartidas · 共享音符

- 日本語　同じ音符を複数のクリップで共有し、別トラックからも参照できます。参照先で再生範囲やループを指定できます。共有元の音符がすべて残る場合に限ります。元のファイルも保管してください。
- English · Restore placements sharing one complete note source, including another track, playback offsets and loops. Keep the original file. A trimmed source cannot be recovered.
- Español · Se recuperan referencias a una fuente completa de notas, incluso desde otra pista, con recortes y bucles de reproducción. Conserve el original. No se recuperan fuentes recortadas.
- 中文　恢复对完整音符源的多处引用，包括跨轨、播放区间和循环。请保留原件。已裁剪的音符源无法恢复。

Check `sharedNoteReferences` for DAWproject 1.0 → OSTFP 1.2/2.0. Use
`--production-daw --resolve-clip-timing --resolve-notes --ppq 960` on import.
OSTFP contains expanded playback. Keep `report.audioLayoutSnapshot` beside its exact bytes.
For export use the same worker with `--production-daw --audio-layout-snapshot` and the compact JSON snapshot.
Check `restoredNoteReferences` before applying. The mapping contains no replacement note data.

| linked_note_fixture mode | Placement start (beats) | Source cursor (beats) | Loop (beats) |
|---|---|---|---|
| plain | 4 | 0 | — |
| trim | 4 | 1.25 → 2 | — |
| loop | 4 | 1.25 | 1.25 → 2.25 |

The loop runs to the placement end. The SDK compares note gates on the session tick grid and checks note attributes after expansion.
For a source inside a parent see [nested sources](#nested-shared-sources). For a repeated source see [looping sources](#shared-note-loop-sources). For parent clips and seconds see [nested placements](#placed-note-layout).
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_linked_note_layouts Worker.test_linked_note_guards`.

<a id="split-note-layout"></a>
#### Multiple note lists · 複数の音符群 · Varias listas de notas · 多组音符

- 日本語　同じ子レーン内や隣り合う子レーンの音符クリップ一覧を分けて復元します。拍単位の音符とクリップを順に照合し、末尾の空白区間も確認します。区切りが一致しないときは原本を残してください。
- English · Restore separate inline clip lists inside one child lane or across siblings. Match beat-based clips and notes in order, including a final empty interval. Keep the original if boundaries differ.
- Español · Se recuperan listas en un mismo subgrupo o en grupos hermanos. Se cotejan en orden los clips y las notas en pulsos, incluido el intervalo vacío final. Conserve el original si los límites difieren.
- 中文　恢复同一子轨或相邻子轨内的多个片段列表。按顺序核对以拍为单位的片段与音符，包括末尾空白区间。分界不符时请保留原件。

Check `multipleNoteGroupLayouts` and use the [note envelope options](#note-envelope-layout) with the same worker.
In `split_note_envelope_fixture(siblings=True)` the automation stays in the first child lane.

| Lane | Clip starts (beats) | Clip durations (beats) | Note keys |
|---|---|---|---|
| phraseControls | 0 | 3 | 60 |
| secondPhrase | 4, 7 | 3, 1 | 61, empty |

The SDK stores counts and digests in the empty placement slots. No notes are copied from the snapshot.
Only nested inline lists with notes are eligible. References, loop and trim cursors and track overrides are excluded.
Check `LAYOUT_UNAVAILABLE` before accepting a flattened import. A changed partition can return `LAYOUT_NOTE_GROUP` on export.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_split_note_envelope_layouts Worker.test_mixed_note_envelope_guards`.

<a id="note-envelope-layout"></a>
#### Note track envelopes · 音符トラックの制御曲線 · Curvas de pistas de notas · 音符轨曲线

- 日本語　音符トラック上で動かしたパンや音量を、別のトラックを制御する場合も元のレーンに戻します。秒指定は曲線側に残し、音符の拍位置を保ちます。音符クリップの一覧が1つなら、曲線と同じ子レーンに戻せます。
- English · Restore pan and volume on their source note track, including curves targeting another track. Seconds stay on the envelopes and notes retain their beat positions. One note clip list can share a child lane with curves.
- Español · Las curvas vuelven a la pista de notas de origen aunque controlen otra pista. Se conservan los segundos de las curvas y los pulsos de las notas. Una lista de clips de notas puede compartir el subgrupo con las curvas.
- 中文　声像和音量曲线回到原音符轨，也可控制其他轨道。曲线按秒计时，音符保持原拍位。单个音符片段列表可与曲线一起恢复到子组。

Check `noteEnvelopeLayouts` on the production import route. Use the [same options](#shared-automation-layout)
and return the complete `report.audioLayoutSnapshot` to the same worker even when `groups` is empty.
The optional `noteEnvelopes` map requires a single source lane per track. Keep the original OSTFP bytes.
Rendering and `linearizeMixedPan` disable capture. The combined snapshot limit is 16 KiB.
If note envelopes exceed the budget, check `LAYOUT_UNAVAILABLE` and retain the original DAWproject.

| Fixture | Saved source | Export check |
|---|---|---|
| `seconds_automation_fixture(inherited=True)` | strip1, pan and gain | 0.5 and 2.5 s, notes in beats |
| `track_curve_fixture(routed=True, nested=True)` | strip1 → Volume@strip3 | envelopes / control, 0, 0.5 and 2.5 s |

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_note_envelope_layouts Worker.test_track_automation_layouts Worker.test_nested_track_automation_layouts`.
Check `restoredNoteEnvelopes` for the number of restored note lanes. The [tempo diagram](#track-automation-layout) still applies.

<a id="nested-track-layout"></a>
#### Nested envelopes · 入れ子の制御曲線 · Curvas anidadas · 嵌套曲线

- 日本語　共有録音のレーン内にある制御曲線は、親レーンから秒単位の時刻を引き継ぎます。別トラックを制御する場合も、制御元が復元対象の共有録音か音符トラックなら元の階層に戻します。それ以外は制御先にまとめます。
- English · Envelope groups inherit the parent clock. Cross-track curves from restored shared WAV or note lanes keep their source hierarchy. Other routed curves move to the owner.
- Español · Las curvas heredan el reloj del grupo. Si parten de una pista restaurada de notas o WAV compartido, conservan su jerarquía aunque controlen otra pista. Las demás se guardan en el destino.
- 中文　嵌套曲线继承父级时间单位。来自可恢复共享录音或音符轨的跨轨曲线保留原有层级，其他跨轨曲线写入目标轨道。

Check `nestedTrackAutomationLayouts` on DAWproject import and use the [track options](#track-automation-layout).
Use the same worker for export. Older workers can reject qualified targets.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_nested_track_automation_layouts Worker.test_outgoing_track_curve`.

| Source | Snapshot | Export |
|---|---|---|
| `track_curve_fixture(nested=True)` | `envelopes / control / Volume` | 0, 0.5, 2.5 s |
| Pan routed from shared WAV to first channel | `envelopes / control / Pan@strip1` | Original group, new first-channel parameter ID |

Only outer envelopes can use a channel suffix. Clip targets stay local. An unavailable destination returns `LAYOUT_TARGET`.
The timing table below also applies to the nested example.

<a id="track-automation-layout"></a>
#### Track and clip automation · トラックとクリップの制御 · Automatización de pista y clip · 轨道和片段自动化

- 日本語　共有クリップでパン、トラックで音量を動かす場合と、その逆に対応します。復元範囲外からの制御は制御先に拍単位でまとめます。
- English · Pair clip pan with track gain or vice versa. Curves from outside the restored layout move to the target in beats.
- Español · Combine panorama del clip con ganancia de pista o viceversa. Las curvas externas al grupo restaurado se guardan en pulsos en el destino.
- 中文　共享片段控制声像，轨道控制增益，也可反过来。恢复范围外的跨轨曲线按拍写入目标轨道。

Check `trackAutomationLayouts` on the import route. Use the [same snapshot options](#shared-automation-layout) with
`check_production_daw.track_curve_fixture()`. The two curves must address distinct controls.
At 960 PPQ the linear volume ramp crosses the tempo change from 120 to 87.5 BPM.

| s | tick | dB |
|---|---|---|
| 0 | 0 | −6 |
| 0.5 | 960 | −12 |
| 1.5 | 2880 | −9 |
| 2.5 | 4280 | −6 |

The extra point at tick 2880 preserves the linear slope in seconds. Hold needs no extra point.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_track_automation_layouts Worker.test_outgoing_track_curve`.
The existing clip diagram still applies because the WAV placements are unchanged.

<a id="shared-automation-layout"></a>
#### Local automation on a shared recording · 共有録音のパンと音量 · Automatización de una grabación compartida · 共享录音的局部自动化

- 日本語　共有録音のパンと音量を元のクリップ内に戻します。制御先の ID は書出先の同じトラックに合わせて付け直します。音量はデシベル指定に対応します。別トラックの制御や編集画面の連動動作は対象外です。
- English · Restore pan and dB gain inside the shared clip. Target IDs are rebound to the same output track. Cross-track control and GUI editing are outside this check.
- Español · Recupere el panorama y la ganancia en dB dentro del clip compartido. Los identificadores se asignan a la misma pista de salida. No se evalúan los controles entre pistas ni la edición en pantalla.
- 中文　将声像和分贝增益还原到共享片段内。控制目标 ID 重新绑定到同一输出轨道。不涉及跨轨控制和界面联动编辑。

Check `sharedAutomationLayouts` on DAWproject 1.0 → OSTFP 1.2/2.0.
Import with `--production-daw --resolve-clip-timing --resolve-lane-automation --gain-automation --ppq 960`.
Keep `report.audioLayoutSnapshot` beside the exact OSTFP. For export use
`--production-daw --gain-automation --audio-layout-snapshot` followed by the compact JSON object.
For three-point warps add `--split-warp-markers` on import and use the layout snapshot alone on export.

| Snapshot Target.parameter | DAWproject unit | Session parameter | Peak in mixed_lane_fixture(relative=True) |
|---|---|---|---|
| Pan | normalized | pan | 0.5 at ticks 2400 and 6550 |
| Volume | decibel | gainDb | −12 dB at ticks 2400 and 6550 |

Both hold and linear curves are checked after expansion. A changed point, tick or interpolation can return `LAYOUT_AUTOMATION`.
An unavailable destination control or foreign target returns `LAYOUT_TARGET`. Keep the original for unsupported lanes.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_shared_automation_layouts Worker.test_shared_automation_layout_guards Worker.test_shared_automation_and_warp Worker.test_trimmed_single_layout_curve` with the SDK on PYTHONPATH. The pan-only trim test allows 1e-12 dB for static gain after conversion through linear amplitude. Automation points must match exactly.

<a id="shared-warp-layout"></a>
#### Shared warp maps · 伸縮点と共有参照 · Mapas de ajuste compartidos · 共享伸缩映射

- 日本語　共有元の伸縮点と参照を残すには、取込時の `audioLayoutSnapshot` と変更前の OSTFP を一緒に保管します。書出前に、切り出し後の各区間で再生位置、音声フレーム、音高の保持設定を照合します。編集画面での連動動作は未検証です。
- English · Keep `audioLayoutSnapshot` with the unchanged OSTFP to restore source markers and references. Export checks each visible segment’s position, source frames and pitch policy. Linked editing in a GUI remains untested.
- Español · Conserve `audioLayoutSnapshot` con el OSTFP intacto para recuperar los marcadores y referencias. Se comprueban posición, fotogramas de audio y política de tono por tramo visible. La edición vinculada en pantalla sigue sin verificarse.
- 中文　将 `audioLayoutSnapshot` 与未修改的 OSTFP 一同保存，以恢复原始伸缩点和引用。导出前逐段核对播放位置、音频帧和音高保持设置。尚未验证编辑器中的联动操作。

Check `sharedWarpLayouts` on DAWproject 1.0 → OSTFP 1.2/2.0.
Use `--production-daw --resolve-clip-timing --resolve-lane-automation --split-warp-markers --ppq 960`.
For export use `--production-daw --audio-layout-snapshot` followed by the compact JSON from `report.audioLayoutSnapshot` in preview and commit.
Check `report.restoredAudioLayouts`. The 16 KiB snapshot limit applies. Use only one mapping for a shared warp tree.

| Export mapping | Result |
|---|---|
| `audioLayoutSnapshot` | Shared source, parent trims, original markers and references |
| `warpSnapshot` | Joined visible segments as separate placements |
| Both | `LAYOUT_WARP_CONFLICT` |

`relative_warp_fixture(trim=True)` retains the source map while the second placement plays 4400 frames from frame 10000.
Changing an interior marker or pitch policy can return `LAYOUT_REPLAY`. Nonintegral frame endpoints return `FRAME_GRID`.
For clip-local curves see [shared automation](#shared-automation-layout). Routing overrides are outside this path.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_shared_warp_layouts Worker.test_shared_warp_layout_guards Worker.test_shared_warp_and_native_layout` with the SDK on PYTHONPATH.

<a id="shared-wav-layout"></a>
#### Shared WAV layout · 共有録音の親子構造 · Jerarquía de grabaciones compartidas · 共享录音层级

- 日本語　同じ録音を複数の位置で連動編集するには、取込時の `audioLayoutSnapshot` と変更前の OSTFP を一緒に保管します。書き戻すと、親クリップで切り出した範囲、共有元の ID、参照が復元されます。編集ソフト上の連動動作は未検証です。
- English · Keep `audioLayoutSnapshot` with the exact OSTFP to restore the parent trim, shared source ID and references. Linked edits in an external editor remain untested.
- Español · Guarde `audioLayoutSnapshot` junto al OSTFP sin cambios para recuperar el recorte del clip padre, el identificador de origen y las referencias. Falta comprobar la edición vinculada en otros programas.
- 中文　将 `audioLayoutSnapshot` 与未修改的 OSTFP 一同保存，以恢复父片段裁剪、共享源 ID 和引用。尚未在外部编辑器中验证联动编辑。

1. Check `sharedAudioLayouts`. Import DAWproject 1.0 into OSTFP 1.2/2.0 with `--production-daw --resolve-clip-timing --resolve-audio-loops --resolve-lane-automation --ppq 960`.
2. Keep `report.audioLayoutSnapshot` outside the OSTFP. A mapped channel can contain a `Lanes` tree. The 16 KiB compact JSON limit still applies.
3. Export with `--production-daw --audio-layout-snapshot` followed by the compact JSON object in preview and commit. Check `report.restoredAudioLayouts`. Passing an additional loop snapshot returns `LAYOUT_LOOP_CONFLICT` for shared lanes.

| Export option | `placed_loop_fixture(trim=True)` |
|---|---|
| `audioLayoutSnapshot` | One shared source and a parent reference with `playStart=0.71875` beats |
| `audioLoopSnapshot` | Two independent loops with playback cursors at frames 3000 and 6600 |
| Neither | Five native regions |

This example uses local native WAV material without track overrides. For fitted regions see [shared warp maps](#shared-warp-layout). The worker independently expands and compares playback before returning bytes. Changed OSTFP bytes give `LAYOUT_SOURCE`. A changed audible placement gives `LAYOUT_REPLAY`.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_shared_audio_layouts Worker.test_shared_layout_options Worker.test_shared_layout_guards` with the SDK on PYTHONPATH.

<a id="placed-loops"></a>
#### Nested WAV loops · 入れ子の録音ループ · Bucles WAV anidados · 嵌套录音循环

- 日本語　共有録音の冒頭を親クリップで切り出しても、各配置の再生開始位置とループ範囲を復元できます。ループの編集は配置ごとに独立します。親子関係や連動編集を残すには原本を保管してください。
- English · A parent trim advances the recording cursor through the loop. Each visible placement exports as an independent loop. Keep the source for parent grouping and linked edits.
- Español · El recorte del clip padre avanza el cursor de la grabación. Cada posición se exporta como un bucle independiente. Conserve el original para mantener la jerarquía y la edición vinculada.
- 中文　父片段裁剪后，播放起点随循环推进。每个位置导出为独立的录音循环。请保留原件以保存层级和联动编辑。

Check `placedAudioLoops` on the DAWproject 1.0 → OSTFP 1.2/2.0 production route.
Import with `--production-daw --resolve-clip-timing --resolve-audio-loops --resolve-lane-automation --ppq 960`.
Save `report.audioLoopSnapshot` with the exact OSTFP bytes. Export with `--production-daw` and pass the compact JSON object to `--audio-loop-snapshot` in preview and commit.
Check `report.restoredAudioLoops`. A stale OSTFP gives `LOOP_SOURCE`. A changed cursor that cannot reproduce the windows gives `LOOP_REPLAY`.

`placed_loop_fixture()` reuses a 24 kHz WAV at 120 and 87.5 BPM with loop frames [3000, 7800).
The table shows the second placement. Fades apply only to visible original boundaries.

| Fixture | Start tick | First frame | Frames per pass | Fade out (ticks) |
|---|---:|---:|---|---:|
| default | 5280 | 3000 | 4800 + 2400 | 48 |
| `trim=True` | 4800 | 6600 | 1200 + 2400 | 48 |
| `skip=True` | 4800 | 4200 | 3600 | 48 |

When a playable fragment has no exact loop mapping, inspect `AUDIO_LOOP_SNAPSHOT_UNAVAILABLE` and `report.clipTiming.unmappedAudioLoops`. Only listed groups can be restored. Rendered regions and Warps are outside this path.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_placed_audio_loops Worker.test_placed_audio_loop_bounds Worker.test_partial_placed_loop_snapshot Worker.test_placed_loop_tempo_boundary` with the SDK on PYTHONPATH.

<a id="audio-loop-stops"></a>
#### Loop playback length · 録音ループの再生時間 · Duración del bucle de audio · 录音循环时长

- 日本語　録音ループはクリップの長さまで繰り返します。長さを省略したときは再生終了位置から開始位置を引いた長さを使います。親の再生範囲を超える部分は切り詰めます。両方の設定を保持するには原本か編集用データを残してください。
- English · A loop runs for the clip duration. If omitted, subtract playback start from stop. The parent window can shorten playback. Keep the source or editable archive for both settings.
- Español · El bucle dura lo que indique el clip. Si falta la duración, se resta el inicio al final de reproducción. El clip padre puede acortarlo. Conserve el original o el archivo editable para mantener ambos ajustes.
- 中文　循环播放到片段指定的时长。省略时长时，以播放终点减去起点计算。播放范围受父片段限制。请保留原件或可编辑数据以保存两项设置。

Check `audioLoopStops` for DAWproject 1.0 → OSTFP 1.2/2.0 or `arrangement@1`.
Use `--production-daw --resolve-clip-timing --resolve-audio-loops --ppq 960` for OSTFP.
Check `LOOP_STOP_RESOLVED` and each `report.clipTiming.loopStops` entry’s `path` and `span`.
Export with `--production-daw` and the matching `audioLoopSnapshot` to restore the loop.
The original `playStop` survives in plain `arrangement@1` only. A stop at or before the start returns `PLAY_STOP`.

`audio_stop_fixture()` places a 24 kHz WAV at tick 480 at 120 BPM. Playback and loop start at 0.1 s.
The loop ends at 0.3 s. Both rows produce two full passes and a short final pass.

| duration | playStop | span | Start ticks | Frames per pass |
|---|---:|---|---|---|
| 1 beat or 0.5 s | 0.25 s | duration | 480, 864, 1248 | 4800, 4800, 2400 |
| omitted | 0.6 s | playStop | 480, 864, 1248 | 4800, 4800, 2400 |

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_audio_loop_stops Worker.test_audio_loop_stop_bounds Worker.test_audio_loop_stop_tempo Worker.test_relative_warp_passes Worker.test_mixed_seconds_guards` with the SDK on PYTHONPATH.

<a id="relative-warp-placement"></a>
#### Relative warp placement · 伸縮付き録音の相対配置 · Ajuste temporal relativo · 伸缩录音的相对位置

- 日本語　親クリップから同じ秒数だけ遅らせて置いた録音も、テンポと再生範囲によって使う音声の長さが変わります。切り出し位置を伸縮点の間で補間します。連動編集や範囲外の伸縮点を残すには原本を保管してください。
- English · The same delay from a parent clip can yield different source lengths at different tempos. Trim boundaries interpolate between markers. Keep the source for linked editing and hidden markers.
- Español · El mismo retardo desde el clip padre puede usar distinta cantidad de audio según el tempo. Se interpolan los límites del recorte. Conserve el original para la edición vinculada y los marcadores ocultos.
- 中文　相对父片段延迟相同秒数，速度不同也可能用到不同长度的音频。裁剪边界在伸缩点之间插值。要保留联动编辑和播放范围外的标记，请保存原件。

Check `relativeWarpPlacements` on DAWproject 1.0 import. For OSTFP 1.2/2.0 use
`--production-daw --ppq 960 --resolve-clip-timing --resolve-lane-automation --split-warp-markers`.
Inspect `RELATIVE_WARPS_RESOLVED` and `report.clipTiming.relativeWarpWindows` before accepting.
Export with `--production-daw` and the matching `warpSnapshot` to rejoin audible segments.
Use plain `arrangement@1` for editable references.

`relative_warp_fixture()` places the same 24 kHz WAV at +0.5 s, with a 0.48 s duration and a 0.75 beat stop.
The earlier limit wins. The last row uses `trim=True` on the second placement.

| BPM | Start tick | Duration ticks | First frame | Frames |
|---|---:|---:|---:|---:|
| 120 | 960 | 720 | 3000 | 12000 |
| 87.5 | 5500 | 672 | 3000 | 11400 |
| 87.5 (trim) | 4800 | 352 | 10000 | 4400 |

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_relative_warp_placements Worker.test_relative_warp_bounds Worker.test_relative_warp_passes Worker.test_relative_warp_frame_grid` with the SDK on PYTHONPATH.
Production requires frame-aligned endpoints. See [loop playback length](#audio-loop-stops) when a loop also specifies a playback stop.

<a id="mixed-seconds"></a>
#### Recording with local automation · 録音と制御点の一括配置 · Grabación con automatización local · 录音与局部自动化

- 日本語　共有クリップを別のテンポの位置に置くと、録音とパン・音量の変化を配置先のテンポで再計算します。親の開始からの秒数と、拍単位の再生範囲を区別します。展開後も連動編集したい場合は原本を保管してください。
- English · Reusing a clip at another tempo recalculates recording and curve positions. Seconds start at the parent origin. Playback cursors use beats. Keep the original for linked editing.
- Español · Cada posición recalcula la grabación y las curvas según el tempo local. Los segundos parten del origen del clip padre y el cursor usa pulsos. Conserve el original para editar los vínculos.
- 中文　按各位置的速度重新计算录音与声像、音量控制点。秒数从父片段原点算起，播放范围使用拍。请保留原件以便联动编辑。

Check `mixedSecondsContainers` before resolving DAWproject 1.0 into OSTFP 1.2 or 2.0.
Use `--production-daw --ppq 960 --resolve-clip-timing --resolve-lane-automation --gain-automation`.
Export with `--production-daw --gain-automation`. Plain `arrangement@1` retains the references.

`mixed_lane_fixture(relative=True)` places a shared group 0.5 seconds after each parent origin.
The WAV starts another 0.25 seconds later and runs for 0.5 seconds from frame 3000 at 24 kHz.
Pan and gain reach 0.5 and −12 dB together.

| BPM | Parent tick | Group tick | WAV tick | WAV duration in ticks | Peak tick | Frames |
|---|---:|---:|---:|---:|---:|---:|
| 120 | 0 | 960 | 1440 | 960 | 2400 | 12000 |
| 87.5 | 4800 | 5500 | 5850 | 700 | 6550 | 12000 |

Use `contentTimeUnit="beats"` on the container clip. A local beat stop can shorten a seconds duration.
A trimmed linear curve that would jump at the boundary returns `AUTOMATION_JUMP`. See [relative warp placement](#relative-warp-placement) for stretched recordings.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_mixed_seconds_containers Worker.test_mixed_seconds_bounds Worker.test_mixed_seconds_guards` with the SDK on PYTHONPATH.

<a id="shared-placement-clocks"></a>
#### Shared recording and curves · 共有録音と制御点 · Grabación y curvas compartidas · 共享录音与控制点

- 日本語　伸縮付きの録音、またはパン・音量だけのレーンを、秒指定の位置と拍指定の位置で再利用します。クリップの中は拍単位と明示してください。展開すると連動編集は失われます。
- English · Reuse a warped recording or a pan/gain-only lane at positions in seconds and beats. Specify beat content explicitly. Resolved placements lose linked editing.
- Español · Reutilice una grabación ajustada o un carril de panorama y volumen en segundos y pulsos. Indique el contenido en pulsos. Al resolver se pierde la edición vinculada.
- 中文　按秒和拍复用伸缩录音或仅含声像与音量的轨道。请明确指定片段内容以拍为单位。展开后无法联动编辑。

For DAWproject 1.0 → OSTFP 1.2/2.0 use
`--production-daw --resolve-clip-timing --resolve-lane-automation --ppq 960`.
Use `--production-daw` for export. Retain the source for linked editing.
The example runs at 120 BPM until 1.5 s and then 87.5 BPM.

| Capability | Fixture and options | Expected ticks at 960 PPQ |
|---|---|---|
| `secondsWarpPlacements` | `shared_warp_fixture(cross=True)` with `--split-warp-markers` | Starts 2640 and 6120. Each spans 240 + 480 ticks, 6000 + 6000 frames from frame 3000 at 24 kHz. |
| `sharedCurvePlacements` | `shared_curve_fixture()` with `--gain-automation` in both directions | Pan 0.5 and gain −12 dB at 2400 and 6330, back to −0.25 and −6 dB at 2880 and 6680. |

Supply the unchanged import report’s `warpSnapshot` on export to restore three markers.
Absolute seconds placements require `Clip.contentTimeUnit="beats"`. Missing inherited clock information can return `AMBIGUOUS_CLOCK`. Warp points must span every audible beat or validation returns `WARP_COVERAGE`. A nested relative seconds parent is outside this example.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_seconds_warp_placements Worker.test_seconds_warp_bounds Worker.test_shared_curve_placements Worker.test_shared_placement_archive` with the SDK on PYTHONPATH.

<a id="nested-lane-references"></a>
#### Nested note references · 入れ子の音符参照 · Referencias anidadas a notas · 嵌套音符引用

- 日本語　秒指定のグループを拍単位で再利用するとき、内部で参照する音符も配置先の単位で展開します。展開後の音符は個別編集になります。連動編集には原本を残してください。伸縮と制御点の条件は[共有録音と制御点](#shared-placement-clocks)を参照してください。
- English · Reusing a seconds lane group in beats resolves nested notes in the placement clock. Keep the source for linked edits. See [shared recording and curves](#shared-placement-clocks) for warp and automation limits.
- Español · Al reutilizar en pulsos un grupo en segundos, las notas se calculan según el destino. Conserve el original para la edición vinculada. Consulte los límites de [grabación y curvas compartidas](#shared-placement-clocks).
- 中文　以拍为单位复用秒轨道中的组时，嵌套音符按目标位置展开。联动编辑需保留原件。伸缩与自动化限制见[共享录音与控制点](#shared-placement-clocks)。

Check `nestedLaneReferences` before importing DAWproject 1.0 into OSTFP with
`--production-daw --resolve-clip-timing --resolve-lane-automation --resolve-notes --ppq 960`.
Preview reports `LANE_REFERENCES_SPLIT` and `splitLaneReferences=2` even when looping.
Use plain `arrangement@1` to retain references. Export OSTFP with `--production-daw`.

| nested_reference_fixture · 120 → 87.5 BPM at 1.5 s | Start tick | Duration ticks |
|---|---:|---:|
| 1.125 s | 2160 | 480 |
| 2.7 s | 4560 | 350 |
| 7 + 1.125 beats | 7800 | 240 |
| 7 + 2.7 beats | 9312 | 240 |
| 7 + 4 + 1.125 beats (repeat) | 11640 | 240 |

From the repository root with the development SDK on PYTHONPATH, run
`python sdk/python/tests/test_conversion_worker.py Worker.test_nested_lane_references Worker.test_nested_lane_reference_limits`.
Set `OSTF_DAWPROJECT_XSD` to the directory with Project.xsd and MetaData.xsd for both XML checks.

<a id="shared-audio-clocks"></a>
#### Shared WAV placement · 共有録音の配置 · Posición de una grabación compartida · 共享录音位置

- 日本語　録音の再生範囲を配置先のテンポで計算します。元のWAVは1つのまま、各区間の開始位置と長さを個別に保存します。共有クリップとして編集するには原本を残してください。
- English · Each placement uses its local tempo to determine the playback window. The regions share one WAV. Keep the original for linked clip edits.
- Español · Cada posición calcula el intervalo según el tempo local. Las regiones comparten un WAV. Conserve el original para editar los clips vinculados.
- 中文　按每个放置位置的速度计算播放范围。各区段共用一个 WAV。需保留原件才能联动编辑片段。

Check `sharedAudioClocks`. Import with `--production-daw --resolve-clip-timing --resolve-lane-automation --ppq 960` into OSTFP 1.2 or 2.0. Export with `--production-daw`.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_shared_audio_clocks Worker.test_shared_audio_source_references Worker.test_shared_audio_clock_bounds`.
The [shared_audio_clock_fixture](check_production_daw.py) switches from 120 to 87.5 BPM at beat 3. With `stop=True`, playStart is 0.125 s and playStop is 0.375 s. Intervals are half-open.

| Placement | Song ticks | WAV frames at 24 kHz | Fade in / out (ticks) |
|---|---|---|---|
| Source in seconds | [960, 1440) | [3000, 9000) | 96 / 96 |
| Beat reference | [5280, 5630) | [3000, 9000) | 48 / 48 |
| Beat reference with parent trim | [4800, 4940) | [6600, 9000) | 0 / 48 |

Review `LANE_REFERENCES_SPLIT`. Use `arrangement@1` without timing resolution to retain the source references.

<a id="shared-lane-clocks"></a>
#### Shared source clocks · 共有元と参照先の時間単位 · Unidades de fuentes compartidas · 共享源的时间单位

- 日本語　音符の時間単位が省略されている場合、共有元と参照先の指定をそれぞれ使います。展開後は独立した音符になるため、共有編集には原本を残してください。
- English · Each placement applies its own clock when the source omits the unit. Keep the original for linked editing after conversion to independent notes.
- Español · Si la fuente omite la unidad, cada posición usa su propia escala de tiempo. Conserve el original para mantener la edición vinculada.
- 中文　共享源省略时间单位时，按各放置位置的单位换算。展开后音符彼此独立，请保留原件以便联动编辑。

Check `sharedLaneClocks`. Use `--score-daw --ppq 960` for Core 6 or
`--production-daw --resolve-clip-timing --resolve-notes --resolve-lane-automation --ppq 960` for OSTFP 1.2 and 2.0.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_shared_lane_clocks Worker.test_shared_lane_clock_limits`.
[shared_clock_fixture](check_production_daw.py) uses source time 1.375 and duration 0.25 with a tempo change from 120 to 87.5 BPM at 1.5 seconds.
The first two rows hold in either XML order for Notes, Clips and Lanes. The last row adds a second reference to Notes.

| Placement | Unit | Song ticks | Duration |
|---|---|---|---|
| Original | seconds | [2640, 3055) | 415 ticks |
| At beat 5 | beats | [6120, 6360) | 240 ticks |
| At beat 9 | seconds | [10565, 10915) | 350 ticks |

Review `LANE_REFERENCES_SPLIT` before accepting. Use `arrangement@1` without timing resolution to retain references.

<a id="lane-clocks"></a>
#### Lane clocks · レーンの時間単位 · Unidades de los carriles · 泳道时间单位

- 日本語　親レーンが秒単位なら、時間単位を省略した子レーンや音符も秒で読み込みます。拍を明示したクリップ一覧は拍のままです。継承の指定を残すには、時間を展開せずに原本か編集用データを保管します。
- English · Children inherit seconds from a parent lane. Explicit beat lists keep their timing. Preserve the original or an unresolved arrangement for editing.
- Español · Los hijos heredan los segundos del carril superior. Las listas en pulsos explícitos mantienen su unidad. Conserve el original o el arreglo sin conversión para editarlo.
- 中文　子项沿用父泳道的秒单位。明确指定拍的列表仍按拍处理。要保留继承关系，请保存原件或未展开的编排数据。

Check `secondsLanes`. Use [the seconds import options](#note-content-seconds).
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_lane_clock_inheritance Worker.test_lane_clock_guards Worker.test_lane_clock_audio`.
The [lane_clock_fixture](check_production_daw.py) uses 960 PPQ and a tempo step from 120 to 87.5 BPM at 1.5 s.
With `outer=True`, the parent and first child use seconds. Expect `report.secondsLanes=2` and `LANE_SECONDS_RESOLVED`.

| Input | Song ticks |
|---|---|
| Inherited 1.125 s start, 0.25 s note | [2160, 2640) |
| Explicit 2.25 beat start, 0.25 s note | [2160, 2640) |
| Inherited lane note across the tempo step, 1.375–1.625 s | [2640, 3055) |

Production imports require `resolveClipTiming`. Use `resolveNotes` for seconds notes. To preserve omitted units use `arrangement@1` without resolution.

<a id="shared-second-lists"></a>
#### Shared lists · 共有クリップ一覧とレーン · Listas compartidas · 共享列表

- 日本語　曲頭からの秒数を指定した音符を、クリップ一覧やレーンごと別の位置で再利用できます。配置ごとにテンポと親の再生範囲を使います。書き戻すと独立した音符になるため、共有編集には原本を残してください。
- English · Reuse a list or lane at another tempo. Each placement uses its own parent window. Re-export creates independent notes. Keep the original for linked editing.
- Español · Cada copia de la lista o del carril usa el tempo local y el intervalo del clip principal. Conserve el original para editar en conjunto las notas que se exportan por separado.
- 中文　复用列表或泳道时，按每次放置的速度和父片段播放范围换算。导出后音符独立，需保留原件才能联动编辑。

Check `sharedSecondLists`. Use [the seconds import options](#note-content-seconds).
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_shared_second_lists Worker.test_shared_second_lane_loops`.
[shared_list_fixture](check_production_daw.py) places a reference at beat 7.
At 960 PPQ the tempo changes from 120 to 87.5 BPM at beat 3.
The same 0.25 s note produces these half-open tick intervals with either XML reference order.

| Source | Original | Reference |
|---|---|---|
| Clips, seconds placement | [2160, 2640) | [8295, 8645) |
| Clips, beat placement | [2160, 2640) | [8880, 9230) |
| Lanes, seconds Notes | [2640, 3055) | [8645, 8995) |

With the parent looping beats [2, 2.25) twice, the lane produces [6725, 6960) and [6965, 7200).
Check `NOTE_SECONDS_RESOLVED` and `report.secondNotes.nested`. Use `arrangement@1` without timing resolution to preserve the reference.

<a id="nested-second-gates"></a>
#### Nested note gates · 入れ子の音符の長さ · Duración en clips anidados · 嵌套片段中的音长

- 日本語　親クリップの再生範囲内で、共有音符の開始と終了を配置ごとに拍に換算します。書き戻すと独立した音符になり、共有編集は失われます。
- English · Each placement clips note gates to the parent window. Re-export writes independent beat notes without shared editing.
- Español · Cada posición recorta las notas al intervalo del clip principal. La exportación genera notas independientes en pulsos sin edición compartida.
- 中文　按各次放置的位置将音符裁剪到父片段的播放范围。重新导出后音符以拍为单位独立保存，不保留共享编辑。

Check `nestedSecondGates`. Use [the direct import options](#note-content-seconds).
Set the inner Clip's `contentTimeUnit="seconds"`. Notes use seconds explicitly or by inheritance.
In a nested beat list, duration is in beats. In a nested seconds list, duration is in seconds and no further container is accepted.
With no duration, playStop minus playStart gives the span in seconds.
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_nested_second_gates Worker.test_nested_second_gate_windows`.
The [nested_gate_fixture](check_production_daw.py) uses 960 PPQ, 120 BPM then 87.5 BPM at 1.5 s.
Expect `report.secondNotes.nested=2` and `NOTE_SECONDS_RESOLVED`.

| Placement | 0.5 s note in ticks | 0.25 s loop tail in ticks |
|---|---|---|
| First | [2400, 3230) | [3230, 3580) |
| Shared | [4190, 4890) | [4890, 5240) |

<a id="lane-seconds"></a>
#### Lane notes · レーン直下の音符 · Notas de carril · 泳道音符

- 日本語　レーン直下の音符は曲頭からの秒数で指定します。別のクリップから参照する場合も元の秒数で計算します。変換後は拍単位の独立した音符になります。
- English · Lane times are absolute seconds. References use the original seconds. Conversion produces independent beat notes.
- Español · Los tiempos del carril se miden desde el inicio en segundos. Las referencias usan los tiempos originales. Se generan notas independientes en pulsos.
- 中文　泳道音符按歌曲起点计算秒数。引用沿用原始秒数，转换后为独立的拍单位音符。

Check `directSecondNotes` and set `Notes timeUnit="seconds"` directly under the arrangement or track Lanes. Use the [same options and tempo map](#note-content-seconds).
Run `python sdk/python/tests/test_conversion_worker.py Worker.test_direct_second_notes Worker.test_direct_second_guards`.
[direct_seconds_fixture](check_production_daw.py) at 960 PPQ gives [2640, 3055) for the lane and [4560, 4910) for the reference.
Expect `report.secondNotes.lanes=1` and `NOTE_SECONDS_RESOLVED`. Preserve the archive for shared editing.

<a id="note-content-seconds"></a>
#### Note times in seconds · 音符の秒指定 · Notas en segundos · 秒单位音符

- 日本語　音符の開始位置と長さが秒単位の場合、反復するたびにその音の開始と終了をテンポ表で拍に換算します。秒数が同じでも、テンポが変わるとティック数は変わります。書き戻すと各音は拍単位で独立します。
- English · Convert the absolute attack and release of each pass separately. A constant duration in seconds can span different tick counts. Re-export writes independent beat notes.
- Español · Cada repetición convierte por separado el inicio y el fin de la nota. Una duración fija en segundos puede ocupar distintos números de pulsos. Se exportan notas independientes en pulsos.
- 中文　每次重复都按速度表分别换算音符的起止时间。相同秒数可以对应不同的刻度数。重新导出时写入独立的拍单位音符。

Check the DAWproject 1.0 import route for `secondNotes`. Use
`--score-daw --ppq 960` for Core 6 and
`--production-daw --resolve-clip-timing --resolve-notes --ppq 960`
for OSTFP 1.2 or 2.0. Direct Clips may use beats or seconds for placement.
Set Clip `contentTimeUnit="seconds"`. Notes must inherit that clock or set
`timeUnit="seconds"`. For nested placement see [nested gates](#nested-second-gates).

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_daw_second_notes Worker.test_daw_second_note_limits`.
The [seconds_gate_fixture example](check_production_daw.py) repeats one
0.25 s note across a change from 120 to 87.5 BPM at 1.5 s.
The second placement shares the same source after the tempo change.

| Pass | Song time (s) | Song ticks at 960 PPQ | Duration (ticks) |
|---|---|---|---|
| 1 | [1.125, 1.375) | [2160, 2640) | 480 |
| 2 | [1.375, 1.625) | [2640, 3055) | 415 |
| 3 | [1.625, 1.875) | [3055, 3405) | 350 |
| Second placement, first pass | [2.7, 2.95) | [4560, 4910) | 350 |

Keep the source archive for the seconds clock, loop boundaries, shared
editing and unused material. The converted notes preserve the measured
performance at the imported tempo. Subsequent tempo edits can change
their duration in seconds.

<a id="nested-note-seconds"></a>
#### Nested note placement · 入れ子の音符配置 · Notas en clips anidados · 嵌套音符定位

- 日本語　親クリップの中で秒単位の配置を共有するときは、親を置いた位置のテンポ表で各区間を拍に換算します。音符のトラック指定を優先し、親の範囲外は切り取ります。再書き出しでは各配置が独立します。
- English · Each parent placement uses its own tempo interval. A Notes track override routes the visible notes to that track. Re-export uses separate beat clips.
- Español · Cada ubicación se calcula con el tempo del intervalo del clip padre. La pista indicada en Notes recibe las notas visibles. Se exportan clips independientes en pulsos.
- 中文　按每个父片段所在区间的速度换算秒数。优先使用 Notes 指定的轨道，裁掉父片段范围以外的部分。重新导出时生成独立的拍单位片段。

Check the import route for `nestedSecondsNotes`. Use `--score-daw --ppq 960`
for Core 6 or `--production-daw --ppq 960 --resolve-clip-timing --resolve-notes`
for OSTFP 1.2/2.0. A beat parent contains a Clips list with
`timeUnit="seconds"`. Each child Clip explicitly declares
`contentTimeUnit="beats"` and its Notes use beats. Keep the original for
shared editing, seconds placement, routing links and material outside the
parent. A further container within the seconds list is unsupported.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_nested_seconds_notes Worker.test_nested_seconds_parent_bounds`.
The [nested_seconds_fixture example](check_production_daw.py) shares one
list. The child starts 0.25 s into each parent and lasts 0.75 s. Tempo
changes from 120 to 87.5 BPM at beat 3. The optional loop repeats every
480 ticks. The last pass is clipped at the child end.

| Parent beat | Song start (ticks) | Length (ticks) | Final loop gate (ticks) |
|---|---:|---:|---:|
| 2 | 2400 | 1180 | 220 |
| 4 | 4190 | 1050 | 90 |

<a id="seconds-note-placement"></a>
#### Seconds and beats · 秒単位の配置と拍単位の音符 · Segundos y pulsos · 秒与拍

- 日本語　秒単位で配置したクリップに拍単位の音符があるときは、開始と終了の各時点をテンポ表で拍に換算します。音の終了後もクリップ末尾まで無音を残します。再書き出しでは配置も拍単位になります。
- English · Convert each endpoint of a seconds-based placement through the tempo map. Beat notes can stop before the clip ends. The silent tail remains and re-export uses beat positions.
- Español · Ambos extremos del clip en segundos se convierten a pulsos con el mapa de tempo. Se conserva el silencio final y se exportan posiciones en pulsos.
- 中文　按速度表分别将片段的起点和终点从秒换算成拍。音符结束后保留片段末尾的静音，再次导出时位置以拍为单位。

Check `secondsNotePlacements` for DAWproject 1.0 import. Use `--score-daw --ppq 960`
for Core 6 or `--production-daw --ppq 960 --resolve-clip-timing --resolve-notes`
for OSTFP 1.2/2.0. Direct Clips use `timeUnit="seconds"`, each Clip declares
`contentTimeUnit="beats"`, and Notes use beats. Nested seconds groups and
seconds-based note content are outside this example. Preserve the input
for the original units and shared editing.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_daw_seconds_note_windows Worker.test_daw_seconds_note_edges`.
The [seconds_note_fixture example](check_production_daw.py) changes from
120 to 87.5 BPM at 1.5 s. A 1 s clip from 1.25 s spans 480 ticks before
the change and 1050 after it. The table shows measured ticks at 960 PPQ.

| Placement | Start | Duration | Audible intervals relative to start |
|---|---:|---:|---|
| 1.25 s, duration 1 s | 2400 | 1530 | [0,480) |
| 1.25 s, one beat inferred from playback bounds | 2400 | 960 | [0,960), [480,960) |
| 2.7 s, duration 1.8 s, last loop pass | 4560 | 2520 | [1920,2520), [1920,2400) |

For an editable loop, pass back the checked cursor snapshot as described
in [loop playback](#daw-loop-cursor). The existing tick diagrams still
apply after placement conversion.

<a id="shared-note-stops"></a>
#### Shared notes · 共有音符の再生範囲 · Notas compartidas · 共享音符

- 日本語　同じ音符を参照するクリップごとに再生範囲を適用します。元のクリップで音符を短くしても、参照側では必要な長さが残ります。再書き出しでは音符が独立し、共有関係は戻りません。
- English · Apply playback limits separately to each placement. Shortening a note in the source clip leaves the other placement intact. Re-export keeps independent notes and loses reference identity.
- Español · Cada clip aplica su propio intervalo. Recortar la nota original no acorta la copia. Al exportar se conservan las notas independientes y se pierde el vínculo.
- 中文　每个片段独立应用播放范围。缩短原片段中的音符不影响引用处的长度。重新导出后音符独立，原共享关系不保留。

Check `sharedNotePlayStops` on DAWproject import. For Core 6 use
`--score-daw --ppq 960`. For OSTFP 1.2/2.0 use
`--production-daw --ppq 960 --resolve-clip-timing --resolve-notes`.
Use the latter pair of options even for repeated shared notes.
The [shared_note_fixture example](check_production_daw.py) places two
clips in either XML order, with an optional nested Clips container.
Both clips last 2880 ticks. The second clip starts at song tick 3840.

| Placement | Local gates at 960 PPQ |
|---|---|
| First clip | Pitch 60 [0,480) |
| Second clip | Pitch 60 [0,720), pitch 69 [0,480) |
| Second clip with loop | Same two gates at offsets 0, 960 and 1920 |

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_daw_shared_note_stops Worker.test_daw_shared_note_replay Worker.test_daw_shared_note_budget`.
The tests cover beat-based Notes, one nested list, WAV preservation and
bounded expansion. Keep the original archive for shared editing, container
structure and unused note data. The existing tick diagrams still apply.

<a id="daw-note-stop"></a>
#### Note playback end · 音符の再生終了位置 · Fin de reproducción · 音符播放终点

- 日本語　反復しない音符クリップでは、再生終了位置で音を切り、指定されたクリップ末尾までの無音を残します。反復する場合はクリップの長さを優先します。長さがない場合は再生開始から終了までの差を使います。
- English · A non-looping note clip keeps its silent tail after playback stops. A loop fills the explicit clip duration. Without a duration, use the difference between the stop and start positions.
- Español · Un clip sin bucle conserva el silencio después del fin de reproducción. El bucle ocupa la duración indicada. Si falta la duración, se toma la diferencia entre el fin y el inicio de reproducción.
- 中文　普通音符片段在播放终点截断音符，保留至片段末尾的静音。循环按指定的片段长度播放。未指定长度时，使用播放终点与起点之差。

Check `notePlayStops` on DAWproject 1.0 import. Use `--score-daw --ppq 960`
for Core 6. For OSTFP 1.2/2.0, use `--production-daw --ppq 960` with
`--resolve-clip-timing --resolve-notes` for mixed note clips, or
`--resolve-note-loops` for loops alone. For shared notes and nested beat clips see [shared playback](#shared-note-stops). Retain the original file to recover
the playStop field and unused material. Audio timing is unchanged.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_daw_note_play_stop`.
The [stop_fixture example](check_production_daw.py) sets playStop to 1.25 beats.
Numbers below are ticks relative to the output clip, at 960 PPQ.

| Playback | playStart (beats) | Input duration (beats) | Output duration | Audible intervals |
|---|---|---|---|---|
| Single | 0.75 | 3 | 2880 | [0,480) |
| Single | 0.75 | omitted | 480 | [0,480) |
| Loop | 0.875 | 3.5 | 3360 | [0,360), [840,1320), [1800,2280), [2760,3240) |
| Loop | 0.875 | omitted | 360 | [0,360) |

A note starting exactly at the stop is omitted on single playback.
The final example has no complete cycle for editable loop recovery.
The clip clock and position diagrams remain valid.

<a id="daw-loop-cursor"></a>
#### Playback within a note · 持続音の途中から再生 · Inicio dentro de una nota · 从延音中途播放

- 日本語　音符の途中から再生する場合、完全な1周期から編集用の音符を取り出します。再展開して最初と最後の短い音を含む全音符が一致すれば、再生位置を復元できます。再生されなかった素材は対象外です。
- English · Rebuild the loop from one complete pass and check every audible note, including both clipped ends. Unplayed material is outside this projection.
- Español · Se reconstruye el bucle desde una vuelta completa y se verifican las notas audibles, incluidos ambos extremos recortados. Se excluye el material no reproducido.
- 中文　用一个完整周期重建循环，重新展开后核对所有可听音符，包括首尾被截短的音符。未播放的素材不在恢复范围内。

Check `noteLoopCursors` on both routes. For direct beat clips use
`score-daw-v1` or `production-daw-v1` with `resolveNoteLoops=true` on
production import. Keep `report.noteLoopCursorSnapshot` with the exact
returned bytes. Send it unchanged as `options.noteLoopSnapshot` or
`--note-loop-snapshot JSON` for re-export. Older consumers can keep the
expanded notes. This restores the audible cycle and cursor, not hidden
notes or the exact original note layout. Keep the source archive.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_daw_loop_snapshot Worker.test_daw_cursor_audio`.
For 960 PPQ, `loopStart=0.5`, `loopEnd=2`, `playStart=0.75` beats,
the returned entry is `{"startTick":480,"periodTicks":1440,"playTick":720}`.
The following gates match before and after replay on Core 6 and OSTFP 1.2/2.0.

| Pass | Attack (ticks) | Duration (ticks) |
|---|---:|---:|
| First suffix | 0 | 1200 |
| Complete | 1200 | 1440 |
| Complete | 2640 | 1440 |
| Last prefix | 4080 | 720 |

The [mixed fixture](check_production_daw.py) uses `cursor_fixture()` with
a shared WAV. It also checks playback before the loop and beyond its end.
A short clip without one complete pass retains its expanded notes with
`NOTE_LOOP_SNAPSHOT_UNAVAILABLE`. A playback offset combined with negative
local note starts is outside the manual export path.

`python examples/sdk/conversion-host/check_daw_note_loops.py`

`python -m ostf_sdk.conversion_demo CLIENT INPUT.ostf ostf@6.0.0 dawproject@1.0 --score-daw --note-loop insert 1920`

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --ppq 960 --allow-note-only --resolve-note-loops`

- EN · At 960 PPQ a 1920-tick period in 4800 ticks plays twice and a half. Import expands the notes. Keep the optional checked snapshot with the returned bytes and pass it back unchanged to restore loops. Without it, export stays expanded. After edits use `noteLoopTicks` with current IDs and already repeated notes.
- JA · 960 PPQ で周期1920、長さ4800ティックなら2回半です。取込時に音符を展開します。検証済みの対応表が返った場合は出力と一緒に保管し、再書出時にそのまま渡すとループを復元できます。省略すると展開したままです。編集後は展開済みの音符に対して現在のIDで `noteLoopTicks` を指定します。
- ES · A 960 PPQ, 4800 ticks con período de 1920 dan dos vueltas y media. La importación expande las notas. Guarde el mapa verificado, si existe, junto a los bytes devueltos y envíelo sin cambios para recuperar los bucles. Sin él se exportan las notas expandidas. Tras editar use `noteLoopTicks` con los ID actuales y las notas ya repetidas.
- ZH · 960 PPQ 下，长度 4800、周期 1920 tick 等于两次半。导入时展开音符。若返回已验证的映射，请与输出字节一起保存，再次导出时原样传回以恢复循环。省略时保持展开。编辑后请用当前 ID 为已展开的音符指定 `noteLoopTicks`。

```python
snapshot = header["report"].get("noteLoopSnapshot")
if snapshot is None and export_route.get("noteLoopWindows"):
    snapshot = header["report"].get("noteLoopWindowSnapshot")
if snapshot is None and export_route.get("noteLoopCursors"):
    snapshot = header["report"].get("noteLoopCursorSnapshot")
if snapshot is not None:
    req.setdefault("options", {})["noteLoopSnapshot"] = snapshot
```

CLI · `--note-loop-snapshot JSON`

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --ppq 960 --resolve-note-loops --resolve-audio-loops --accept-loss`

- EN · With OSTFP 1.2/2.0, `resolveAudioLoops` expands a 0.2 s loop over 0.5 s at 24 kHz into 4800, 4800 and 2400 frames sharing the WAV. Fades stay on the outer edges. Up to 256 audio windows total. Keep report.audioLoopSnapshot alongside the exact OSTFP bytes. Pass it back to restore editable loops after replay checks. Without it the clips stay separate.
- JA · OSTFP 1.2・2.0 では `resolveAudioLoops` で、24 kHz の0.2秒周期を0.5秒分、同じWAVを参照する4800・4800・2400フレームの区間に展開します。フェードは両端に残ります。録音は合計256区間までです。取込時の report.audioLoopSnapshot をOSTFPと一緒に保存し、同じファイルの再書出時に渡すと、再生区間を照合して録音ループを復元します。省略時は区間が分かれたままです。
- ES · En OSTFP 1.2/2.0, `resolveAudioLoops` expande un bucle de 0,2 s durante 0,5 s a 24 kHz en 4800, 4800 y 2400 fotogramas del mismo WAV. Los fundidos quedan en los extremos. Máximo 256 segmentos de audio en total. Guarde report.audioLoopSnapshot con los bytes de OSTFP y devuélvalo al exportar para restaurar los bucles tras verificar la reproducción. Sin él se mantienen separados los clips.
- ZH · OSTFP 1.2/2.0 的 `resolveAudioLoops` 将 24 kHz 下周期 0.2 秒、总长 0.5 秒的录音展开为共享 WAV 的 4800、4800、2400 帧。淡入淡出保留在两端。音频区间合计最多 256 个。请把 report.audioLoopSnapshot 和原始 OSTFP 字节一起保存。再次导出时传回映射，核对播放区间后恢复循环。省略时保留独立片段。


CLI · `--audio-loop-snapshot JSON` · [Python test](../../../sdk/python/tests/test_conversion_worker.py) · `test_production_audio_loops`

```python
for key in ("audioLoopSnapshot", "noteLoopSnapshot"):
    if key in header["report"]:
        req.setdefault("options", {})[key] = header["report"][key]
```

<a id="production-curves"></a>
### DAWproject · Track automation / トラックの音量とパン / Automatización de pista / 轨道自动化

```sh
python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --allow-note-only --ppq 960 --resolve-clip-timing --resolve-lane-automation --resolve-notes --gain-automation --accept-loss
python -m ostf_sdk.conversion_demo CLIENT INPUT.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --allow-note-only --gain-automation --accept-loss
```

- EN · In OSTFP 1.2/2.0, project clip curves onto the track and keep the WAV. A −12 dB point at beat 4 lands at tick 3840. Positive amplitude steps convert to dB. Zero and amplitude ramps are rejected. Original clip grouping is lost.
- JA · OSTFP 1.2・2.0では、WAVを保ち、クリップの音量とパンをトラック上の時刻に展開します。曲頭から4拍後の−12 dBは3840ティックです。正の振幅の段階変化はdBに換算します。振幅ゼロと振幅の直線補間は対象外です。元のクリップごとのまとまりは失われます。
- ES · En OSTFP 1.2/2.0 se conserva el WAV y se sitúan las curvas en la pista. A los 4 pulsos, −12 dB corresponde al tick 3840. Se convierten los escalones de amplitud positiva a dB. Se rechazan el cero y las rampas de amplitud. Se pierde la agrupación original.
- ZH · OSTFP 1.2/2.0 保留 WAV，并将片段音量和声像曲线展开到轨道。起点后 4 拍的 −12 dB 位于第 3840 tick。正振幅的阶梯变化转换为 dB。拒绝零振幅及振幅线性插值。原片段分组丢失。

[Pan](check_lane_pan.py) · [Volume](check_lane_volume.py) · [test_production_lane_automation](../../../sdk/python/tests/test_conversion_worker.py)

<a id="mixed-clip-pan"></a>
#### Mixed clip pan · クリップ内のパン補間 · Panorama mixto del clip · 片段内混合声像

- 日本語　保持と直線が混在するパンは、直線化すると制御点の間で音の位置が変わります。トラックとクリップで許可を分け、対象チャンネルを確認してから確定します。元の補間を編集するには原本を残します。
- English · Linearization changes pan between control points. Approve track and clip changes separately. Check affected channels before accepting. Preserve the original for editing.
- Español · La conversión a líneas cambia el panorama entre puntos. Autorice por separado la pista y el clip. Revise los canales y conserve el original.
- 中文　线性化会改变控制点之间的声像。分别授权轨道与片段操作，确认受影响的通道后再接受，并保留原件。

Use `python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --ppq 960 --gain-automation --resolve-clip-timing --resolve-lane-automation --linearize-local-pan`.
Review `LOCAL_PAN_LINEARIZED`, including the source path, parameter and channel ID, before repeating with `--accept-loss`.
For track pan use `--linearize-mixed-pan` instead. Neither option changes gain.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_mixed_pan_clocks Worker.test_mixed_pan_scope`.
The [mixed_pan_fixture](check_production_daw.py) uses two placements starting at ticks 1920 and 4800.

| Control | First tick | Second tick |
|---|---|---|
| Clip peak at 0.75 seconds | 3230 | 5850 |
| Clip peak at 0.75 beats | 2640 | 5520 |
| Track endpoints at 0.5 and 2.5 seconds | 960 | 4280 |

<a id="mixed-pan-tail"></a>
#### Mixed pan and trailing points · パンの補間と末尾 · Panorama y duración · 声像与末尾

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --ppq 960 --linearize-mixed-pan --extend-automation-tail --accept-loss`

- EN · The flags are independent. The first changes mixed pan curves to linear and can change playback between points. Review `linearizedPanChannels`. The second keeps the point at tick 4800 by extending a shorter score to 4801 ticks. Notes and WAVs stay the same length.
- JA · 2つの指定は個別に使えます。前者は段階補間と直線補間が混ざるパンを直線にそろえるため、点の間で聞こえる位置が変わります。`linearizedPanChannels` で対象を確認してください。後者は4800ティック目の点を残すため、短いスコアを4801ティックまで延長します。音符やWAVの長さは変えません。
- ES · Las opciones son independientes. La primera convierte el panorama mixto a interpolación lineal y puede cambiar el sonido entre puntos. Revise `linearizedPanChannels`. La segunda alarga la partitura a 4801 ticks para incluir el punto 4800 sin alargar las notas ni los WAV.
- ZH · 两个选项可单独使用。前者将混合声像曲线改为线性插值，可能改变点之间的听感。请检查 `linearizedPanChannels`。后者将较短的时间线延长至 4801 tick，以保留第 4800 tick 的点。音符和 WAV 时长不变。

[Test](../../../sdk/python/tests/test_conversion_worker.py) · `test_production_mixed_pan_tail`

#### [Target IDs · 適用先ID · ID de destino · 目标 ID](check_routed_automation.py)

`python examples/sdk/conversion-host/check_routed_automation.py`

- EN · Two tracks share a name and WAV. With `resolveClipTiming` and `resolveLaneAutomation`, the parameter IDs place pan at −0.75 and +0.75. Only the first track receives the gain curve. Duplicate targets stop conversion. Add `--resolve-audio-loops` to the print example below for direct WAV loops. The print consumes the loop and keeps the second track’s original WAV.
- JA · 同名の2トラックが同じWAVを使います。`resolveClipTiming` と `resolveLaneAutomation` を指定すると、適用先IDに従ってパンを−0.75と＋0.75に設定し、音量曲線は1本目にだけ適用します。同じ対象への重複指定は停止します。下の例に `--resolve-audio-loops` を加えると録音の繰り返しもWAVに反映します。ループ設定は失われ、2本目のWAVは元のままです。
- ES · Dos pistas comparten nombre y WAV. Con `resolveClipTiming` y `resolveLaneAutomation`, los ID asignan el panorama a −0,75 y +0,75 y el volumen solo a la primera pista. Se rechazan destinos duplicados. Añada `--resolve-audio-loops` al ejemplo siguiente para imprimir bucles. Se pierde el bucle editable y se conserva el WAV original de la segunda pista.
- ZH · 两条同名轨道共用一个 WAV。启用 `resolveClipTiming` 和 `resolveLaneAutomation` 后，按参数 ID 将声像设为 −0.75 和 +0.75，音量曲线仅作用于第一轨。重复目标会停止转换。在下例添加 `--resolve-audio-loops` 可写入录音循环。循环设置丢失，第二轨的 WAV 保持原样。

#### PCM24 · Volume / 音量 / Volumen / 音量

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --ppq 960 --resolve-clip-timing --resolve-lane-automation --render-regions --render-volume-automation --accept-loss`

- EN · To print amplitude ramps or silence, use both render flags and omit `--gain-automation`. Check clipping. The affected WAVs become PCM24, the fader returns to unity and pan stays editable. The fixture spans 3000 frames at 120 BPM and 4000 at 90 BPM.
- JA · 振幅の直線変化や無音をWAVに反映するには、上記の2つのレンダー指定を併用し、`--gain-automation` は省きます。クリッピングを確認してください。対象のWAVはPCM24になり、音量は0 dBに戻り、パンは編集できます。試験例は120 BPMで3000フレーム、90 BPMで4000フレームです。
- ES · Para imprimir rampas o silencio use las dos opciones de renderizado y omita `--gain-automation`. Compruebe la saturación. Los WAV afectados pasan a PCM24, el volumen vuelve a 0 dB y el panorama sigue editable. El ejemplo abarca 3000 fotogramas a 120 BPM y 4000 a 90 BPM.
- ZH · 写入振幅线性变化或静音时同时启用上述两个渲染选项，省略 `--gain-automation`。请检查削波。目标 WAV 转为 PCM24，音量回到 0 dB，声像仍可编辑。示例在 120 BPM 下有 3000 帧，在 90 BPM 下有 4000 帧。

### DAWproject · Warp markers / 伸縮マーカー / Marcadores de ajuste / 伸缩标记

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --ppq 960 --split-warp-markers --accept-loss`

`python -m ostf_sdk.conversion_demo CLIENT INPUT.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --warp-snapshot JSON --accept-loss`

- EN · Substitute the import report’s `warpSnapshot` object for JSON. OSTFP 1.2/2.0 keeps the WAV. At 960 PPQ and 24 kHz, a marker at 0.5 beats and 0.125 seconds splits the clip at local tick 480 and source frame 3000. Without the map, export creates separate clips. Check playback at segment boundaries.
- JA · JSON には取込レポートの `warpSnapshot` を渡します。OSTFP 1.2・2.0 ともにWAVを保持します。960 PPQ・24 kHz では、0.5拍・0.125秒のマーカーでクリップ先頭から480ティック、素材先頭から3000フレームの位置に区切ります。対応表なしで再書出すると別クリップになります。境界での音のつながりは試聴してください。
- ES · Sustituya JSON por `warpSnapshot` del informe. OSTFP 1.2/2.0 conserva el WAV. A 960 PPQ y 24 kHz, 0,5 pulsos y 0,125 s corresponden al tick local 480 y al fotograma 3000 del WAV. Sin el mapa se exportan clips separados. Compruebe el sonido en las uniones.
- ZH · 用导入报告的 `warpSnapshot` 替换 JSON。OSTFP 1.2/2.0 保留 WAV。在 960 PPQ、24 kHz 下，0.5 拍和 0.125 秒对应片段内第 480 tick 和源文件第 3000 帧。省略映射时分别导出片段。请试听分段边界。

### DAWproject · Clip timing / クリップの位置 / Posición de clips / 片段位置

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --ppq 960 --resolve-clip-timing --accept-loss`

- EN · With `resolveClipTiming`, OSTFP 1.2/2.0 imports nested clips at absolute positions and expands shared references. At 24 kHz the range 0.10–0.35 s starts at frame 2400 and spans 6000 frames. Re-export keeps the WAV and playback positions. Pass the optional report.audioLayoutSnapshot with unchanged OSTFP bytes to recover self-contained native WAV groups and local references. Omit it for separate clips.
- JA · `resolveClipTiming` でOSTFP 1.2・2.0に取り込むと、入れ子のクリップを曲頭からの位置に展開します。同じ録音を参照する0.10〜0.35秒の区間は、24 kHzで開始2400フレーム、長さ6000フレームです。再書出ではWAVと再生位置を保ちます。取込時の report.audioLayoutSnapshot があれば、未変更のOSTFPと一緒に渡すと、同じグループ内のWAVの親子関係と共有参照を復元します。省略時は別クリップになります。
- ES · Con `resolveClipTiming`, OSTFP 1.2/2.0 importa clips anidados en posiciones absolutas y expande referencias. A 24 kHz, el tramo 0,10–0,35 s empieza en el fotograma 2400 y dura 6000. Se conservan el WAV y las posiciones. Envíe report.audioLayoutSnapshot, si está disponible, junto al OSTFP sin cambios para recuperar grupos WAV nativos y referencias locales. Sin él se exportan clips separados.
- ZH · 使用 `resolveClipTiming` 导入 OSTFP 1.2/2.0 时，嵌套片段展开为绝对位置。24 kHz 共享录音的 0.10–0.35 秒区间从第 2400 帧开始，长度 6000 帧。再次导出保留 WAV 和播放位置。若有 report.audioLayoutSnapshot，请与未修改的 OSTFP 一起传回，恢复组内 WAV 层级和共享引用。省略时分别导出片段。

CLI · `--audio-layout-snapshot JSON` · [Python test](../../../sdk/python/tests/test_conversion_worker.py) · `test_production_clip_timing`

```python
layout = header["report"].get("audioLayoutSnapshot")
if layout is not None:
    req.setdefault("options", {})["audioLayoutSnapshot"] = layout
```

### [Current mix · 編集中のミキサー · Mezcla actual · 当前混音](check_daw_mix_snapshot.py)

`python examples/sdk/conversion-host/check_daw_mix_snapshot.py`

```python
from hashlib import sha256
from ostf_sdk import conversion_worker as worker

mix = dict(sourceSha256=sha256(data).hexdigest(),
           tracks={"t1": dict(gainDb=-3, pan=0.75, mute=False, solo=True, midiChannel=7)},
           master=dict(gainDb=-2.5, mute=False))
req = dict(source="ostf@5.2.0", target=worker.DAW,
           options=dict(profile="score-daw-v1", mixSnapshot=mix))
# Optional, for a score lasting at least 1920 ticks
mix["tracks"]["t1"]["panAutomation"] = dict(interpolation="linear", points=[
    dict(atTick=480, value=.5), dict(atTick=1920, value=-.5)])
review, candidate = worker.prepare(req, data)
```

- EN · Capture the current score bytes and mixer together. Core 5.2 and 6.0 export with score-daw-v1. Use production-daw-v1 for OSTFP 1.2 or 2.0 and hash the complete ZIP. If either changes, restart preview. The host decides whether to save the candidate.
- JA · 編集中のスコアとミキサーを同時に取得します。Core 5.2・6.0 の書出には score-daw-v1、OSTFP 1.2・2.0 には production-daw-v1 を指定します。OSTFP では ZIP 全体のハッシュを使います。どちらかが変わったら再プレビューし、候補の保存はホストで判断します。
- ES · Capture la partitura y la mezcla a la vez. Para Core 5.2 y 6.0 use score-daw-v1. Para OSTFP 1.2 y 2.0 use production-daw-v1 y el hash del ZIP completo. Repita la vista previa tras cualquier cambio. El anfitrión decide si guarda el resultado.
- ZH · 同时获取当前乐谱和混音设置。Core 5.2 和 6.0 导出使用 score-daw-v1。OSTFP 1.2 和 2.0 使用 production-daw-v1 和整个 ZIP 的哈希值。任一输入变化后重新预览，由宿主决定是否保存。

`python -m ostf_sdk.conversion_demo CLIENT INPUT.ostf ostf@5.2.0 dawproject@1.0 --score-daw --mix-snapshot MIX_JSON`

- EN · Query `mixSnapshotPan`. Omit `panAutomation` to keep the saved curve. Supply step or linear points in score ticks to replace it, or JSON null to remove it. The static pan applies before the first point.
- JA · mixSnapshotPan を確認します。panAutomation の省略で既存の曲線を保持し、step または linear の点列で置換します。時刻はスコアのティックです。明示的な null で解除します。最初の点より前は固定のパン値を使います。
- ES · Consulte mixSnapshotPan. Omita panAutomation para conservar la curva, sustituya sus puntos en ticks con step o linear o use null para quitarla. Antes del primer punto se aplica el panorama fijo.
- ZH · 查询 mixSnapshotPan。省略 panAutomation 会保留原曲线，使用乐谱 tick 指定 step 或 linear 点列可替换曲线。显式 null 会移除曲线。首点前使用固定声像。

Pass the JSON object as one argument. See [fields and errors](../../../sdk/API_REFERENCE.md#dawproject-mix-snapshot).


[DAWproject drum mapping · ドラムの割り当て · Percusión · 鼓轨映射](check_daw_drums.py)

`python examples/sdk/conversion-host/check_daw_drums.py`

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostf@6.0.0 --score-daw --ppq 960 --drum-channel 10 --drum-mapping gm1`

- EN · Use `{"drumChannels":[10],"drumMapping":"gm1"}` for a dedicated General MIDI drum track. Without a selection, tracks stay melodic. Mixed channels stay melodic with a warning. Review the mapping before accepting. Sound libraries are excluded.
- 日本語 · GMドラム用にチャンネル10を指定する例です。指定を省略すると旋律トラックのままです。複数チャンネルの混在時は警告し、音高を保持します。確定前に割り当てを確認してください。音源本体は移しません。
- ES · El ejemplo asigna el canal 10 a la percusión GM. Sin selección se conservan las pistas melódicas. Los canales mezclados mantienen las alturas con un aviso. Revise la asignación antes de aceptar. Se excluyen las bibliotecas de sonidos.
- 中文 · 示例将通道 10 指定为 GM 鼓轨。未指定时保留旋律轨。多通道混合时保留音高并发出警告。确认前检查映射，不转移音色库。


[check_score_daw.py](check_score_daw.py) · Windows x64 · Python 3.12 · C++20

- 日本語　テンポと拍子が変わるスコアをクリップ単位で交換します。従来経路は変更せず、能力照会で `scoreProfile` を確認して選択します。読込PPQは明示してください。区間の終端は次のマーカーか曲末から復元します。歌詞・音源設定・ミックス・元のIDは復元できません。音声と連続的なテンポ変化は対象外です。
- English · Select this profile after checking route `scoreProfile` to exchange clips across step tempo and meter changes. Existing defaults remain. Supply the import PPQ. Sections end at the next marker or song end. Lyrics, instruments, mixer state and IDs are lost. Audio and tempo ramps are unsupported.
- Español · Consulte `scoreProfile` y seleccione el perfil para intercambiar clips con cambios de tempo por pasos y de compás. Se mantienen los valores anteriores. Indique el PPQ al importar. Cada sección termina en el marcador siguiente o al final. Se pierden letra, instrumentos, mezcla e identificadores. Sin audio ni rampas de tempo.
- 简体中文 · 查询 `scoreProfile` 后选择此模式，交换含阶梯速度和拍号变化的片段。原默认路径不变。导入时请指定 PPQ。段落结束位置取下一标记或曲末。歌词、乐器、混音和原标识不保留。不支持音频和连续变速。

```sh
python check_score_daw.py
python -c "import check_score_daw as t; t.Path('dynamic.ostf').open('xb').write(t.fixture())"
python -m ostf_sdk.conversion_demo ./client.exe dynamic.ostf ostf@6.0.0 dawproject@1.0 --score-daw --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe notes.dawproject dawproject@1.0 ostf@6.0.0 --score-daw --ppq 960 --accept-loss
```

The demo verifies bytes in memory. For the last command supply a separately saved candidate as `notes.dawproject`. The fixture uses 960 PPQ, 120 → 87.5 BPM at tick 2880, 4/4 → 3/4 at 3840, two tracks, four clips and a silent tail to 7680. Compare note start, gate, key, channel, velocity and release velocity exactly. An empty interval represents trailing silence.

Use `options.profile="score-daw-v1"` in both directions. Export selects up to 64 melodic or MIDI-mapped drum tracks via optional top-level `trackIds`, up to 60000 notes total within existing archive and frame limits. Missing velocity uses `options.missingVelocity` (default 92). Import uses `options.ppq` from 1 to 960000 (default 480). An error over 0.000001 tick returns `OFF_GRID`. Fractional velocities round to MIDI with a warning. `RAMP`, `DISABLED_NOTE` or `AUDIO` require a different route. Keep the original and review losses even when the projected score passes readback. The same worker profile can export the score member of an OSTFP 2.0.0 package.

<a id="production-daw"></a>
## production-daw-v1

[Silent faders · フェーダーの無音位置 · Faders en silencio · 推子静音位置](check_daw_silence.py)

`python examples/sdk/conversion-host/check_daw_silence.py`

`python -m ostf_sdk.conversion_demo CLIENT INPUT.dawproject dawproject@1.0 ostfp@2.0.0 --production-daw --allow-note-only --ppq 960 --zero-gain-at-minus-100-db`

- EN · Set `zeroGainAtMinus100Db: true` both ways only if the host reserves −100 dB for silence on track, bus and master faders. Mute stays independent. A finite −100 dB input from DAWproject conflicts with that convention.
- JA · ホストがトラック、バス、マスターの −100 dB を無音専用にする場合に限り、往復とも有効にします。ミュートは独立です。DAWproject で有限の −100 dB を使う場合は無効にします。
- ES · Active la opción en ambos sentidos solo si el anfitrión reserva −100 dB para el silencio en pistas, buses y máster. El mute es independiente. Desactívela para −100 dB finitos en DAWproject.
- ZH · 仅当宿主将音轨、总线和主输出的 −100 dB 专用于静音时，双向启用此选项。静音开关独立。DAWproject 中有限的 −100 dB 需关闭此选项。


[check_production_daw.py](check_production_daw.py) · Windows x64 · Python 3.12 · C++20 · Development

| DAWproject 1.0 | OSTFP | Core | Production Session |
|---|---|---|---|
| ↔ | 2.0.0 | 6.0.0 | 0.8.0 |
| ↔ | 1.2.0 | 5.2.0 | 0.5.0 |

- 日本語　録音とノートを別トラックで交換します。OSTFP 1.2では音声付きの変換が既定です。2.0は `--production-daw` を指定しない場合、スコアだけを変換します。ステップ・直線のパンをトラックごとに往復できます。元のIDと音声区間名は変わります。1.2のホスト固有設定は既定で変換を停止し、明示的に省略する場合も警告します。
- English · Exchange recordings and notes on separate tracks. The 1.2 route includes audio by default. For 2.0 use `--production-daw` to include audio. Both editions exchange step and linear track pan. Original IDs and region names change. Host extensions in 1.2 block export unless explicitly omitted with a warning.
- Español · Intercambie grabaciones y notas en pistas separadas. La ruta 1.2 incluye audio por defecto. En 2.0 use `--production-daw` para incluirlo. Ambas ediciones conservan el panorama por pasos o lineal. Cambian los identificadores y nombres de región. Las extensiones del anfitrión en 1.2 bloquean la exportación salvo omisión expresa con aviso.
- 简体中文 · 分轨交换录音和音符。OSTFP 1.2 默认包含音频。2.0 需指定 `--production-daw` 才包含音频。两版均可往返保留阶梯或线性声像。原标识和区间名会变化。1.2 遇到宿主扩展时默认停止，明确选择省略时会提示损失。

The 1.2 route checks the 5.2 score and Production Session 0.5 hashes, asset bindings, WAV bytes, channel references and crop bounds. Only one production document is supported. Audio sources, if present, must be embedded. No external file is loaded. A single recording can feed several regions. The writer builds new documents from clips, limits meter components to 64 and rechecks every member. These checks cover the projection, not every legacy schema rule.

```sh
python check_production_daw.py --large-media
python -c "import check_production_daw as t; open('mixed.ostfp','xb').write(t.fixture()); open('mixed.dawproject','xb').write(t.worker.prepare(t.EXPORT,t.fixture())[1]); open('editable.ostfp','xb').write(t.worker.prepare(dict(t.IMPORT,target='ostfp@1.2.0'),open('mixed.dawproject','rb').read())[1])"
python -m ostf_sdk.conversion_demo ./client.exe mixed.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe editable.ostfp ostfp@1.2.0 dawproject@1.0 --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe mixed.dawproject dawproject@1.0 ostfp@2.0.0 --ppq 960 --project-id mixed --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe mixed.dawproject dawproject@1.0 ostfp@1.2.0 --ppq 960 --project-id mixed --accept-loss
```

The demo compares preview and acceptance in memory. Hosts own saving. The optional large test uses 6 MiB of deterministic noise as a byte fixture. Do not audition it. It checks the default frame refusal and both package targets in large mode. Inspect the route's `productionProfile` on export and `profile` on import. The published 1.1.29 package predates this addition. Existing score-only defaults are unchanged. Existing score clock and gate limits apply, including an import grid tolerance of 0.000001 tick. Pass the original PPQ explicitly when known. Import defaults to 480 PPQ and a project ID derived from the first 24 hex characters of the input SHA-256.

Use one matching Production Session with direct master outputs or [stereo routing](#production-routing), by default at least one native or [fitted](#production-timing) mono or stereo PCM WAV region and optional melodic notes on separate tracks. See [recordings without notes](#recordings-only) and [notes without recordings](#note-mix). Track-linked and independent audio channels export. Import produces track-linked channels. Up to 64 regular tracks, 64 WAV assets and 256 regions within the frame budget. Use `--large-media` on both ends for the larger limits above. Check bindings and hashes before export. The output is a new projection. Keep the original for other companions, unused media, original IDs, colors, lyrics and expression. No plug-in or audible playback claim.

| Fixture | Expected after reopening |
|---|---|
| 960 PPQ, two melodic tracks, one recording | Four notes, 120 → 87.5 BPM, 4/4 → 3/4 |
| 24 kHz mono, 48,044 bytes | Identical shared WAV, start frames 1000 and 5000, lengths 12000 and 14400 |
| Regions at 480 and 3360 ticks | 960 and 840 ticks, fades 48 and 96 ticks, second muted |
| First strip | −6 dB within 0.00001 dB, pan −0.25 within 0.000001 |

A note and recording on one track (`HYBRID_TRACK`), unprinted nonzero region gain (`REGION_EDIT`), an inconsistent crop (`SOURCE_WINDOW`) and off-grid time (`OFF_GRID` or `FRAME_GRID`) require review. Do not replace a rejected production request with a score-only export. Use the separate arrangement exchange for loops or automation beyond track pan. One pan curve per regular track is supported. DAWproject hold maps to step, linear maps to linear, and normalized pan maps to the range −1 to 1. Mixed interpolation within one curve is refused by default. See [mixed pan and trailing points](#mixed-pan-tail).

The fixture checks step pan on the first melodic track and linear pan on the recording. Both use ticks 0, 2880 and 4000 with values 0.25, −0.75 and 0.5. Check `report.panCurves` and `report.notPreserved`. For OSTFP 1.2, `options.omitHostExtensions=true` permits loss of private session settings only after the host reviews `HOST_EXTENSIONS_OMITTED`. An invalid digest, unbound WAV or unsupported routing still blocks the conversion.

<a id="production-routing"></a>
### Stereo routing · ステレオの信号経路 · Enrutamiento estéreo · 立体声路由

[check_daw_routing.py](check_daw_routing.py) · `production-daw-v1` · Windows x64 · C++20 / Python 3.12

- 日本語　複数トラックをまとめて音量調整するサブミックスと、センドで別の量を送るリターンを区別します。各8系統まで、出力先はマスターです。1.2への書き出しはフェーダー後の0 dB以下に限定します。接続先でバスを省略する場合があるため、再生前に出力先とミュートを確認してください。
- English · Submixes receive the track output. Returns receive an independent send. Up to eight of each feed the master. Export to 1.2 accepts only post-fader sends at or below 0 dB. Check destinations and mutes before playback because a receiving host may discard buses.
- Español · La submezcla recibe la salida de pista y el retorno recibe un envío independiente. Se admiten hasta ocho de cada tipo con salida al máster. Para 1.2 solo se admiten envíos posteriores al fader de hasta 0 dB. Compruebe destinos y silencios antes de reproducir porque el receptor puede omitir buses.
- 简体中文 · 子混音接收轨道输出，返回通道接收独立发送。两类各最多八路，均输出到主通道。写入 1.2 时仅支持不超过 0 dB 的推子后发送。接收端可能忽略总线，请在播放前核对输出和静音。

```sh
python check_daw_routing.py
python -c "import check_daw_routing as r; open('routed.ostfp','xb').write(r.fixture(r.routed))"
python -m ostf_sdk.conversion_demo ./client.exe routed.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --accept-loss
```

| Source | Output | Post-fader send |
|---|---|---|
| Part 1 | Band | Room −9 dB |
| Part 2 | Master | — |
| Mic | Band | Room −11 dB |
| Band (submix) | Master, −3 dB, muted | — |
| Room (effect return) | Master, −7 dB | — |

The return has no insert. Routing preserves paths and gains and does not synthesize an effect. The worker uses the destination channel ID. One bus cannot receive both outputs and sends. A production bus without incoming edges is classified as a submix. Bus and send identifiers are regenerated. Bus cascades, bus pan or solo, duplicate destinations, sends from buses, and unused DAWproject effect returns are refused. Inputs with unsupported devices still require review.

Check `maxSubmixes`, `maxReturns`, `sendTypes` and target `maxSendDb` on the production route. The 2.0 target accepts pre/post and −100 to +24 dB. The 1.2 target accepts post and −100 to 0 dB. For linear volume the conversion uses 20 log10(gain). Zero linear gain is refused. Disabled sends retain their level and enable flag in the file. A host may ignore disabled sends. Review `ROUTING_REQUIRES_HOST_SUPPORT` and `report.routing` before accepting. The report counts submixes, returns, sends, preFader and disabled separately from `report.tracks`. No audible mix verification.

<a id="production-timing"></a>
## DAWproject 1.0 ↔ OSTFP 1.2 / 2.0 · fit

[check_production_timing.py](check_production_timing.py) · Windows x64 · Python 3.12 · C++20

- 日本語　録音の6,000フレームを12,000フレーム分の長さに伸ばす例です。通常は元のWAVと音程維持の指定を残します。`--render-regions` で伸縮やゲインをPCM24に反映すると、その区間の伸縮やフェードを再編集できません。音程を保って書き出すには別途Stretchが必要です。
- English · Fit 6,000 source frames into 12,000 playback frames. Keep the original WAV and pitch policy by default. Printing with `--render-regions` commits timing, gain and fades to PCM24. Printing with pitch preservation requires the separate Stretch backend.
- Español · Ajuste 6000 fotogramas a 12 000. Por defecto se conservan el WAV y la política de tono. Con `--render-regions` el tiempo, la ganancia y los fundidos quedan fijados en PCM24. Para imprimir conservando el tono hace falta Stretch.
- 简体中文 · 将 6000 帧拉伸到 12000 帧。默认保留原始 WAV 和音高策略。`--render-regions` 将时间、增益和淡变写入 PCM24，之后无法单独编辑。保调渲染另需 Stretch。

```sh
python check_production_timing.py
python -c "import check_production_timing as t; open('fit.ostfp','xb').write(t.source('followRate'))"
python -m ostf_sdk.conversion_demo ./client.exe fit.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe fit.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --render-regions --accept-loss
```

| Mode | Source seconds → beats | Result |
|---|---|---|
| `followRate` ↔ `repitch` | 1000/24000 → 0, 7000/24000 → 1 | Half speed at 120 BPM |
| `preserve` ↔ `stretch` | Same two points | Keep pitch policy without loading DSP |
| `renderRegions=true` | Same input | New 12,000-frame WAV, applied fades cleared |

Use the [production profile](#production-daw). Two markers must span the clip, starting at beat zero, with source times within 0.000001 frame of the sample grid (`FRAME_GRID`). Review `WARP_PRINT_REQUIRED` for extra markers or trims. Never retry automatically. On import the boolean option prints all supported Warps. On export it prints all fitted regions and native regions with gain (−100 to +24 dB) or mismatched frame counts. At most 64 prints (`RENDER_REGIONS`) within clip budgets. Pitch-preserving prints need [Stretch](build_clip_stretch.py) (`STRETCH_REQUIRED`). Inspect `report.editableFitRegions`, `report.renderedRegions`, `REGIONS_PRINTED`, `PCM_CLIPPED` and `report.notPreserved` before accepting. Keep originals for handles and editing. Unaffected regions can still share the original WAV.

**ja** ミュートした処理区間の無音出力は任意。共有WAVに注意。 無音出力指定で音程追従・維持とも各26,400サンプルが標準出力と一致。共有WAVや未処理区間は残るため音声の削除は保証しません。

**en** Optional silence for muted prints. Shared WAV may remain. Opt-in silence matched native export for 26,400 samples per pitch mode. Shared WAV and unprinted clips can remain. No redaction guarantee.

**es** Silencio opcional al imprimir. Puede quedar WAV compartido. El silencio opcional coincidió con la salida nativa en 26 400 muestras por modo de tono. Pueden quedar WAV compartidos y regiones sin procesar. No garantiza eliminar audio.

**zh** 可选将静音区间渲染为无声。共享 WAV 可能保留。 启用无声输出后两种音高模式各 26,400 个采样均与原生导出相同。共享 WAV 和未渲染区间仍可能保留，不能保证删除音频。

### `silenceMutedPrints` · OSTFP → DAWproject

To exchange a printed clip that should stay silent when re-enabled, check for both `renderRegions` and `silenceMutedPrints` in the route options. Set both to true. The default false keeps mute reversible. True without printing or a non-boolean value fails with `OPTION`. This option never forces additional prints. Track mute and solo do not select clips. Each affected clip keeps `enable=false` and receives a silent WAV of identical rate, channels and frame count. Check `report.renderedRegions[].silenced`, `MUTED_REGION_SILENCED` with the region path and `report.notPreserved`. Existing DSP prerequisites and limits still apply. Keep the original and review shared sources before distribution.

```sh
python -c "import check_production_timing as t; open('muted.ostfp','xb').write(t.gain(t.source(), mute=True))"
python -m ostf_sdk.conversion_demo ./client.exe muted.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --render-regions --silence-muted-prints --accept-loss
```

<a id="recordings-only"></a>
## DAWproject 1.0 ↔ OSTFP 1.2 / 2.0 · audioOnly

- 日本語　歌や楽器の録音だけを、仮のノートを追加せず交換できます。録音の終わりから曲末までの空白は、音を含まない区間として残します。2.0の書き出しでは `--production-daw` を指定します。
- English · Exchange recordings without adding notes. An empty interval keeps the trailing silence after the last take. Select `--production-daw` for 2.0 export.
- Español · Intercambie grabaciones sin añadir notas. Un intervalo vacío conserva el silencio tras la última toma. Para exportar desde 2.0, use `--production-daw`.
- 简体中文 · 仅交换录音，无需添加音符。最后一段录音到曲末的空白由空区间保留。从 2.0 导出时请指定 `--production-daw`。

Check the route capability `audioOnly: true` for [production-daw-v1](#production-daw). It is a capability, not a request option. Keep the score and at least one track even when its note clips are empty. Use at least one bound audio region. Missing recordings (`NO_AUDIO`) and a track combining note clips with recordings (`HYBRID_TRACK` on export) remain unsupported. The score-only profile still rejects a score without notes (`NO_NOTES`). Reopen using the source PPQ. Inspect `report.notes`, `report.audioRegions` and loss warnings before saving a copy.

```sh
python check_production_daw.py
python -c "import check_production_daw as t; b=t.fixture(t.recordings,audio_only=True); open('mic.ostfp','xb').write(b); open('mic.dawproject','xb').write(t.worker.prepare(t.EXPORT,b)[1])"
python -m ostf_sdk.conversion_demo ./client.exe mic.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe mic.dawproject dawproject@1.0 ostfp@1.2.0 --ppq 960 --accept-loss
```

[Fixture](check_production_daw.py) · Windows x64 · 960 PPQ · 24 kHz mono PCM16

| Ticks | Source frames | Playback |
|---|---|---|
| 480–1440 | 1000–13000 | First region |
| 3360–4200 | 5000–19400 | Second region muted |
| 4200–7680 | None | Empty tail, 3.625 beats |

The two-track boundary test uses the same WAV with an independent second channel. It ends at tick 4200 with exactly two audio clips. Both editions reuse one embedded WAV. These checks compare file content. They do not measure playback.

<a id="note-mix"></a>
## DAWproject 1.0 ↔ OSTFP 1.2 / 2.0 · allowNoteOnly

- 日本語　録音のない曲でも、ノートと一緒にミキサー設定を渡せます。両方向で `--allow-note-only` を指定します。OSTFP 2.0からの書き出しには `--production-daw` も必要です。音源やプラグインは移りません。
- English · Keep mixer settings with notes when there are no recordings. Pass `--allow-note-only` both ways. Also select `--production-daw` for 2.0 export. Instruments and plug-ins are outside this exchange.
- Español · Conserve la mezcla junto con las notas sin grabaciones. Use `--allow-note-only` en ambas direcciones y añada `--production-daw` para exportar desde 2.0. No se transfieren instrumentos ni complementos.
- 简体中文 · 无录音时也可随音符交换混音设置。双向均需指定 `--allow-note-only`，从 2.0 导出时还需 `--production-daw`。不传输乐器或插件。

Check the production route's options for `allowNoteOnly` (boolean, default false). Without it, a production conversion with no recordings returns `NO_AUDIO`. With it, a session without recordings needs notes (`NO_NOTES`), no unreferenced session audio (`UNUSED_AUDIO` on export) and the usual channel bindings. Non-boolean input fails with `OPTION`. Existing audio paths remain active when recordings exist. A bare score still uses the score route. Review the projection and loss warnings before accepting.

```sh
python check_production_daw.py
python -c "import check_production_daw as t; b=t.note_mix(); open('parts.ostfp','xb').write(b); open('parts.dawproject','xb').write(t.worker.prepare(t.with_notes(t.EXPORT),b)[1])"
python -m ostf_sdk.conversion_demo ./client.exe parts.ostfp ostfp@2.0.0 dawproject@1.0 --production-daw --allow-note-only --accept-loss
python -m ostf_sdk.conversion_demo ./client.exe parts.dawproject dawproject@1.0 ostfp@1.2.0 --ppq 960 --allow-note-only --accept-loss
```

[Fixture](check_production_daw.py) · Windows x64 · 960 PPQ · 4 notes · 0 WAV

| Track | Gain | Pan | Mute |
|---|---|---|---|
| Part 1 | −6 dB | Step | Off |
| Part 2 | −3 dB | Linear | On |

The fixture compares gain within 0.00001 dB, static pan within 0.000001 and the six automation points exactly. Both package versions are reopened. No playback claim.

<a id="active-lyrics"></a>
<a id="loop-tail"></a>
## DAWproject · noteLoopTicks + includeEventEnds

- English · A verified loop can play alongside a sustained note in a different clip. Only the latter grows. If the loop itself needs a longer window, keep the original route (`unsupported/LOOP_CLIP_TAIL` at the clip duration).
- 日本語 · 伴奏をループさせたまま、別クリップの歌の末尾を延ばせます。ループ自体の延長が必要な場合は `LOOP_CLIP_TAIL` を返すため、元の経路を維持します。
- Español · El bucle conserva su duración mientras se prolonga la última nota de otro clip. Si el propio bucle necesita ampliarse, conserve la ruta original ante `LOOP_CLIP_TAIL`.
- 简体中文 · 伴奏循环保持原长，另一个片段可延长至尾音结束。若循环本身需要延长，遇到 `LOOP_CLIP_TAIL` 时保留原转换路径。

```python
from check_vocal_comps import loop_tail_fixture, worker
request, score = loop_tail_fixture()
info, archive = worker.prepare(request, score)
assert info["report"]["extendedClips"] == info["report"]["noteLoops"] == 1
```

[Worker.test_loop_and_comp_tail](../../../sdk/python/tests/test_conversion_worker.py) · Windows x64 · 960 PPQ · B 7440 → 7680 · 8 × 960 · `LOOP_MISMATCH` on altered velocity.

<a id="score-extent"></a>
## voices-v1 / score-daw-v1 · includeEventEnds

A clip can end before the last note stops. Check the route for `includeEventEnds` and enable it to extend a saved duration. If `timeline.duration` is absent, the worker automatically derives the [score end](#midi-extent) from all tracks, up to 2147483647 ticks. Read `report.scoreExtentTick` in source PPQ. The last note need not fill the whole song.

```python
from check_vocal_lanes import tail_fixture, worker

data = tail_fixture(nominal=True)
for target in (*worker.arrangement.TARGETS, worker.DAW):
    opts = dict(profile="score-daw-v1") if target == worker.DAW else dict(profile="voices-v1", parts="all")
    opts["includeEventEnds"] = True
    info, output = worker.prepare(dict(source=worker.CORE, target=target, options=opts), data)
    assert info["report"]["scoreExtentTick"] == 1680
```

| PPQ 480 | Start / 開始 / Inicio / 开头 | End / 終了 / Fin / 结束 |
|---|---:|---:|
| Source clip | 480 | 1440 |
| Last note | 960 | 1680 |
| DAWproject clip | 0 | 1680 |

The pickup starts at tick 0. The clip expands on both sides. The three note starts stay at 0, 480 and 960. SVP 113, VSQX 4 and USTX 0.6 carry the same gates without the original clip grouping. See `Worker.test_export_event_ends` for readback. Use `--include-event-ends` with `--score-daw` or `--parts all`. This option does not authorize extending loop windows, take selections, performance plans or production audio. Keep the original route on refusal.

日本語 · 曲長がない場合は全トラックから曲末を求めます。指定済みの曲長を越える音符を残す場合はこの設定を有効にします。例では先行音と最後の音符に合わせ、DAWprojectのクリップを両側に広げます。歌声3形式には発音区間を渡します。

Español · Si falta la duración, se calcula el final con todas las pistas. Active la opción para conservar notas que superen el final declarado. El ejemplo amplía ambos extremos del clip DAWproject sin mover las notas. Los tres formatos vocales mantienen los intervalos de las notas.

简体中文 · 未指定曲长时按所有轨道计算结束位置。启用此选项可保留超过原曲长的音符。示例将 DAWproject 片段两端扩展，保留原音符位置。三种歌声格式保留音符起止时间。

<a id="clip-preroll"></a>
## Notes before a clip · クリップより前に鳴る音符 · Notas anticipadas · 片段前的音符

- 日本語　音符の開始位置がクリップ基準で負でも、曲頭以降に鳴り、クリップ終端までに終われば書き出せます。DAWprojectでは先行音までクリップの左端を広げます。音符の位置とクリップ終端は変わりません。
- English · A negative local onset is valid if the note starts at or after song zero and ends within the clip. DAWproject moves the output clip start to the earliest note, keeping the clip end and absolute note positions.
- Español · Una nota puede empezar antes del clip si no precede al inicio de la canción ni termina después del clip. DAWproject adelanta el borde izquierdo hasta la primera nota sin mover las notas ni el final.
- 中文　音符可早于片段开始，但不能早于歌曲起点或超过片段终点。DAWproject 将片段左边界提前至最早的音符，保留音符的绝对位置与片段终点。

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_clip_preroll`.
The [pickup_fixture](check_vocal_lanes.py) uses 480 PPQ. Add the clip start to each signed note start.

| Ticks | Clip interval | Note onsets relative to clip | Song onsets |
|---|---|---|---|
| Core 6.0 / OSTFP 2.0 | [480, 1440) | −480, 0, 480 | 0, 480, 960 |
| DAWproject 1.0 readback | [0, 1440) | 0, 480, 960 | 0, 480, 960 |

For `score-daw-v1` (CLI example `--score-daw`), review `CLIP_PREROLL`
at the first affected clip start and the boundary loss in `notPreserved`.
Earlier clips can now overlap. Do not infer the original left edge on import.
For `voices-v1` (`--parts all`), SVP 113, VSQX 4 and USTX 0.6 use
absolute endpoints before conversion to the output grid. Invalid time bounds
return `RANGE` for the score route and `VALUE` for vocals. This changes no
meter origin, tempo or repeat rules. Re-preview previously rejected inputs.

<a id="fixed-trigger-lyrics"></a>
### voices-v1 · fixedTriggerLyrics

SVP 113 / VSQX 4 / USTX 0.6 · `parts` + `activeLyrics: true` + `fixedTriggerLyrics: true`.
Check the route options first. Default false keeps the strict `PARTIAL_ALIGNMENT` refusal.
For partial alignments without a voice ID on one selected track, pair units before dropping trigger slots. An enabled initial trigger can consume the text of a held lyric, leaving only continuation marks. Disabled triggers skip that text in unequal groups. Muted clips also require `disabledClipLyrics`. Review `FIXED_TRIGGER_LYRICS`, `report.fixedTriggerLyricLinks` (a subset of filtered links) and `notPreserved` before acceptance. Voice-bound trigger links remain unsupported. The option requires a boolean and active filtering or returns `invalid/VALUE` when enabled incorrectly.

| Input / 入力 / Entrada / 输入 | First two lyrics / 冒頭2音 / Dos primeras / 前两音 |
|---|---|
| あ · お (trigger) · mi | あ · mi |
| あ (trigger) → held | - · - |
| あ (disabled trigger) → held | あ · - |

日本語 · 声部指定のない同一トラックの歌詞が音源切り替え用の音符をまたぐ場合に使います。切り替え音は歌わせません。先頭が有効な切り替え音の場合、伸ばす歌詞の本文が失われることがあります。警告と件数を確認してください。既定では変換を停止します。

Español · Para una alineación parcial sin voz en una sola pista, conserve el lugar del disparador sin cantarlo. Si empieza una sílaba sostenida, puede perderse el texto. Revise el aviso y el recuento. La opción está desactivada por defecto.

简体中文 · 同一轨道中未指定声部的歌词跨越触发音时，可保留其位置而不演唱。延音开头若为启用的触发音，歌词正文可能丢失。请核对警告和数量。默认关闭。

```sh
python check_active_lyrics.py
python -m ostf_sdk.conversion_demo ./client.exe input.ostf ostf@6.0.0 svp@113 --parts lead --active-lyrics --fixed-trigger-lyrics
```

<a id="disabled-clip-lyrics"></a>
## voices-v1 · disabledClipLyrics

- 日本語　無効なクリップをまたぐ歌詞では、音符をリンクの記載順に並べたまま対応を決めます。無効な音と、それに対応する音節を除きます。歌詞を伸ばす場合は残った最初の音に歌詞を置きます。
- English · For a link crossing a disabled clip, pair syllables in declared note order before removing the disabled positions. Grouped words begin on the first remaining note in that order.
- Español · Si el enlace atraviesa un clip desactivado, asigne las sílabas según el orden declarado antes de quitar las posiciones inactivas. El texto agrupado empieza en la primera nota restante de ese orden.
- 简体中文　遇到跨越禁用片段的歌词时，先按链接中声明的音符顺序配对，再删除禁用位置。合并歌词放在该顺序中首个保留的音符上。

Check the route options for `disabledClipLyrics`. Set it to true with
`activeLyrics=true` and explicit `parts` (CLI example flags
`--parts lead --active-lyrics --disabled-clip-lyrics`). Default false.
A non-boolean value or enabling without active lyrics returns `VALUE`.
Use only on the same selected melodic track without take groups or a
performance plan. Other partial clip omissions return `PARTIAL_ALIGNMENT`.
When a linked onset is unavailable, preserve the whole note ID list order.
Unit IDs still sort by start when all have times. Check `LYRIC_LINK_ORDER`
at the first affected alignment and `report.disabledClipLyricLinks`,
a subset of `filteredLyricLinks`. Preview again after changing the selection.

Run `python sdk/python/tests/test_conversion_worker.py Worker.test_voice_disabled_clip_lyrics`.
The [clipped example](check_active_lyrics.py) declares lead2, lead0, lead1,
with lead1 muted. The first two audible notes in time order are lead0 and
lead2. Their labels are お, あ for equal counts and -, あ for one grouped
unit. Check this order before accepting. Existing timing diagrams apply
because no note times change.

## voices-v1 · activeLyrics

- 日本語　歌詞の途中に無効な音があっても、後の音に歌詞をずらさずに書き出せます。音と歌詞が同数なら元の対応を残します。数が違う場合は歌詞をつなぎ、有効な先頭音に置き、残りを「-」にします。
- English · Keep the original syllable positions when a note is disabled. Unequal counts join the words on the first active note and put “-” on each following active note.
- Español · Mantenga la posición de las sílabas al desactivar notas. Si las cantidades difieren, se une el texto en la primera nota activa y se usa «-» en las siguientes.
- 简体中文 · 禁用音符时保留原来的音节对应关系。数量不等时将文字合并到首个有效音符，其余有效音符用“-”。

Check the route's `options` for `activeLyrics`. Use a boolean with [explicit parts](#voice-parts) on export to SVP 113, VSQX 4 or USTX 0.6. Default false. A partial alignment still returns `PARTIAL_ALIGNMENT` unless explicitly enabled. By default only disabled notes in enabled clips on the same selected track qualify. See [disabledClipLyrics](#disabled-clip-lyrics) for an explicit exception. For unscoped trigger links see [fixedTriggerLyrics](#fixed-trigger-lyrics). Cross-track omissions remain unsupported. Non-boolean values and true without `parts` return `VALUE`. Review `INACTIVE_LYRIC_NOTES` at the first affected alignment and `report.filteredLyricLinks` (omitted note references in partial alignments). A changed option requires a new preview. Phonemes and tuning remain outside this projection.

[Windows x64 fixture](check_active_lyrics.py) · notes 1 and 3 active, note 2 disabled

| Alignment | First active note | Last active note |
|---|---|---|
| Three units | あ | mi |
| One unit | あ | - |

```sh
python check_active_lyrics.py
python -c "import check_active_lyrics as a; open('inactive.ostf','xb').write(a.fixture())"
python -m ostf_sdk.conversion_demo ./client.exe inactive.ostf ostf@6.0.0 svp@113 --parts lead --active-lyrics --accept-loss
```

<a id="score-comps"></a>
## compSelections · SMF 0/1, DAWproject, SVP 113, VSQX 4, USTX 0.6

Use an existing MIDI comp for one export and keep the saved choice. Check `compSelections` in the route options. Pass the group and comp IDs, or a JSON null value to silence a group. Unlisted groups use the saved selection. For example, use [check_vocal_comps.py](check_vocal_comps.py) to compare the first note of each projected performance.

| solo | First MIDI pitch / 最初の音高 / Altura inicial / 起始音高 | Active notes / 発音数 / Notas activas / 发声音符 |
|---|---:|---:|
| A | 62 | 8 |
| B | 64 | 8 |

```python
from check_vocal_comps import tail_fixture, worker

source = tail_fixture()
opts = dict(compSelections={"solo": "B"}, includeEventEnds=True)
req = dict(source=worker.CORE, target="smf@1", trackIds=["lead"], options=opts)
meta, midi = worker.prepare(req, source)
assert meta["report"]["notes"] == 8
assert meta["report"]["compSelections"][0]["selectedCompId"] == "B"
```

- Use `--comp solo B` for SMF, add `--score-daw` for DAWproject, or add `--parts lead` for vocal export. See [vocal restrictions](#vocal-comps). No audio take selection or reconstruction from candidate recordings.
- **DAWproject keeps inactive clips.** Review `INACTIVE_CLIPS_RETAINED` before sharing. Clip enable flags select playback. The note count includes inactive material. For OSTFP 1.2 explicitly choose `score-daw-v1` to omit audio and mix state (`SCORE_ONLY`). The default remains `production-daw-v1`, which does not accept these comp overrides.
- With [includeEventEnds](#score-extent), an authored output may sustain through its clip boundary up to the next output of that comp or group end. Existing silence checks still apply. Unsupported tails return `CLIP_TAIL`. SMF and singing output omit disabled clips. With no active notes SMF requires explicit `allowEmptyPerformance`.
- Review `report.compSelections` and `COMP_OVERRIDE`. Unknown or unselected groups and unknown comp IDs return `invalid/COMP_SELECTION`. Conflicting saved flags return `invalid/TAKE_SAVED_MATERIAL_FLAG`. Changing selection after preview returns `stale/PREVIEW_CHANGED`. Omitting compSelections keeps existing export behavior.

日本語 · 保存済みの選択を変えずに、書き出すテイクの組み合わせを指定します。MIDIと歌声には有効なクリップの音符を渡します。DAWprojectには未選択のクリップも無効状態で残るため、共有前に確認してください。OSTFP 1.2のスコアだけを渡す場合は score-daw-v1 を明示します。

Español · Elija una combinación de tomas sin cambiar la guardada. MIDI y voz incluyen las notas activas. DAWproject conserva también los clips desactivados. Revise el contenido antes de compartirlo. Use score-daw-v1 para exportar solo la partitura de OSTFP 1.2.

简体中文 · 可为本次导出选择已有的组合，不改变保存的选择。MIDI 和歌声仅输出启用片段中的音符。DAWproject 还会保留未启用的片段，分享前请核对内容。仅导出 OSTFP 1.2 的乐谱时请明确指定 score-daw-v1。

<a id="vocal-comps"></a>
## voices-v1 · compSelections

- 日本語　複数のテイクから作った歌唱を、スコアの採用状態を変えずに書き出します。指定しなければ保存済みのコンプを使います。候補テイクから歌唱を再構成する処理はありません。反復ごとの切替やランダム選択は反映されません。
- English · Export an existing vocal comp without changing the saved choice. Omit the option for the saved comp. Output clips must already exist. Per-visit and live choices are not replayed.
- Español · Exporte una composición de tomas existente sin cambiar la selección guardada. Si omite la opción se usa la selección guardada. Deben existir los clips de salida. No se reproducen cambios por visita ni selecciones en directo.
- 简体中文 · 导出由多个录音版本组合的现有演唱，不更改已保存的选择。省略选项时采用保存的组合。必须已有输出片段，不模拟逐次重复或实时选择。

Check `options` on the SVP 113, VSQX 4 or USTX 0.6 **export** route. With explicit [parts](#voice-parts), pass a nonempty JSON object mapping take group IDs to comp IDs. Unlisted groups retain the saved selection. JSON null as a **value** silences that group. The CLI accepts repeated `--comp GROUP COMP` pairs for distinct groups. A group must belong to a selected non-drum track. These choices refer to MIDI note clips. Recorded WAV takes and pitch editing are outside this projection.

```json
{"profile":"voices-v1","parts":"lead","primaryTrackId":"lead","compSelections":{"solo":"B"}}
```

[Windows x64 fixture](check_vocal_comps.py) · 8 notes on the lead line

| Selection | First MIDI pitch | First two lyrics | Source |
|---|---|---|---|
| Saved A | 62 | あ · お | Unchanged |
| Export B | 64 | あ · お | Unchanged |

```sh
python check_vocal_comps.py
python -c "import check_vocal_comps as c; open('comp.ostf','xb').write(c.fixture())"
python -m ostf_sdk.conversion_demo ./client.exe comp.ostf ostf@6.0.0 svp@113 --parts lead --primary-track lead --comp solo B --accept-loss
```

Review `report.compSelections[]` for groupId, trackId, savedCompId and selectedCompId. These describe clip selection before the voice and part filters. `COMP_OVERRIDE` reports a changed choice. `STATIC_COMP` flags live or visit choices. Neither the selection history nor alternate clips travel with the exported notes. Changing a choice after preview requires another preview.

The saved state is checked even when overriding it. Conflicting flags (`TAKE_SAVED_MATERIAL_FLAG`), missing active comp (`TAKE_UNRESOLVED_ACTIVE_COMP`) and gaps (`TAKE_COMP_MAP_GAP`) identify the affected source path. Unknown selections return `COMP_SELECTION`. Overrides with clipChoices return `CLIP_CHOICES`. An entirely silent selection returns `NO_NOTES`. Limits are 256 groups, 100,000 audit checks and 24 KiB for the comp report. Keep the original for all editing.

<a id="vocal-visits"></a>
## voices-v1 · performancePlanId

- 日本語　繰り返しの1回目と2回目で異なる歌唱を使う場合、演奏計画のIDを指定すると再生順に音符と歌詞を並べて書き出します。再読込すると展開済みのスコアになります。元の反復構造や別テイクを残すには原本を保管してください。
- English · Export successive passes with different vocal comps in performance order. Reimport yields a linear score. Keep the source for repeat structure and alternate takes.
- Español · Exporte cada pasada con su combinación de tomas en el orden de interpretación. Al volver a importar obtiene una partitura lineal. Conserve el original para recuperar repeticiones y tomas alternativas.
- 简体中文 · 指定演奏计划，按演奏顺序导出各次重复所选的演唱组合和歌词。重新导入后得到展开的线性乐谱。请保留原件以保存重复结构和其他版本。

For SVP 113, VSQX 4 and USTX 0.6 export, check for `performancePlanId` in the route options. Supply a nonempty ID and explicit [parts](#voice-parts). Omit it for the saved timeline. The plan must be `orderedFinite` with resolved fixed or silent parts. Visit choices override the saved comp. A null choice silences that group. Live choices are omitted with a warning. Do not combine with [compSelections](#vocal-comps).

```json
{"profile":"voices-v1","parts":"lead","primaryTrackId":"lead","performancePlanId":"encore"}
```

[Windows x64 fixture](check_vocal_visits.py) · 960 PPQ → 480 PPQ on reimport

| Visit | Source ticks | Performance ticks | First pitch | Tempo and meter |
|---|---|---|---|---|
| first · A | [0, 7680) | [0, 7680) | 62 | 96 BPM 4/4 → 120 BPM 2/4 |
| second · B | [0, 7680) | [7680, 15360) | 64 | 96 BPM 4/4 → 120 BPM 2/4 |

```sh
python check_vocal_visits.py
python -c "import check_vocal_visits as v; open('visits.ostf','xb').write(v.fixture())"
python -m ostf_sdk.conversion_demo ./client.exe visits.ostf ostf@6.0.0 svp@113 --parts lead --primary-track lead --performance-plan encore --accept-loss
```

Visit ordinals determine playback order. Adjacent source sections within one visit preserve gates. Only onsets inside the source interval play. A gate ending beyond the interval is shortened (`VISIT_GATE_TRUNCATED`). Step tempo and meter resume at each segment. Off-bar meter changes are rejected. Check `FINITE_PLAN_RENDERED`, `report.performancePlan` (id, visits, segments, durationTicks in source PPQ) and loss warnings before acceptance. Trailing silence may not survive a note-only file.

Limits include 256 source segments, 100,000 traversal checks, 8,192 exported notes and 8192 lines (16 for VSQX). Unknown IDs return `PLAN_ID`, option conflicts `PLAN_OPTIONS`, nonfinite plans `PLAN_MODE`, excessive segments `PLAN_SEGMENTS`. Clip choices, probabilistic attacks, open parts and an entirely silent export are unsupported. Changing the plan requires a new preview.
