# HTTP edit recovery · Efficient Exchange 1.0.0

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)
Machine-assisted text · 機械翻訳支援 · Traducción asistida · 机器辅助翻译

```powershell
# Repository root, Python 3.12 and Node.js 24 on PATH
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/network/test_recovery.py -v
```

```text
Python or Node.js        127.0.0.1 HTTP               SQLite
POST /offer ─────────────► S0 + approved identities
                     ◄──── 4 × blobRequest
POST /ranges/3, 2, 1 ────► GET /offer → pending [0]
POST /ranges/0 ──────────► ready (S0 unchanged)
POST approved proposal ──► Python host ──────────────► S1 + Undo(S0) + receipt
                       ×   exit(42) before reply
GET same identity ───────► restarted host ───────────► read receipt
                     ◄──── applied                     revision 1
POST identical bytes ────► applied                     revision 1
POST competing S0 ───────► not-applied / stale-base    revision 1
```

<a id="en"></a>
## Recover a title edit

Two tests alternate the first client. Both start from the same fixed 5.4 project. The Python host prechecks two exact proposals, Evening and Morning. It commits one, exits before replying and restarts with fresh grants. Read the receipt before retrying. A missing receipt means `unknown`. The previous project is saved for Undo. The example does not execute Undo.

<a id="ja"></a>
## 曲名変更の結果を確認する

2件の試験でPythonとNode.jsの送信順を入れ替えます。Pythonホストは固定5.4の同じプロジェクトから作った「Evening」「Morning」の2案を事前に照合します。片方を保存した直後、応答前に終了します。再起動後に新しい権限で受領記録を照会してから再送します。記録がなければ結果は `unknown` です。Undo用の元データを保存し、取り消し操作自体は実行しません。

<a id="es"></a>
## Recuperar un cambio de título

Las dos pruebas alternan el primer cliente. El anfitrión Python verifica dos propuestas exactas, Evening y Morning, del mismo proyecto 5.4. Guarda una y se cierra antes de responder. Tras reiniciarlo, usa una autorización nueva para consultar el recibo antes de reenviar. Si falta, el resultado es `unknown`. Se conserva el original sin ejecutar Deshacer.

<a id="zh"></a>
## 恢复曲名修改结果

两项测试交换 Python 和 Node.js 的发送顺序。Python 宿主预先核对同一 5.4 工程的两个提案 Evening 和 Morning，保存其中一个后在响应前退出。重启后使用新授权先查询回执再重发。缺少回执时结果为 `unknown`。保存原工程供撤销使用，未执行撤销操作。

## HTTP · Windows · SDK 1.1.27

`/review/{projectId}/{actor}/{transactionId}/{proposalSha256}`
`Authorization: Bearer <temporary grant>`

| Request | Result |
|---|---|
| POST /offer · JSON array of Base64 proposal envelope and Base64 BoundInventory | 200 · requests, pending indices and ready flag |
| GET /offer | 200 · pending indices and ready flag while staged |
| POST /ranges/{index} · blobChunk bytes | 200 · verified progress |
| GET | 200 · applied / not-applied / unknown |
| POST · exact preapproved propose bytes, up to 30,000 bytes | 200 · receipt |
| Invalid framing / expired grant / wrong scope / incomplete or conflicting data | 400 / 403 / 404 / 409 |

The routes and response JSON are local host conventions. The host derives a fixed commit key for each approved transaction. The Node.js client uses fetch. Only S0 and approved identities reach the host at launch. Python constructs the messages for both clients. The host requests four ranges of up to 256 bytes each for the changed Manifest and Score. Evening needs 843 bytes and Morning 841, excluding protocol overhead. The unchanged mimetype is reused. Staging is volatile. After a restart, query the receipt and resubmit the offer if still unknown. Recheck all ranges after a whole-member mismatch. The example limits each offer to 32 ranges and each HTTP request body to 30,000 bytes. No generic upload, remote login or TLS. Keep the host on loopback. Next verify authenticated HTTPS on two devices with loss and delay, then measure clock drift and Visit alignment separately.

本例の経路と応答JSONはホスト固有です。Node.jsはfetchで送信します。起動時に渡すのは元のプロジェクトと承認済みの識別情報だけです。両クライアントのメッセージはPythonで作成します。変更されたManifestとスコアを最大256バイトずつ4区間で転送し、mimetypeは再利用します。通信の付加情報を除くとEveningは843バイト、Morningは841バイトです。全体が一致しなければ全区間を再取得します。転送途中のデータはメモリ上にあり、再起動後は受領記録を照会し、結果が不明なら同じ案を再提出します。1案につき最大32区間、HTTP要求本文は最大30,000バイトです。ループバック専用で、任意ファイルの送信、外部ログイン、TLSは対象外です。次は別端末間の認証付きHTTPSで欠落・遅延を検証し、時計のずれとVisitの一致を別途測定します。

Las rutas y el JSON son locales. Node.js usa fetch. El anfitrión recibe al inicio solo S0 y las identidades aprobadas. Python prepara los mensajes. Se reutiliza mimetype y se transfieren cuatro rangos de hasta 256 bytes de Manifest y Score (843 o 841 bytes sin cabeceras ni envoltorios). Si falla la verificación global, repite todos los rangos. Tras reiniciar se pierde la preparación. Consulta el recibo antes de reenviar. Máximo 32 rangos por propuesta y 30 000 bytes por solicitud. Solo bucle local, sin carga libre, acceso remoto ni TLS. Se probará HTTPS autenticado entre equipos con pérdidas y retrasos. La deriva del reloj y la alineación de Visit se medirán aparte.

路由和响应 JSON 为宿主约定。Node.js 使用 fetch。宿主启动时仅收到 S0 和已批准的标识。Python 构造两端消息。复用 mimetype，仅传输 Manifest 与乐曲的四段数据，每段最多 256 字节，净数据为 843 或 841 字节。整体校验失败后重传全部分段。重启会丢失暂存内容，先查回执再提交。每项提案最多 32 段，每次请求正文最多 30,000 字节。仅限本机回环，不支持任意上传、远程登录或 TLS。下一步在两台设备上验证认证 HTTPS 下的丢失和延迟，另行测量时钟漂移与 Visit 对齐。

[Host](host.py) · [Transfer](transfer.py) · [Fixture](fixtures.py) · [Node.js](client.mjs) · [Tests](test_recovery.py)
