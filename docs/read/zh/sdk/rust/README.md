<a id="rust-sdk-development-preview"></a>

<a id="rust-sdk"></a>
# (原始内容存档于2017-03-21) (英语). Rust SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/rust/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/rust/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/rust/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/rust/README.md)



<a id="ostfp-stable-reading"></a>

<a id="stable-ostfp-reading"></a>
## 平稳 OSTFP 读取

稳定的源合同包括OSTFP 1.4.0/Core 5.4.0和OSTFFP 2.0.0/Core 6.0.0读取. ▁它覆盖了ZIP32,并配有被支持的存储或Deflate成员以及ASCII路径. ▁项目编辑,媒体回放,ZIP64和所剩接口有单独的范围.

用途 `inspect_ostfp_stored_zip` 或将主机原始充气器传递给 `inspect_ostfp_zip32`. 借到确切的字节时,保持档案检查的活性. 校验分数 `verify_ostfp_manifest_members`, `decode_ostfp_manifest_json` 和 `sha256`,然后调用 `inspect_score_overview` ▁在已校验的字节上。

[兼容范围](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

为 Rust 曲库读取 OSTF 乐谱的曲名和轨道名。

<a id="package-c-binary-boundary"></a>

<a id="use-a-compatible-package-c-dll-from-a-rust-executable"></a>
## 使用 Rust▁可执行文件的相容软件包 C DLL

Rust源合同涵盖重编Rust应用程序。 ▁对于Windows x64应用程序,需要互换兼容的OSTFP读取器DLL同时保持Rust可执行文件的固定,使用版本包 C ABI 1. 独立的例子检查该版本,并要求在要求一份审查开放报告之前出口。 [烂摊子消费者和重放](../../examples/sdk/package-c-rust/README.md)

稳定的分数 C ABI v1 覆盖标题取自独立的Core分数. ▁一个被编译的客户端可以为同一个OS和架构装入兼容的Rust所建共享库. 直接再利用所有编译器版本的本地 Rust 库仍然依赖于编译器. [分数 C ABI 兼容并重播放](score-c-abi/README.md) · [编译器诊断 E0514](https://doc.rust-lang.org/error_codes/E0514.html)

<a id="use-the-crate-from-a-separate-application"></a>
## 从独立应用使用 crate

▁从寄存器根建立本地的 Cargo 归档 。 货运档案供当地使用。

```sh
cargo package --offline --locked --manifest-path sdk/rust/Cargo.toml
```

将 crate 归档解压到源码目录，然后在应用的 Cargo.toml 中添加指向该目录的路径依赖。归档内含 Rust 源码、许可证，以及用于离线测试的一份小型乐曲，其中包含两处速度设置和带哈希的素材引用。

要在自己的 Cargo 项目中重现独立检查，请复制 crate 中的 `tests/functional_groups.rs` 和 `tests/fixtures/functional-groups.ostf` 到该项目中相同的相对路径下。在那里运行 `cargo test --offline --test functional_groups` 即可检查按功能分组的导入、精确的采样帧和素材验证。

```toml
[dependencies]
ostf-sdk-development = { path = "../ostf-rust-preview" }
```

请使用 [曲目概览示例](../../../../../sdk/rust/examples/song_summary.rs) 作为应用入口。运行 cargo build --offline 构建，再传入 Core 文件即可读取曲名和轨道名称。独立项目读取乐曲时无需 TypeScript 或 Python SDK。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 以音频帧数衡量选区

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

传入 Core 原始字节、起始 tick（含）、结束 tick（不含）和采样率（1–768000 Hz）。Rust 预览版直接读取 Core 5.4.0 和 6.0.0 中原始的十进制速度值。约分后的分子和分母各须在 64 位无符号整数内；十进制系数、十的幂和中间乘积受 128 位无符号运算限制。此计算检查乐曲时钟，并使用源位置，即使演奏计划重复该段也是如此。

有效空区间返回 0/1。反向区间或无效采样率返回 SDK.INVALID_ARGUMENT。速度位置无序或速度超出 (0,1000] 返回 SDK.INVALID_STRUCTURE。超出运算范围返回 SDK.RESOURCE_LIMIT。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## 在 Rust 编辑器中显示选区时长

示例文件每四分音符有 960 tick。第一拍为 62.5 BPM，时长 0.96 秒；下一拍为 125 BPM，时长 0.48 秒。Rust 预览中选择这两拍会得到 1.44 秒。计算使用源 Score 的 tick。演奏计划中反复段落每次播放的位置单独计算。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

`elapsed_score_seconds(&score, start_tick, end_tick)`

传入解析后的 ScoreOverview 和起止 tick。起点的速度变更立即生效，终点的变更属于下一个区间。空区间返回零秒。非空区间的起点需要有已生效的速度。区间颠倒、速度表无效或秒数超出有限浮点数范围时返回错误。

![两拍各占 960 tick。第一拍为 62.5 BPM，时长是 125 BPM 下一拍的两倍。](../../../../images/workflows/zh/selection-time.svg)

[selection_time.rs](../../../../../sdk/rust/examples/selection_time.rs) · [Core](../../../../../examples/sdk/decimal-clocks.candidate.ostf)

<a id="identify-a-recording-chosen-by-the-user"></a>
## 核对用户选定的录音

在曲库中重新关联丢失的录音时，Daybreak 的原版和备选录音都长达 15 秒。指定歌曲文件、资源 ID 和录音文件后，Rust 预览版将所选文件的实际字节与保存的 SHA-256 核对，宿主即可识别原始录音。

![Daybreak 的两个录音版本](../../../../images/workshop/zh/recording-identity.svg)

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example check_recording -- examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
```

改选 variation.wav，示例将返回 SDK.STALE_ARTIFACT。若声明中没有摘要，示例会显示实测值和“No saved SHA-256”。保存的 URI 供参考，示例只打开命令行指定的两个文件。

[check_recording.rs](../../../../../sdk/rust/examples/check_recording.rs)

<a id="list-a-song-while-its-recording-is-offline"></a>
## 录音离线时仍可编目歌曲

Rust 预览版从独立的歌曲文件中读取曲名和音轨名。无论缺少录音、存在相同长度的另一条录音还是找到原录音，Daybreak 都会显示相同的列表。音乐库可以立即列出这首歌。要标记录音可用并已验证，还需核对选定录音与文件中的素材声明。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/sdk/workshop/daybreak-with-audio.ostf
```

[Daybreak](../../../../OVERVIEW.zh.md#standalone-media) · [Rust](../../../../../sdk/rust/examples/song_summary.rs) · [SHA-256](../../../../../examples/sdk/workshop/check-recording.py)

[按应用用途选择 SDK，并运行 C++ 和 Rust 示例](../../../../OVERVIEW.zh.md#choose-sdk)

[描述的 API 参考](../reference/rust/README.md)

这种无依赖的插槽提供读者和编辑所需的原始比特存储。它在呼叫者提供的比特限制范围内捕获一个私人副本,并支持有限的半开放范围副本。计算器使用与 TypeScript 和 Python SDK 相同的非负面安全集成界限和错误先例。

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

`inspect_ostfp_prefix(&bytes, max_byte_length)` 捕获原始比特并识别存储的 `mimetype` 会员和随后 `manifest.json` 地点主持人它检查领先的媒体类型,并报告错误或不受支持的头衔。

`inspect_ostfp_stored_zip` 它还验证了中央目录、本地标题、CRC和单磁盘的签名或未签名的数据描述器,不压缩的ZIP32与普通ASCII文件名。使用 `inspect_ostfp_zip32` 有一个主机原始的Deflate呼叫回来阅读压缩会员。使用 `inspect_ostfp_zip` 支持的单磁盘 ZIP64 配置,包括 64 位数据描述器。呼叫回收一个固定尺寸的输出滑板,必须报告成功只有当它消耗所有输入并填补该滑板时。这些API保存了档案,并展示了有限、不可变的会员列。

`verify_ostfp_manifest_members` 接受严格的 JSON 解码器和 SHA-256 呼叫回复。通过 SDK 的 `decode_ostfp_manifest_json` 和 `sha256` 对于合并的实施。解码器拒绝双重密钥,不效的 UTF-8 和跟踪数据,在 64 点捕获滑动,并接受平面非负面的全额代币,以便宣布比特长度。验证器检查 5.4 或 6.0 候选人版本对,本地声明,长度和哈希,然后返回准确的分数比特。音乐参考分辨率和完整格式验证仍然开放。 [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)

用途 `validation::preflight_ostfp_external_assets` 。传入 ZIP 检查结果、素材 ID 与字节切片的配对，以及 Manifest、成员和素材总字节数上限。结果包含原始归档标识、结构化诊断和缺失的可选 ID。宿主在解析文档绑定或播放前使用此检查。

 `check_ostfp_external_assets` 示例读取未压缩的 ZIP 测试素材，并可通过 `--rust-reader`。应用可以通过现有的宿主回调准备 Deflate ZIP 检查结果。 [共用交接示例](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

用途 `inspect_ostfp_manifest_bindings` 通过 ID 或文件路径、资源类型和资源 ID 的准确图形来验证本地资产。呼叫 `declared_resource` 在返回资产比特之前,还可以查看所提到的声明,在分数、生产会议、移动 DSP、音乐表达或 5.4 代和可再生性档案中。5.4 可再生性依赖图为失踪的ID、重复边缘和周期进行检查。此查询验证一个链接资产。完整的文档序列仍然开放。

对于候选人 OSTFP 2.0.0,强制阅读器检查伴侣角色独特性,家庭/版本对和强制所有权。呼叫 `verify_candidate_companion_score_pins` 要查看在候选人生产会议、表达和可携带DSP中的分数点和任何生产会议点。对于这些同行,文件的个人资料和版本必须符合《宣言》,而得分点必须宣布。 `6.0.0` 和得分相匹配。任何生產依賴性消化器對整個生產成員比特進行檢查。对于准备分布式会议,它检查得分身份、终点访问顺序和源线、累积性能点限制以及可选的参与者投票和分配得分轨道。使用 `candidate_prepared_route` 以性能顺序和Snapshot anchor指数获得验证的访问。每个访问报告源位置、性能位置和时间在评分标签中。呼叫 candidate_prepared_route_details for the same route plus all source intervals per Visit, in playback order。呼叫 `verify_candidate_package_evidence` 要检查候选人对抗宣言的证据与遗忘的证据描述。十数值是没有二进制旋转的比较。对于非零值,其正常曝光率超过签署的64位范围,匹配需要相同的数字代币。呼叫 `verify_all_resource_declarations` 要检查任何明确的宣言对其持有文件的义务。呼叫 `reproducibility_resources` 根和其过渡的嵌入 5.4 依赖在深度第一声明顺序。每个资源 ID 都会出现一次。缺失或不符合的依赖性联系失败了搜索。

以便使用共享的配置,设置 `OSTF_TEST_STORED_ZIP` 指向将 5.4 的 `04-portable-dsp.ostfp` 经过草案阶段迁移到候选版。将 `OSTF_TEST_DESCRIPTOR_DIR` 由编制的目录 `sdk/cpp/tests/ostfp_score_binding_fixtures.mjs`, `OSTF_TEST_BASELINE_EXAMPLES` 指向解压后的 5.4 示例目录，并将 `OSTF_TEST_SDK_CANDIDATE` 指向下文所述的预备会话测试文件。Deflate 测试使用 Node 作为宿主后端。运行 `cargo test --offline --manifest-path sdk/rust/Cargo.toml -- --ignored`。native-candidate CI 任务会准备这些输入。Windows 检查使用 Rust 1.85.1 和 MSVC 链接器。

创建 TypeScript SDK 后,运行 `node sdk/rust/tests/candidate_interop_fixture.mjs output.ostfp` 源于库存根。设置 `OSTF_TEST_SDK_CANDIDATE` 走这条路,走无知的人。 `reads_typescript_prepared_session_and_evidence` 安静测试。保持所有创建的伴侣测试档案在候选人旁边。没有<unk>子的截图必须以同样的路径解决,如用明确的<unk>子的截图。测试验证了每个档案中的会员完整性,并检查了同事验证拒绝了钢表达审查、不符合的生产依赖和钢携带DSP个人资料版本。
`inspect_score_overview` 阅读标题、旋律轨道和主要歌曲文档参考、PPQ、节奏和测量事件、部分、可选长度和栏目起源、轨道、剪辑名称、启用状态和间隔以及备忘录预览,带有字符或解决的音频插槽 ID、速度和启用状态,从有限 5.4 或候选人 6.0 分数。使用 `score_overview` 在已验证的包装连接上,也可以查看 Manifest Score 版本。
概述检查文档、句子、单元、一致和声音之间的语音链接,包括在一致命名一声时的笔记和跟踪所有权。
语音性能检查涵盖语音/跟踪所有权和明确的本地笔记列表,包括所需的本地调整笔记覆盖。
语音曲线和事件检查包括语音所有的笔记目标和语音单位文件所有权。概述还检查了同点音频订单、事件限制、曲线点订单和地板笔记门。退款仍在此支票之外。
此概述展示了《特殊轨道》 1.0 字母、语音和冠军声明的作者顺序。会员资格决定到语音声明,并保留会员命令。
特殊轨道 ID 也与核心声明在概述之外进行比较。语音检查包括曲线间隔、单位和值范围。
点击密钥检查保留了所写的音调模式和旋转,并区分了原子和未确定的密钥。

用途 `inspect_score_performance_plan_route` 有一个有限的单独分数和一个明确的计划 ID 检查其最终访问时间线,而无需准备会议。结果提供了默认实现,所有项目的部分和作者跟踪部分,包括他们的选项游戏角色和替代方向 ID。阅读器检查同跟踪所有权和交叉与访问源间隔。在 OstfpVerifiedBindings 上打电话 score_performance_plan_route 以直接查询相同路线,并检查分数版本对抗 Manifest。Playback 留在此 API 之外。
