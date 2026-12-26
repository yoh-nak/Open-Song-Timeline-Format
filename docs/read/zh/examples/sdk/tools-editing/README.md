<a id="compare-ostf-tools-edits-in-two-hosts"></a>
# 比较 OSTF 工具编辑器在两个主机

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/tools-editing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/tools-editing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/tools-editing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/tools-editing/README.md)



<a id="try-one-plug-in-parameter-edit"></a>
## 尝试编辑一个插件参数

实验性的 Node.js 宿主列出已加载实例中获授权的参数。确认后，模拟人声混响的湿声比例从 35% 变成 25%，Undo 后恢复为 35%。

```mermaid
flowchart LR
    Read["Read 35%"] --> Check["Propose and check 25%"]
    Check --> Apply["Confirm → set and read back 25%"]
    Apply --> Undo["Undo → read back 35%"]
```

示例使用 SDK 请求信封：修订 1、操作 `set-plugin-parameter`、目标 `plugin-parameter`。输入包括 `projectId`、`instanceId`、`parameterId`、`baseRevision`、`catalogRevision`、`before`、`after` 和 `unit`。宿主在确认时重新核对范围、权限、修订、数值区间和当前值。确认由宿主执行，已应用请求的重放会因过期而遭拒。

模拟后端在内存中保留一个连续值，同步读取回传值，并提供一个 Undo 槽。后续示例覆盖原生插件与已保存状态。

```sh
npm --prefix sdk/typescript run build
node --test examples/sdk/tools-editing/plugin-parameter.test.mjs
python examples/sdk/tools-editing/test_plugin_parameter.py
```

[参考宿主](../../../../../../examples/sdk/tools-editing/plugin-parameter-host.mjs) · [可运行的检查](../../../../../../examples/sdk/tools-editing/plugin-parameter.test.mjs)

两个参考宿主重放相同的 19 个步骤。共享请求流逐字节一致，两者均报告 Apply 后为 25.5%，Undo 后为 35%。 [共享用例](../../../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

<a id="apply-the-same-request-to-a-live-vst3"></a>
## 将相同请求应用于运行中的 VST3

构建 Windows VST3 测试模块与加载器，然后运行桥接程序。两套 SDK 编码出相同的提案字节。Python 参考宿主核对授权和修订，再要求加载器仅在当前值匹配时写入。加载器保持同一个插件实例运行，并在每次改动时核对四个输出采样。

```mermaid
flowchart LR
  Request["Identical JavaScript and Python requests"] --> Host["Python host · grant and revision"]
  Host --> VST["VST3 loader · set and read back"]
  VST --> Audio["Audio · 35% → 25.5% → 35%"]
```

试验拒绝权限已撤销的操作和针对其他实例的编辑。另一项编辑设为 50% 后，过期 Undo 仍使音频保持 50%。Windows 模块验证处理块起始处的即时增益变化。工程文件与时间轴自动化由其他测试覆盖。

```powershell
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3
```

[构建 Windows 测试模块](../../../sdk/cpp/README.md#windows-native-module-smoke-test)

<a id="compare-the-live-vst3-and-clap-gain-controls"></a>
## 比较运行中的 VST3 与 CLAP 增益控件

使用新打入的目录来检查拟议增益变化 。 SDK检查目标,修改,读取和写出赠款,当前值和域. 主办方拥有确认和本土发送. 现有的SDK签名不变.

▁对于应用和撤消,同步引用适配器必须返回精确的观测值 `applied`. 缺少、打错或不同的值生成 `reopen-required`. 写作可能已经发生 。 重试前重新打开并检查设备 。 参考主机不发出成功收发或提前办理本案的改版. Python会话也关闭了工程同步并取消客户端的处理.

- 日本语 — 应用并撤消时, 匹配返回值的类型和内容。▁如果结果未知,▁请重新打开会话,▁请检查当前值并再次尝试 。
- Español — ▁阿普利卡尔·奥德沙克·德沙克(Al aplicar o deshacer se comprueban el▁tipo y el valor devuelto) 互联网档案馆的存檔,存档日期2013-12-21.. 干草干草,活活活活的活活活 和我们协商,再生活活的蚂蚁
- 简体中文 — 检查应用程序和撤消时的返回类型和内容 。 ▁如果不确定,▁在重试前重新打开并读取当前值 。

创建类型脚本后, 运行 `python tools/check_selected_velocity.py --operation immediate`. 已安装的软件包检查了三个参数类型,全部16个赠款组合和每个组合的5个决定. 参考测试还在应用和撤销时注入无效的回读.

构建独立 Portable DSP CLAP 增益模块与测试宿主。将宿主可执行文件和增益模块路径赋给 `$ClapHost` 与 `$ClapGain`，然后用同一桥接程序测试两种格式。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain
```

同一个逻辑 Gain ID 映射到各测试模块的原生参数 ID。两个宿主在读取、应用与 Undo 时使用 37.5%、25%、37.5%，返回相同的回执。CLAP 将百分比转换成线性增益，在立体声处理块开头发送参数事件。测试要求精确回读；由于 Float32 无法准确回读 25.5%，CLAP 拒绝该值。单独的 VST3 重放仍覆盖 25.5%。

两个原生会话均验证 Undo 会保留后来手动设置的 50%。此比较覆盖对测试模块的即时写入。OSTFP 保存和 Project Sync 重放见[保存有类型的参数编辑](#saved-typed-parameter)。

Windows 上的 VST3、CLAP 和 macOS 上的 AUv3 参考测试使用相同的客户端操作流程。客户端选择一个设备，预览并确认将增益改为 25%，重试时获得相同的回执，再用 Undo 恢复原值。另一个设备保留原来的设置和音频。可运行上面的 Windows 命令，或运行 SDK 分发流程中的 AUv3 作业。

要在同一参考会话中测试两种插件格式，请在 macOS 上运行 `check_mixed_native_parameter.py --au AU_PROBE --clap CLAP_PROBE CLAP_MODULE`，使用 SDK 分发工作流中 `tools-au-clap-reference` 构建的测试模块。在 Windows 上，将 `--au AU_PROBE` 替换为 `--vst3 VST3_PROBE VST3_MODULE`。客户端依次编辑并撤销各设备，将全部渲染采样与各自预期输出逐一对照，并检查另一设备的原生状态保持不变。加入 `--pipe` 后，客户端在另一 Python 进程中通过本地 JSON 连接运行。宿主在执行每次已审批的 Apply 或撤销之前，以及客户端退出时，检查实机 PCM。

要检查 macOS 上两台设备的 OSTFP 保存、重开与撤销，请将 `--au-clap-fixture --host-adapter python3 examples/sdk/tools-editing/au_clap_checkpoint_adapter.py AU_PROBE CLAP_PROBE CLAP_MODULE` 传给 `check_parameter_checkpoint.py`。要记录包含两台设备绑定关系的保存检查点，请使用工作流作业中的完整命令。

应用后用新请求 ID 重发原提案会返回 `stale`，且不生成回执。用原请求 ID 发送另一份有效提案会返回 `request-id-conflict`，并保留原回执。测试同时核对项目修订号、音频与撤销。

同一测试也可从独立 Python 进程通过本地 JSON 管道运行。把相同的四个测试文件路径传给 `check_parameter_pipe.py`，即可确认只有成功的应用和撤销会请求批准并写入各设备。

原生管道测试在客户端的 25% 提案等待批准期间，将所选设备改为 12.5%。即使主机同意，应用仍返回 `stale`。测试核对新值、未受影响的另一设备、保持不变的项目修订号，以及被拒提案没有产生回执或撤销记录。AUv3 探针还比较两个设备的渲染样本。

如果没有收到 Undo 的响应，可查询其回执，或重新发送原始 Undo 使用的请求 ID 和项目修订号。宿主会返回已保存的结果，无需再次批准或写入，修订号也不会增加。

要测试其他宿主，请打开一个恰好有两个可见实例的临时项目。每个实例都必须公开可读写的百分比增益，支持设为 25%，且初始值不是 25%。检查器使用标记为 `gain.linearMultiplier` 的增益，也可以用 `--gain-id INSTANCE PARAMETER` 指定。把宿主可执行文件及其所有参数放在 `--host-adapter` 之后。变更由宿主确认。检查器验证客户端可见的结果和目录值恢复情况。音频与持久化需要在宿主侧另行验证。

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
```

若要在没有 DAW 的情况下试用检查器，请构建 TypeScript SDK，然后运行下面的 JavaScript 增益测试宿主。宿主会核对两路 Float32 输出，并确认每个设备只执行一次 Apply 和一次 Undo。

```console
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs
```

在查询实例前，检查器根据宿主的 `proposalCapabilities` 协商提案修订版 1，以及面向 `plugin-parameter` 的 `set-typed-plugin-parameter` 操作。应用和撤销必须声明需要宿主确认。宿主可以同时声明其他操作或修订版。

检查器验证返回的每个目录，包括是否省略了客户端没有权限读取的值。应用、重试和撤销后，两个实例必须报告相同的项目修订号。为 JavaScript 参考宿主指定 `--include-unreadable-parameter`，即可测试包含一个无可读值描述项的目录。

要验证同一连接上的不同权限，请用 `--read-only-instance INSTANCE` 指定一个可见实例。两个增益均可读取。检查器验证只读增益上的预览与应用被拒绝，且不会生成回执或更改项目修订号。随后对可写增益执行应用与撤销，并确认只读设备保留原值。

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --read-only-instance backing --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --read-only-backing
```

macOS 的 AUv3 参数树测试使用两个原生实例执行同一混合授权检查。将 `copy` 设为只读，对 `mix` 应用并撤销编辑，在确认时及撤销之后核对两个实例的 PCM。

检查器在尝试编辑前会验证宿主声明的提案能力。每条响应都必须是帧大小限制内的完整 UTF-8 JSON 对象。含有重复键或 JSON 不允许的数值常量的响应会被拒绝。

若要验证保存和重新打开，请运行下面的检查点示例。它使用独立的临时 JSON 文件，并在不同的宿主进程中核对两个设备的增益、项目修订和音频。重新打开后，旧提案会被拒绝，回执仍限于原连接。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py
```

传入 `--host-adapter HOST_EXECUTABLE HOST_ARGUMENTS` 可使用其他宿主运行重启场景。检查器会添加 `--checkpoint` 和 `--reopen`，从目录获取项目与增益 ID，并核对适配器报告的实测 PCM 样本。JavaScript 测试宿主可使用 `--alternate-identity` 切换项目 ID、参数 ID 和起始修订号。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --alternate-identity
```

在 macOS 上，AUv3 检查点适配器运行原生 Audio Unit 探针，并通过 SQLite 将插件状态保存到 OSTFP。按 SDK 分发流程的 AUv3 步骤构建探针，再运行下方命令。每次重新打开都会开启新的 Project Sync 会话，并恢复已保存的增益和音频。

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_parameter_checkpoint.py --au-fixture --host-adapter python3 examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py AU_PARAMETER_TREE_PROBE
```

<a id="verify-vst3-clap-checkpoints"></a>

在 Windows 上，按上面的测试说明构建 VST3 加载器与 CLAP 宿主探针。传入两个探针和两个增益模块的路径。检查器会在保存、重新打开和 Undo 时对比每个声道的四个渲染样本。

要用已安装的 SDK 运行此测试，将 OSTF_TEST_INSTALLED_PYTHON 设为隔离安装的 wheel 目录，将 OSTF_TEST_INSTALLED_NPM 设为隔离安装的 npm 软件包目录。原生适配器使用 wheel，JavaScript 参考宿主和状态读取器使用 npm。

```powershell
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --host-adapter python examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py VST3_PROBE VST3_MODULE CLAP_PROBE CLAP_MODULE
```

在 VST3 和 CLAP 原生测试命令中的 `vst3_clap_checkpoint_adapter.py` 后添加 `--direct-ostfp`，即可将检查点直接保存为 OSTFP 归档。测试程序将存储修订号和操作回执保存在相邻的 SQLite 日志中。重新打开时，先读取 OSTFP 并核对内容与日志逐字节一致，然后才恢复插件。请将两个文件配套使用。此测试只允许单个写入进程，正常重新打开时会拒绝不匹配的文件。要完成中断的编辑或撤销，请使用 `--direct-ostfp --reopen --recover-publication` 重新打开。仅当旧文件与记录的前一版本完全一致，且日志包含当前检查点的提交回执时，才会替换旧文件。

在 macOS 上，可在 `au_parameter_checkpoint_adapter.py` 后添加同一个 `--direct-ostfp` 选项。运行 `python3 examples/sdk/tools-editing/test_direct_checkpoint_publication.py --native-au AU_PARAMETER_TREE_PROBE` 可重现 AUv3 的 Undo 中断测试。

如果首次保存中断，同一个显式恢复操作会核对以 `.initial` 结尾的暂存文件与已提交的首次保存回执，仅在标识一致时才发布文件。请将暂存文件与 SQLite 日志一起保留。首次发布完成后，暂存文件已被移走，因此随后删除的 OSTFP 无法通过此操作重建。

Windows 原生 Undo 中断测试先将 Undo 提交到日志，再中断文件替换。测试确认首次请求和重试均要求重新打开，并将恢复后的 OSTFP 与伴奏轨增益修改前的文件逐字节比对。主机重启后恢复两路 PCM，拒绝前一会话的编辑，并以新的回执范围和 Undo 历史开始。

在 `--host-adapter` 前添加 `--evidence FILE --host-build LABEL`，即可将请求、响应、实测 PCM 和 SHA-256 标识写入新的 JSON 文件。使用 `--identify LABEL FILE` 可记录各适配器脚本或插件二进制文件的标识。检查失败时不会生成报告。原生测试会分别记录 SQLite 文件和其中的 OSTFP 的标识。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --evidence checkpoint-trace.json --host-build javaScript-fixture
```

使用 `--verify-evidence FILE` 可以重新核对报告，无需启动宿主。检查器会将记录中的请求、响应、PCM 和已保存 OSTFP 的标识与测试预期对比。若同时收到输入文件，可使用 `--identify LABEL FILE` 并指定原标签核对该文件。

使用 `--source-commit`记录的证据，应使用与该提交逐字节一致的检查器复核。如果 Windows 已将脚本转换为 CRLF，可以使用发布源码 ZIP 中的检查器。

外部主机若使用自己的实例 ID，请在 `--host-adapter` 之前传入 `--instance-ids LEAD_ID BACKING_ID`。两者应取自主机目录、互不相同且重启后保持稳定。PCM 观测键 `lead` 和 `backing` 用于标记测试信号。记录会保存 ID 映射以供离线验证。早期报告使用默认 ID `lead` 和 `backing`。

如果主机未给测试增益标记 `gain.linearMultiplier`，请在 `--host-adapter` 前为相应实例传入 `--gain-id INSTANCE PARAMETER`。例如，`--gain-id lead level-a --gain-id backing level-b` 选择两个已公开的参数 ID。每个 ID 必须指向可读写的百分比增益。记录会保存该映射，以便重启后及离线运行 `--verify-evidence` 时使用同一组 ID。

原生保存证据使用修订版 6。检查器在每个宿主进程发送提案前读取 `list-instances`，并将所选设备与目录核对。修订版 6 将检查扩展到首次 Apply 和保存失败试验。修订版 1–5 的报告按原有顺序重放。JavaScript 测试生成修订版 2。

在新的宿主进程中首次发送 Apply 之前，检查器会确认两个目录均指向同一个已打开的项目和预期实例，并报告初始修订号和增益值。出现不一致时，检查器会在发送编辑前停止。

检查器还会在重新打开已保存的检查点及撤销后的结果时立即核对两个目录。发送下一次回执查询或编辑前会验证会话标识、修订号及保存的增益值。试验记录的请求顺序保持一致。

检查器使用相同的目录规则验证适配器的实时 JSON 响应和离线证据。收到包含重复 JSON 成员、不受支持的目录或属于另一实例的响应后，会在发送下一次请求前停止。

当测试连接仅获准查看两台测试设备时，使用 `--require-instance-scope`。在发现阶段和重启后的编辑会话中，`list-instances` 必须仅返回这两个 ID。使用 `--verify-evidence` 时，此选项也会检查修订版 2 及以后证据中记录的列表。

原生测试在中间没有保存的情况下两次打开同一个已保存的 OSTFP。第一次进程预览的提案在第二次返回 `wrong-target`，即使运行修订号同样从 1 开始且保存内容相同。修订版 4 记录两次打开过程，离线时可按最后确认的检查点核对应用被拒、没有回执、PCM 及可用的 OSTFP 标识。

在预览及从新会话重试前，检查器确认两个目录均包含预期设备、项目的初始修订号和已保存的增益值。只有确认第二个会话采用新的项目 ID 后才会重试。旧报告仍按记录的请求顺序验证。

需要核验 OSTFP 持久化时，在 `--evidence` 或 `--verify-evidence` 中使用 `--require-saved-ostfp`。该模式要求每个阶段都有归档观测记录。持久化阶段使用 SQLite 容器时报告 `medium: "sqlite"`，直接保存 OSTFP 时报告 `medium: "file"`。进程退出后，检查器记录指定路径中非空文件的指纹。直接保存时，还会将指纹与最后一次报告的 OSTFP 归档进行比对。保存失败的阶段不得留下文件。首次应用必须改变归档，并将存储修订号推进一次。默认模式也接受没有已保存 OSTFP 标识的音频与协议记录。

同时启用 `--require-saved-ostfp` 和 `--require-device-bindings` 时，在线检查器会使用 SDK 版读取器打开直接保存的各个 OSTFP 检查点。它会将报告中的归档哈希与读取的字节进行比较，并在已保存的 Production 声道中解析各设备，验证插件格式、产品 ID 和绑定的原生状态。此一致性检查的限制为 16 MiB ZIP、1,000 个成员和 64 MiB 解压数据。离线重放会核对记录的标识和响应顺序。

原生适配器将检查点存储在 SQLite 时，可在 `--require-saved-ostfp` 和 `--require-device-bindings` 之外加上 `--artifacts DIR`，保存并验证导出的 OSTFP。适配器收到 `--export-ostfp PATH` 后，在该阶段结束时将最后保存的 OSTFP 字节写入这个新文件。检查器需要以阶段命名的六个导出文件，并跳过故意失败的保存阶段。使用 `--verify-evidence` 时再次传入同一 `--artifacts DIR`，可离线验证已保存的字节、设备绑定和记录的协议。

添加 `--require-device-isolation` 可验证第一次应用前和第二次应用后的已保存原生状态。除阶段结束时的导出外，适配器还会收到 `--export-ostfp-observation PHASE PATH`。检查器会比较两个设备绑定的状态字节，并要求每次编辑仅改变目标设备。离线验证时请使用同一选项和 `--artifacts DIR`。

Windows 分发工作流构建 VST3 参考模块和 CLAP 增益模块，运行严格的保存与撤销检查，并上传 `windows-tools-checkpoint`。下载该制品即可复核 JSON。有四个原始二进制文件时，可使用 `--identify` 配合 `vst3-probe`、`vst3-module`、`clap-probe` 和 `clap-module` 核对所记录的标识。

macOS 工作流也会发布 `macos-tools-checkpoint`。一个独立的 Linux 作业下载两份报告，无须打开插件即可复核。在 `--verify-evidence` 中使用 `--expect-fixture au` 或 `--expect-fixture vst3-clap`，可指定预期的原生测试。

macOS 上的 AUv3 和 CLAP 混合工作流也会请求两个中间 OSTFP 导出文件。`macos-au-clap-checkpoint` 产物的 `exports` 目录包含全部八个文件。Linux 作业会离线核对两个设备已保存状态的变化。

macOS 的同产品 AUv3 测试对同一 AU 组件的两个实例使用相同的八文件验证，以保存的声道和设备 ID 区分它们。另用同一声道上含两个同产品设备的合成包测试绑定互换。

<a id="effect-roots"></a>
<a id="find-vst3-and-clap-in-selected-folders"></a>
### ▁在选中的文件夹中查找 VST3 和 CLAP

▁在安装缺失效果后, 扫描主机的绝对, 信任的本地根
▁在控制线上。 `scan_effect_roots(roots)` 返回一个 `EffectScan` 不含
执行任何模块。 东道主决定它相信哪一个候选人
▁从批准的记录到零辩证工人工厂的地图。
仅限 [inventory](#effect-discovery) 步骤开始工人。

```python
from effect_roots import scan_effect_roots

scan = scan_effect_roots(installation_roots)
if scan.issues:
    raise ValueError(scan.issues)
approved = {item: factory_for(item.path) for item in scan.candidates if host_approves(item)}
inventory = scan.inventory(approved)
result = host.recover("lead", inventory, expected_revision=reviewed_revision)
```

| Stage | 东道国观察 |
| --- | --- |
| Scan | ▁每条路有一个候选人,包括重叠的根. ▁一捆是一名候选人。 |
| Approve | ▁每个记录会绑定路径,格式和一个SHA-256的长度前缀相对文件名称,大小和内容的文摘. |
| 探测和装载 | 在每个工人开始前重新检查。 已更改的文件需要新的扫描和批准 。 |
| Recover | 匹配活格式和产品ID. 成功后延长赠款。 |

扫描拒绝链接和Windows重放点. 无法创建不完整的扫描
一份清单。 限制是64个根,16,384个目录条目,16个目录级别
包括每个根,以及每个候选人4,096个后代,深度24和512个米B.
使用稳定的本地目录 。 文摘检查无法防止同时发生的变化
▁在核查和装入之间。 ▁主机仍然负责代码信任,
签字检查、许可和工人隔离。

- 日文 Explore 指定文件夹并列出候选对象. 仅读取主机允许的候选对象,如果内容有变化,则请求重新研究和重新授权.
- (原始内容存档于2012-10-29). Español Se enumeran las caredas indicadas. (原始内容存档于2018-09-21). Solo se cargan frantatos autorizados. (原始内容存档于2018-09-21) (英语). Si Cambia el Contenido, vuelva a buscar y autirizar.
- ▁只扫描选中的文件夹并加载授权候选人 。 更改后重新扫描并重新授权 。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_effect_roots.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

<a id="effect-discovery"></a>
<a id="find-saved-effects-in-the-host-inventory"></a>
### ▁在主机目录中查找已保存的效果

▁主机可以打开一个混合的 VST3/CLAP 工程,同时缺少一个效果,
安装后重试。 只能通过受信任的 东道主授权的工厂 每一个
工厂不需要任何论据,为新工人返回一个上下文管理器。
▁主机对每个候选者进行一次探测,并再次检查格式和产品ID
▁当装入每个插槽时。 工程没有路径执行 。

```python
inventory = EffectInventory(authorized_factories)
with open_discovered_session(store, bindings, inventory, views, allow_instance, allow_parameter) as host:
    print(inventory.failures, host.unresolved)
    if "lead" in host.unresolved:
        revision = host.sync.project_revision
        updated = EffectInventory(rescan_authorized_factories())
        result = host.recover("lead", updated, expected_revision=revision)
        if result == "recovered":
            print(host.session.list_instances())
```

| Observation | 结果 |
| --- | --- |
| 测试失败 | 工厂标签和例外类型 `inventory.failures` |
| 0个或多个精确匹配 | `not-found` 或 `ambiguous` |
| 工人不能开始或报告不同的身份 | `load-failed` 或 `identity-changed` |
| 1个经核实的匹配,▁当前修订版 | `recovered` 带有新会话和项目同步 |

▁未解接的空档接踵而至 [缺失效应处理](#missing-effects). 烂透了
修订提高运行时 Error 。 已保存的状态错误已传播 。 成功续约
▁所有进入补助金。 ▁在上下文中退出所有拥有的工人和订阅关闭.
▁主机提供发现候选人,并决定信任哪个代码.
▁此示例不列出系统目录或认证 third-party DAWs.

- ▁日本语中只有格式和产品ID唯一匹配的设备才会被回收。 报告复制和加载期间的产品变化, 并保持不连接。 回收后可以重新连接 。
- ▁西班牙索洛语重新命名为 " 统一格式 " 和 " 身份证明 " 。 (原始内容存档于2018-10-29) (英语). Los duplicados o cambios de identidad quedan sin conectar. (原始内容存档于2017-10-12) (英语). Renueve los permisos tras recuperar el efecto.
- ▁只恢复唯一授权格式和产品匹配 。 保留在重复或已更改的身份上。 恢复后重新授权.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_discovered_effects.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

[MacOS 15 明确替换和缺失效应的核查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51041607490/job/157590904846)

<a id="missing-effects"></a>
<a id="open-ostfp-with-unavailable-effects"></a>
### 打开没有效果的 OSTFP

▁当工人不能上膛时,请通过 `None` ▁例如,提供明确的
`DeviceBinding` ▁每个插槽的条目。 检查 `session.unavailable_effects` 日报
信任的主机控制线程 。 ▁每一份不可更改的报告都指明实例、渠道、
设备、格式、产品、保存的国有资产和SHA-256,以及文件的实际
`on_unavailable` 优先选择。 向用户报告缺少 DSP 。 ▁没有倒置的声音是
已经完成。 丢失的设备没有获得参数授权或虚构收益值。
▁项目视图保留了原始数据. 无效或不活动绑定引起例外
▁当打开项目时。 ▁如果缺少设备的绑定更改, 则重新打开 。

```python
session, sync = open_saved_plugin_session(
    project_id, {"lead": None, "backing": backing}, store, views,
    allows_instance, allows_parameter, bindings=bindings)
for effect in session.unavailable_effects:
    print("DSP unavailable", effect.device_id, effect.plugin_id, effect.on_unavailable)
session, sync = session.replace_saved_instance(
    "lead", None, loaded_worker, expected_revision=sync.project_revision)
```

| Windows 和 macOS 参考运行 | 可用控制 | 已保存的修订版 |
| --- | --- | --- |
| 引导缺失、 编辑备份、 撤销并再次编辑 | Backing | 1 → 4 |
| ▁在没有工人的情况下重新打开 | None | 4 |
| 拒绝错误的产品 ID,▁然后恢复铅 | Lead | 4 |
| 恢复支持和延长所有赠款 | Both | 4 |

每一个成功 [replacement](#saved-replacement) 需要新的赠款。
仅涵盖有约束状态的活性效应。 引用测试缺失
工人和行使所有这三种保存的偏好,同时采用当地模式。
▁它比较了恢复后每个设备的状态和立体PCM.

- 日文不可读设备保持了存储状态和指定状态,并报告主机不可用.▁其他设备可以编辑.▁每次恢复连接时都可以重新启用.▁没有生成替代音频.
- 埃斯帕诺·阿菲特里翁(西班牙語:El anfitrión)是西班牙的特有代表,是法国的特有政治人物。 (原始内容存档于2018-09-29) (英语). Require editar los demás y renueva los permisos tras cada recuperación. ▁没有音频悬疑。
- 报告缺失效应并保留状态和偏好。 ▁其他设备仍可编辑。 ▁每次收复后重新授权. ▁没有生成替代音频 。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_unavailable_effects.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_unavailable_effects.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="saved-replacement"></a>
<a id="replacing-one-worker-in-a-saved-ostfp-session"></a>
### ▁在一次节省的OSTFP会议上替换一名工人

▁当一个主机需要从保存状态重新装入效果时使用此功能,▁而另一个状态
工人保持开放。 ▁在控制线条上, 调用会话返回
`open_saved_plugin_session` 与现任工人,以及一个单独的,准备的
使用相同格式和产品的工人。

```python
session, sync = session.replace_saved_instance(
    "lead", old_worker, new_worker, expected_revision=catalog["projectRevision"])
```

东道主拥有工人一生. 成功后关闭退休工人. ▁一个成功的
交接关闭旧工程同步和 **全部** 客户赠款。 订阅和赠款
使用返回的会话和同步再次访问 。 保存的修订版保持不变。
新的届会从修订开始 1 带有新身份和空空的 Undo 历史 。
Stale 修订和相冲突保存 提高 RuntimeError 。 装入或校验错误
宣传。 失败时丢弃候选人并刷新原来的会话 。
▁这种单打机固定装置保持了设备装订和产品不变.

| Operation | 已保存的修订版 | ▁会话修订 |
| --- | --- | --- |
| 编辑铅 | 2 | 2 |
| ▁从 OSTFP 重新装入铅 | 2 | 1 |
| 编辑并撤销两个设备 | 6 | 5 |
| 重新讨论和拒绝旧建议 | 6 | 1 |

- 重新装入相同的被保存出的产品并保持其他设备运行. 切换后重新授权所有连接 。 ▁如果在准备中保存了另一个编辑, 则拒绝开关 。
- (原始内容存档于2018-03-26). Español Se recarga el▁mismo producto sin cerrar el otro depositivo. (原始内容存档于2018-10-21). Se renuevan todos los permisos. (原始内容存档于2018-10-21) (英语). Sise guarda otra edicion durante la carga, sen sustitución y se conserva la occión deshacer esa edición.
- 重新装入同一被保存的产品,同时保持其他设备的活性. 重新授权所有连接, 并拒绝在加载时同时编辑 。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_saved_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_saved_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="live-replacement"></a>
<a id="live-vst3-and-clap-replacement"></a>
### 实时 VST3 和 CLAP 替换

`ReferencePluginSession.replace_live_instance(instance_id, expected_backend, replacement, *, expected_revision)`
运行在信任的主机控制线程上 。 传递当前插槽 ID, 准确的后端对象,
单独的后端和最后观察到的项目修订。 仅a
`replaced` ▁结果转移路径并返回新的修订。 ▁主机拥有
▁两生俱来. 成功后关闭已退役后端. 拒绝时保留
▁当前后端,▁在重试前刷新目录 。 使用新的客户端补助金
替换。 ▁此示例不包括持续布局, 工程同步 ,
▁全球混合交易和实时回调。

| ▁项目修订 | 参考主机观察 |
| --- | --- |
| 1 → 2 | 编辑铅增益并预览第二次更改。 |
| 2 → 3 | 替换为相同的状态。 现有客户只失去主访问权限. 即使是新客户端也无法应用旧建议或取消旧编辑. |
| 3 → 7 | 编辑并取消备份,然后引导。 原生州和PCM产出都符合各自的基线。 |

- 替换一个设备只会从现有的连接中去掉该位点 。 即使在重新授权后,旧提案和"撤销"请求仍然无效.
- 阿尔苏斯提图尔没有感染, 洛斯客户 穿出acceso 独行一说esa ranura。 un permiso nuevo▁tampoco 允许在前方使用 " propeesta ni deshacer el cambio " 。 6▁《刑法》第5条。
- 替换只取消对受影响槽的访问。 重新授权并不能使过时的提案或撤销复活。

视窗 x64 − [视窗 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51011253238/job/157487863558)

以匹配的可执行探测器和模块从寄存器根上运行每个固定器 。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_live_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_live_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="clap-pair"></a>
<a id="clap--two-instances-on-one-channel"></a>
### CLAP –▁一个频道的两个实例

[macOS 15 核查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616050) · [窗口工作流程](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616241) · [Source](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/49cea713cdf3694324d4dffdf06a24982a3f07fc)

Windows x64 本地运行也随之通过 `--direct-ostfp` ▁在探测路径之前。 ▁每个Windows运行独立重放8个保存了OSTFP的观察. 这两项检查使用单独的工人流程进行持久性测试,并使用一个本地流程进行共享模块隔离测试。

使用同样的增益效果来发现单向更改和Undo不会影响对方的音频和存储状态. Real DAW 和商业插件没有被验证.

使用两个相同增益效果的例. ▁一个过程测试立体标本,并在编辑,反向编辑和兄弟会破坏后进行状态处理.. 密码 OSTFP 适配器使用两个孤立的工人流程. ▁它检查两个装置 IDs 在一个共享的生产频道上,通过重新启动. 外部 DAWs 商业 plug-ins 仍没有经过测试。

(原始内容存档于2018-09-26) (英语). dos instancias del▁mismo efecto de ganancia compaten un Canal. 声优 音优 音高 音高 (原始内容存档于2013-10-12). Dos procesos verifican la receertura de OSTFP y la función de deshacer.

▁一个频道的两个增益实例保持单独的状态. 在一个过程中测试立体和隔离,然后重新打开OSTFP,并分出两个独立的过程去除.

| Action | 铅收益 | 退后收益 |
|---|---:|---:|
| 打开 | 75% | 50% |
| 应用铅 | 25% | 50% |
| 应用支持 | 25% | 25% |
| 撤销支持 | 25% | 50% |

构建 CLAP 增益模块 `portable_dsp_clap_test` 来自 `sdk/portable-dsp/examples/clap`. 以 Python 3.12▁从寄存器根中运行. 将 PROBE 和 MODULE 设定为可执行路径和模块路径, 并使用未使用的证据目录 。

```sh
"$PROBE" "$MODULE" --gain-pair
export PYTHONPATH=sdk/python/src
checker=examples/sdk/tools-editing/check_parameter_checkpoint.py
set -- --require-saved-ostfp --require-device-bindings --require-instance-scope --require-device-isolation --artifacts pair-exports
python3 "$checker" --clap-pair-fixture "$@" --host-build "CLAP pair" --evidence pair.json \
  --host-adapter python3 examples/sdk/tools-editing/clap_pair_checkpoint_adapter.py "$PROBE" "$MODULE"
python3 "$checker" --verify-evidence pair.json --expect-fixture clap-pair "$@"
```

配对检查在编辑前拒绝混合产品,出乎意料的格式,别名设备或不同的通道. 使用混合固定为一VST3和CLAP组合.

在 Windows 上，使用 `--vst3-pair-fixture` 和 `vst3_pair_checkpoint_adapter.py VST3_PROBE VST3_MODULE` 可测试同一 VST3 产品在一个已保存 Production 声道上的两个实例。使用与混合测试相同的归档和设备隔离选项，并在验证已录制证据时传入 `--expect-fixture vst3-pair`。

CI 使用 `--source-commit` 记录完整的源码 SHA。本地复核时检出所记录的提交，并在 `--verify-evidence` 中传入完整 SHA。验证器会比对预期 SHA 和自身文件标识。早期报告可省略此选项。

复核已保存设备时加入 `--require-device-bindings`。参考主机在实例列表中为每个所选实例提供 `savedDevice.channelId` 和 `savedDevice.deviceId`。两个实例应指向不同的已保存设备，且绑定在重启后保持一致。同一产品可以在同一通道出现两次。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence checkpoint-trace.json
```

<a id="check-saved-devices-in-an-independent-host"></a>
<a id="run-the-saved-device-check-against-a-daw-adapter"></a>
#### 使用 DAW 适配器运行已保存设备检查

对于 VST3 与 CLAP 测试，请在检查点路径准备一个独立 DAW 工程，在 lead 路径放置单声道 VST3 增益器，在 backing 路径放置立体声 CLAP 增益器。初始增益分别为 75% 和 50%。检查器根据目录 ID 选择增益并将其改为 25%。使用参考测试信号，在主输出处理前从各 DAW 路径采集 PCM。

```text
lead     [ 1, -0.5,  0.25, 0]
backing  [ 1, -0.5,  0.25, 0] (L)
         [-1,  0.5, -0.25, 0] (R)
```

将宿主的实例 ID 与保存的通道和设备 ID 分开。每次连接时，从实际工程解析 `savedDevice`，并在接受编辑之前返回当前实例列表。根据实际观测状态将 `OSTF_PCM` 与 `OSTF_SAVED` 写入标准错误流。实时与离线检查核对相同的 ID、PCM、存储修订和归档指纹。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --require-instance-scope --require-device-bindings --require-saved-ostfp --evidence daw-checkpoint.json --host-build DAW_BUILD --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence daw-checkpoint.json --expect-fixture vst3-clap --require-instance-scope --require-device-bindings --require-saved-ostfp
```

此过程测量两条增益路径及其保存状态。若要证明独立 DAW 的互操作性，请随实测记录保存 DAW 构建版本、适配器、插件及测试工程。

[构建 Portable DSP CLAP 示例](../../../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="control-vst3-and-clap-from-one-client"></a>
<a id="use-one-client-for-vst3-and-clap"></a>
### 从同一个客户端操作 VST3 和 CLAP

同一 `--clap` 命令在一个工程会话中打开两个测试模块。客户端列出可见实例、读取类型化目录、预览和确认编辑、回读增益，再对选中实例请求 Undo。两个格式使用同一提案信封。试验中两个增益均达到 25%，Undo 恢复各模块的原始状态字节，未编辑的设备保持不变。共享的工程修订意味着其他实例的变化也会令旧提案失效。隐藏实例、发往其他实例的请求和写入权限撤销后的 Undo 均遭拒。

各测试适配器用 `semantic.id: gain.linearMultiplier`、`source: adapter` 和 `unit: percent` 声明线性增益语义。客户端用这些元数据从授权目录查找控件，并在提案中使用返回的参数 ID。原生值由各适配器换算。未知控件可以省略语义声明。

若两个设备均符合条件，客户端须先选择实例，再创建编辑。发现过程保留两台设备的原生状态和工程修订。只读客户端不能通过该流程创建提案。

重放模拟适配器在预览后将目录 ID 从 `gain` 改为 `output-gain`。运行中的插件及其原生 ID 保持绑定。目录修订改变时返回 `catalog-changed`，旧 ID 失去授权时返回 `denied`，两种情况均不会写入。适配器在发送操作时再次核对修订，因此也能检测宿主检查后发生的变化。客户端重新读取目录，提交新提案并验证应用与 Undo。

确认 62.5% 的编辑后重新映射参数，使用旧目录的 Undo 保留原生状态与工程修订。新提案将增益改为 12.5%，其 Undo 会精确恢复两个格式中的 62.5% 状态。

同一试验打开编辑器、混音器和只读客户端，三者共享同一工程修订。编辑器只看到一个设备，混音器可见两个。两个可编辑客户端可在同一 VST3 实例上使用相同请求 ID，但只获取各自结果。客户端可撤销自己的最近一项仍可 Undo 的编辑。断开受限编辑器后，该句柄的发现、目录、提案、回执和 Undo 均失效。混音器仍可读取和编辑两台设备。

每个客户端绑定一条 Project Sync 订阅。宿主把 VST3 编辑端改为仅标题订阅后，旧句柄无法列出设备、编辑、回收回执或 Undo。新连接也无法获取旧句柄的回执。另一客户端继续订阅，可读取已提交的增益并编辑 CLAP。已提交修订通过宿主控制路径发布。

宿主在 Apply 与 Undo 期间先发布已提交的增益，再返回正常结果。预览、过期提案以及读取回执不会重建视图。如果暂时无法获取视图，客户端会得知原生编辑已应用、发布尚在等待。宿主在接受下一次确认编辑前重试发布。

若客户端在原生读取期间断开，参考实现丢弃目录响应，并拒绝预览、Apply、回执获取或 Undo。被拒写入保留插件状态和工程修订，受信任宿主仍可 Undo。Windows 的 VST3 与 CLAP 重放会在读取后立即断开，包括 Apply 前的第二次读取。

JSON 管道适配器会在分发已接收的帧前，以及宿主即将写入时，检查提供的连接状态。在任一阶段检测到断开时，适配器会丢弃请求并撤销该客户端的授权。断开前已提交的编辑仍然可见。新连接可以读取当前项目，但无法获取旧连接的回执或撤销其操作。

Project Sync 发布尚未完成时，用相同 ID 和字节重发已确认请求，会返回已提交结果及 `sync: pending`，不会再次写入。新的确认编辑和确认 Undo 要等待发布。发布后可获得同一回执，不再带等待标记。

Python 参考实现 `ReferenceParameterClient` 将客户端绑定到宿主授权的范围。使用 `list_instances()` 和 `read_catalog(instance_id)` 发现控件。`preview_change(instance_id, proposal)` 检查的提案字节与 `apply_change(instance_id, proposal)` 提交给宿主确认回调的字节相同。拒绝确认时返回 `confirmation-declined`。批准后，宿主重新核对授权和提案。`undo_change(instance_id)` 也请求宿主确认，并要求项目修订仍与确认时一致。若确认窗口打开期间另一项编辑提交，撤销返回 `stale`。`close()` 撤销该客户端的访问权限。`--clap` 测试使用两种格式的原生模块检查这个本地接口。

如果 Apply 的响应丢失，在 `apply_change` 中传入客户端选择的 `request_id`，并通过同一个仍连接的客户端调用 `read_change_receipt(instance_id, request_id)`。回执记录提交时的修订号和值，之后执行撤销也可查询。查询不会再次请求确认、应用提案或发布视图。`sync: pending` 表示编辑已经提交，视图仍待发布。使用相同字节和 ID 重试会返回回执。字节变化时返回 `request-id-conflict`。其他客户端无法读取该回执。原客户端的读权限或写权限被撤销，或者连接关闭后，也无法再查询。

本地管道参考实现将客户端放在独立进程中运行。使用相同的原生模块运行 `python examples/sdk/tools-editing/check_parameter_pipe.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE`。宿主通过两条二进制管道启动客户端，并为连接绑定一份授权。每行交换一个 UTF-8 JSON 消息，包含换行符在内最多 128 KiB。客户端提交 `method`，以及操作需要的 `instanceId`、`requestId` 和作为 JSON 字符串的原始提案。支持 `list-instances`、`read-catalog`、`preview-change`、`apply-change`、`read-change-receipt` 和 `undo-change`。确认由宿主提供。超长或不完整的行会关闭连接。若宿主管理的进程在确认期间退出，授权会在写入前失效。这是本地参考协议。

参考管道与 MCP 公布实例发现的响应模式。列表包含各可见实例的 ID、原生格式及插件 ID。空列表也是成功响应。外部检查器仍兼容不公布此模式的早期宿主。

参考回放在请求编辑前，核对各目录与发现结果中的实例 ID、原生格式和插件 ID。使用两个设备的测试中，初始的两份目录还必须对应同一工程及其修订号。

同一条命令还会从连接到同一宿主的 Node.js 进程重放编辑。请先在 `sdk/typescript` 中运行 `npm run build` 构建 TypeScript SDK。Node.js 使用 SDK 解析两种格式的带类型目录并编码自己的提案。Python 和 Node.js 在同一个项目中使用请求 ID `gain`，各自连接的授权和回执独立。Node.js 客户端检查使用相同字节重试会取回自己的结果，字节变化会产生冲突，以及撤销会恢复两种格式的原生状态。

新连接可先发送 `{"method":"describe"}`。响应标识 `ostf-tools-parameter-pipe`，提供 `revision` 和 `maxFrameBytes`，并在 `methods[].inputSchema` 中返回各方法请求的 JSON Schema。`hostConfirmation` 标明哪些方法在提交新编辑时需要宿主确认。`proposalCapabilities` 可传给 SDK 的 Tools 协商 API。描述针对管道协议。要了解各参数的当前授权，需要列出实例并读取相应目录。只读客户端也能发现 `apply-change`，但宿主会拒绝它提交的编辑。

可选的 MCP 标准输入输出适配器将这些操作公开为 `ostf_*` 工具。工具的输入模式来自参考管道契约，并共用请求验证。在已具备 [可选 MCP 依赖](../../../../../../sdk/portable-dsp/examples/standalone/requirements-mcp.txt) 的环境中运行 `python examples/sdk/tools-editing/check_parameter_mcp.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE`。独立的 JSON-RPC 客户端发现并调用工具。参考宿主加载测试插件、授予权限，并决定是否确认应用和撤销。适配器将宿主结果作为 MCP 结构化内容返回。此测试使用附带的测试宿主和本地标准输入输出。 [MCP 工具协议](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)

MCP 混合权限测试在同一连接中显示两个原生设备。它拒绝对只读 CLAP 设备执行 Preview 和 Apply，然后应用并撤销 VST3 编辑。测试验证项目修订号推进时，CLAP 参数和插件原生状态保持不变。

另一项 MCP 测试在宿主确认期间将设备切换为只读。若在 Apply 期间收紧权限，提案不会产生写入、修订、回执或撤销记录。若在 Undo 期间收紧权限，则之前的编辑及其修订保持有效。两种情况下设备都仍可读取。

如果批准期间手动修改设备，客户端将收到 `isError: true` 和 `structuredContent.status: "stale"`，文本内容也包含相同结果。测试重新读取两个目录，确认被拒的提案未生成应用回执或撤销条目。

```mermaid
flowchart LR
    Agent["MCP client"] -->|"tools/list · tools/call"| Adapter["MCP stdio adapter"]
    Adapter -->|"OSTF Tools"| Host["OSTF Tools host"]
    Host --> VST3
    Host --> CLAP
```

运行 `python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` 检查取消和重叠调用。宿主在原生写入前观察到取消或断开连接时，会阻止写入。如果取消在编辑提交后到达，则保留已提交的编辑，同一连接中的客户端可以查询 Apply 回执。适配器不会为已取消的 MCP 请求重复发送响应。使用相同操作 ID 和相同提案字节的重叠调用共享同一提交结果。 [MCP 取消](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/cancellation)

DAW 集成可向 `serve_parameter_mcp` 提供 `run_on_host(operation, is_cancelled)`。该函数将 `operation()` 调度到 DAW 的控制线程，等待完成并返回结果。宿主确认窗口可以查询 `is_cancelled()`，以便关闭已取消请求的确认窗口。适配器在原生写入前检查取消状态，并将会话关闭也交给同一宿主线程。运行 `python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py --scheduled VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` 可使用专门的参考控制线程测试此契约。

运行 `python examples/sdk/tools-editing/check_parameter_mcp_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE`，在同一宿主控制线程上验证 OSTFP 保存检查点。测试覆盖 SQLite 回滚日志和 WAL。宿主在准备变更后、开始保存前检测到取消时，会恢复临时修改的原生状态并保留原来的存档。保存提交后取消会保留已提交的存档，同一 MCP 连接仍可查询结果。两个插件都能在新实例中恢复到 25%，Score 与 WAV 的字节保持一致。取消暂存的撤销会保留已保存的编辑。确认撤销后，恢复到该编辑之前完全相同的 OSTFP 字节。

MCP 保存回放在应用中断且无法回滚后重启宿主进程。重新打开的会话读取最后一次提交的 OSTFP，没有找到中断写入的成功回执，并拒绝发往已关闭会话的提案。为新会话创建的提案可以基于同一个已提交归档进行保存和撤销。

中断的撤销具有独立的持久回执标识。撤销未提交时，重新打开的宿主保留此前的应用及其保存检查点。应用回执仍留在存储中，但新连接没有已关闭 MCP 会话中的两个请求 ID。

已保存的应用在回复到达前可能被后续保存超越。MCP 参考实现保留两次保存各自的精确持久回执。如果过期的原生设备状态也无法回滚，客户端需要重新打开。撤销此前的应用无法覆盖更新的检查点。

如果恢复要求重新打开工程且原生回滚成功，参考实现会保留最后发布的目录，并拒绝该工程内所有实例的新写入和预览。重新打开后，客户端可以读取最新检查点并根据当前修订创建提案。

对于已保存的项目，参考宿主在提交 Apply 或 Undo 前会再次检查权限。如果准备保存时撤销写权限，宿主会恢复插件之前的原生状态，并保留已保存 OSTFP 的完整字节、修订号和撤销历史。

测试也覆盖 SQLite 已记录撤销计划、但尚未提交编辑时的权限撤销。只有具备对应的保存回执，才能用这个计划撤销编辑。宿主恢复写权限后，只要修订保持不变，同一请求就可以提交。

当 VST3 的 MCP 请求等待批准时，同一主机中的另一个客户端会话提交 CLAP 增益从 50% 到 12.5% 的更改。MCP 请求返回 `stale`，且不生成回执。CLAP 回执仅保留在提交它的会话中。重新打开已保存的 CLAP 状态可恢复 12.5%，该客户端撤销后可逐字节恢复编辑前的 OSTFP。

要找回 Undo 的响应，在 `undo-change` 中同时发送 `instanceId`、`requestId` 和 `projectRevision`。版本号应对应要撤销的编辑。Undo 提交后，在同一连接中用 Undo 操作 ID 调用 `read-change-receipt`。即使之后提交了新编辑，使用相同的 ID 和版本重试，仍会返回原 Undo 结果。将同一 ID 用于不同版本或用于 Apply 会返回 `request-id-conflict`。未提交的 Undo 不会生成回执。只提供 `instanceId` 仍可立即撤销。

在 macOS 上运行 `xcrun clang++ -std=c++17 examples/sdk/tools-editing/au_mixer_probe.cpp -framework AudioToolbox -framework CoreFoundation -o /tmp/ostf-au-mixer` 构建测试宿主，再运行 `PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_mixer.py /tmp/ostf-au-mixer`。参考实现打开 Apple 内置的 Multichannel Mixer，枚举原生音量参数，并通过 OSTF Tools 将其从 100% 改为 25%。测试会报告原生属性列表能否在新实例中恢复该增益，并核对将已保存的参数值显式应用到新实例的结果。撤销后增益回到 100%。测试范围是系统 Audio Unit 的控制路径。 [Apple Multichannel Mixer](https://developer.apple.com/documentation/audiotoolbox/kaudiounitsubtype_multichannelmixer)

同一条 AU 测试命令也会完全离线处理 48 kHz 的单声道 Float32 固定信号，并比较初始增益、调整为 25% 后、将保存的参数值重新应用到新混音器后以及撤销后的样本。处理四个 512 帧的块后，macOS 测得输入 `[0.5, -0.25, 0.125, -0.5]` 在 25% 时输出 `[0.125, -0.0625, 0.03125, -0.125]`。重新应用后的输出与编辑后相同，撤销恢复初始输出。 [Apple AudioUnitRender](https://developer.apple.com/documentation/audiotoolbox/audiounitrender%28_%3A_%3A_%3A_%3A_%3A_%3A%29)

AU 测试还将开头的增益保存到 OSTFP。Production 文档在 `automation[]` 中指定 AU 设备和带作用域的参数 ID，并在源 Tick 0 保存一个数值阶梯点。25% 的增益以归一化值 `0.25` 保存。测试重新打开 OSTFP，核对插件和参数标识后，把保存值应用到新混音器。这里保存的是开头的自动化点。原生状态是可选的，此示例不使用 `stateAssetId`。

AU 定时测试重新读取源 Tick 16 处的 25% 增益点，并将其映射到 48 kHz 下的第 375 个采样帧。原生测试在渲染前回调中调度该事件，记录 AudioToolbox 状态、PCM 首次变化的采样帧以及与即时阶跃的偏差。

Apple Multichannel Mixer 接受了事件，参数读回值为 25%。音频从第 376 帧开始逐步变化，块内有 137 个采样帧与第 375 帧立即切换的阶跃不同。此测试未证实该混音器能够按采样帧精确重放阶跃。 [macOS 实测结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

仅调度一次事件并连续渲染 4096 帧时，从第 1536 帧至测量结束，PCM 绝对误差在 0.000001 以内，符合 25% 增益的预期波形。 [macOS 扩展测量](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

在此 AU 参考测试中，共用目录允许立即更改增益。提案检查允许将增益立即改为 25%，并拒绝在第 375 帧执行相同的改动。

进程内注册的 AUv3 测试单元使用相同的共用宿主。测试会编辑并撤销地址 `9007199254740993` 上的增益，同时确认地址 `1` 上的增益保持不变。这两个地址的低 32 位相同。测试范围为参数控制。

Node.js 客户端使用 TypeScript SDK 读取 AUv3 目录，并将即时编辑提案发送给 Python 参考宿主。宿主将解码后的内容与 Python SDK 生成的提案比较，再把 Node.js 的请求应用到指定增益。

同一测试打开两个产品 ID、参数地址和初始值均相同的实例。将第一个实例的提案应用于第二个实例时会被拒绝。第二个实例的值保持不变，其操作结果和撤销记录也与第一个实例隔离。

AUv3 测试将固定的 48 kHz 单声道 Float32 输入分别送入两个实例。预览时两个输出增益均为 75%。应用后目标输出降至 25%，撤销后恢复到 75%。另一个实例的输出始终保持在 75%。

AUv3 项目测试在两个不同的 Production 设备的源 Tick 0 保存相同的 64 位参数地址。将 mix 侧的点改为 25% 后，测试重新打开 OSTFP，并把该值应用到绑定的原生实例。另一个设备的保存值和输出仍为 75%。

另一项 AUv3 测试将 fullStateForDocument 捕获为二进制属性列表，并从 OSTFP 的设备状态素材中读取相同的字节。新的进程接收该状态，测试会比较两个已保存参数、离线 PCM 以及另一实例的输出。

相同的状态替换 API 也支持 `au`。AUv3 测试只替换绑定到所选设备的状态素材，在新进程恢复选定状态前，逐字节比较 TypeScript 与 Python 返回的完整 OSTFP。

AUv3 保存测试使用 SQLite 的 DELETE 和 WAL 模式。另一条连接验证应用后保存的 OSTFP，并在撤销后逐字节比较原始文件。宿主准备 Project Sync 视图时会渲染两个设备，以检查每个已保存修订的 PCM。

中断测试在音频达到 25% 且撤销计划写入后中止应用，在音频返回 75% 后中止撤销。两次中断均恢复上次确认的音频，保留检查点且不发布新的回执。随后使用原请求 ID 重试两项操作。

AUv3 保存测试还模拟另一条连接已读到已提交修订和回执后 SQLite 调用结果丢失的情况。宿主从持久化记录恢复应用和撤销的结果。使用原请求 ID 重试时，存档修订和两个音频输出保持不变。

安装可选的 MCP 依赖后，运行 python examples/sdk/tools-editing/check_saved_au_mcp.py AU_PARAMETER_TREE_PROBE，从另一个进程验证 AUv3 保存宿主。MCP 客户端在提交后取消应用与撤销的响应，并在同一连接中读取回执和重试。

AUv3 保存流程的 MCP 测试也让第二个实例保持可见且只读。它验证被拒绝的编辑不产生确认请求或回执，并检查保存和撤销第一个实例的编辑时，第二个实例的参数值、原生状态和音频保持不变。

AUv3 的 MCP 测试撤销对已编辑实例的访问权限，并确认另一实例仍可见。新服务器使用新的活动项目 ID 打开相同的 SQLite 检查点。新连接无法读取旧回执或执行旧撤销，旧提案也会因指向已关闭的项目而被拒绝。

另一项 AUv3 测试为源 Tick 16 保存的增益点安排了 48 kHz 下第 375 帧的阶跃。测试检查全部 512 个采样帧、后续块和第二个实例。此测试使用单元自身的原生调度器，共享编辑目录仍公布即时编辑能力。

AUv3 离线参考宿主可以为通过验证的增益地址授权调度一个渲染块，并在确认前后检查类型化提案。过期的块、未授权的地址、越界的点或已撤销的权限都无法触发渲染。有效请求使用一次授权并返回 PCM。

Node.js 客户端读取已授权的 AUv3 目录和宿主签发的渲染块，再使用 TypeScript SDK 编码并检查定时提案。Python 宿主将其与 Python SDK 提案比较，并使用 Node.js 的请求执行一次原生渲染。

AUv3 双点测试从 OSTFP 读取源 Tick 8 和 16，将 187.5 舍入至偶数采样帧 188，并保留精确的第 375 帧。预期增益依次为 75%、25% 和 50%。授权检查拒绝重复、逆序或超限的点，原生测试在调度前会验证完整列表。

连续的第二个 AUv3 块使用原生参数树读回的 50% 作为起始增益。测试拒绝旧的 75% 基准，并将 OSTFP 的后续点映射到绝对采样帧 516 和 1008，分别应用 87.5% 和 12.5% 增益。测试检查两个完整块以及未改动的实例。

AUv3 边界测试在源 Tick 512 改变速度，检查第一块末尾的绝对采样帧 511 和第二块起始的第 512 帧。另一组输入中的源 Tick 512 和 513 经最近偶数舍入后落在同一第 512 帧，因此在调度前被拒绝。

AUv3 原生斜坡测试从第 508 帧开始，到第 516 帧达到 25%。第一块末尾为 56.25%，下一块起始为 50%。测试跨渲染回调保留斜坡状态并检查另一实例。原生斜坡测试与共用阶跃提案采用独立路径。

AUv3 斜坡测试从 OSTFP 读取 Production 的线性增益通道。速度恒定时使用一条原生斜坡。速度在第 512 帧改变时，将区间分为两段，使增益符合原来的源 Tick 曲线。非整数采样位置的端点会在调度前被拒绝。

另一项速度变化测试在同一块的绝对采样帧 506 和 510 启动两条斜坡，最后一条在第 512 帧结束。原生测试在调度前验证整批请求，并拒绝块外起点或重叠斜坡。

AUv3 示例将线性增益渐变与阶跃变化分别授权。宿主只在一个离线处理块中授权指定参数，检查起点、时长和目标值，并在确认后渲染。示例将连续渐变和在速度变化点拆分的渐变与 OSTFP 中保存的曲线进行比对。

启用此功能的连接可以通过本地管道调用 read-timed-offer，或通过 MCP 调用 ostf_read_timed_offer。例如，获授权的客户端可以发现主增益在采样率为 48000 Hz 的 512 帧处理块内允许两个线性渐变点。处理块失效后，宿主返回空的操作许可。可运行 test_timed_offer.py 检查查询行为。AUv3 MCP 测试从单独启动的进程发出同样的查询。

用 preview-timed-render 检查渐变提案，用 render-timed 请求离线 PCM。在 MCP 中使用 ostf_preview_timed_render 和 ostf_render_timed。两个调用都应使用查询操作许可时的连接。宿主确认后只执行一次渲染。AUv3 测试比对全部 512 个采样，并验证其他实例与重复请求无法使用同一处理块。

Windows 上的 VST3 和 CLAP 增益测试使用同一个本地管道协议处理阶跃变化。分别运行 check_native_automation.py，验证第 1 帧和第 3 帧的增益变化、25% 的保持值，以及对其他连接和重复请求的拒绝。

使用 VST3 和 CLAP 测试插件运行 check_timed_step_mcp.py，可从独立的 MCP 客户端重放阶跃操作。它检查能力查询、预览、宿主拒绝、一次确认后的渲染以及拒绝重放。VST3 返回 4 个单声道采样，CLAP 的两个声道各返回 4 帧。

读取 PCM 数组之前先查看 audioFormat。CLAP 立体声示例采用 planar 布局，声道 0 的 4 个采样之后是声道 1 的 4 个采样。interleaved 布局按帧依次排列各声道的采样。采样数不符或出现非有限数值时，宿主会返回错误。

对于带时间信息的操作，本地管道描述与 MCP 工具列表公开相同的 outputSchema。客户端可在读取采样前验证操作许可和 PCM 结果的结构。独立 MCP 进程中的 VST3 和 CLAP 测试将实际响应与公开的模式进行比对。

PCM 无法放入一条响应时，渲染结果返回 audioArtifact。客户端调用 read-timed-audio 或 ostf_read_timed_audio 读取字节范围，拼接后校验 SHA-256。采样顺序见 audioFormat。运行 check_timed_audio_mcp.py，可验证独立进程读取一秒立体声 PCM 的流程。

如果渲染已完成但响应丢失，可在同一连接上使用原始实例 ID 和处理块 ID 调用 read-timed-audio-result 或 ostf_read_timed_audio_result。MCP 测试会取消原始响应，再找回音频描述并核对全部字节，无需再次渲染。

向 check_timed_audio_mcp.py 传入 AUv3 参数树探针可验证 49152 帧的单声道渲染。试听跨越 96 个原生处理块，在开头和结尾附近改变增益。客户端核对恢复出的全部 PCM 字节，宿主确认另一插件实例的增益保持初始值。

将已安装的 Portable DSP C ABI 库传给 check_timed_audio_mcp.py 的 --portable-dsp 参数。测试为三个立体声区段应用固定增益，并在取消原始 MCP 响应后核对全部 768000 字节。处理调用独立库现有的 C ABI。

将独立示例程序 portable_dsp_gain_timeline 传给 check_timed_audio_mcp.py 的 --portable-ramp 参数。测试检查跨越 DSP 处理块边界的两个连续渐变，并在取消 MCP 响应后核对全部 768000 字节的 PCM。

在 Portable DSP 渐变测试中加入 --dsp-block-frames 511 可更改处理块大小。恢复的 PCM 与 512 帧的结果一致。独立示例也比较每块为 1、257、1024 和 48000 帧时的完整音频。

<a id="clap-value-rescan"></a>
<a id="read-a-clap-value-notification"></a>
### 读取 CLAP 值更新通知

构建 CLAP 测试宿主与增益模块并运行值扫描试验。成功恢复有效状态会触发一次原生 `CLAP_PARAM_RESCAN_VALUES` 回调。参考宿主读取新值，同时保留目录与工程修订。恢复前预览的提案因其预期当前值已不匹配而返回 `stale`。对基于新值的编辑执行 Undo 会逐字节恢复刚载入的状态。恢复失败时不发送通知。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-value-rescan $ClapHost $ClapGain
```

<a id="clap-metadata-rescan"></a>
<a id="read-a-clap-metadata-notification"></a>
### 读取 CLAP 元数据更新通知

构建 `portable_dsp_metadata_clap_fixture` 并传入其模块路径。首次成功恢复把 `Gain` 改为 `Recalled gain`，并同时发送信息和值通知。宿主重新读取名称，只推进目录修订。即使增益相同，旧提案也会被拒绝。第二次恢复只发送值通知。应用新提案并 Undo 会恢复原状态字节。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-metadata-rescan $ClapHost $MetadataFixture
```

<a id="vst3-metadata-rescan"></a>
<a id="read-a-vst3-title-notification"></a>
### 读取 VST3 参数名称变更通知

使用 `-DOSTF_VST3_METADATA_FIXTURE` 构建 Windows 测试模块。首次成功恢复状态时，控制器调用 `IComponentHandler::restartComponent(kParamTitlesChanged)`。参考宿主重新读取名称 `Recalled gain`，仅推进目录修订并拒绝旧提案。应用新提案再 Undo 会精确恢复状态字节。

```powershell
clang++ -std=c++17 -static -shared -DOSTF_VST3_METADATA_FIXTURE -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/vst3-metadata.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/vst3-metadata-probe.exe
python examples/sdk/tools-editing/check_native_parameter.py --vst3-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3
```

<a id="multi-metadata-rescan"></a>
<a id="verify-device-scoped-catalog-updates"></a>
### 验证仅更新通知来源设备的目录

在同一参考工程中打开两个元数据测试模块。名称变更回调仅更新发出通知的设备目录，另一设备已经预览的提案仍可应用。另一设备提交编辑后，共享工程修订推进，基于旧工程修订的提案随即失效。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --multi-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3 $ClapHost $MetadataFixture
```

`PluginSessionAttachment.poll_catalog_changes()` 首次返回当前可读的目录。之后返回可读参数、值或授权发生变化的目录，以及无法继续读取的目录 ID。比较的是可读字段，因此仅工程修订改变不会产生目录更新。替换订阅或断开连接会关闭旧轮询。重新连接从当时授权的目录开始。

设备读取失败时返回 `unavailable`，并保留上次成功结果作为比较基准。不返回部分目录，重试可获得待处理变更。读取期间订阅终止时返回 `closed`，新连接从当前授权目录开始。

<a id="restore-state-in-fresh-instances"></a>
### 在新实例中恢复状态

加上 `--clap` 后，命令会捕获 Apply 之后两种格式的原生状态，并写入同一个 OSTFP。Production 中的每个设备通过 `stateAssetId` 引用 `pluginState` 资源。Manifest 将资源绑定到 ZIP 成员并记录摘要和大小。Core 逐字节复制自已发布示例。

```mermaid
flowchart LR
  Apply["Apply 25%"] --> Save["Capture native bytes"]
  Save --> File["OSTFP · Production → Manifest → state member"]
  File --> Open["Reopen in both SDKs → check loaded plug-in ID"]
  Open --> Check["Compare gain, samples and recaptured bytes"]
```

JavaScript 和 Python 重新打开包，并核对各设备的状态字节。参考宿主核对已加载的插件 ID，仅用重新读取的字节在新实例中恢复 25% 增益。绑定互换、缺失或成员摘要不符时，在恢复前即拒绝。损坏或其他格式的原生状态不会改变已经恢复的增益。省略 `--clap` 会使用独立状态文件，仅验证 VST3 的 25.5% 情形。独立 DAW 中的恢复仍待验证。

<a id="replace-one-saved-device-state"></a>
### 替换一个已保存的设备状态

已安装 SDK 回归覆盖 VST3, CLAP 财务报告和已审计财务报表 AU 以不透明的固定字节撰写归档. 检查一下 different-length 替换,精确 no-op ZIPs、成员与约束性保存、搁置和不匹配的请求、缺失的装置以及共享国家的拒绝. ▁下面的主机重放会分别练习本地应用程序. [已安装归档回归](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.py)

同一重放还会捕获 62.5% 的第二份 VST3 状态。各 SDK 核对原 ZIP 标识和准确的已保存插件 ID，然后准备替换。两套 SDK 生成的 ZIP 字节完全相同。新实例中 VST3 恢复到 62.5%，CLAP 仍恢复到 25%。Score、无关的 WAV 及 CLAP 状态成员均保留原字节。

复用旧 ZIP 标识或提供不同插件 ID 会被拒绝。状态无变化时返回字节完全相同的 ZIP。字节长度变化时将其作为不透明数据准备替换，并更新相应声明。宿主负责确认候选与 Undo。 [API 契约](../../../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state)

<a id="save-and-undo-with-a-competing-writer"></a>
### 在竞争写入时保存和 Undo

同一重放分别用 SQLite 的回滚日志模式和 WAL 模式运行。参考宿主在保存前保留原 ZIP 与候选 ZIP 的标识。编辑后 ZIP 的保存与回执记录在同一事务中完成。新进程用该回执判断能否执行已准备的 Undo。

```mermaid
flowchart LR
  Base["1 · Original"] --> Apply["2 · Save VST3 edit"]
  Apply --> Undo["3 · Restore original ZIP"]
  Undo --> Other["4 · Independent CLAP save wins"]
  Other --> Rebase["5 · Fresh VST3 save"]
  Rebase --> Latest["6 · Later CLAP save"]
  Latest --> Reject["Older Undo leaves revision 6 intact"]
```

重试 Undo 会返回原回执，修订不推进。准备好的编辑若在保存竞争中落败，则不能 Undo。重新打开修订 3 会将两个增益恢复到 25%；修订 6 中 VST3 为 62.5%，CLAP 为 25%。两种日志模式在这些修订生成的 ZIP 字节完全相同。

<a id="refresh-authorized-plug-in-views-in-another-tool"></a>
### 在另一个 Tool 中更新获授权的插件视图

两套 SDK 的 Project Sync 宿主重放相同的八个已验证 SQLite 检查点。编辑端保持选中 CLAP，同时在授权的后台视图中读取 VST3 从 25% 变到 62.5%、以及 Undo 回到 25% 的结果。另一个 Tool 只接收 VST3 视图。增益值与试验中观测到的原生状态标识相对应。

```mermaid
flowchart LR
  Commit["Committed change / Undo"] --> Notice["Notice · subscription and revision"]
  Notice --> Editor["Editor · CLAP selected, VST3 view refreshed"]
  Notice --> Watcher["Watcher · authorized VST3 view"]
  Revoke["Narrow editor grant"] --> Score["New subscription · score title only"]
```

通知携带订阅 ID 和修订。Tool 收到通知后读取自己的授权视图。遭拒的写入不会发送新通知。编辑端的读取范围改为仅 Score 标题后，旧订阅无法读取或轮询。发给旧订阅的延迟响应和重复通知也不会替换当前视图。这是在参考进程内重放原生状态检查点，无需新增持久化字段。

<a id="replay-the-parameter-views-through-vst3"></a>
### 通过 VST3 重放参数视图

按[原生构建步骤](#verify-the-native-project-sync-binding)构建 Windows Project Sync 探针以及启用 `OSTF_TOOLS_PROFILE_FIXTURE` 的 VST3 模块。将路径分别赋给 `$SyncProbe` 和 `$SyncFixture`。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain --vst3-sync $SyncProbe $SyncFixture
```

每套 SDK 导出八对视图，由两个运行中的原生 VST3 Tool 测试实例重放。核对视图字节、旧修订响应和范围缩小前排队的通知。重复通知和保存遭拒均无额外读取。独立 DAW 试验尚未执行。

<a id="read-a-typed-parameter-catalog"></a>
### 读取有类型的参数目录

读取一个主机授权的参数目录修订 1(最多为65,536 UTF-8字节)以显示一个控制. 使用参数ID来选择 。 名称和选择标签可能重复。 仅用读取权限显示当前值 。 书写、自动化和调制是独立的赠款。

SDK验证结构和域. ▁在显示值前,▁请检查返回的实例和产品与发现和项目, 并对照当前请求进行修改 。 拒绝的管道答复(`null`)与有效的空参数列表不同。 ▁必须丢弃不匹配的回复 。 ▁在提议编辑前重读. SDK 1.x保留了现有的签名和诊断. 不需要移徙。

- 日本语 — 检查实例 ID 和产品,▁即使有多个实例共享一个产品 。 ▁未读权限而隐藏值 。
- Español — (原始内容存档于2018-10-25) (英语). Compruebe la Instancia y el producto aunque haya varias copias. (原始内容存档于2018-10-21). Ocute el valor sin permiso de lectura.
- 简体中文 — 类似商品的同种商品的例子,帮派核心的例子ID . .

创建类型脚本后, 运行 `python tools/check_selected_velocity.py --operation catalog`. 122对相配的Windows x64案例包括三种类型,全部16个访问组合,身份错配和UTF-8边界. ▁下面的图仍然描述了数字适配符. 布尔和选择范围来自固定装置。

同一原生重放让 JavaScript 与 Python 在 Apply 前后及 Undo 后读取增益目录。适配器分别从 VST3 的归一化值和 CLAP 的线性增益比换算为客户端看到的百分比。

```mermaid
flowchart LR
  VST["VST3 · normalized"] --> Catalog["Authorized gain · percent"]
  CLAP["CLAP · ratio"] --> Catalog
  Catalog --> Tool["Tool · domain, permission and current value"]
```

两套解析器还使用共享用例验证布尔与选项条目。原生重放覆盖即时数字增益编辑，不公开自动化或调制授权。 [目录契约](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [SDK API](../../../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

<a id="check-a-live-vst3-auxiliary-input"></a>
## 检查实际的 VST3 辅助输入

Windows 加载器在新实例中还原已保存的组件状态后查询实际的 VST3 总线。该样例提供索引 0 的单声道主输入和索引 1 的单声道辅助输入。参考适配器使用类 ID、总线角色、索引和实际声道数。两条总线显示相同的名称。到 `vst3-input.1` 的映射由此参考适配器定义。

两套 SDK 验证保存的单声道检测连接，对立体声源报告声道数不匹配，并拒绝将主输入作为目标。独立的原生音频块对应用辅助信号后的四个采样值进行比较。原始增益样例也运行了现有的单声道参数测试。

按 [C++ 构建指示](../../../sdk/cpp/README.md#windows-native-module-smoke-test)构建目标，再构建 TypeScript SDK，并使用三个编译产物运行比较。

```console
cmake --build BUILD_DIR --config Release --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture ostf_vst3_gain_fixture
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_PROBE VST3_SIDECHAIN_MODULE VST3_GAIN_MODULE
```

<a id="check-an-au-auxiliary-input"></a>
## 检查 AU 的辅助输入

AUv3 参考变体声明两个输入总线，并在恢复保存的状态后读取实际索引和声道数。此样例的宿主使用输入 0 接收主音频，将输入 1 映射到保存的检测端口。适配器把此映射提供给 SDK。 [Apple 的输入总线数组](https://developer.apple.com/documentation/audiotoolbox/auaudiounitbusarray?language=objc)

macOS 比较检查单声道检测绑定，并拒绝立体声源或主输入 ID。连接匹配时，宿主沿保存的素材绑定分别从主信号和检测信号的 WAV 读取四个采样。两个区域的源起始帧不同，截取范围之外还有采样。宿主仅将截取的采样发送到 AU，并比较四个输出采样。运行前请构建探针和 TypeScript SDK。

```console
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o au-probe
npm --prefix sdk/typescript run build
python3 examples/sdk/tools-editing/check_au_sidechain_binding.py ./au-probe
```

添加 `--evidence-directory AU_EVIDENCE` 即可保存打开的 OSTFP、单声道 Float32 PCM 和路由观测。离线验证器重新打开项目，检查保存的设备状态及检测绑定，并比较两路截取输入和捕获音频的哈希。此验证针对参考样例。观测记录包含宿主所使用的端口。

```console
python3 examples/sdk/tools-editing/check_au_sidechain_evidence.py AU_EVIDENCE
```

要检查独立宿主，请针对导出的参考样例运行以下命令。适配器接收 `reopen`、输入 OSTFP 的路径、PCM 和观测的输出路径，以及保存的声道和设备 ID。适配器以只读方式打开 OSTFP，然后写入两个输出文件。验证器保存宿主凭据，之后可以从保存的文件重新验证。

```console
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --host-name "AU reference host" --host-build BUILD_ID --host-adapter python3 examples/sdk/tools-editing/au_sidechain_reference_adapter.py ./au-probe
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --verify
```

同一命令也接受 DAW 适配器。适配器提供从该 DAW 实际观察到的输入和捕获的 PCM。凭据记录与此参考样例相符的结果。

保存增益对比在 TypeScript 和 Python 中暂存相同修改。检测信号降低约 6.02 dB 后振幅减半。测试比较 ZIP 成员，并在新的 AU 实例中分别重新打开修改后的归档和原始归档。插件状态和两个 WAV 截取范围的字节保持一致。

```console
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py ./au-probe AU_EVIDENCE AU_GAIN_EDIT
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py AU_EVIDENCE AU_GAIN_EDIT --verify
```

离线命令比较 TypeScript 和 Python 的归档，核对 Production 和 Manifest 的确切修改，以及两份 PCM 捕获和源标识。它使用原始参考成果物和保存的编辑目录。

<a id="check-typed-proposals-before-dispatch"></a>
## 向插件发送前验证有类型的提案

构建 JavaScript SDK，并安装本地 Python SDK 或将 `PYTHONPATH` 设置为 `sdk/python/src` 的绝对路径。在仓库根目录运行 `python examples/sdk/tools-editing/test_typed_parameter_gate.py`。两套 SDK 检查 23 条即时提案和 26 条按块自动化提案。覆盖数字、布尔、选项、目标不符、授权被撤销或缺失、旧修订、单位不符以及当前值已变更。

宿主直接构造请求时，修订号必须是数值 1。两个 SDK 都会对布尔修订号返回 `invalid-proposal`。

```mermaid
flowchart LR
  Tool["Tool proposal"] --> Gate["Host · check IDs, grants, revisions and values"]
  Catalog["Current authorized catalog"] --> Gate
  Gate --> Checked["checked · wait for confirmation"]
  Gate --> Rejected["Rejected · skip dispatch"]
```

共享测试比较发送给原生模块前的验证结果。[Windows VST3 和 CLAP 重放](#compare-the-live-vst3-and-clap-gain-controls)将两套 SDK 的相同提案直接交给 `ReferenceParameterHost.typed_proposal`。宿主按实机状态构建授权目录，核对当前值后才写入，两个格式走同一 Undo 路径。未公开 ID、错误单位、撤销授权及过期请求均遭拒。两种增益均从 37.5% 改为 25%。随后 CLAP 在应用时拒绝 Float32 无法精确表示的 25.5%，保留上一次改动的增益、修订与状态字节，Undo 仍能恢复到 37.5%。 [提案草案](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference)

确认编辑时可将可选的 `request_id` 与提案字节一起传入。参考宿主顺序处理目录读取、Apply 和 Undo。测试暂停首次写入并同时发送两个请求：相同重试取得原结果，内容不同则冲突。丢失响应后用相同 ID 和字节可恢复原应用结果与修订，即使已 Undo 也不会重写。相同 ID 的字节不同时返回 `request-id-conflict`，权限撤销后先返回 `denied`，不公开回执。成功回执在会话内保存在内存中。

宿主可为各客户端发放独立的 `caller_scope`。客户端提供请求 ID，受信任宿主传递本地范围句柄并执行双方都已授权的操作。相同 ID 可在不同范围独立使用。撤销一个范围会阻止访问它的目录和回执，另一个范围继续有效。默认范围用于宿主本地调用。

`ParameterAttachment` 将调用范围绑定到已有的 Project Sync 订阅。断开会关闭两条路径。订阅换成仅 Score 视图或关闭工程时，旧参数路径也会失效。重新连接启用新范围与独立回执。此处验证访问的有效期，参数修订和已保存的 Project Sync 视图由其他测试覆盖。

<a id="saved-typed-parameter"></a>
<a id="save-a-typed-parameter-edit-and-publish-the-committed-view"></a>
## 保存有类型的参数编辑并发布已提交的视图

使用 Windows 上的 VST3 和 CLAP 增益测试模块运行[参数编辑保存验证器](../../../../../../examples/sdk/tools-editing/check_saved_typed_parameter.py)。参考宿主保留一个运行中的设备和一个更新前须核对修订的 OSTFP 检查点。它读取并暂存原生状态，准备 Undo，保存 ZIP，然后发布对应的 Project Sync 修订。观察者从已保存的状态记录读取新增益。另一个设备保持 25%。Undo 逐字节恢复原始 ZIP。预览、单位错误、过期请求和重试获取已有回执均不会产生新修订。

```mermaid
flowchart LR
    Apply["Typed Apply or Undo"] --> Native["Live gain and native state"]
    Native --> Save["Commit OSTFP checkpoint"]
    Save --> Notice["Project Sync notice"]
    Notice --> Watcher["Second client reads the saved gain"]
```

从仓库根目录运行。根据 [Windows 构建说明](../../../sdk/cpp/README.md#windows-native-module-smoke-test)构建当前的 VST3 加载器和测试模块，并将路径设为 `$VstHost` 和 `$VstGain`。检查程序使用 `--fixture --parameter-session` 启动加载器。将上面构建的 CLAP 测试宿主与增益模块设为 `$ClapHost` 和 `$ClapGain`。

```powershell
python examples/sdk/tools-editing/check_saved_typed_parameter.py $VstHost $VstGain $ClapHost $ClapGain
```

在准备保存有类型的参数编辑时，验证器还通过另一个 SQLite 进程提交涉及两个设备的竞争编辑。落败的编辑会恢复实机的增益和原生状态字节，保留胜出的检查点，不创建 Apply 回执、Undo 记录或通知。监视方继续读取上一次发布的修订，直到宿主协调处理竞争保存。

重新加载胜出的检查点后，活动设备恢复到已保存的 37.5%，并且仅发布一次修订 4。另一个设备保持已保存的 50%。新提案可应用为修订 5。Undo 发布修订 6，并逐字节恢复胜出的 ZIP。参考宿主能够重新加载紧接的下一条保存修订。若错过多条修订，则需要重新打开工程。

验证器会在一次保存提交前中断操作，并在另一次保存提交后丢弃响应。第一种情况下恢复设备原有状态，不发通知，也不创建 Undo 记录。第二种情况下，宿主按完全匹配的基础修订、ZIP 标识和操作 ID 读取回执。宿主返回已提交的修订并只发布一次视图，无须再次写入 SQLite 或设备。

Undo 的保存响应丢失时也执行相同的回执检查。另一个进程可以获取 Undo 的修订，原来的 Apply 回执仍可读取。恢复后的 ZIP 只发布一次。

如果在恢复丢失的响应前，另一个进程保存了更新的检查点，旧回执保留在历史中。宿主保留较新的 ZIP，恢复设备先前的状态，也不会发布已被替代的修订。继续编辑前需要重新打开工程。

验证器在新的原生插件进程中打开最新的 SQLite 检查点，并创建新的 Project Sync 实例。视图修订从 1 开始，保存基准仍为 SQLite 修订 8。旧实例的请求会被拒绝。Apply 和 Undo 分别发布视图修订 2 和 3，并保存 SQLite 修订 9 和 10。Undo 逐字节恢复重新打开时的 ZIP。

验证器导出 SQLite 检查点中的 ZIP，由 JavaScript Project Sync 重放。Python 实机运行和 JavaScript 重放在 Apply、Undo、失败、保存被替代及新会话各阶段的 ZIP 标识、可见增益、修订号和通知投递均一致。

传入 `--vst3-sync $SyncProbe $SyncFixture`，可用两个运行中的 VST3 Tool 重放两种语言实现生成的原始视图字节。原生验证器检查全部 17 个阶段。重新打开后替换两条订阅，并拒绝旧订阅延迟发来的通知和低于所请求修订的响应。编辑遭拒或通知重复时不会额外读取视图。 [构建验证器](#replay-the-parameter-views-through-vst3)

<a id="save-both-devices-in-one-ostfp"></a>
<a id="save-both-devices-in-one-ostfp-checkpoint"></a>
### 将两个设备保存在同一个 OSTFP 检查点

上面的命令会在同一个工程中打开 VST3 和 CLAP。将 VST3 保存为 50% 后，CLAP 仍为 25%。再将 CLAP 保存为 37.5% 后，先前保存的 VST3 状态保持不变。Undo 最近一次 CLAP 编辑会逐字节恢复之前的 ZIP。Score 和 WAV 的字节保持一致，两套 SDK 读取的状态绑定相同。重新打开后，同步修订从 1 开始，下次保存继续推进 SQLite 的保存修订。

```mermaid
flowchart LR
    A["Open · VST3 25% / CLAP 25%"] --> B["Save VST3 · 50% / 25%"]
    B --> C["Save CLAP · 50% / 37.5%"]
    C --> D["Undo CLAP · restore preceding ZIP"]
    D --> E["Reopen · VST3 50% / CLAP 25%"]
```

验证器还会在同一轨道中插入同一款 VST3 的两个实例，使用通道和设备 ID 区分。撤销第二个实例上的编辑时，逐字节恢复之前的 ZIP，并保留第一个实例的已保存值。两套 SDK 分别解析两个绑定。如果两个运行中的实例指向同一个已保存的设备绑定，宿主会在修改前拒绝操作。

<a id="reload-an-external-multi-device-save"></a>
### 重新加载外部进程保存的多个设备状态

验证器通过另一个 Node 进程保存下一版 OSTFP。重新加载时，先恢复第一个设备，再让第二个设备拒绝其保存状态。宿主将两个设备回滚至加载前的状态，继续使用原来的 Project Sync 视图。重试并成功恢复两个设备后，只发布一次修订。之后进行新编辑并 Undo，可逐字节恢复外部进程保存的 ZIP。

验证器还会在两次原生状态恢复之间，让另一个 Node 进程提交更新的 ZIP。宿主丢弃已经过期的重新加载，将设备恢复至原状态，并保留原先的同步视图。由于会话错过了两条保存修订，需要以新的 Project Sync 标识重新打开最新 ZIP。新编辑以该保存修订为基准，Undo 逐字节恢复胜出的 ZIP。

如果设备也拒绝回滚，宿主会结束当前会话。无论是否订阅 Project Sync，所有已有连接的发现、目录查询、提案、回执查询和 Undo 权限都会失效。已保存的 ZIP 保持不变。重新打开后，在新标识下恢复两个设备，即可继续编辑。

共用的 Python 参考宿主可以应用和撤销布尔及选项编辑。原生适配器转换数值，客户端发送 JSON 布尔值或目录选项 ID，无需单位。Windows 的 VST3 和 CLAP 参考测试通过 JSON 管道验证两种类型的回读、回执重试和撤销。

AUv3 参考测试通过在适配器中映射已知增益值，检验相同的两种离散编辑类型。运行 AU 参数树检查器时，请传入 `--discrete` 和已编译的探针。回放测量两个实例的输出，验证撤销，并在新实例中恢复编辑后的状态。

保存回放使用同一插件产品的两个实例测试布尔和选项编辑。宿主将编辑后的设备状态保存到 OSTFP，经 Project Sync 发布带类型的值，并在新实例中重开两个设备。撤销恢复原始 OSTFP 的字节。另一设备、乐曲文件及源 WAV 的字节在编辑过程中保持不变。

保存回放还会在第一个宿主等待确认时，由第二个宿主提交另一设备的编辑。第一个提案因过期被拒绝，且不留下回执或原生写入。显式同步后，先保存的 OSTFP 与带类型的 Project Sync 视图一致。使用旧修订号撤销时，先保存的归档保持原样。

参考测试还会检查写入原生插件后的保存冲突。如果第二个宿主先保存，原宿主将精确还原插件状态并保留当前的 Project Sync 视图。失败的编辑没有应用回执，也没有可用的撤销记录。显式同步后会载入先保存的状态。

参考测试模拟插件适配器载入已保存状态后报告失败。宿主恢复先前的实时状态并保留已发布的修订。重试成功后会载入已保存状态，并发布一个新修订。

如果原生恢复期间第二次保存超越了正在载入的带类型检查点，参考宿主会恢复之前的实时状态并保留当前 Project Sync 修订。重新打开时，会载入最新保存的归档并在新会话中发布恢复的带类型值。

如果原生恢复与回滚均失败，参考宿主会关闭受影响的工程会话。现有目录和编辑客户端失去访问权限，现有 Project Sync 订阅也无法继续读取。新会话可以载入最后一次提交的 OSTFP。

会话关闭后，之前连接的 JSON 管道客户端会收到空的实例列表和 null 目录。预览、应用、查询回执和撤销均被拒绝。返回值沿用已发布的输出模式。

应用或撤销保存失败可能留下已暂存的原生插件更改。如果原生设备无法回滚，参考宿主会返回 reopen-required，关闭客户端和 Project Sync 的访问，并允许新会话载入最后一次提交的 OSTFP。

在写入原生设备后撤销客户端的写入权限也可能需要回滚。如果回滚失败，同样关闭会话并返回 reopen-required。

对于 VST3 或 CLAP，运行 `check_saved_discrete_parameter.py` 并传入格式、模式（`switch` 或 `choice`）、探针和模块。对于 AUv3，运行 `check_au_parameter_tree.py --saved-discrete` 并传入已编译的 AU 参数树探针。

<a id="apply-and-undo-a-boolean-clap-switch"></a>
## 应用和撤销 CLAP 布尔开关

使用 `BUILD_TESTING=ON` 构建 Portable DSP 的 CLAP 示例。将 `portable_dsp_clap_test` 可执行文件和 `portable_dsp_switch_clap_fixture.clap` 模块传给 `python examples/sdk/tools-editing/check_native_switch.py CLAP_HOST SWITCH_MODULE`。测试开关有独立的 CLAP ID 和状态文件头，并公开原生值为 0 和 1 的阶梯参数。目录向 Tool 公开的是 JSON 布尔值。

```mermaid
flowchart LR
  A["true · pass stereo audio"] -->|Confirm false| B["false · silence"]
  B -->|Undo| C["true · original samples and state bytes"]
  B -->|Save and reopen| D["fresh instance · silence"]
```

两个 SDK 检查同一份提案。宿主在确认后应用。布尔提案中的数字 0、写权限已撤销的提案和过期提案均被拒绝。原生测试在每一步检查每个声道的四个样本。

要在 VST3 中重复同一提案，使用 `-DOSTF_VST3_SWITCH_FIXTURE` 构建 [Windows 测试模块](../../../sdk/cpp/README.md#windows-native-module-smoke-test)，并为输出模块另取文件名。按常规选项构建加载器，然后运行 `python examples/sdk/tools-editing/check_native_switch.py --vst3 VST3_HOST SWITCH_MODULE`。VST3 开关有独立的类 ID、`stepCount: 1` 和专用的状态文件头。加载器检查四个单声道样本。

<a id="apply-and-undo-a-clap-choice"></a>
## 应用和撤销 CLAP 选项

使用 `BUILD_TESTING=ON` 构建 Portable DSP 的 CLAP 示例，然后将 `portable_dsp_clap_test` 和 `portable_dsp_choice_clap_fixture.clap` 传给 `python examples/sdk/tools-editing/check_native_switch.py --clap-choice CLAP_HOST CHOICE_MODULE`。

| 提案 ID | 显示文本 | CLAP 原生值 | 增益 |
|---|---|---:|---:|
| `double-level` | Double | 2 | 200% |
| `muted-level` | Muted | 0 | 0% |
| `unity-level` | Unity | 1 | 100% |

适配器按 ID 查找选项，显示顺序可以不同。两个 SDK 均拒绝将标签 `Double`、未知 ID 或数字 `2` 用作提案值。确认后输出增益翻倍，撤销恢复原始样本和状态字节。测试还应用静音选项，并在新实例中恢复保存的双倍增益。

在 VST3 中，使用 `-DOSTF_VST3_CHOICE_FIXTURE` 构建 [Windows 测试模块](../../../sdk/cpp/README.md#windows-native-module-smoke-test)，并为输出另取文件名。使用重新构建的加载器运行 `python examples/sdk/tools-editing/check_native_switch.py --vst3-choice VST3_HOST CHOICE_MODULE`。VST3 使用归一化位置 `0`、`0.5` 和 `1`，并声明 `stepCount: 2`。同一组提案 ID 分别选择静音、单位增益和双倍增益。

<a id="check-a-block-automation-proposal"></a>
## 核对块内自动化提案

SDK 1.x对照授权的目录和主机发布的块检查一修订一阶或线性坡道提案. 框架抵消额必须严格在内部增加 `[0, frameCount)`. 公羊需要一个明确启用的数字参数. 持续时间为正整数至区块长度. 斜坡在下一个街区可能完成. 主办方追踪各项请求中未完成的事件。

A `checked` ▁结果允许进一步审查。 参考主机需要布尔赠款,单独确认并重新检查访问权限、块身份和交接回话后的目录。 过期或被替换的要约返回 `stale-block`. 已撤消的访问返回 `denied`. 无论是发送音频。 现有的SDK签名和决定不变.

- 日本语 — 重新确认推荐权限,自动控制权限,以及目标块就在语音处理之前.▁主机负责管理横跨块的灯.
- Español — Antes de processar audio se revisan el blogue y los permisos de lectura y automatización.▁中国植物物种信息数据库. 动物摄入量 las spopas tele blogues. 动物摄取量 动物摄出量
- 简体中文 — 处理前重新检查目标块,读取和自动化权限. ▁主机管理横跨街区的坡道.

创建类型脚本后, 运行 `python tools/check_selected_velocity.py --operation block` ▁对已安装的软件包。 配对测试涵盖900个组合的车架位置,区块长度和台阶或坡道持续时间. 地下原声检查覆盖下线下台阶.

共享测试 `python examples/sdk/tools-editing/test_typed_parameter_gate.py` 在两个 SDK 中核对 26 份自动化提案。宿主的四帧处理块允许偏移 0 到 3。示例在第 0 帧设为 25.5%，在第 3 帧设为 50%。接收变更点前会检查项目和目录修订、当前值、块 ID 及明确授予的自动化权限。

| 帧偏移 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 提议增益（%） | 25.5 | 25.5 | 25.5 | 50 |

参考测试拒绝第 4 帧、重复或乱序的偏移、超出参数范围的值以及已过期的块 ID。该测试核对提案验证。 [契约草案](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

CLAP 原生增益测试使用同一套验证。将 `portable_dsp_clap_test` 和 `portable_dsp_gain_clap.clap` 传给 `python examples/sdk/tools-editing/check_native_automation.py CLAP_HOST GAIN_MODULE`。已确认的提案从 100% 开始，第 1 帧设为 50%，第 3 帧设为 25%。探针检查交接时的增益，排入两个原生事件，并返回每个声道的四个样本。

| 采样帧 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 左声道输出 | 1 | 0.5 | 0.5 | 0.25 |
| 右声道输出 | −1 | −0.5 | −0.5 | −0.25 |

测试还确认预览、已撤销的授权和使用过的块 ID 不会触发额外渲染。探针会拒绝与当前值不符的预期增益。

对于 VST3，使用 `-DOSTF_VST3_AUTOMATION_FIXTURE` 构建 [Windows 测试模块](../../../sdk/cpp/README.md#windows-native-module-smoke-test)，另取输出文件名。重新构建加载器并运行 `python examples/sdk/tools-editing/check_native_automation.py --vst3 VST3_HOST GAIN_MODULE`。模块在一个 VST3 参数队列中接收两个点。单声道输出与 CLAP 左声道一致。若第二个点越界，探针会保留原有样本和增益。

<a id="render-a-saved-device-automation-lane"></a>
## 渲染已保存的设备自动化轨道

将上面的两个测试模块传给 `python examples/sdk/tools-editing/check_saved_automation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE`。测试生成包含原始原生状态字节和两条 Production 阶梯轨道的 OSTFP。每条轨道使用原生参数 ID。VST3 的归一化上限对应 100% 增益，CLAP 的上限对应 200%。保存的归一化值不同，但提交的增益提案相同。

在 48 kHz、24,000 PPQ 下，生成的 Score 在源 Tick 2 从 120 BPM 变为 240 BPM。两个 SDK 重新打开包，计算已保存的增益点，并比较舍入前后的帧位置。四帧处理块从样本 0 开始。

| 源 Tick | 0 | 1 | 4 | 6 |
|---|---:|---:|---:|---:|
| 绝对采样帧 | 0 | 1 | 3 | 4 |
| 在此块中的作用 | 初始增益 | 50% | 25% | 下一个块 |

两个原生模块在第一个块的每一帧产生相同增益。另一条已保存的轨道中，精确位置 2 和 2.5 舍入后重合。参考实现会在应用前拒绝这条轨道。该测试覆盖在绝对采样帧 0 有明确初值的数值阶梯轨道。 [契约草案](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

两个 SDK 还会比较后续处理块的计划。各块承接起点之前最后一个增益，并用块内各点减去块的绝对起点来计算偏移。恰好位于起点的变更使用偏移 0。没有变更点的块保持原增益，无需提案。

| 绝对起始帧 | 开始前的增益（%） | 块内变更（偏移 → 增益%） |
|---:|---:|---|
| 0 | 100 | 1 → 50, 3 → 25 |
| 1 | 100 | 0 → 50, 2 → 25, 3 → 0 |
| 2 | 50 | 1 → 25, 2 → 0 |
| 4 | 25 | 0 → 0 |
| 5 | 0 | 无 |
| 8 | 0 | 无 |

每种格式都在同一个实例中渲染从 0、4 和 8 开始的相邻处理块。探针比较每个块开始前实际承接的增益。绝对第 4 帧的变更使第二个块从首个样本起静音。第三个块没有事件，保持静音。

| 绝对起始帧 | VST3 单声道 / CLAP 左声道输出 | 最终增益（%） |
|---:|---|---:|
| 0 | 1, 0.5, 0.5, 0.25 | 25 |
| 4 | 0, 0, 0, 0 | 0 |
| 8 | 0, 0, 0, 0 | 0 |

如果第二个块错误地声明当前增益为 100%，两个探针都会在渲染完第一个块后拒绝第二个块。

同一测试会跳转至绝对采样帧 2。准备实例打开已保存的原生状态，将轨道中保持的增益设为 50%，并捕获准备好的状态。播放实例在处理前恢复该状态。VST3 单声道和 CLAP 左声道输出均为 `0.5, 0.25, 0, 0`。未准备的实例、原始 100% 状态以及另一种格式的状态都会在渲染跳转后的块之前被拒绝。参考测试准备的是一个不依赖信号历史的增益控制。有信号历史的效果器需要各自可复现的跳转准备流程。

<a id="edit-and-undo-a-saved-device-automation-point"></a>
## 修改和撤销已保存的设备自动化点

使用 `-DOSTF_VST3_AUTOMATION_FIXTURE` 构建上面的 VST3 测试模块，然后运行 `python examples/sdk/tools-editing/check_saved_automation_edit.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE`。两套 SDK 都会在 VST3 设备的阶梯自动化轨道上，准备将 Source Tick 4 的归一化值从 0.25 改为 0.125。测试会重新打开两个包，逐字节比对未改动的成员，并确认 VST3 的音频增益为 12.5%，CLAP 保持原来的 25%。

```mermaid
flowchart LR
  Original["OSTFP · VST3 point 0.25"] --> Staged["Stage point 0.125 · update digest"]
  Staged --> Saved["Host commits · reopen revision 2"]
  Saved --> Undo["Fresh process · Undo restores original ZIP"]
```

宿主在原始修订仍有效时才提交 SQLite 保存。重新打开检查点后，Undo 会逐字节恢复原始 ZIP，并将 VST3 增益恢复到 25%。 [API 契约](../../../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

TypeScript 与 Python 协商同一项保存编辑，并编码同一提案。宿主在准备变更前核对授权轨道与 Tick、基础修订、ZIP 摘要和该点的原值，确认时再次核对授权。示例验证候选变更准备后撤销权限，以及确认前竞争的 CLAP 轨道保存胜出的情况。落败提案没有保存回执，也无法 Undo。 [协商操作](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

<a id="insert-a-saved-device-automation-point"></a>
## 向已保存的设备自动化中插入点

同一验证器在 VST3 轨道的 Source Tick 2 插入 0.125。两套 SDK 生成相同的测试 ZIP。VST3 在采样帧 2 的增益从 0.5 变为 0.125，CLAP 输出保持不变。Undo 恢复初始 ZIP 与声音。如果独立的 CLAP 编辑先保存，宿主会拒绝旧 ZIP，改在胜出的 ZIP 中插入点，并允许在保留另一条轨道变更的情况下撤销插入。

[SDK API](../../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

<a id="remove-a-saved-device-automation-point"></a>
## 删除已保存的设备自动化点

[自动化验证器](../../../../../../examples/sdk/tools-editing/check_saved_automation_edit.py)删除 Source Tick 1 处的点。VST3 和 CLAP 在采样帧 1、2 延续此前的增益，并在帧 3 应用已有的点。另一条轨道和无关的 ZIP 成员保留原始字节。验证器还在单独用例中删除起始点和尾部点，检查无法解析基准值的情况，并确认拒绝删除仅剩的最后一个点。

宿主使用已保存的 Undo 恢复原始 ZIP 字节与 VST3 音频。 [SDK API](../../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="request-an-insertion-at-an-empty-source-tick"></a>
### 请求在空闲的 Source Tick 插入点

Tool 协商 `insert-saved-device-automation-point`，使用宿主功能 `saved-automation-insert` 和 `edit-transaction`。针对已审阅的轨道、Source Tick、ZIP 哈希与修订，提交 `before: null` 和归一化的 `after`。验证器比较两套 SDK 的编码，并测试预览、撤销授权、Apply 和精确 Undo。如果准备完成后另一次保存占用了同一 Tick，该提案会落败且没有 Undo。针对该位置重新提案时，返回 `occupied-point`。

使用重新构建的 Windows 配置文件测试模块时，传入 `--vst3-tool $VstHost $VstFixture`，通过共用 VST3 提案接口请求插入。响应字节与两套 SDK 的编码一致。Tool 会拒绝其他轨道或数值型 `before`。宿主通过自身检查后才应用并保存提案。

Project Sync 重放检查 13 个检查点。VST3 观察方在空闲 Tick 读到 `null`，插入后读到 `0.125`，Undo 后再次读到 `null`。竞争插入胜出后，观察方读到 `0.375`。CLAP 编辑端保留原有选区并在后台读取获授权的值。预览和遭拒的提案均保留上次发布的修订。使用 `--vst3-sync` 可让两个运行中的 VST3 Tool 精确重放两套 SDK 的限定视图。

<a id="request-removal-of-a-saved-device-point"></a>
### 请求删除已保存的设备自动化点

参考 VST3 Tool 声明 `remove-saved-device-automation-point`，返回已审阅的归一化 `before` 和 `after: null`。如果在删除提交前，竞争保存将该点从 0.5 改为 0.75，宿主保留 0.75 并拒绝旧提案。重新审阅后可以提交删除，Undo 会逐字节恢复竞争中胜出的 ZIP。

<a id="sync-removal-of-a-saved-device-point"></a>
<a id="synchronize-removal-and-undo"></a>
### 同步删除和 Undo

在上面的保存编辑命令中同时传入 `--vst3-tool` 和 `--vst3-sync`，两个运行中的 VST3 Tool 会重放每套 SDK 的 12 个检查点。已保存的删除显示为 `null`，Undo 恢复自动化点，胜出的竞争编辑显示为 `0.75`。CLAP 编辑端保留选区。预览、撤销权限、过期或冲突的提案，以及删除最后一个点遭拒，均不会增加视图读取。

<a id="request-a-saved-point-edit-from-vst3"></a>
## 通过 VST3 请求编辑已保存的自动化点

在 Windows 上，将 `--vst3-tool TOOL_LOADER TOOL_FIXTURE` 追加到保存编辑命令。按 [VST3 加载器和配置文件测试模块的构建说明](#run-the-windows-vst3-comparison) 操作。宿主发现操作并发送工程、修订、摘要、轨道、Tick 和当前值。运行中的 VST3 测试模块提议将当前值减半，返回字节与两套 SDK 编码的提案一致。

宿主核对 Tool 返回的上下文，再用原生响应验证授权、保存、音频和 Undo。测试模块拒绝 CLAP 轨道，宿主拒绝基础修订被替换的响应。只有宿主能写入 ZIP。

同一命令还会测试竞争的 CLAP 保存完成后，重新请求 VST3 提案。宿主丢弃旧提案，并用当前修订与 ZIP 摘要获取新提案。

| 保存修订 | 已保存的变更 | VST3 增益 | CLAP 增益 |
|---:|---|---:|---:|
| 1 | 打开工程 | 25% | 25% |
| 2 | 竞争的 CLAP 编辑先保存 | 25% | 12.5% |
| 3 | 确认新的 VST3 提案 | 12.5% | 12.5% |
| 4 | 撤销 VST3 编辑 | 25% | 12.5% |
| 5 | 确认 Undo 后的新 VST3 提案 | 12.5% | 12.5% |

修订 4 逐字节恢复修订 2 的 ZIP。即使 ZIP 摘要一致，在修订 2 发出的提案仍然已经过期。验证器使用实际模块确认保留 CLAP 音频，并比较两套 SDK 中授权范围内的 Project Sync 视图。

<a id="sync-saved-automation-after-commit"></a>
## 保存提交后同步自动化

SDK 1.x支持在支持的OSTFP中每编辑一个数字设备步骤点,并配有一个制作会话伴奏. 以ID方式解决车道问题,并使用非负式安全整数"源头滴答". 只在空勾选时插入。 仅替换或去除已存在的点。 数值从0到1不等。 ▁删除最后一点被拒绝 。 ▁删除了第一个点后,下一个点之前的基线就未解决了.

编剧们还原候选字节. ▁他们拒绝一个僵硬的ZIP身份,在不变的替换上保留了原来的字节. 参考主机检查保存的修订版, 即使是在精确的 Undo 之后 。 ▁只有布尔 `true` (c) 证实一项储蓄或许可。 提供字符串或数字的主机必须经过明显的布尔值 。 SDK签名不变.

- 日本语 — 添加是空的, 更改的,▁或者删除的, 取决于已有的分数 。 使用假值来批准和写入权限 。▁即使您用 Undo 返回到原始内容,▁您也不能重用旧建议 。
- Español — 插入 en un▁chick libre y cambie o borre un punto existent. 添加 en libure 和 combie o bourre unpunto sistente , 输入 lible 和 o bunto 活化 。 使用布尔诺斯参数确认和自定义。 (原始内容存档于2018-09-21). Tras deshacer debe renovar la propuesta.
- 简体中文 — 仅在空勾点插入。 ▁只更新或删除已存在的点 。 ▁确认和许可值必须是布尔值 。 ▁在 Undo 后提交新提案 。

创建类型脚本后, 运行 `python tools/check_selected_velocity.py --operation points` 用于安装的轮子和 npm 包。 测试比较了所有三个编辑的完整 ZIP 字节,拒绝非boole 赠款,重开 SQLite 并检查精确的 Undo 。 ▁它使用不透明的固定状态. ▁下面的本地检查分别衡量音频和通知。

同一编辑重放会把 SQLite 中已提交的检查点载入两套 SDK 的 Project Sync 宿主。编辑端保留 CLAP 选区，同时在后台视图中更新 VST3 在 Source Tick 4 的点。

| 检查点 | VST3 观察端的值 | 编辑端的读取范围 | 通知的修订 |
|---|---:|---|---|
| 打开、预览和编辑遭拒 | 0.25 | 两条轨道 | 无 |
| 编辑已提交 | 0.125 | 两条轨道 | 2 |
| 缩小范围并拒绝过期请求 | 0.125 | Score 标题 | 无 |
| Undo 已提交 | 0.25 | Score 标题 | 3 |

另一项重放确认，胜出的 CLAP 编辑只发送一次通知，竞争失败的 VST3 编辑不另发通知。过期响应、已停用的订阅 ID 和重复通知都会被拒绝。测试中的 SDK 宿主和客户端在参考进程中运行。

在 Windows 上，将 `--vst3-sync SYNC_HOST SYNC_FIXTURE` 追加到保存编辑命令。构建 [Project Sync ABI 探针和配置文件测试模块](#verify-the-native-project-sync-binding)。探针使用两个运行中的 VST3 Tool，重放每套 SDK 的两条七阶段跟踪记录。它会核对视图的精确字节、每次刷新对应的修订、缩小范围后旧来源已撤销，以及延迟修订响应遭拒。在保存竞争记录中，落败的保存和 Undo 后的过期重试均不会触发快照读取，每个新提交的修订会触发读取。

用下面的命令同时执行两项原生检查。将各次构建得到的可执行文件与模块路径赋给相应的 PowerShell 变量。

```powershell
python examples/sdk/tools-editing/check_saved_automation_edit.py $VstHost $VstAutomation $ClapHost $ClapGain `
  --vst3-tool $ToolLoader $ToolFixture --vst3-sync $SyncHost $SyncFixture
```

<a id="compare-score-edits"></a>
## 比较 Score 编辑结果

<a id="score-workspace--python-cli-preview"></a>
### 分数工作空间 ^ Python CLI 预览

▁在干净的 Python 中安装开发轮 3.11+ 环境. ▁以下内容: PowerShell 示例使用包含一个支持的 Core 的新目录 6.0.0 名为文件 `song.ostf`. 准备 `velocity.json` 与拟议变动合并. ▁这个例子假设命名的音符目前有速度 100. 使用实际 IDs 和价值从你的分数。

```json
[{"noteId":"lite.note.2.1","before":100,"after":90}]
```

```powershell
$opened = ostf-score-edit init edits.sqlite song.ostf | ConvertFrom-Json
$editArgs = @('edits.sqlite', 'edit-note-velocity', 'velocity.json',
              '--track', 'lite.melody', '--clip', 'lite.clip.2', '--note', 'lite.note.2.1',
              '--base', $opened.base)
$review = ostf-score-edit preview @editArgs | ConvertFrom-Json
$review | ConvertTo-Json -Depth 8
```

检查过之后 IDs,在数值和候选摘要前后,运行下一个命令来保存,导出并恢复原始.

```powershell
$saved = ostf-score-edit apply @editArgs --approve $review.approval | ConvertFrom-Json
ostf-score-edit export edits.sqlite changed.ostf --base $saved.base
$restored = ostf-score-edit undo edits.sqlite --base $saved.base | ConvertFrom-Json
ostf-score-edit export edits.sqlite restored.ostf --base $restored.base
```

| 央视舞台 | Revision | Velocity | 撤销可用文件 |
|---|---:|---:|---|
| 打开并预览 | 1 | 100 | No |
| 应用和重开 | 2 | 90 | Yes |
| 撤消并重开 | 3 | 100 | No |

- 日本语 — ▁在开发的 Python CLI 中,保存到 SQLite 用于工作而不修改原作. pply▁只修改拟议提案,甚至重开后将上一个还原为原作字节列.▁即使原作在导入后被单独更改,也不会在工作版本中反映出来.
- Español — (原始内容存档于2018-10-21) (英语). La CLI preliminar de Python guarda una copia en SQLite. 修正 propuesta antes de aplicarla.▁中国植物物种信息数据库. Al volver a brir puede deshacer el último cambio y recuperar los 字节原生. (原始内容存档于2013-10-12). La Copia es independente del archivo interminado.
- 简体中文 — 开发的Python CLI在SQLite中存储了工作副本. 申请前审查。 重新开放后,▁您可以取消最新的更改 。

[命令参考和限制](../../../sdk/python/README.md#score-workspace--python-cli-preview) · [独立使用方](../../../../../../examples/sdk/tools-editing/check_save_contract.py)

Run `python tools/check_selected_velocity.py --operation save` ▁从寄存器根来构建并安装轮子并运行实际命令. 6个Windows x64案件涵盖Core和只得分的OSTFP中的速度,分数和分数. 每一场比赛都有两名编剧,并验证了▁stale 拒绝,重新打开的内容和字节准确的Undo. 速度大小写还模拟失败的 SQLite 写入 。 已公布的1.1.27轮和JavaScript参考主机不提供这个CLI.

<a id="adding-scales--stable-sdk-1x-contract"></a>
### · 稳定的SDK 1.x合同

使用修订版 1 `edit-scale` 与 `harmony-range` 以时间缩放方式添加
现有和弦。 密码 [Python](../../../sdk/python/README.md#scale-additions)
和 [TypeScript](../../../sdk/typescript/README.md#scale-additions) 软件包根
封面支持了核心5.4.0和6.0.0分和只得分的OSTFP项目.
现有的公开名称和返回类型暂存。

480到960,从470开始的和弦
以500为结束出现在上下文中。 ▁以下建议增加了一个未成年人。
完全选择。 以480为终止或以960为起始的现有比额表
仍无动于衷。

```json
[{"id":"profile.scale","start":480,"duration":480,"tonic":{"step":"A","alter":0},"intervals":[0,2,3,5,7,8,10]}]
```

| Step | 结果 |
| --- | --- |
| 读取和编码 | 返回 PPQ,半开行范围并按保存顺序相交的和弦和分级布置. |
| Parse | 需要一个非空阵列, 唯一 IDs,在幅度内的组成部分勾和正持续时间. 通心粉为A-G并有整数改变−2 改为: 2. 间距是不同的整数 0–11 包括 0. |
| Stage | ▁请检查access-date=中的日期值 (帮助) 现场审校和所有现存的尺度布置. 相接间隔是允许的. 单打重合拒绝批次 。 |
| Write | ▁请检查date=中的日期值 (帮助) IDs. ▁按提案顺序附加, 保留已有的分数符号. ▁主机在承诺和撤销前再次检查新鲜度 。 |

使用从字母或数字开始的 1–128 ASCII 字符的新ID,
之后是字母、数字或 `._:-`. ▁现在保留已有的作家 `id`
字段,包括整个分数的引用,跳过不透明
`extensions` 载荷。 ▁一个相互矛盾的ID需要一个新的建议.
用途 `SDK.INVALID_ARGUMENT` 诊断无效范围或修正,
`SDK.INVALID_STRUCTURE` 无效位置、重叠或ID冲突,
`SDK.STALE_ARTIFACT` 用于修改的修订版或源,以及 `SDK.RESOURCE_LIMIT`
▁当上下文或提议超过65,536 UTF-8字节时。

▁本合同涵盖额外合同。 替换、删除、关键更改、
附属单证、运输和 DAW 存储有单独的瞄准镜。
现行比较图适用,因为交易流量没有变化.

- 日文按保存顺序读取指定范围及加权代码和比例尺.▁在示例中,▁在小节中从 480 勾选到 960 勾选后加入一个比例尺。▁您可以分享现有各节之间的边界。▁如果一个勾选被重叠,▁或者指定了使用的ID, 则会立即被拒绝 。
- 西班牙语 法语 法语 西班牙语 西班牙语 葡萄牙语 法语 葡萄牙语 西班牙语 德语 西班牙语 阿拉伯语 西班牙语 英语 西班牙语 语言 西班牙语 俄语 西班牙语 语法 西班牙语 拉丁语 西班牙语 西班牙语 西班牙语. 死神之门 480 拥有 el 960罪孽深重. 承认联系人 极地主. 松开相机 ID (原始内容存档于2018-10-12). occupado rechaza el lade.
- 以保存顺序读取相重叠的和弦和比例尺 。 ▁这个例子增加了一个天生未成年人,从tick 480到960独家.

 [已安装的 SDK 检查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51268778704) 与Python 3.12和Node 22.13.1相接而来,传入了Windows Server 2022和Ubuntu 24.04. Windows x64也通过了单独的VST3参考比较.

运行 [Python 消费者](../../../../../../examples/sdk/tools-editing/check_scale_contract.py) 和 [节点消费者](../../../../../../examples/sdk/tools-editing/scale-contract.mjs)
▁对正包装的 SDKs.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation scale
```

<a id="selected-note-velocity--stable-sdk-1x-contract"></a>
### · 稳定的SDK 1.x合同

用途 `edit-note-velocity` 订正1改为: `note-selection` 柔和的和弦没有
移动笔记。 ▁本合同涵盖 [Python](../../../sdk/python/README.md#selected-velocity)
和 [TypeScript](../../../sdk/typescript/README.md#selected-velocity) 软件包根用于
支持的5.4.0或6.0.0 中一个音轨和剪接的直接音符 核心和只得分
OSTFP投入. ▁它保留了现有的函数草案名称。 ▁可选工具
运输、压缩和取回分辨率、多片段、外部依赖性和
▁各别 DAW其持久性和 " 撤销 " 执行有单独的范畴。

| 投入或行动 | 结果 |
| --- | --- |
| 选择唯一 IDs 任何顺序 | ▁主机按剪接顺序发送笔记. 提案可以改变一个子集。 |
| `[{"noteId":"n1","before":60,"after":70},{"noteId":"n2","before":null,"after":50}]` | 将60改为70,仅在n2没有攻击速度的情况下再加50. |
| ▁未改变的数值,包括 `6.00e1` → 60 | 保留原数字拼法. ▁一个完全不变的建议不会创建主机"Undo"条目. |
| 缺少或模糊的音轨或剪贴板 | `SDK.UNRESOLVED_RESOURCE` |
| 空或重复选择, 未知选中的注释, 更改外部选择或空编辑 | `SDK.INVALID_ARGUMENT` |
| 速度或不匹配的归档身份 | `SDK.STALE_ARTIFACT` |
| 重复建议 ID、 无效攻击速度或保留 1–127 外的偏移端点 | `SDK.INVALID_STRUCTURE` |
| 大于 65 536 UTF-8 字节的提案 | `SDK.RESOURCE_LIMIT` |

▁在将候选人送回之前,确认所有变动。 保护外部的字节
修改分数符号,包括编辑策略允许的未知数据. 密码
▁主机检查项目身份,并在承诺时再次修改。 相竞的编辑
防止执行或撤消。 存档针被更新为保存 。 撤消恢复
参考主机中的原始字节 。 现有呼叫者应去除重复
选择 IDs 提交前. 不需要重命名或文件迁移方法 。

- SDK 1.x支持在一个剪辑内直接对所选的音符进行发起速度编辑. 值缺失时,请使用 `null` . 将拟议值和调整值均保留在1-127上。 拒绝整批错配,保留未擦除音符的拼写.
- 西班牙语:El SDK 1.x garantiza la edición de la velocidad de ataque de notas directas de un shap.▁中国主题 政治主题 使用 `null` (原始内容存档于2016-10-12). si falta el valor previo. 荣誉勋章和荣誉勋章1 y 127 ▁不相冲突 rechaza todo el Late y se conserva la escritura de los valores fieldos.▁中国植物物种信息数据库.
- SDK 1.x 支持在一个剪辑中为所选的音符进行发起速度编辑. ▁当原值不存在时, 使用 `null`▁新价值和调整后的价值都必须在1-127中。 拒绝关于冲突的整个批次,并保留准确不变的数值。

运行 [独立消费者](../../../../../../examples/sdk/tools-editing/check_velocity_contract.py) ▁联▁合 国
[节点对应](../../../../../../examples/sdk/tools-editing/velocity-contract.mjs) 重新包装 SDKs.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py
```

Windows x64 本地检查和 [Windows 服务器 2022 和 Ubuntu 24.04 软件包测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51262367328) 涵盖147个核心案件,每种语言,
22对宿主场景和16次发射前拒绝. ▁它不证明
▁一个已出版的软件包。 ▁以下图表也适用于所选注
合同,因为请求和交易顺序没有变化。

<a id="compare-the-three-reference-operations"></a>
### 比较三个参考操作

JavaScript 和 Python 示例运行同一个测试 Tool。两个宿主从相同的 Score 和选区创建请求，经各自的 SDK 验证响应，提交编辑并重新打开文件，再用 Undo 恢复原始字节。即使以点击的逆序接收选区，宿主也会恢复已保存的 Clip 顺序。

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

在仓库根目录准备 TypeScript SDK 文档中列出的构建工具，再执行构建和比较。Python 宿主从此检出目录导入 SDK 源码。

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| 操作 | 重新打开后检查的结果 |
|---|---|
| 力度修改 | 第一个选中音符的力度从 100 改为 90，其余字段和音符均保留。 |
| 音符拆分 | 位于 Score Tick 30720 的 Clip 中，一个音符拆分成为相对位置 0 和 960 的两个音符，中间留有空隙。第一个保留原 ID，各宿主为第二个分配不同的 ID。 |
| 添加音阶 | Tool 读取从选区外延续到选区内的 Am 和弦，在选中区间 `[480, 960)` 添加 A 小调音阶。 |

检查程序将每个结果与预期 Score 比较，按值比对请求和提案的 JSON，核对 Manifest 中固定的引用和 Undo 后的原始字节。两种文件格式都测试失败或被 Tool 拒绝的编辑。测试操作[演示文件](../../../../../../examples/6.0/a-path-into-the-chorus.ostf)的临时副本，并去掉歌词引用来制作仅含 Score 的输入。

可移植测试将 Tool 作为子进程，通过标准输入和输出通信。两个宿主均采用单写入方存储，并在提交前注入竞争修订以验证拒绝行为。在实际 DAW 中，应将同一事务接入原子存储和界面的 Undo。比较范围是保存的数据。

<a id="refresh-background-harmony-after-a-commit"></a>
## 提交编辑后在后台更新和声

SDK 1.x保证在过程内进行连续投票. 给每个打开的工程一个独特的ID. 民意调查 `notice` ▁从上一个开始 **已接受** 修订,甚至对发送者。 重复一次错过的民意调查。 打开 `notify`,隐藏旧的快照并使用 `read` 和 `accept` 来刷新。 较新的通知提高了最低限度可接受的修订。 关闭连接客户端 。

承诺后公布完整的授权视图。 捕获过程中相互竞争的承诺或关闭 `SDK.STALE_ARTIFACT`. 一套改变范围的建议 `SDK.INVALID_ARGUMENT`. 既不公布被否决的意见,也不公布失败. 不需要签名迁移. 持久性和外部性 DAWs 是在这种担保之外。

- 日本语 — ▁我们将从上次修改中重新询问客户端。▁只有最新的显示用于一起发送通知 。
- Español — El emisor▁también conferencea desde la ultima revisión aceptada.▁中国植物物种信息数据库. 斯人自相残杀 斯人独相残杀
- 简体中文 — 搜:最新公告的通知.

创建类型脚本后, 运行 `python tools/check_selected_velocity.py --operation sync` 测试安装的轮子和 npm 沥青球。 ▁每个消费者检查所有24个通知的顺序,并按反向顺序答复,加上一份相互竞争的出版物。

两个示例均在宿主上执行相同的音阶编辑。显示音符的 Tool 保持原选区，读取更新后的和声。示例也会测试仅限音符的读取授权、另一个打开的工程、过期提案、通知合并和 Undo。测试会延迟 ProjectSyncClient 的响应，核实仅在收到预期修订后才提供更新后的视图。

```sh
node examples/sdk/tools-editing/project-sync.mjs
python examples/sdk/tools-editing/project_sync.py
```

两个宿主报告相同的提交与 Undo 修订。客户端拒绝过期响应和属于其他订阅的响应。

刷新尚未完成时，示例向客户端发送格式错误的通知，并验证待处理的读取保留订阅和修订号。随后，有效响应会刷新视图。

格式错误的快照响应会保留待处理读取。示例检查无效参数诊断，并确认有效快照随后仍可刷新视图。其他订阅的响应、读取完成后或客户端断开后收到的响应会被忽略。

示例还会在替换授权时拒绝未知的范围名称、对象和数组。原有订阅仍可应用获准的音阶编辑并撤销。设置已安装 SDK 的路径即可使用 npm 包和 wheel 运行此检查。

| 工程修订 | 后台和声 | 音符选区 |
|---:|---|---|
| 1 | 原始和声 | 初始选区 |
| 2 | A 小调音阶 `sync.scale` | 保持选区 |
| 3 | Undo 恢复原始和声 | 保持选区 |

<a id="run-the-windows-vst3-comparison"></a>
## 在 Windows 上使用 VST3 进行比较

<a id="selected-note-splitting--stable-sdk-1x-contract"></a>
### · 稳定的SDK 1.x合同

 [Python](../../../sdk/python/README.md#selected-split) 和
[TypeScript](../../../sdk/typescript/README.md#selected-split) 软件包根
支助订正1 `split-notes` 与 `note-selection`. 使用一个直接的注释
所支持的核心5.4.0或6.0.0分或只得分的OSTFP项目的剪接.
VST3的下方固定装置测试了一种方式来携带一个建议书. 发现,本地人
运输、回放和DAW的储存和Undo是单独的合同。

▁从30720分计分开始, 将一个持续音符分成两个
带有空白的攻击. 主办方提供第二批 ID此处 `new.1`.

```json
[{"noteId":"n1","strokes":[
  {"startTick":30720,"endTick":31200,"velocity":72},
  {"startTick":31680,"endTick":32640,"velocity":88}
]}]
```

| 结果 | 剪贴相接开始 | Duration | Attack |
| --- | ---: | ---: | ---: |
| n1 | 0 | 480 | 72 |
| Gap | 480 | 480 | — |
| 新设1个 | 960 | 960 | 88 |

使用唯一选中的 IDs 和整数 half-open 计分间隔. 划线
可在原间隔内触及或留下空白。 初一持诵.
源代码 。 ▁每增加中风一次保留一个不同的、未使用的ID
▁即使各组以反向剪接顺序到达,也按建议顺序排列。 使用 ASCII 软件
字母或数字,然后是字母,数字或 `._:-`,最多128个字符。
保留投出,启用状态,释放速度以及支持偏差.
省略的组合、空中键或相同的单中键保持
原音符字节. 缺失速度与明确值不同。
现有名称和签名仍然有效。 传出ID序列,从不赤出弦.

| 拒绝输入 | Diagnostic |
| --- | --- |
| Stale 修订或更改源身份 | `SDK.STALE_ARTIFACT` |
| 复制选择、 错误的 ID 计数或占用新 ID | `SDK.INVALID_ARGUMENT` |
| 未知的拥有者或选择外的注释 | `SDK.UNRESOLVED_RESOURCE` |
| 重叠、零持续、外出中风或1-127外出攻击 | `SDK.INVALID_STRUCTURE` |
| 无法兼容的保留偏差、▁不支持的引用或属性 | `SDK.UNSUPPORTED_FORMAT` |
| 超过 65 536 UTF-8 字节的提案 | `SDK.RESOURCE_LIMIT` |

▁在指定候选人之前验证完整的编辑。 ▁主机检查
重新焕发新意▁在承诺和Undo之前。 评议歌词, 引用
和附属文件分开。 密码 [独立消费者](../../../../../../examples/sdk/tools-editing/check_split_contract.py)
和 [节点读取器](../../../../../../examples/sdk/tools-editing/split-contract.mjs) 比较每个内部切口的240tick
注释、倒序组合、未调整的注释和无效批次的拒绝。

- 日文将所选的音符从一个剪辑中分割成多个音符,这些音符不会超过原来的音节. 保留第一个ID,音高,以及活动状态,并指定主机不相重叠的ID继续.▁如果各节之间有重叠或旧的建议,将一并拒绝.
- (原始内容存档于2017-09-29). Español Divida notas de un slit de sus listers 原创. (原始内容存档于2018-09-26) (英语). Se Conservan la altura, la activación y el pirmer ID. (原始内容存档于2013-10-12). El anfitrión asigna los demás. ▁无声无息地活泼地活泼活泼地花
- 将原间隔内的音符分出一个片段. 保存投出, 启用状态和第一个ID 。 主办方提供其他身份证明. 拒绝重叠和过时的修订。

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation split
```

 [安装包装检查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51266137916) 与Python 3.12和Node 22.13.1相接而来,传入了Windows Server 2022和Ubuntu 24.04. ▁下面的本土测试在Windows x64上被单独验证.

<a id="native-windows-reference-test"></a>
### 原生 Windows 参考测试

准备 LLVM-MinGW、VST3 SDK 头文件和 jsoncons 1.5.0。将相应的头文件目录赋给 `$vstSdk` 和 `$jsoncons`，并先构建 TypeScript SDK。

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

加载器打开构建后的模块并调用通用提案接口。比较会针对每项操作和每种文件格式检查编辑成功、提交前修订过期、Undo 前发生竞争编辑、Tool 拒绝以及宿主功能不可用。Python 宿主在提交和 Undo 后重新打开 SQLite 数据库。检查程序核对已保存修订，并确认无关工程得到保留。JavaScript 宿主使用文件替换。

<a id="verify-the-native-project-sync-binding"></a>
## 验证原生 VST3 的 Project Sync 绑定

构建上面的 Windows 测试模块后，编译并运行同步测试。测试加载同一个 VST3 模块的两个组件实例，检查连接、提交、Undo 和断开后的视图。

```powershell
clang++ -std=c++17 -O2 -static -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_project_sync_vst3.cpp -o artifacts/tools-vst3-profile/project-sync-abi.exe
& ./artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

完成上面的构建后，先运行独立 OSTF 用例，再运行带音频的 OSTFP 用例并与 Python 比较。

要使用分发包进行比较，请将 OSTF_TEST_INSTALLED_NPM 和 OSTF_TEST_INSTALLED_PYTHON 设为与证据采集宿主相同的隔离安装位置。写入和重新打开项目的子进程会继承相同的包选择。

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

按照规范运行 `project-sync-saved.mjs`，使用已保存的 OSTF 或 OSTFP 数据进行 VST3 对照测试。在带音频的用例中，重载后两个 Tool 分别读取标题和选中的音符。第二个 Tool 改为订阅段落时，宿主丢弃旧连接中等待投递的通知。读取标题的 Tool 保留原订阅。 [命令与预期结果](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

原生示例为每个 Tool 使用一个[参考通知路由器](../../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp)。通知入队时标记所属连接，再经宿主的控制路径投递。宿主管理数据源授权，并在释放 Tool 前显式断开连接。用另一个 OSTFP 中的第三个测试 Tool 验证混合通知不会跨越工程，每个 Tool 只读取一次自己的最新修订。 [生命周期图](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

带音频的流程让同一个 VST3 实例在修订 1 下通过已停用、只读和可写三种连接生成相同的音阶提案。宿主因权限问题拒绝前两项。另一项标题编辑推进修订后，待处理的可写提案也会过期。宿主基于当前 Score 重新请求提案，并在保存中保留已修改的标题。提供 Python 可执行文件时，两个参考宿主用独立的 SQLite 文件处理相同的 VST3 响应，并比对所有已保存成员以及 Undo 恢复的两个检查点的精确字节。 [提案序列](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

即使逐字节恢复原始文件，修订 1 的待处理提案也会被拒绝。Redo 先恢复仅修改标题的检查点，再恢复同时修改标题和音阶的检查点。每次保存都与该检查点此前保存的字节一致。

同一命令在独立进程中启动 `project-sync-writer.mjs`。该进程保存新标题时，原会话仍有未保存的 Redo。保存和重试均报告冲突，并保留新的已存包以及本地的标题与和声视图。

随后会话显式丢弃已审阅的本地修订，采用已存包及其存储令牌。新的 VST3 请求在保留外部标题的同时恢复音阶。Undo 后保存的 ZIP 与外部保存的 ZIP 逐字节一致。

同一测试使用两个原生 VST3 Tool 重放 JavaScript 宿主记录的视图与通知。提供 Python 时，还会记录其独立运行，比较两套 SDK 在记录的每个阶段中的通知和视图，再单独重放其视图。探针核对每个视图与读取次数。

探针还会先投递音阶编辑通知，再投递之前排队的重载通知。Tool 更新到音阶编辑后的视图后，重复或延迟的通知不会触发第二次读取。

探针让和声数据源暂留在重载修订，同时推进标题数据源。一项重放中，和声无需额外通知即可追上新修订。另一项重放则撤销待处理的连接，并将 Tool 接入 SDK 在同一修订记录的全新段落订阅。重新连接前后的旧通知都会丢弃。Undo 时，Tool 通过新连接读取段落视图。

恢复测试保留一条待处理的原生音阶提案，同时将其编辑授权替换成仅可读取段落的授权。使用任一授权提交，都会在编辑处理程序运行前失败。另一个已授权的请求可以保存同一项变更。

Undo 恢复外部检查点后，宿主尝试切换到未知的读取范围。切换失败，原授权仍可应用待处理的原生提案。示例核对只应用一次、拒绝重放，以及 Undo 后精确恢复。

探针在切换遭拒时保持原生连接，并验证接下来的编辑和 Undo 分别只读取一次已授权的视图。

<a id="handle-delayed-notifications-and-retry-undo"></a>
### 处理延迟通知并重试 Undo

探针将编辑通知延迟到 Undo 后才投递。即使授权范围内的 JSON 与修订 12 一致，Tool 也仅请求一次修订 14，并忽略迟到的编辑通知。

数据源若响应修订 13，Tool 会继续等待所请求的修订 14。不论旧响应携带编辑后的数据，还是携带恢复后的字节，处理结果都相同。

JavaScript 与 Python 的试验还将这些响应直接交给 SDK 同步客户端。客户端会忽略其他订阅的响应，即使修订号是最新的；自己的当前视图只接受一次。

宿主在编辑与 Undo 期间保留一条未提交的 VST3 提案。即使恢复原始 ZIP 的字节，该提案的修订仍然过期。以当前修订重新请求时可得到同样的内容，并通过现有授权应用和保存。

第一次尝试时，示例省略段落视图。宿主将现有视图保留在修订 14，不发送通知。投影器提供全部视图后，同一提案只提交一次，随后可正常保存和 Undo。

探针确认投影失败时没有读取，重试成功和 Undo 时每个 Tool 各读取一次。两次保存均不增加读取。

参考宿主在准备重试候选时仍读取已订阅视图。在 JavaScript 处理程序运行期间或 Python 处理程序重入时，第二次编辑、Save、授权替换与 Undo 均被拒绝。第一项编辑随后正常提交。

同一示例在初次 Undo 与 Redo 时也省略段落视图。投影器返回全部视图后，每项操作均可重试，保存会逐字节恢复对应的 OSTFP。

Windows 探针确认失败的状态转换和保存均不触发读取。成功重试到修订 16、17，以及下一次 Undo 到修订 18 时，每个活动 Tool 各读取一次。

<a id="open-the-saved-velocity-edit-in-a-new-process"></a>
### 在新进程中打开已保存的力度编辑

分支试验在撤销音阶编辑后尝试新的 VST3 力度编辑。如果视图投影不完整，依然可以 Redo 原来的音阶编辑。基于同一个已恢复的 ZIP 提交新的力度编辑后，音符力度由 100 变为 90，原 Redo 条目移除，保存时 WAV 保持不变。

探针通过标题和选中音符的订阅重放该编辑分支。逐一核对每次提交修订只读取一次，编辑失败、旧 Redo 遭拒或保存工程均不会造成额外读取。

编辑端 Undo 力度变更前，`project-sync-reopen.mjs` 在独立的 Node 进程里打开检查点。它通过新订阅报告音符和标题，检查已绑定的 WAV，并拒绝原会话的通知与读取请求。读取进程保留 SQLite 中的保存修订。

提供 Python 时，独立的 Python 读取进程打开 JavaScript 保存的文件，Node 读取进程也会打开 Python 保存的文件。双向核对视图与保存数据的标识，并验证旧授权被拒绝。

Windows 探针将两个 Tool 连接到返回的标题与音符视图，并在首次新读取之前和之后投递旧通知。每个新连接只在修订 1 读取一次。

两个重新打开的宿主随后在本地编辑标题，并报告修订 2 的更新视图。两个 Tool 各读取一次自己的视图。音符力度仍为 90，WAV 保持一致，SQLite 保留之前的已存检查点。

参考实现还会让重新打开的宿主按存储修订执行条件保存。原宿主尝试基于旧的保存修订写入 Undo 时被拒绝。另一个进程从重新打开的宿主所保存的包中读取标题、音符和 WAV。

原宿主审阅并丢弃本地 Undo 后，采用胜出的检查点及其存储修订。已有的标题和音符订阅收到修订 25，后续标题编辑保存为修订 26。

VST3 探针确认，保存或重新加载遭拒时，当前的标题和音符视图保持不变。重新加载确认后和后续标题编辑时，每个 Tool 分别只读取一次。

<a id="recover-a-lost-save-response-by-operation-id"></a>
### 通过操作 ID 恢复丢失的 Save 响应

重新打开工程的进程在条件 Save 时记录操作 ID。之后即使保存了新的标题，读取端也可在不写入的情况下获取先前的回执。如果使用早先的操作 ID 查询最新的包，会因标识不符而遭拒。

测试在保存前确定候选包的标识，并在提交后中断响应。宿主通过只读的回执查询恢复操作结果，然后从已保存的 OSTFP 继续。

示例还会在写入 SQLite 之前中断操作。查询找不到回执，已保存的修订和字节保持不变。显式重试只提交一次先前准备好的包。

在另一个检查点上，其他进程用不同的操作 ID 保存完全相同的 OSTFP。只有实际提交操作的回执存在。中断的操作仍无回执，使用先前的保存修订重试时，已提交的修订和 ZIP 保持不变。

<a id="verify-sqlite-save-and-read-isolation"></a>
### 验证 SQLite 保存与读取的隔离

Windows 上带 Python 可执行文件参数的 OSTFP 命令还会检查 Node 和 Python 写入端的提交边界。读取事务保持打开时，写入端无法取得 SQLite 提交所需的锁。结束读取事务后，新读取可见更新后的 OSTFP 与回执。如果一直保持读取事务直到写入端超时，旧 OSTFP 保持不变，也不会出现新回执。示例用默认的回滚日志模式自动运行两种用例。

在另一个启用 WAL 模式的 SQLite 数据库中，即使已有读取事务仍打开，两套 SDK 的写入端也能各自提交。Save 完成后，SDK 的新连接立即读取更新后的 OSTFP 及其回执。原读取事务仍只看到旧文件和旧回执。该连接开始新的读取后，才能看到新修订。

WAL 示例还会安装隔离的测试触发器，在首次 Save 时中止回执插入。两个读取端均看到原始 OSTFP，没有新回执。移除触发器后重试同一个 Save，验证修订只推进一次并产生对应回执。

保持原读取事务打开，用新操作 ID 保存第二个标题。新连接可以分别恢复两个回执，并将第二个包读作当前 OSTFP。交换两个回执所对应的包标识时，查询会被拒绝。

在另一个 WAL 检查点中，每个重新打开的宿主保存一次标题编辑，再将 Undo 保存为第三项操作、将 Redo 保存为第四项操作。首次 Save 与 Undo 的 OSTFP 字节完全相同，第二次 Save 与 Redo 也是如此。示例检查全部四个回执，并确认在 Undo 和 Redo 之后，基于相应旧修订的写入都会产生冲突，即使包字节相同。

命令用重新构建的探针的 `--wal-sync` 模式，重放每套 SDK 记录的七个 WAL 阶段。探针核对两个 VST3 实例中的标题和音符视图，并验证连接、编辑、Undo、Redo 各读取一次。中间的 Save 不增加读取次数。

<a id="refresh-wal-views-after-delayed-notifications"></a>
### 通知延迟时更新 WAL 视图

同一模式的第二次重放会保留 Undo 通知，直到 Tool 读到 Redo。每个 Tool 在等待时保留此前读取的视图，只读取一次修订 4，并在收到延迟的 Undo 和重复的 Redo 通知时保留该视图。

第三次重放让音符来源停在 Undo 的修订 3，同时让标题 Tool 读取 Redo 的修订 4。探针检查两次仍在等待的音符读取，以及第三次读到预期字节但响应仍带旧修订的情况。只有标有正确修订的响应才能完成等待读取。探针不发送新通知。

另一项重放使用 SDK 替换音符订阅后记录的仅音高视图。完整音符的读取仍在等待时，探针接入这个新来源。它确认排队通知会被丢弃，旧来源即使追上最新修订也不会再收到读取请求。标题视图仍保持修订 4。

同一次重放通过已有授权应用并保存后续标题编辑。两个活动 Tool 均只在修订 5 更新一次。音高 Tool 的读取范围仍仅限音高，保存也不增加读取次数。

<a id="apply-an-edit-after-changing-project-sync-grants"></a>
### 更改 Project Sync 授权后应用编辑

编辑之前，两个宿主分别通过已停用的音符订阅和仅音高的只读订阅提交同一提案 ID 与内容。两次请求都在调用编辑处理程序前遭拒；修订 4、对应回执与 Tool 读取次数均保持不变。已有的标题编辑授权可以应用该提案。

Save 成功后，参考实现使用当前工程修订与有效的标题编辑授权重试已应用的提案。两套 SDK 均返回 `SDK.IDEMPOTENCY_CONFLICT`。保存的回执和 OSTFP 保持不变，Windows 重放中没有额外读取。

请求遭拒后，使用新的提案 ID 提交另一个标题。参考实现核对新保存的 OSTFP 和两次标题编辑的回执。两个活动 Tool 各读取一次工程修订 6，保存不导致额外读取。

随后，每套 SDK 都在独立进程中打开另一套 SDK 的 WAL 检查点。新的标题与仅音高订阅从工程修订 1 开始。已保存的 ZIP 和最近两个回执保留各自的存储修订。在 VST3 首次读取前后重放旧连接的修订 6 通知，都不会造成再次读取。

重新打开工程的进程在工程修订 1 提交两次相同的标题提案，先用已停用的授权，再用新授权。第一次请求遭拒，不编辑也不产生新回执。新授权将编辑应用为修订 2，并以重新打开时的存储修订为基准保存。两个原生 Tool 因编辑各刷新一次，保存时不再读取。

另一写入端从同一检查点先保存了不同的标题。重新打开的宿主因 Save 过期而保留其内存中的本地编辑，存储中仍为胜出的 OSTFP。存在未保存的编辑时，常规重新加载会遭拒。显式丢弃并重新加载后，两个 Tool 各读取一次新修订，仅音高视图仍在授权范围内。

重新加载胜出的 OSTFP 后，以该检查点的存储修订为基准保存新的标题编辑。示例逐字节比较原始 WAV，并核对竞争保存与恢复后保存的回执。Tool 在编辑时读取一次，保存时保留已有视图。

<a id="recover-a-wal-save-after-rollback-and-retry"></a>
### 回滚后重试并恢复 WAL 保存

恢复后的第一次 Save 在插入回执时触发测试故障。探针确认本地编辑仍可见，已存检查点保持不变，也没有本次尝试的回执。移除触发器后重试同一 Save，存储修订只推进一次。

另一项重放使用 `--wal-sync-retry-conflict`。在回执插入回滚后、重试之前，独立进程保存了不同的 OSTFP 字节。两套 SDK 都拒绝过期的 Save，保留另一写入端的 OSTFP 和回执，本地编辑仍可见且没有额外读取。

该重放随后显式丢弃本地更改，重新加载并再次编辑标题。验证新的 Save 使用其间写入的检查点的存储修订，失败的重试仍无回执。

保存 Undo 会逐字节恢复其间写入的 ZIP。使用各自的操作 ID 和预期修订，分别查询其间保存与 Undo 的回执。即使当前包与先前字节一致，基于旧存储修订写入仍会产生冲突。

保存 Redo 会逐字节恢复编辑后的 ZIP。示例逐一核对竞争保存、编辑、Undo 和 Redo 的回执，并验证基于之前编辑修订的写入会被拒绝，即使它对应相同的 ZIP。

<a id="reopen-the-saved-velocity-edit"></a>
### 重新打开已保存的力度编辑

Redo 后，另一个音符编辑端修改所选音符的力度。两套 SDK 核对编辑端视图中的新值，仅音高 Tool 仍仅读取相同的音高。示例比较两个保存的 ZIP，逐字节核对绑定的 WAV，并使用保存 Redo 后的修订查询新的 Save 回执。

示例先通过仅音高订阅提交相同提案，确认未调用编辑处理程序。宿主保留已保存的 Redo，不发出新通知。随后，有权限的编辑端使用同一提案 ID 和相同内容应用编辑。

另一套 SDK 在独立进程中重新打开最终检查点，并在修订 1 读取各个新授权范围。上一会话的 ID 和通知均被拒绝。读取端核对已保存的力度、保持不变的音高与 WAV，以及 Redo 与力度保存的回执。

Windows VST3 重放使用读取端重新打开后记录的音符视图与仅音高视图。两个实例各读取一次修订 1，并拒绝先前连接中排队的修订 10 通知。

探针在前两次读取尝试中暂不返回首个音符快照。仅音高 Tool 在第一次尝试时读取并保留视图。音符 Tool 在快照可用后仅读取一次，无需另发通知。

重新打开工程的进程编辑标题，并以力度检查点为基准保存。两个新 VST3 实例各读取一次修订 2。示例将新 ZIP 与预期结果比较，核对新的 Save 回执及之前的力度回执。

同一进程保存 Undo，逐字节恢复力度检查点。两个 VST3 实例各读取一次修订 3，保存时继续保留各自的视图。示例独立核对原力度编辑、标题编辑和 Undo 的回执。

同一进程保存 Redo。两个实例各读取一次修订 4，Save 不产生额外读取。示例逐字节核对标题编辑后的 ZIP，检查 Redo 回执，并确认基于相同标题包的旧修订写入会产生冲突。

实际 VST3 组件随后提议将音符力度从 75 改为 65。两套 SDK 均拒绝通过仅音高授权提交的提案，借助音符编辑授权只接受一次，并保存字节相同且保留原始 WAV 的 OSTFP。原生重放期间，已连接组件返回相同提案，两个视图各推进一次到修订 5。

<a id="resolve-concurrent-saves-using-the-same-operation-id"></a>
### 处理使用相同操作 ID 的并发保存

同一命令同时放行两个已准备好的保存进程。如果操作 ID、基础修订和候选 OSTFP 完全相同，只需写入一次，两个进程都会收到同一个已保存修订。然后从两种运行时使用该 ID 发送另一份有效 OSTFP，验证返回 `SDK.IDEMPOTENCY_CONFLICT`，并且已保存的字节与原回执保持不变。

对于新的检查点，使用共享操作 ID 让两个进程同时提交不同 OSTFP。只有一次保存成功。已存 ZIP 与回执均对应胜出的请求，使用落败的包字节查询回执会被拒绝。

<a id="run-a-third-party-host-adapter"></a>
## 验证第三方 DAW 的适配器

使用上面的 Windows 构建。实现一个命令，在适配器选项之后依次接收三个末尾参数：工作工程文件、用例 JSON 和输出目录。每个用例都会使用新目录，只操作提供的工程。

```powershell
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

每个需要放在三个测试路径之前的参数，均通过 `--adapter-arg VALUE` 传入。在用例 JSON 中读取 `operation`、`target`、`noteIds`、`startTick`、`endTick`、`mode` 和 `native`。`native` 中的两条路径对应提供的加载器与模块。验证集成时，通过 DAW 自己的传输路径使用此模块。加载器用于对照。

| 用例 | 操作与预期观测 |
|---|---|
| `commit` | 确认提案，在 DAW 中保存并重新打开，再执行一次 Undo。返回 `committed-and-undone`。 |
| `stale` | 候选变更准备完成后，发布 `concurrent` 中的有效竞争工程。拒绝原候选变更并返回 `stale`。 |
| `undo-conflict` | 保存并重新打开 Tool 编辑，发布 `concurrentUndo` 中的竞争工程，再尝试 Undo。保留较新的工程，返回 `undo-stale`。 |
| `decline` | 使用提供的选区并记录请求。模块拒绝提出方案，返回 `declined`。 |
| `unavailable` | 省略所需宿主功能，验证不再提供该操作。直接返回 `unavailable`，无需调用提案接口。 |

如果实际发送了请求，将其写入 `request.json`；如果收到提案，将其写入 `proposal.json`。在需要保存编辑的两个用例中，将实际保存的工程导出为 `saved.ostf` 或 `saved.ostfp`，重新打开后提取 Score 并写入 `reopened.ostf`。把最终工程状态导出到工作文件。检查程序会比对音乐内容、包绑定以及未涉及的成员。拆分后的第二个音符可以使用另一个唯一 ID。

向标准输出写入一个 JSON 对象，包含观测结果以及尝试编辑之前、尝试之后和 Undo 之后的宿主 Undo 栈条目数。只计算受测工程中的 Tool 事务。编辑提交后成功 Undo 的输出如下。

```json
{"status":"committed-and-undone","undoDepth":[0,1,0]}
```

只有在全部用例通过后，检查程序才写出报告。报告用 SHA-256 标识检查程序、适配器可执行文件和 VST3 二进制文件，同时记录宿主构建、输入及观测结果。要证明在独立 DAW 中的集成，需要保留 DAW 自身的运行记录。

添加 `--artifacts` 指定新目录，以保存两个输入项目、请求与提案原文、保存和重新打开的乐曲，以及最终工作文件。保留路径包含测试用例名称。请将报告和目录一起保留。验证工具仅保留所需文件，每个文件最多 4 MiB。离线验证对解压后的归档也应用此上限。Python 原生参考实现在运行时直接检查 SQLite 记录。

```powershell
python examples/sdk/tools-editing/check.py --verify-evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

离线验证将文件指纹与报告对照，按值比较两个宿主记录的 JSON，并将已保存项目和重新打开的乐曲与预期编辑结果对照。它还会检查可用的最终导出和适配器报告的撤销次数。若要提供第三方 DAW 的运行证据，请将 DAW 自己的事务记录与导出目录一同保留。

在线和离线检查均从原始乐曲与测试选区推导请求，然后将提案与该用例的预期输出比较，包括故意构造的无效提案。比较保留数组顺序，并拒绝重复的 JSON 键。

<a id="check-a-preview-that-is-cancelled-before-apply"></a>
### 检查在应用前取消的预览

添加 `--require-preview` 加入实时测试可为每种操作和文件格式添加仅预览的用例。处于 `mode: "preview"`时，使用 DAW 的预览途径准备提案，并将候选项目导出为 `preview.ostf` 或 `preview.ostfp`，并将预览期间持久化的工作项目保存为 `preview-working.ostf` 或 `preview-working.ostfp`。取消预览后返回 `previewed`。报告预览前、预览期间和取消后的 Tool 撤销深度，三者应当一致。最终导出和预览期间的快照必须与原始字节一致，候选项目必须包含预期编辑。

```powershell
python examples/sdk/tools-editing/check.py --require-preview --evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
python examples/sdk/tools-editing/check.py --require-preview --verify-evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
```

该选项同样适用于上面的外部适配器命令。仅实现原始用例矩阵的适配器可省略此选项。离线核验使用报告的撤销次数和导出的快照。记录 DAW 运行证据时，也请保留宿主自己的预览和持久化记录。

<a id="check-apply-from-an-observed-preview"></a>
### 核对从已观察的预览到应用的结果

添加 `--require-preview-apply` 可为每种操作和文件格式添加一个应用用例。在 `mode: "preview-apply"`时，导出与取消用例相同的预览文件。记录 `previewUndoDepth` 后，使用宿主应用、保存、重新打开并撤销。返回 `committed-and-undone` ，同时提供通常的三个 `undoDepth` 观测值。预览应保持工作项目与撤销深度不变。保存和重新打开的乐曲必须包含预览的编辑。适配器可以在应用时为拆分后的第二个片段分配唯一 ID。参考宿主保存候选项目的原始字节。

```powershell
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --verify-evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
```

SDK 分发 CI 在 Linux 和 macOS 上运行这组可移植的编辑配置测试，各环境上传报告和导出文件。另一个 Linux 作业根据检出的验证程序核对两份下载，无需启动宿主。

<a id="run-an-external-adapter-over-standard-io"></a>
### 通过标准输入输出运行外部适配器

Omit `--vst3` 可让外部适配器使用标准输入输出测试工具。用例 JSON 提供 `stdioTool`，即测试工具的 JavaScript 入口。以 Node.js 启动并传入 `describe` 查询能力。请求提案时将用例模式作为参数，从标准输入发送原始的共用请求。空响应表示谢绝提案。按其他适配器用例的方式记录候选项目、已保存项目和撤销数据。可移植用例还包括无效、冲突和无变化的提案。

```bash
python3 examples/sdk/tools-editing/check.py --host-adapter "$(command -v python3)" \
  --adapter-arg examples/sdk/tools-editing/host.py --host-build "Python SDK reference adapter (fixture)" \
  --require-preview --require-preview-apply --evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
python3 examples/sdk/tools-editing/check.py --require-preview --require-preview-apply \
  --verify-evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
```

用途 `--require-undo-conflict` 同时用于标准输入输出的实时命令和离线命令，可纳入过期撤销用例。由 `concurrentUndo` 提供竞争项目，宿主在保存并重新打开 Tool 编辑后接收该项目。尝试撤销旧编辑，并导出最终工作项目。验证工具要求返回 `undo-stale`、较新的项目，以及保留的一条 Tool 撤销记录。VST3 测试已包含该用例。Linux、Windows 和 macOS 的 CI 也为标准输入输出启用它。

传入 `--adapter-arg=--sqlite` 与 Python 参考适配器配合使用可将工作项目存入 SQLite。适配器从数据库读取预览快照，并在写入、保存、重新打开和撤销时重新连接。应用和撤销都在替换字节前核对修订号，最终状态会导出用于验证。Linux、Windows 和 macOS 的 CI 使用此配置测试标准输入输出。

用途 `--require-sqlite-checkpoint` 与参考适配器及 `--artifacts` 以保留已关闭的 `host.sqlite` 文件。离线验证也传入同一选项。验证工具检查已存修订号、项目原始字节和第二个项目的数据行。三个环境都在上传前重放，单独的 Linux 作业会复查全部三份下载。

创建或验证报告时可通过 --source-commit 指定完整的 Git 提交 SHA。重放检查提交和验证脚本的哈希，在标准输入输出模式下还核对 JavaScript 工具的哈希。省略该选项仍可核对早期报告。

若宿主通过脚本运行，可用 --host-adapter 指定解释器，并用 --adapter-script 指定入口脚本。脚本是解释器的第一个参数，之后是适配器参数。报告记录这两个文件的哈希。重放时再次传入 --adapter-script 即可核对脚本。验证没有脚本哈希的早期证据时可省略此选项。

实测和离线验证命令都可加上 --require-capability-refusal 以检查两类不兼容工具。一类没有共同修订版本，另一类为不同目标声明所请求的操作。在独立 Core 和 OSTFP 中，两个宿主都必须在发送编辑请求前停止，并保留原始项目字节和撤销深度。

添加 --stdio-tool python 可使用 Python 工具运行相同的标准输入输出用例。在本参考测试中，stdioToolCommand 由验证器指定本地解释器和脚本。宿主追加 describe 或用例模式，然后按相同的合同交换请求与提案。原有 JavaScript 用例仍使用 stdioTool。离线验证可要求工具类型为 Python 并核对其哈希。

若要用参考宿主测试本地工具脚本，请显式指定解释器和脚本。工具脚本的第一个参数是 describe 或用例名，须实现测试用操作并通过标准输出返回所请求的音乐编辑提案。报告记录脚本和解释器的哈希。复核时可在不启动宿主与工具的情况下核对脚本。

```sh
python examples/sdk/tools-editing/check.py --tool-interpreter INTERPRETER --tool-script TOOL --source-commit SOURCE_COMMIT --evidence artifacts/external-tool.json --artifacts artifacts/external-tool
python examples/sdk/tools-editing/check.py --tool-script TOOL --source-commit SOURCE_COMMIT --verify-evidence artifacts/external-tool.json --artifacts artifacts/external-tool
```

要比较两份标准输入输出记录，请将每份 report.json 和对应的 exports 目录置于同一文件夹。比较工具会验证各份记录，并在不启动宿主或工具的情况下核对请求、提案、乐曲内容和撤销结果。允许 JSON 对象字段顺序和拆分后新分配的音符 ID 不同。两份记录必须覆盖相同的测试用例。

```sh
python examples/sdk/tools-editing/compare_stdio_evidence.py FIRST_CAPTURE SECOND_CAPTURE
```

添加 --require-descriptor-rejection 可验证两个宿主都在发送编辑请求之前拒绝无效描述符。测试工具在本应返回修订版本数组的位置返回字符串。通过的用例返回 SDK.INVALID_STRUCTURE，保留项目字节和撤销深度，且不生成请求、提案、预览或保存的项目。

同时使用 --require-description-evidence 和 --artifacts 可将各宿主收到的 describe 原始响应保存在 description.json。重放会核对文件哈希，再用修订版本、操作目标及必需宿主功能判断能否编辑。被拒绝的用例也保留响应，包括结构无效的描述符。

离线预检示例读取现有宿主和工具能力 JSON。即使双方均声明支持修订版本 2，也按 Editing Profile 修订版本 1 评估操作。传入 --runtime-description 可用保存的 describe 响应比较启动前及运行时的可用性。命令只打开指定 JSON。启动前结果用于参考，宿主能否发出操作请求由运行时协商决定。

```sh
python examples/sdk/tools-editing/preflight_editing_profile.py examples/sdk/tools-editing/preflight-host.json examples/sdk/tools-editing/preflight-tool.json --operation edit-note-velocity --target note-selection --host-feature edit-transaction
```

使用 --require-advertised-recheck 可保留无共同修订版本用例的启动前声明与运行时 describe 响应。启动前声明支持在修订版本 1 中编辑力度，运行时工具仅提供修订版本 2。两个宿主均须停止发送编辑请求并保留文件和撤销状态。证据中保存 advertised-description.json 与 description.json。

同时使用 --check-runtime-subset 与 --runtime-description 可评估拟议的能力收窄规则。报告列出新增的修订版本、操作和目标组合，以及被移除的宿主要求。重复组合会被拒绝。只有能力子集兼容且所选操作达成运行时协商时，requestEligible 才为真。撤回修订版本 1 符合收窄规则，但会阻止 Editing Profile 请求。

使用 --require-advertised-expansion 可在两个参考宿主上测试拟议规则。运行时工具保留已声明的力度编辑，却增加未声明的音阶编辑。宿主在请求提案前返回 capability-mismatch，同时保留项目和撤销状态。对照测试撤回一个修订版本但保留修订版本 1，用于确认仍可应用和撤销力度编辑。

参考宿主最多从事先声明的能力文件中读取 65,537 字节。若缺少必填字段、声明超过 64 KiB，或操作与目标的组合重复，宿主会在启动工具前拒绝。构建 TypeScript SDK 后，可运行 test_advertised_host_gate.py 来验证两种宿主和两种项目格式。测试工具会记录每次调用，包括能力查询。

有效的预启动声明还须在修订版 1 中匹配选定的操作与目标，且只要求宿主已有的功能。如果不兼容，宿主返回 prelaunch-unavailable，保留声明的原始字节并保持工具未启动。请求编辑提案之前，宿主会再次检查运行时兼容性。

同一测试还覆盖预启动声明匹配后收到的三种实际声明。取消宿主必备功能或加入未声明的修订版，均返回 capability-mismatch。加入宿主无法满足的要求，则返回 unavailable。三种情况下，两种宿主都保留两份能力声明，并且只发送 describe。

<a id="plan-search-roots-for-the-discovery-draft"></a>
### 为发现草案规划搜索目录

[OSTF Tools 发现与安装草案](../../../docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)

离线示例读取宿主已经解析的目录，并按建议顺序列出用户目录、用户登记的附加目录和系统目录。示例仅比较路径名称，无需访问文件系统。实际目录扫描和符号链接等别名的去重由扫描阶段处理。

```sh
python examples/sdk/tools-editing/plan_discovery_roots.py linux --home /home/demo --additional /work/tools
```

在 Windows 上，传入宿主已解析的 LocalAppData 和 ProgramData。在 macOS 上，传入用户主目录。测试 test_plan_discovery_roots.py 使用三种系统的模拟输入。

<a id="scan-temporary-roots-for-draft-tool-descriptors"></a>
### 在临时目录中查找工具描述文件

该架构描述指定目标环境进行扫描时的 ostf-tool.json 结构。宿主还要检查原始 JSON 字节、工具 ID 和版本是否匹配目录名、操作和入口键是否唯一，以及选中的可执行文件的位置。示例列出 Windows 和 Linux 的软件包相对路径。 [描述符草案架构](../../../../../../examples/sdk/tools-editing/ostf-tool.schema.json) · [描述符示例](../../../../../../examples/sdk/tools-editing/ostf-tool.example.json)

运行 python examples/sdk/tools-editing/scan_discovery_layout.py ROOT，按优先顺序传入一个或多个绝对目录。示例列出 toolId/version/ostf-tool.json，检查清单版本、工具 ID 和安装包版本。遇到不可读取的目录或无效描述文件时会报告并继续扫描。输出供审查使用。能力匹配、版本选择和启动分别处理。

运行 python examples/sdk/tools-editing/test_scan_discovery_layout.py -v，使用临时目录验证发现流程。符号链接用例需要操作系统允许创建测试链接。

添加 --platform windows --arch x86_64，即可检查描述文件的能力及 framed-json-stdio-v1 入口。没有匹配入口的描述文件仍保留在清单中，入口值为 null。匹配入口必须指向包内的本地普通文件。扫描只读取描述数据与文件元数据，无需打开可执行文件。

<a id="resolve-a-saved-tool-reference"></a>
### 解析已保存的工具引用

已保存引用的架构涵盖工具 ID、实例 ID、Editing Profile 修订、所需操作和可选设置。可以指定精确版本，也可以指定包含下限且不包含上限的范围。宿主检查范围顺序和已安装软件包是否符合条件。选定的本地路径与启动授权应保存在宿主设置中。 [引用草案架构](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.schema.json) · [引用示例](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.example.json)

草案示例将保存的工具 ID、版本约束、设置模式和所需操作与静态清单进行匹配。在符合条件的安装包中优先选择最靠前的搜索目录，再取其中符合条件的最高版本。若多个包与所选版本优先级相同且尚未确认内容相同，则报告冲突。即使找不到安装包，引用及设置文件仍保持原样。

```sh
python examples/sdk/tools-editing/select_discovered_tool.py REFERENCE_JSON examples/sdk/tools-editing/preflight-host.json ROOT --platform windows --arch x86_64 --host-feature edit-transaction
```

如果只需添加 edit-transaction 就能使已安装的软件包符合条件，选择器会返回 host-feature-unavailable，且不返回可启动的候选项。软件包缺失或版本不兼容时仍返回 unavailable。调用者在宿主能力不足时传入候选项，Python 初始化检查也会阻止发送数据帧。

如果优先选择的兼容版本出现在多个搜索根目录中，完整版本字符串与有界软件包指纹一致时，自动选择优先根目录。内容不一致、优先级相等但构建字符串不同，或无法验证软件包字节时，保留冲突供宿主处理。选择后仍会检查本地启动授权。

<a id="check-a-local-approval-before-starting-the-tool"></a>
### 启动工具之前检查本地许可

运行 python examples/sdk/tools-editing/test_discovered_tool_approval.py -v。原型将本地许可与选定的工具 ID、包版本、入口以及包含相对路径和 SHA-256 摘要的有限清单绑定。描述文件改变后须重新扫描。可执行文件、库或默认设置的字节改变后须重新授权。双宿主测试在启动每个进程前检查其标识。

项目引用仍然可移植，许可由宿主单独提供。发布者认证和启动期间防止变更的操作系统措施仍是草案决策。

两个参考宿主在启动工具前共用一套检查流程，重新核对保存的版本约束和已授权的软件包字节。Python 宿主直接调用检查流程，JavaScript 宿主用测试工具所用的本地 Python 解释器调用它。帧协议测试验证了描述符变更时需重新扫描，可执行文件变更时需重新授权，版本不满足保存的约束时将被拒绝。

宿主可根据草案启动诊断选择后续操作。host-feature-unavailable 表示宿主无法提交编辑，reference-incompatible 表示候选项已不符合保存的引用。rescan-required 表示描述符已变更，approval-required 表示候选项需要本地授权，package-unavailable 表示无法验证当前软件包。本地授权记录已检查的字节。发布者身份认证以及利用操作系统防止验证与启动之间发生变更，仍需单独考虑。

运行 python examples/sdk/tools-editing/check_draft_startup_adapter.py 并指定 --host-adapter、--host-build 和 --evidence，可将外部命令与参考宿主进行比较。适配器的最后三个参数分别是工作项目、用例 JSON 和输出目录。用例提供选中的工具、保存的引用和本地授权。每次拒绝返回 connection-failed、启动诊断以及 undoDepth。检查器在独立 Core 和 OSTFP 上分别比较五种拒绝情形，并在全部用例通过后写入报告。使用参考适配器运行时会标明测试实现，用于验证检查器。请使用 DAW 自身的记录证明其内部行为。

同一适配器检查针对每种文件格式运行一个成功的 preview-apply 用例。工具使用保存的力度设置提出编辑。返回 committed-and-undone，并记录预览期间的撤销深度。请将请求、提案、预览、预览期间保持原样的项目、保存的项目和重新打开的乐曲写入用例输出目录。检查器验证这些结果，并确认撤销使项目恢复为原始字节。

要复现两种语言的对比，将 Python 可执行文件作为 --host-adapter，并将 examples/sdk/tools-editing/host-framed-adapter.py 作为 --adapter-script。Python 适配器使用 Python 帧连接和已有的 Python Editing Profile 宿主。检查器将其结果与 JavaScript 参考宿主进行比较。

单提案参考适配器会发送 `shutdown` ，条件是工具声明 `result.shutdownAcknowledgement: true` ，该声明在初始化时提供。工具必须以相同的请求 ID 和 `status: "ok"`。省略或 `false` 时，旧版工具使用输入结束方式。适配器关闭工具输入，并在将提案交给预览或应用前确认工具正常退出。缺少确认、拒绝确认、响应 ID 异常、提案不完整或非零退出均会产生 `connection-failed`。关闭确认与子进程退出共用两秒期限。失败时，项目字节、现有的 SQLite 检查点和撤销深度保持原样。

`--require-shutdown` 采集并核验 Core 和 OSTFP 的工具端关闭交换。收到匹配的确认时，检查预览、应用、重新打开及撤销。响应 ID 不匹配或被明确拒绝时，检查项目原始字节、撤销深度为零，以及未生成预览或保存编辑。启用 SQLite 检查时，还核验原始检查点及无关项目。保留的记录包含工具收到的请求及准备的响应。编辑实际应用的时点由 DAW 自身的事务日志证明。

离线核验时，可通过以下选项要求匹配记录的采集系统： `--require-capture-platform Windows`, `--require-capture-platform Linux` 或 `--require-capture-platform Darwin`。核验可以在与采集不同的系统上运行。未记录平台字段的早期报告仍可在省略该选项时核验。

为 --artifacts 指定一个新目录，可以将项目输入、宿主观测、工具启动标记和用例输出与 --evidence 报告一起保留。要在不启动宿主或工具的情况下复核，请使用 --artifacts 指向同一目录，并用 --verify-evidence 指向报告。检查器重新验证启动诊断、请求与提案、预览与保存的项目、重新打开的乐曲，以及撤销后的字节一致性。撤销记录数仍来自宿主观测。

要测试使用宿主本地 SQLite 项目存储的 Python 参考适配器，请指定 --adapter-arg=--sqlite 和 --require-sqlite-checkpoint。测试检查撤销后导出的文件与数据库一致，并确认同一数据库中的另一个项目保持原样。将 --require-sqlite-checkpoint 与 --verify-evidence 一起使用，可要求离线验证执行相同检查。

添加 --require-conflicts 可测试应用前和撤销前发生的竞争保存。用例 JSON 通过 concurrent 或 concurrentUndo 指定竞争项目。应用发生冲突时返回 stale，撤销发生冲突时返回 undo-stale。最终导出的项目必须与竞争项目一致，撤销失败时保留已有撤销记录。离线检查也会核对保留的竞争输入及最终导出。

将 --require-restart 与 --require-conflicts 一起使用，会在每次冲突后启动新的宿主进程。新进程使用相同的已保存工具引用和本地授权。指定 --require-sqlite-checkpoint 时，适配器重新打开 reopenSqlite 指定的现有数据库，并验证其与较新的项目导出一致。检查器比较重启前后的数据库，确认新的应用和撤销会推进修订号，同时保留较新项目的字节。

<a id="verify-a-daw-integration-against-a-recorded-source-revision"></a>
### 按记录的源码修订验证 DAW 集成

分别处理 DAW 扫描、工具连接和项目事务。扫描返回描述符清单与诊断。用户选择兼容的软件包且宿主确认本地授权后，再建立连接。项目事务使用 DAW 自身的修订、保存与撤销。

```mermaid
flowchart LR
    A[ostf-tool.json] --> B[toolId / version]
    B --> C[local approval]
    C --> D[initialize]
    D --> E[Editing Profile proposal]
    E --> F[Preview]
    F --> G[Apply / Save / Reopen]
    G --> H[Undo]
```

启动新的集成开发时，按三个阶段运行同一套测试。

1. 使用 DAW 的扫描器记录有序搜索根目录、发现诊断以及选中的工具 ID 和版本。测试候选项缺失和候选项冲突，并在授权后通过明确选择重试。
2. 记录运行时实际协商的能力以及请求和提案。重新打开后，项目中的工具引用和设置应能随项目移植。选定路径和授权保存到宿主的本地设置。
3. 使用 DAW 自身的项目模型测试预览、应用、重新打开和撤销。发生竞争保存时，过时的应用和撤销都应保留较新的项目。将宿主的修订和事务记录与导出的文件一起保留。

<a id="reproduce-the-reference-reports"></a>
### 复现参考报告

构建 TypeScript SDK 后，在仓库根目录执行。命令每次都会创建新的报告目录，并将 Python 参考适配器与 JavaScript 参考宿主比较。

```powershell
$repoCommit = (git rev-parse HEAD).Trim()
$python = (Get-Command python).Source
$run = Join-Path 'artifacts' ('ostf-tools-handoff-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $run | Out-Null
$report = Join-Path $run 'report.json'
$exports = Join-Path $run 'exports'
$harness = 'examples/sdk/tools-editing/check_draft_startup_adapter.py'
$checks = @('--require-sqlite-checkpoint', '--require-conflicts', '--require-restart',
  '--require-discovery', '--require-discovery-refusals', '--require-explicit-choice',
  '--require-renewed-approval', '--require-identical-copies', '--require-initialize-trace')
& $python $harness --host-adapter $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py `
  --host-build 'Python SQLite reference adapter (fixture)' --adapter-arg=--sqlite `
  --source-commit $repoCommit --evidence $report --artifacts $exports @checks
if ($LASTEXITCODE) { throw 'Reference adapter run failed' }
& $python $harness --source-commit $repoCommit --verify-evidence $report --artifacts $exports `
  --verify-adapter-executable $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py @checks
if ($LASTEXITCODE) { throw 'Reference evidence verification failed' }
```

要在另一台机器上重新验证，请检出记录的提交并保持工作区干净。生成独立 DAW 的报告时，使用该 DAW 的适配器命令和实际构建名称。仅当适配器提供参考检查点结构时才使用可选的 SQLite 检查。将适配器哈希、DAW 构建和宿主日志与 report.json、exports 一起保留。

使用 `--require-initialize-trace`，测试工具会保留主要编辑用例的初始化请求和响应。回放会核对请求 ID、宿主能力、工具身份、协商操作、设置架构和记录摘要。历史报告可以在无此要求时回放。

传入 `--verify-adapter-executable` 或 `--adapter-script` 在离线复核时比较对应的本地文件及报告中的 SHA-256。检查只读取文件，无需运行。实时用例执行前后都会按字节计算适配器可执行文件和脚本的哈希。若在其他平台使用这些选项，需要原始文件的副本。省略这些选项仍可验证保存的结果，无需比对本地适配器文件。

要让两个参考宿主使用隔离安装，请将 `OSTF_TEST_INSTALLED_NPM` 设为已安装 npm 软件包的目录，并将 `OSTF_TEST_INSTALLED_PYTHON` 设为 wheel 的安装目录。采集和回放时保留这些环境变量。如果请求的安装不存在，参考宿主会报错。

报告记录各参考 SDK 的加载方式。对于已安装的 SDK，还记录包名、版本以及已安装文件清单和内容的 SHA-256。npm 指纹覆盖 `package.json` 和 `dist/`. Python 指纹覆盖 `ostf_sdk/` ，其中排除字节码缓存。使用 `--verify-reference-packages` 并使用采集时的环境，即可在离线验证中比较标识。复查旧报告时可省略该选项。

生成和验证报告时，通过 --source-commit 指定当前检出的完整提交标识。报告包含检查器、参考宿主、启动检查和测试工具的源文件哈希。这些源文件中的 CRLF 会先转换为 LF 再计算哈希。CI 使用检出的提交，并把报告和保留的文件放入 Editing Profile 工件。

添加 --require-discovery 时，将有序搜索根目录和已保存的工具引用交给适配器，不提供预选候选项。通过 discoverySelection 报告选中的工具 ID、版本、根目录优先顺序和候选项数量。检查器要求选中首个符合条件的根目录中的最高兼容版本，然后验证启动、编辑、保存、重新打开和撤销。

添加 --require-discovery-refusals 可测试工具缺失以及两个相同优先级的兼容构建冲突。这些用例使用适配器自己的扫描流程。诊断返回 unavailable 或 conflict，并在 discoveryResolution 中记录保存的实例 ID、结果和候选项数量。检查器确认保存的引用与项目保持原样，未记录工具启动、输出或撤销条目。

将 --require-explicit-choice 与 --require-discovery-refusals 一起使用，可以通过在宿主中选择已审查的软件包来处理冲突。本地 preferredDescriptor 必须指向当前符合条件的候选项。宿主在启动前核对本地授权。首选候选项不兼容或缺失时返回 selection-unavailable。项目保留原先保存的工具引用。

将 --require-renewed-approval 与 --require-explicit-choice 一起使用，可测试授权后所选可执行文件发生变更的情况。旧授权必须返回 approval-required，保留项目且不启动工具。下一次尝试使用针对变更后软件包的授权，并使用相同的已保存引用完成编辑和撤销。

在独立 DAW 中测试时，请使用 DAW 实际的描述符扫描、授权与进程启动流程，验证运行时能力协商，再使用 DAW 自身的预览、保存、重新打开和撤销。将 DAW 构建信息与事务日志随报告保留。命令测试检查报告的选择及导出结果。平台安装程序与发布者身份需要另行验证。

同时指定 --daw-executable 和 --daw-log，可将 DAW 可执行文件和事务日志绑定到启动报告。请指定 DAW 本体的可执行文件，并让适配器在采集结束前将日志写入磁盘。检查器比较用例执行前后的可执行文件，并要求日志非空且在本次测试中生成或变更。离线验证时，对保存下来的文件使用同样两个选项。哈希用于标识所提供的文件。请结合事务日志和导出的结果核查 DAW 的操作。

添加 --require-identical-copies 可比较两个相同的安装包与仅低优先级软件包发生变化的一对安装包。相同软件包应选择优先根目录并完成编辑。内容存在差异的一对应报告 conflict，并保留项目、保存的引用和撤销记录。

<a id="stage-and-publish-a-tool-in-a-discovery-root"></a>
### 在搜索根目录中暂存并发布工具

运行 python examples/sdk/tools-editing/test_publish_staged_tool.py -v。参考安装程序在暂存目录中验证安装包，再次核对已审核的包标识后，将其移到同一个工具目录下的版本目录。扫描会跳过暂存安装包。协作的安装程序使用发布锁。测试涵盖内容变更、版本路径已占用、锁已存在和暂存目录位于其他根目录等情况。原生安装程序集成和断电后的持久性仍待验证。

安装中断后，调用 `inspect_publication` ，传入原始根目录、工具 ID、版本、暂存路径、目标环境和已审核的包标识。 `ready-to-publish` 表示暂存副本匹配， `published` 表示已安装的副本匹配。 `conflict` 表示两个路径同时存在，或剩余安装包的内容已改变。 `missing` 表示两个路径均不存在。 `publication-busy` 表示锁正被持有或存在旧协议标记。检查会保留安装包文件，并将文件系统和验证错误返回给调用方。

协作安装程序在固定路径保留锁文件，并在操作期间持有操作系统文件锁。进程退出后，下一个安装程序可直接核对暂存或已安装的副本。测试分别在版本目录移动前后退出子进程并核对已审核的包，同时验证锁被持有时另一个进程会被拒绝。共享可写根目录前，请更新所有协作的安装程序。如果该工具留有旧协议的标记，新版会暂停操作。切换前请停止使用旧协议的安装程序。

同一测试也检查如何停用已经审核的安装版本。安装程序使用发布锁，再次核对包标识，并将包移动到同一工具目录下的隐藏停用目录。发现程序不再列出该版本，文件保留以供日后清理。固定版本引用变为不可用，兼容区间可选择其余版本。如果移动失败，原安装版本仍可发现，并可用现有引用稍后重试。

如果保留的版本仍与已审核的包一致，参考安装程序可将其恢复到原发现根目录。恢复使用发布锁，并要求该版本的路径空闲。精确引用可以重新解析，现有本地批准也与恢复后的包匹配。测试还检查包内容被修改、锁被占用、版本路径被占用及从其他根目录恢复的情况。标准输入输出测试使用恢复后的工具在独立 Core 和 OSTFP 中应用并撤销编辑。

<a id="initialize-a-tool-over-draft-framed-stdio"></a>
### 通过草案的带帧标准输入输出初始化工具

运行双宿主测试前，请先构建 TypeScript SDK。

运行 python examples/sdk/tools-editing/test_draft_stdio.py -v。测试宿主解析已保存的引用，再从临时包显式启动独立 Python 工具。它核对初始化响应 ID、传输版本、所选工具标识、运行时能力和设置模式。测试工具分多次写入帧头和正文，测试也覆盖无效帧和超时。

初始化后，宿主把 SDK 请求的原始字节和已保存设置放入力度提案请求。现有 Editing Profile 宿主验证独立 Core 与 OSTFP 的取消预览、应用、重新打开和撤销。工具拒绝提案或返回错误的响应 ID 时，项目及撤销历史保持原样。

测试先将发行包复制到暂存目录，并确认扫描未发现候选项。审核并发布软件包后，测试解析已保存的引用，并验证选中的字节与同一份本地授权一致。两个宿主均从发布目录启动可执行文件。

测试将同一工具和已保存引用交给 Python 与 JavaScript 参考宿主。每个宿主独立处理帧并启动自己的测试进程。测试在两种格式中核对 SDK 请求和提案的字节、编辑后的乐曲数据与保留的包成员，以及项目和撤销结果。

重新安装测试先移除原先的临时安装，确认保存的引用无法解析。随后将相同的软件包安装到另一个搜索根目录，并使用原有的保存设置和本地授权恢复编辑。两个宿主比对独立 Core 和 OSTFP 的应用、重新打开及撤销结果。

JavaScript 参考宿主在启动已选中的工具候选项之前重新检查 edit-transaction。测试将具备提交能力的宿主选中的候选项交给缺少该能力的宿主，验证后者不会启动工具进程，也不会修改乐曲或撤销历史。

<a id="preserve-an-unresolved-tool-reference-during-a-project-save"></a>
### 保存项目时保留未解析的工具引用

构建 TypeScript SDK 后，运行 python examples/sdk/tools-editing/test_saved_reference_persistence.py -v。测试保存独立 Core 和 OSTFP 的标题编辑，再使用测试引用文件在另一个目录重新打开结果。工具缺失或不兼容时，两个 SDK 的编辑都保留引用的原始字节，包括设置及未知字段。

测试 OSTFP 可用可选的不透明元数据文档保存引用。两个正式版读取器都会返回原始文档。两个候选版标题写入器都拒绝保存该包，并保留原始字节。草案仍须确定包文档的角色和写入契约。

<a id="check-a-standalone-score-and-its-companion"></a>
### 检查独立 Score 与附属文档的绑定

两种配套文档草案共用 instances 数组。独立 Core 通过乐曲的精确 SHA-256 关联。OSTFP 通过包含该成员的 Manifest 项目 ID 关联，并通过带有成员摘要的可选 metadata 声明读取。宿主使用设置前验证实例 ID 唯一性和关联。示例与已发布的 A path into the chorus 演示匹配。OSTFP 示例是参考测试包中的 JSON 成员。 [配套文档草案架构](../../../../../../examples/sdk/tools-editing/ostf-tool-companion.schema.json) · [独立 Core 示例](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-standalone.example.json) · [OSTFP 示例](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-ostfp.example.json)

关联检查器对所选形式只接受一个关联字段。它与选择器共用已保存引用的检查规则，包括版本范围的顺序、必需操作，以及存在设置时所需的设置值。无效实例会报告其在数组中的位置。有效的未知字段和设置值保持原样。

运行 python examples/sdk/tools-editing/check_reference_binding.py SCORE REFERENCE，显式指定两个路径。测试文档使用 scoreSha256 将引用与独立 Score 的确切字节绑定。成对移动或重命名仍能匹配。替换或编辑 Score 时会报告 score-mismatch 并暂缓使用引用。

独立 Score 写入器需一并提交新 Score 和更新后的哈希，或在关联设置前恢复中断的保存。OSTFP 草案拟使用带自身内容摘要的已识别可选 Manifest 文档，使无关的 Score 编辑保持引用字节稳定。现有不透明元数据测试展示了该提案要处理的写入限制。文件名与文档角色仍待草案决定。

如需进行只读恢复检查，请添加 --previous OLD_SCORE OLD_REFERENCE 和 --intended NEW_SCORE NEW_REFERENCE。保留的两对文件均须通过哈希校验。若当前一份文件已更新而另一份仍为旧版，命令会指出余下需要替换的文件。出现意外字节时会报告冲突。实际应用恢复计划前，写入器需要锁定并重新核对两个当前文件。

运行 python examples/sdk/tools-editing/test_draft_reference_checkpoint.py -v，验证宿主内部的 SQLite 方案。宿主在同一个检查点修订中保存 Score 及其附属文档。测试覆盖重新打开数据库、按操作 ID 重试已提交的保存、并发保存、拒绝过期撤销以及从当前修订撤销并精确恢复上一对文件。如何从该检查点发布两个可移植文件仍是单独的草案决策。

运行 python examples/sdk/tools-editing/test_draft_reference_export.py -v，验证向宿主拥有的新目录发布。草案写入器保留目标修订及两个摘要，重试时补写缺失文件，核对两份数据后生成完成标记。草案读取器检查标记和两个文件后返回这一对。测试覆盖任一文件写入后的中断、复制已完成目录、内容冲突以及检查点变化。断电耐久性和覆盖现有目标需另行设计与验证。

<a id="bind-the-ostfp-companion-to-the-package"></a>
### 将 OSTFP 伴随文档与包关联

运行 python examples/sdk/tools-editing/test_ostfp_reference_binding.py -v。现有版本读取器根据声明的摘要验证测试成员，草案读取器再将伴随文档的 projectId 与 Manifest 核对。与引用无关的 Score 编辑可保留伴随文档的原始字节，复制到另一项目 ID 的包中时，引用保持未解析。

测试分别使用原始和编辑后的 Score 组装包，以验证拟议的关联关系。主动分叉到新项目 ID 时需要明确决定是否继承设置。

兼容性测试比较 metadata 下的实验性 OSTF-Tool-References family 与新增 toolReferences 角色。两种现有读取器均可打开 metadata 形式并将其字节作为不透明内容保留，但均拒绝新角色。设置 required 会让现有读取器将其标记为未解析的必需文档。

草案建议在可选 metadata 下定义专用 family。未来写入器可核验 family、项目 ID 和成员摘要，并在无关的 Score 编辑中保留成员原始字节。现有标题写入器拒绝保存所测包并保留原件。family 和写入契约仍属草案。

候选版及公开布局中的 Manifest 架构接受 metadata 角色下的实验 family，并拒绝新的 toolReferences 角色。语法允许设置 required。提议的工具配置要求 required false，以便包能够携带当前不可用工具的设置。

初步的标题编辑契约要求只有一份已知的伴随文档，其声明的 family 和版本相符，角色为可选 metadata，项目 ID 匹配且成员摘要通过验证。写入器应保留文档字节及其声明，并更新编辑后的 Score 摘要。范围外的不透明文档继续遵循现有写入规则。这项实验保持已发布架构和写入行为。

| Manifest 声明 | 当前版本读取器 | 当前候选版曲名写入器 |
| --- | --- | --- |
| `metadata`, `required: false` | 保留不透明成员的字节 | 拒绝该软件包 |
| `metadata`, `required: true` | 保留字节并标记未解析的必需元数据 | 拒绝该软件包 |
| `toolReferences` 角色 | 拒绝 Manifest | 拒绝该软件包 |

运行 python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --plan-title-write 检查草案中的配套文档条件。draft-companion-eligible 会报告应保留的成员路径和摘要。命令只读取乐曲与 ZIP。额外的不透明文档、重复引用、必需元数据、项目 ID 不匹配或摘要不一致都会使检查不通过。当前写入器仍会拒绝这些测试用包。

运行 python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --prepare-companion INSTANCES_JSON，可从已保存工具引用数组准备包成员及其可选 metadata 声明。命令返回精确的 memberUtf8 字符串、声明和输入包的 sourceSha256。校验摘要时将成员字符串按 UTF-8 编码，并将提案绑定到该输入包。已存在的引用文档、被占用的路径和重复实例 ID 都会被拒绝。命令保留原 OSTFP。

运行 python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-companion PROPOSAL_JSON COMPOSED_OSTFP，将准备好的成员与单独组装的软件包对比。检查要求输入包精确匹配、声明与成员字节符合提案，并且 Manifest 以外的原有成员内容不变。Manifest 唯一的变更是追加该声明。两个软件包均以只读方式检查。

Run `python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-title-edit TITLE EDITED_OSTFP` 将编辑后的包与独立 Core SDK 写入器生成的确切标题修改进行比较。检查要求仅修改 Score 的标题值及其在 Manifest 中的摘要，并验证 Tool 附属文档和其他成员均保持原样。两个包均以只读方式打开。

曲名编辑计划和核验要求 Tool 附属文档是 Manifest 中唯一的文档。含有 Production Session 或其他已识别附属文档的项目在计划中返回 `additional-companion-document` ，并且超出曲名编辑核验的范围。其他不透明文档仍使用单独的 `additional-opaque-document` 诊断。参考测试还确认，两个现行 SDK 曲名写入器都会拒绝含有 Tool 附属文档草案的测试项目，错误代码为 `SDK.UNSUPPORTED_FORMAT`.

<a id="check-the-adapter-command-with-the-reference-host"></a>
### 使用参考宿主检查适配器命令

使用 Node.js 参考宿主检查适配器的调用方式和报告输出。此项测试使用测试模块，报告记录参考宿主构建。每次运行使用新的报告文件名。

```powershell
$NodeHost = (Get-Command node).Source
$ReferenceHost = (Resolve-Path examples/sdk/tools-editing/host.mjs).Path
python examples/sdk/tools-editing/check.py `
  --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-arg $ReferenceHost --host-build "Node.js reference host (fixture)" `
  --evidence artifacts/daw-tools-reference-evidence.json --artifacts artifacts/daw-tools-reference-artifacts
```

<a id="verify-project-wide-reopening-from-an-external-host"></a>
### 验证外部宿主的工程重新打开

使用包含两个可写插件实例的测试工程。在第一个实例保存有效编辑后、返回回复前，以第三个值保存更新的检查点。让原生回滚成功。记录下面的 MCP 调用，并在每个阶段从存储导出胜出的 OSTFP。

| 阶段 | MCP 调用顺序 |
| --- | --- |
| 已阻止 | 旧宿主依次调用 read_catalog（第一个）、apply_change（第一个）、read_change_receipt（第一个）、read_catalog（第一个）、read_catalog（另一个）、preview_change（另一个）、apply_change（另一个）。 |
| 重新打开后 | 新宿主依次调用 read_catalog（第一个）、read_change_receipt（第一个）、undo_change（第一个）、read_catalog（另一个）。两次查询回执和重新打开后的撤销均使用首次应用的请求 ID。 |

在 trace.json 中使用 kind ostf-tools-mcp-reopen-gate 和 version 1。记录准确的 hostBuild、将实例 ID 映射至 channelId 与 deviceId 的 deviceBindings，以及 blocked 和 reopened 观察记录。每个阶段的 calls 包含 tool、arguments、reply，ostfp 包含 sha256 和 byteLength。reply 使用 MCP 的 structuredContent，工具名省略 ostf_。

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp
```

检查器核对两个设备、归档中的状态绑定和胜出 OSTFP 的精确内容。跟踪记录宿主实际返回的回复。要证明 DAW 中的保存竞争与音频行为，请附上宿主的事务记录和音频测量结果。

给 check_parameter_mcp_saved.py 提供 --reopen-evidence DIRECTORY 时，Windows 参考用例会按 SQLite 日志模式写出示例跟踪和两个 OSTFP 导出文件。

<a id="verify-recovery-after-the-host-closes-the-session"></a>
### 验证宿主关闭会话后的恢复

使用同样的双设备保存竞争，让原生回滚失败并使宿主关闭会话。保留相同的跟踪字段，并将 kind 设置为 ostf-tools-mcp-closed-session。将已关闭宿主的调用记录在 blocked 中，沿用上面的 reopened 观察记录与检查器。

通过旧连接依次读取第一个和另一个实例的目录，然后应用到第一个实例。查询该应用回执、列出实例，并按相同顺序读取两个目录。接着在另一个实例上预览和应用，最后使用上一发布修订和新的请求 ID 撤销第一个实例的编辑。

检查器要求关闭后实例列表为空、目录为 null，回执查询、预览、应用和撤销均返回拒绝。在新连接中检查新的项目标识、稳定的设备标识、最新参数值及相同的 OSTFP 导出。参考用例将关闭会话样本写入每种日志模式证据目录下的 closed/。

如果中断编辑从未提交且没有其他保存，使用 kind ostf-tools-mcp-interrupted-save 和会话关闭时的调用顺序。将编辑前的检查点导出为 original.ostfp，并在 originalOstfp 中记录其标识。运行检查器时传入 --original-ostfp original.ostfp。检查器将三个归档与原文件核对，并要求重新打开后保持编辑前的参数值。参考用例会在每个日志模式的 interrupted/ 下写出这些证据。

<a id="verify-a-fresh-apply-and-undo-after-reopening"></a>
### 验证重新打开后的新应用与撤销

在新会话中使用重新打开后的目录创建有效提案。依次记录应用、查询回执、两个目录、撤销、查询回执与两个目录，每次先读取编辑目标。将调用记录在 retry 中，把导出文件标识写入 appliedOstfp 和 undoneOstfp。检查器验证应用改变了目标设备的保存状态，保留另一设备的状态，撤销逐字节恢复重新打开后的 OSTFP。

如果跟踪含有 retry，请传入 --retry-ostfp applied.ostfp undone.ostfp。Windows 参考用例将此扩展与 original.ostfp 一起导出到 interrupted/。

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp --original-ostfp original.ostfp --retry-ostfp applied.ostfp undone.ostfp
```

重试用例保留 OSTFP 成员路径和目标设备状态绑定。应用可以更新目标状态成员、Manifest 和 Production Session。检查器比较包括 Score 与录制音频在内的其他成员的原始字节。

在 Manifest 和 Production Session 中，重试检查器仅允许更新目标状态的摘要与字节长度，以及 Manifest 中相应的 Production Session 摘要。JSON 空白和对象键顺序可以不同。通道设置、绑定和其他编写的值均保持不变。

<a id="verify-project-sync-in-the-same-daw"></a>
### 在同一个 DAW 中验证 Project Sync

打开同一个 VST3 Tool 的两个实例。检查程序向适配器提供含音频的 OSTFP，以及带有 `mode: "project-sync"`、原生加载器与模块路径和力度编辑选区的用例。适配器通过 DAW 的控制路径执行操作，将 `project-sync.json`、`saved.ostfp` 和 `reopened.ostfp` 写入指定的输出目录。

```powershell
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-evidence.json
```

在实际运行命令中添加 `--artifacts artifacts/daw-project-sync-exports`，即可将原始跟踪记录和两个 OSTFP 导出文件保存在新目录中。若要在不启动 DAW 的情况下重新核验，请传入该目录和原始报告。检查器会比对三个文件的 SHA-256，将报告中的记录与 `project-sync.json` 核对，并重复执行 Project Sync 和 OSTFP 检查。

验证器精确比较已保存 Score、Production Session 和 Manifest 中的十进制数值。128.5 和 128.5000 等等值表示均可接受。在这项力度编辑测试中，即使很小的速度变化也属于意外编辑。

跟踪与报告必须使用无歧义的 JSON。存在重复键或解码时数值发生变化即拒绝。观察视图中的音符零位置可以写为 0 或 0.0。布尔值无法通过该比较。

```powershell
python examples/sdk/tools-editing/check_project_sync.py --verify-evidence artifacts/daw-project-sync-evidence.json --artifacts artifacts/daw-project-sync-exports
```

DAW 也可以用自己的测试运行器输出跟踪和检查点文件，再将该目录交给离线导入器。此路径使用同一测试样例，并在报告中记录 `captureMode: "imported-exports"`。操作人员提供 DAW 构建名称。报告记录已验证的导出文件标识。

```powershell
python examples/sdk/tools-editing/check_project_sync.py --from-exports --artifacts artifacts/daw-project-sync-exports `
  --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-imported.json `
  --require-storage-revisions --require-native-wire
```

要在同一份报告中记录 DAW 可执行文件和事务日志的标识，请添加 `--host-evidence HOST_EXECUTABLE TRANSACTION_LOG` 进行记录或导入时使用此选项。离线验证时，用同一选项提供相同的文件来核对其哈希值。请将 DAW 的实际运行记录和宿主端事务日志与导出文件一并保留。

实时适配器退出前必须创建或更新非空事务日志。导入接受已保留的非空日志，并与导出文件一起记录日志标识。请将日志中的 DAW 操作与跟踪记录及已保存项目核对。

采集、导入或重放时，同时使用 --require-host-transactions 和 --host-evidence 来核对结构化 DAW 日志内容。格式为 OSTF-Tools-Project-Sync-Host-Transactions 版本 1。JSON 包含 format、version、hostBuild 和 events。hostBuild 与 --host-build 使用相同的构建名称。日志上限为 65,536 字节，使用 Project Sync 跟踪版本 5。

按表中顺序记录八项事件。每项包含 stage 和 DAW 的整数 projectRevision。edit、stale、denied 和 retired 还应包含 proposalId 和 outcome。对于 edit 之后的每项事件，在 export 中记录文件名，在 storageRevision 中记录存储修订标记，在 sha256 中记录导出文件的哈希。

| Stage | 检查点导出 |
| --- | --- |
| `edit` | — |
| `save` | `saved.ostfp` |
| `undo` | `undone.ostfp` |
| `stale` | `stale.ostfp` |
| `denied` | `denied.ostfp` |
| `redo` | `redone.ostfp` |
| `reopen` | `reopened.ostfp` |
| `retired` | `retired.ostfp` |

通过 DAW 自身的编辑与保存路径采集事件。审计将宿主日志与适配器跟踪和已验证导出比对。请将原始日志和可执行文件与报告一同保留，以便离线核对 hostTransactionAudit。

启用事务审计进行实时采集时，测试用例会提供带有 path 和 hostBuild 的 hostTransactions。适配器退出前须将结构化日志写入该路径。参考适配器在编辑进程记录编辑和已保存的检查点，再在新进程记录重新打开的检查点和旧订阅的拒绝。参考适配器以独占方式创建日志，请使用新路径。

要用 SDK 参考主机测试同一条证据核验流程，请使用 `project-sync-evidence-host.mjs`。原生 VST3 生成编辑提案，两个 SDK 客户端读取授权视图，SQLite 提供保存与重新打开的 OSTFP。请指定按前文构建的原生加载器及编辑配置测试 VST3。

适配器在一个 Node.js 进程中完成编辑和保存。该进程退出后，新进程从 SQLite 检查点读取项目，为音符和音高视图建立新的订阅，并导出重新打开的 OSTFP。参考适配器还会逐字节核对保存时和重新打开后导出的 OSTFP。

运行参考宿主时，将 OSTF_TEST_INSTALLED_NPM 指向隔离安装的 npm 包目录，将 OSTF_TEST_INSTALLED_PYTHON 指向 wheel 的安装目录。Node 适配器及其子进程使用已安装的 JavaScript SDK，验证器使用已安装的 Python SDK。运行报告记录所配置包的指纹，包括 npm 中的 SQLite 存储代码。复查时使用相同安装目录并指定 --verify-reference-packages，即可核对所记录的指纹。

```powershell
$NodeHost = (Get-Command node).Source
$SyncHost = (Resolve-Path examples/sdk/tools-editing/project-sync-evidence-host.mjs).Path
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-script $SyncHost --host-build 'SDK reference with native VST3 proposal' `
  --evidence artifacts/reference-project-sync.json --artifacts artifacts/reference-project-sync-exports
```

使用结构化日志运行参考宿主时，将以下选项添加到命令。

```powershell
--host-evidence $NodeHost artifacts/reference-project-sync-transactions.json --require-host-transactions --require-native-wire
```

用途 `--adapter-script` 用于由解释器运行适配器的情况。报告分别记录脚本和可执行文件。离线复核时， `--verify-adapter-executable`, `--adapter-script` 和 `--verify-native LOADER MODULE` 将本地文件与登记的哈希进行比对，无需执行这些文件。实际运行在发布报告前也会再次检查同一批文件。省略这些参数时，仍可核验以前保存的报告。

Windows 的 tools-vst3-project-sync 作业构建 Editing Profile VST3 测试组件，并将报告、跟踪和 7 个已验证的 OSTFP 文件保存为 windows-project-sync-evidence。Linux 的 tools-checkpoint-evidence 作业启用保存修订验证，对这些记录进行离线复核。

采集与离线验证时指定 --require-history，以要求版本 2 的记录。它在现有导出之外增加 undone.ostfp、denied.ostfp 和 redone.ostfp。Undo 与 Redo 后分别保存并导出。编辑被拒绝后直接导出已有的 Undo 保存点。验证工具检查 Undo 后的原始力度、拒绝后逐字节相同的包，以及 Redo 和重新打开后的编辑力度。

采集与离线验证时指定 --require-stale，以使用含历史校验的版本 3 记录。Undo 后，具有权限的编辑连接使用新提案 ID 提交修订号为 1 的原力度提案。记录 stale-revision，直接导出 stale.ostfp。验证工具要求此阶段没有通知或读取，并逐字节比较 stale.ostfp 与 undone.ostfp。

实时采集和离线复核时使用 --require-reopen-isolation，以启用第 4 版跟踪。宿主以修订号 1 重新打开项目后，使用旧编辑器订阅和新会话的修订号 1，提交一份将已保存力度从 90 改为 80 的新提案。在 retired 阶段记录 stale-subscription。直接从现有保存点导出 retired.ostfp，无需再次保存。验证器要求没有新通知或读取，并逐字节比较 retired.ostfp 和 reopened.ostfp。

实时采集和离线复核时使用 --require-storage-revisions，以启用第 5 版跟踪。在 checkpoints 对象中，以每个 OSTFP 导出文件名为键，记录读取导出所用保存点时取得的 revision 和 sha256。revision 是 1 至 256 个字符的字符串，前后不得有空白。即使字节与过去的保存结果相同，每次成功保存也必须使用新值。首次保存、撤销后保存和重做后保存的修订标识各不相同。stale 和 denied 导出保留撤销后的保存修订。重新打开时保留重做后的保存修订及原始字节，拒绝旧订阅的提案后仍保留重新打开时的保存修订。验证器只判断标识是否相等，宿主可以采用自己的保存修订机制。

CI 采集与复核均通过 `--source-commit` 传入完整的 Git SHA。离线复核除检查导出文件外，还核对报告所记录的提交与验证脚本自身的 SHA-256。复核早期报告时可省略此选项。

传入 `--require-native-wire` 在采集和重放时使用此选项，要求保留原始 VST3 描述符、请求和提案 JSON。检查程序依据描述符协商能力，将请求与测试音符核对，并确认响应与跟踪记录中的已提交编辑一致。请与导出的 OSTFP 一起保留这些文件。离线重放无需启动宿主即可核验证据。

对于有状态的 Tool，请使用 `--vst3-state CLASS_ID FILE` 以在采集时恢复组件状态，并在重放时验证其标识。使用 `--single-note` 用于在 Tool 对所有选中音符应用设置时采集。相邻音符保持未选择，作为对照。

使用与编辑检查程序相同的末尾参数和可选的 `--adapter-arg`。保存时导出 `saved.ostfp`，通过 DAW 重新打开后导出 `reopened.ostfp`。检查程序会核对 Score、绑定的 WAV、Manifest 和 Production Session 的摘要。

| 阶段 | 修订号 | 观测内容 |
|---|---|---|
| `open` | 1 | 两个 Tool 通过各自的订阅读取力度 100。 |
| `edit` | 2 | 使用编辑权限应用提案。两个 Tool 均收到通知并读取力度 90。 |
| `narrow` | 2 | 将观察者的订阅改为仅读取音高，读取音高 77。 |
| `late` | 2 | 重放旧订阅的通知与音符响应。当前的两个订阅均无操作。 |
| `save` | 2 | 导出实际保存的工程。两个 Tool 均未收到通知，也未再次读取。 |
| `undo` | 3 | 两个 Tool 均收到通知。编辑者读取力度 100，观察者读取音高 77。 |
| `denied` | 3 | 用新的提案 ID 和仅限音高的权限提交提案。两个订阅均无操作。 |
| `redo` | 4 | 两个 Tool 均收到通知。编辑者读取力度 90，观察者读取音高 77。 |
| `reopen` | 1 | 重新打开已保存的工程，通过两个新订阅读取视图。 |

以 `{"traceVersion":1,"stages":[...]}` 开始跟踪记录。每个阶段记录 `stage`、`revision`、`subscriptions` 中的 `editor` 与 `observer` ID，以及 `notices` 和 `reads` 数组。通知包含 `subscriptionId` 和 `projectRevision`。每条读取记录还包含 `minimumRevision` 和 `view`，其中保存带有所选 Score 音符的 `{"notes":[...]}` 或 `{"pitch":77}`。把首次捕获记录为该阶段修订号下的读取。无操作的阶段使用空数组。在 `late` 阶段，`replayed.notice` 与 `replayed.reply` 包含已停用的订阅 ID 及其工程修订号，响应还包含原始 `view`。在 `edit` 与 `denied` 阶段，`attempt` 包含提交方的 `subscriptionId`、`proposalId`、返回的 `proposal` 与实际观测到的 `outcome`（`committed` 或 `not-authorized`）。

检查程序会保留提交的跟踪记录，以及导出文件、测试模块、检查程序、适配器、加载器和 Tool 的哈希值。要证明外部 DAW 的行为，需要在实际 DAW 中运行并保留原始记录。请将这些记录与编辑配置文件报告一同保存。

两份导出文件还必须能通过当前 SDK 的版本读取器打开。无论直接采集还是离线复核，读取器都会检查 OSTFP 的 ZIP 布局和文档绑定。此测试将每份导出的归档大小和解包大小分别限制为 100 万字节，条目数限制为 64。

OSTFP 一旦超出归档大小限制，检查器就停止读取。只有 SDK 在解包大小限制内验证包之后，检查器才比较成员。即使替换素材的摘要已更新，只要字节与测试文件不一致，检查就会失败。

[OSTF 工具编辑个人资料](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
<a id="inspect-a-mixed-format-project-inventory"></a>
### 检查包含不同格式的项目清单

运行 python examples/sdk/tools-editing/test_global_mix_inventory.py -v。Python 参考实现从同一项目快照组合轨道、插件位置、路由和已授权的 Parameter Catalog。测试包含乐器、音频、返回、总线和主轨道，以及 VST3、CLAP、AU 标识、并行路径和路由循环。受限视图隐藏未获准的轨道、设备和路径，目录不匹配时拒绝返回结果。测试由模拟宿主提供数据，不加载原生插件。

可选管道方法 read-global-plugin-inventory 无参数。宿主可采集布局并向连接授予清单权限时公布该方法。响应返回同一项目修订下的授权清单，或拒绝和采集不可用的状态。子进程测试在应用现有参数编辑前后以及撤销后读取清单，与直接读取的目录对照，并检查其他设备的数值保持不变。

描述符公开包含现有单实例目录的自包含 JSON Schema。修订号一致性和目录绑定仍需进行语义验证。使用 --require-global-inventory 和 --serve-native-inventory 测试配置运行参数管道检查器，即可验证公开模式，并在应用和撤销前后对照实时 VST3 与 CLAP 目录。参考宿主提供音频轨、乐器轨、返回轨、总线和主轨。原生适配器提供设备参数值。

可选 MCP 适配器通过只读工具 ostf_read_global_plugin_inventory 提供同一快照。调用时传入空参数对象。它公开与参数管道一致的输出模式，并要求宿主向该连接授予清单访问权。原生 MCP 测试在应用和撤销前后对照各设备目录，并验证受限连接无法看到隐藏轨道及其路由。

清单轨道可以包含 trackRole，其中有 ID 和 user、host 或 score 来源。宿主在信息可用时提供轨道级声明的角色。随时间变化的演奏角色仍由 Score 表达。轨道还可以声明音频或 MIDI 输入输出端口，音频端口可附带声道数。路由可指定一端或两端的端口。端点必须指向所属轨道中方向正确的端口，且指定两端时媒体类型必须一致。响应省略未指定的角色和端口。

每个可见插件可以报告元数据来源，以及已知的制造商、产品名和版本。后续操作应使用已加载实例的 ID。stateCapabilities 单独说明宿主适配器能否捕获或恢复不透明状态。各标志均为可选，false 表示已确认不支持。清单不会公开状态字节或授予操作权限。原生测试先验证状态捕获和恢复，再公布标志。测试中的产品名称由参考宿主配置提供。

路由图可通过 externalEndpoints 列出已授权的麦克风输入、监听输出或 MIDI 连接等外部端点。宿主提供项目范围内的不透明端点 ID，并独立于轨道授权端点可见性。宿主输入使用 sourceExternalEndpointId，宿主输出使用 destinationExternalEndpointId。连接至少一端必须是轨道，且两端均获授权时才会显示。轨道一端仍可指定端口，两端均指定媒体时须一致。未获外部端点权限时，响应保持仅包含轨道路由的结构。

<a id="preview-a-global-mix-batch"></a>
### 预览一个 Global Mix 批次

通过参数管道的 preview-global-mix-batch 或 MCP 的 ostf_preview_global_mix_batch 传入提案字符串。获得清单读取许可的连接可调用此只读方法，描述符公布响应模式。示例预览不同轨道上的两个均衡器，并验证修订和撤销记录保持不变。原生 MCP 测试中，可写的 VST3 目标通过检查，只读 CLAP 目标导致批次被拒绝。两个设备的值均保持不变。

<a id="apply-and-undo-a-global-mix-batch-in-the-reference-host"></a>
### 在参考宿主中应用和撤销 Global Mix 批次

运行 python examples/sdk/tools-editing/test_global_mix_transaction.py -v。参考宿主通过能精确捕获与恢复状态的同步设备适配器启用批量事务。确认后，宿主重新检查提案、应用变更、验证回读，并发布一个项目修订。只要项目修订和编辑后的状态一致，发起操作的客户端即可确认一次撤销。

写入或回读验证失败时，主机会恢复所有尝试修改的设备。若无法完全恢复，主机会报告受影响的实例并关闭会话。Windows 原生测试确认了 VST3 和 CLAP 的批量 Apply，以及一次 Undo 将两个设备恢复到原始状态字节。文件保存和实时音频调度另行验证。

如果设备无法提供字节快照，Apply、Undo 和重新加载检查点会在写入前返回 device-state-unavailable。Undo 发布新修订前会核对所有涉及设备的恢复状态字节。失败后，宿主在回滚完成时重新核对所有已采集的设备状态；如果仍有差异，则返回 rollback-incomplete 并关闭当前编辑会话。

参考客户端在应用和撤销时接受请求 ID，并可在同一开放连接中读取已提交的回执。重试应用时须发送相同的提案字节，重试撤销时须指定相同的预期修订。使用同一 ID 提交不同内容或操作会报告冲突。宿主在返回回执前重新核对当前权限。Project Sync 待发布时也可取回已提交的回执。已回滚的尝试没有提交回执，可以重试。

参考主机启用批量事务并授予清单读取权限后，管道和 MCP 会公布 Apply、Undo 和已提交结果查询及其 JSON 架构。Apply 接收提案字符串和 requestId。Undo 接收已提交 Apply 的 projectRevision 和自己的 requestId。查询结果只需要 requestId，无需确认。主机在提交前确认两种修改操作并重新检查权限。安装可选 MCP 依赖后，运行 python examples/sdk/tools-editing/check_global_mix_batch_transport.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE，可从独立进程复现这些调用。

| Operation | 参数管道 | MCP |
| --- | --- | --- |
| Apply | apply-global-mix-batch | ostf_apply_global_mix_batch |
| Undo | undo-global-mix-batch | ostf_undo_global_mix_batch |
| Receipt | read-global-mix-batch-receipt | ostf_read_global_mix_batch_receipt |

运行 python examples/sdk/tools-editing/check_global_mix_batch_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE，在 SQLite DELETE 和 WAL 模式下验证 OSTFP 保存。第一项测试检查重新打开两个设备，以及通过独立进程恢复原始包。第二项测试启用进程内批量主机的保存功能，在公布实时修订和回执前保存两个设备的状态。Apply 和 Undo 可通过匹配的 SQLite 回执恢复丢失的保存响应。提交前失败会恢复两个设备的原生状态。保存结果无法确认时，主机会关闭会话，以便重新打开已持久保存的包。此批量配置不支持单设备写入。

为 check_global_mix_batch_transport.py 添加 --saved，使用管道和 MCP 验证启用保存的主机。独立的 SQLite 连接先提交更新的 OSTFP，使后续批量操作的条件保存失败。主机将两台设备恢复到之前的实时状态，并返回 rolled-back，原因为 save-stale。获胜的包与修订号保持不变。重新载入保存内容是单独的操作。

在受信任的主机控制路径上，reconcile_saved_checkpoint 重新载入刚保存的下一版本并清除上一次批量 Undo。主机验证两台设备恢复后的状态，并重新核对检查点标识，随后推进实时修订。设备恢复失败时，撤销已尝试的修改。如果回滚不完整，主机将关闭会话。重新载入成功时发布一个 Project Sync 修订号。若发布仍待处理，主机在接受下一次编辑前用 flush_project_sync 重试。已保存批次的测试使用两个权限范围独立的 Project Sync 读取端验证此流程。

运行 python examples/sdk/tools-editing/check_global_mix_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE，通过独立的 MCP 客户端取消带保存的 Apply 和 Undo。在 SQLite 提交前取消会恢复两台设备的实时状态，保留上一归档，且不产生回执。提交后取消时，新归档仍然有效，原连接可查询回执或重试，而不会再次写入。

在公布目录或订阅 Project Sync 前调用 SavedGlobalMix.reopen。为新建的 ReferencePluginSession 使用新的项目实例 ID，并保留原有的 SQLite 命名空间。打开会话前，两台原生设备必须从同一个已保存检查点恢复。运行 python examples/sdk/tools-editing/check_global_mix_batch_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE 可验证全新 MCP 主机恢复状态、创建新订阅，并拒绝旧会话的提案。批量回执与 Undo 属于当前会话。重新打开后的 Apply 和 Undo 以已保存的包为基准。

<a id="read-an-effect-chain"></a>
### 读取效果链

使用清单返回的 trackId 和 projectRevision，在管道调用 read-effect-chain 或在 MCP 调用 ostf_read_effect_chain。响应按顺序返回授权可见的效果及其实例 ID、插件 ID 和旁通状态。effects 为空表示当前连接看不到任何效果。隐藏轨道和不存在的轨道均返回 denied。可见轨道的修订号不匹配时返回 stale。supportedOperations 列出当前连接可用的效果链编辑操作，当前参考主机返回空列表。

<a id="preview-an-effect-chain-reorder"></a>
### 预览效果链重新排序

将提案作为 JSON 字符串发送到管道的 preview-effect-chain 或 MCP 的 ostf_preview_effect_chain。草案使用修订 1、操作 reorder-effect-chain 和目标 effect-chain。input 包含 projectId、projectRevision、trackId 及实例 ID 的 before 与 after 数组。两个数组包含相同且不重复的效果 ID。主机检查当前完整顺序，返回 checked 或 unchanged。连接不能读取轨道的全部效果时返回 denied。预览成功时实时效果链和修订号保持不变。

进程内的 ReferencePluginSession 可提供 replace_effect_layout，在串行化控制路径上更新完整布局。适配器提交目标布局后返回 True，比较失败且未写入时返回 False。调用 apply_effect_chain 和 undo_effect_chain 需要明确的轨道 allows_effect_reorder 权限和主机确认。主机会核对完整回读，发现不一致时恢复原布局，恢复失败则关闭会话。Apply 与 Undo 各发布一个修订。

在管道使用 apply-effect-chain、undo-effect-chain 和 read-effect-chain-receipt。在 MCP 使用 ostf_apply_effect_chain、ostf_undo_effect_chain 和 ostf_read_effect_chain_receipt。在目标轨道的 supportedOperations 中检查 reorder。Apply 接收 proposal 和 requestId。Undo 接收已提交编辑的 projectRevision 和新的 requestId。查询回执需传入 requestId。重试时沿用同一提案字节或 Undo 修订，以及原请求 ID。安装可选 MCP 依赖后，运行 python examples/sdk/tools-editing/check_effect_chain_mcp.py 验证外部客户端。

<a id="save-the-new-order-in-ostfp"></a>
### 将新顺序保存到 OSTFP

运行 python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE。参考实现将一条实时轨道的效果实例 ID 绑定到 Production 通道中保存的设备 ID。它修改通道的 deviceIds，并更新 Manifest 中 Production 的摘要。保存时保留原生插件状态、路由、Score 和 WAV。Undo 写回完全一致的上一版归档。另一个 SQLite 连接先保存时，旧修订的 Apply 不会覆盖它。测试核对保存顺序及字节一致性，新顺序下的音频处理另行集成。

持久化编辑应使用 commit_effect_layout 传入适配器，以便在准备修改后、写入 SQLite 前调用主机的检查。运行 python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE，可通过独立 MCP 客户端取消 Apply 和 Undo。提交前取消时，归档和实时顺序都保留在之前的修订。提交后取消时，原连接可恢复回执或重试而不会再次写入。

开始新会话前，通过 SavedEffectLayout.reopen 恢复已保存的效果顺序和绑定的原生状态。保留原有存储命名空间，为项目选择新的实例 ID。运行 python examples/sdk/tools-editing/check_saved_effect_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE，可使用两个独立的 MCP 主机进程复现。重新打开的连接可对恢复后的链执行新的 Apply 和 Undo。旧提案指向已关闭的实例，其回执和 Undo 属于原连接。

<a id="preview-inserting-a-host-offered-effect"></a>
### 预览插入主机提供的效果

启用功能的主机提供 capture_effect_insert_candidates，客户端需获准对目标轨道与插件标识使用 allows_effect_insert。传入 trackId 和 projectRevision，在管道调用 list-effect-insert-candidates 或在 MCP 调用 ostf_list_effect_insert_candidates。响应包含 catalogRevision，以及每个已授权效果的格式、插件 ID 和显示名称。

向 preview-effect-insert 或 ostf_preview_effect_insert 发送修订 1 的提案，operation 为 insert-effect，target 为 effect-chain。input 包含 projectId、projectRevision、catalogRevision、trackId、按顺序列出所有已有效果实例 ID 的 before，以及带有 format 和 pluginId 的 plugin。afterInstanceId 为现有效果 ID，填 null 表示插入第一个效果插槽。checked 响应返回效果间的插入索引。远程预览不会修改效果链。

<a id="apply-an-insertion-inside-the-reference-host"></a>
### 在参考主机中应用插入

为 stage_effect_insert 提供目录项对应的可信工厂及实时布局写入器。主机分配新实例 ID。工厂返回包含后端和丢弃回调的 StagedEffect。客户端调用 apply_effect_insertion 后，主机确认、重新核对候选及后端标识，并验证布局回读，再发布新修订。确认已回滚后通过丢弃回调释放暂存效果。若无法验证回滚，主机关闭会话并将恢复交给宿主适配器。运行 python examples/sdk/tools-editing/check_native_effect_insert.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE 可复现原生示例。

原连接可传入已提交的修订并调用 undo_effect_insertion。主机核对插入后的布局，恢复原先的顺序并完成回读，随后从已连接客户端移除新实例并释放后端。如果撤销失败且被回滚，已插入的效果仍保持活动，可重试。原生测试确认插入和撤销后 VST3 原状态的字节保持一致。

<a id="insert-and-undo-from-an-external-client"></a>
### 通过外部客户端插入和撤销效果

主机已启用且具有轨道权限时，可在管道使用 apply-effect-insert、undo-effect-insert 和 read-effect-insert-receipt。MCP 使用 ostf_apply_effect_insert、ostf_undo_effect_insert 和 ostf_read_effect_insert_receipt。轨道的 supportedOperations 必须包含 insert。Apply 接收 proposal 与 requestId，成功时返回主机分配的 instanceId。Undo 接收已提交的 projectRevision 和自己的 requestId。查询结果接收 requestId。使用相同请求 ID 及相同提案字节或 Undo 修订号，可获取原结果。安装可选 MCP 依赖后，为原生插入示例添加 --mcp 可验证独立客户端。

<a id="save-an-inserted-effect-and-undo-in-ostfp"></a>
### 在 OSTFP 中保存已插入的效果器并撤销

运行 python examples/sdk/tools-editing/check_native_effect_insert.py --saved VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE。Python 参考宿主将一条轨道绑定到一个 Production 通道。确认后，它通过一次有条件的 SQLite 写入保存设备顺序和状态。Manifest 将新状态资源绑定到包中的字节。Undo 逐字节恢复原 OSTFP，并释放插入的实例。示例验证了保存应答丢失、并发保存以及路由、Score 和 WAV 的保留情况。

--saved 测试还会使用本地 VST3 和 CLAP 测试模块启动独立的 MCP 宿主。它将已保存的格式与插件 ID 对照本地许可清单，并从包中恢复 CLAP 增益 75。新连接可看到相同的效果器顺序和实例 ID。原提案、操作回执与 Undo 属于先前的会话。

同一测试将四个 Float32 采样送入增益为 50% 的 VST3。插入后，将单声道输出复制到增益为 75% 的 CLAP 的两个输入。例如输入为 -0.5 时，插入前为 -0.25，插入后与重新打开后每声道为 -0.1875，Undo 后恢复为单声道 -0.25。

运行 python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py --insert VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE，即可用独立 MCP 客户端在插入与 Undo 的保存前后测试取消。保存前取消时检查包保持原样，保存后取消时读取原操作回执。测试使用 SQLite 的 DELETE 和 WAL 两种模式。

<a id="preview-removal-of-an-existing-effect"></a>
### 预览现有效果器的移除

运行 python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE。Python 参考宿主接受以 effect-chain 为目标的 remove-effect 提案，参数包括 projectId、projectRevision、trackId、instanceId 以及准确的当前顺序 before。连接需要获得预览移除与查看整条效果链的权限。对于被引用的 VST3，测试返回 automation 和 sidechain 依赖，已禁用的侧链也会被检测。对于没有这些引用的 CLAP，返回建议的剩余顺序。两种结果均保持工程不变。预览覆盖一个受支持的 Production 配套文档。

同一测试覆盖保存适配器和进程内参考客户端。调用 apply_effect_removal 时传入提案字节，调用 undo_effect_removal 时传入已应用的工程修订号。两项操作都需要宿主确认。适配器在准备移除前再次检查引用，并保留所有状态资源及绑定。宿主将实例从活动目录移出，并保留实例供原连接执行 Undo。Undo 重新接入同一实例，并原样恢复归档。

如果宿主启用移除依赖检查，管道会提供 preview-effect-remove，MCP 会提供 ostf_preview_effect_remove。两者均接收提案字符串并返回相同的只读预览。

宿主启用移除写入时，管道提供 apply-effect-remove、undo-effect-remove 和 read-effect-remove-receipt。MCP 提供 ostf_apply_effect_remove、ostf_undo_effect_remove 和 ostf_read_effect_remove_receipt。Apply 接收 proposal 与 requestId，Undo 接收 projectRevision 与 requestId。使用相同的请求 ID 和完全相同的提案文本或 Undo 修订号重试，可以取回首次结果且不会重复执行。只有仍有权限的原连接能获取操作回执。

取消测试使用相同的四个原生测试路径运行 check_saved_effect_mcp_cancellation.py --remove，在 SQLite 的 DELETE 和 WAL 模式下测试移除与 Undo 提交前后的取消。

保存插入的原生测试还会通过 MCP 移除 CLAP，并在仅有 VST3 工厂的独立进程中重新打开该保存点。测试确认 CLAP 状态资源逐字节保留，同时剩余 VST3 恢复保存的增益和单声道 PCM。

<a id="piano-roll-tools"></a>

<a id="piano-roll-tools"></a>
## 钢琴卷工具

Python分数工作空间和单独的参考工具交换版本 1 JSON▁一个独立的Core 6.0.0 Clip.

```mermaid
sequenceDiagram
  participant H as Workspace host
  participant T as OSTF Tool
  participant S as SQLite score
  T->>H: Operation descriptor
  H->>T: Request with revision and selected data
  T->>H: Proposal with request SHA-256
  H->>H: Validate and show preview for approval
  H->>S: Apply approved change and record Undo atomically
  S-->>H: Saved revision for reopen or Undo
```

| Operation | Target | ▁主机选择 | 工具建议 |
|---|---|---|---|
| `read-piano-roll` | `piano-roll-range` | 音轨、剪贴和出处选择窗口 | 唯相读取. 接收相交笔记并保存窗口中的 MIDI 事件 。 |
| `place-notes` | `empty-note-clip` | 窗口和 host-reserved 说明 IDs | `{noteId,startTick,endTick,pitch}` ▁每个新注释。 ▁一个是空的,启用了有不相重叠的门的相接器 Clip。 |
| `edit-note-gates` | `note-selection` | 窗口和所选投注 IDs | `{noteId,startTick,endTick}` 或 `{noteId,delete:true}` ▁每个已更改的注释。 注意身份区分了相重叠的投出. |
| `edit-midi-event-values` | `midi-event-selection` | 窗口和所选已保存的事件 IDs | `{eventId,before,after}` 用于CC,PC,投管弯曲,通道压力或多声压. 保留位置、类型和地址。 |

用途 `ostf-score-edit tool-describe` ▁为主描述符。 用于保存到的工具描述符 `TOOL.json`电话 `ostf-score-edit tool-request DB OP --base BASE --track TRACK --clip CLIP --ticks START END --tool-description TOOL.json`. 添加重复 `--new-id`, `--note` 或 `--event` 用于相应的编辑。 编辑需要 `edit-transaction`. 读取操作有自己的能力,从不进入写入交易.

回来的 `request` 字符串编码了准确的UTF-8 JSON信封. 发送其字节而不重排 。 其产地 `input` 携带工作空间 `base`, `selection: {trackId,clipId,startTick,endTick,ids}` 相关决定 `notes` 或 `midiEvents` 数组为 IDs 保存的数值. 窗户是 half-open. 笔记 `startTick` 和 `endTick` 保留原有大门. 新建和修改的大门必须适合窗口内部以及支持的剪贴板. ▁如果原门与窗口相交叉,则可能删除该说明。 ID 被明确选中。

回复文件包含 `{requestSha256,changes}`,其中摘要涵盖原始请求字节和 `changes` 包含 1–64 ▁从表格中分出一行. ▁主机供应所有保留备忘 IDs. 请求和答复各有一个 65,536-byte 限制. 编辑时,请打电话 `preview DB OP REPLY.json` 和 `apply DB OP REPLY.json` 具有相同的选择、描述和基础。 附加应用需要预览 `--approve TOKEN`. ▁主机在交易中重新计算并验证请求和候选. 请求不匹配、 停滞基数或停滞的 MIDI 值收益率 `SDK.STALE_ARTIFACT`. ▁不合格的操作、超量选择和无效的有效载荷域在保存前被拒绝。 不变的候选人不会产生退步 。 ▁该工具通过此协议没有路径或工作空间访问.

```sh
python -B examples/sdk/tools-editing/check_piano_roll_tools.py sdk/python/src
```

脚本测试了单独的主机和工具进程,选择和修订检查,所有5个可编辑的MIDI事件类型,在重开后持续输出并精确Undo. Python CLI预览覆盖了独立的Core. 依赖感-意识"Note"编辑,OSTFP编辑,本土插件传输和外部DAW验证有单独的接受要求.

<a id="managed-project-sync"></a>
## 管理项目同步

▁在构建 TypeScript SDK 后从寄存器根中运行 。

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation sync --no-build-isolation
```

[Python▁主机](../../../../../../examples/sdk/tools-editing/managed_sync.py) · [Java 脚本客户端](../../../../../../examples/sdk/tools-editing/managed-sync-client.mjs) · [API](../../../sdk/python/README.md#managed-project-sync-preview) · [单独的本地引用](#verify-the-native-project-sync-binding)

| Revision | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Host | 打开 | 添加缩放 | Undo | Redo | Undo | 新建编辑 |
| Score | A | B | A | B | A | B |

**EN** 开发轮在和谐编辑时保留所选的音符. 缩小到音符会减少比例选择. ▁一个单独的 JS 客户端跳转到版本 3 并拒绝延迟的修订 2. ▁主机拒绝修改 1 ▁即使分数字节再次匹配. ▁一个 in-memory 撤消级别. ▁无外部 DAW 或测试了磁盘回收。

**日本语** 开发轮即使在更改和弦后仍维持所选的音符,而如果将功率缩小到音符上,则可以去除音标选择. JS客户端在另一个过程中会因收到音符而延迟被修订2. 修订1的建议即使恢复分数也会过期. Undo是内存上的一步. Recovery of external DAWs并保存失败是不符合条件的.

**ES** (原始内容存档于2018-10-21) (中文(简体) ). La selección de notas se conserva al editar la armonía. 限制 la vista a notas se pierde la selección de escala.▁中国植物物种信息数据库. JS Rechaza la revisión 2 tardía tras la 3. 互联网档案馆的存檔,存档日期2013-12-21. (原始内容存档于2017-03-29). La revisión 1 cuduca aunque compicdan los bytes. 回忆录中的 " 迪斯科舞厅 " 和 " 迪斯克舞厅 " (Sin DAW Externo ni recuperación en Disco)

**中文** ▁在和谐编辑后保留选中的注释 。 ▁当权限被缩小为注释时, 清除大小选择 。 ▁在修订3之后,独立的JS客户拒绝推迟修订2。

<a id="stored-project-sync"></a>
## 存储的工程同步

运行 [管理的项目同步命令](#managed-project-sync) ▁要执行
[SQLite 消费者](../../../../../../examples/sdk/tools-editing/stored_sync.py) ▁对已安装的 Python 开发轮。
[API和追回规则](../../../sdk/python/README.md#stored-project-sync-preview) · [收款参考示例](#recover-a-lost-save-response-by-operation-id)

| 储存修订 | 1 | 2–3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- |
| Writer | Create | ▁其他窗口 | 丢失回复后重试 | 撤消, 回复已丢失 | ▁其他窗口 | 重新打开的主机 |
| 存储分数 | Original | Original | Edited | Original | Edited | Original |

**EN** 相冲突的保存将本地编辑留给内存 。 ▁在丢弃前先审查两个版本. 重放修订稿5的收条不能覆盖修订稿6. ▁未保存的编辑无法幸存到会话的闭幕.

**日本语** ▁即使保存相冲突,编辑中的分数仍然在内存中.▁在丢弃前检查两个内容. 修订版 6 将不会被覆盖,即使重新查询修订版 5 保存的结果. Unsave 编辑在会话关闭时丢失 。

**ES** (原始内容存档于2018-10-12). Un coflicto conserva la edición local en memory. 修改 Antes de descartarla 版本。 5号协议没有6号协议。 (原始内容存档于2018-09-21) (英语). Los Cambios sin guardar se pierden al cerrar la sesión.

**中文** 有待保存的保存时间仍然存在。 一本供双方使用的书。订正本5《订正生存订正本》6. 关闭通知没有保存。
