# singing-host/1 · refresh → singing-stems/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/refresh-host.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/refresh-host.md) [![Español](../../../../../images/nav/lang-es.svg)](refresh-host.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/refresh-host.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/refresh-host.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](singing-host.md) · [C#](native-stems.md) · [Node](../../../../../../examples/sdk/offline-singing/singing_host.mjs) · [Worker](../../../../../../examples/sdk/offline-singing/singing_bridge.py) · [Edits](../../../../../../examples/sdk/offline-singing/check_refresh_host.mjs) · [Cast](../../../../../../examples/sdk/offline-singing/check_refresh_cast.mjs)

~~~powershell
$d = "examples/sdk/offline-singing"
$python = (Get-Command python).Source
& "$env:WINDIR/Microsoft.NET/Framework64/v4.0.30319/csc.exe" /nologo /out:SingingStem.exe "$d/SingingStem.cs"
node "$d/check_refresh_host.mjs" $python "$PWD/SingingStem.exe" edits
node "$d/check_refresh_cast.mjs" $python
~~~

~~~js
// Same host, explicit predecessor. Use a new output directory per edit.
const first = await host.refresh(score, await host.inspect(score));
const plan = await host.inspect(edited);
const next = await host.refresh(edited, plan, first);
const manifest = exportStems(plan, next, directory);
~~~

~~~text
Windows x64 · Node 24.19.0 · CPython 3.12.14 · .NET Framework x64
mixed.ostf · 48000 Hz mono · absolute frames
21000                   156000         202560               252480
| retained              | verify 46560 | replace 49920          )
                         resumedAt      [replacedFrames         )
edit                        lead           lower       render calls
unchanged                   reused         reused          0
lower.4 pitch +2            reused         partial         1
shared u.4 /ɛ/ → /i/       partial        partial         2
initial tempo +5 BPM        full           full            2
duet.ostf · lower singer    reused         full            1
~~~

## ja

[Node → C# · singing-stem-edit/1](stem-session.md#ja)

DAWの編集ごとに inspect をやり直す。refresh(scoreBytes, plan, prior?) は Promise で全声部とミックスを返す。初回は prior を省略。以後は同じホストの直前の refresh 戻り値をそのまま渡す。コピーや別ホストの結果は拒否する。古い計画は stale-plan。再起動後は全体から始める。保存用のOSTFPとは別のメモリ内処理。

各声部の update.mode を参照。full は全体を入れ替える。reused と partial は手元の声部の requestId と previousRequestId が一致する場合だけ適用し、不一致なら新しい全体を使う。partial は曲頭基準の replacedFrames の開始以上・終了未満を差し替える。resumedAt からの重複は照合用。全声部がそろってから編集世代を切り替え、古い非同期結果は破棄する。全PCMを転送し、合成とトラックへの反映を部分化する。声部ごとの能力確認は毎回実施。C#で読み出した編集後の二声は全体合成と全サンプル一致。実機DAW、リアルタイム、聴感、一般的な言語対応は未検証。

## en

[Node → C# · singing-stem-edit/1](stem-session.md#en)

Inspect each edit. refresh(scoreBytes, plan, prior?) returns a Promise of complete stems and mix. Omit prior initially, then pass the actual refresh result from this host. Copies and foreign results fail. An outdated plan fails with stale-plan. Start fresh after restart. This in-memory example has no persistent cache.

Read update.mode per stem. Replace full entirely. Apply reused or partial only when previousRequestId matches the track's requestId, otherwise take the complete new stem. For partial overwrite only the absolute half-open replacedFrames interval. Overlap from resumedAt is for verification. Commit all tracks together and discard superseded asynchronous results. Complete PCM still crosses the bridge. Capability checks run every time. Both edited tracks read via C# matched cold renders sample for sample. No DAW, real-time, listening or general language test.

## es

[Node → C# · singing-stem-edit/1](stem-session.md#es)

Inspeccione cada edición. refresh(scoreBytes, plan, prior?) devuelve una promesa con voces completas y mezcla. Omita prior al inicio y después pase el resultado original de refresh del mismo host. Se rechazan copias, resultados ajenos y planes antiguos (stale-plan). Tras reiniciar se comienza de cero.

Consulte update.mode por voz. Sustituya full por completo. Aplique reused o partial solo si previousRequestId coincide con requestId de la pista. En otro caso use la voz nueva completa. Para partial reemplace el intervalo absoluto replacedFrames, sin incluir el final. El solapamiento desde resumedAt sirve para verificar. Confirme las pistas juntas y descarte resultados obsoletos. Se transfiere todo el PCM y se revisan capacidades cada vez. Ambas pistas leídas con C# coincidieron muestra a muestra con la síntesis completa. Sin evaluar DAW, tiempo real, escucha ni idiomas en general.

## zh

[Node → C# · singing-stem-edit/1](stem-session.md#zh)

每次编辑重新执行 inspect。refresh(scoreBytes, plan, prior?) 返回包含完整声部与混音的 Promise。首次省略 prior，此后传入同一主机原始的 refresh 返回对象。拒绝副本、其他主机的结果和过期计划（stale-plan）。重启后重新完整合成。

按声部读取 update.mode。full 全部替换。仅当 previousRequestId 与轨道 requestId 相同时应用 reused 或 partial，否则使用完整新声部。partial 只覆盖绝对帧 replacedFrames 左闭右开区间。从 resumedAt 开始的重叠段用于校验。统一提交各轨并丢弃过时的异步结果。仍传输完整 PCM，每次检查能力。C# 读取的两个编辑后声部与完整合成逐样本相同。未验证实际 DAW、实时性能、听感或通用语言支持。

## Wire · example draft

Optional refresh request on singing-host/1 uses the render fields with kind refresh and previous (initially [], then up to eight {state,audio} pairs). State is opaque base64 worker data, audio is the original base64 placed PCM. Only replay trusted same-host snapshots. A receipt detects accidental changes and provides no authentication. Result stems add state and update. The Node wrapper keeps state private. The existing 64 MiB input line limit includes the snapshot. Use render without reuse if too large. Existing inspect and render messages stay unchanged.
