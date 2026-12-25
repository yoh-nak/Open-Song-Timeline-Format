# OSTFP → singing-stems/1 · singing-transfer/2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/project-stems.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/project-stems.md) [![Español](../../../../../images/nav/lang-es.svg)](project-stems.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/project-stems.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/project-stems.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[OSTFP](singing-project.md) · [C#](native-stems.md) · [CLI](../../../../../../examples/sdk/offline-singing/stored_stems.mjs) · [Node](../../../../../../examples/sdk/offline-singing/export_stems.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_project_stems.mjs)

~~~powershell
npm --prefix sdk/typescript run build
$d = "examples/sdk/offline-singing"
$env:PYTHONPATH = "sdk/python/src"
$python = (Get-Command python).Source
$pin = & $python -B -X utf8 "$d/make_transfer.py" mixed.ostfp --mixed --fractional
& "$env:WINDIR/Microsoft.NET/Framework64/v4.0.30319/csc.exe" /nologo /out:SingingStem.exe "$d/SingingStem.cs"
node "$d/stored_stems.mjs" mixed.ostfp $pin stems extended compact allow-approximation 88400 112800
node "$d/check_project_stems.mjs" mixed.ostfp $pin "$PWD/SingingStem.exe" saved
node "$d/check_project_stems.mjs" mixed.ostfp $pin "$PWD/SingingStem.exe" local $python
~~~

~~~js
import {exportProjectStems} from "./export_stems.mjs";
const manifest = await exportProjectStems(bytes, pin, cast, directory, {
  routes, range: [88400,112800], policy: "allow-approximation", requireFresh: false
});
~~~

~~~text
stored_stems.mjs FILE SHA256 NEW_DIRECTORY LEAD LOWER [POLICY [START END]]
Windows x64 · Node 24.19.0 · .NET Framework x64 · CPython 3.12.14 · SDK TS/Python 1.1.27
48 kHz mono s16le
19688                   87491   88400              112800             168272
| stored                 |       [ 24400 frames      )                    |
                         | resume →                   |
routes                   lead                         lower
0                        stored                       stored
1                        resynthesized                stored
2                        resynthesized                resynthesized
~~~

## ja

DAWのオフライン処理で、確認済みの二声を別トラックに渡す例。上の作成手順にはPythonが必要。受信側のCLIはビルド済みTypeScript SDKとNodeで動き、音源もPythonも不要。信頼できる別経路からパッケージのSHA-256を渡す。新規ディレクトリを指定し、曲頭基準の開始以上・終了未満を選ぶ。区間省略時は全体。既定の exact は代替発音を拒否する。例では明示的な許可で compact の4件を記録した。成功時は標準出力のJSONから voiceId で file と sha256 を選び、[C#の読み込み手順](native-stems.md#ja)を使う。失敗時は終了値1と標準エラーのJSONを確認し、途中のファイルは使わない。

Node関数はPromiseで同じ一覧を返す。routes は[ホストが選んだ音源](singing-project.md#ja)。音源版・ハッシュ・機能・素材・PCMを照合し、再合成できない声部は保存音声に戻す。requireFresh が真なら失敗する。既定は routes が空、制限時間は呼び出しごとに30秒。packageSha256、dependencies、policy、声部別の route、reason、resumedAt、approximations を残す。requestId は元の歌唱要求、planId はパッケージ・スコア・配役・区間を識別する。保存と再合成で同じPCMなら同じパケットになる。外部モデル・音源バンクの解決、一般のOSTFP、実機DAW、リアルタイム、聴感は未検証。

## en

Send two verified voices to separate offline tracks. Python creates the fixture. The receiving CLI needs Node and the built TypeScript SDK only. Supply an independently trusted package SHA-256 and a new directory. Absolute song frames use [start,end), default full. Default exact rejects substitutions. Explicit approval recorded four compact approximations. On success select file and sha256 by voiceId from stdout JSON for the [C# reader](native-stems.md#en). On exit 1 read stderr JSON and discard partial files.

The Node promise returns the same manifest. Use [host routes](singing-project.md#en), default empty, 30 seconds per call. Check engine version, digest, capabilities, dependencies and PCM. Fall back per voice unless requireFresh demands failure. Keep packageSha256, dependencies, policy and per-voice route, reason, resumedAt and approximations. requestId identifies the original job. planId binds package, score, cast and interval across routes. Identical PCM yields identical packets for that selection. External model or bank resolution, arbitrary OSTFP, DAW integration, real time and listening untested.

## es

Importe dos voces verificadas en pistas separadas. Python crea el ejemplo. El receptor solo necesita Node y el SDK TypeScript compilado. Use SHA-256 de confianza independiente, una carpeta nueva y frames absolutos [inicio,fin), por defecto todo. exact rechaza sustituciones. Con permiso explícito se registraron cuatro aproximaciones compact. Elija file y sha256 por voiceId en el JSON de salida para el [lector C#](native-stems.md#es). Con código 1 lea JSON en stderr y descarte archivos parciales.

La promesa devuelve el mismo manifiesto. Las [rutas](singing-project.md#es) están vacías por defecto, con 30 segundos por llamada. Se comprueban versión, hash, capacidades, dependencias y PCM. Se usa la copia guardada por voz salvo que requireFresh exija fallo. Se conservan packageSha256, dependencies, policy, route, reason, resumedAt y approximations. requestId identifica la solicitud original y planId vincula paquete, canción, voces e intervalo. Para esa selección el mismo PCM produce paquetes idénticos. Sin validar modelos o bancos externos, OSTFP arbitrarios, DAW, tiempo real ni escucha.

## zh

将两个已验证声部分轨导入。制作样例需要 Python，接收端仅需 Node 和已构建的 TypeScript SDK。使用独立可信的包 SHA-256 和新目录。按歌曲绝对帧选取左闭右开区间，默认全曲。默认 exact 拒绝替代发音，显式允许后记录 compact 的四处替代。成功后从标准输出 JSON 按 voiceId 选择 file 和 sha256，交给 [C# 读取器](native-stems.md#zh)。退出码 1 时检查标准错误 JSON，丢弃不完整文件。

Node 函数以 Promise 返回同一清单。[路由](singing-project.md#zh)默认空，每次调用限时 30 秒。检查引擎版本、摘要、能力、依赖和 PCM。失败时逐声部回退至保存音频，requireFresh 为真时直接报错。保留 packageSha256、dependencies、policy、route、reason、resumedAt 和 approximations。requestId 标识原始请求，planId 绑定包、歌曲、配唱和区间。同一选择和相同 PCM 产生相同数据包。未验证外部模型或音库解析、任意 OSTFP、实际 DAW、实时性能或听感。
