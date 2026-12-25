# OSTFP · singing-transfer/2 → singing-host/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/singing-project.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/singing-project.md) [![Español](../../../../../images/nav/lang-es.svg)](singing-project.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/singing-project.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/singing-project.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[C++17 OSTFP](stored-duet.md) · [Node.js](../../../../../../examples/sdk/offline-singing/singing_project.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_singing_project.mjs) · [Receiver](../../../../../../examples/sdk/offline-singing/receive_variants.mjs) · [Host](singing-host.md) · [Sender](../../../../../../examples/sdk/offline-singing/make_transfer.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
# Repository root, installed TypeScript build dependencies
npm --prefix sdk/typescript run build
$d = "examples/sdk/offline-singing"
$env:PYTHONPATH="sdk/python/src"
$python = (Get-Command python).Source
$pin = & $python -B -X utf8 "$d/make_transfer.py" mixed.ostfp --mixed --fractional
node "$d/check_singing_project.mjs" mixed.ostfp $pin
node "$d/check_singing_project.mjs" mixed.ostfp $pin $python new-output
~~~

~~~js
// Save beside singing_project.mjs. Run with node playback.mjs FILE TRUSTED_SHA256
import { readFileSync } from "node:fs";
import { openSingingProject } from "./singing_project.mjs";
import { readBlock } from "./singing_host.mjs";
const [file,pin] = process.argv.slice(2);
const project = await openSingingProject(readFileSync(file),pin,["extended","extended"]);
const plan = project.inspect();
const mix = await project.render();
const samples = new Float32Array(512);
console.log(plan.storedReady, mix.stems.map(s=>s.route), readBlock(mix,mix.pcm.startFrame,samples));
~~~

~~~text
OSTFP + external SHA-256 → score / request / WAV / cast / IPA checks
                       ├─ invalid → reject
                       └─ verified → voice.lead  → stored or exact PCM ┐
                                  → voice.lower → stored or exact PCM ┴→ mix
48 kHz      19688       22500                   132184     139306       167792    168272
lead        | /s/       | /ɯ/ …                 | rest     | /ɛ/        | tail    |
~~~

## ja

[OSTFP → C#](project-stems.md#ja)

受信側は信頼できる別経路で入手したOSTFP全体のSHA-256と照合します。受信したファイルから自分で計算した値だけでは出所を確認できません。図の例では、主旋律と下声をそれぞれ指定の歌手で再生します。保存音声はNode.jsとビルド済みのTypeScript SDKで読めます。Pythonと歌声エンジンは不要です。上の生成コマンドは送り手用です。全体の開始は19688フレーム、余韻込み148584フレームです。

試験では下声の compact に4件の近似発音があり、明示許可が必要です。指定の歌手や承認がない場合、別の歌手への自動変更は行いません。再合成にはホストが照合したエンジンの版とファイルハッシュ、対応する発音、能力情報が必要です。出力が保存PCMと一致した声部だけ再合成済みとします。必要な音源がない場合は保存音声を使い、その理由を声部別に返します。再合成必須なら失敗として返します。モデルや音声ライブラリを必要とする素材は保存再生のみです。

## en

[OSTFP → C#](project-stems.md#en)

Use a trusted whole-package SHA-256 obtained independently. A digest computed only from received bytes cannot establish provenance. The diagram shows two selected voices placed from frame 19688 for 148584 frames including tail. Stored playback uses Node.js and the built TypeScript SDK without Python or the engine. The sender creates the fixture. The compact lower voice requires consent for four substitutions. No silent singer changes. Regeneration needs matching local engine identity, capabilities and byte-identical output. Missing resources retain the approved recorded voice unless fresh synthesis is required. Non-null model or voicebank dependencies are playback only.

## es

[OSTFP → C#](project-stems.md#es)

Verificar el SHA-256 completo obtenido por un canal de confianza independiente. El esquema muestra dos voces desde la muestra 19688 y 148584 muestras con cola. La reproducción guardada usa Node.js y el SDK TypeScript compilado sin Python ni motor. El emisor genera el ejemplo. La voz grave compact requiere aprobar cuatro sustituciones. No se cambia el cantante. Para resintetizar deben coincidir motor, capacidades y PCM. Si faltan recursos se conserva el audio aprobado salvo que se exija resíntesis. Con modelo o banco de voz externo solo se admite reproducción.

## zh

[OSTFP → C#](project-stems.md#zh)

通过独立可信渠道取得整个 OSTFP 的 SHA-256。图中两声部从第 19688 帧开始，含尾音共 148584 帧。接收端仅需 Node.js 与已构建的 TypeScript SDK 即可读取已存音频，无需 Python 或引擎。示例文件由发送端生成。低声部 compact 的四处近似发音需要明确许可。不会自动更换歌手。重新合成要求本地引擎标识、能力以及输出 PCM 吻合。缺少资源时按声部返回已确认的音频和原因，要求强制重合成时则报错。外部模型或音色库仅支持已存音频播放。

## Example contract

* `openSingingProject(bytes, pin, [lead,lower], policy="exact") → Promise<project>`. Optional Node example for the existing bounded, two-voice singing-transfer/2 fixture. Validate before any callback. Only `allow-approximation` permits approved substitutions. Reject invalid archives, unknown casts and unapproved pronunciation changes.
* `project.inspect(routes=[]) → plan`. Read `storedReady`, `dependencies`, `pcm`, `voices[].job`, `approximations` and `blocker`. A null blocker means a candidate, not a completed render. Supply [voiceId, {engine:{id,version,sha256},model:null,voicebank:null,call}] entries using independently measured local identity and a trusted `(message, AbortSignal) => reply` callback. See [working process routes](../../../../../../examples/sdk/offline-singing/check_singing_project.mjs). No executable path comes from the package.
* `project.render(routes=[], {range,requireFresh=false,timeoutMs=30000}={}) → Promise<result>`. Optional absolute half-open [start,end) inside stored PCM. The deadline is per asynchronous callback, 1–120000 ms. It cannot interrupt synchronous blocking code. Use separate processes for isolation. Results support [readBlock](../../../../../../examples/sdk/offline-singing/singing_host.mjs). Check `stems[].route` (stored or resynthesized), `reason`, `resumedAt` and `pcm`. Readiness, callback failures, timeouts and mismatches are per voice. Strict mode rejects the transaction. Equality applies only to requested samples.
* Verified on Windows x64, Node 24.19.0, SDK 1.1.27 and Python 3.12.14 for generation. Both stored, one regenerated, both regenerated, [88400,112800) and tail [167792,168272). Separate C++ stored playback example. No real DAW, live synthesis or listening judgment.
