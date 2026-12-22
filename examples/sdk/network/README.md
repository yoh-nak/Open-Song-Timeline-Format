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
| GET | 200 · applied / not-applied / unknown |
| POST · exact preapproved propose bytes, up to 30,000 bytes | 200 · receipt |
| Wrong length or framing / expired grant / wrong scope / different bytes of same length | 400 / 403 / 404 / 409 |

The routes and response JSON are local host conventions. The host derives a fixed commit key for each approved transaction. The Node.js client uses fetch. Both proposals and all project bytes already exist on the Python host. No generic upload, remote login or TLS. Keep the host on loopback. Next verify authenticated HTTPS on two devices with loss and delay, then measure clock drift and Visit alignment separately.

本例の経路と応答JSONはホスト固有です。Node.jsはfetchで送信します。両案と素材はPythonホストに配置済みです。ループバック専用で、任意ファイルの送信、外部ログイン、TLSは対象外です。次は別端末間の認証付きHTTPSで欠落・遅延を検証し、時計のずれとVisitの一致を別途測定します。

Las rutas y el JSON son locales. Node.js usa fetch. El anfitrión Python ya tiene las propuestas y los archivos. Solo bucle local, sin carga libre, acceso remoto ni TLS. Se probará HTTPS autenticado entre equipos con pérdidas y retrasos. La deriva del reloj y la alineación de Visit se medirán aparte.

路由和响应 JSON 为宿主约定。Node.js 使用 fetch。两个提案和素材已在 Python 宿主上。仅限本机回环，不支持任意上传、远程登录或 TLS。下一步在两台设备上验证认证 HTTPS 下的丢失和延迟，另行测量时钟漂移与 Visit 对齐。

[Host](host.py) · [Fixture](fixtures.py) · [Node.js](client.mjs) · [Tests](test_recovery.py)
