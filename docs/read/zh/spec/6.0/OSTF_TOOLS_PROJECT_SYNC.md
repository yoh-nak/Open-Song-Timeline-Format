<a id="ostf-tools-project-synchronization"></a>
# OSTF 工具项目同步

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![简体中文](../../../../images/nav/lang-zh.svg)](OSTF_TOOLS_PROJECT_SYNC.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

**开发规范。** Project Sync 修订版 1 是可与 [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md) 配合使用的可选运行时能力。只有主机和 Tool 均支持时，才可声明能同步运行。该契约独立于传输方式。下文的可选 VST3 绑定使用独立接口。Core、OSTFP 和 Plugin Context 文件格式保持不变。

<a id="update-every-open-tool"></a>
## 更新每個開放工具

DAW拥有当前项目状态。当它接受项目中的编辑时,它必须向每个项目的活动项目同步订阅宣布新状态,包括原始工具和工具,其窗口或选项不包含更改的材料。DAW 必须在整个编辑完成后才发布。编写项目文件到磁盘是不必要的通知接受的内存编辑。

工具必须自动更新完整的项目视图,每个有权阅读。此视图包含在背景中使用的数据,例如速度编辑器使用的和谐,即使其窗口只显示所选择的笔记。用户的视图、选择和可编辑范围在通知中保持不变。具有较小授予的阅读范围的工具接收更新信号,并更新该范围。信号不提供额外的阅读或编辑许可。

```mermaid
flowchart LR
  a["Tool A · edit harmony"] --> commit["DAW · commit project revision 42"]
  commit --> an["Tool A · refresh its view"]
  commit --> bn["Tool B · refresh authorized background data"]
  bn --> view["Tool B · keep selected notes on screen"]
```

<a id="runtime-messages"></a>
## Runtime 消息

主持人将一个工具例子、一个开放项目例子和一个阅读奖金分配一个模糊的订阅 ID。新项目开放或更改的阅读补贴需要新的订阅。歌曲 ID 或文件名不能替换一个开放的例子 ID。同步修订是由主机为开放案例分配的积极安全整体。它增加了一倍,每一个承诺的更新,包括 Undo 或 Redo,并且从未与数据旋转。在审查范围耗尽之前,主机关闭审查域,并设置一个新的开放例子 ID 和订阅。这个数字与协议修订分开,不需要保存的核心修订字段。

| Exchange | 需要的数据和行为 |
|---|---|
| Subscribe | 设定奖金并以注册为原子,以便不能错过竞争对手的承诺。 |
| 项目更新 | 发送订阅 ID 和新项目审查。通知破坏了以前的阅读视图,并且不包含任何更改的数据或对象身份证。 |
| 阅读当前的Snapshot | 该工具提供其订阅 ID 和它所学到的最小修订。主持人返回对此修订或更新的完整、一致的授权视图,或者信号要求必须撤回,或者订阅已结束。 |
| Close | 关闭工具、项目关闭或阅读补贴变更的订阅。忽略迟到的消息;在新订阅下重新获取一个截图。 |

下面的通知确定了进行的修订,而不是数据本身。运输必须保留每个观点与其订阅和修订之间的联系。大视图只能从一个粘贴的截图中读取部分。没有要求将项目合并到现有提议库。

```json
{"subscriptionId":"sub.velocity","projectRevision":42}
```

<a id="ordering-and-pending-proposals"></a>
## 提交和等待的提议

1. 主机可能会在最新修订中收集通知,但必须在工具在背景下打开时提供最新修订。该工具在新修订到来时标记了其隐藏的视图,并在没有等待UI焦点的情况下安排更新,并忽略了重复或更古老的修订。即使中间通知被忽略,一个完整的截图修复了存储库。如果连接中断,将项目依赖的工作暂停,直到视图更新。
2. 在收到完整授权的截图后,原子上取代旧共享视图,至少作为最高观察的修订一样新。忽略旧或错误订阅的截图。使用稳定的 ID 和清晰或旗帜的选项解决保存的选项,其对象不再存在。工具本地控制和未公布的草案可以保持。
3. 任何基于更古老的修正案的即将提出的提议,即使其自己的选择没有受到影响。主持人检查了项目的准确情况和审查。一个工具只能从现有编辑确认规则下更新视图中重新计算。单独的更新永远不会适用于即将提出的建议。
4. 通知从工具、DAW 或其他来源接受的编辑,无论显示的轨道如何。Undo 和 Redo 跟随相同的路径,新的修订。预测、下跌、拒绝的提议、无效编辑和未改变的储备不会推进修订或引发更新。在主机控制路径上进行序列交付,在音频呼叫回归之外,并在发布编辑锁后。

<a id="using-the-sdk-in-the-tool"></a>
### 使用 SDK 在工具中

从最初授权的截图中创建一个 ProjectSyncClient。食物在控制路线上注意到。当报告正在进行的阅读时,请求订阅和提供的最低修订。将完成的回复返回客户。更新的注意事项取代了一个出色的阅读。虽然视图是固定的或分开的,客户端不会显示当前的截图。當地UI 狀態可能保留最後顯示,但不得使用此顯示為新鮮的項目資料。

双重通知不会产生额外的工作。延迟回复只能完成阅读,如果它属于当前订阅,并满足最近观察到的修订。创建一个新的客户端后重新连接与新订阅和其初始截图。SDK 不安排 I/O,处理时间出,或取代主机的最终编辑审查检查。

TypeScript 和 Python 主机可在串行控制路径上替换活动订阅。主机会先验证新的读取范围，再发出快照。替换成功会结束旧订阅，项目修订号保持不变。Tool 使用返回的快照创建新客户端。 [替换读取和编辑授权的图示及示例](../../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="vst3-binding"></a>

## VST3 连接

实验性的 [C++ 声明](../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp) 在已加载的 Tool 组件上公开一个可选接口。主机独立于编辑能力发现该接口，并提供绑定到一个订阅的只读源。关闭或撤销订阅会使该源失效。主机接入新源时，Tool 替换源并丢弃旧快照。传入空源时解除连接。

只有主机控制路径通话添加并更改通知。该工具记录了收到的最高审查和时间表捕获后,呼叫回来,没有等待UI焦点。在附件上,计划从修订1或更新的初始捕获。成功地,该消息来源引用了一个不可变的 UTF-8 JSON 视图,适用于同一修订中多个有限的阅读。订阅者必须拒绝观点,如果订阅变更。授权视图的形状属于阅读奖金,而全分数奖金返回原始承诺的核心JSON比特。

Attach 成功保留非零源。Detach 释放它,即使项目结束时也必须工作。捕获成功返回一个拥有视图参考;退出或失败返回零。主持人拒绝在被取消的来源捕获。每个视图都报告了一个积极的安全评估和一个安全的巴特长度。它必须复制所需的整个范围或未写作失败。呼叫者检查长度并拒绝过度或不完整的视图。主机将与当前附件相关的通知,并在提交工具之前将提前附件的通知放下。主持人将生命周期、通知和拍摄截图的收购进行序列化;任何一方都不会在音频通话中提交本合同,也不会允许例外通过ABI。主持人必须在释放其组件之前退出。

<a id="implementation-and-conformance"></a>
## 实施与符合

在同一项目上测试两个开放工具,加上另一个开放项目上的工具。一个显示和谐的工具,另一个显示笔记,执行一个规模编辑。检查第二个工具可以阅读其背景视图中的更新和谐,同时保持其选择。此外,练习Undo,一个等待的钢板编辑,加热和延迟的消息,重新连接,以及一个狭窄的阅读授权。确保未相关项目没有收到通知,而狭窄的补贴则没有提供额外的数据。

TypeScript 和 Python SDK 提供一个过程中的 Project Sync 主机。DAW 根据授权范围提供不可变的视图,在其控制路线上进行主机通话和调查通知。通知保持在订阅者进行审查之前可用。主持人不承诺编辑 DAW 或安排调查。参考示例使用相同的规模编辑和 Undo 在两个 SDK。一个 Windows 参考测试加载了相同的本地测试 VST3 的两个例子,并检查了在控制路通知后阅读编辑和无视视图。这是一个实验性强制性。独立的 DAW 互动性仍然开放。

<a id="read-views-from-a-saved-edit-and-undo"></a>
### 读取已保存编辑与撤销的视图

使用[原生构建命令](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)构建 Windows 测试、提案加载器与 VST3 测试组件。构建 TypeScript SDK 后运行以下命令。

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

参考主机从 Core 读取选中的和声，通过共享提案接口请求 VST3 测试组件添加 OSTF 音阶。主机应用提案并将 Core 乐曲保存至 SQLite。它通过另一个连接打开检查点，将一个 Tool 的范围缩小到所选音符，再通过撤销还原并保存原始字节。同一 VST3 模块的两个实例通过 Project Sync 草案绑定接收相应视图。提案加载器和同步测试使用不同实例。

添加 `--ostfp`，可用[两路发送示例项目](../../../../../examples/sdk/mixer-sends/two-sends.ostfp)运行同一测试。SDK 先更新 Manifest 与 Production Session 中的乐曲 SHA-256，再更新 Manifest 中 Production Session 的 SHA-256。录音字节、素材绑定、音频片段和混音设置均保留。撤销逐字节恢复完整的 OSTFP ZIP。VST3 实例只收到获授权的乐曲视图。

要同时运行 Python 参考主机，请在 `--ostfp` 后附上 Python 可执行文件。

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

Python 主机查询同一个 VST3 模块并打开独立的 SQLite 数据库。检查器比较两个主机的请求、返回提案的字节以及归档中每个已保存成员的精确字节。撤销时，Python 和 JavaScript 主机各自在自己的数据库恢复原 ZIP。原生 Project Sync 测试使用 JavaScript 主机重新加载的视图。

OSTFP 测试还运行另一个 SQLite 写入进程。其他写入完成后，原主机的保存会失败，原主机保有的文件与上次保存的修订不变。重复保存不会产生通知。内存中的撤销照常发布一次新修订。用过期存储修订保存该撤销时，另一进程的归档保持原样。

```mermaid
sequenceDiagram
    participant Host as SDK reference host
    participant P as VST3 proposal instance
    participant Store as SQLite
    participant A as Tool A
    participant B as Tool B
    Host->>P: Request edit for the selected harmony
    P-->>Host: Scale addition proposal
    Host->>Store: Save and reload Core with the added scale
    Host-->>A: Notify revision 2, then narrow to the selected note
    Host-->>B: Notify revision 2, read the saved harmony
    Host->>Store: Undo, save and reload the original Core
    Host-->>A: Revision 3, read the same selected note
    Host-->>B: Revision 3, read the restored harmony
```

<a id="reload-an-ostfp-and-carry-its-storage-revision-forward"></a>
### 重新读取 OSTFP 并继承存储修订号

同一 `--ostfp` 测试会重新读取另一个 SQLite 连接保存的曲名更改。SDK 接受重新加载后，会话管理器才采用该次读取取得的存储修订号。如果字节完全相同但存储修订号更新，适配器仍会采用新修订号，而项目不发布通知。重新加载后若另一写入者先保存，下次保存将检测到冲突，并保留本地编辑和较新的 OSTFP。

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Writer as Other writer
    Manager->>Store: Read OSTFP bytes and storage revision
    Note over Manager: If view projection fails, keep the current view and save baseline
    Note over Manager: On successful retry, adopt the revision read with the package
    Writer->>Store: Commit a newer revision
    Manager->>Store: Save using the revision accepted at reload
    Store-->>Manager: Conflict, keep the newer OSTFP
    Note over Manager: Keep the unsaved local edit
```

给 `--ostfp` 测试传入 Python 可执行文件，即可用 Python SDK 重复重新加载与并发写入过程。参考测试逐一比较四份快照中的 ZIP 成员：中间的外部保存、管理器保存、尚未保存的本地编辑和最终的外部保存。

两个示例均使首次重新加载的视图投影失败。当前项目修订号、订阅视图和条件保存令牌保持原样。外部包仍留在 SQLite。下一次保存使用重新加载重试成功时采用的存储修订号。

JavaScript 和 Python 测试会逐一核对已保存的包、本地未保存的版本和另一连接所保存的包中的每个 ZIP 成员。

若无法生成视图，项目修订和存储修订会保留到重新加载成功为止。

<a id="recover-a-save-response-after-reload"></a>
### 重新加载后恢复保存响应

在 JavaScript 与 Python 示例中，SQLite 提交重新加载后的首次保存，该保存的直接响应被丢弃。管理器查询回执前，另一连接保存了不同的曲名。管理器按自己的操作 ID、预期存储修订号和精确写入字节查询回执。回执确认该操作的修订号。当前存储修订号与较新的曲名仍保留在 SQLite 中；显式重新加载后，订阅方才看到新曲名。

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Save as SQLite write connection
    participant Other as Other SQLite connection
    Manager->>Save: Save the OSTFP against the revision read at reload
    Note over Save: Commit the package and receipt together
    Save--xManager: Save response lost
    Other->>Save: Save a different title at a newer revision
    Manager->>Other: Look up operation ID, prior revision and written bytes
    Other-->>Manager: Return the original operation's revision
    Manager->>Save: Read the latest package for explicit reload
    Save-->>Manager: Return the newer package and revision
```

参考实现也测试请求根本未到达 SQLite 的情况。另一写入者使用不同的操作 ID 提交相同 ZIP。查询原操作没有回执，用旧存储修订号重试则返回冲突。会话保留待处理的本地编辑，两次尝试均不发送同步通知。撤销将原字节恢复为新的项目修订。现有重新加载条件仍要求会话以自己的已保存修订为基线。

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Other as Other writer
    Manager-xStore: Save operation A never arrives
    Other->>Store: Save identical OSTFP as operation B
    Manager->>Store: Read the receipt for operation A
    Store-->>Manager: No receipt for A
    Manager->>Store: Replay operation A with the old storage revision
    Store-->>Manager: Conflict
    Note over Manager: Keep the working version pending
```

<a id="recover-after-the-ostfp-manager-stops"></a>
### OSTFP 管理进程停止后的恢复

在独立进程示例中，管理器先将操作 ID、预期存储修订号、SHA-256 和字节长度写入 SQLite，然后在条件保存前退出，或者在 SQLite 提交后、会话收到结果前退出。新的管理器分别读取原操作的回执和当前包。即使原回执存在，后续写入者也可能修改当前 ZIP；如果另一写入者保存了完全相同的 ZIP，但原回执不存在，原操作仍未得到确认。两种情况下，重新打开的包都保留所绑定的 WAV。

```mermaid
sequenceDiagram
    participant First as First manager
    participant Store as SQLite
    participant New as Restarted manager
    First->>Store: Record operation ID, expected revision and ZIP identity
    opt Save reaches SQLite before the process exits
        First->>Store: Commit OSTFP and receipt together
    end
    New->>Store: Look up the original operation in the journal and receipts
    Store-->>New: Original save revision or unconfirmed
    New->>Store: Read the current OSTFP
    Note over New: Open the current title and check the bound WAV
```

指定 `--python` 后，JavaScript 和 Python 轮流作为被中断的写入者。对于全部八个案例，两种语言的独立读取进程均就原回执、当前存储修订号与曲名、当前 ZIP 和绑定 WAV 的标识取得一致结果。

[运行保存恢复示例](../../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

指定 `--python` 后，JavaScript 和 Python 分别作为写入方停止。两种语言的独立进程在另一管理器保存前后都会核对恢复结果。

<a id="retry-with-the-retained-ostfp"></a>
### 使用保留的 OSTFP 重试保存

如果管理器另行保留了拟写入的精确 ZIP，可将其摘要和字节长度与事前日志比对，再显式重试原操作。重试使用原来的操作 ID 和预期存储修订号。如果候选包缺失或标识与记录不符，管理器会在请求写入之前停止。独立的 JavaScript 和 Python 进程对五种结果取得一致，并验证当前 ZIP 和绑定的 WAV。

```mermaid
sequenceDiagram
    participant Manager as Restarted manager
    participant Store as SQLite
    Note over Manager: Verify the retained ZIP against the journal
    alt Proposal missing or identity differs
        Note over Manager: Stop before requesting a write
    else Proposal matches
        Manager->>Store: Replay the original operation and expected storage revision
        alt Prior Save has a receipt
            Store-->>Manager: Original receipt, keep the current ZIP
        else Prior revision is still current
            Store-->>Manager: New receipt, commit the retained ZIP once
        else A different Save advanced the revision
            Store-->>Manager: Conflict, keep the newer ZIP
        end
    end
```

参考测试还保留两个待处理操作：它们具有不同的 ID 和各自的日志记录，但基础修订号相同，ZIP 字节也完全一致。测试两种重试顺序。先成功提交的操作获得回执，另一操作返回冲突。再次重试已成功的操作会返回同一回执，存储修订号保持不变。

两项待定操作保留同一 ZIP 时，只有先提交的操作获得回执，另一项会报告冲突。

即使其他操作写入相同的 OSTFP 字节，原保存操作也仍未确认。撤销会发布新的项目修订，仍受当前重新加载条件约束。

<a id="discard-local-edits-and-reload-the-stored-ostfp"></a>
### 丢弃本地编辑并重新加载已保存的 OSTFP

管理器先核对当前工作项目修订号，并明确确认丢弃本地编辑历史。它将该修订号和从绑定存储中读取并验证的 OSTFP 传入 `discardAndReloadSaved` 或 `discard_and_reload_saved`。替换成功后，向现有订阅发布视图、清除原来的撤销和重做历史，并采用同一次读取取得的存储令牌。项目修订号过期或视图生成失败时，会话保持原样。下次保存使用所采用的令牌。

```mermaid
sequenceDiagram
    participant Admin as Session manager
    participant Store as SQLite
    participant Session as OSTF SDK session
    participant Clients as Subscribed tools
    Admin->>Store: Read and verify the externally saved OSTFP
    Admin->>Admin: Confirm discarding the reviewed local revision
    Admin->>Session: Discard and reload with that project revision and the stored bytes
    Session-->>Clients: New saved revision after successful replacement
    Admin->>Store: Save a later edit against the token from the accepted read
```

`--ostfp` 示例在两个 SDK 中验证以过期修订确认、视图生成失败、工作字节与已保存包相同时的替换、清除历史以及下一次条件保存。

Windows 原生探针使用确认重新加载前后取得的曲名和所选音符快照。两个测试 Tool 都拒绝带旧修订号的响应，并通过各自原有范围的读取源请求新修订。曲名改变，所选音符的字节保持相同。重复读取使用缓存视图。

在重新加载对应的修订中，参考主机将同一 Tool 实例的音符授权替换为段落授权。主机丢弃旧绑定排队的通知，旧读取源拒绝新的获取请求。SDK 客户端拒绝来自已撤销订阅的排队快照。段落授权允许读取，不能修改曲名。

下一次曲名编辑会向保持不变的曲名订阅和替换后的段落订阅发布同一个修订。两个 Tool 各获取一次。随后的条件保存不推进项目修订号，也不发送新的同步通知。重新打开已保存的 OSTFP 会得到与编辑后相同的曲名和段落视图。

随后解除段落 Tool 的连接，并在新会话中重新打开已保存的 OSTFP 后再接入。新订阅从修订 1 开始。主机丢弃旧绑定中排队的修订 9 通知，旧读取源拒绝获取，而曲名 Tool 保持自己的连接。

```mermaid
sequenceDiagram
    participant Host as Windows reference host
    participant Title as Title Tool
    participant Notes as Note Tool
    Host-->>Title: Confirmed reload revision
    Host-->>Notes: Confirmed reload revision
    Note over Title,Notes: Earlier revision replies are rejected
    Title->>Host: Read the title at the new revision
    Notes->>Host: Read the selected notes at the new revision
    Host-->>Title: Restored title
    Host-->>Notes: Same notes, new revision
    Host-->>Notes: Replace the note grant with a section grant
    Note over Host,Notes: Drop the notice queued on the revoked attachment
    Host-->>Title: Send one new revision for the next edit
    Host-->>Notes: Send the next revision to the section grant
    Note over Host,Notes: Save persists that revision without a new notice
    Host-->>Notes: Reopen the saved OSTFP and attach a new subscription at revision 1
    Note over Host,Notes: Discard the old session's queued revision-9 notice
```

独立的 Node.js IPC 示例使用各自订阅的编辑器和效果器。确认重新加载时两者都更新，并丢弃旧项目修订中排队的视图。新的管理进程重新打开后续编辑所保存的包并发出新订阅。

```mermaid
sequenceDiagram
    participant Editor as Editor process
    participant Manager as Session manager
    participant Effect as Effect process
    participant Reopened as New manager process
    participant Python as Python manager process
    participant Competing as Competing JavaScript manager
    Editor->>Manager: Submit a title edit
    Note over Manager: Save conflicts, then manager confirms discard and reload
    Manager-->>Editor: New revision on the existing title subscription
    Manager-->>Effect: New revision on the existing timing subscription
    Note over Editor,Effect: Drop queued views from the previous revision
    Manager->>Reopened: Next edit saved, then new manager opens the same archive
    Note over Reopened: Issue fresh subscriptions at session revision 1
    opt Optional Python manager
        Reopened-->>Python: Same saved SQLite checkpoint
        Note over Python: Check the ZIP, WAV and original Save receipt
        Competing-->>Python: Save a newer revision to the shared SQLite file
        Note over Python: Stale Save fails, manager confirms discard and reload
        Note over Python: Save a new title against the reloaded revision
        Python-->>Reopened: A fresh JavaScript manager opens the Python save
        Note over Reopened: Check the new ZIP, unchanged WAV and receipts
    end
```

[运行独立参与方示例](../../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

本地进程间通信示例中，独立的编辑器和效果器进程在重新加载后保留各自的订阅，并拒绝旧响应。下一次保存后，新管理器会打开字节完全一致的包。

Windows VST3 参考测试在重新加载后，将一个工具的权限从选中音符改为曲式段落。旧连接中排队的通知会被丢弃，读取曲名的工具保留原订阅，保存不会触发额外读取。

重新打开已保存的 OSTFP 后，新订阅从修订 1 开始。宿主丢弃旧会话中排队的通知，读取曲名的工具保留自己的连接。

<a id="route-native-notices-by-attachment"></a>
### 按绑定路由原生通知

C++ 参考主机为每个 Tool 保留一个路由器。通知入队时，将当前连接令牌附到修订号上。发送时令牌仍匹配才调用 Tool。其他 Tool 的令牌、已退役的令牌以及断开期间的通知都会被丢弃。接入变更被拒时，现有令牌保持不变。主机管理源授权，在控制路径上串行处理，并在释放 Tool 前解除连接。

```mermaid
sequenceDiagram
    participant Queue as Host control queue
    participant A as Tool A router
    participant B as Tool B router
    Queue->>A: Deliver a notice stamped before A changed grants
    A-->>Queue: Drop the old stamp
    Queue->>A: Deliver a notice stamped for B
    A-->>Queue: Drop the other Tool's stamp
    Queue->>B: Deliver B's notice on its unchanged grant
    B-->>Queue: Forward to Tool B
```

带音频的 OSTFP 测试还将第三个 VST3 Tool 接入独立的 OSTFP 会话。两个会话都达到修订 3，主机混发有效、延迟、重复及其他会话的通知。即使范围内的字节未变，每个活动 Tool 也仅获取一次自己的修订 3。获取后迟到的修订 2 不触发新读取。原连接中的曲名 Tool 也保留当前视图。

```mermaid
sequenceDiagram
    participant Queue as Mixed control queue
    participant A as Reopened OSTFP Tool
    participant B as Unrelated OSTFP Tool
    Queue-->>A: Revision 3, then delayed revision 2
    Queue-->>B: Revision 3, then duplicate revision 3
    Note over Queue,B: Drop foreign and retired stamps
    A->>Queue: Capture own revision 3 once
    B->>Queue: Capture own revision 3 once
```

测试还在分段 Tool 请求修订 3 时，将它的读取源保持在修订 2。过早读取不返回视图，其他项目继续刷新。迟到的修订 2 通知不会降低正在等待的最低修订 3。源达到修订 3 后，下次读取可成功，无须再发修订 3 的通知。

下一次读取等待同一源的修订 4。在等待期间，主机解除 Tool 连接，并打开从修订 1 开始的新曲名订阅。原生主机丢弃旧通知；已撤销的源即使达到修订 4，也拒绝新的获取。JavaScript 参考客户端在等待新订阅中的编辑时，拒绝旧订阅迟到的快照。

探针也读取 JavaScript 管理器在替换后首次提交的编辑。即使旧会话又迟到一条修订 4 通知，新连接的修订 2 也只获取一次。其他两个 Tool 不再读取。

```mermaid
sequenceDiagram
    participant Tool
    participant Host as Reference host
    Tool->>Host: Request section view at revision 4
    Host-->>Tool: Current source is behind
    Host-->>Tool: Detach and open a new title subscription
    Note over Host,Tool: Drop retired notices and replies
    Tool->>Host: Read new title at revision 1
    Host-->>Tool: First edit on the new subscription at revision 2
    Tool->>Host: Read revision 2 once
```

[C++ 参考主机辅助代码](../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp)

<a id="apply-an-edit-proposal-after-reconnecting"></a>
### 重新连接后应用编辑提案

Windows 实际 VST3 测试模块在已退役、只读和可写连接上返回相同的音阶提案。所有请求使用项目修订 1 和相同的和声上下文。主机将每个回复与发起请求时使用的订阅绑定，拒绝已退役和只读订阅的提案，不写入也不发布修订。增加编辑授权会发放新授权，因此仍拒绝待处理的只读提案。主机只应用在可写订阅下取得的提案。

批准可写提案前，参考主机更改曲名并保存修订 2。即使和声视图与订阅 ID 仍相同，修订 1 的提案也已过期。拒绝不会改变已保存检查点或通知状态。使用当前 Score 请求新的 VST3 提案会返回相同的载荷字节，主机此时可基于修订 2 应用它。

参考测试以当前修订再次提交已接受的提案 ID。撤销前后均会被拒绝。每次撤销都会发布新的项目修订。第一次保存撤销结果时，恢复仅改曲名的检查点；第二次精确恢复原 OSTFP。提供 Python 可执行文件时，两种主机在独立的 SQLite 文件中处理相同的原生回复，并逐一比较已保存的 ZIP 成员。

修订 5 恢复的原 ZIP 与修订 1 字节相同。由于批准使用当前项目修订，待处理的修订 1 提案仍不能应用。重做发布修订 6 和 7，并按顺序恢复曲名与和声视图。每次重做保存的字节都与它所对应的旧检查点一致。

```mermaid
sequenceDiagram
    participant Tool as Windows VST3 Tool
    participant Host as Reference host
    participant Store as SQLite
    Host->>Tool: Request scale proposal under old subscription at revision 1
    Tool-->>Host: Return proposal bound to old subscription
    Host->>Tool: Reconnect with a read-only subscription
    Tool-->>Host: Return identical proposal bytes
    Note over Host: Reject proposals under the retired and read-only subscriptions
    Host->>Tool: Replace the grant and request a proposal under the writable subscription
    Tool-->>Host: Return proposal bound to the writable subscription
    Host->>Store: Change the title and save revision 2
    Note over Host: Reject the pending proposal from revision 1
    Host->>Tool: Request a new proposal from the revision 2 score
    Tool-->>Host: Return identical payload bytes for the fresh request
    Host->>Store: Apply and save the new scale with the edited title
    Note over Host: Reject repeated proposal application
    Host->>Store: Undo and save the exact title-only ZIP
    Host->>Store: Undo again and save the exact original ZIP
    Note over Host: Reject the never-applied revision 1 proposal at revision 5
    Host->>Store: Redo and save the exact title-only ZIP at revision 6
    Host->>Store: Redo and save the exact title and scale ZIP at revision 7
```

<a id="handle-a-competing-save-after-redo"></a>
### 处理重做后的保存冲突

在修订 8 撤销并保存后，重做会在工作修订 9 恢复音阶。另一个进程以条件写入方式将不同的标题保存到 SQLite 的同一个键。原主机保存和重试都会报告存储冲突。主机将工作归档和两个订阅视图保留在修订 9。原主机最后保存的工作修订仍为 8，失败操作不会发出通知。存储中较新的归档保持完好，JavaScript 与 Python 运行中的 ZIP 成员一致。

主机拒绝直接重新加载含未保存变更的项目，也拒绝针对修订 8 的丢弃授权。明确授权丢弃修订 9 后，主机将已保存归档采用为项目修订 10，保留订阅，并清除旧的撤销和重做历史。主机依据新采用的存储令牌保存一条新的 VST3 提案，核对外部标题与 WAV 均保留。撤销后保存可逐字节恢复外部 ZIP。

```mermaid
sequenceDiagram
    participant H as Original host
    participant S as SQLite
    participant W as Independent writer
    participant T as Both subscribed Tools
    H->>T: Redo publishes working revision 9
    W->>S: Conditionally save a different title
    H->>S: Save or retry with the old storage token
    S-->>H: Storage conflict
    Note over H,T: Keep working revision 9 and both current views
    H->>S: Read after explicit approval to discard revision 9
    S-->>H: Return the winning OSTFP and its storage token
    H->>T: Publish revision 10 on the existing subscriptions
    H->>T: Publish the fresh edit at revision 11
    H->>S: Save a fresh edit with the adopted storage token
```

在 Windows 参考复现中，独立的 VST3 实例跟踪 JavaScript 和 Python 主机分别记录的视图。44 个阶段的修订号、通知与解析后的 JSON 值均一致。每个实例在绑定时读取一次，在重做、确认的重新加载、编辑和撤销各自提交时再读取一次。操作失败与保存不会触发额外读取。

测试还将修订 10 的重新加载通知排队，直到修订 11 的音阶编辑就绪。每个 Tool 先收到修订 11，并且只读取一次自己的修订 11 视图。旧通知以及最新通知的重发都不会改动该视图。

另一次测试中，和声数据源仍处于修订 10，而标题数据源已经提供修订 11。标题 Tool 立即刷新。和声 Tool 即使再次收到修订 10 的通知也继续等待修订 11。数据源追上后，待处理的读取无需新通知即可取得修订 11。

测试还在读取挂起期间撤销和声绑定。被撤销的数据源即使追上所需修订，也会拒绝读取。两个 SDK 主机在同一项目修订 11 新建段落订阅，为新绑定记录视图。主机拒绝旧订阅的读取，客户端忽略其待处理的通知与响应。原生路由会丢弃旧绑定中排队的修订 10 和 11 通知。撤销仍会将新段落视图和已有标题视图更新到修订 12。

恢复音阶编辑之前，参考测试在修订 10 检查编辑授权。一条 VST3 音阶提案还在等待时，可编辑的和声订阅被只读段落订阅替换。两个主机都拒绝旧订阅提交的提案，也拒绝通过只读订阅提交的编辑。编辑处理器未运行，文件保持原样，也不发布通知。主机在有编辑授权的订阅下重新请求提案后再应用音阶。

撤销在修订 12 恢复外部归档后，参考主机尝试将可编辑和声订阅改到未知范围。两个 SDK 均拒绝请求，保留原订阅及处理器。等待中的提案可按原授权应用一次，保存会保留外部标题与 WAV，撤销会逐字节恢复此前保存的归档。

Windows 测试在切换被拒绝时保留现有绑定。修订 13 的编辑与修订 14 的撤销各触发一次授权视图读取。被拒绝的切换和两次保存均不增加读取次数。

另一种复现中，修订 14 的撤销通知先于排队的修订 13 编辑通知送达。每个连接中的 Tool 都读取一次修订 14，即便其视图与修订 12 逐字节相同。重复的撤销通知和延迟的编辑通知均不会触发更多读取。

Windows 测试先发送延迟的修订 13 视图，再发送另一条标为修订 13、但内容已恢复的响应。Tool 拒绝两条响应，继续将修订 14 作为下限，直至收到正确标记的修订 14 视图。

在 JavaScript 与 Python 客户端测试中，标题、和声和段落客户端还会拒绝来自其他订阅的修订 14 响应。读取未完成时，当前快照不可用。只有当前订阅的修订 14 响应才能完成读取。

<a id="retry-when-an-authorized-view-cannot-be-generated"></a>
#### 无法生成授权视图时重试

主机在编辑与撤销期间保留第二条来自修订 12 的音阶提案，且不应用它。到修订 14 时，已保存的 OSTFP 与修订 12 逐字节相同，原订阅仍有效。两个主机都因修订过期而在应用前拒绝这条待处理提案。在修订 14 重新向 VST3 请求时，得到相同的提案字节。主机可在修订 15 保存新请求的编辑，再通过撤销精确恢复外部 ZIP。

第一次应用新提案时，参考视图生成器省略段落视图。主机保留修订 14、所有现有视图、工作归档和已保存归档的字节。提案仍未提交。所有范围的视图都能生成后，针对修订 14 重试同一提案 ID，只提交一次。再次重发会被拒绝。

```mermaid
sequenceDiagram
    participant H as Host
    participant V as Authorized view generator
    participant T as Both attached Tools
    H->>V: Prepare the edit against revision 14
    V-->>H: Sections view is missing
    Note over H,T: Keep revision 14, existing views and saved OSTFP
    H->>V: Retry the same proposal ID against revision 14
    V-->>H: All authorized views are ready
    H->>T: Publish revision 15 once
    H->>V: Prepare Undo of revision 15
    V-->>H: All Undo views are ready
    H->>T: Publish the restored views at revision 16
```

视图生成失败期间，两个 Windows VST3 实例都保留修订 14 的视图。重试成功后在修订 15 各读取一次，撤销后在修订 16 各再读取一次。

参考示例在编辑处理器返回前检查候选结果。JavaScript 的异步处理器和 Python 的同步重入检查均确认，此时读取仍返回已提交的修订 14。第一个编辑进行时，无法运行第二个编辑、保存、更换授权或撤销。处理器返回且所有视图可用后，主机发布修订 15，并可保存该修订。

撤销和重做必须在移动历史条目之前发布所有获授权的视图。参考示例在每个操作的第一次尝试时省略段落视图。两个主机均保留工作修订和已保存的 OSTFP，且不发送通知。重试成功后，在修订 16 和 17 恢复和保存对应的 ZIP。再执行一次撤销可确认逆向历史条目仍可用。

复现中，每个活跃的 VST3 Tool 在撤销或重做失败后保留上次读取的视图。在修订 16、17 和 18 每次成功恢复后各读取一次。保存恢复后的归档不会触发额外读取。

主机还验证撤销后的新编辑。在修订 18，主机无法生成所有视图，VST3 力度提案失败。原来的音阶仍可在修订 19 重做，撤销后在修订 20 回到同一个检查点。新的力度提案随后在修订 21 将所选音符的力度从 100 降至 90。此后不能再重做旧音阶。撤销力度编辑会在修订 22 精确恢复检查点。

此分支的九个阶段由标题 Tool 和选中音符 Tool 复现。音符视图在修订 21 前一直显示力度 100，修订 21 变为 90。音阶重做被拒绝以及保存时仍显示 90，在修订 22 回到 100。每个已提交的修订都读取一次，包括音符力度恰好不变的音阶重做与撤销。

在保存主机撤销前，独立参考主机直接从 SQLite 打开已保存的力度编辑。重新打开的主机在项目修订 1 开始自己的标题和音符订阅。它核对已保存的音符与解析出的 WAV，拒绝前一项目的订阅 ID，并保持 SQLite 修订号不变。

交叉验证时，独立 Python 读取器打开 JavaScript 保存的结果，独立 JavaScript 读取器打开 Python 保存的结果。两者均验证已保存归档及解析出的 WAV 的标识，并收到相同的授权范围内的标题与音符值。

Windows 测试把标题和音符 Tool 连接到独立记录的修订 1 视图。旧连接排队的修订 21 通知在首次读取前后各投递一次，路由都将其丢弃。两个 Tool 各读取一次新视图，旧数据源不会收到新的读取请求。

重新打开的主机还会修改工作项目的标题并报告修订 2。两个原生 Tool 都通过新连接刷新一次。标题改变，音符力度仍为 90，绑定的 WAV 仍完全一致。主机保留 SQLite 中已保存的检查点。

<a id="verify-which-save-committed-after-reopening"></a>
#### 重新打开后核验哪次保存已提交

条件保存测试先恢复已保存的力度编辑，再由重新打开的主机以读到的 SQLite 修订号为条件保存其本地标题。原主机的撤销创建本地修订 24。存储修订已推进，因此原主机的保存被拒绝。该撤销仍保留在内存中，保存失败不产生额外通知。独立读取器确认已保存 OSTFP 包含新标题、原来的力度 90 和完全相同的 WAV。

原主机可以明确丢弃已确认的修订 24 撤销结果。它加载胜出的 OSTFP，并采用此次读取返回的存储修订。修订 25 送达已有标题和音符订阅，之前的撤销与重做条目被清除。修订 26 的新标题编辑以新采用的存储修订为条件保存。两个 SDK 均保留选中的音符与 WAV。

原生测试保留原绑定，不重新连接。竞争保存、过期保存和被拒绝的重新加载均不触发读取。确认重新加载至修订 25 以及修订 26 的后续标题编辑，各刷新两个视图一次。在确认重新加载恢复力度 90 之前，音符视图反映本地撤销结果。

重新打开的主机在同一 SQLite 事务中记录条件保存的操作回执。即使原主机后来保存另一个标题，独立进程仍可凭旧操作 ID、当时预期的存储修订和该 OSTFP 的精确标识查询回执。它分别报告先前提交的存储修订和当前归档。用当前字节查询旧操作时，标识核对失败，存储保持原样。

主机先准备拟保存 OSTFP 的精确标识，暂不保存。写入进程核对标识，保存归档和回执，然后不发送响应便退出。原主机凭保留的标识、操作 ID 和预期存储修订查询回执，无需重发归档即可确认提交，再采用已保存的检查点。

写入前中断的测试同样停在没有响应的阶段，但 SQLite 尚未收到条件写入。原主机查询不到回执，存储修订和字节仍与上一个检查点一致。示例明确使用同一操作 ID、拟保存内容标识和预期修订重试。

另一个参考案例从相同 OSTFP 开始。第一个写入进程在写入前退出，另一进程使用自己的操作 ID 保存完全相同的拟写入字节。只有第二个操作有回执。用过期存储修订重试第一个操作会返回冲突，并保留胜出的修订和 ZIP。

```mermaid
sequenceDiagram
    participant Host as Host awaiting Save A
    participant Store as SQLite
    participant Writer as Independent writer B
    Note over Host: Save A stops before writing
    Writer->>Store: Save byte-identical OSTFP using operation B
    Store-->>Writer: Commit the OSTFP and receipt B
    Host->>Store: Look up operation A
    Store-->>Host: No receipt for A
    Host->>Store: Retry A against the old storage revision
    Store-->>Host: Conflict
    Note over Store: Preserve the revision, OSTFP and receipt from B
```

SQLite 参考测试在独立写入进程尝试提交修改后的 OSTFP 和回执时，保持已有读取事务打开。读取器仍看到先前保存的字节，看不到等待中的操作回执。如果读取事务在写入超时前结束，新读取得到新 OSTFP 以及同一存储修订的回执。如果写入超时并回滚，新读取只能看到原 OSTFP，没有新回执。测试使用 Windows 上的 SQLite 回滚日志，由两个 SDK 分别执行写入。

参考测试还启动两个已准备好的进程，它们使用相同操作 ID、预期存储修订和完全相同的 OSTFP。先提交的进程将修订推进一次，另一进程从回执取得该已提交修订。提交后以同一 ID 发送另一份有效 OSTFP 会返回 `SDK.IDEMPOTENCY_CONFLICT`，保存的归档与回执保持不变。

```mermaid
sequenceDiagram
    participant A as Prepared writer A
    participant Store as SQLite
    participant B as Prepared writer B
    Note over A,B: Both submit operation X with the same OSTFP and expected revision N
    A->>Store: Commit operation X
    Store-->>A: Saved at N+1 and receipt recorded
    B->>Store: Submit the same operation X
    Store-->>B: Return saved revision N+1 from receipt X
    B->>Store: Submit a different OSTFP under X
    Store-->>B: SDK.IDEMPOTENCY_CONFLICT
    Note over Store: Preserve revision N+1, the saved OSTFP and receipt X
```

另一项测试同时启动两个已准备好的写入进程，它们持有不同的有效 OSTFP，并共享同一个未使用的操作 ID。第一个成功事务把 ID 绑定到自身提交的字节。另一进程收到 `SDK.IDEMPOTENCY_CONFLICT`。已保存 ZIP 与胜出请求逐字节一致，使用另一请求的字节查询回执也返回同样的冲突。

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite
    participant Writer as Independent writer
    Reader->>Store: Hold a read transaction at revision N
    Writer->>Store: Write edited OSTFP and receipt, then wait to commit
    Reader->>Store: Read again in the same transaction
    Store-->>Reader: Existing read sees revision N and no new receipt
    alt Reader finishes before the write timeout
        Reader->>Store: End the read transaction
        Store-->>Writer: Commit both at revision N+1
        Reader->>Store: Read the latest checkpoint and receipt
        Store-->>Reader: Fresh read sees the edited OSTFP and its receipt
    else Writer times out while the reader still holds its transaction
        Store-->>Writer: Commit fails and the writer rolls back
        Reader->>Store: End the read transaction and read again
        Store-->>Reader: Fresh read sees revision N and no new receipt
    end
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Store as SQLite
    participant Writer as Separate writer process
    participant Tools as Title and harmony Tools
    Host->>Store: Save the title-only checkpoint at project revision 8
    Note over Host: Redo the scale at working revision 9
    Writer->>Store: Save a different title against the same checkpoint
    Host->>Store: Try Save with the previous storage revision
    Store-->>Host: Conflict
    Note over Tools: Keep the two revision 9 views without capturing again
    Note over Host: Keep local title and scale views at revision 9
    Note over Store: Keep the external title and its WAV
    Host->>Store: With confirmation for revision 9, read the winning ZIP and adopt its storage token
    Note over Host: Publish revision 10 and request a fresh scale proposal
    Host-->>Tools: Notify revision 10
    Tools->>Host: Capture each current scoped view once
    Host->>Store: Apply the new proposal and save with the adopted token
    Host->>Store: Undo and save the exact external ZIP again
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tools as Title and harmony Tools
    Note over Host: Queue the reload notice for revision 10
    Host-->>Tools: Deliver scale edit notice for revision 11
    Host-->>Tools: Deliver delayed revision 10 and duplicate revision 11
    Tools->>Host: Request revision 11 for each scope
    alt Both sources are ready
        Host-->>Tools: Return both revision 11 views
    else Harmony is still at revision 10
        Host-->>Tools: Return title at revision 11 and keep harmony pending
        Host-->>Tools: Deliver another older notice
        Note over Host: Harmony source catches up
        Tools->>Host: Retry pending harmony read at revision 11
        Host-->>Tools: Return harmony at revision 11
    end
    Host-->>Tools: Deliver revision 10 again
    Note over Tools: Keep revision 11 without further reads
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Harmony as Tool waiting for harmony
    participant Title as Existing title Tool
    Host-->>Harmony: Notify revision 11 while harmony is at 10
    Host-->>Title: Return title at revision 11
    Host->>Harmony: Revoke the harmony read grant and disconnect
    Note over Host,Harmony: Refuse old reads and drop queued harmony notices
    Host->>Harmony: Attach a new sections grant at revision 11
    Harmony->>Host: Read the sections from the new grant
    Host-->>Harmony: Notify Undo at revision 12 under the new grant
    Host-->>Title: Notify Undo at revision 12 under the existing grant
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tool as VST3 Tool
    Host->>Tool: Request scale proposal under editable harmony grant
    Tool-->>Host: Pending scale proposal for revision 10
    Note over Host: Replace harmony grant with read-only sections at revision 10
    Tool->>Host: Submit captured proposal
    Host-->>Tool: Reject expired grant before edit handler
    Tool->>Host: Submit edit through the sections grant
    Host-->>Tool: Reject operation without edit permission
    Host->>Tool: Request a fresh proposal under an authorized grant
```

```mermaid
sequenceDiagram
    participant Tool as VST3 Tool
    participant Host as OSTF host
    participant Store as SQLite
    Tool-->>Host: Pending proposal under harmony at revision 12
    Note over Host: Reject unknown scope and keep harmony grant
    Note over Tool: Keep the existing view at revision 12
    Tool->>Host: Submit the proposal under the existing grant
    Host->>Store: Apply and save revision 13
    opt Edit notice arrives before Undo
        Host-->>Tool: Notify edit and refresh once
    end
    Host->>Store: Undo and save the exact external ZIP at revision 14
    Host-->>Tool: Notify Undo at revision 14
    opt Edit notice was delayed
        Host-->>Tool: Deliver queued revision 13 notice
        Host-->>Tool: Return late revision 13 replies
        Tool->>Host: Reject the replies and retry at revision 14
    end
    Host-->>Tool: Return the authorized revision 14 view
    Tool->>Host: Submit an unapplied proposal from revision 12
    Host-->>Tool: Reject the stale proposal
    Host->>Tool: Request a fresh proposal at revision 14
    Tool-->>Host: Return the same scale payload
    Note over Host: Incomplete sections view prevents applying the first attempt
    Note over Tool: Keep the revision 14 view
    Tool->>Host: Retry the same proposal at revision 14
    Note over Host: Candidate ready while published views stay at revision 14
    Tool->>Host: Read during the in-flight edit
    Host-->>Tool: Return the committed revision 14 view
    Note over Host: Refuse a second edit, Save, grant replacement and Undo
    Host->>Store: Save the fresh edit at revision 15
    Host-->>Tool: Publish edit revision 15 once
    Host->>Store: Undo and save revision 16
    Host-->>Tool: Publish Undo revision 16 once
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Views as Scope projector
    participant Store as SQLite
    participant Tools as VST3 Tools
    Host->>Views: Attempt Undo at revision 15
    Views-->>Host: Sections view is missing
    Note over Host: Keep revision 15 and the Undo entry
    Host->>Views: Retry Undo with every view available
    Host-->>Tools: Notify revision 16 and refresh each view once
    Host->>Store: Save the original ZIP at revision 16
    Host->>Views: Attempt Redo with a missing sections view
    Note over Host: Keep revision 16 and the Redo entry
    Host->>Views: Retry Redo with every view available
    Host-->>Tools: Notify revision 17 and refresh each view once
    Host->>Store: Save the edited ZIP at revision 17
    Host-->>Tools: Notify the next Undo at revision 18
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Tool as VST3 Tool
    participant History as Edit history
    Tool->>Host: Propose velocity edit after scale Undo
    Host-->>Tool: Reject edit because a view is missing
    Host->>History: Redo the scale, then Undo to the same checkpoint
    Tool->>Host: Propose the velocity edit again
    Host->>History: Commit new edit and clear previous Redo
    Host-->>Tool: Publish velocity 90
    Host->>History: Undo the velocity edit
    Host-->>Tool: Publish restored velocity 100
```

```mermaid
sequenceDiagram
    participant Editor as Saving host
    participant Store as SQLite
    participant Reader as Independent host
    Editor->>Store: Save OSTFP with note velocity 90
    Reader->>Store: Read the saved checkpoint
    Store-->>Reader: Return OSTFP and storage revision
    Note over Reader: Verify note and WAV, issue title and note grants at revision 1
    Editor-->>Reader: Deliver a notice from the original subscription
    Note over Reader: Reject the old subscription
    Note over Reader: The VST3 replay drops the old attachment notice and captures each new view once
    Note over Reader: Edit the title locally and publish revision 2 on the new grants
    Note over Store: The saved OSTFP remains unchanged
```

```mermaid
sequenceDiagram
    participant Original as Original host
    participant Store as SQLite
    participant Reopened as Reopened host
    participant Reader as Independent reader
    Note over Original,Reopened: Prepare and retain the exact proposed identity
    opt Writer exits before SQLite receives the write
        Original->>Store: Look up the retained operation
        Store-->>Original: No receipt, previous checkpoint intact
        Original->>Reopened: Explicitly retry the same operation
    end
    Reopened->>Store: Save title against the observed velocity checkpoint
    Note over Reopened: Exit without returning the Save response
    Original->>Store: Confirm the commit by read-only receipt lookup
    Note over Original: Undo locally at project revision 24
    Original->>Store: Attempt Save against the older storage revision
    Store-->>Original: Reject the stale Save
    Reader->>Store: Open the new saved checkpoint
    Store-->>Reader: Return new title, velocity 90 and the same WAV
    Original->>Store: With explicit discard approval, read the winning package and token
    Note over Original: Publish project revision 25 to the existing subscriptions
    Original->>Store: Save a later title at project revision 26
    Reader->>Store: Look up the reopened host's earlier Save receipt
    Store-->>Reader: Return the earlier storage revision
    Note over Reader: Read the latest OSTFP separately
```

<a id="read-wal-saves-and-follow-undo-and-redo"></a>
#### 读取 WAL 保存并跟踪撤销与重做

在 WAL 参考案例中，SQLite 的既有读取事务仍然打开时，独立写入进程提交保存。该事务仍看到先前的 OSTFP，看不到新回执。新的 SDK 连接打开已提交的 OSTFP，并核验同一存储修订的回执。原读取事务结束后，下一次读取也能看到已提交状态。

参考测试在插入回执时注入故障。事务失败后，既有读取器与新的 SDK 连接都只看到原 OSTFP，看不到新回执。排除故障后，测试以同一预期修订重试同一操作。重试将修订推进一次，并记录对应回执。

写入进程随后保存第二个标题，无需等待原读取事务结束。新的 SDK 连接可读取最新 OSTFP，并凭各自的操作 ID、预期修订和对应 ZIP 的精确标识核验两条回执。使用另一份归档的标识会导致查询失败。既有读取事务在结束前仍看到原 OSTFP，看不到这两条新回执。

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite in WAL mode
    participant Writer as Independent writer
    participant Fresh as Fresh SDK connection
    Reader->>Store: Open a read transaction at revision N
    opt Inject a receipt-write failure
        Writer->>Store: Write the edited OSTFP and attempt to insert the receipt
        Store-->>Writer: Receipt insertion fails
        Writer->>Store: Roll back the transaction
        Fresh->>Store: Read the checkpoint and look up the receipt
        Store-->>Fresh: Previous OSTFP at N, no new receipt
        Note over Store,Writer: Remove the fault and retry the same operation
    end
    Writer->>Store: Save the edited OSTFP and receipt together
    Store-->>Writer: Saved at revision N+1
    Fresh->>Store: Read the checkpoint and look up the receipt
    Store-->>Fresh: Edited OSTFP and receipt at N+1
    Writer->>Store: Save a second title under a new operation ID
    Store-->>Writer: Saved at revision N+2
    Fresh->>Store: Read the latest OSTFP and verify each receipt by identity
    Store-->>Fresh: Latest OSTFP at N+2 and matching receipts at N+1 and N+2
    Reader->>Store: Read again in the original transaction
    Store-->>Reader: Previous OSTFP at N, neither new receipt
    Reader->>Store: End the transaction and read again
    Store-->>Reader: Latest OSTFP at N+2 and both receipts
```

另一项 WAL 测试先保存一次标题编辑，再由同一个重新打开的主机执行撤销，逐字节恢复先前的 OSTFP 及授权范围内的视图。主机以最新存储修订为条件，用新操作 ID 保存撤销。先前保存与撤销保存的归档标识相同，但回执分别标识不同的操作和存储修订。以旧修订为条件写入会冲突，并保留恢复后的检查点。

重做逐字节恢复第二份 OSTFP，并在下一项目修订发布标题和音符视图。主机用第四个操作 ID 保存重做。第二次保存和重做保存的归档标识相同，但各自有独立的存储修订。参考测试核验全部四条回执，并拒绝以第二次修订为条件的新写入。

```mermaid
sequenceDiagram
    participant Host as Reopened host
    participant Store as SQLite in WAL mode
    Note over Store: OSTFP A saved at revision N with receipt A
    Host->>Store: Save revised title as OSTFP B
    Store-->>Host: Revision N+1 and receipt B
    Note over Host: Undo restores the exact OSTFP A and its scoped views
    Host->>Store: Save Undo against revision N+1 with a new operation ID
    Store-->>Host: Revision N+2 and Undo receipt for the same OSTFP A
    Host->>Store: Try a new write against revision N
    Store-->>Host: Conflict, keep revision N+2 and OSTFP A
    Note over Host: Redo restores the exact OSTFP B and its scoped views
    Host->>Store: Save Redo against revision N+2
    Store-->>Host: Revision N+3 and Redo receipt for the same OSTFP B
    Host->>Store: Try a new write against revision N+1
    Store-->>Host: Conflict, keep revision N+3 and OSTFP B
```

Windows 参考探针通过两个 VST3 测试实例复现每个 SDK 记录的七个 WAL 阶段。标题 Tool 依次显示编辑后的标题、撤销后的原标题，以及重做后的编辑标题。所选音符 Tool 在每个修订读取授权视图，即使音符内容未变。两个 Tool 在绑定、编辑、撤销和重做时各读取一次。保存三个状态中的任何一个都不会增加读取次数。

第二次复现将撤销通知排队，同时数据源推进到项目修订 3。两个 Tool 继续显示修订 2。重做通知先到，每个 Tool 只读取一次修订 4。延迟的撤销通知和重复的重做通知不会改变视图或读取次数。

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Tools as Title and note Tools
    Note over Tools: Display revision 2
    Note over Host: Queue the Undo notice for revision 3
    Host-->>Tools: Deliver the Redo notice for revision 4
    Tools->>Host: Read their authorized views at revision 4 once
    Host-->>Tools: Deliver the delayed Undo and a duplicate Redo
    Note over Tools: Keep revision 4 without another read
```

另一种复现让音符源停在撤销修订 3，而标题源已能提供重做修订 4。标题 Tool 立即读取。音符 Tool 请求修订 4，在数据源无法满足请求时保持输出不变，待数据源追上后只读取一次。主机不再发送额外通知。

探针还返回一条标记为修订 3 的视图，其中音符字节与预期的修订 4 相同。该响应不会改变输出，修订 4 的请求继续挂起。修订标记正确的响应才完成读取。标题 Tool 的读取次数保持不变。

```mermaid
sequenceDiagram
    participant Title as Title Tool
    participant Host as VST3 reference host
    participant Notes as Note Tool
    Host-->>Title: Notify Redo at revision 4
    Host-->>Notes: Notify Redo at revision 4
    Title->>Host: Read title at revision 4
    Host-->>Title: Title at revision 4
    Notes->>Host: Request notes at revision 4
    Host-->>Notes: Note source is still at revision 3
    Note over Host: Note source advances to revision 4
    Notes->>Host: Retry and verify the returned revision
    Host-->>Notes: Revision 3 reply with identical note bytes
    Note over Notes: Keep the request for revision 4 pending
    Notes->>Host: Retry the pending read
    Host-->>Notes: Notes at revision 4
```

<a id="narrow-a-subscription-and-keep-editing-after-reopening"></a>
#### 缩小订阅范围并在重新打开后继续编辑

在更换订阅的复现中，主机在修订 4 将待处理的完整音符绑定替换为仅音高视图。新视图只包含所选音符的音高。路由丢弃旧绑定中排队的通知，Tool 从替换数据源读取一次。旧数据源追上修订后也不会收到新请求。已有标题 Tool 保持在修订 4，读取次数不变。

已有标题授权仍可编辑。之后的标题编辑发布修订 5。两个活跃 Tool 各读取一次授权视图，缩小后的视图仍只有音高。保存记录新的 OSTFP 与回执，不触发额外读取。旧绑定继续隔离。

该编辑前，参考测试分别通过已撤销的音符订阅和仍有效的只读音高订阅发送同一提案。主机在分派编辑处理器前拒绝两者。修订、视图、已保存 OSTFP 的精确字节及之前的回执均保留。两次拒绝都不会触发原生 Tool 的额外读取。之后可通过获授权的标题订阅使用同一提案 ID 应用一次。

经过授权的保存后，两个 SDK 主机使用当前项目修订和同一标题授权重发已应用的提案。主机在调用处理器前返回 `SDK.IDEMPOTENCY_CONFLICT`。较新的回执和 OSTFP 保持原样，两个 Tool 都不会再次读取视图。

同一标题授权随后用新的提案 ID 应用不同标题，并保存修订 6。两个活跃 Tool 各读取一次授权视图。仅音高视图保持在其范围内，新保存记录自己的回执，旧回执仍可查询。

使用另一 SDK 的独立进程重新打开精确的 OSTFP，核验绑定的 WAV 和最近两条回执。新的标题及仅音高授权从项目修订 1 开始。旧读取 ID 和修订 6 通知属于旧绑定。即使参考主机在读取前后送达旧通知，每个原生 Tool 也只从新源读取一次。

重新打开的主机还收到一条使用当前项目修订、但使用上一会话授权的标题提案。主机在调用处理器前拒绝该请求。通过新的标题授权提交同一提案，可在项目修订 2 应用，并以重新打开时读取的存储修订为条件保存。标题和仅音高 Tool 遇到有效编辑时各刷新一次。拒绝与保存均不增加读取次数。

随后，重新打开的主机保有本地标题编辑时，另一写入进程保存了不同的 OSTFP。该主机的条件保存发生冲突，普通重新加载拒绝丢弃编辑。明确丢弃并重新加载后，主机采用胜出的 OSTFP 和存储修订，保留仅音高授权并清除旧撤销历史。原生 Tool 在本地编辑和重新加载时各读取一次，被拒绝的保存不会触发读取。

已有标题授权随后在项目修订 5 发布新编辑。主机以重新加载时采用的存储修订为条件保存。提交的 OSTFP 逐字节保留 WAV，仅音高视图内容不变。竞争保存和恢复后的保存分别拥有不同回执。被拒绝的保存没有回执，恢复后的保存也不会触发额外读取。

测试在恢复后的首次保存中注入回执插入故障。整个事务回滚，已采用的 OSTFP 和原回执保持完好。当前编辑保留在项目修订 5，失败尝试没有回执。移除故障后，以已采用的存储修订重试同一操作，只保存一次。两次尝试均不通知新的项目修订。

另一检查点的测试中，另一写入进程在回滚与重试之间提交保存。原操作仍无回执。重试使用原存储修订，因此发生冲突。实时编辑保留在项目修订 5，另一写入进程的 OSTFP 和回执保持完好，两个 Tool 都不会再次读取。

随后明确丢弃并重新加载，在项目修订 6 采用插入的保存，并清除已过时的撤销历史。新标题编辑在修订 7 发布，并以新采用的存储修订为条件保存。标题与仅音高视图在重新加载和编辑时各刷新一次。插入的保存与新保存的回执相互独立，被拒绝的重试仍无回执。

撤销修订 7 的编辑，会在项目修订 8 逐字节恢复插入保存的 OSTFP。保存该撤销会创建独立回执。原回执对于同一字节及其早先的存储修订仍然有效。以该早期修订为条件的写入会发生冲突。

重做在修订 9 逐字节恢复修订 7 编辑的 OSTFP，其中包括原 WAV。保存重做创建独立回执，并保留先前记录。尽管 OSTFP 字节相同，以较早编辑的保存修订为条件仍会冲突。两个活跃 Tool 在重做时各读取一次，保存时不再读取。

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Notes as Note Tool
    participant Title as Title Tool
    Note over Notes: Full-note read for revision 4 is pending
    Note over Title: Already displaying revision 4
    Host->>Notes: Replace the source with a pitch-only grant
    Host-->>Host: Discard queued notice from retired source
    Notes->>Host: Read the newly authorized view once
    Host-->>Notes: Only the selected pitch at revision 4
    Note over Title: Keep the existing view without another read
    Notes->>Host: Submit the title proposal under the retired grant and the pitch-only grant
    Host-->>Notes: Refuse both and keep revision 4
    Title->>Host: Submit the next authorized title edit
    Host-->>Title: Notify revision 5
    Host-->>Notes: Notify revision 5 for the pitch-only scope
    Note over Title,Notes: Each Tool reads once, and Save adds no read
    Title->>Host: Resend the applied proposal ID at revision 5
    Host-->>Title: SDK.IDEMPOTENCY_CONFLICT
    Title->>Host: Submit a different title with a fresh proposal ID
    Host-->>Title: Publish revision 6 and save under a new operation ID
    Host-->>Notes: Notify revision 6 for the pitch-only scope
    Note over Host: Reopen the saved OSTFP in an independent session
    Host->>Title: Attach a fresh title source at revision 1
    Host->>Notes: Attach a fresh pitch-only source at revision 1
    Host-->>Host: Discard revision-6 notices for the former attachments
    Title->>Host: Submit an edit at project revision 1 with the retired grant
    Host-->>Title: Refuse the retired grant
    Title->>Host: Submit the same edit through the fresh title grant
    Host-->>Title: Publish project revision 2 and save against the reopened storage revision
    Host-->>Notes: Notify revision 2 for the pitch-only scope
    Title->>Host: Edit the title again at project revision 3
    Note over Host: An independent writer saves a different title
    Title->>Host: Try saving with the previously bound storage revision
    Host-->>Title: Conflict, keep the local edit
    Title->>Host: Confirm discard and reload of revision 3
    Host-->>Title: Publish the winning title at revision 4
    Host-->>Notes: Publish the same pitch-only scope at revision 4
    Title->>Host: Submit a new title edit and save against the adopted storage revision
    Host-->>Title: Publish revision 5, then roll back the first Save on receipt failure
    Host-->>Notes: Publish revision 5 for the existing pitch-only scope
    alt Storage revision still matches
        Title->>Host: Retry the same Save after clearing the fault
        Host-->>Title: Record the resumed Save, keep project revision 5
    else Another writer commits first
        Title->>Host: Retry the same Save against the original storage revision
        Host-->>Title: Refuse the stale Save and keep the local edit
        Title->>Host: Confirm discard and reload of revision 5
        Host-->>Title: Publish the intervening title at revision 6
        Title->>Host: Apply a new title and save against the adopted storage revision
        Host-->>Title: Publish revision 7 and record the new Save
        Title->>Host: Undo and save the exact intervening OSTFP with a new operation ID
        Host-->>Title: Publish revision 8 and record the Undo Save
        Title->>Host: Redo and save the exact edited OSTFP with another operation ID
        Host-->>Title: Publish revision 9 and record the Redo Save
    end
```

<a id="keep-note-editing-separate-from-pitch-only-views"></a>
#### 将音符编辑与仅音高视图分开

独立的音符编辑器在项目修订 10 修改选中音符的力度。仅音高 Tool 刷新授权视图，其中仍只有相同的音高。编辑器读取新力度。保存逐字节保留绑定的 WAV，并以重做后的存储修订为条件生成独立回执。

参考示例先通过仅音高订阅发送同一提案。两个主机在运行编辑处理器之前将其拒绝。项目修订 9、已保存检查点和既有视图保持原样。不生成新通知或回执，获授权的音符编辑器仍能使用同一提案 ID。

使用另一 SDK 的新进程打开已保存的力度检查点。新订阅从项目修订 1 开始，忽略上一进程的通知并拒绝旧读取 ID。新音符视图包含已保存力度，仅音高视图包含相同音高，WAV 和两条保存回执仍可核对。

Windows VST3 复现将两个测试实例连接到重新打开的音符视图和仅音高视图。每个实例读取一次修订 1。旧绑定排队的修订 10 通知在读取前后均被拒绝。音符实例收到已保存力度，另一实例只收到音高。

如果新的音符数据源尚未提供修订 1，仅音高 Tool 可以先显示自己的视图。音符 Tool 保持修订 1 的请求挂起，等该修订可用后在后续刷新中读取。无需发送新的变更通知。

重新打开的主机使用新的标题授权编辑标题，并以力度检查点的存储修订为条件保存。两个 VST3 Tool 都只读取一次修订 2，原有音符与音高值不变。重复的修订 2 通知不会触发额外读取。已保存的 OSTFP 保留 WAV 和先前力度保存的回执。

撤销标题编辑会逐字节恢复力度检查点。两个 VST3 Tool 各自只读取一次修订 3。保存撤销操作会生成独立回执，但不发送新的项目通知。之前的力度保存与此次撤销保存具有相同字节，但存储修订不同。

重做精确恢复编辑标题后的 OSTFP。两个 Tool 都读取一次修订 4，保存时保留缓存视图。尽管检查点字节相同，以先前的标题保存为条件写入仍会冲突。标题保存与重做保存有不同回执。

重做后，参考主机请求已连接的 Windows VST3 提议将所选音符的力度从 75 改为 65。两个 SDK 主机都在运行编辑器之前拒绝通过仅音高授权发送的相同提案。音符授权接受一次，所得 OSTFP 保留 WAV。在修订 5，音符 Tool 读到力度 65，仅音高 Tool 读到原有音高。拒绝与保存均不会触发刷新。

```mermaid
sequenceDiagram
    participant Editor as Note editor
    participant Host as Reference host
    participant Pitch as Pitch-only Tool
    participant Store as SQLite checkpoint
    Pitch->>Host: Submit the velocity proposal at revision 9
    Host-->>Pitch: Reject the edit under the read-only grant
    Editor->>Host: Change the selected note velocity at revision 9
    Host-->>Editor: Revision 10 with the changed velocity
    Host-->>Pitch: Notify revision 10
    Pitch->>Host: Read the authorized view
    Host-->>Pitch: Same pitch
    Host->>Store: Save revised OSTFP with byte-identical WAV
    Store-->>Host: Separate receipt based on the saved Redo
    Note over Host,Store: The other SDK reopens the checkpoint
    Host-->>Pitch: New VST3 attachment reads only pitch at revision 1
    Note over Editor: The new note view is still pending
    Host-->>Editor: A later refresh reads the saved velocity at revision 1
    Note over Host: The reopened host edits the title
    Host-->>Editor: Read the same note at revision 2
    Host-->>Pitch: Read the same pitch at revision 2
    Host->>Store: Save the title edit against the velocity checkpoint
    Note over Host: Undo restores the original title and the saved velocity
    Host-->>Editor: Read revision 3 once
    Host-->>Pitch: Read revision 3 once
    Host->>Store: Save the restored OSTFP under a separate receipt
    Note over Host: Redo restores the title edit
    Host-->>Editor: Read revision 4 once
    Host-->>Pitch: Read revision 4 once
    Host->>Store: Save Redo under a separate receipt
    Editor-->>Host: Propose the new note velocity
    Host-->>Pitch: Refuse the same edit through the pitch-only grant
    Host-->>Editor: Accept through the note grant and publish revision 5
```

指定 `--python` 后，Python 编辑期间，另一个 JavaScript 管理器先保存。Python 的旧修订保存被拒绝后，显式放弃并重新加载，再按新修订保存。新的 JavaScript 管理器核对 ZIP、未变的 WAV、三次成功的保存回执，并确认被拒绝的操作没有回执。

<a id="verify-a-queued-notice-across-a-subscription-change"></a>
### 验证切换订阅时队列中的通知

Windows 参考主机将队列中的通知标记为来自对应的绑定。测试保留修订版 4 的不可变视图，撤销其读取源，然后连接一个分段视图从修订版 1 开始的新项目。主机丢弃先前排队的修订版 4 通知。Tool 读取新项目的分段视图，收到新项目的修订版 2 通知后刷新。 [构建并运行原生参考测试](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

```mermaid
sequenceDiagram
    participant Host as Host control queue
    participant Tool as VST3 Tool
    Note over Host: Old attachment has a revision 4 notice waiting
    Host->>Tool: Attach the new project's section source
    Note over Host: Drop the queued notice for the old attachment
    Tool->>Host: Capture the new project's section view
    Host-->>Tool: New project revision 1
    Host->>Tool: Notify new project revision 2
    Tool->>Host: Refresh the section view
```

<a id="check-an-external-daws-project-sync-trace"></a>
### 验证外部 DAW 的 Project Sync 记录

外部主机验证器向适配器提供带音频的 OSTFP 和原生 Tool 的路径。适配器运行测试编辑，导出 DAW 实际观测到的记录以及保存和重新打开后的两个包。验证器根据参考场景比对通知对象与修订号、完整音符和仅音高视图、旧订阅重放以及两个 ZIP 导出。应将 DAW 端的实际记录与报告一并保存。 [运行外部 Project Sync 验证器](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```mermaid
flowchart LR
    Fixture["OSTFP with WAV and test selection"] --> DAW["DAW adapter and two VST3 instances"]
    DAW --> Trace["Notices and authorized reads"]
    DAW --> Packages["Saved and reopened OSTFP"]
    Trace --> Check["Check the evidence"]
    Packages --> Check
    Check --> Report["Report with trace and file hashes"]
```
