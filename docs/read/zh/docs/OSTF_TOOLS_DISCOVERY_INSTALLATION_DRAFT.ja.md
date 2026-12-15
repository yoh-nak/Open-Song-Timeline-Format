<a id="ostf-toolsの発見インストール仕様案"></a>
# OSTF Tools 发现与安装草案

[![English](../../../images/nav/lang-en.svg)](../../en/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)



供审阅的草案。OSTF Tools 安装器与任意 DAW 可使用同一套位置和描述符，对发现的工具运行既有 Editing Profile。DAW 的插件扫描操作可分别调用 VST3、AU、CLAP 和 OSTF Tools 的发现流程。界面与排序由 DAW 决定。第一版中 DAW 发现已安装的工具，用户选定后双方核对能力。对于工具发现已运行 DAW 的场景，本草案提出向用户所选 DAW 发出连接邀请。以下安装、连接与持久化规则均为提案。

本草案覆盖本地已安装编辑工具的发现与使用。音频和 MIDI 传输不在范围内。在同一界面列出音源和效果器的 DAW 应为每个候选项分别记录原生插件格式与 OSTF Tools 连接类型。

```mermaid
flowchart LR
    scan["DAW 扫描操作"] --> native["VST3 / AU / CLAP 扫描器"]
    scan --> manifest["读取 OSTF Tools 描述符"]
    manifest --> local["列出本地候选项"]
    local --> select["用户选择工具"]
    select --> runtime["连接并核对运行时能力"]
    runtime --> editing["按 Editing Profile 提案、预览、应用与撤销"]
```

DAW 正在阅读 OSTF Tools 的安装描述,工具在连接时会阅读 DAW 的兼容版本和主机功能。与 VST3、AU、CLAP 扫描结果和已上传的插件的参数目录不同,处理其他注册信息。即使聚集在共同的屏幕上,每个扫描的成功和失败都可以独立处理。

<a id="現行契約と追加が必要な契約"></a>
## 现有契约与拟议契约

| 领域 | 沿用现有契约 | 本草案的新增内容 |
| --- | --- | --- |
| 能力查询 | `ToolCapabilities` 是的 `revisions` 操作和对象。`requiredHostFeatures`。是。以 TypeScript `parseDraftToolDescription` / `negotiateDraftTool` 和Python。 `parse_draft_tool_description` / `negotiate_draft_tool` 检查和同意。 | 启动前安装描述符、工具 ID、版本、目标环境和连接端点。将启动前声明与运行时能力核对。 |
| 编辑提案 | 审查1 `revision`・`operation`・`target`・`input` 每个操作的输入和输出。SDK 的 `encodeDraftToolProposalRequest` / `encode_draft_tool_proposal_request` 与现有脚本编辑API | 与独立过程的信息界限,成功、辞职、失败、要求ID、连接寿命。如果需要交付永久设置,将其放在连接侧。 |
| 保存与撤销 | DAW 管理选项、权限、预览和确认,重新审查修改并保存一次编辑。Core/OSTFP 保存、重新加载,Undo 遵循现有档案 | 查看其他PC可重新选择的工具和保存条款,在工具不在时保持设置 |
| 验证 | JavaScript 和 Python 的参考主机,共用 `tool.mjs`，以及现有的成功、失败和保存测试用例 | 从启动前扫描到实际连接的通用安装配置的跨平台测试 |

JavaScript 和 Python 参考主机在运行时指定的 Node 工具 `describe` 请求提议处理。这将是另一个过程可以重新利用现有编辑合同的证据。VST3的共享IID可以用作另一种连接方式。参数目录中的本地管/MCP 例子是指已上传的音源和效果的参考例子,并且已安装的OSTF Tools 的常见搜索点或启动前描述不被定义。

[编辑个人资料](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [TypeScript API](../../../../sdk/typescript/src/tool-negotiation.ts) · [Python API](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py) · [参考主机和工具](../examples/sdk/tools-editing/README.md) · [参数目录](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

目前的TypeScript、Python SDK 可重复使用,是描述子的能力部分、协议、提议符号化、脚本写作。文件类型 `host.mjs` 可以选择SQL。 `host.py` 它是指定的工具在测试中。标准目录的探索,启动前描述和运行时能力的结合,常设的stdio连接,项目内可移植的工具参考将成为该参考路径添加的合同。

develop 有这些额外的合同试验扫描,候选解决方案,本地批准和框架的stdio连接的参考实施。采购时,应根据规格的合适条件确认参考实施中观察到的行为。[发现和连接的参考实践](../examples/sdk/tools-editing/README.md#plan-search-roots-for-the-discovery-draft)

| 操作 | TypeScript / JavaScript 重新使用的字体 | 在Python中重新使用的字体 |
| --- | --- | --- |
| 修改音符力度 | `writeDraftCoreNoteVelocities` / `writeOstfpNoteVelocities` | `write_draft_core_note_velocities` / `write_ostfp_note_velocities` |
| 拆分音符 | `writeDraftCoreNoteSplits` / `writeOstfpNoteSplits` | `write_draft_core_note_splits` / `write_ostfp_note_splits` |
| 添加音阶 | `writeDraftCoreScaleAdditions` / `writeOstfpScaleAdditions` | `write_draft_core_scale_additions` / `write_ostfp_scale_additions` |

这些作家将创造保存候选人。参考主持人从其候选人创建预览,并在用户确认后重新检查项目修订,保存和管理Undo。另一个DAW也将根据自己的项目模型履行主办方的职责。

符合性声明分别显示“Editing Profile revision 1”和“发现和连接规格”。通过 VST3 使用前者的现有主机和工具,可以显示编辑操作的适当范围。新连接方式具有相同的编辑要求,并且不会在Core/OSTFP的音乐数据或VST3的现有接口中添加新的必需品。

<a id="配置と探索順"></a>
## 安装布局和搜索顺序

以下是OSTF Tools 的推荐子指南草案。安装者解决了平台的标准路线,`<toolId>/<version>/ostf-tool.json` 并将执行文件放在相同的包中。在常规更新中,您将提供新的版本,并将关闭的包单一发布。现有版本不会更新相同的路径内部,并且在需要更换的情况下也不适用于正在运行的连接。

扫描仅限于每个路线的深度。福尔达的名字和描述 `toolId`、`version` 与此相匹配,安装途中暂时名称或配置规则不符合的项目不被提名。Linux 的 XDG 默认值适用于相应环境变量未设置或空白的情况。如果有指定,将每个元素单独验证,不将空元素或相对通道视为创作工作目录。

不存在的搜索根目录不产生候选项。不可读取的根目录和无效描述符也不产生候选项，并分别报告诊断。任何情况下都继续搜索其他根目录。即使文件系统不区分大小写，仍按相同字符串规则比对描述符与枚举的目录名。拒绝在同一根目录中安装名称冲突的版本。

在初始版本中,安装程序将以相同的文件系统编制分布,并在验证后发布版本目录。在更新中,您可以搜索现有版本。在解安装时,首先将其从候选人中删除,如果无法删除正在使用的文件,则连接结束后处理。任何操作都不会触摸项目中的工具参考或设置。

| OS | 每用户 | 系统范围 |
| --- | --- | --- |
| Windows | `%LOCALAPPDATA%\OSTF\Tools` | `%ProgramData%\OSTF\Tools` |
| macOS | `~/Library/Application Support/OSTF/Tools` | `/Library/Application Support/OSTF/Tools` |
| Linux | `$XDG_DATA_HOME/ostf/tools`。是。未设置时 `~/.local/share/ostf/tools` | `$XDG_DATA_DIRS` 每個完美的路線 `ostf/tools` 把它。未设置时 `/usr/local/share/ostf/tools`、`/usr/share/ostf/tools` |

Windows 可以通过 Known Folder API 解决。共享文件夹仅允许安装者编写管理员,并为一般用户的DAW设置阅读和执行权限。macOS 使用用户区域和本地区域的应用程序支持。在Linux中使用XDG的顺序,忽略相对指定。Linux 系统共享安装器在标准配置为管理员。 `/usr/local/share/ostf/tools`在OS的包装管理中 `/usr/share/ostf/tools` 使用。如果安装器和DAW运行的用户环境不同,则管理员选择的分配点将被列入对用户的搜索设置中。每个DAW中用户添加的搜索点将存储在本地设置中。不允许从项目文件或收到的描述中提前添加搜索。 [Windows Known Folders](https://learn.microsoft.com/en-us/windows/win32/shell/knownfolderid) · [Apple File System Programming Guide](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html) · [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir/latest/)

使用此 Windows 配置的 ID `FOLDERID_LocalAppData` 和 `FOLDERID_ProgramData`。是。工具的安装内容和可变设置分开,并且不会在每个用户设置中更改系统共享的描述或运行文件。添加路径是用户选择的绝对路径,指向相同实体的搜索路径将集成到首次出现的位置。如果您将多个 OS 或 CPU 构件集成到一个版本目录中,则将相同的描述列为 `entryPoints` 选择分开。明确应用优先级和版本比较,以免在搜索路径的顺序和目录列表顺序中结果发生变化。

1. 保留满足目标操作系统、CPU、所需工具版本与设置格式且支持相应连接类型的候选项。上次使用的版本仅供参考。选择遵循已保存的兼容条件。使用前将所需操作、目标、操作契约修订版与宿主功能同静态声明核对。扫描结果区分已识别与可使用的候选项。
2. 若用户在相同工具 ID 的兼容候选项中明确选择了本地包，且能够复核该包与选择时一致，则采用该候选项。明确选择也可解决同级冲突。自动选择依次搜索用户标准根目录、按登记顺序搜索用户添加的根目录，最后搜索系统标准根目录。
3. 在优先级最高的可用搜索根目录中选择符合兼容条件的最高稳定版本。仅在明确要求时纳入预发行版。如果所选 ID 和版本在多个根目录中存在，且面向当前环境的发行内容不同，则报告冲突。用户明确选择经过核验的副本前暂停自动启动。完整版本字符串相同且内容经确认相同的副本按一个处理。无法确认相同时按冲突处理。发行内容指纹的范围和格式将在采纳时确定。
4. 若运行时 ID 或版本与所选项不同、运行时能力超出静态声明，或无法协商所需操作，则操作失败。连接失败后若要试用其他包，用户应重新选择候选项，并通过新连接创建提案。

比较版本使用SemVer 2.0.0的优先排名。相同的 `toolId` 因此,您选择的版本和相同排名的候选人在所有搜索点上进行比较。例如, `1.2.0+build.1` 和 `1.2.0+build.2` 在同一排序中,以不同的分配品为准。不同 `toolId` 作为一个独立的工具。 [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html)

同一分配物的判断,应候选分配目录,包括描述子和对象环境的执行文件、同包图书馆、默认设置等。目录中的各个项目都以包内相对通道和SHA-256识别。直到采用共同的目录格式,参考实施不能确认同等等级的候选人将作为竞赛返回。指纹一致性用于内容的合并,发行人确认应以签名或本地许可处理。

项目的完整一致性将包括大字母小字母在内的整个版本字符串进行比较,并将构建信息相匹配。区域指定使用SemVer的优先排名,初版仅适用于稳定版本。可以以完全一致的指定选择预发布。如果在顶级搜索前没有一个兼容版本,则将继续到下一个搜索前。

<a id="起動前記述子"></a>
## 启动前描述符

`ostf-tool.json` 是UTF-8 JSON。初版的提议是64 KiB的最高限度,重复密钥,缺乏必需值,不响应 `manifestVersion` 拒绝的。文件名和路径的显示由UI 委托,用于机械识别的工具ID。下面的例子显示了Windows x86-64的包。其他配件也有相同的工具ID和产品版本。

```json
{
  "manifestVersion": 1,
  "toolId": "org.example.velocity-editor",
  "version": "1.2.0",
  "displayName": "Velocity Editor",
  "capabilities": {
    "revisions": [1],
    "operations": [
      {
        "operation": "edit-note-velocity",
        "target": "note-selection",
        "requiredHostFeatures": ["edit-transaction"]
      }
    ]
  },
  "settingsSchemas": ["velocity-style/1"],
  "entryPoints": [
    {
      "os": "windows",
      "arch": "x86_64",
      "transport": "framed-json-stdio-v1",
      "executable": "bin/velocity-editor.exe"
    }
  ]
}
```

- `toolId` 由发行人管理的逆域格式小字母ASCII。第一版的文本是由多特分为三个以上的标签,每个标签的前端和末端可以使用英小字母或数字,路中可以使用英小字母、数字、海芬。产品名称更改或转移到其他OS。共享的IID、VST3类ID、保存时的Instance ID 各个角色都不同。
- `version` 是工具的分布版。`manifestVersion` 是安装描述的版本。`capabilities.revisions` 是操作合同的版本。它不取代不同的版本。
- `entryPoints` 是OS、可执行的CPU和连接方式的候选人。运行文件在包中的相对路径中指示。主机解决了路径,并将包装外的参考和OS和CPU不一致从候选人中删除。扫描时,只会阅读描述,不上传运行文件,也不会启动过程。
- 第一版的环境识别 `windows`、`macos`、`linux` 和 `x86_64`、`arm64` 我提出的。如果在同一环境和连接方式上放置多个输入点,所以组会同意,因为选择变得模糊。模拟的启动仅限于主机认为该环境是明确可用的。
- OS 和 CPU 的一致性是初步候选人的条件。由于操作系统的最小版本、Linux的运行环境、共享图书馆和应用程序的运行限制,无法启动候选人。初版的考验以符合环境明确的自我完成式分配物进行。分配条件的描述字符的范围根据考试结果决定。
- 启动前立即复查所选描述符与可执行文件的身份。发行方信任机制仍待审议。第一版仍应用 DAW 的本地授权和操作系统启动限制。反向域名 ID 本身不能证明发行方身份。

`executable` 相似之路分为字母。 `/` 使用。空的元素,`.`、`..`驱动指定,拒绝UNC指定。解决了链接和Windows的漏洞的实体也必须包含在版本目录中。初版的输入点是可以直接启动的文件,如果在macOS中包含在应用程序带中,则描述表明: `Contents/MacOS` 以内部执行文件。

<a id="接続と編集"></a>
## 连接与编辑

```mermaid
sequenceDiagram
    participant Host as DAW
    participant Manifest as 安装描述符
    participant Tool as OSTF Tool 进程
    Host->>Manifest: 登记静态扫描发现的候选项
    Note over Host,Tool: 用户选择工具
    Host->>Tool: 启动并发送 initialize
    Tool-->>Host: ID、版本和实际能力
    Host->>Tool: 对协商一致的操作发送 propose
    Tool-->>Host: 编辑提案或拒绝
    opt 工具声明支持退出应答
        Host->>Tool: shutdown
        Tool-->>Host: 相同的请求 ID 和 status ok
    end
    Note over Host,Tool: 宿主关闭标准输入并确认进程正常退出
    Note over Host: 管理验证、预览、应用、保存和撤销
```

在第一版中，DAW 直接以参数数组启动所选可执行文件，通过子进程的标准输入输出通信。初始化前不发送项目内容。每帧包含网络字节序的 4 字节长度和一个 UTF-8 JSON 对象。连接版本 1 设置上限和超时，标准输出传输消息，标准错误传输诊断。扫描、通信和诊断读取在音频处理线程之外执行。无需支持多个未完成的请求，回复应回传请求 ID。断开、超时和无效消息均使该提案失败。项目和工具本身不得决定启动参数、环境或权限。

| 方法 | 第一版的要求和答案 |
| --- | --- |
| `initialize` | DAW 会发送连接版、兼容操作合同版、操作和对象组、主机功能。工具在相同的连接版本。 `toolId`、`version`如今的 `capabilities` 返回相应设置格式。如果没有兼容的连接版本,将初始化作为失败返回。 |
| `propose` | `request` 将现有四个字段的操作要求保持在其中。如果需要的话,另一个 `settings` 将本地设置为本地设置。答案是 `proposal`、`declined`、`error` 哪一?建议使用操作独特的现有 JSON 格式 |
| `shutdown` | 结束回应的工具空。 `params` 发送的。工具与相同的要求ID `status: "ok"` 返回 |

答案结束 `initialize` 是的 `result.shutdownAcknowledgement` 但是 `true` 当时使用。忽略或 `false` 当时使用标准输入关闭的传统程序。由于与现有主机兼容性,可让兼容工具以标准输入的EOF完成。接收一份提议的参考主持人,如果需要终止答案,将其匹配,关闭标准输入并确认正常终止,然后将提议提交预览或应用。整個完成處理的時間為2秒。不一致、拒绝、终止、异常终止是连接故障,必要时终止子过程。

作为主持人向用户展示的状态,`not-installed`、`incompatible`、`package-conflict`、`approval-required`、`connection-failed` 我提出的。连接后退出建议将被视为正常的回应。如果主持人拒绝验证报价,并且由于通信或执行时能力无法连接,则将分开并记录。

工具是 `initialize` 了解连接版和主机功能,并将不符合的主机返回不可连接。在初版中,DAW开始发现和连接。从工具中列出正在启动的DAW或连接到任何项目的方式将被视为另一个连接文件。

在此初版中相互验证,直到DAW 将描述子与运行时的工具 ID 和分发版相匹配,工具确认连接者主机功能。相容性判断不取决于DAW的名称。如果工具先启动的操作程序也适用,则建议用户如何将 DAW 发布的短寿连接邀请交给工具。邀请将连接到DAW的执行示例、目标项目和允许使用的工具ID。使用户能够重新选择另一个DAW,以便确认发送邀请的DAW和对象。相容性测试可以确认同步启动的另一个DAW或另一个项目的错误连接、使用其他工具、终止、重复使用或取消后连接可能被拒绝。

在邀请方式中,用户选择的DAW提供临时本地连接点。启动的工具提供邀请,DAW 确认对象和许可后,转向相同的初步化和编辑合同。既已启动的流程连接不能使用子流程的stdio,因此邀请的交付和对手的确认将放在另一个连接文件中。在采用初步版本时,您将决定“可以从工具连接到DAW”到什么程度:

| 用户操作 | 需要的合同 | 在草案中处理 |
| --- | --- | --- |
| 在 DAW 中选择工具 | 安装描述子、主机起点连接、双向能力照明 | 第一版必备候选人 |
| 首先启动工具并将其连接到用户选择的DAW。 | 由 DAW 发行一次性本地邀请、现有流程之间的连接、相互验证 | 首先,你需要在第一版中进行判断。 |
| 从工具中打开正在启动的DAW列表 | 主持人随意登记,在使用的用户中获取列表,个人连接许可 | 查看需要使用的例子后设计 |

接收邀请时,接口仅限于用户的本地接口,并在DAW方面只交换一次邀请。可以获得连接点和允许编辑项目是另一个条件。在项目关闭时取消邀请。邀请或接口信息不会存储在项目中。

首先打开工具的连接方式如下:为了让第三方DAW和工具可以单独实施,需要共享临时接口表达和邀请交付。在初版中,不自动列出正在启动的DAW,建议仅针对用户指定的DAW。

```mermaid
sequenceDiagram
    actor User as 用户
    participant Host as 所选 DAW
    participant Tool as 正在运行的 OSTF Tool
    User->>Host: 选择项目和工具并发出邀请
    User->>Tool: 把邀请交给工具
    Tool->>Host: 打开本地连接并出示邀请
    Host->>Host: 检查目标、有效期和用户授权
    Host->>Tool: 在 initialize 中声明宿主能力
    Tool-->>Host: 工具 ID、发行版本和运行时能力
    Host->>Tool: 能力协商完成后请求编辑提案
```

收到邀请的进程所声明的 ID 不能证明发行方身份。确定各平台的连接方式时，应验证如何确认同一用户的本地连接，以及如何核验获邀的发行包。分别核对邀请的目标项目和当前选择范围。应用和撤销由 DAW 管理。

只有在初步成功之后。 `propose` 发送的。如果答案ID不一致,如果框架在路上结束,如果超越上限,将关闭连接。在重新连接时,重新验证能力,并在新的选择和项目修订中准备建议。该工具只会输入所选操作,并将其实例设置。由子过程从OS获取的文件访问权限与通信传输的数据范围不同。

在项目开放阶段,将从本地候选人名单中解决参考。初步启动需要用户选择工具以及主机执行配件的许可。如果记住本地批准,将其连接到分配物。一旦配件更新或更换,则适用发行人的信任政策或新许可。通过分割子过程,设置通信和障碍的界限,并在操作系统方面应用到文件和网络的访问限制。

要求的外面 `{id, method, params}`成功的答案 `{id, status, result}` 要做案。`id` 是连接中的单一字符串。初步的成功 `status` 是的 `ok`。是。提议成功 `proposal` 操作独特。 `result`辞职是 `declined`但是,失败 `error` 机器可以阅读。 `error.code` 返回。最小的初步示例。`transportVersion` 是通讯交换方式的版本,`hostRevisions` 和 `capabilities.revisions` 编辑操作合同的版本。每个例子的前四位官员都被忽略了。

```jsonl
{"id":"r1","method":"initialize","params":{"transportVersion":1,"hostRevisions":[1],"hostOperations":[{"operation":"edit-note-velocity","target":"note-selection"}],"hostFeatures":["edit-transaction"]}}
{"id":"r1","status":"ok","result":{"transportVersion":1,"toolId":"org.example.velocity-editor","version":"1.2.0","capabilities":{"revisions":[1],"operations":[{"operation":"edit-note-velocity","target":"note-selection","requiredHostFeatures":["edit-transaction"]}]},"settingsSchemas":["velocity-style/1"]}}
```

通过合意操作,发送一个选定的笔记的BeroCity60的通信例子。

```jsonl
{"id":"r2","method":"propose","params":{"request":{"revision":1,"operation":"edit-note-velocity","target":"note-selection","input":[{"noteId":"note.1","before":60}]},"settings":{"schema":"velocity-style/1","value":{"delta":10}}}}
{"id":"r2","status":"proposal","result":[{"noteId":"note.1","before":60,"after":70}]}
```

框架本体的顶限为初步版本的建议1 MiB,内部的共同要求适用于现有65,536位的顶限。长度为0、UTF-8 是虚假的、有重复密钥,如果缺乏对象方法的必需字段,则会成为接收错误。初期化5秒、提案30秒、结束2秒,作为参考主人的初期值,以方法兼容条件为固定的,或者在实测后决定。输入和回复的背景在主机方面与其连接、要求ID、操作、选择、项目修正相关。执行时能力可以限制静态声明,但不能添加未声明的操作、对象或缓解静态必需条件。只有在执行时满足额外要求的候选人同意。如果要作为编辑档案运行,则将双方的响应限制在revision 1上,并将现有Negoceeter召回。SDK 的多元化内戈西亚特仍然选择最大的常见版本,所以这个限制是在个人资料侧进行的。

在第一版中,建议在一个连接中将未回复的请求限制在一个问题上。答案只接受一次应对的请求,并不会保存,直到用户确认。内部的 `request` 接收框的顶限由接收框上的 JSON 对象的 UTF-8 位数进行测试。重新序列化后测量长度,因为处理系统会改变空白和滑板的处理方式。主持人将SDK的编码器返回的字符串存入,接收者将切断的字符串交给SDK的字符串。静态、实时能力宣言 `(operation, target)` 相似之下,相似之下。如果允许重复,即使在同一操作中写下另一个必需条件,也可能导致现有内戈西埃特只满足其中一个条件。

初步要求 `hostOperations` 代表DAW提供的操作和对象组。现有SDK主机 `ToolCapabilities` 把它交给每个团体。 `requiredHostFeatures: []` 它是由DAW自己提供的功能。 `hostFeatures` 把它交为另一个论点。工具的一面 `requiredHostFeatures` 使用静态和执行时的声明值。

DAW 验证工具应答后创建预览。应用时重新检查选择范围与项目修订号，然后只应用一次。只有宿主可以写入项目。未确认的提案不进入撤销历史。应用后的撤销、保存和重新打开遵循 Editing Profile。此连接本身不会授予其他设备或插件的访问权限。宿主向多个工具发送修订通知时，应另行声明 Project Sync 的符合范围。

静态宣言和执行时宣言相结合,操作合同版和设置形式也只允许限制。例如,存储的实例。 `velocity-style/1` 如果需要,同一分布式版本在运行时无法处理该格式,则在发送设置之前将连接终止。如果转换到另一个格式,则将被视为设置转换。

[编辑个人资料的编辑交易](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md#shared-request-and-edit-transaction) · [Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="プロジェクトとの互換性"></a>
## 项目兼容性

保存的参考 `instanceId`、`toolId`输入工具版本的合适范围、所需操作合同版、设置格式和设置的原件。版名为第一版。 `versionRange.exact` 完全一致,或者 `versionRange.minInclusive`・`versionRange.maxExclusive` 根据下限以上、上限以下的区域推荐。两种方式的混合和空域被报告为虚假,输入参考保持。在需要重复性的项目中,可以使用完整的一致性,记录实际上最近使用的版本和配件的指纹。在其他PC上,您可以找到符合搜索规则的候选人。它不会自动用同名的不同ID或不兼容的设置格式更换。运行文件的绝对路径、搜索先、本地许可将保持在DAW侧设置中。

保存参考的形式如下提出。`instanceId` 它在项目中是单一的,即使打开多个同一工具,也可以保持每个设置。`requiredOperations` 显示了重复使用本参考所需的操作和对象。`settings` 将 Skema ID 和设置值组成,并在未解决期间保持一致。

```json
{
  "instanceId": "vocal.velocity",
  "toolId": "org.example.velocity-editor",
  "versionRange": {"minInclusive": "1.2.0", "maxExclusive": "2.0.0"},
  "profileRevision": 1,
  "requiredOperations": [{"operation": "edit-note-velocity", "target": "note-selection"}],
  "settings": {"schema": "velocity-style/1", "value": {"delta": 10}}
}
```

工具未安装、信任未确认或不兼容时，其引用视为未解析。尽可能继续编辑、播放与保存，保存时保留未解析的引用及原始设置。打开项目时解析引用，用户选择使用工具时才启动。已经提交的工具编辑保存在 Core 中，显示和重开乐谱时采用已保存的值。

如果工具未引入,DAW 可以显示您正在寻找的工具ID、兼容版本条件以及引入后可重新扫描。初版的探索对象仅限于本地引入的分配物。从项目开启操作到分发器的访问或安装器的启动不行。

`lastUsedVersion` 如果保存分布物的指纹,则将重复性记录。可以区分允许兼容版本的范围和要求特定版本的完整一致性。如果设置无法阅读,也不会在过渡结果上写,并保持设置原始和参考,保持相关实例的执行。

存储地点,在OSTFP中作为附带JSON文件从Manifest参见,单一 `.ostf` 接下来,我们建议如何将相同的参考文件作为邻近文件传输。OSTFP 使用的文件类型不同登记、现有阅读器保存结果,并在单一核心上确认连接、改名、携带规则后通过。直到完成完整的设置转移,应对的主机报告是否在写入该格式时失去了设置。

在参考实施的初步阶段,将上面的参考JSON作为测试幻想阅读,并确保所有字段都保持在未解决的编辑和保存中。已公布的Core/Manifest的输入应从采用存储点规格的阶段进行验证。设置值不包含验证信息或本地执行许可,它们在每个设备的主机设置中进行管理。

保持设置和交付设置到另一个阶段。如果无法确认存储设置的格式,请保持保存参考,将其从该实例的启动对象中删除。没有保存任何设置的实例,只要使用默认值 `settings` 可以忽略的建议。如果您尝试转换设置,则将以复制创建一个候选人,保存用户采用的时刻,并将原始设置保持到此时刻。即使设置影响预览的显示,存储和Undo的所有者仍然是DAW。

<a id="独立した参考実装と適合試験の案"></a>
## 独立参考实现与拟议符合性测试

發展 `5e5b1c6b8d946eacbaa929e7ef1b1fd4aaffff4b` 基于Windows的TypeScript SDK构建,并将现有比较 `examples/sdk/tools-editing/check.py` 我执行了。JavaScript 文件型参考托管和 Python SQLite 参考托管没有 VST 3 相匹配,共 58 组,共 116 个托管结果相匹配。在目前的标准输出路径中,我们确认预览取消和应用、保存和重新下载以及在Undo和Undo之间进行其他编辑。包括 SQLite 检查点在内的存储的证据,并且没有重新启动所有 58 组的主机。 [在 CI 中执行程序](../../../../.github/workflows/sdk-distribution.yml)

發展 `287309a3f7b9d0f6edfecf53bbce53993e46ce6c` 但是,在Windows上重新运行下列现有哈内斯,58组和116个主机结果相匹配。在这篇文章中,我们检查了6个JSON案例和9个本地链接,并确认从此案例的预启动描述和初步要求中,TypeScript和Python SDK 也产生了相同的115位的编辑档案提议要求。此考试将作为现有编辑档案路径的比较结果记录。

现有的 SDK 分布CI 也包括在 Linux 和 macOS 上通过标准输入输出编辑个人资料的预览测试。发现和配置的考验可以通过以下参考实践单独确认。由实机安装器引入标准通道,并在独立的第三方DAW存储·Undo,单独验证。

| 目标 | 可在开发中确认的参考实用 |
| --- | --- |
| 探索和候选人选择 | 阅读临时路线的描述,从保存的ID和版本条件,主机的能力选择候选人。[探索和选择的测试](../../../../examples/sdk/tools-editing/test_select_discovered_tool.py) |
| 从连接到编辑 | JavaScript 和 Python 参考主机通过框架的 stdio 连接到工具,并在 Core 和 OSTFP 中尝试Preview、Apply、Re-download、Undo。[连接和编辑测试](../../../../examples/sdk/tools-editing/test_draft_stdio.py) |
| 如果找不到工具 | 单一的Core和附近的参考文件重新保存和重新阅读。也有在OSTFP中阅读现有参考的考试和拒绝写入试验的考试。附件保留条款将留在批准时的论点。[保持参考的测试](../../../../examples/sdk/tools-editing/test_saved_reference_persistence.py) |

从里波迪特里的路线重复现行比较。

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --require-undo-conflict
```

将相同的测试工具和字符串安装在专门测试的用户配置中。JavaScript 文件型参考托管和 Python 的 SQLite 参考托管独立实施探索和启动,并从现有虚拟中重新利用共同的要求、答案和预期值。道具的逻辑建议 `tool.mjs` 将虚拟转移到可以从安装的输入点启动的形状。将相同的构建工具交给每个OS上的两个主机,而无需分区来确定主机名称。每个OS的搜索测试使用临时路线,不依赖于实机的系统配置或管理员权限。OSTF Studio、VST3主机和音频设备不依赖于Windows、macOS、Linux。

合适考试记录包括使用的主机和工具版本、OS和CPU、每个候选人的搜索排名和诊断、扫描时间和选择后启动件数、合同操作版、操作、对象、预览前和后应用、重新阅读、Undo后分数以及每个时刻的Undo件数。可以单独进行扫描测试、连接测试和编辑档案测试。即使连接成功,也可以留下记录,所以可以分开候选人选择和保存结果的差异。

在最小的考试中,请参见 `org.example.velocity-editor` 并设置上面的版本范围。用户区域兼容版本 `1.2.0`与系统区域相匹配的版本 `1.3.0` 不相容的版本 `2.0.0` 放下它。兩位主持人保持起動數量0 `1.2.0` 要检测。选择后连接,并在贝洛西蒂60的笔记中提议70。预览时存储值为60,确认、保存和重新下载后70、Undo后60。此外,请删除所有包,重新阅读和保存,并确保笔记和保存参考保持。与现有的哈恩斯相比。 `check.py`。是。参考实施确认的案例和,通过这里提议的考试预期值区分并记录。 [目前的比较哈恩斯](../../../../examples/sdk/tools-editing/check.py)

这个考试的60→70是新的参考工具保存设置 `delta: 10` 等待,等待,等待,等待,等待。既存的 `tool.mjs` 正常情况下,贝洛西蒂下降10。现行代码将重新利用提案的形式和比较程序。测试报告包含每个主机连接后启动次数、选择版本、静态和运行时的能力、预览时保存值、确认后和Undo后保存值。

| 考试 | 合格条件 |
| --- | --- |
| 发现与优先 | 三个配置排名,额外的先排,平行引入版本,重复和比赛重复,双方的主持人选择相同的候选人。在扫描之前的启动点数为0。 |
| 环境与路线 | 除非 OS 和 CPU 不同候选人,包外的相对参考,包外的链接启动候选人。相對的XDG搜尋先程無視 |
| 相遇与协议 | 在运行时获得相同的ID和版本,并同意revision 1和所需功能。只响应视觉的候选人、未知连接版、执行时能力不一致的拒绝 |
| 由 DAW 独立实施 | 兩方都會啟動同一工具的執行文件。将每个主机组成的操作要求与接收的提议进行比较,以确保DAW名称和内部拖车号码不影响连接或提议结果。 |
| 编辑 | `edit-note-velocity`、`split-notes`、`edit-scale` 试用Core和OSTFP。在预览前后,原始文件和Undo的数量相匹配,确认和保存相同的音乐结果,重读相同的结果,返回原始内容在Undo。未编辑的附属文件和材料也将与旅行相匹配 |
| 异常系统 | 未引入、虚假描述、切断、辞职、修正竞赛、非选择性提议、同一要求的重发,不会产生部分应用或额外的Undo。未引入,可存储的设置。 |
| 通讯的界限 | 如果把一个消息分成几次阅读,则将其作为完整的框架。0 位元,超越上限,中途终止,错误要求ID,不正当的 JSON 在编辑之前拒绝,通信结束后项目和Undo的数量相匹配 |
| 更新和重新配置 | 引入的版本未被检测到,更新后扫描将显示新的版本。如果在选择后,配件被取代,则将保留启动,直到重新批准。将其重新配置到另一个搜索路径,以相同的ID和兼容条件解决,并在没有绝对通道的情况下重新阅读设置。 |
| 扫描集合 | 即使 VST3、AU、CLAP 的部分扫描失败,也可以在OSTF Tools 中获得描述和诊断。由于 OSTF Tools 的虚假字符,不会失去原始插件或其他工具的候选人。 |
| 独立的DAW | 上述后,第三方DAW的实际项目,存储处理,Undo斯塔克检查。参考主机的结果与DAW的实机结果区分并报告 |

为了比较探索规则的实施,将以下验证维克特添加到上面的最小例子中。表的版本是相同的。 `toolId` 与应对的环境。在每个维克特中,扫描后即时启动次数为0。

| 用户标准 | 已注册的附加 | 系统标准 | 保存参考和预期结果 |
| --- | --- | --- | --- |
| `1.2.0` | `1.4.0` | `1.3.0` | `[1.2.0, 2.0.0)` 是用户标准。 `1.2.0` |
| `2.0.0` | 首先,我已经注册了。 `1.2.1`后来, `1.4.0` | `1.3.0` | 在同一范围内,提前注册的额外 `1.2.1` |
| `1.2.0+build.1` | 没有 | `1.2.0+build.2` | 在同一范围内竞争。完全一致 `1.2.0+build.2` 选择系统标准的候选人 |
| `1.3.0-rc.1` | 没有 | `1.2.0` | 在同一范围内 `1.2.0`。是。完全一致 `1.3.0-rc.1` 选择用户标准候选人。 |

为了确定分配和设置的界限,下一个案例在两个主机中以相同的程序进行测试。

| 條件 | 期待的结果 |
| --- | --- |
| 将相同的工具转移到另一个PC相当的搜索路径 | 只需复制得分和参考文档,就可以解决相同的ID和设置。副本的本地许可不移行。 |
| 您选择的工具在运行时无法处理存储设置格式 | 没有发送设置结束,再保存,保持参考和设置值 |
| 在启动之前 `edit-transaction` 这是必然的,但在执行时,宣言被忽略了。 | 与静态宣言相矛盾的建议不进展 |
| 同一操作和对象在另一个必需条件下被宣布为双重。 | 不合法的能力宣言,在任何条件下都不会开始编辑。 |
| 预览显示后,另一个操作将改变项目。 | 旧提案的应用失败。新的项目修订将保持下去,该提案的Undo不会增加 |
| 打开一个工具后,同一包中的另一个启动候选人将可用。 | 不要将现有提议重新发送到另一个过程,并通过用户选择开始新的连接。 |

<a id="採択前に判断する点"></a>
## 采纳前需决定的问题

1. **分配地点与信任**。是。Windows 共用区域将程序数据作为初始版本的候选人,只有管理员才能更新,并确认需要将执行文件放入程序文件的配置。初版使用主机的本地批准和OS的检查,共同签名形式的采用在每个OS试图独立分发后决定。相同性比较对象决定,除了运行文件之外,还可以包含相同包图书馆和默认设置的程度。
2. **可移植的保存**。是。OSTFP的附属文件类型和单一核心的附属文件的稳定连接方式。保持设置的原始值为 JSON 值,或者作为字符串。设置转移如用户操作而明确,并建议在可逆转性确认之前留下旧设置。
3. **连接与兼容条件**。是。初版推荐DAW起点的本地stdio方法和连续版区。如果需要连接到工具起点启动的DAW,则将发现和连接许可作为另一个合同添加。选择多个DAW同时启动时,先确定已接受的项目的识别,邀请的期限和取消。网络连接和版本范围的和集合,应根据必要的相互操作例子进行判断。
4. **考试的公开条件**。是。由独立参考主办的规格考试作为草案修正的条件,向第三方DAW表示响应的条件,将实际DAW保存·Undo考试添加。

在接受时,使用现有探索、连接和编辑测试,确认对上述比较维克特的合格条件不足。在第三方DAW观察实际存储和Undo。如果将工具的起点列入初版,则从用户选择的DAW和项目的邀请到相同的预览、确认、Undo的额外合格条件。
