# singing-stem-edit/1 · Node.js → C#

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/stem-session.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/stem-session.md) [![Español](../../../../../images/nav/lang-es.svg)](stem-session.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/stem-session.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/stem-session.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](singing-host.md) · [Refresh](refresh-host.md) · [PCM](native-stems.md) · [Session](../../../../../../examples/sdk/offline-singing/export_stems.mjs) · [C#](../../../../../../examples/sdk/offline-singing/SingingStem.cs) · [Probe](../../../../../../examples/sdk/offline-singing/CheckStemEdit.cs) · [Test](../../../../../../examples/sdk/offline-singing/check_stem_session.mjs)

~~~powershell
$d = "examples/sdk/offline-singing"
$python = (Get-Command python).Source
& "$env:WINDIR/Microsoft.NET/Framework64/v4.0.30319/csc.exe" /nologo /main:CheckStemEdit /out:CheckStemEdit.exe "$d/SingingStem.cs" "$d/CheckStemEdit.cs"
node "$d/check_stem_session.mjs" $python "$PWD/CheckStemEdit.exe" edits
~~~

~~~js
import {createStemSession} from "./export_stems.mjs";
const session = createStemSession(host); // once per timeline
const tx = await session.stage(scoreBytes, newDirectory);
// Prepare all tracks with tx.manifest. Keep the active buffers untouched.
// If preparation fails, discard tx. Commit before switching the active set.
tx.commit();
~~~

~~~cs
// full
var full = new SingingStem(path, sha256).Apply(null, pcmSha256);
// partial
var next = current.Apply(new SingingStem(path, sha256), pcmSha256);
// reused
var same = current.Apply(null, pcmSha256);
~~~

~~~text
Windows x64 · Node 24.19.0 · .NET Framework x64 · CPython 3.12.14
mixed.ostf · mono s16le 48000 Hz · Node → C# PCM bytes
                       lead           lower          payload
initial                full           full           925920
unchanged              reused         reused              0
lower.4 pitch +2       reused         partial         99840
shared /ɛ/ → /i/       partial        partial        199680
                       21000              202560          252480
partial                | retain           | 49920 frames  )
~~~

## ja

DAWで連続編集するときは曲ごとにセッションを保持する。stage は新規ディレクトリを使い、Promise で manifest と commit を返す。新しい呼び出しで古い未確定の編集は失効し、遅れて返る結果と二重確定を superseded edit で拒否する。受信側は信頼済みの manifest を使い、baseRevision、basePlanId と声部ごとの previousRequestId を手元の確定済みデータと照合する。初回は 0、null。合わなければ新しいセッションで全体を取得する。

targetPcm は完成後の声部、pcm は転送区間。reused にはファイルがない。partial は曲頭基準の半開区間。Apply は全体の PCM ダイジェストを検証して SingingStem を返す。全声部の準備後に commit が成功した場合だけ一括で切り替える。失敗時は前の音声を保持する。別声部、誤ったハッシュ、順序逆転、読み込み失敗後の再試行を検証した。編集後の各声部は全体合成と全サンプル一致。表はヘッダーとJSONを除く。PythonとNode間は全PCMを使用。実機DAW、リアルタイム、聴感は未検証。

## en

Keep one session per timeline. stage uses a fresh directory and returns a Promise of {manifest,commit}. Each call supersedes earlier uncommitted edits. Late results and repeat commits fail with superseded edit. Check the trusted manifest's baseRevision and basePlanId against the accepted set (initially 0 and null), and previousRequestId against each retained track. Start a new session on mismatch.

targetPcm describes the complete stem, pcm the transferred interval. reused has no file. partial uses absolute half-open frames. Apply returns a SingingStem after verifying the complete PCM digest. Prepare all tracks and switch together only after commit succeeds. Keep old audio on failure. Tested wrong track, invalid hashes, reversed completion and retry after failed loading. Edited stems matched cold renders exactly. Counts exclude headers and JSON. Python to Node still carries full PCM. No DAW, real-time or listening test.

## es

Mantenga una sesión por canción. stage usa una carpeta nueva y devuelve una promesa con manifest y commit. Cada llamada invalida ediciones pendientes. Resultados tardíos y confirmaciones repetidas fallan con superseded edit. Compruebe baseRevision y basePlanId del manifiesto de confianza (inicialmente 0 y null) y previousRequestId de cada pista conservada. Reinicie la sesión si no coinciden.

targetPcm describe la voz completa, pcm el intervalo transferido. reused no lleva archivo. partial usa frames absolutos con fin excluido. Apply devuelve SingingStem tras verificar el resumen del PCM completo. Prepare todas las pistas y cámbielas juntas solo si commit tiene éxito. Se probaron pista incorrecta, hashes inválidos, orden inverso y reintento tras fallo. Las voces editadas coincidieron con la síntesis completa. Cifras sin cabeceras ni JSON. Python y Node intercambian PCM completo. Sin evaluar DAW, tiempo real ni escucha.

## zh

每条时间线保留一个会话。stage 使用新目录，返回包含 manifest 和 commit 的 Promise。新调用使未提交的旧编辑失效。迟到结果和重复提交均报告 superseded edit。核对可信清单中的 baseRevision、basePlanId（初始值为 0 和 null）以及每个保留声部的 previousRequestId。不符时新建会话重新获取全量。

targetPcm 描述完整声部，pcm 描述传输区间。reused 无文件，partial 使用绝对帧左闭右开区间。Apply 验证完整 PCM 摘要并返回 SingingStem。准备所有声部，commit 成功后统一切换。失败时保留旧音频。已测试错误声部、错误摘要、逆序完成和加载失败后重试。编辑结果与完整合成逐样本一致。表中不含文件头和 JSON。Python 与 Node 之间仍传输完整 PCM。未验证实际 DAW、实时性能或听感。
