<a id="c-sdk-development-preview"></a>

# C++ SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/cpp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/cpp/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/cpp/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/cpp/README.md)



<a id="ostfp-stable-reading"></a>

<a id="stable-ostfp-reading"></a>
## 平稳 OSTFP 读取

稳定的源合同包括OSTFP 1.4.0/Core 5.4.0和OSTFFP 2.0.0/Core 6.0.0读取. ▁它覆盖了ZIP32,并配有被支持的存储或Deflate成员以及ASCII路径. ▁项目编辑,媒体回放,ZIP64和所剩接口有单独的范围.

用途 `inspectOstfpReadOnly` 用于内存或 `readOstfpReadOnly` 给一个主流。 支持的软件包返回一个经核实的分数概览 。 ▁如果版本配对被委托给主机,则结果包含已声明的版本和一空概览. 以选定的 SDK 为基础重建 C++ 源相容性 。

[兼容范围](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

使用此 C++17 SDK▁在本地应用程序中显示被包装的歌曲的标题和音轨,或在主机中发现相容的VST3工具.

[按应用用途选择 SDK，并运行 C++ 和 Rust 示例](../../../../OVERVIEW.zh.md#choose-sdk)

[描述的 API 参考](../reference/cpp/README.md)

`include/ostf/tools_vst3_draft.hpp` 宣布草案发现界面和一个接收的读者为主机获得了一个 VST3 组件。建在主机的 Steinberg VST3 SDK 头条上。标题使用 SDK 的 TUID 配置和呼叫协议。标题本身不会加载VST3二进制。

独立的固定器使用在过程中的C++组件摩克。使用 C++17 编译器运行它,其中包含根 `pluginterfaces/`.

```sh
c++ -std=c++17 -I sdk/cpp/include -isystem "$VST3_SDK_ROOT" \
  sdk/cpp/tests/tools_vst3_discovery.cpp -o artifacts/ostf-tools-vst3-discovery
./artifacts/ostf-tools-vst3-discovery
```

主机单独验证和谈判解码 JSON。原住民固定包含参考所有权、成功复制、不一致的 ⁇ 长度、超越界限的尺寸和缺乏 IID 的组件。它还区分了一个失败的查询,一个零界面成功,一个失败的尺寸阅读和一个失败的副本。失败案例保留呼叫者的输出,并释放任何获得的参考。看《 [互动草案](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) 对于电缆合同和出色的真实插件检查。

Plug-in 适配器,显示 `IToolDiscovery` 来自音频组件的 `queryInterface` 使用 `discovery_iid` 和组件的参考所有权公约。实施 `getToolDescription` 返回 `writeToolDescription(stableJson, buffer, capacity, size)`是的提供稳定的 UTF-8 JSON 为实际实施的插件操作。助理服务于比特,并执行布弗合同。主持人单独谈判所宣布的行动。

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## 按保存的速度计算音频边界

将波形与保存的作品对齐时，把 Core 原始字节传给 ostfElapsedSourceSampleFrames。每四分音符 480 tick、速度 120.1 BPM、采样率 44,100 Hz 时，第一个 tick 恰好持续 55125/1201 个采样帧。Rust 的 elapsed_sample_frames 得到相同分数。如果 C++ 编辑器已在内存中修改速度，请用 ostfElapsedSampleFrames 计算编辑后的值。

对于 Core 5.4.0 或 6.0.0，指定起点 startTick（含）、终点 endTick（不含）和采样率 sampleRateHz（1–768000 Hz）。有效空区间返回 0/1。C++ 预览版检查从 tick 0 开始的整个速度表。选区内各速度的规范化十进制系数须能用 128 位无符号整数表示，十进制指数须介于 −38 和 38 之间。各段及累加结果的既约分子、分母各须能用 64 位无符号整数表示。超限时返回 SDK.RESOURCE_LIMIT。

<a id="identify-a-recording-chosen-by-the-user"></a>
## 核对用户选定的录音

在 C++ DAW 中重新关联独立歌曲的录音时，音乐人可以自行选取文件。Daybreak 的两个录音大小相同，可通过保存的 SHA-256 识别原版。SDK 接收两个按上限读取的字节快照及资源 ID，由 DAW 决定打开哪个文件。

![Daybreak 的两个录音版本](../../../../images/workshop/zh/recording-identity.svg)

在仓库根目录按下文的 CMake 步骤配置只读示例，再使用生成的可执行文件。第二条命令选择备选录音并返回 SDK.STALE_ARTIFACT。若声明中没有摘要，将显示实测摘要和“No saved SHA-256”。

```sh
cmake --build artifacts/cpp-host --target check_recording
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/variation.wav
```

[check_recording.cpp](../../../../../examples/sdk/check_recording.cpp)

<a id="original-byte-storage"></a>
## 原始Byte存储

包含项 `ostf/byte_sequence.hpp` 对于一个独特的输入截图和有限范围复制。 `ByteSequence::capture` 将输入 vector 的私人副本。 `copyRange` 确认计算,结果限制,然后半开放间隔。检查 `ByteError::code()` 共享SDK诊断。使用这些API在控制线上。Windows 实施 `identify()` 返回比特长度和低箱 SHA-256 使用 [Windows CNG 端口](https://learn.microsoft.com/en-us/windows/seccng/creating-a-hash-with-cng)是的链接 `sdk/cpp/src/byte_identity_win.cpp` 与 `bcrypt`是的在非Windows builds上,可选的包阅读器使用系统 OpenSSL 3 Crypto 图书馆。建造背景从 `sdk/cpp/src/byte_identity_openssl.cpp` 和链接 `OpenSSL::Crypto` 要把它分开编写。只有ZIP的目标仍然独立于这种依赖。 [OpenSSL EVP 消化 API](https://docs.openssl.org/3.0/man3/EVP_DigestInit/)

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/byte_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-byte-identity.exe
& (Resolve-Path artifacts/ostf-cpp-byte-identity.exe)
```

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/tests/byte_sequence.cpp -o artifacts/ostf-cpp-byte-sequence.exe
& (Resolve-Path artifacts/ostf-cpp-byte-sequence.exe)
```

<a id="ostfp-prefix-inspection"></a>
## OSTFP 预定检查

包含项 `ostf/ostfp_prefix.hpp` 和呼叫 `inspectOstfpPrefix(bytes, maxByteLength)` 保持入口,并承认其领先的模型和马尼菲斯特当地领袖。结果有范围 `local-header-prefix`是的中央管理层一致性、Manifest JSON、CRC、资产检查和参考分辨率需要全包读者。

<a id="stored-zip32-member-inventory"></a>
## 存储 ZIP32 会员存储

`inspectOstfpStoredZip` 检查中央和地方的数据,会员CRC和档案,会员计算和扩展的字符限制。它返回准确的输入比特与订购的会员路径和比特范围。该子集是密切存储的 ZIP32 文件记录在物理顺序与普通 ASCII 路径。Deflate、ZIP64、额外的字段、数据描述器和目录需要更广泛的读者。Manifest JSON,SHA-256 连接和音乐参考是此检查之外。

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/tests/ostfp_stored_zip.cpp -o artifacts/ostf-cpp-stored-zip.exe
& (Resolve-Path artifacts/ostf-cpp-stored-zip.exe) CANDIDATE.ostfp
```

<a id="reading-and-verifying-a-selected-member"></a>
### 阅读和验证选定的会员

`readMember(path, maxByteLength)` 返回一个精确的会员路径的所有照片。 `readVerifiedMember(path, expected, maxByteLength)` 还检查交付的比特长度和下载箱 SHA-256 在返回比特之前。链接 `ostfp_member_identity.cpp` 以身份为基础,如 `byte_identity_win.cpp` 与 `bcrypt` 在Windows上。主持人将从相关明确声明中提交预期的身份。

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/src/ostfp_member_identity.cpp sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/ostfp_member_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-member-identity.exe
& (Resolve-Path artifacts/ostf-cpp-member-identity.exe) CANDIDATE.ostfp MEMBER_PATH BYTE_LENGTH SHA256
```

<a id="verifying-decoded-manifest-declarations"></a>
### 检查解码的宣言

`verifyOstfpManifestMembers` 将一个准确的,有限的 Manifest 截图传输到主机 JSON 解码器。解码器必须拒绝错误或双重的JSON,并向当地会员提供声明。SDK 然后检查 5.4 或候选版本,准确的路径覆盖,长度和 SHA-256 之前返回分数比特。链接 `ostfp_manifest_members.cpp` 身份的背后。完整的 JSON/schema 验证、外部媒体、分数序列和参考仍然分开。

宿主选择已获授权的本地文件后，可以将不可变的字节快照传给 `preflightOstfpExternalAssets`。该预览先验证本地成员的标识，再在宿主指定的总字节上限内比对提供的字节与声明的 SHA-256。结果包含原始归档的标识、未解析的可选 ID，以及带目标 ID 和 Manifest 位置的全部外部素材诊断。宿主负责选择文件并保留原始项目。归档和参数错误使用 `ByteError`.

Build `inspect_ostfp_read_only` 与 `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` ，然后通过以下选项运行共用的 OSTFP 交接示例 `--cpp-reader` 可将 C++ 结果与 Python 和 JavaScript 比较。此预览用于验证外部素材。素材绑定、播放和渲染各有独立的检查。 [共用交接示例](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

可选的 C 包库通过宿主自有的缓冲区提供相同的预检。使用 `OSTF_CPP_BUILD_PACKAGE_C_ABI=ON`。在独立的 CMake 项目中，请求 `package_c` 组件，该组件由以下包提供 `ostf_cpp` 和链接 `ostf::package_c`。包 ABI 有独立的版本查询。 [C 头文件](../../../../../sdk/cpp/include/ostf/package_c.h) · [C 调用示例](../../../../../examples/sdk/check_ostfp_package_c.c)

<a id="optional-manifest-json-decoder"></a>
### 可选 Manifest JSON 解码器

传入 `ostf::decodeOstfpManifestJson` 作为一个DECODER `verifyOstfpManifestMembers`是的建造 `src/ostfp_manifest_json.cpp` 使用 jsoncons 1.5.0 包含 root. jsoncons 是根据 Boost Software License 1.0 单独获得的。适配器拒绝重复键、评论、跟踪数据、不合格的 UTF-8 和超越 64 个级别。它解析了本地会员对比特验证所需的要求。完整的序列和音乐参考验证仍然开放。

阅读的例子也接受了 `PROJECT.ostfp DOCUMENT_PATH RESOURCE_KIND RESOURCE_ID`是的它打印了 SHA-256 的比特解决 `ostf::readOstfpDeclaredResource`.

用途 `ostf::readOstfpEmbeddedAsset(archive, id, maxManifestBytes, maxMemberBytes)` 当呼叫者已经知道内置资产 ID。当文件包装提供资源身份时,使用 `ostf::readOstfpBoundResource(archive, documentPath, resourceKind, resourceId, maxManifestBytes, maxMemberBytes)`是的两者都检查当地的 Manifest 会员声明,然后返回一个独立的 byte 截图。无效的强制性目标和双重强制性密钥失败了显现解码。失去的搜索结果 `SDK.ASSET_NOT_FOUND` 经过成功的验证。使用 `ostf::readOstfpDeclaredResource` 同樣的論點,也可以檢查來源聲明在評分,製作會議,移動 DSP 或音樂表達。固定 5.4 套件也支持 Generative Music 和 Reproducibility 记录。可再生性搜索也检查了文件资源图表,用于失去目标、复制依赖和周期。完整的交门性验证和外部资产收回仍然开放。仅阅读的分数准备检查分数会员及其宣言。呼叫 `ostf::verifyCandidateCompanionScorePins` 明确确认候选人生产会议、音乐表达和移动 DSP 个人资料版本和分数点,包括声明文件和审查 ID 以及任何声明的生产 SHA-256 依赖。它还检查了关闭的准备分布式会议 0.1.0 截图和分数身份格式,截图状态,状态审查 0, 分数文件和审查 ID, SHA-256 和比特长度。选择的访问必须属于在评分概述中所称的最终性能计划。如果配备了<unk>子,验证者会检查参与者的身份和类型、权威会员资格和分配的分数轨道。事件重演仍在此检查之外。使用 `ostf::inspectCandidatePreparedSessionRoute` 通过 Visit 部分和基于零的 anchor index 获得验证的终端计划。一个没有会议的候选人将返回一个空缺选项。只读的例子接受 `--prepared-session-route` 打印所选择的计划,其访问部分和部分设置,探测器访问 ID 和基于零的探测器指数。

创建 TypeScript SDK 后,运行 `node sdk/cpp/tests/ostfp_score_binding_fixtures.mjs artifacts` 源于库存根。用 AGENTS.md 中的 bootstrap 命令准备锁定 5.4 参考。将携带 DSP 候选人 OSTFP、产生的测试固定目录和准备的 5.4 例目录作为三项必要论点转移到可执行的目录中。 `tests/ostfp_manifest_json_win.cpp`是的创建的文件执行得分记录检查,并故意解除SDK设置。

<a id="windows-native-module-smoke-test"></a>
## Windows Native 模块烟雾测试

使用 LLVM-MinGW C++ 编译器和相同的头根,使用 PowerShell。加载器也支持建筑与 `NDEBUG`.

构建下方的两个文件后，用加载器打开 `artifacts/curve-editor-fixture.vst3`，并传入 `--fixture --parameter-audio`。探针通过 `IEditController` 读取普通 VST3 增益类，更新控制器，再通过 `IParameterChanges` 将归一化值加入偏移量为 0 的队列。用四个单声道 Float32 样本验证 35%、25.5% 和恢复后的 35%。仅写入控制器或被拒绝的非零偏移请求均不会改变音频增益。JavaScript 和 Python 提案宿主分别进行测试。

```powershell
clang++ -std=c++17 -static -shared -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/curve-editor-fixture.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/ostf-tools-vst3-loader.exe
& (Resolve-Path artifacts/ostf-tools-vst3-loader.exe) (Resolve-Path artifacts/curve-editor-fixture.vst3) --fixture
```

加载器直接打开 Windows 模块,打电话给其工厂,并在每个音频组件上查询共享 IID。在固定模式中,它预期一个速度工具和一个普通组件。要查找另一个插件,请在其 VST3 包内进入 Windows 模块的路径并错过 `--fixture`是的充电器打印描述器和音频组件计算。Exit 3 是指没有合格的组件完成的发现。输出4 是指发生了一个模块、组件生命周期或发现错误。探测器涵盖工厂发现; DAW 包扫描、操作谈判和编辑需要单独的测试。

Windows 分发工作流使用 Visual Studio 构建同一模块和探针。若 `pluginterfaces` 位于 `$vstSdk` 下，以下 CMake 命令与上面的编译器命令等效。

```powershell
cmake -S sdk/cpp -B artifacts/windows-vst3 -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON "-DOSTF_CPP_VST3_SDK_ROOT=$vstSdk"
cmake --build artifacts/windows-vst3 --config Release --target ostf_vst3_fixture_probe ostf_vst3_gain_fixture
```

Visual Studio 生成器会把 `ostf_vst3_fixture_probe.exe` 和 `ostf_vst3_gain_fixture.vst3` 放在 `artifacts/windows-vst3/Release` 中。可将两者作为[检查点重放](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)命令的前两个二进制文件参数。

要将本地固定器的描述转移到安装的 TypeScript 和 Python SDK,设置 `OSTF_VST3_PROBE` 可执行的充电器和 `OSTF_VST3_FIXTURE` 到重建的匿名固定,然后运行分配检查。它检查预期的修订和运营,并在主机错过时拒绝适用性。 `edit-transaction`. [分销检查](../../../../../tools/check_sdk_distribution.mjs)

Windows Loader 的固定模式需要速度提议 `readVelocityProposal` 发现后。分布检查验证返回的变化,节省了一个OSTF分数和一个OSTFP项目,并在重新打开后比较准确的分数比特。OSTFP 案例还检查了一个实用品和一个工具的保存顺序以及与实用品相关的无形状态比特。当 Python 提供时,每个 SDK 也会重新打开另一个输出。主持人拥有写作和交易。

使用 `--class-id HEX --state FILE`,探测器从明确提供的文件传输到 65,536 位元的选项组件。 `setState` 通过阅读仅流后启动。与 `--capture-state FILE`,它然后节省到65,536巴特 `getState` 走到所要求的路径。分销检查来源恢复了从保存项目的明确关联状态的比特。修正案在恢复后返回改变的提议,并拒绝不一致状态。控制者恢复和任何供应商特定的国家容器仍然是主持人责任。

探测器将每个音频类 ID 印刷为 32 个 hexadecimal 数字,在 GUID 字段顺序中。通过保存的 ID `--class-id HEX` 在提供的模块中仅安装相匹配的音频类。希克萨德西马尔案例被忽视。原住民分布测试将报告的ID保存为VST3 `pluginId` 值,并在重新打开后使用它们来解决工具和普通类。此条约适用于探测固定。现有主机特性 `pluginId` 线条保持不透明。

对于与前规模提案草案的兼容性,提出 `IScaleProposal` 与 `scale_proposal_iid` 并宣布 `edit-scale` 為 `harmony-range`是的主持人呼叫 `readScaleProposal` 以JSON的核心和谐为主。Windows 探测器接受此请求通过 `--scale-context FILE`是的原住民分配检查通过主机SDK完成固定方案的建议,重新打开OSTFP,并验证 Undo恢复以前的比特。

关于共享运输的建议,展示 `IToolProposal` 与 `tool_proposal_iid`是的独立的 Windows 探测器接收已谈判的请求 `--proposal-request FILE`是的固定包含一个速度提议和同一 IID 的测试延伸。主持人仍然拥有付费负载验证、交易和 Undo。 [共享交通计划](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

对于与前笔分裂提案草案的兼容性,提出 `INoteSplitProposal` 与 `note_split_proposal_iid` 并宣布 `split-notes` 為 `note-selection` 与 `edit-transaction`是的主持人可以使用 `readNoteSplitProposal` 与 UTF-8 从共享固定器中选择。Windows 探测器通过此请求 `--note-split-selection FILE`是的通过 SDK 的笔记分裂提议分配器验证回复,然后进行主机编辑。 [注意分裂合同](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#ノート分割提案)

<a id="score-overview-and-vocal-references"></a>
## 评分概述和语音参考

仅阅读的评分概述检查了语法文档、句子、单位、声音和调整参考。对于语音性能,它检查了持有的轨道和剪辑、明确的笔记 ID 和语音调节。Phoneme 笔记参考和曲线笔记目标使用该剪辑中的明确设置或,如果被忽略,并列入的笔记。读者在目标笔记的半开放间隔内检查所选择的事件时间、正常值和地点。

这些检查回来 `SDK.UNRESOLVED_RESOURCE` 缺少参考和 `SDK.INVALID_STRUCTURE` 不合格的所有权或限制。概述 API 是一个阅读单独的投影。其序列和规模范围显示作者ID、Score Tick 序列和文档顺序中的选项标签。尺寸间隔也明确地显示定义的目标、音调和间隔。Chord spans 曝光任何作者根, bass,间隔和声音。声音保留重复的字段,并区分缺席的速度与明确的零输入。间隔和目标轴承保留其经授权的命令。可选的歌曲Scale 字段报告了作者歌曲广度规模定义。使用 ostfEffectiveKeyScale(分数,点)从一个毫无疑问的有效关键中取出频道间隔。它返回一个空白的结果为无形,不确定的,未知或双重的钥匙。恢复消费者对更新概述结构。全核心合成、语音解释和歌曲合成仍在其范围之外。

<a id="track-direction-overview"></a>
## 路径路径概述

检查一个 OSTFP 使用只阅读的 CLI 查看每个轨道的方向声明。示例接受一个可选的 Score Tick 为有效的 Key Scale 搜索。

~~~sh
./inspect_ostfp_read_only project.ostfp 960
~~~

在C++中,阅读 `overview.tracks[i].directions`是的每個項目都有著作的 ID、型號和 Score Tick。一个空白 `durationTicks` 标记一个点。一个长度指的是半开放范围。类似的参数领域包括 `playingRole`, `pitchRange`, `improvisation`, `phrasing` 和 `vocalFreedom`是的供应商的付费负担可以通过原始得分比特保存。阅读方向将执行、句子选择和播放留给召唤者。

<a id="deflate-zip32-members"></a>
## ZIP32 會員

打电话检查OstfpZip32 使用原始的 Deflate 呼叫回复,或者编写 src/ostfp_deflate_zlib.cpp 并链接 zlib 使用 ostf::inflateOstfpWithZlib。Windows 测试使用 Zlib 1.3.2 在 Zlib 许可证下。读者界限宣布扩展尺寸之前分配和检查扩展CRC和Manifest身份,同时保留原始档案比特。签名和未签名的 ZIP32 数据描述器在非导入输入后被接受并对中央目录进行检查。中央管理局的命令可以与物理会员命令不同。Windows 设置运行存储的描述器和 Deflate 描述器与逆转的中央指南输入。使用 inspectOstfpZip 为 ZIP64 固定尺寸 ZIP64 终端记录和额外的尺寸/离线字段的限制,单磁盘。一般额外的字段仍然在该子组之外。提供一个 OstfpUnicodePathKey 允许 UTF-8 会员路径。呼叫回复必须检查 Unicode 15 和 NFC 序列,并返回使用 TypeScript 阅读器的 Unicode 15 全案例密钥。C++ 阅读器验证 UTF-8 和相对路径结构,并保留了准确的搜索名称。可选的ostfp::ostfpUnicode15PathKey在 src/ostfp_unicode15.cpp 中实施,提供此呼叫回复。其创建的表格使用共享的 Unicode 15.0 序列和文件夹,在 UNICODE-LICENSE 中。从存储库根中重新生成它们,使用工具/build_cpp_unicode_paths.py 和 CPython 与 Unicode 15.0 或 15.1 数据。Windows 测试涵盖 ZIP64 会员分辨率、无效的位置拒绝、签名和未签名的 ZIP64 描述器以及在顶部 32 位的压缩大小错误。

通过使用 python sdk/cpp/tests/ostfp_unicode15_vectors.py 对象/ostfp-unicode15-vectors.txt 进行单独的 Unicode 差异测试。编译 sdk/cpp/src/ostfp_unicode15.cpp 与 sdk/cpp/tests/ostfp_unicode15_vectors.cpp 并将该文件作为唯一可执行的论点。Python 3.13.9 被用于录制运行。

对于官方 NFC 会员案例,请将下载的 Unicode 15.0.0 测试文件作为第二个发明器论点。发电机检查其 SHA-256 并使用官方 NFC 列来确定每个输入是否已经是 NFC。对于被接受的输入,预期的密钥使用粘贴文件夹和Python NFC。 [Unicode 15.0.0 標準化Test.txt](https://www.unicode.org/Public/15.0.0/ucd/NormalizationTest.txt)

对于托管路由,识别OstfpDeclaredVersions在 ZIP 检查后阅读 Manifest 包和 Score 版本。选择读者后运行个人资料和会员验证。

创建 TypeScript SDK 后,将样品框 vectors 与 `node sdk/cpp/tests/ostf_sample_frame_vectors.mjs artifacts/ostf-sample-frame-vectors.txt`是的将 vector 文件作为选项第四个论点转移到 Windows Manifest 测试可执行。这将C++分裂与TypeScript SDK的BigInt算法在测试的C++界限内进行比较。

 [只阅读 OSTFP 主机例子](../../../../../examples/sdk/inspect_ostfp_read_only.cpp) 呼叫 `inspectOstfpReadOnly` 以一个明确的 `OstfpReadOnlyLimits`是的用下面的 CMake 选项构建它,然后输入一个 OSTFP 文件名。它打印 JSON 的成功和 SDK 的失败诊断。A `requires-host-reader` 结果携带声明版本,以便主机通过自己的遗产政策进行评估。

<a id="cmake-targets"></a>
## CMAK目标

添加 `sdk/cpp` 与 `add_subdirectory` 和链接 `ostf::zip` ZIP 检查和 Unicode 路径密钥。设置 `OSTF_CPP_BUILD_PACKAGE_READER=ON` 到链接 `ostf::package` 对于 JSON、Deflate 和 SHA-256 检查。Windows 使用 CNG。其他平台需要 OpenSSL 3 Crypto。通过CMake的Zlib供应 `FindZLIB` 和点 `OSTF_CPP_JSONCONS_INCLUDE_DIR` 包含的目录 `jsoncons/json.hpp`是的设置 `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` 要建造 `inspect_ostfp_read_only` 也是。

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR=PATH_TO_JSONCONS_INCLUDE
cmake --build artifacts/cpp-host --config Release
```

 [消费者烟草项目](../../../../../sdk/cpp/tests/cmake_consumer/CMakeLists.txt) 检查外部主机链接边界。设置它与 `-S sdk/cpp/tests/cmake_consumer` 同样的依赖之路。跑步 `ostf_cpp_consumer` 与 OSTFP 路径,预期的包装版本,预期的 Score 版本,以及预期的歌曲标题。使用 `host-reader` 在标题的位置,当遗产档案必须转向主机读者时。

使用 Windows MSVC 环境,也设置 `OSTF_CPP_JUCE_SOURCE_DIR` 到现有JUCE源树和建造 `--target ostfp_juce_stream`是的测试接受了OSTFP路径、预期的分数版本和预期的歌曲标题。使用 `host-reader` 作为遗产路由或SDK诊断代码的标题,以检查拒绝与通道恢复。JUCE 和 SDK 在此构建中使用相同的 zlib 目标。

对于使用 OpenSSL 3 的本地 macOS 构建,在安装的 OpenSSL 预定义中点击 CMake 并将粘贴的 jsoncons 包含目录。仅可阅读的执行报告包和分数版本以及分数概述,经过检查 Manifest 会员身份后。

```sh
cmake -S sdk/cpp -B build/ostf-cpp \
  -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON \
  -DOPENSSL_ROOT_DIR="$OPENSSL_ROOT_DIR" \
  -DOSTF_CPP_JSONCONS_INCLUDE_DIR="$JSONCONS_INCLUDE_DIR"
cmake --build build/ostf-cpp
./build/ostf-cpp/inspect_ostfp_read_only PROJECT.ostfp
```

<a id="use-the-installed-c-reader"></a>
### 使用已安装的 C++ 读取器

将已配置的 C++ 构建安装到一个前缀目录。另建 CMake 项目，把 CMAKE_PREFIX_PATH 指向该前缀并链接导入的包读取器目标。链接时需要 zlib，Windows 之外还需要 OpenSSL 3 Crypto。jsoncons 用于构建读取器。

```sh
cmake --install artifacts/cpp-host --config Release --prefix artifacts/cpp-install
```

```cmake
find_package(ostf_cpp CONFIG REQUIRED COMPONENTS package)
target_link_libraries(my_app PRIVATE ostf::package)
```

只需 ZIP 检查时，可选 zip 组件及 ostf::zip，无需 zlib 或 OpenSSL。若只安装 ZIP 读取器，请将 OSTF_CPP_BUILD_PACKAGE_READER 和 OSTF_CPP_BUILD_READ_ONLY_EXAMPLE 都设为 OFF。

要用已安装的库运行现有示例，请用 OSTF_CPP_CONSUMER_USE_INSTALLED=ON 和同一个前缀配置 sdk/cpp/tests/cmake_consumer。给 ostf_cpp_consumer 传入 examples/6.0/a-path-into-the-chorus.ostfp、2.0.0、6.0.0 及曲名“A path into the chorus”。

传入 `sdk/rust/tests/fixtures/functional-groups.ostf` 作为同一可执行文件的可选第五个参数。它会验证在 44.1 kHz 下一个 tick 恰好对应 441/10 个采样帧，并确认修改素材字节后无法通过已保存的 SHA-256 校验。

<a id="finite-performance-plans"></a>
### 完成性能计划

仅阅读的评分概述展示了文档顺序的最终计划,并在常规顺序中的访问。每个访问列出源部分以播放顺序与源和性能开始标签,并在文档顺序中的部分设置。部分设置包含 Track ID、实现和可选的游戏角色。可选的替代 ID 保留其宣布订单。一个明确空白的列表仍然存在于C++概述和例子CLI JSON。
