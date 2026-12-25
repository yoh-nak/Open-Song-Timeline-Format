# Incremental singing preview

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/refresh.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/refresh.md) [![Español](../../../../../images/nav/lang-es.svg)](refresh.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/refresh.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/refresh.md)

[Español](#es)


[25 ms](short-links.md) · [RMS](vowel-level.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [IPA 24/48 kHz](timed-ipa.md) · [a → o](vowel-links.md) · [Host](../../../../../../examples/sdk/singing/refresh.py) · [Test](../../../../../../examples/sdk/singing/check_refresh.py) · [2×](../../../../../../examples/sdk/singing/check_recast.py) · [timedUnits / timedIpa](timed-ipa.md) · [PCM](window.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_refresh.py build/refresh24
python -B -X utf8 examples/sdk/singing/check_recast.py
python -B -X utf8 examples/sdk/singing/check_preview_cache.py
python -B -X utf8 examples/sdk/singing/check_preview_host.py
python -B -X utf8 examples/sdk/singing/check_preview_runner.py
python -X utf8 examples/sdk/singing/refresh.py build/cast24 examples/sdk/singing/voices.ostf --tracks lead lower --singer warm --track-singer lower bright
python -X utf8 examples/sdk/singing/refresh.py build/refresh-takes build/refresh24/original.ostf build/refresh24/display.ostf build/refresh24/pronunciation.ostf build/refresh24/two-pitches.ostf --tracks lead --singer warm
```

```python
# From examples/sdk/singing with the development SDK on PYTHONPATH
from pathlib import Path
from refresh import PreviewSession

host = PreviewSession()
for name in ("original", "display", "pronunciation"):
    score = (Path("../../../build/refresh24") / (name + ".ostf")).read_bytes()
    pcm, report = host.render(score, {"lead": "warm"},
                              vibrato={"lead": {"rateHz": 5.5, "depthCents": 20}})
    print(report["windows"])
```

`PreviewSession.render(source, singers, *, vibrato=None, dynamics=None, breath=None, vowel_links=(), timed_ipa=False, vowel_level=None, nasal_links=()) → (array("h"), dict)`

Windows x64 · CPython 3.12.14 · mono PCM16 · 24000 Hz · 120000 frames · [start, end)

```text
original       [0────────────────────────────────────────────120000)
display         ∅
pronunciation                      [52500──60000)
two pitches       [7500──15000)            [60000──75000)
```

[check_recast.py](../../../../../../examples/sdk/singing/check_recast.py) · voiceWindows · frames / フレーム / cuadros / 帧

| warm ↔ bright | lead | lower |
|---|---:|---:|
| initial | 120000 | 120000 |
| lower | 0 | 120000 |
| same | 0 | 0 |
| lead | 118125 | 0 |

[createPreviewCache](../../../../../../examples/sdk/singing/preview_window.mjs) · [Python](../../../../../../examples/sdk/singing/check_preview_cache.py) → [Node.js](../../../../../../examples/sdk/singing/check_preview_cache.mjs) · Windows x64 · CPython 3.12.14 · Node.js 24.19.0

```js
// examples/sdk/singing · refresh.py --timed-ipa
import {createPreviewCache} from "./preview_window.mjs";
const update = createPreviewCache();
function acceptTake(wavPath, report) {
  const {reset, frames, windows, pcm16le} = update(wavPath, report, 44100);
  return {reset, frames, windows, pcm16le};
}
```

| Hz | full / 全体 / total / 全量 | text / 表示 / texto / 文本 | /s/ −119 → −90 | /a/ → /i/ | both / 両方 / ambos / 两者 |
|---:|---:|---:|---:|---:|---:|
| 24000 | 177375 | 0 | 22855 | 20994 | 22855 |
| 44100 | 325927 | 0 | 42083 | 38663 | 42083 |
| 48000 | 354750 | 0 | 45804 | 42082 | 45804 |
| 96000 | 709500 | 0 | 91608 | 84164 | 91608 |

[createPreviewHost()](../../../../../../examples/sdk/singing/preview_host.mjs) · [CLI](../../../../../../examples/sdk/singing/refresh.py) · [Node.js](../../../../../../examples/sdk/singing/check_preview_host.mjs) · [Python](../../../../../../examples/sdk/singing/check_preview_host.py)

```text
begin(scoreBytes, singers, rate) → requestId (UUID)
refresh.py OUTPUT SCORE --tracks lead lower --track-singer lower bright --timed-ipa --request-id UUID
accept(wavPath, report) → cache result + requestId | null
cancel(requestId) → boolean

A ───────┐              000.json A → null
         B ── 000.json B → PCM
                         000.json B → null
```

[createPreviewRunner(python)](../../../../../../examples/sdk/singing/preview_runner.mjs) · [Python](../../../../../../examples/sdk/singing/check_preview_runner.py) · [Node.js](../../../../../../examples/sdk/singing/check_preview_runner.mjs) · [6 / 64](../../../../../../examples/sdk/singing/check_preview_burst.mjs)

```js
// examples/sdk/singing · Python environment with sdk/python/src on PYTHONPATH
import {createPreviewRunner} from "./preview_runner.mjs";
const runner = createPreviewRunner("python");
function request(scoreBytes) {
  return runner.start(scoreBytes, {lead:"warm", lower:"bright"}, 44100);
}
// job = request(scoreBytes)
// job.cancel() → boolean
// await job.done → {requestId, cancelled, launched, code, signal, result}
```

```text
A   lead ✓  lower …  cancel()  → close (SIGTERM) → null
B   lead ✓  lower …  start(C)  → close (SIGTERM) → null
C   lead ✓  lower ✓            → close (0)       → PCM 44100 + sourceReport 24000
```

[check_preview_burst.mjs](../../../../../../examples/sdk/singing/check_preview_burst.mjs) · Windows x64 · Node 24.19.0 · CPython 3.12.14

| start() | Python launches / 起動 / inicios / 启动 | peak / 最大同時数 / máximo / 峰值 |
|---|---:|---:|
| 6 · before / 変更前 / antes / 之前 | 6 | 6 |
| 6 · after / 変更後 / después / 之后 | 1 | 1 |
| 64 · during render / 合成中 / durante síntesis / 合成中 | +1 | 1 |

[preview_runner.mjs](../../../../../../examples/sdk/singing/preview_runner.mjs) · [preview_host.mjs](../../../../../../examples/sdk/singing/preview_host.mjs) · [preview_window.mjs](../../../../../../examples/sdk/singing/preview_window.mjs) · [check_preview_burst.mjs](../../../../../../examples/sdk/singing/check_preview_burst.mjs)

```js
import {createPreviewRunner} from "./preview_runner.mjs";
const runner = createPreviewRunner("python", {reuse:true});
async function repeat(bytes, singers) {
  const first = await runner.start(bytes, singers, 44100).done;
  const next = await runner.start(bytes, singers, 48000).done;
  return {first, next};
}
```

| reuse=true | Python | reset | windows |
|---|---:|---|---|
| 44100 → 44100 | 0 | false | [] |
| 44100 → 48000 | 0 | true | [0, frames) |

[preview_resources.mjs](../../../../../../examples/sdk/singing/preview_resources.mjs) · [check_preview_host.mjs](../../../../../../examples/sdk/singing/check_preview_host.mjs) · [alto.formants.json](../../../../../../examples/sdk/offline-singing/alto.formants.json)

```js
import {createPreviewHost} from "./preview_host.mjs";
import {bundledResources} from "./preview_resources.mjs";

const host = createPreviewHost({reuse:true});
function prepare(scoreBytes, singers, rate) {
  const resources = bundledResources(singers);
  const requestId = host.begin(scoreBytes, singers, rate, resources);
  return {requestId, cached:host.replay(requestId)};
}
```

```text
begin(scoreBytes, singers, rate, {renderProfile, singerBindings})
  renderProfile              offline-render-profile/1 → engineId, engineSha256, settingsId
  singerBindings[trackId]    offline-singer/1 → singer, model | null, voicebank | null
  singer / model / voicebank → {id, version, sha256}
replay(requestId) → result | null
refresh.py OUTPUT SCORE --tracks lead lower --timed-ipa --request-id UUID --bind-resources
accept(wavPath, report) → result | null
```

## en

With reuse enabled, the runner checks the checkout against the Python report. The engine digest covers _singing.py. The settings ID covers refresh.py, _offline_singing.py and _validation.py. Built-in singer hashes bind the engine digest and singer name. No separate model or bank is used. This does not identify the complete runtime. For an external host supply a fresh trusted binding for every track at begin and require the same fields in the report. A changed binding misses the cache. A mismatched reply throws. Eight changes were tested with formant file identities and stand-in PCM. No external bank synthesis was tested.

Opt in only for a fixed renderer and settings. Recreate the runner after changing the engine or its resources. It retains one verified 24 kHz mix in memory and matches the score byte digest, ordered tracks and singers. Seven repeat requests launched no child. Four rate changes matched fresh conversion at 24/44.1/48/96 kHz. A hit has launched=false, cancelled=false, firstVoice=false and null code and signal. result.requestId identifies the current request. reusedFromRequestId and result.sourceReport.requestId identify the original render. Apply result.windows, not the original report windows.

One runner keeps one active child and the latest waiting request. It snapshots the score and singers at start. Dispatch uses setImmediate and waits for child close and cleanup before replacement. A job cancelled before dispatch resolves with cancelled=true, launched=false, firstVoice=false and null code, signal and result. Input checks run immediately. File and launch errors reject done. The table counts calls submitted in one burst and children from spawn to close. Separate bursts can still launch separate processes. The final 44.1 kHz PCM matched an independent run. CPU time was not measured.

For an owned Python process keep one runner per mix and pass the executable directly. start takes a score Buffer, singers and output rate. A new job stops the previous child. job.cancel() requests termination once. Await job.done for actual closure and temporary file cleanup. Cancellation returns a null result. Launch or render errors reject the promise. job.firstVoice resolves to true on the first --voice-progress line or false on closure without one. The two-voice test observed both stops after one voice, exact replay, recovery and full conversion parity. result.sourceReport retains 24 kHz timing. result.pcm16le and windows use result.rate. By default each dispatched job starts a fresh Python render. The Node cache survives. Use outside the audio callback.

For parallel jobs keep one createPreviewHost() instance per mix. Before dispatch call begin with the exact score Buffer, track-to-singer map and output rate. Give each job its own folder and pass the returned UUID to one timed score. On the serialized host loop, accept the WAV and trusted parsed report together. Only the latest outstanding ID can update PCM. A stale, duplicate or cancelled result returns null. A score, singer or PCM mismatch throws and the current job can retry. cancel returns true only for the outstanding ID and does not stop the renderer. Five CLI reports were delivered in controlled order and three accepted mixes matched full conversion at 44.1 kHz.

Keep one update function per mix. Pass the WAV, its matching trusted timed report and the destination rate in acceptance order. Each call reads and verifies the whole file, compares PCM in 256-frame blocks with the last accepted take and includes the 48-tap filter margins. windows gives conservative destination ranges (startFrame, frameCount) to copy from the returned full mono PCM16LE buffer. A rate or length change sets reset and replaces the whole buffer. Failure preserves the previous take. The table counts converted frames. The last column skips the intermediate notification. All 42 updates matched full conversion. Four mismatched pairs were rejected. Offline only.

For multiple voices, the host keeps 8 bytes per frame per track before rounding. `voiceWindows` lists synthesis ranges by track. `windows` and `renderedFrames` still describe the mix. Eight two-voice comparisons matched full PCM, including recovery after an interrupted update.

Feed complete score bytes in order to one in-memory host. Map track IDs to warm or bright. Optional settings use the per-track fields from [vibrato](vibrato.md), [dynamics](dynamics.md) and [breath](breath.md). Invalid controls raise ValueError. A failed render retains the previous take. The CLI writes to a new directory. Repeat `--track-singer TRACK warm|bright` once per override of `--singer`. Duplicate tracks, unselected tracks and unknown singers fail before output. Each numbered WAV is a complete mix. Its JSON lists recomputed windows in frames.

Independent attacks are always on. The example compares resolved sounds, connected notes, phrase envelopes and both old and new positions. Changing track order, selection or song length rebuilds the mix. Above 32 disjoint windows it renders one enclosing range. The score is parsed on every call. No disk cache, public SDK export, realtime, DAW or listening test. [Step tempos](tempo.md#en), up to 60 s.

## ja

再利用を有効にすると、runnerは作業ツリーとPythonの報告を照合します。エンジンのハッシュは _singing.py、設定IDは refresh.py・_offline_singing.py・_validation.py が対象です。内蔵歌手はエンジンのハッシュと歌手名で識別し、独立したモデルや声フォントは使いません。実行環境全体の識別は対象外です。外部ホストは begin のたびに信頼できる最新の声部別情報を渡し、返却レポートにも同じ情報を含めます。変更時は再利用せず、応答との不一致は例外になります。声フォント例の識別情報とテスト用PCMで8種類の変更を確認しました。外部音源による合成は未検証です。

同じエンジンと設定で使う場合に限り reuse を有効にします。エンジンや音源を入れ替えたらrunnerを作り直してください。直前に採用した24 kHzのミックス1件をメモリに保持し、スコア原本のハッシュ、トラック順、歌手指定を照合します。再利用7件で子プロセスの追加起動は0回、レート変更4件は24・44.1・48・96 kHzの新規変換と一致しました。再利用時は launched・cancelled・firstVoice が false、code・signal が null です。result.requestId は今回の要求、reusedFromRequestId と result.sourceReport.requestId は元の合成を示します。更新には今回の result.windows を使ってください。

runnerごとに実行中の子プロセスを1つ、待機中の要求を最新の1つに制限します。start 時にスコアと歌手指定をコピーします。起動は setImmediate で行い、前の子プロセスの終了通知と後処理を待ちます。起動前に取り消すと cancelled は true、launched と firstVoice は false、code・signal・result は null です。引数はその場で検査し、ファイル操作や起動の失敗は done で通知します。表は一度に連続して送った要求と、起動から終了通知までの同時数です。別のタイミングで送ると再起動する場合があります。最終PCMは44.1 kHzでの単独実行と一致しました。CPU時間は未測定です。

ホストがPythonを起動する場合は、ミックスごとにrunnerを1つ作り、実行ファイルを直接指定します。start にスコアのBuffer、歌手指定、出力レートを渡します。新規要求は直前の子プロセスを停止します。job.cancel() は一度だけ停止を要求し、job.done で終了と一時ファイルの後処理を待てます。取消時の result は null、起動・合成の失敗時は Promise が拒否されます。job.firstVoice は最初の --voice-progress 通知で true、通知なしで終了すると false になります。2声試験では1声目の後に両方式で停止し、再読込、復帰、全体変換との一致を確認しました。result.sourceReport は24 kHzの時刻を保持し、result.pcm16le と windows は result.rate を使います。既定ではPythonは起動ごとに新規合成し、Node側のキャッシュを維持します。音声コールバック外で使用してください。

並行処理ではミックスごとに createPreviewHost() を1つ保持します。起動前に begin にスコア原本のBuffer、トラック別の歌手指定、出力レートを渡します。要求ごとに別の出力先を用意し、返されたUUIDを時刻付きスコア1件に指定します。ホスト側で完了通知を順に処理し、accept にWAVと信頼済みの解析済みレポートを渡します。最新の未処理IDだけがPCMを更新できます。旧要求・重複・取消済みは null、スコア・歌手・PCMの不一致は例外となり、最新要求を再試行できます。cancel は未処理IDと一致したときだけ true を返し、合成プロセスは停止しません。CLIの5件を順序制御して渡し、採用した3件が44.1 kHzの全体変換と一致しました。

ミックスごとに同じ update 関数を使い、採用順にWAV、対応する信頼済みの時刻付きレポート、出力レートを渡します。毎回ファイル全体を読み、照合後、前回採用したPCMと256フレーム単位で比較し、48タップの補間が及ぶ前後も変換します。返却するモノラルPCM16LE全体から windows の出力区間（startFrame、frameCount）をコピーしてください。レートや全長が変われば reset が立ち、全体を置き換えます。失敗時は直前の状態を保持します。表は再変換したフレーム数で、右端は中間通知を飛ばした場合です。42回すべて全体変換と一致し、不一致の4組を拒否しました。オフライン専用です。

複数声部では丸める前の波形を1声部1フレームあたり8バイトで保持します。`voiceWindows` は声部別の合成区間、従来の `windows` と `renderedFrames` はミックスの更新区間とフレーム数です。更新中断後の復帰を含む2声の8回の比較で全体合成とPCMが一致しました。

スコア全体のバイト列を編集順に同じホストへ渡し、トラックIDごとに warm または bright を指定します。[ビブラート](vibrato.md#ja)、[強弱](dynamics.md#ja)、[息](breath.md#ja)は各トラックの設定値を渡せます。不正な設定では ValueError が発生し、直前の合成結果は残ります。CLI では `--singer` を既定値にし、変更する声部ごとに `--track-singer TRACK warm|bright` を1回指定します。重複、未選択トラック、未知の歌手は出力前に拒否します。新しい出力先に連番の全曲WAVと再合成区間を示すJSONを保存します。

歌い出しの位相を独立させ、発音、連結音、強弱、変更前後の位置を比較します。トラックの選択や順序、全長が変わる場合は全曲を再合成します。離れた区間が32を超える場合は最初から最後の変更までをまとめます。毎回スコア全体を解析し、保存済み音声の再利用は行いません。[テンポ変更対応](tempo.md#ja)・60秒以内のサンプルで、SDK公開APIの追加はありません。実DAW、リアルタイム、聴感は未検証です。

## es

Con reuse activo, el runner compara los archivos locales con el informe de Python. El resumen del motor cubre _singing.py y el ID de ajustes cubre refresh.py, _offline_singing.py y _validation.py. Las voces internas combinan el resumen del motor y el nombre, sin modelo ni banco independiente. No se identifica todo el entorno. Para un host externo entregue en begin datos actuales de confianza por pista y exija los mismos campos en la respuesta. Un cambio impide reutilizar la toma y una respuesta incompatible genera una excepción. Se probaron ocho cambios con identidades de banco y PCM de prueba. No se probó la síntesis con un banco externo.

Active reuse solo con motor y ajustes fijos. Cree otro runner al cambiar el motor o sus recursos. Se conserva una mezcla verificada a 24 kHz en memoria. Deben coincidir el resumen de los bytes, el orden de las pistas y las voces. Siete solicitudes se reutilizaron sin iniciar procesos. Cuatro cambios de frecuencia coincidieron con conversiones nuevas a 24/44.1/48/96 kHz. Al reutilizar, launched, cancelled y firstVoice son false y code y signal son null. result.requestId identifica la solicitud actual. reusedFromRequestId y result.sourceReport.requestId indican la síntesis original. Aplique result.windows de la solicitud actual.

Cada runner mantiene un proceso activo y la última solicitud pendiente. start copia la partitura y las voces. setImmediate espera el cierre y la limpieza del proceso anterior antes de iniciar el siguiente. Al cancelar antes del inicio, cancelled es true, launched y firstVoice son false y code, signal y result son null. Los argumentos se comprueban al llamar. Los errores de archivo o inicio rechazan done. La tabla mide ráfagas consecutivas y procesos desde spawn hasta close. Ráfagas separadas pueden iniciar otros procesos. El PCM final a 44.1 kHz coincidió con la ejecución independiente. No se midió el tiempo de CPU.

Para procesos propios use un runner por mezcla y la ruta directa de Python. start recibe el Buffer, las voces y la frecuencia de salida. Una tarea nueva detiene el proceso anterior. job.cancel() solicita la parada una vez. Espere job.done para confirmar el cierre y la limpieza. La cancelación devuelve result nulo. Los errores de inicio o síntesis rechazan la promesa. job.firstVoice indica si llegó --voice-progress antes del cierre. Se comprobaron ambas paradas tras una voz, recuperación y coincidencia con la conversión completa. result.sourceReport conserva tiempos a 24 kHz. result.pcm16le y windows usan result.rate. Por defecto cada tarea enviada inicia otra síntesis en Python y conserva la caché de Node. Úselo fuera del callback de audio.

Para trabajos paralelos conserve una instancia de createPreviewHost() por mezcla. Antes de enviar cada tarea, pase a begin el Buffer original, las voces por pista y la frecuencia de salida. Use una carpeta propia y el UUID devuelto para una sola partitura temporizada. Procese las respuestas en serie con accept, el WAV y el informe de confianza ya analizado. Solo se acepta el último ID pendiente. Respuestas antiguas, repetidas o canceladas devuelven null. Si la partitura, las voces o el PCM no coinciden se lanza una excepción y puede reintentar. cancel solo devuelve true para el ID pendiente y no detiene el proceso. De cinco informes CLI entregados en orden controlado, las tres mezclas aceptadas coincidieron con la conversión completa a 44.1 kHz.

Conserve una función update por mezcla. Envíe en orden el WAV, su informe temporal de confianza y la frecuencia de destino. Se lee y verifica el archivo completo y se compara el PCM en bloques de 256 cuadros con la última toma aceptada, incluyendo los márgenes del filtro de 48 coeficientes. Copie del búfer mono PCM16LE completo los intervalos de destino windows (startFrame, frameCount). Si cambia la frecuencia o la longitud, reset indica sustitución total. Un fallo conserva la toma anterior. La tabla cuenta cuadros recalculados. La última columna omite el aviso intermedio. Las 42 actualizaciones coincidieron con la conversión completa. Se rechazaron cuatro pares incompatibles. Solo sin conexión.

Con varias voces se guardan 8 bytes por cuadro y pista antes de redondear. `voiceWindows` indica la síntesis por pista. `windows` y `renderedFrames` describen la mezcla. Ocho comparaciones de dos voces coincidieron con el PCM completo, incluida la recuperación tras una interrupción.

Envíe los bytes de cada versión completa al mismo proceso. Asigne warm o bright a cada pista. Se admiten los ajustes por pista de vibrato, dinámica y aire. Un control inválido genera ValueError y conserva la toma anterior. La CLI usa un directorio nuevo. Para cambiar la voz de `--singer`, indique `--track-singer TRACK warm|bright` una vez por pista. Se rechazan pistas repetidas o no seleccionadas y voces desconocidas antes de escribir. Cada WAV numerado contiene la mezcla completa y el JSON indica los tramos recalculados.

Los ataques son independientes. Se comparan sonidos, ligaduras, envolventes y posiciones anteriores y nuevas. Cambiar la selección u orden de pistas o la duración total reconstruye la mezcla. Más de 32 intervalos se agrupan en uno. Se analiza toda la partitura en cada llamada. [Tempo escalonado](tempo.md#es), hasta 60 s. Sin caché en disco ni API pública nueva. Sin pruebas auditivas, en DAW o en tiempo real.

## zh

启用 reuse 后，runner 将工作区文件与 Python 报告核对。引擎哈希覆盖 _singing.py，设置 ID 覆盖 refresh.py、_offline_singing.py 和 _validation.py。内置歌手按引擎哈希和名称识别，不使用独立模型或音色库。未覆盖整个运行环境。外部宿主每次调用 begin 时应提供可信的最新逐轨绑定，并要求响应包含相同字段。绑定变化时不复用，响应不匹配则抛出异常。使用音色库文件标识和测试 PCM 验证了八种变化，未测试外部音色库合成。

仅在引擎和设置固定时启用 reuse。更换引擎或音源后请重新创建 runner。内存仅保留上一次采用的 24 kHz 混音，核对原始文件哈希、音轨顺序和歌手设置。7 次复用均未启动子进程，4 次采样率切换与 24/44.1/48/96 kHz 新转换的结果一致。复用时 launched、cancelled、firstVoice 为 false，code 和 signal 为 null。result.requestId 对应本次请求，reusedFromRequestId 和 result.sourceReport.requestId 对应原合成。更新时使用本次的 result.windows。

每个 runner 最多保留一个运行中的子进程和最新一项待处理请求。start 复制文件和歌手设置。通过 setImmediate 调度，在上一个子进程关闭并清理后才启动下一项。启动前取消时 cancelled 为 true，launched 和 firstVoice 为 false，code、signal、result 为 null。参数立即检查，文件和启动错误通过 done 返回。表中为连续提交的请求数和从 spawn 到 close 的进程峰值。分批提交仍可多次启动。最终 44.1 kHz PCM 与独立运行一致。未测量 CPU 时间。

宿主自行启动 Python 时，每个混音保留一个 runner，直接指定可执行文件。start 接收文件 Buffer、歌手和输出采样率。新任务停止前一个子进程。job.cancel() 只请求停止一次，等待 job.done 确认退出和临时文件清理。取消时 result 为 null，启动或合成失败时 Promise 被拒绝。job.firstVoice 收到首条 --voice-progress 后为 true，未收到就退出则为 false。双声部测试确认首个声部完成后的两种停止方式、恢复及全量转换一致性。result.sourceReport 保留 24 kHz 时间，result.pcm16le 和 windows 使用 result.rate。默认每个已调度的任务重新启动 Python 合成，Node 缓存保留。请在音频回调外使用。

并行处理时每个混音保留一个 createPreviewHost()。派发前将原始乐谱 Buffer、逐轨歌手和输出采样率传给 begin。每项任务使用独立目录，为单个带时序的文件指定返回的 UUID。宿主串行处理完成通知，把 WAV 和可信的已解析报告交给 accept。仅最新待处理 ID 能更新 PCM。过期、重复或取消的结果返回 null。文件、歌手或 PCM 不匹配时抛出异常，最新请求可重试。cancel 仅匹配待处理 ID 时返回 true，不停止合成进程。按指定顺序交付 5 份 CLI 报告，采纳的 3 份均与 44.1 kHz 全量转换一致。

每个混音保留一个 update 函数，按采用顺序传入 WAV、配套的可信时间报告及输出采样率。每次完整读取并核对文件，以 256 帧为块与上次接受的 PCM 比较，包含 48 抽头滤波器影响的前后范围。按 windows 的输出区间（startFrame、frameCount）从返回的完整单声道 PCM16LE 缓冲区复制。采样率或长度变化时 reset 表示全量替换。失败时保留上次状态。表中为重新转换帧数，末列跳过中间通知。42 次更新均与全量转换一致，拒绝了 4 组不匹配输入。仅限离线。

多声部时，每轨每帧保留 8 字节的未舍入波形。`voiceWindows` 列出各轨合成区间，`windows` 和 `renderedFrames` 仍表示混音更新范围和帧数。双声部的 8 次对比均与全量 PCM 一致，包含中断恢复。

按编辑顺序将完整文件字节传给同一内存会话，每轨选择 warm 或 bright。支持逐轨颤音、强弱和气声设置。无效控制参数触发 ValueError 并保留上次结果。CLI 以 `--singer` 为默认音色，每条要覆盖的音轨指定一次 `--track-singer TRACK warm|bright`。重复指定、未选音轨或未知歌手会在写入新目录前被拒绝。编号 WAV 包含完整混音，JSON 列出重新合成的帧区间。

独立起音始终开启。比较发音、连音、包络与新旧位置。音轨选择、顺序或总长度变化时重建整曲。超过32个分离区间时合并为一个覆盖区间。每次均解析完整文件。[支持阶梯式变速](tempo.md#zh)，最长60秒。不使用磁盘缓存，未增加公开 API。尚未验证实际 DAW、实时性能或听感。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
