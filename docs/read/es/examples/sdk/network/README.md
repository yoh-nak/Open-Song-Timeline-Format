# HTTP and HTTPS edit recovery · Efficient Exchange 1.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/network/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/network/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/network/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/network/README.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)
Machine-assisted text · 機械翻訳支援 · Traducción asistida · 机器辅助翻译

```powershell
# Repository root, Python 3.12 and Node.js 24 on PATH
$env:PYTHONPATH = "sdk/python/src"
# Test certificates only, in a disposable Python environment
python -m pip install -r examples/sdk/network/requirements-mtls.txt
python -m unittest discover -s examples/sdk/network -p 'test_*.py' -v
```

<a id="standalone"></a>
## Separate processes · 独立起動 · Procesos separados · 独立进程

[CLI](../../../../../../examples/sdk/network/review.py) · [Windows test](../../../../../../examples/sdk/network/test_standalone.py) · [TLS](../../../../../../examples/sdk/network/transport.py) · [WAV fixture](../../../../../../examples/sdk/network/wav_fixture.py)

```powershell
# Windows loopback test with temporary credentials and independent working directories
python examples/sdk/network/test_standalone.py -v
```

```text
Sender / 送信側                                  Host / ホスト
base.ostfp + result.ostfp + intent.json           base.ostfp
prepare → offer.json ─── separate handoff ──────► inspect → approve SHA-256
client.key + client.pem                           server.key + server.pem + client.pem
send ─────────────── mTLS + approved ranges ────► serve → review.sqlite
     ◄──────────────────── receipt ──────────────        → export → saved.ostfp
```

**English** · Start from the same closed 5.4 snapshot. Prepare the offer with a scoped intent and give the host the offer and public client certificate separately. Check project, document pointers, assets and digests before approving. Inspection shows declared changes. The host checks the actual bytes during upload. Keep private keys on their respective endpoints. Use a trusted test network only. The certificate must include the server IP in its IP subject alternative names. The Python example defaults to 127.0.0.1 port 8443 and accepts an explicit private IPv4 address. Only separate processes on Windows 127.0.0.2 were tested here. Two physical devices remain unverified.

**日本語** · 両者が同じ固定5.4のスナップショットを用意します。送信側は変更範囲を指定して提案を作成し、提案ファイルとクライアントの公開証明書をホストに別途渡します。ホストは対象プロジェクト、変更箇所、素材、ダイジェストを確認し、承認する提案のSHA-256を指定します。事前確認は申告内容が対象で、実データは転送時に検査します。秘密鍵は各端末で保管します。信頼できる試験用ネットワークに限定し、サーバー証明書のSANに接続先IPを登録してください。既定は127.0.0.1の8443番ポートです。プライベートIPv4を明示指定できます。今回はWindowsの127.0.0.2で別プロセスを検証しました。別端末間は未検証です。

**Español** · Ambos usan la misma instantánea cerrada 5.4. Entrega al anfitrión la propuesta y el certificado público del cliente. Revisa el proyecto, los cambios declarados y las huellas antes de aprobar. Los bytes se validan al recibirlos. Conserva cada clave privada en su equipo. Usa una red de pruebas de confianza y un certificado con la IP del servidor en SAN. El valor inicial es 127.0.0.1 y puerto 8443. Se admite IPv4 privada explícita. Se probaron procesos separados en Windows con 127.0.0.2. Falta validar dos equipos.

**简体中文** · 双方使用同一份依赖完整的 5.4 快照。将提案文件和客户端公钥证书另行交给宿主。批准前核对工程、声明的修改范围、素材和摘要，传输时再校验实际字节。各端保管自己的私钥。仅用于可信测试网络，服务器证书的 SAN 应包含目标 IP。默认地址为 127.0.0.1，端口为 8443，可明确指定私有 IPv4。已在 Windows 的 127.0.0.2 上验证独立进程，尚未验证两台设备。

```powershell
# Both sides, from the repository root with PYTHONPATH set as above
$cli = "examples/sdk/network/review.py"
$ip = "127.0.0.1"

# Sender
python $cli prepare --base base.ostfp --result result.ostfp --intent intent.json --out offer.json

# Host, after receiving offer.json and client.pem
python $cli inspect --base base.ostfp --offer offer.json
$approved = Read-Host "Reviewed offer_sha256"
python $cli serve --base base.ostfp --offer offer.json --approve-sha256 $approved --actor guest --participant-cert client.pem --ca ca.pem --cert server.pem --key server.key --address $ip --db review.sqlite

# Sender, while the host is running
python $cli send --base base.ostfp --offer offer.json --result result.ostfp --actor guest --ca ca.pem --cert client.pem --key client.key --address $ip

# Host, after applied
python $cli export --db review.sqlite --out saved.ostfp
```

| Operation | English / 日本語 / Español / 简体中文 |
|---|---|
| `GET /review/{project}/{actor}/{tx}/{digest}/grant` | Pinned client only / 登録した証明書のみ / Solo certificado autorizado / 仅限绑定证书 |
| `serve` | One approved change per database / 1データベースにつき1案 / Una propuesta por base / 每库一项提案 |
| `send` | Repeat for receipt after restart / 再起動後は同じ操作で結果照会 / Repetir para recuperar el recibo / 重启后重复操作查询回执 |
| `export` | New file only, verified project members / 新規ファイルのみ、メンバーを照合 / Solo archivo nuevo y miembros verificados / 仅新文件，校验成员 |

<a id="restart"></a>
## Restart recovery · 再起動時の自動再開 · Recuperación tras reinicio · 重启恢复

[Client](../../../../../../examples/sdk/network/delivery.py) · [Host](../../../../../../examples/sdk/network/host.py) · [Test](../../../../../../examples/sdk/network/test_session_status.py)

```powershell
python $cli send --recover-restart --base base.ostfp --offer offer.json --result result.ostfp --actor guest --ca ca.pem --cert client.pem --key client.key --address $ip
```

```text
WAV  0..3 saved → restart → grant → receipt unknown → 4..11 → commit
      commit saved → restart → grant → receipt applied → done
```

**English** · To continue a WAV upload after one host restart, add `--recover-restart` to the original send. Keep the same address, port and SQLite database. The host adds a persistent random store ID on startup. The sender checks a new instance and grant, unchanged store ID and access generation, then reads the receipt first. A copied database retains its ID. This cannot detect rollback. Older hosts lack the required evidence. The original retry budget still applies. On failure check `status` before another send. Without the option, restart recovery remains manual.

**日本語** · WAV送信中のホスト再起動に一度だけ対応するには、最初の送信に `--recover-restart` を付けます。同じアドレス、ポート、SQLiteファイルでホストを起動してください。初回起動時に保存先の識別子を自動で記録します。起動識別子と編集許可が新しく、保存先の識別子と権限の世代が前回と同じ場合だけ再開します。再開時はまず確定結果を照会します。データベースのコピーにも識別子が残るため、過去の状態への巻き戻しは検知できません。旧ホストでは必要な情報が得られません。再試行回数の上限は引き継ぎます。失敗時は `status` で結果を確認してください。オプションを省略すると従来どおり手動で再開します。

**Español** · Añade `--recover-restart` al envío inicial para tolerar un reinicio. Conserva dirección, puerto y base SQLite. El anfitrión guarda un ID al iniciar. Con una instancia y un permiso nuevos, se exige el mismo ID y la misma generación de acceso antes de consultar el recibo. Las copias conservan el ID y no se detecta una restauración anterior. Se mantiene el límite de reintentos. Los anfitriones antiguos carecen de estos datos. Si falla, consulta `status`. Sin la opción se reanuda manualmente.

**简体中文** · 首次发送时添加 `--recover-restart`，可在宿主重启后自动恢复一次。请沿用相同地址、端口和 SQLite 数据库。宿主启动时保存随机库标识。发送端确认实例和许可已更新、库标识和权限代次不变后，先查询回执。数据库副本保留标识，无法检测回滚。旧宿主缺少必要信息。重试次数上限保持不变。失败时先用 `status` 查询。默认仍为手动恢复。

<a id="status"></a>
## Session status · 接続と進捗の照会 · Estado de la sesión · 会话状态

[CLI](../../../../../../examples/sdk/network/review.py) · [Host](../../../../../../examples/sdk/network/host.py) · [Test](../../../../../../examples/sdk/network/test_session_status.py)

```powershell
# Sender, using the same files and address as send. No result.ostfp is needed.
python $cli status --base base.ostfp --offer offer.json --actor guest --ca ca.pem --cert client.pem --key client.key --address $ip

# Host only, using its local database
python $cli suspend --db review.sqlite --actor guest
python $cli resume --db review.sqlite --actor guest
```

| phase | English / 日本語 / Español / 简体中文 |
|---|---|
| `not-started` | No staged offer / 転送前 / Sin propuesta preparada / 尚未暂存 |
| `transferring` | Missing ranges / 未受信区間あり / Faltan rangos / 仍缺分段 |
| `ready` | Complete, awaiting commit / 受信完了・確定待ち / Pendiente de confirmación / 已接收，待提交 |
| `applied` | Receipt verified / 確定記録を照合済み / Recibo verificado / 已验证提交回执 |
| `not-applied` | Not adopted / 不採用 / Sin aplicar / 未采用 |

```text
12 ranges · 20,980 B
[0,1,3] saved → 9 pending · 17,196 B → suspend → 403 → resume → new grant
ready · 0 B pending · unknown → commit → applied
```

**English** · One authenticated GET checks the approved envelope, actor and transaction. It neither obtains a write grant nor sends a project. The instance ID changes on host restart. The access generation changes on each actual suspension or resumption. Suspension persists across restarts and blocks status, upload and commit. Run send again for a fresh grant after resuming. Saved ranges and committed edits remain intact. This local control does not revoke the certificate itself.

**日本語** · 認証済みのGETを1回送り、承認済みの提案、参加者、取引を照合します。書き込み許可は取得せず、プロジェクトも送信しません。`instance` はホスト再起動時に、`generation` は権限状態が切り替わるたびに変わります。停止中は照会・転送・確定を拒否し、再起動後も停止を維持します。再開後は同じ `send` を実行して新しい許可を取得します。受信済み区間と確定済みの編集は残ります。証明書自体の失効は別途管理します。

**Español** · Una consulta GET autenticada comprueba propuesta, participante y transacción sin pedir permiso de escritura ni enviar el proyecto. El identificador de instancia cambia al reiniciar y la generación cambia al suspender o reanudar. La suspensión persiste y bloquea consulta, envío y confirmación. Repite send tras reanudar para recibir un permiso nuevo. Se conservan los rangos y las ediciones guardadas. El certificado sigue vigente.

**简体中文** · 单次认证 GET 核对提案、参与者和事务，不获取写入许可，也不发送工程。宿主重启时实例标识会变化，暂停或恢复时权限代次会变化。暂停后无法查询、传输或提交，重启后仍保持暂停。恢复后重新运行 send 获取新许可。已接收分段和已提交编辑均保留。证书吊销另行管理。

| JSON | Meaning / 意味 / Significado / 含义 |
|---|---|
| `elapsedMs` | One HTTPS exchange including connection setup / 接続を含む照会時間 / Consulta con conexión / 含建连的查询耗时 |
| `pending`, `remainingBytes` | Missing indices and payload bytes / 不足区間番号と正味バイト数 / Índices y bytes pendientes / 缺失的分段编号和净字节数 |
| `error` (exit 3) | `local-credentials`, `connection-refused`, `timeout`, `server-certificate`, `tls-handshake`, `access-denied`, `review-mismatch`, `invalid-response`, `no-verified-response`, `connection-failed` |

<a id="delivery"></a>
## HTTPS · Request recovery / 自動復旧 / Recuperación / 自动恢复

[Python](../../../../../../examples/sdk/network/delivery.py) · [Test](../../../../../../examples/sdk/network/test_delivery.py) · [Test host](../../../../../../examples/sdk/network/impaired_host.py)

```powershell
python examples/sdk/network/test_delivery.py -v
```

```python
# Within a running test session, using the same approved identities as test_delivery.py
from delivery import ReviewClient
client = ReviewClient(port, grants["alice"], files["alice"], timeout=5, max_losses=5)
proposal, _, result = edits["alice"]
receipt = client.deliver("alice", base, proposal, result)
print(receipt["outcome"])
```

```text
200 ms  POST range 2 → lost before storage → GET /offer → resend range 2
        POST range 4 → saved, no reply    → GET /offer → continue with range 5
 60 s   POST commit  → lost before storage → GET receipt → unknown → GET /offer → ready
        POST commit  → saved, no reply    → GET receipt → applied (revision 1)
```

**English** · Each HTTPS attempt carries a fresh X-Review-Request value. The Python client ignores a replayed response with a different value. The short WAV test delays a reply past a one-second timeout and drops selected messages. Only one of 12 ranges is resent. All 46 ranges of the 60 s test are sent once. These are application-level faults on Windows loopback. The test does not measure packet loss between devices.

**日本語** · HTTPS要求ごとに X-Review-Request を更新し、識別子が古い応答を採用しません。短いWAVの試験では応答を1秒のタイムアウトより長く保留し、一部の要求と応答を破棄します。12区間のうち再送は保存されなかった1区間のみです。60秒のWAVは全46区間を各1回送信します。Windowsのループバック上でアプリケーションの送受信を中断する試験です。端末間のパケット損失は測定していません。

**Español** · Cada intento HTTPS lleva un nuevo X-Review-Request. Python descarta respuestas antiguas. Con el WAV corto, el anfitrión retrasa una respuesta más de un segundo y descarta mensajes. Solo se reenvía uno de 12 rangos. Los 46 rangos del WAV de 60 s se envían una sola vez. Son fallos de aplicación en el bucle local de Windows. No se midió pérdida de paquetes entre equipos.

**简体中文** · 每次 HTTPS 请求使用新的 X-Review-Request，Python 忽略旧响应。短 WAV 测试延迟响应超过一秒并丢弃部分消息，12 段中仅重发未保存的一段。60 秒 WAV 的 46 段均只发送一次。这是 Windows 本机回环应用层测试，未测量跨设备丢包。

| Result | English / 日本語 / Español / 简体中文 |
|---|---|
| `applied` / `not-applied` | Check the receipt / 採否を確認 / Consultar el recibo / 查看回执 |
| `DeliveryUnknown` | Query again with the same identity / 同じ取引を再照会 / Consultar la misma transacción / 重新查询同一事务 |
| `Rejected` | Stop on refusal or mismatched evidence / 拒否・不一致で停止 / Detener ante rechazo o discrepancia / 拒绝或不一致时停止 |
| `max_losses` | 0–10 per delivery, default 5 / 1回の転送全体で既定5回 / 5 por envío de forma predeterminada / 每次传输默认 5 次 |

<a id="mtls"></a>
## HTTPS · TLS 1.3 · 127.0.0.1

[Transport](../../../../../../examples/sdk/network/transport.py) · [Node.js](../../../../../../examples/sdk/network/client.mjs) · [Test](../../../../../../examples/sdk/network/test_mtls.py) · [X.509](../../../../../../examples/sdk/network/tls_fixture.py) · [Test dependency](../../../../../../examples/sdk/network/requirements-mtls.txt)

```powershell
python examples/sdk/network/test_mtls.py -v
```

```text
Python  + cert A + grant 1 → POST /offer → 6/12 ranges → host stops
Node.js + cert A + grant 2 → 403
Node.js + cert B + grant 2 → GET /offer → 6 remaining → commit → reply lost
Python  + cert B + grant 3 → GET receipt → applied
Node.js + cert B + grant 3 → same commit → revision 1
```

**English** · Set `tls` in trusted host startup JSON to `{ca, cert, key, participants}`. The first three values are PEM file paths. Map each participant to a distinct lowercase SHA-256 digest of their DER certificate. Clients use their own `{ca, cert, key}`. The host checks a trusted chain, the participant certificate and a fresh edit grant. A host restart activates a replacement allowlist. The 200 ms WAV test uses a temporary CA and leaves system trust untouched. This checks certificate possession. User enrollment, CA revocation and cross-device operation remain open.

**日本語** · ホストの起動設定で `tls` に `{ca, cert, key, participants}` を指定します。先頭3項目はPEMファイルのパスです。参加者ごとにDER証明書のSHA-256を小文字の16進数で1つずつ割り当てます。クライアントは自分の `{ca, cert, key}` を使います。ホストは証明書の信頼関係、参加者との対応、編集許可を確認します。許可リストの更新は再起動時に反映します。200ミリ秒のWAV試験では一時的な認証局を使い、OSの信頼設定は変更しません。検証したのは証明書に対応する秘密鍵の所持です。利用者登録、認証局による証明書の失効処理、端末間通信は未検証です。

**Español** · Configura `tls` con rutas PEM `{ca, cert, key}` y un mapa `participants` que asigne a cada participante la huella SHA-256 hexadecimal en minúsculas de su certificado DER. Cada cliente usa sus propios archivos. El anfitrión valida la cadena, la identidad y el permiso de edición. Los permisos nuevos se cargan al reiniciar. La prueba del WAV de 200 ms usa una CA temporal sin cambiar la confianza del sistema. No se probaron altas, revocación de certificados ni equipos separados.

**简体中文** · 在宿主启动配置的 `tls` 中设置 PEM 路径 `{ca, cert, key}`，并通过 `participants` 为每名参与者指定唯一的 DER 证书 SHA-256 小写十六进制指纹。客户端使用自己的证书和密钥。宿主检查信任链、参与者绑定及编辑许可，重启后更新许可名单。200 毫秒 WAV 测试使用临时 CA，不修改系统信任设置。未验证用户注册、证书吊销或跨设备通信。

Python ssl + Node.js https · [X.509 test fixture documentation](https://cryptography.io/en/latest/x509/tutorial/) · cryptography 50.0.2 (Apache-2.0 OR BSD-3-Clause, tests only)

## HTTP · 127.0.0.1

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

## [60 s WAV](../../../../../../examples/sdk/network/test_long_take.py) · 48 kHz · PCM16 · 2,880,000 frames

```text
Python → SQLite file    44 WAV ranges + Manifest + Score = 46
    507 during upload → GET /offer → resume missing ranges
    ready → stop → restart → 507 on commit → unknown, still ready
    restart → commit → applied → identical retry → revision 1
```

**English** · The Windows loopback test sends a 5,760,044-byte synthetic WAV. SQLite page limits simulate a full store. After HTTP 507, restore capacity and query the receipt. If unknown, read the missing indices with GET /offer. A ready proposal can retry the same commit. SQLite stores the replies on disk. The final SDK check still loads the complete project in memory.

**日本語** · WindowsのループバックHTTPで5,760,044バイトの合成WAVを送ります。試験ではSQLiteのページ数を制限します。HTTP 507を受けたら容量を確保して確定結果を照会し、結果が不明なら `GET /offer` で不足区間を取得します。準備済みなら同じ確定要求を再送できます。区間の応答はSQLiteファイルに保存します。最終検査ではプロジェクト全体をメモリに読み込みます。

**Español** · La prueba HTTP local de Windows usa un WAV sintético de 5 760 044 bytes y limita las páginas de SQLite. Tras un 507, recupera espacio y consulta el recibo. Si el resultado se desconoce, GET /offer indica los rangos pendientes. Si está listo, repite la misma confirmación. SQLite guarda las respuestas en disco. La validación final carga el proyecto completo en memoria.

**简体中文** · Windows 本机 HTTP 测试传输 5,760,044 字节的合成 WAV，并限制 SQLite 页数。收到 507 后先恢复容量并查询回执。若结果未知，用 GET /offer 查询缺失分段。若已就绪，重发相同的提交请求。分段响应保存于 SQLite 文件，最终校验仍将整个工程读入内存。

| Target WAV / 対象WAV / WAV de destino / 目标 WAV | Ranges / 区間数 / Rangos / 分段数 | Bytes per range / 区間 / Rango / 每段 | HTTP body / 本文 / Cuerpo / 请求正文 |
|---|---:|---:|---:|
| ≤ 64 KiB | ≤ 32 | ≤ 2,048 | ≤ 30,000 B |
| > 64 KiB | ≤ 256 | ≤ 131,072 | ≤ 180,000 B (POST /ranges/{index}) |

OSTFP ZIP32 ≤ 32 MiB · Expanded / 展開後 / Descomprimido / 解压后 ≤ 32 MiB · ≤ 10 members
POST /offer + POST commit ≤ 30,000 B each

## WAV · 48 kHz · PCM16 · 9,600 frames

```text
                 S0                              S1
backing.wav      110 Hz  ─── local reuse ──────► 110 Hz     0 B sent
take.wav         220 Hz  ─── replacement ──────► 330 Hz    19,244 B
manifest.json + score.ostf                                 1,736 B
Python → SQLite  [1,3,5,7,9,11] → stop
Node.js → GET /offer → [0,2,4,6,8,10] → ready → commit → stop → GET receipt
```

[WAV](../../../../../../examples/sdk/network/wav_fixture.py) · [SQLite](../../../../../../examples/sdk/network/staging.py) · [HTTP](../../../../../../examples/sdk/network/test_wav_resume.py)

<a id="en"></a>
### Resume a replacement recording

The host requests the entire changed WAV and two updated documents in 12 ranges of up to 2,048 bytes. The 20,980 bytes exclude envelopes and retries. The 200 ms synthetic recording is a bound resource. No clip playback is exercised. On restart, use a fresh grant and check the receipt first. If unknown, GET /offer lists missing indices. POST the same offer again to recover request details. Invalid saved data or revoked access discards staging. A missing stage requires a new offer.

## Recover a title edit

Two tests alternate the first client. Both start from the same fixed 5.4 project. The Python host prechecks two exact proposals, Evening and Morning. It commits one, exits before replying and restarts with fresh grants. Read the receipt before retrying. A missing receipt means `unknown`. The previous project is saved for Undo. The example does not execute Undo.

<a id="ja"></a>
### 別テイクの転送を再開する

伴奏はそのまま使い、差し替えるWAV全体と更新した2文書を最大2,048バイトずつ12区間に分けて送ります。通信の付加情報と再送を除く合計は20,980バイトです。200ミリ秒の合成音をスコアの素材として登録し、クリップの再生は行いません。再起動後は新しい権限で確定結果を照会します。結果が不明なら `GET /offer` で不足区間を確認し、同じ案の再提出で要求の詳細を取得できます。保存内容の破損や権限の失効で途中記録を破棄した場合は、改めて提案を送ります。

## 曲名変更の結果を確認する

2件の試験でPythonとNode.jsの送信順を入れ替えます。Pythonホストは固定5.4の同じプロジェクトから作った「Evening」「Morning」の2案を事前に照合します。片方を保存した直後、応答前に終了します。再起動後に新しい権限で受領記録を照会してから再送します。記録がなければ結果は `unknown` です。Undo用の元データを保存し、取り消し操作自体は実行しません。

<a id="es"></a>
### Reanudar la transferencia de una toma

Se conserva el acompañamiento. El WAV completo de reemplazo y dos documentos suman 20 980 bytes en 12 rangos de hasta 2048 bytes, sin mensajes ni reintentos. El tono sintético de 200 ms se vincula sin reproducirlo. Tras reiniciar, consulta el recibo con una autorización nueva. Si se desconoce el resultado, GET /offer devuelve los índices pendientes. Reenvía la propuesta para obtener los detalles. Se descartan datos dañados o sin permiso.

## Recuperar un cambio de título

Las dos pruebas alternan el primer cliente. El anfitrión Python verifica dos propuestas exactas, Evening y Morning, del mismo proyecto 5.4. Guarda una y se cierra antes de responder. Tras reiniciarlo, usa una autorización nueva para consultar el recibo antes de reenviar. Si falta, el resultado es `unknown`. Se conserva el original sin ejecutar Deshacer.

<a id="zh"></a>
### 恢复替换录音的传输

保留伴奏，传输完整的替换 WAV 和两个更新文档，共 20,980 字节，分为 12 段，每段最多 2,048 字节，不含封装和重试。200 毫秒的合成音仅绑定为素材，未测试播放。重启后用新授权查询回执。若结果未知，GET /offer 返回缺失分段。重新提交同一提案可获取请求详情。已损坏或已撤权的暂存数据会被丢弃。

## 恢复曲名修改结果

两项测试交换 Python 和 Node.js 的发送顺序。Python 宿主预先核对同一 5.4 工程的两个提案 Evening 和 Morning，保存其中一个后在响应前退出。重启后使用新授权先查询回执再重发。缺少回执时结果为 `unknown`。保存原工程供撤销使用，未执行撤销操作。

## HTTP · Windows · SDK 1.1.27

`/review/{projectId}/{actor}/{transactionId}/{proposalSha256}`
`Authorization: Bearer <temporary grant>`

| Request | Result |
|---|---|
| POST /offer · JSON array of Base64 proposal envelope and Base64 BoundInventory | 200 · requests, pending indices and ready flag |
| GET /offer | 200 · pending indices and ready flag while staged, 404 if absent |
| POST /ranges/{index} · blobChunk bytes | 200 · verified progress |
| GET | 200 · applied / not-applied / unknown |
| POST · exact preapproved propose bytes, up to 30,000 bytes | 200 · receipt |
| SQLite capacity reached | 507 · check the receipt and pending ranges after freeing storage |
| Invalid framing / expired grant / wrong scope / incomplete or conflicting data | 400 / 403 / 404 / 409 |

The routes and response JSON are local host conventions. The host derives a fixed commit key for each approved transaction. The Node.js client uses fetch. Only S0 and approved identities reach the host at launch. Python constructs the messages for both clients. The host requests four ranges of up to 256 bytes each for the changed Manifest and Score. Evening needs 843 bytes and Morning 841, excluding protocol overhead. The unchanged mimetype is reused. SQLite retains verified ranges until a terminal decision. Recheck all ranges after a whole-member mismatch. The title example limits each offer to 32 ranges and each HTTP request body to 30,000 bytes. The plain HTTP mode has no TLS or remote login. Keep the host on loopback. Next verify authenticated HTTPS on two devices with loss and delay, then measure clock drift and Visit alignment separately.

本例の経路と応答JSONはホスト固有です。Node.jsはfetchで送信します。起動時に渡すのは元のプロジェクトと承認済みの識別情報だけです。両クライアントのメッセージはPythonで作成します。変更されたManifestとスコアを最大256バイトずつ4区間で転送し、mimetypeは再利用します。通信の付加情報を除くとEveningは843バイト、Morningは841バイトです。全体が一致しなければ全区間を再取得します。SQLiteで採否決定まで受信済み区間を保持します。曲名変更は1案につき最大32区間、HTTP要求本文は最大30,000バイトです。平文HTTPモードはループバック専用で、外部ログインやTLSを使用しません。次は別端末間の認証付きHTTPSで欠落・遅延を検証し、時計のずれとVisitの一致を別途測定します。

Las rutas y el JSON son locales. Node.js usa fetch. El anfitrión recibe al inicio solo S0 y las identidades aprobadas. Python prepara los mensajes. Se reutiliza mimetype y se transfieren cuatro rangos de hasta 256 bytes de Manifest y Score (843 o 841 bytes sin cabeceras ni envoltorios). Si falla la verificación global, repite todos los rangos. SQLite guarda los rangos hasta la decisión final. Consulta el recibo antes de reenviar. Para títulos, máximo 32 rangos por propuesta y 30 000 bytes por solicitud. El modo HTTP sin cifrar solo usa el bucle local. Se probará HTTPS autenticado entre equipos con pérdidas y retrasos. La deriva del reloj y la alineación de Visit se medirán aparte.

路由和响应 JSON 为宿主约定。Node.js 使用 fetch。宿主启动时仅收到 S0 和已批准的标识。Python 构造两端消息。复用 mimetype，仅传输 Manifest 与乐曲的四段数据，每段最多 256 字节，净数据为 843 或 841 字节。整体校验失败后重传全部分段。SQLite 将暂存数据保留至最终决定。曲名修改提案最多 32 段，每次请求正文最多 30,000 字节。明文 HTTP 模式仅限本机回环。下一步在两台设备上验证认证 HTTPS 下的丢失和延迟，另行测量时钟漂移与 Visit 对齐。

[Host](../../../../../../examples/sdk/network/host.py) · [Transfer](../../../../../../examples/sdk/network/transfer.py) · [Fixture](../../../../../../examples/sdk/network/fixtures.py) · [Node.js](../../../../../../examples/sdk/network/client.mjs) · [Tests](../../../../../../examples/sdk/network/test_recovery.py)
