<a id="efficient-exchange-100の在庫要求を検査する例"></a>
# 检查 Efficient Exchange 1.0.0 清单请求

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/efficient-inventory-request.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/efficient-inventory-request.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/efficient-inventory-request.md) [![简体中文](../../../../images/nav/lang-zh.svg)](efficient-inventory-request.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/efficient-inventory-request.md)



将下一个 JSON 标记为 UTF-8 并将其转移到inspectEfficientInventoryRequest 或 inspect_efficient_inventory_request。

```json
{"protocol":"OSTF-Efficient-Exchange","protocolVersion":"1.0.0","messageId":"request.1","operation":"inventoryRequest","payload":{"projectId":"project.1","limits":{"maxInventoryBytes":65536}}}
```

预期的结果是原始字符串、消息ID、项目ID、宣布的上限。忽略了迪吉斯特的这一要求,向接收方要求现有冻结库存。SDK的检查本身不会收购或公开存储。这个例子没有执行。

您可以将 BoundInventory 记录的字符串转移到 inspectBoundInventory 或 inspect_bound_inventory。例如,在同一 JSON 内容中,如果 DataBase 64 显示的原始空白更改,那么sha256 也需要与原始空白相匹配。使用重定向值,就不会被打破。这个例子没有执行。

如果本地只有 manifest.json,则将其与其准确的路径和ByteSequence相匹配,并将其交给BoundInventory的测试。如果原始长度、SHA-256 和 JSON 值相匹配,则Manifest 已验证,未提供的分数将失去。这个例子没有执行。

如果合并的Score音频资源声明与Manifest的资产属性相匹配,则相关联状态将成为 matched-declaration。即使资产没有提供一个字符串,则会员的状态将作为单独失去的状态。这个例子没有执行。

要查看存储答案,请使用 inspectEfficientInventoryResponse 或 inspect_efficient_inventory_response。共通的确认数据只提供Manifest和Score到当地,资产失踪,资源声明等待匹配声明。这个例子没有执行。

如果您要求 6 位的blob 的结尾 2 位,则将 4 位的offset 和 2 位的byteLength。通过 inspectEfficientBlobRequest 或 inspect_efficient_blob_request 检查请求,并将其结果和答案交给查克测试。同一blob 不同范围的答案也被拒绝。这个例子没有执行。

如果您以 [3,6) 和 [0,4) 顺序接收 6 位元的blob,则第三个 offset 的重复bit 相匹配,则将由 assembleEfficientBlob 或 assemble_efficient_blob 组成。只有当整个迪士尼一致时才会返回结果。这个例子没有执行。

如果本地有完整的blob,请将已检查的请求和blob转移到 makeEfficientBlobChunk 或 make_efficient_blob_chunk。从合并的原个字符串中产生仅包含请求区域的答案。设置的边界案例 [共识数据](../../../../../sdk/fixtures/efficient-blob-cases.json) 我写的。执行未实施。

在 fragmentRequest 选项框中,将 documentPath 作为 score.ostf、pointer 作为 /song/title 和 purpose 作为 context,您可以要求固定存储中的曲名作为参考。目前的SDK正在检查到要求的结构。这个例子没有执行。

如果您将本地Score添加到已验证的要求和库存中,并拨打 resolveEfficientFragment 或 resolve_efficient_fragment,则您可以获得 /song/title 的值和 SHA-256 文件。如果在序列中指定 /tracks/01 则不会找到。TypeScript 的源运行测试中,我确认了两者。Python 尚未运行。

如果您选择 /tracks/0 的分数,则 entity 可以指定域核心、类型轨道和实际轨道 ID。答案测试需要每个选项单一结果或忽略,相同结果的重复被拒绝。TypeScript 的源源已验证。

通过向接收者提供已验证的固定Score,可以将答案中包含的曲名与原名相匹配。只改變答案的曲名,就變成 value-mismatch。对于 /resources/0 的选择,将可验证的资产列入依赖列表中。TypeScript 的源运行测试已验证。

在 BlobRecipe 中复制 abcdef 的 1 至 2 位元,并将! 连接为字面,则输出候选人将成为 bc!。各式各樣相匹配全入、字面和出口的SHA-256。TypeScript 的源运行测试已验证。Python 尚未运行。

通过 inspectEfficientProposal 或 inspect_efficient_proposal 检查建议,以确保如果有结果的库存,则食谱输出标识符是否属于该库存。如果没有存储结果,ReceptOutputsChecked 将保持虚假。TypeScript 的源运行测试中,两种案例都被验证。

如果在标准和结果库存中资产的SHA-256不同,则将对该路径进行替换,并宣布两者都是SHA-256。如果没有声明,存储差异检查将被拒绝。TypeScript 的源运行测试已验证。

只取代曲名的提议可以指定 /song/title 作为允许范围。當兩個原件和結果的Score交付時,將相同的差異。如果您保护 /song 或仅将许可更改为 /timeline,则将被拒绝。TypeScript 的源运行测试已验证。

如果您只提供存储和Manifest、Score,则checkEfficientProposalResources 会返回缺乏的资产识别器。如果添加正确的资产,则会通过本地测试,并拒绝将另一个字符串放在同一键上。TypeScript 的源源已验证。

您可以用推荐中的食谱复制结果Score,并以文本方式提供结果Manifest。如果未提供的副本,其SHA-256和长度不足列表,并添加正确的原件,将继续预检查。TypeScript 的源运行测试已验证。

在本地交易保持中,如果未经注册的提议以相同内容重新发送,则将返回相同状态号。经过预先检查后,转到等待主机,接收主机后准备好。破坏后再发送相同的提议,则将返回破坏状态。TypeScript 的源源已验证。

statusRequest 的交易 ID 和 SHA-256 提议 可存储状态,并使用 inReplyTo 的请求信息 ID 创建 ProposalStatus。discard 也将相同的标识符,并在主持人决定拆除后通知情况。TypeScript 的源运行测试已验证。

即使在保持 sequence 3 的 discarded 时, sequence 2 的 ready 到达,则不会恢复状态。如果到达 sequence 3 的 ready,则拒绝因为同一号码的内容是矛盾的。TypeScript 的源源已验证。

如果从同一个主机名称空间的检查点恢复破坏的交易,返回将恢复保留的破坏状态。收到的交易恢复后,需要重新审查和接收主机。TypeScript 的源源已验证。

应用于参考主持人接受的提议,同一个承诺密钥的重发将返回保存的结果。如果另一个交易指定了旧标准,则将成为 stale-base 并保持现状。TypeScript 的源源已验证。

當委員會接收記錄進行檢查時,原始要求和建議固定結果的存款SHA-256交付。指示不同结果的应用被拒绝,而与 outcome-unnown 诊断相伴的未知将被保留为未确定的结果。TypeScript 的源源已验证。

如果在当前存储的同一名称空间中恢复订单的检查点,则将存储的接收记录返回同一密钥的重发。未记录的密钥的返回图将成为未知。TypeScript 的源源已验证。

在 SQLite 中保存共享检查点时,指定您上次阅读的版本。如果在另一个版本中进展,则将成为竞争。如果您在保存后只失去了回复,则可以将存储在新版本中的字符串结合并恢复。Node.js 的源运行测试,包括数据库重新打开。
