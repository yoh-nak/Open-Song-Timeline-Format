# Offline singing 0.2 · offline-selection/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/selection.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/selection.md) [![Español](../../../../../images/nav/lang-es.svg)](selection.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/selection.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/selection.md)

[Español](#es)


[複数ノートの母音再選択 / Reselect a held vowel / Cambiar la vocal sostenida / 重选延长元音](melisma.md#reselect)

[候補がない場合 / Empty alternatives / Sin alternativas / 无候选发音](preflight.md#timing-recovery)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Preflight](preflight.md) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Test](../../../../../../examples/sdk/offline-singing/check_selection.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

コーラスの接続先を変えた場合、conflicts は保存済みの選択のうち再利用できないものを示します。例では2件が該当します。同じ応答の recovery に、主旋律で再利用できる選択1件と、コーラスで選び直す4件が入ります。内訳は競合2件と、保存した一覧にない未選択2件です。reusableSelections に選び直した行を加え、offline-selection/1 として再送してください。候補が空の場合は発音設定や接続先を見直します。下図の数値は曲頭からのフレームです。コーラスの遅延256フレームを補正し、主旋律の先行子音と長い方の余韻を保持しました。試験用の母音 a は発音の推奨例ではありません。

DAWで歌詞ごとに発音を選び、元のスコアと声部別設定を残したまま試聴できます。診断の phonemeIssues から voiceId（親の声部）、unitId、selectionId を転記し、alternatives の配列を一つ選んで symbols に入れます。下の例では主旋律の「su」を一度選ぶと、伸ばした3音すべてに母音が反映されます。

--apply-ipa は合成前に全件を再照合します。古い選択や重複があれば終了コード3で一括拒否します。--strict で未解決があればコード2で止まります。残りを選んだら先の選択にも追加して再実行してください。通常モードで残った未対応区間は無音です。--inspect を外すと合成します。

<a id="en"></a>
## English

After rerouting the lower voice, conflicts lists only invalid saved rows. The same response includes recovery. Keep the lead row from reusableSelections and choose four lower rows (two conflicts and two unselected units). Submit the combined list as offline-selection/1. If alternatives is empty, review the policy or engine. The figure gives absolute frames after compensating 256 frames of latency. The early consonant and longer tail survive. The synthetic a variants are timing fixtures only.

Audition a pronunciation per lyric unit without editing the score or voice policies. Copy voiceId from the parent voice and unitId and selectionId from phonemeIssues. Copy one complete alternatives entry into symbols. A single lead choice supplies the vowel across three held notes.

The host rechecks the whole file before rendering. Stale or duplicate choices reject the batch with exit 3. With --strict, unresolved phones stop the run with exit 2. Append the remaining decisions to the same list and retry. Permissive mode silences unresolved intervals. Remove --inspect to render.

<a id="es"></a>
## Español

Al cambiar el motor del coro, conflicts identifica dos selecciones guardadas que ya no sirven. En la misma respuesta, recovery incluye una elección reutilizable de la voz principal y cuatro pendientes del coro (dos conflictos y dos sin seleccionar). Añada las cuatro a reusableSelections y envíe la lista como offline-selection/1. Si alternatives está vacío, revise los ajustes o el motor. El diagrama muestra posiciones absolutas tras compensar 256 muestras de latencia. Se mantienen la consonante anticipada y la cola más larga. La vocal a solo sirve para medir tiempos.

Para probar una pronunciación sin modificar la canción ni los ajustes, copie voiceId de la voz y unitId y selectionId de phonemeIssues. Copie una opción completa de alternatives en symbols. Una sola elección prolonga la vocal de «su» durante tres notas.

El anfitrión comprueba la lista antes de sintetizar. Si alguna selección ha caducado o está duplicada, rechaza todo el lote con el código 3. Con --strict, el código 2 indica fonemas pendientes en el informe. Añada las decisiones restantes a la lista y repita. El modo permisivo silencia los intervalos pendientes. Quite --inspect para sintetizar.

<a id="zh"></a>
## 简体中文

更换和声引擎后，conflicts 只列出两条失效的已保存选择。同一响应的 recovery 中有一条可复用的主旋律选择和四项待处理的和声发音（两项冲突、两项未选择）。将这四项选择与 reusableSelections 合并，以 offline-selection/1 重新提交。如果 alternatives 为空，请检查发音设置或更换引擎。下图为补偿 256 帧延迟后的绝对帧位置，保留了先行辅音和较长的尾音。测试元音 a 只用于验证时序。

可按歌词单元试听发音，原文件和声部设置保持不变。从声部复制 voiceId，从 phonemeIssues 复制 unitId 和 selectionId，再将 alternatives 中的一个完整数组复制到 symbols。主旋律的「su」只需选择一次，元音就会延续到三个音符。

合成前会重新核对全部选择。过期或重复的选择会导致整批被拒绝，退出码为 3。使用 --strict 时，若仍有未解决的音素，程序以退出码 2 返回诊断。请将其余选择追加到原列表后重试。宽松模式将未解决的区间静音。去掉 --inspect 即可合成。

## PowerShell · 2 voices / 2声部 / 2 voces / 两个声部

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_selection.py" selection-demo
python "$d/negotiate.py" --strict --inspect --mix --hold voice.lead a.lead.2 --voice-choices voice.lead selection-demo/voice.lead.json --voice-choices voice.lower selection-demo/voice.lower.json --apply-ipa selection-demo/selected.json selection-demo/voices.ostf preview python "$d/continuous.py" --singer compact
```

```text
plans.json          selected.json       applied/mix.wav
voice.lead   u.2    [s, u]          →   u ── u ── u
voice.lower  u.3    [i]             →   i
             u.4    [e]             →   e
```

Use a new directory. The test compares both partial renders with a full render using explicit voice policies. PCM, engine states and mix WAV bytes matched. The diagram counts affected events and does not show duration. These synthetic results measure placement and repeatability only.

## Host file contract

- JSON up to 65,536 bytes. Exactly `{"format":"offline-selection/1","selections":[...]}` with a nonempty array. Each row has exactly voiceId, unitId, selectionId and symbols. Duplicate keys and repeated voice/unit pairs are invalid. Use the generated selected.json for a complete example.
- Only groups with alternatives receive selectionId. This SHA-256 identifier covers the original voice request (including score bytes by digest, declared capabilities and PCM window), issue and candidate order. Even whitespace edits to the score require new selections. Identical capability declarations cannot detect a replaced executable. The ID provides no authentication.
- Success returns exit 0 and appliedAlternatives on affected voices. Check JSON code unsupported-phoneme for exit 2 or invalid-ipa-selection for exit 3. Capability queries can precede refusal. The file supplies no engine commands. This experimental host option leaves OSTF and the engine protocol unchanged.

## Python + Node.js · [check_selection_routes.py](../../../../../../examples/sdk/offline-singing/check_selection_routes.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/offline-singing/check_selection_routes.py routes-demo
```

```text
48 kHz             21000    24000                  252000   252480   252960
voice.lead          s ────── vowel … ──────────────┤ +480 ──┘
voice.lower                  a … ──────────────────┤ +960 ───────────┘
after/mix.wav       └────────────── 231960 frames ───────────────────┘
```

Use a new directory. Compare before.json, conflicts.json and after.json. For structurally valid, unique rows, exit 3 includes conflicts in input order. Each entry contains voiceId, unitId and reason. No rows are applied on failure.

| reason | Meaning |
| --- | --- |
| no-current-issue | No unresolved group matches this voice and unit. Check the IDs before dropping the row. |
| selection-changed | The current group has a different selectionId or no available alternative. |
| symbols-unavailable | The ID matches but the requested sequence was not offered. |

<a id="recovery"></a>
### offline-selection-recovery/1

```text
before.json   →   conflicts.json                         →   after.json
lead  u.2         reusableSelections  u.2                     1
lower u.3 u.4     conflict            u.3 u.4                 2
                  unselected          unit.sa u.2             2
```

- Read recovery only when present. Malformed or duplicate rows may fail before comparison. Existing clients can continue using code, message and conflicts.
- sourceSha256 covers the input bytes. reusableSelections contains matching rows in submitted order. No selections have been applied. The retry checks freshness again.
- voices contains only pending groups, with voiceId, engineId, ppq, request pcm (before tail) and [phonemeIssues](preflight.md). Event frames are absolute. Match by voiceId and unitId together. A missing current issue stays in conflicts only.
- selectionStatus is conflict for a rejected row with a current issue, or unselected for an issue absent from the submitted file. A partial file cannot establish when an issue first appeared. Do not infer a replacement from an empty alternatives list.
- Retry with --strict. If there are no rows to send, omit --apply-ipa. The route test builds after.json from the failed response and explicit fixture choices, then compares the pending issues against a separate inspection after rendering.

The two processes are local test engines. No third-party compatibility or pronunciation quality is implied.
