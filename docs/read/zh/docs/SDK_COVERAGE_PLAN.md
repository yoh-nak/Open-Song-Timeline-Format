<a id="sdk-coverage-plan--sdk対応範囲計画"></a>
# SDK 操作支持范围

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_COVERAGE_PLAN.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SDK_COVERAGE_PLAN.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_COVERAGE_PLAN.md) [![简体中文](../../../images/nav/lang-zh.svg)](SDK_COVERAGE_PLAN.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../SDK_COVERAGE_PLAN.md)

已安装 SDK 的固定 Distributed Session 0.7 检查覆盖 SQLite 确认响应丢失后的恢复。等价 JSON 重试返回已提交的结果，使用相同事件 ID 更改分配会被拒绝。两个进程基于同一存储修订提交不同的有效检查点，最终保存的字节与获胜方一致。 [保存恢复](../../../guides/zh/sessions.md#session-save-recovery)

使用 MinGW 构建的 Windows 可选 CLAP 模块静态链接编译器运行库。在 `PATH` 仅包含 Windows 系统目录时，增益和限幅效果器、单音和八音乐器，以及三个测试插件均通过了 clap-validator 0.4.1。 [构建与分发](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

[读取持续音期间的 MIDI 消息](../../../guides/zh/score.md#midi-messages) · [读取提前进入的辅音](../../../guides/zh/score.md#phoneme-window) · [读取所选唱段的音符和歌词](../../../guides/zh/score.md#lyric-window)

SDK 0.5.0 将 Core 6.0.0 的有限播放顺序搜索扩展到另一个固定播放和无声的 track。包括未解决的开放部分、未指定的轨道、Clip Choices等视觉诊断以及相应的语言和版本。 [火灾合同](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [Score 和 描述](../../../guides/zh/score.md#visit-parts)

SDK 0.4.0 的TypeScript/JavaScript 和 Python 是 Core 6.0.0 的固定和有限计划,将重定向的笔记与原始笔记相匹配。Visit 不同Comp,明确无声,连续Section和切割的目标。部分不同实现方式、Clip Choices、直播、外部发动机、C++ 和 Rust 的同等 API 是持续的挑战。 [范围与诊断](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

选择公开API时,请参见语言的另一个目的指数。图表处理选区、发音、速度、代码、速度和PCM的变化。[SDK 0.3.0 目的不同 API 参考](../../../../sdk/reference/README.zh.md)

SDK 0.3.0 的 TypeScript 和 Python 用 Source Tick 提取单一 Core 6.0.0 的存储笔记。共24个案例。C++ 和 Rust 的预览都有一个独立的响应范围。 [语言 API](../../../../sdk/reference/README.zh.md) · [合同](../sdk/API_REFERENCE.md#read-a-core-note-window)

SDK 0.2.0 允许两种语言在单一 Lite 1.0.0 的指定区域之间获得重复的笔记。将所有歌曲分发到一个边界,并返回源点的开始和结束、clip ID、note ID、MIDI 点和随机速度。Core 多 track ・Comp 選擇及播放順序,這項項目不適用。 [描述](../../../guides/zh/score.md#note-window) · [API](../sdk/API_REFERENCE.md#read-a-lite-note-window)

6.0 分散0.8、生成1.2.0、再生性1.1.0的通用下载,确认与角色、版本和Score的连接、生成的活跃ID和资产声明、Snapshot的授权人、明确的资产链接。兩個Validator `--auto` 和 `--candidate` 打开一个新的角色组合,并查看无历史的生成ZIP的音乐状态和播放性参考图。适用于所有事件的会议引擎、生成模型的运行以及所有声明的实质性,无法从此下载结果中显示。[独立制作例子](../../../../examples/sdk/full_companions.py)

C++ 和 Rust 开发预览版支持核对独立 Core 5.4.0 和 6.0.0 的资源。宿主可将用户选择的录音与保存的摘要比对，若未保存摘要，可记录实测的标识。 [C++](../sdk/cpp/README.md) · [Rust](../sdk/rust/README.md)

JavaScript 和 Python SDK 开发版可渲染 Portable DSP 1.0.0 与 1.1.0 的静态 tanh 饱和。两个版本均验证了 11 组基准数据，覆盖传输曲线、独立声道、干湿混合及出错时的完整帧。本操作不含自动化及过采样。 [PCM](../../../guides/zh/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json)

TypeScript/JavaScript 和 Python 开发版可在 Portable DSP 1.0.0、1.1.0 串联图中渲染固定归一化二阶滤波器。两版均用共享样本核对了脉冲、立体声、次正规数和数值错误的 float64 输出。 [脉冲响应](../../../guides/zh/audio.md#biquad) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

两个版本的串联渲染器均支持共享内联卷积核的 FIR 卷积。共享样本校验了精确的 float64 输出、抽头顺序、独立声道历史和精确上限。 [FIR 脉冲响应](../../../guides/zh/audio.md#inline-fir) · [测试数据](../../../../sdk/fixtures/serial-inline-fir.json)

两个版本均支持由 OSTFP 绑定的有限 binary64 FIR 系数。渲染前检查种类、系数数及实际字节。 [资源绑定](../../../guides/zh/audio.md#resource-fir) · [JSON](../../../../sdk/fixtures/serial-resource-fir.json)

两个版本均支持固定 Production Session 中 audioSource 绑定的 PCM16 WAV 区间。卷积前校验采样率、声道映射及可用帧。 [WAV 区间图](../../../guides/zh/audio.md#wav-fir) · [JSON](../../../../sdk/fixtures/serial-wav-fir.json)

基于 WAV 的 FIR 示例可通过 `--candidate` 显式打开 6.0 候选 OSTFP。在 Windows 上，两种已安装的 SDK 对原始 5.4 OSTFP、候选版及投影回 5.4 的文件产生了相同的 Float64 样本，包含尾音。对于另一个带参数的反馈图，两种渲染器均报告 `SDK.UNSUPPORTED_FORMAT`。 [投影与回放](../../../guides/zh/audio.md#wav-fir-projection)

两个版本均读取紧凑 PCM24 WAV 区间，包括全有效位宽的扩展 PCM。测试核对等效 PCM16 和 PCM24 响应、有符号边界和不支持的有效位宽。 [PCM24 示例](../../../guides/zh/audio.md#wav24-fir) · [JSON](../../../../sdk/fixtures/serial-wav24-fir.json)

两个版本均读取有符号整数 PCM32 WAV 区间。新示例比较等效的 PCM16、PCM24 和 PCM32，并展示有符号 PCM32 端点。 [整数 PCM32 示例](../../../guides/zh/audio.md#wav32-fir) · [JSON](../../../../sdk/fixtures/serial-wav32-fir.json)

两个 FIR 渲染器均读取常规或扩展的有限 IEEE Float32 WAV 区间。测试覆盖大于一的振幅及所选位置内的非有限值。 [IEEE Float32 示例](../../../guides/zh/audio.md#float32-fir) · [JSON](../../../../sdk/fixtures/serial-wav-float-fir.json)

音频素材 FIR 也读取无符号 PCM8 WAV。示例核对无符号偏置、单声道核共享，以及奇数数据长度与 RIFF 填充字节的区别。 [PCM8 示例](../../../guides/zh/audio.md#pcm8-fir) · [JSON](../../../../sdk/fixtures/serial-wav8-fir.json)

串行渲染器在每一帧对全部声道应用同一限幅增益。共享向量验证了零前瞻、释放、与增益和延时串联，以及数值错误后只返回完整帧。 [Portable DSP](../../../guides/zh/audio.md#sample-peak-limiter)

使用有界正前瞻进行多声道联动采样峰值限幅。

用自身输入触发检测的固定参数联动压缩器进行渲染。 [Portable DSP](../../../guides/zh/audio.md#linked-compressor)

首个获批的 SDK 实现已支持 TypeScript/JavaScript 和 Python 离线生成独立 Core 6.0.0 的四小节和声。调用者提供的 Provider 可使用相同的候选验证并生成供审核的独立 Core。真实 AI 传输和现有 OSTFP 内的采纳属于后续工作。 [离线和声 API 和示例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

可独立安装的 C++ Portable DSP 库还提供 Float32 缓冲区的联动压缩。检测包络在块之间保留，整个块成功后才写入输出。 [C++ Portable DSP](../sdk/portable-dsp/README.md#stereo-compression)

<a id="ostf-tools-project-sync"></a>
## OSTF 工具项目同步

 [项目Sync规格](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) 定义在工具窗外的自动拍摄更新。TypeScript 和 Python 提供在流程中解密订阅、审查检查以及拒绝延迟回复的工具客户端,并隐藏失效的视图。两个原生 Windows 固定例子验证通知,截图捕获和 Undo 关于 ABI 草案。独立的DAW集成仍然开放。

<a id="ostf-tools-editing-profile"></a>
## OSTF 工具编辑个人资料

 [编辑互动性规格](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) 定义需要的 DAW 操作和保存音乐等级。参考练习运行相同的工具,反对JavaScript和Python主机与单独的核心和分数 - 仅是OSTFP。此外,Windows 练习还运行一个原始的 VST3 和测试审查的 SQLite 承诺,重新打开和 Undo 在 Python 主机。外部适配器练习通过参考转换来验证接收界面。第三方 DAW 必须通过其实际 Save 和 Undo 操作运行相同的案例。

<a id="track-freeze"></a>
## 冰冷的轨道

 [冰箱路线草案](../spec/6.0/TRACK_FREEZE_DRAFT.md) 定义国家检查、冻结、不冻结和播放。SDK 工作开始于验证保存状态及其附属音频资产。原子转型和转型仍在计划中。

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## 按保存的速度计算音频边界

将波形与保存的作品对齐时，把 Core 原始字节传给 ostfElapsedSourceSampleFrames。每四分音符 480 tick、速度 120.1 BPM、采样率 44,100 Hz 时，第一个 tick 恰好持续 55125/1201 个采样帧。Rust 的 elapsed_sample_frames 得到相同分数。如果 C++ 编辑器已在内存中修改速度，请用 ostfElapsedSampleFrames 计算编辑后的值。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 以音频帧数衡量选区

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

<a id="liteの曲を-ostfl-で保存する"></a>
## 将 Lite 歌曲保存为 .ostfl

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## 在 Rust 编辑器中显示选区时长

示例文件每四分音符有 960 tick。第一拍为 62.5 BPM，时长 0.96 秒；下一拍为 125 BPM，时长 0.48 秒。Rust 预览中选择这两拍会得到 1.44 秒。计算使用源 Score 的 tick。演奏计划中反复段落每次播放的位置单独计算。

`elapsed_score_seconds(&score, start_tick, end_tick)`

传入解析后的 ScoreOverview 和起止 tick。起点的速度变更立即生效，终点的变更属于下一个区间。空区间返回零秒。非空区间的起点需要有已生效的速度。区间颠倒、速度表无效或秒数超出有限浮点数范围时返回错误。

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="try-a-two-bar-song-in-34"></a>
## 试用两个 3/4 拍小节

两种安装后的 SDK 均展开了图示的两个 3/4 拍小节，并还原了相同的音乐数据。Python CLI 报告与实际输入输出字节一致。每种 SDK 还验证了九个用例，涉及重复键、数值舍入、修改 ID、超出段落的音符时值，以及歌曲语言与歌词语言的区别。

[practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## 切换歌曲后仍可识别转换来源

在 JavaScript 编辑器中，用户可以在导出 Lite 时打开另一首歌。报告保留导出开始时的输入和输出 URI，包括宿主通过 getter 提供 URI 的情况。可用报告中的源文件指纹确认导出的和弦进行属于哪首歌。

<a id="choose-an-export-by-its-input-file"></a>
## 根据打开的文件选择导出操作

显示导出操作前，先读取已安装 SDK 的能力声明。独立 Score 使用 Core 对应的声明，项目使用 OSTFP 对应的声明。两者均有输入条件。实际转换文件并检查报告后，再分享和弦进行。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="export-four-chords-from-a-score-only-project"></a>
## 从仅含 Score 的项目导出四个和弦

`projectOstfpToLite` · `project_ostfp_to_lite`

乐队需要项目中的四个和弦。打开示例并允许省略歌曲副标题和语言列表。SDK 返回带和弦进行的 Lite 文件，报告中列出被省略的两个字段在 Score 中的位置。源文件的 SHA-256 对应整个项目。如果项目包含录音或制作文档，请保留项目并查看拒绝报告。

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Lite 导出被拒绝时保留原曲

投影被拒绝时，捕获 LiteCollapseError 并读取报告。源标识覆盖完整 Core，包括允许省略的字段。损失项指出仍无法表示的内容，未声明输出产物。无效的省略请求以及超出字节或事件上限各有独立诊断。

[从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection)

<a id="2つの録音の振幅差を照合"></a>
## 核对两段录音的振幅差

传入绑定校验参数和正数帧预算。为每个输入提供完整的格式 1 RIFF/WAVE 文件，并声明其有符号 16 位或紧凑 24 位小端解码器。两个输入的位深可以不同。采样率、声道数和比较帧数须相同。可通过公共窗口或各输入独立的帧选择器限制比较范围。

[PCM](../../../guides/zh/audio.md#pcm-depth) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="sdk-090のハードクリップ"></a>
## SDK 0.9.0 的硬削波

JavaScript 和 Python 在两种 DSP 文档版本中均生成了预期的 PCM 字节。每个实现均通过八组信号和十七组参数或连接测试，涵盖单声道、立体声以及削波后的延迟。数值出错时只保留完整帧。新能力声明仅涵盖固定参数硬削波，自动化与 tanh 暂不支持。

[PCM](../../../guides/zh/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="ハードクリップの適合試験を準備"></a>
## 硬削波一致性测试基线

已安装的 SDK 0.8.0 的两种实现均打开了立体声示例，在两个 DSP 文档版本的八组输入上都报告暂不支持该处理图。测试向量记录了下一步实现所需核对的输出和首个数值错误的位置。

[PCM](../../../guides/zh/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

<a id="javascriptとpythonでプロジェクトを受け渡す"></a>
## 在 JavaScript 和 Python 之间交换工程

已安装的正式版和开发版共四种搭配都能双向还原同一个 7116 字节工程。接收端接受逆序传输和原样重发；区间缺失、回复与请求不匹配或内容被修改时均报错。此次使用本地管道交换消息。真实网络、身份验证和断线恢复另行验证。

[Daybreak](../../../guides/zh/workshop.md#exchange)

<a id="daybreakのスコアと録音を一緒に移行する"></a>
## 连同 WAV 迁移 Daybreak 歌曲文件

开发版 JavaScript、TypeScript 和 Python SDK 支持按素材 ID 提供完整字节，将独立 Core 5.4 文件迁移到 Core 6.0。转换后宿主仍可使用原素材 URI。

[API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Daybreak](../../../OVERVIEW.zh.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## 按 ID 核对独立 Core 引用的资源

DAW 可在替换录音前确认所选文件是否为曲中指定的录音。按已保存的 ID 选择资源，并传入所选文件的完整字节。支持独立 Core 5.4.0 和 6.0.0 的四类资源。URI 按原文返回，由宿主管理文件及网络访问。

[API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [JSON](../../../../sdk/fixtures/core-supplied-resource.json)

<a id="読み込み時の版の識別"></a>
## 阅读时的版本识别

一般OSTFP阅读由第三方添加 `supplement` 和 `metadata` 将其列为未解释的文件,并将必定指定分开报告。可以查看附加文件的黑客和旧ZIP。每次编辑操作,请确保文件依赖。[附加文件的规则](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

创建新的包装。 `packageScore` / `package_score` 使用。存储固定 5.4 和 6.0 的单个分数在同一个字段,并检查新Manifest的分数分数,ZIP 最高限度,重新打开。[新项目的保存例子](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)

兩個 SDK 的共通入口開啟固定版本和 6.0 的Score 和 OSTFP。使用方指定输入大小、会员数量、扩展班的最高限度。保留前职位和呼叫后输入变更的分离,未知版本和初步草案的诊断在共同案例中进行了检查。[SDK 使用例子](../sdk/DEVELOPER_GUIDE.ja.md)

<a id="portable-dspの音声出力"></a>
## Portable DSP 的音效输出

兩個SDK可從初始狀態進行固定、候選人直線基因及延遲圖表。通过已知的斯特里奥信号对样品单位进行比较,检查2框的<unk>和修复量,无限输入和接收过流中断时的输出范围。固定案例04的工具和复合效应,Production整体的发音和混合,参数流的实现是剩余的工作。[SDK的执行条件](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="再現性の観測記録"></a>
## 重复性观测记录

固定Reproducibility 1.0.0 的观测创建符合本地资产存储比特与 JSON 值的比较。条件性主张、重新执行过程、对候选版Package Evidence的观察重新发布将作为另一种路径追踪。[观察创建API](../sdk/API_REFERENCE.md#record-a-packaged-equality-observation)

<a id="expressionの数値処理"></a>
## 表达的数字处理

对于固定版和候选版的Core Note,SDK 都可以从单个解释地图中创建执行报告。处理必需列的不一致性,最高优先级的竞争,重量平均,双数圆和主机的限制判断。多个地图、演奏的Visit、Production和歌曲的目的地、编辑的招聘仍在单独追踪。[相应的API](../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

即使你读到单个列,你也可以用SDK处理固定版本和6.0候选人的Source Tick。固定例03的线形补贴、阶段补贴、范围终端、点数上限、错误基本词典和点列以共同输入进行检查。[火焰和限制](../sdk/API_REFERENCE.md#sample-an-expression-source-lane)

<a id="固定版交換形式と60候補の境界"></a>
## 固定版本交换格式和6.0候选人的界限

固定版SDK合同的17个操作 `sdk/SCOPE.json` 和 `STATUS.json` 跟踪它。部分實施有實際上可以召喚的處理。例如,分散编辑的接收者可以使用原始照合、准备、照会、确认、破坏,主持人负责批准和持久。在发送方面创建完整编辑提案的过程,与接收者进行检查独立跟踪。各操作的范围 [SDK 合同表](../sdk/API_REFERENCE.md#sdk-contract-coverage) 参见。

候选版本的秒数上限比较涉及乐器的Source Tick、LimitVisit的Performance Tick和同包PCM资产的Source Frame。Source Frame 解决了 Production 的 Asset ID 和包装连接,并确保WAVE 的框架数量、频道数量和速度相匹配。相应的符号化是8/16/24/32位全数PCM的单元斯特里奥。[资产的例子](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)

生成输入测试是针对候选OSTFP的活跃包装证据 0.1.0。兩個 SDK 都會返回相關的 ID、原始字符、完整的 ZIP 識別,並在依賴的資源未解決或與記錄的 ZIP 不相同的情況下返回診斷。[使用例子](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

候选人Expression/DSP继承了关于解释报告的基础和替代音源的关系和基础的固定版本结构。打开固定 5.4 存储的替代音源时,SDK 将单独返回作者声明和 Production 的选择。实施报告的重新发布和音频比较需要对各个对象进行执行证据。[继承规则](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)

TypeScript 和 Python 可以通过 SHA-256 连接到固定、第 1 个草案和候选人的 OSTFP,单意宣布的Score 或同包文件的字符串。如果在候选人Expression 和 Portable DSP 中有未知的名称空间扩展,则需要通过此操作获得原文,而Score 的更改则需要单独确认依赖关系。[文件接收API](../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

在分布报告格式2中,从npm和wheel中获取的声明将保存为单独的JSON。如何找到与此声明相应的审计[开发版分配品的验证程序](RELEASE_POLICY.ja.md)参见。

TypeScript 和 Python 返回正在运行的 SDK 自己的 Implementation Profile 1.0.0。初步声明处理单一Lite 1.0.0和Core 5.4.0的双向转换,可获得响应范围和功能ID。[API 和目标范围](../sdk/API_REFERENCE.md#describe-this-implementation)

在候选人目录v3中,主持人可以从同包的图书馆和锁中识别每个固定版本的确认所需的原件。Windows 兼容性测试直接从 5.4.0 ZIP 的步骤下载所需的图表。[配件的组成](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

固定版本的适用期限已注册7种类型的文件。候选方案的测试工具通过其转换报告的定义来验证固定Lite转换API的执行报告。此外,对固定版本的生成请求、交换消息、插件、实施文件和Plugin Context的结构和版本进行检查。SDK 可以执行的操作符合各 API 的响应范围。[識別與規範的対応](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

<a id="候補midi-take-groupの検査"></a>
## MIDI Take Group 候选人测试

在从固定版本转移时,两SDK都使用相同的诊断。选择无音Comp的Score将返回候选人→固定→草案→候选人的原始工作,参照终点将留在单一·OSTFP的过渡计划中。在Windows的源测试中,我确认了这种旅行和写作拒绝。

TypeScript 和 Python 的候选核心测试共享固定版本的 Take Group 和 Clip Choice 测试。Validator 适用于单个 Score 和 Manifest 的 Score 会员。使用保存的候选人剪辑和选择的无声Comp,并通过SDK验证了未解决的Comp参考、测试量上限和输入版本处理。[火焰参考](../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [诊断例子](../examples/sdk/validator-diagnostics.ja.md#midiテイクの選択を確認する)

<a id="候補ostfpのc同梱文書照合"></a>
## 候选人OSTFP的C++同包文件

C++ 清晰验证 API 将与候选人OSTFP 的 Production Session、Musical Expression、Portable DSP 版本和Score 参考相结合,并进行声明的 Production 依赖测试。在Windows中接受了TypeScript生成的正常例子,并更新了Manifest的黑客,但Expression的参考修正拒绝了旧例子。Portable DSP 版本不一致与 Production 依赖不一致在共享候选人的拒绝案例中进行审查。在CI 46263010073的Ubuntu macOS本地工作中,Python获得了连接因素的完整比特,拒绝了长度不一致,C++从Deflate重新存储版本获得了相同因素的SHA-256。在没有明确的关节的输入中,我们确认Windows的TypeScript、Python、C++无法解决文档参考。CI 46263123489的Ubuntu 和 macOS 也经过了本地工作,Rust 确认资产的存在,并返回了无属资产。长度和媒体类型与相同的不同资产的错误连接确认拒绝在Windows的TypeScript、Python、C++。

<a id="cの和声読み取り検査"></a>
## C++ 和谐阅读和测试

在Ubuntu MacOS的候选OSTFP测试中,确认了Chord ID的重复拒绝(46243278644)、同一ID被指定为Chord的Scale对象的接受和当被指定为Note时的拒绝(46243354963)、在Harmony Scale中缺少Pitch 0的拒绝(46243414264)、全曲的Scale正常例、ID冲突、Pitch重复判断(46243474208)。harmony 概述将返回 Chord Scale 的 ID 和 Tick 区域,并将描述的 pitch 和字体音名和明确参考。在两款OS中,对象的输出(46243741183)、主音、根音和皮奇(46243805162)、重复音和零速度的Chord音(46243873243)、全曲的Scale输出(46243959419)与原名候选人Score相匹配。多个对象的顺序和速度序列错误已在两台操作系统中确认(46244373067)。与CI实效Key起源的Scale确认了调整时交换、不调、未知模式、同时竞争未解决、后续调整的恢复。7 模式 所有 pitch 输出都配备了两台操作系统(46244442985)。Improvisation Direction 的 Harmony Scale 参见、范围内重复拒绝和范围外重复接收(46244669035)、全曲和明确Scale 参见(46244741717)已在两台操作系统中确认。实效Key的全区间考试(46244803566)也通过了两台OS,终端仅接受到无调的变更,如果进入区域拒绝。一般的 Harmony Scale 的自动选择尚未实施。

<a id="cのtrack-direction読み取り検査"></a>
## C++ 的 Track Direction 阅读测试

候选人OSTFP的Ubuntu macOS原始考试确认了phrasing的长度范围(46245115825),vocalFreedom的Voice参见(46245173810),替代字母Phrase的文档属性(46245224766)。phrasing 的列表值在两台操作系统中也被确认(46245289218)。公开概述的点、区域、播放角色、音域和Improvisation 参数在两台操作系统中均为输出(46245508808、46245577466)。包括小型单元密度的phrasing和替代Phrase列的vocalFreedom的输出也在Ubuntu macOS(46245654255、46245732533)中进行调整。卖家身份信息测试正在进行验证。由 Direction 的句子生成, lyrics 的选择, rendering 是本阅读的对象。

<a id="cのmidi読み取り検査"></a>
## C++ MIDI 阅读和测试

已在Ubuntu MacOS上测试OSTFP。逻辑巴士和模式MPE区域范围(46242525094)、事件绝对Tick(46242582254)、Pitch Bend值(46242641234)、笔记参见(46242707208)、明确笔记频道(46242779192)经过。在上方的MPE区接受了会员的笔记频道,拒绝了大师(46242855732、两台OS)。物理端口分配和MIDI播放不属于此范围。

<a id="候補scoreproduction編集の検証範囲"></a>
## 候选人Score/Production编辑的验证范围

目标版本是Core 6.0.0 候选人,Manifest 2.0.0 候选人,如果相匹配,Production 0.8.0 候选人。TypeScript 和 Python 的 SDK 开发版显示您所执行的操作。

| 操作 | 单身OSTF | OSTFP | 进行的测试 |
|---|---|---|---|
| 速度的变化 | 直接笔记,多个剪辑,指定Comp的输出笔记 | 相同的对象。提前检查是否需要包装评论和获得ZIP识别 | 与选择时间和保存时间的值相匹配,拒绝与外界笔记竞争。符合配置的资产、生产参考、工具状态保持 |
| 额外的尺寸 | 阅读主机创建代码,并将其添加到指定的范围 | 保持相同的建议。参见主持人与竞争拒绝和Undo | 匿名 VST 3 获取的提议通过两分布 SDK 确认和重新阅读。在 Undo 中恢复 ZIP 原始 |
| 注意分割 | 直接分配笔记,并添加Harmony Scale参见指示额外的片段 | 保持合适的Production、Asset 和Limit Performance Plan。 | 兩個分配的SDK將互相重新閱讀出力,Score byte一致。保持三个Visit的Comp选择和无声指定,拒绝未解决的方向更换 |
| 生产主机扩展 | 生产包装在包装中。 | 阅读、注册、更换、删除、转移已审查的数据 | 将元 ZIP 和前 ZIP 识别符合并并保持Score。依赖文件与 Production 参考的组成拒绝更新 |

取消产品独特的审计分区的委员会 0c7b444 通过了 Ubuntu 和 macOS 的隔离npm 轮分布审计和分布结果的合并。Windows 匿名 VST3 的过去规模建议测试记录在 sdk-distribution-P8Oao1 ,有限Visit 的额外测试记录在 sdk-distribution-THIOzk。各操作的外部依赖 [火焰参考](../sdk/API_REFERENCE.md) 参见。 [分布审计 46239525070](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46239525070)

**计划文件 · 启动 0.1.0 · 2026-11-26**

<a id="固定54から継承する系列と候補検査"></a>
### 固定 5.4 继承的系列和候选人测试

| 合适的书籍系列 | 候选人的形式及验证范围 |
|---|---|
| 核心OSTFP宣言 | 候选人Core `6.0.0` 和Manifest `2.0.0`是的。候选人Reader 将符合真实会员版,SHA-256、明确资产的约束。 |
| 制作、音频模型、插件背景 | 制作 `0.8.0` 由Audio Model 组成。保存的参考和检查当地状态。插件运行和音频重复需要产品方面的另一个测试。 |
| 音乐表达、传输 DSP | 候选人 `1.1.0` 在同包文件中,检查Score参考和资产绑定。音频处理和表达的实行是另一个合适点。 |
| 分布式会议 | 候选人准备好了Snapshot `0.1.0` 检查的分数和计划的束缚。与固定 0.7 事件系列有不同的版本连接。 |
| Generative Music 播放能力 | 候选人的入门证据 `0.1.0` 要检查固定文件的存档。未在候选人的证据阅读中显示固定个人资料的全部操作。 |
| Common、Musical Model、Notation、Interchange、Special Tracks | 固定 5.4 的依赖方案将与候选人的公开计划配置相匹配。阅读时的关系测试因系列而异。包括 Interchange 1.0 的候选人单个Score 符合 Source 的资源 ID 和 SHA-256 声明。在两SDK的源合适性考试中确认了参考创建、缺点、达吉斯特不一致。候选人Reader 将对 Special Tracks 的 Lyrics 、语音字符串参考、Musical Model 的时钟端点和Notation 的评分参考进行测试。时钟端点和Span Anker确认通过两SDK的隔离分配Validator接受和拒绝单个Score和OSTFP。明确指定和自动判断的诊断 JSON 与终止代码相匹配。 |
| Generation Exchange、Efficient Exchange、Implementation Profile、Lite | 跟踪固定标准、计划和各系列的实施证据在合适性记录中。候选人Core/OSTFP的Validator合格不能确定交换协议或Lite转换整体合适性。 |

[19 系列合适图书](../../../../registry/conformance-inventory.json) · [候选人计划和固定依赖](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

Fixed Distributed Session 0.7 的独立历史验证,将输入可靠的准备文件和顺序的事件。兩個隔離分配SDK導出相同的狀態、Visit、改變,整個工作只接受了相同的重送一次。共通检查点的保存工作在两源考试中相匹配。候选人包内准备的文件和固定0.7 历史的验证和保存将由另一个 API 合同处理。

在本地SQLite分布测试中,TypeScript在Python中重新打开了关闭的DB,并将Python确定的事件重新阅读到TypeScript。主持人提供的参与者ID和手表安卡将SDK验证输入。參與者認證,時鐘同步期,通信傳送和產品獨特的障礙恢復需要個別適合考試。

Rust SDK 的 Asset 参考、Score 概述、Prepared Session 和 Package Evidence 的已完成阅读范围为符合性记录。 `rustReaderEvidence` 参见。书簿检查符合考试的位置。考试结果是 [进展记录](PROGRESS.md) 要记录。

此表地图显示了通过的 OSTF 5.4 SDK 合同实施工作中的十七个概念入门点。它不是一个实施档案,也不是这些API执行的证据。方法名称是概念性的; Python、TypeScript 和后续链接可以使用语言公约,同时保持可观察的语法。

 [SDK 范围](../../../../sdk/SCOPE.json) 记录观察到Windows x64运行时间、核心和显明版本以及安装包检查所涵盖的有限操作。范围不列出本地模块符合要求。是的, [发展状态](../../../../STATUS.json) 记录工作超越这些审计案例。

<a id="1-seventeen-entry-points"></a>
## 1。七十个入口点

2026-11-28 地方验证进行了正式的 TypeScript 5.9.3 构建和 45 个内置输出测试,以及 36 Python 3.13.9 测试。當地安裝的npm和輪子都通過了Validator和Converter煙試,包括成功的PCM檢查案例和六個共享的CLI診斷案例。这些结果涵盖了所进行的行动,并记录在 `STATUS.json`.

两种 SDK 均可读取 Implementation Profile 1.0、匹配单项能力，并解析 Reproducibility 1.0 声明及观测。可核验资源字节、比较字节或 JSON 值，并在相容帧区间上计算有符号 16 位和紧凑 24 位 PCM WAVE 的最大绝对误差或均方根误差。报告的状态与测量值和测量域分别核对。可选检查涵盖依赖字节和关系、过程与环境引用、环境产物，以及外部方法或协议的字节。其余 PCM 解码器和运行时协商仍待开发。

Baseline Special Tracks 1.0 参考检查是由 SDK 编写的,与核心草案共享语音所有权检查,并将其转移到步骤 OSTFP 和单独的核心 CLI 验证。TypeScript 检查字体/语音/语音参考,与笔记和替代标题 ID 的冲突,未解决的性能笔记,以及在 OSTFP 周期旅行中准确的分数保存。C++ 候选人评分概述也拒绝了 Special Tracks ID 与选择的核心声明的碰撞。Ubuntu 和 macOS CI 46239525070 确认拒绝,当一个歌曲替代标题重新使用个人资料 ID。跟踪 CI 46239773895 也确认,在一个模糊的 Score 字段中,相同的 ID 不会改变任何 OS 的概述。CI 46240003804 确认,一个冲突的 Clip Choice 候选人 ID 被拒绝,而一个单独的 ID 允许在两个平台上阅读相同的概述。C++ 原住民候选人 CI 46240211757 也确认了在 Ubuntu 和 macOS 上的剪辑中拒绝双重笔记 ID。46240352954、46240419559和46240480301在两平台上进行验证的双重Clip ID,Clip-Track碰撞和Section-Track碰撞。C++ CI 46240620609 确认了在特殊轨道阅读路径中的两个平台上的语音跟踪 ID 碰撞的拒绝。CI 46240737614在两个平台上的特殊轨道的候选人中确认了未解决的明确语音性能笔记参考的拒绝。在 Ubuntu 和 macOS 上, CI 46241157184 确认了语音父母和匹配参考和一个积极的非档案分数; CI 46241230316 和 46241314997 确认了明确的语音所有权和语音笔记拒绝。Ubuntu 和 macOS 原始 CI 46241702278 验证了地板门端点和正常呼吸强度。Ubuntu 和 macOS CI 46241791277 确认拒绝未解决的语音性能声音,当字体块不存在时。Ubuntu 和 macOS CI 46241991617 已确认在最安全的 Clip 终端点接受,并拒绝一个点超越它。继承的 Core ID 名称空间的完整覆盖仍然开放。

步骤 5.4 OSTFP 验证器现在在 Interchange 检查后引用了有限的活跃代文档比较。它在现有包限制下比较了精确的音乐文件和解决的依赖。此覆盖范围适用于父母/snapshot 新鲜度,并让全代交换功能开放。

| 概念入口点 | 计划阶段 | 第一次有限实施 | 广告前所需的证据/行为 |
|---|---|---|---|
| `openProject` | M1 | 部分:核心 5.4.0 金属数据和原始比特;与数据描述器,Manifest 1.4.0 会员哈希和明确的本地资源链接相结合 ZIP32 和 ZIP64。明确的封闭形式,认可的补充身份和粘贴的Unicode 15ZIP路径碰撞检查被授权。资源声明、明确的强制性错误和可再生性资源依赖图被编写。所选的表达和 DSP 参考网站报告本地强制性状态。DSP参考报告还报告了对直接图形检查的同步长度和样品窗口金属数据问题。静态可携带设备选择、打字端口、即时循环、作者输出先祖和路径范围被限制的报告覆盖。生产插槽的所有权、效应/用途宽度以及所需的侧链输入被静态检查。宣布的生产路线图表报告未解决的链接和组合周期。保存音频区选项报告直接来源前提条件,并将候选人和不活跃的计算结果分开。原住民和保留的交付协会检查保留其独立可用性和选择性。Finite Audio Visits 已揭示了 Comp 选择、源与访问相关的 Tick 滑板、边界标记和理想适合和本地框架坐标以及本地宣言窗口耗尽。免费的直播音频启动支持呼叫者提供的选择输入和明确保存落后。生产自动化可在原始源点查询,并与保存的音频区域和设备选择进行本地播放预先检查,包括有限的输出/发送/侧链门,主可访问性和Solo/SoloSafe源选择。有限的终端访问查询将 Comp 选项、原始阶段和在地图上的 Tick 的生产状态与单独的 Core Track 可选性相结合。完整的负载计划、结合的临时播放状态和更广泛的语法阅读仍然开放。 | 保留原创,诊断不受支持的家庭组合和缺乏资源,防止呼叫器变冷状态;没有随机播放。 |
| `describeCapabilities` | M1 | 两家 SDK 都宣布了单独的 Lite 转换、源时钟表达样本、速度提议、序列获益/延迟发布和包装平等观察的有限报价。 | 比较所选择的报价的家庭、版本、行动和限制与实际输入。 |
| `selectOffer` | M1 → M4 | 选择一个宣布的匹配和报告审查的报价,准确的模块和家庭版本,固定Lite指南,宣布的限制和依赖可用性。 | 解决主机实际支持范围内的额外功能词汇和现场外部依赖。 |
| `makeInventory` | M4 和 Efficient Exchange 1.0.0 | 从固定 5.4 的所有项目和音乐扫描图创建目录和BoundInventory原创。除了父母的已知历史之外,投影也可在SDK上提供。 | 與所有成員相結束。在投影中保留属于Score、Production、Expression、DSP的资产。可能依赖其他角色和历史的扩展需要审查。 |
| `readBlobRange` | M4 和 Efficient Exchange 1.0.0 | 连接 TypeScript/Python 接收要求和主机允许的字节供应,并满足要求 `blobChunk` 要创造。 | 整個資產的識別、區域、回應長、區域間的哈希相匹配。存储权和存储权由主机管理。 |
| `readFragment` | M4 | 从一个粘贴的存储库中解释 JSON 选项。 | 精确选择的值和诚实的遗弃/依赖覆盖;碎片从来没有像完整的项目那样隐藏。 |
| `makeProposal` | M4 和 Efficient Exchange 1.0.0 | 从两个关闭的音乐扫描片创建可在接收者侧重新审查的提议原件。符合文件和资产的变更、许可和保护指标。 | 目录将分开交付,所需的资产将以完整的工作方式交付。发送方的分配处方未实施。 |
| `stageProposal` | M4 | 地点限制在主持人权威下。 | 重建完整的提议状态,区分等待/准备/拒绝,保留交易身份,留下活跃音乐不变。 |
| `queryTransaction` | M4 | 保留本地交易/收入商店。 | 单调状态,准确的提议身份,明确的终止/未知的结果;一个查询永远不会创造新的编辑。 |
| `commitProposal` | M4 | 原子力承诺一个完全实行的地方建议。 | 回收现有基础、范围和联系;适用一次,持久的结果;旧基础和双重/冲突的能力是明确的。 |
| `discardProposal` | M4 | 取消/释放未经命令的步行。 | 它不排除应用状态或删除共享的现场资产;按照协议进行承诺/分歧竞赛和未知结果。 |
| `expandLite` | M3 | 正確 Lite 1.0 採用 Core 5.4 地圖化。 | 规定的 ID、默认情况、点击转换、序列命令、部分/字符和错误;没有发明的笔记声音或语音时间。未来的 6.0 目标需要自己的定义地图。 |
| `collapseToLite` | M3 | 严格可代表的子组,以及明确的投影/损失模式。 | 方向和损失报告覆盖未支持的音乐/项目数据;保留原始附件不会使投影无损。 |
| `interpretExpression` | M4 之后 M2 | 一个明确确定的词汇/地图和其数字提案。 | 单位、集合、表演访问和平等优先事项冲突如规定的解决;没有隐藏的频道音乐重写或普遍的情感规模。 |
| `renderPortableDsp` | M6 或单独选择的后列 | 首先,使用原始/域名支持和明确的数字/时间合同开始。 | 现有支持的处理、输入/状态、延迟/排序和选择的传输器;阅读图表或返回存储的WAV不是传输实施。 |
| `submitGeneration` | M4 | 工作/候选人交换客户端为一个准确支持的协议/报价。 | 冷冻请求/能力/项目身份,状态和取消规则,候选人关闭和清晰的分离从主持人接受。客户端不是本地AI引擎。 |
| `recordObservation` | M2 记录处理; M4/M6 实际运行集成 | 保存/阅读记录,并提供接收真实观察数据的授权路径。 | 起源、物品、环境和实际结果是明确的。预期停留 `not-run`召唤者不能沉默地将它们描述为测量观察。 |

原始 SDK 合同不需要所有这些输入点在一个图书馆或所有同时。可以以文档的行为引入额外的异常助理,如储蓄/出口;他们不得改变本地合同或涉及不受支持的操作。

<a id="2-moduleaction-matrix"></a>
## 二。模块 / 行动矩阵

下面是开发优先地图,而不是支持能力报告。原住民行动保持独立: `read`, `preserve`, `write`, `edit`, `render`, `generate`, `convert`, `exchange`.

| 模块 | 第一個有用的發展目標 | 下一篇: 保持独立的后续工作 |
|---|---|---|
| `basic` | M1 限制检查和原始比特出口; M2 解散的歌曲参考验证开始。 | 完整的模块解释,准确支持的版本和更大的输入限制。 |
| `midi` | M2 明确的笔记/事件/时间解释和分散编辑。 | MIDI 进口/出口方向、性能实现和音频发动机选择。 |
| `notation` | 保留未修改的数据和参考提前;编辑所要求的解释。 | MusicXML 地图、理性时钟编辑、笔记介绍和布局实施。 |
| `vocal` | 保留核心文本、语音和特殊轨道参考。 | 合并的语音/语音编辑,外部歌曲引擎和实际复合。 |
| `audio` | 保存源字节和描述器,而无需解码或执行它们。 | 区域/编辑计划执行、地板操作、源隔离和明确可执行的域名。 |
| `production` | 保留频道、设备、路线、自动化和不活跃的替代品。 | Routing-aware 编辑、 Take/Comp 选择、实际处理器和播放。 |
| `generative` | M4 请求 / 候选人阅读 / 写作 / 交换客户端。 | 供应商执行、实际生成、结果评估和授权接待。 |
| `expression` | 保持准确的伴侣和词汇依赖。 | M4 有限的解释和接受的具体编辑。 |
| `portable-dsp` | 保留图表/资源和明确的选择。 | M6 实行执行原始/域,数字条件和保留的转换替代品。 |
| `reproducibility` | 保留索赔/观察区别和准确的证据身份。 | 记录实际跑步或比较只有当它们发生时。 |
| `lite` | M3扩展,随后独立连接崩溃。独立的 Score-only 投影已经被编写了。 | 其他本地目标版本仅在其地图定义后。 |
| `efficient-exchange` | M4 地方资源 / 投资 / 交易实施。 | 网络运输适配器、部署和真正的多方互动性。 |

保留一个不透明的伴侣不会建立种族主义 `read` 这个模块。编辑一个核心参考可能需要了解伴侣,即使界面只会改变一个笔记。当这种关系不受支持时,一个有限的SDK拒绝或缩短操作,而不是沉默地删除数据。

<a id="候補coreの曲名副題編集と54互換投影"></a>
### 候选人Core的曲名、副主题编辑和5.4兼容投影

| 入口 | TypeScript 和 Python 操作 | 符合條件 |
|---|---|---|
| 单人候选人OSTF | 替换曲名、添加、更换、删除副标题,并应对单核心的 5.4 投影。 | SDK 编辑需要原始 SHA-256 和工作长。转换器返回输入和输出标识符,拒绝对现有输出进行上写。投影需要固定 5.4 的响应范围和重新转移的完整一致性。 |
| 候选人OSTFP | 在包中更改Score的曲名,并添加、更换或删除副标题。更新依赖文件的束缚,并将相应的资产和文件投影到5.4。 | 每个操作依赖文件的条件,请参见API参考。保存Render、证据和准备会议有个别的条件。 |

在候选人合格考试中,固定可携带DSP例04的随机补充文件的Manifest宣言和完整工作,在候选人编辑后和投影到5.4之后,合并。在Windows上,两SDK的投影ZIP的SHA-256相匹配。返回测试也成功了Ubuntu 24.04和macOS 15的隔离分布CI 46255458309。避免未回应的随意补充到历史,从候选人完全恢复前ZIP的路径也确认了两台OS的隔离分配CI 46256197194。从目前状态的 5.4 输出中删除脱离文件,并返回历史 ID 的对比在 Windows 的 SDK 两者中确认。JSON 只添加改造,宣布旧 SHA-256 的输入,这两者都是 SDK。 `SDK.INVALID_MANIFEST` 我拒绝了。拒绝案例也通过了Ubuntu 24.04和macOS 15的隔离分布CI 46255726775。

使用固定可携带 DSP 例04 的分布式 CLI 考试将对同一候选人评分的曲名编辑和副标题添加、更换、删除的单一OSTF 和OSTFP 投影的 5.4 个评分进行完整比特比较。

<a id="3-capability-record-requirements"></a>
## 3、能力记录要求

在实施操作时,至少在实施文件中记录下列内容,并在作者情况下记录本地实施档案:

| 现场或事实 | 需要的治疗 |
|---|---|
| 实施身份/版本 | 命名现有代码发布/构建正在描述。初始版本、规格版本和SDK版本仍然分开。 |
| 正確的文件家庭 | 列出准确支持的版本,不 `latest`,一个野生卡,或一个假设的未来6.0家庭。 |
| 操作 | 只列出在该范围内实施的行动。 `read` 不包含 `edit`, `render` 或 `generate`. |
| 完整/限制范围 | 国家缺少的结构、转型方向、原始和域。助手类型或分裂骨骼不是完整的模块支持。 |
| 限制 | 在相关单位中宣布操作限制;返回限制错误,而不是失败的成功。 |
| 依赖关系 | 识别现有可用/不可用/未知的处理器、资产或许可,而无授权。 |
| 一致的报价 | 国家组合实际上支持在一起。消费者不应结合与不相关的报价。 |
| 证据基础 | 用途 `self-declared`, `authored-fixture` 或 `reported-observation` 根据实际基础。一个源文件单独不提供运行时间观测。 |

SDK 覆盖计划本身使用步骤,而不是规则 `claims`/`offers` 形状不要将这条路线图作为实施档案进行序列化。一个标准模块符合要求需要完整的相应的本地结构和语法。

<a id="4-testfixture-design-for-later-work"></a>
## 4、测试/固定设计后工作

案例应该区分行为,实施可能会否则混淆:

1. 原始比特与 JSON 值以不同的白空间/命令重新编辑。
2. 保留原始档案,而不是新 ZIP 包含同等会员付费。
3. 一个可变的呼叫器泡沫,而不是一个不可变的项目/请求手册。
4. 一个理解的字段,而不是一个模糊的保存的延伸。
5. 一个完整的项目与缺乏保护或需要依赖的碎片相比。
6. 一个一致的报价与不一致的能力的联盟相比。
7. 现有基础与旧基础在表达或DSP后改变。
8. 接收的候选人对接收到主办项目的候选人。
9. 一个预期的观察/预期的观察,而不是真正的获取结果。
10. 混合波形状与笔记标签相反,独立编辑的源组件。

使用准确的作者 5.4 字符作为源材料,但不要将其预期的结果作为新测量的通道进口。在随后授权的检查,记录语言/运行时间,代码审查,固定身份,命令和结果。在不验证指示下,保留相同的案例并标记执行 `not-run` 没有阻止授权实施。

<a id="5-sources-and-version-boundary"></a>
## 5、来源和版本边界

- [通过的SDK合同,第2至10节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [采用实施资料,第3至10节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [现行发展计划](DEVELOPMENT_PLAN.ja.md)

兩個 SDK 都會實施未確認的預測和更換已有的獨立核心 5.4.0 子標值,分享比特準備路徑。标题插入和明确删除有未经记录的预览和写作为单独的核心和相同的有限的OSTFP范围。兩個 SDK 也實施了未經登記的 OSTFP 子標預覽和替代,為同一結束的伴侶設定,如標題作者,並且獨立的標題替代,以原始 SHA-256 和比特長度。此操作保留所有源字符在标题值标志之外,并返回一个单独的字符字符。预览共享替代路径,并报告原始和结果的身份,预先和提议的标题,以及更改的指标。包标题预测的存储影响的分数和生产排泄物和显明文件描述,并分享作家成员准备预测目标排泄物,当审查是不必要的。兩個 SDK 也分享存储的 ZIP32 尺寸和出發限制檢查,在預覽和寫作之間。包装和历史文件需要在包装编辑之前进行审查。兩個 SDK 都會實施未經註冊的最小 OSTFP 標題替代,更新在 Manifest 的 Score 消化器,並發出存储的 ZIP32 排放器。资产意识变量保留原始本地资产成员比特和强制性描述。兩個 SDK 都實施了目前的 Production 0.7、Expression 1.0 和 Portable DSP 1.0 同行的未經登記的標題連結。他们更新支持的分数点,任何声明表达或DSP生产点,以及受影响的 Manifest 消化器。Opaque 扩展、表达报告、 DSP 显示替代品和 Production Audio Model 数据仅可进行审查。

参考内容随后可用 `python tools/bootstrap_baseline.py`是的所有未来的 6.0 更改都必须跟踪到一个实际的草案决策和支持的版本强制性。这个计划的存在并不定义一个新的电线格式。

兩個 SDK 實施未確認的固定跟踪事件檢查,並提供實質化 Core MIDI Comp 選項。现行单组会员选项是实施和未经批准的。兩個 SDK 都報告未經登記的外部 MIDI 入口警告,在持續源運行之前,可獲得授權的 CC、Program Change 和 Pitch Bend,並保留了論理的 Bus 搜尋和有限的渠道解析度。Entry-Tick 命令密钥诊断涵盖未针对的控制变更、程序变更和 Pitch Bend 以及连接和未解决路线报告。两个 SDK 显示每个支持的输入参数的最终明确写的值在一个解决的逻辑路线上,并将关闭的终端密钥留下未解决。两国SDK报告未登记的入口银行选择和计划变更协会。完整的设备状态仍然被排除。兩個 SDK 都會實施未經檢查的 Core MIDI Comp 地圖分區和源引用檢查,以便固定軌道。SDKs 检查 Core Take Group 部分 anchor 交叉和集体本地 acyclic 父母 接收参考。固定跟踪事件通行检查保存了核心访问选项参考,包括在所需计划或访问之外的过渡。生产音频访问检查共享相同的存储过剩对和源间隔检查,并验证集体本地音频计算ID。核心 MIDI 和 生产 音频访问检查 分享 部分 anchor 和 parent 接收验证。两台SDK检查生产音频计算覆盖、区域参考和物质化输出存在。两台 SDK 都检查了 Audio Comp 过渡组合、作者候选人 Tick 覆盖、窗口覆盖和输出模式兼容性。对于输出区域,两SDK检查每个输出超越符合已宣布的线性过渡和其保存的Fade-out和Fade-in时间。SDK 检查候选人和输出板的总和框窗对声明的音频源代数据,包括显示的输出。两家SDK的报告限制了过渡自由地区模式输出,单个候选人任务。种植报告区分存储的利润和折叠包平等,揭示准确的合理框架终点,并确定区域领域无法代表的部分折叠。两个SDK检查在一个音频接收中超越候选人,在一个生产渠道上超越音频接收集团,而未管理的区域则跨越一个团体范围。SDK 两者均在 Core MIDI 和 Production Audio Visit 检查中验证保存的直播政策和选择历史序列,而 Audio Live Resolution 则共享相同的验证。Core Visit 检查检查了组身份、所有者跟踪 ID 和存储了活跃选项,即使在固定重演之外。音频播放存储报告不合格的 Take Group 频道所有者,并保留缺乏活跃诊断。兩個 SDK 都展示了集團和 Comp ID 的連結 Core Take Group Validator,擁有 Track,儲存了活躍的選項,並儲存了最終的 Visit 超過。Core and Production Validators 分享最终访问和源范围检查。单独的核心验证器报告Clip Choice选择,候选人参考,承担所有权冲突和有限依赖诊断。单独的验证器解决了所有粘贴 Core 5.4 ref 类型的当前依赖。非当前依赖性保留,而不需要现场参考解析。固定访问检查使用相同的依赖性检查和报告影响固定轨道与未支持的,当共享Clip Choice依赖性未解决时。该包验证报告保存了 Production Audio 选项问题与会员路径和 JSON 指标,包括保存了 Audio Visit 超级参考和源选项诊断。核心和包验证器将指标添加到存储的直播政策、历史、部分 anchor 和父母接诊。两位证书员还报告了团体和候选人间隔冲突,缺席或出境的候选人,以及未经管理的内容,跨越一个团体。两位验证员还报告计算地图漏洞、过渡、分组间隔以及无效的来源或沉默参考。他们检查物质化产量存在和本地所有权,管理会员重复使用,保存旗帜,并超越MIDI产量剪辑。核心验证器检查笔记链接端点和双重对,独立输出笔记 ID,并适当的输出门,反对明确的计算沉默。该包 Validator 共享 Audio Comp 过渡窗口、材料化过渡窗口和 Fade 检查与 Audio Visit 检查。管理区域的分裂和源窗诊断指向个区域或声明资产领域。包作物诊断指向相应的产量区域,并包含有限的比较证据。目前的解码源覆盖和过渡收获相关性仍在等待。他们还检查每个带或 Comp 内部的 Clip 过渡,在固定轨道上过渡组和未经管理的 Clips 跨越组序列。他们还检查了核心MIDI Comp笔记链接,并启用了非零概率门,反对明确的沉默。完整的 Comp 输出通信和外部 MIDI 状态恢复仍然被放弃。

M3 開始於兩個 SDK 的無限 Lite 1.0.0 論理價值擴展。它发行Core 5.4.0的时间线,和谐,旋律和无时的字母根据规则。兩個 SDK 也解密有限的 UTF-8 输入,保留原始文件,拒絕複製鍵,並拒絕在有效的時刻網上數字旋轉。Opt-in 序列化返回有限的核心字节和源/输出身份。严格独立的逻辑价值崩溃正在实施和不受影响。严格的单个字节转换返回保存的源字节,有限的输出和两个身份。兩個 SDK 都展示了根據代碼和源 JSON 顯示器的結合結構發現。严格的崩溃现在接受一个有限的 Score-only OSTFP 与一个明确确定的 Wrapper-only 项目 ID 和 redundant 标题。成功的严格的比特转换可以发出与实际物品相关的实施报告。有限的拒绝报告和明确授权的歌曲数据投影是授权和未经批准的。对总体投影的全面损失分析仍在继续。

严格的比特合并结构拒绝可以携带一个被拒绝实施报告,仅涵盖发现的发现。破坏和限制失败,以及一个完整的损失存储仍在这个道路之外。

OSTFP的严格崩溃现在将Manifest和Score结构拒绝的发现结合在一个单一的有限报告中,每个问题都归咎于其来源文件。候选人验证故障可能会导致在得分根上出现严重拒绝。准确的源地准备诊断和损失转换仍在等待。

严格的候选人建设现在指向测量,速度,节点时间,板位置/标签和笔记时间/点/速度的源字段。其他早期失败仍然可以指向父母或根。允许损失的预测仅限于下面明确列出的甲状数据。

兩個 SDK 都實施了未確認的允許-損失計劃,以便明確命名獨立的歌曲字幕和描述線以及歌曲水平語言序列。它记录了每一个被删除的字段,并要求其余文件的准确重新扩展。总体音乐和OSTFP损失项目仍在等待。

小比特扩张和崩溃共享圆轮十级警卫,包括节奏。序列化现在在两条连接中发行 UTF-8 Unicode,并适用于加密输出的比特限制。数学的分数仍然可以有所不同。这些纠正是不可否认的。

共享 Lite 开发 vectors 覆盖了准确的曝光和合理的时间表,数字旋转拒绝,离线时间表,复制解码密钥, Unicode 输出,以及在发行 UTF-8 位长度和一个位低于它的限制。既存的 SDK 测试输入点都使用它们。作者所期望尚未实现。

Python CLI 展示了本地单独的 Lite 扩展和严格的核心崩溃,可选的实施报告文件以及配置的输入/输出/事件限制。TypeScript SDK 仍然作为图书馆。CLI 是作者和未经编辑的。

共享的严格相匹配的开发引导器记录了Lite频道输出、完成报告中的实际来源和输出身份、源仅拒绝的报告以及64查找证据的记录。粘着的Lite配置区分扩展到崩溃。这些 vectors 不执行,并覆盖单独的核心;包装包装和授权的错误仍然需要共享 vectors。

共享开发案例现在涵盖最小 OSTFP 档案身份,结合 Manifest 和 Score 发现,以及明确的 meta 数据错误与拒绝,当未透露的错误需要时。TypeScript 覆盖 SDK 存储的 ZIP32 输出和 Python 作者与标准图书馆 ZIP 作者输入。执行仍在等待。

M4 已未经验证的 Efficient Exchange 1.0.0 存储库,在 SDK 中进行查询。它验证了请求包装和付费负载,保留原始比特,并且不满足请求。Standalone BoundInventory 强制性和声明会员覆盖检查是授权和未注册的。可选的本地会员比特对已宣布的身份进行检查,与单独的显示视图比较。强制性终点和关键独特性在马尼菲斯特级别上进行检查。SDK 现在正在检查本地身份验证文件中的资源侧声明,并报告每项约束证据。全本地依赖验证和交易交易仍在等待。

當地 M3 檢查,當允許時,請獨立檢查 Lite 擴展和嚴格崩潰與共享的固定,然後檢查成功/拒絕的報告身份和 Python CLI 以保留现有檔案。作者 vectors 不设定方向范围的兼容性。

目前,Efficient Exchange 存储回复包已在两台 SDK 中进行检查。共享作者 vectors 覆盖包装和解码比特,本地可用性和强制性证据,以及错误阅读值的拒绝。执行仍在等待。

兩個 SDK 都有一個未經確認的 Efficient Exchange 泡沫要求和反應檢查,以便明確的比特範圍。一个单一的全范围的<unk>子也检查了整个消化。集合组合检查过度一致性,完整覆盖和最终全块消化。持久的转移状态和有限范围服务正在等待。

有效的交换本地范围响应编写是实施和未经审查。共享的作者 Blob  vectors 捕获 out-of-order overlap,冲突的 overlap,漏洞,空白的 blobs 和全身失败。这些 vector 与 SDK 测试输入点的集成仍在等待。

共享 blob 集合设置现在提供 SDK 测试输入点。兩個 SDK 也檢查了有限的 FragmentRequest 合成,包括正確的路徑和平面指標合成以及可選的共同單位引用。决策和依赖性覆盖仍在等待。这些路径是无限的。

當地碎片負載建設現在支持清晰的指標到身份檢查的分數和伴侶文件。节点 24.19.0 进行了 13 个源运行时间测试,包括选择、忽视、不完整的依赖覆盖和付费负载限制。类型检查、编制包装验证和Python执行等待。

碎片响应包装检查和有限的核心跟踪/部分 ID 验证在两条连接中都是经授权的。Node 24.19.0 源时间测试通过了 13 个案例,其中包括有效的回复和重复输入拒绝。接收者可以将返回值与准确的本地文件和每输入证据报告进行比较。本地生成列出支持的核心资源选择器的直接相关资产依赖性。过渡依赖的关闭仍然是无限的。

兩個 SDK 實施獨立的 Efficient Exchange BlobRecipe 重建,從明確不可改變的本地入口。TypeScript 源执行包括成功的重建和缺失、错误或过量输入。强制性提议包和比特强制性检查正在实施中,包括截图身份和结果的食谱输出会员资格在供应时。文件和资产描述形式、指标合成和变成会员会计进行检查。交付的准确文件对值级指标点进行检查,并对申报变更进行检查。原住民的强迫性和步行仍在等待。

當地提案資源預算現在通過現有的 OSTFP 閱讀器檢查了兩個完整的本地成員集,包括宣告資源連結和正確的 Manifest 平等。报告失踪身份证或当地检查已通过。托管准备状态,持久记录保留,食谱驱动的步行和原子承诺仍在等待。

當地提议預告片現在重建了從呼叫者提供的完整副本來源和字母的錯過結果。该报告缺乏复制身份证,并实施综合重建比特预算。主持人接受、持久保留和原子应用仍在等待。

Efficient Exchange 既存在 SDK 中的内存每电话/服务交易商店。它支持无能保留、局部预光更新、明确主机接收和终端记录保留。Wire statusRequest/discard parsing 和 ProposalStatus serialization 正在实施。状态接收现在证实了单调的更新和冲突的传输。实施了 Namespace-bound 检查点出口和验证恢复。由主持人管理的可持续写作、旋转保护和原子应用仍在等待。

兩個 SDK 都有一個記憶體效應交換参考承諾主持人與本地音樂 - 拍攝新鮮度,明確的同步主持批准,終端應用狀態和無能的接收。有限的承诺请求和相关的承诺结果检查和序列化正在实施。联合检查点出口/恢复和明确未知的接收回收正在实施。SQLite 适配器提供条件的原子检查点替换和不确定的认可和解。托管集成必须从可靠的检查点发布,并保护其存储;完整的可持续应用集成仍在等待。

<a id="generation-exchange-11-の成果物照合"></a>
### Generation Exchange 1.1 的成果

兩個 SDK 都會測試固定 5.4.0 要求和候選 ProjectArtifact 描述與完整的 ZIP 一致性,並將其交付到已有的 OSTFP 閱讀。可以单独执行会员的职位约定。Node 的固定例子。Python 运行, 全部提交, 候选文件和依赖关系的完整性, 工作转移, 招聘未确认或未实施。

对于固定 5.4.0 Submit,在两个SDK中实施了Base64、比特识别器、内线值和选定的会员的合并。在 Node 中确认了固定例子。存储护照的自动选择,要求的整体意义验证,与候选人保持联系。

固定 5.4.0 的候选人通知要求、工作合并、结果合作伙伴和标准、出口的直接资源解决方案都实施了SDK。转移依赖、状态迁移、招聘仍在继续。

对于固定 5.4.0 候选人的 OSTFP 内包,请在 SDK 中的 Score 和 Production 的 ID 和已知的直接参考。固定例12的标准和输出组在Node中进行验证。出力选择、音乐状态的同一性和依赖关系的整体检查仍然存在。

兩個 SDK 固定 5.4.0 的候選出力要求 ID 相匹配,解決出力背景的 JSON Pointer。实体、时间范围、覆盖和音乐状态的相同性仍在应对。

在SDK中比较活跃背景和候选ZIP的主要音乐文档和直接连接的相同性。Submit 的同等测试,整个推力依赖和输出覆盖仍然存在。

在SDK中,Submit的伴侣的存储要求,选择能力和报价,标准背景解决方案添加。完全的能力合适性和流动依赖仍然存在。

在完整的覆盖声明中,将整个项目或完全一致的纯粹JSON Pointer集合与SDK相结合。EntityRef、时间范围、部分集合和包含合并不符合。

候选人选择的所有者没有Core Track 部分参考解决在两个SDK。额外的实体类型、持有者参考、时间范围留下。

对候选人的源点和订购Finite的性能点进行积极的区域,并通过SDK进行测试。反号框、点、真实的声音不响应。

源框中,通过两个SDK连接的全数PCM WAV的框架界限进行检查。压缩音源及其他形式、点处理仍存在。

標準文脈的 insert/continue 寫入對象的 source/performance tick 點與 SDK 相結合。框点和应用时编辑范围的验证仍然存在。

候选人Core和Production EntityRef的反应表被添加到SDK。模型、Notation、Audio 的参考类型和覆盖性运行确认将留下。

候选人选择的Model、Notation、Audio的EntityRef 兼容表被添加到两SDK。行程依赖的检查和全面执行确认仍在继续。

在 SDK 中,插入和继续的完整数量的PCM WAV框点相匹配。其他音频格式、应用时编辑范围验证、EntityRef 的流程依赖仍存在。

要求的条件输入、重复性指定和候选人的输出、评估和编辑能力的明确资源将与SDK相匹配。其余的直接参考和流程依赖等持续条件正在处理中。

限制、连续状态和选择引擎的明确资源将与两SDK相结合。模型、笔记和音频的流动依赖仍然存在。

从 Audio Model 的选择路线跟踪主要直接领域的推移依赖测试添加到两个SDK。接入字段、操作、模型和笔记的过渡仍然存在。

Audio Model 的 Edit Plan 操作和主要输入参照的旋转依赖都与 SDK 相匹配。通过模型和笔记,其余的Audio的证据测试正在进行中。

模型和Notation的主要参见在SDK中进行转换。其余的插件参照和音频过渡未完成。

在两SDK中添加了Notation的内置安卡、工具、和谐、性能计划参考。音频交叉正在处理中。

Audio Object 的模型参考和 Model 和 Notation 作为起点的后续依赖都与 SDK 相匹配。从 Score 到 Audio 的路径和直播证据仍然存在。

Audio Model 的 Asset 设置、Render 输入、Score 插件将与 SDK 相结合。如果固定 5.4 保存的 Render 的重新发布条件未确定,则 Windows 确保 SDK 和 Converter 都可以以完整的字符串提取受审查的 Production 文档。提取符合上限,转换器保护现有输出点。全位提取和上写拒绝也通过了Ubuntu MacOS的隔离分布CI 46258573400。如果您指定相同的ZIP评论对外的Score,则在Windows中确认了没有输出而拒绝的额外对比。保存 Render 重新发布,如果未知的 Production 扩展留下,转移计划将保留。此对比通过了Ubuntu MacOS的隔离分布CI 46258978642。保留时的记录将返回计划相同的JSON诊断,如果输出不存在,则不会创建新的,如果已经存在,则将保持内容的Windows的两个转换器。

在 Windows 中,OSTFP 和 STFT 窗口和资产 ID 的插入,以及准备编辑计划和未解决的 ID 的插入。 `SDK.INVALID_MANIFEST` 我在SDK中确认了这两件事。反对异常宣言也成功了Ubuntu MacOS的隔离分布CI 46257331232。在Windows上,正常的候选人OSTFP在两个SDK上下载,并确保原始ZIP和清晰连接的面具资产完全兼容。对资产窗口的明确连接和指数长度的测试通过了Ubuntu macOS的隔离分布CI 46258004416。保存Render的窗口输入缺陷、拒绝SHA-256不一致的后续对抗已在Windows的SDK中确认。在 CI 46267371324 的 Ubuntu 和 MacOS 隔离分布中,Audio Model 的 CLI 自动识别了 5.4 和 6.0 候选人,并拒绝了 Manifest 草案。通过短 STFT 窗口的诊断和 Render 的检查保留也通过隔离npm 轮子确认。个人资料交叉依赖关系和音频处理后重组的实质性测量仍然存在。

在原始试验的阅读路径中,分析区、假设选择、估计对象、无操作的准备计划和预频代替雷德的参考都以SDK进行测试。TypeScript 确认了分析、计划的接受和旧的ScorePin的拒绝。完整的Render接收和在Python中的操作未被验证。

随后的TypeScript验证确认了与WAV和Production区的存储Render接收,输出比特恢复,输入和设置的pin缺乏和旧设置SHA-256拒绝。设置资产的束缚。 `dataInputs` 测试已经在SDK上实施,Python 还没有运行。

分析进程测试了资产、框架坐标、行尺寸和保存Render的输入点。通过 TypeScript 查看路径。Python 和音频信号的转换结果未被验证。

对非破坏编辑计划的gain、pitch-shift、formant-shift、reverse、time-warp、replace 进行两项 SDK 的评论。通过TypeScript查看 gain・time-warp·replace的阅读路径。Python、处理结果和播放未被验证。

与曲线和STFT面具相匹配的编辑操作的单位、坐标和资产连接都用SDK进行测试。通过 TypeScript 查看了 picch-curve 和 spectral-mask 的阅读路径。Python 和处理结果未被验证。

音源分解的组合波形、选择频道行、残差、重组证据和非线形处理资产的连接,都用SDK进行检查。通过 TypeScript 查看阅读路径。Python 和 PCM 的重新配置未被验证。

发动机操作、能力要求、处理器的自我声明、设置和参数资产的pin 都用SDK进行检查。通过 TypeScript 查看阅读路径。Python、发动机运行和替代播放未被验证。

opaque asset、未解决计划和替代Render的存储选项将通过SDK进行检查。TypeScript 确认保存原始字节,拒绝同时选择,并保留已转换未解决的 Render。Python、Visit 和其他播放和delta 未被验证。

德拉的原、出力区一对一应、宣言格里德和保存选项,两SDK进行检查。通过TypeScript确认了指定的常规位置和Visit位置的delta测试。Python 和 Visit 的 Comp 交换等全域和信号添加未验证。

添加了没有保存Render的Audio Model的自动转换到两个SDK。TypeScript 确认了分解和资产转移,保留旧OSTFP 的完整字节,Visit 的Comp 转换的替代竞争拒绝。Python 和保存 Render 的新Score 重新发布未被验证。

明确指定保存Render的重新发布添加到两SDK。通过 TypeScript 确认了新的 ID、Score pin、参考历史和资产的保留。Python 和所引入的历史参考的独立认证未被验证。

随后的两个SDK,可以将呼叫方指定的上限历史、过渡时的Score、Production、资产束缚相匹配。通过 TypeScript 确认了对合并成功和拒绝修改。Python 和语言之间的联系尚未验证。

保存 Render 转换 将 Validator 添加到 SDK 两者。通过 TypeScript 确认了历史、Production、Manifest asset 连接的诊断位置。Python 尚未运行。

原始音频模型的阅读测试可从两个SDK的Validator中获取。返回资产、范围和保存Render的第一个错误的Production路径和JSON Pointer。通过 TypeScript 确认诊断位置。Python 尚未运行。

在随后的实施中,两SDK的Validator将总结并报告独立的proxy、分解和编辑操作的诊断。无法验证依赖的存储Render将被从测试对象中删除。TypeScript 已确认了多种诊断和Warpe anchor位置。Python 尚未运行。

两SDK的试验Validator以ID单元跟踪无效的来源、分析、对象、代表和计划,并继续独立保存Render的测试。在 TypeScript 中,我确认了多个分支和正常阅读。Python 尚未运行。

保留Render的ID、文件通道JSON Pointer和第一次影响的诊断都包括在SDK的Validator结果中。通过 TypeScript 确认了来自故源缺、循环、无效源、Object・Representation 的传输。Python 尚未运行。

Audio Model Object 的模型相关和父母/替代系谱用 SDK 进行测试。TypeScript 确认操作的所有权计划,混合循环,缺失的祖先,从 5.4 保持转移。Python 尚未运行。

分析和编辑计划的替代序列也通过SDK进行检查。TypeScript 确认了循环、前任缺陷、保留Render 的原因位置、正常序列的保留转移。Python 尚未运行。

存储无Render的Audio Model 可用 SDK 编辑OSTFP 的Score 标题和副标题。通过 TypeScript 查看参考更新、资产和历史保存、保存Render 的 Manifest 标题编辑。Python 尚未运行。

以清晰的指定保存Render的重新发布和编辑之前进行试用OSTFP的历史保存,并添加了在两个SDK中打开历史的API。通过 TypeScript 验证了新旧的 Score Pin 和 比特保存。Python 與重新發行證據的獨立結合並未實現。

随后的两个SDK可以单独和一致结合与Score meta数据编辑相伴的Render重新发布证据。通过 TypeScript 确认了段落的合并和变化的诊断。Python 和多个阶段的自动连接尚未实现。

多阶段的Render证据,与段数和累积比特数量的最高限度相匹配的API添加到两SDK。TypeScript 确认了两次编辑和 5.4 转变链、每个上限和路途变化诊断。Python 尚未运行。

在 SDK 中,从Score侧返回Audio的模型参考。依赖的测试结果和必需的输出与Validator诊断的连接是下一个工作。

兩個SDK合併的候選人必須出力、依賴、資產及背景診斷。状态通行、取消、招聘仍在继续。

在SDK中,Submission和即时Job State的联系和转移相结合。与候选人通知相匹配、过去历史、填写和取消留下。

在SDK中保持Job State和候选人公开。存储过去顺序、填写和取消的回复记录将留下。

SDK 和 Status Request 和 Job State 都将符合近期同一阶段的进展。取消和过去的历史将留下。

在SDK中,取消批准、终止、拒绝的答案相匹配。与过去的Snapshot的竞争跟踪仍在继续。

将保留的Generation Exchange历史和候选人公开信息添加到SDK。能力交谈,诊断信息,客户集成仍然存在。

在 SDK 中,满足Generation Exchange的能力查询、答案和提供的基本条件。必需功能的覆盖检查和诊断客户集成仍然存在。

在 SDK 中,将Generation Exchange 的诊断通知和历史记录集成到本地。提供的必需功能检查和客户存储协调正在进行中。

选择Offer的条件输入、输出、编辑和限制声明将与SDK相匹配。资产声明的封闭、语言、长度和个性化功能的评估将留下。

在 SDK 中,将广告设置、环境资产和冻结Submit的声明和链接结合起来。语言、时间限、功能不同兼容性正在响应中。

两SDK处理提供的语言、一定速度和整数上限时间合并、自定义限制的证据不足。可变的节奏等时间相匹配。

将报价的可变速度区域与SDK相匹配。有限Visit和框架的上限仍然存在。

在 SDK 和 Limited Visit 和 PCM WAV 连接的单个范围与 优惠上限相匹配。接入诊断合适表和共同验证例子是下一个项目。

固定例子10-13的Discovery、Submit、候选人、历史、诊断和取消竞赛中,两SDK的回归测试被添加。Node 的源源已验证。Python 运行,TypeScript 正式构建,提供者永久性仍然存在。

在SDK中实现了供应方的本地Submit等性。永久化工作状态、候选人公开、失效和状态损失仍存在。

在两SDK中处理提供方方平等性记录的检查点和失效、状态损失标志。乔布斯纳普肖特和候选人工作的核共存仍然存在。

提供方的台帳、Snapshot、候選ZIP的共同保存添加到兩個SDK。在 Node 中重新启动 SQLite。与前版的移行限制和Python运行仍然存在。

共同检查点的前版与转移测试添加到两SDK。原子更新与提交和公开响应的提供方合作仍在继续。

Generation Exchange 1.1 提供商已经实施了 Submit 的确认保存和重新发送答案。候选人、Job State的共同发布、供应商的Status Request、Cancel处理、实际转移与相互操作、TypeScript型测试和Python运行等。

提供方候选人通知和结果ZIP和Job State的共同公开添加到两SDK。提供方的状态照明、取消和实际运输将留下。

双方SDK提供商可接受状态照和永久取消接收。工人的明显状态转移、实际运输、相互运营仍在继续。

提供方工的开始、进展和终结委托加入了两SDK。Node 的 SQLite 运行已验证。Python 型测试和实际转移的相互操作仍然存在。

Generation Exchange 的操作 `spec/6.0/CONFORMANCE_AND_VERSIONING.md` 参见。Status Reply 记录回复 ID 错过时的束缚强度。M5的转移前测试是下一个项目。

M5的OSTFP转移前测试被添加到两SDK。已在Node中确认现有固定 5.4.0 包和创建的旧版本声明。单一的核心和正式的转移仍然存在。

两SDK的过渡前测试扩展到单一核心,并添加了旧版本的Core、OSTFP和依赖缺陷的回归例子。原始转型形式正在制定中。

M5的原生转型合同草案和历史部分计划。试用识别器的列表 `registry/native-migration-draft-1.json` 为参考。两个 SDK 均可转换无素材声明的独立 Core 以及包含受支持 Production、Expression 和 DSP 文档的包。保留 DSP 示例文档与已保存音频的绑定，也保留 Expression 示例中未引用证据素材的报告。其他渲染的证据、扩展与实现报告、其他配套文档及 Python 运行验证仍待处理。

SDK 将 5.4 包在历史上开放到独立的顶端,并获得Generative Music 和 Reproducibility 宣言。处理外部连接的创建和合并,以及与Manifest的射影连接的生成背景和未确定的重复性声明的包装内存。旧证据的活跃转移、候选和观察包内存储未实施。

尝试Manifest或Score的名称更改应对新ID的明确性产生和重复性文件的重新发布。Score 编辑将对目标范围的 Production、Expression、DSP 重新连接。返回旧 ZIP 和旧文件,并保留对外成员的完整工作。编辑Score的合作伙伴,包括活跃的会议和证据,需要另一个合同。

當地實驗計劃 `tools/build_native_draft_schemas.mjs` 以便组成。继承结构与SDK操作范围的差异 `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` 我记录了。SDK 的下载不包含外部 Schema 验证器。

固定案例03至05的转移输出与生成方案相匹配的独立脚本添加。在目前的环境中,Ajv无法获得,Draft 2020-12的全面验证尚未进行。文件版本和有限的个人资料条款在Node.js上相匹配。

两SDK验证的外部背景的试用生成要求创建和验证。结果文件的标识符和简单的笔记差异,Manifest的变化,伴侣pin的重新计算,检查剩余成员的身份。考验的候选人在当地条件店招募,通过招聘ID进行重新发送。报告列车的有效性重新验证,Python的运行确认未实施或未验证。

`examples/sdk/draft-adoption.md` 这里有语言接收回报样本。在 Node.js 中创建和重新发送。通过 Python 打开相同 SQLite 的相互操作验证未进行。

在 SDK 中,您将创建、验证和存储分布式会议的准备截图。检查有限计划的所有Visit的ID和源范围、开始位置和计划顺序的交换、同一时钟和UTC时间顺序、认证ID的开始和停止。对候选人重新绑定,将每个Visit区的所有区域进行比较。访问开始位置和保持播放长度的后续区域之间的移动仅拒绝,在CI 46247998990的Ubuntu macOS候选职位确认了两SDK。认证本身,网络转让,时钟同步,事件包内存储未实现。

OSTFP 5.4 音频模型验证器适用于两台 SDK。TypeScript 源套件练习 Render pins 和 Scoped 诊断。Python 运行时间验证、全Visit Fallback 验证和音响验证仍在等待。

两家SDK实施最终草案 Visit Audio 模型对部分和参与区域边界进行选择检查。參與地區的步驟滑點在選項檢查中得到支持。音频验证和Python运行时间验证仍在等待。

兩個 SDK 報告保存了 Visit 選擇與 Render 和 Edit Plan 身份、源 Tick 和半開的 Visit 間隔的衝突。TypeScript 还执行未解决的计划,由 Visit override 选择。验证范围已保存选择。

Standalone 项目核心到基线 5.4 投影在两个 SDK 中实施,以便通过前进迁移可重复输入。双方都实施了对生产、表达、可携带DSP和经授权DSP补充的相关现状草案。可选存储的音频模型雷达可以用基线插槽重新发行。独立选择的Render投影验证使用准确的ZIP草案,并比较结果的基层成员身份。Batch 诊断共享一个单一的重演为提供的 ZIP 草案。草案会议和证据投标和完整的个人资料一致性仍然不完整。

共享草案计划检查,在可选、必要、未知和错误的补充声明上进行两项实习。已知的可选例子在移民和投影中保持比特相同。其余的三个案例保留了原始来源,并返回路径的移民阻塞器。

兩個 SDK 在每個語言內使用一個常規檢查,為計劃會議準備、固定 0.7 個事件位置和 Generation Exchange Performance Tick 順序。此覆盖问题已订购终端访问通道和范围解决方案。源条款和剩余的时钟转换工作在 D6-104 地图中进行 `spec/6.0/DECISIONS.md`.

十进制时长 API 支持 OSTF 5.4.0、6.0.0-draft.1 以及候选 6.0.0 中的一次有限 Visit，也支持在显式给出时间线时长的候选 Score 中按 Source Tick 选区。两者均使用 Score 和 Offer 的原始字节。Source Tick 与反向 Visit 的示例覆盖不同时钟、精确相等、较小十进制数舍入到相同 binary64 值、速度变化及 128 个区间的边界。不支持跨多个 Visit 比较。

两家SDK报告了独立的基线投影阻塞器,用于项目生成、可再生性和分布式会议伴侣。存档提取保留了被阻止的会员和他们的ZIP身份在两个SDK。活跃的遗产重新解除仍在等待。

兩個 SDK 的作者獨立分配 0.7 準備了明確的參與者<unk>和計劃的 Score 點。在基线包装投影期间进行明确准备的会议重新审议。兩個 SDK 檢查準備會議投影,反對供應的來源 ZIP 和 Roster。活跃的生命周期的预测仍在继续。

兩個 SDK 作者 一個外部 可再生性 1.0 資源 - 只有在重新播放和檢查一個基線投影後報告。Standalone Active Generation 1.1 背景编辑适用于关闭的音乐拍摄子组。兩個 SDK 都支持附加新一代 1.1 背景,並提供獨立的連結拍攝。两个SDK独立验证现有伴侣的活跃背景。请求重新解除仍在等待。

兩個 SDK 都支持在基線投影期間投影計劃生產和可再生成員的投影檔案。外部投影来源支持相同的选项。保存的草案证据仍然与其原始主题有关。

明确的证据档案通过投影、登记和准备会议验证以及外部来源认证支持。TypeScript 源套件覆盖了从验证的设计音乐截图中重新创建一个新的基线 世代背景。

创建的草案宣言计划确保支持的强制性类型,单曲的活跃角色和相应的所有者的存在。SDK 读者继续执行准确的文档路径和资源链接。这些附加拒绝示例的独立 AJV 检查被授权,但在当前环境中不进行。

草案包证据主体图表引用所产生的宣言,并排除包证据描述者。读者比较了真正的计划的宣言。TypeScript 源测试实行重复证据和非零准备的审查拒绝。

草案宣言、历史、会议和证据方案共享准确的身份限制。创建的草案路径执行语法限制,而读者执行Unicode标准化和档案会员资格。TypeScript 执行 ID 长度限制。

草案外部证据和 发明请求/结果计划共享艺术品连接结构。请求文本在读者和图表中排除单独的字符。作者计划的见证人被列入AJV检查器。

TypeScript 和 Python 使用共享草案 要求 边界和结果新鲜度 vectors。TypeScript 执行已完成。Python 执行正在等待。

共享一代固定练习 注明边界容器和准确的生产分数回归。它包含一个替代的资产,具有自定义的插槽,并确认这一点仍然落在笔记仅包范围之外。TypeScript 运行了这些案例。Python 仍然是未经修复的。

两个SDK从一个提议的分数中实施分散的候选人包装,返回候选人ZIP、输出背景、结果和包范围验证。TypeScript 包含依赖于生产、表达和 DSP 插件。Python 运行时间覆盖仍在等待。

TypeScript 通过 SQLite 验证了 SDK 授权的候选人的采用,可接受的重复播放和基于钢铁的拒绝。候选人作者报告不支持依赖的证据,并提出重新审议。相应的Python采用测试是作者和未执行的。

准备的会话重新连接支持在两个 SDK 中进行分散的笔记更新。TypeScript 验证了新的 Score 插件,并拒绝了更改的权威; Python 运行时间覆盖仍在等待。

注明候选人编辑支持明确重新提交内置草案的《世代与可再生性证据》在两个SDK。TypeScript 测试角色和独立的候选人验证。Python 执行正在等待。

兩個 SDK 檢查已保存的 Render 依賴於所提出的分數,並報告受影響的 Render 和之前的出發身份。候选人作者拒绝未支持的Render替代。TypeScript 测试了预测和拒绝; Python 仍然是未编码的。

兩個 SDK 檢查一個獨立供應的替代 Render 的連結。兩個 SDK 都會檢查單位轉換包的子套件,並提供一種精確的生產成果和其他成員的準確保留。准确的表达和可携带的 DSP pin 更新在更换包验证器中得到支持。确认单租替代的明确采用使用现有条件检查点合同。报告重新发布、Python运行时间验证和音频检查仍在等待。

一个存储库内的 Node 24 源运行器运行了两种 TypeScript 测试文件。它不设置编译器、声明、Python或图表符合性。查看目前的发布阅读审查,在docs/RELEASE_POLICY.ja.md。

共享间接 vectors pin 固定迁移档案和一个完整的单一Render替代采购交易。TypeScript 在 Node 24 下运行 vectors; Python 消耗相同的 bytes 但仍然是未经记录的。

共享间接测试还覆盖了基线逆向投影、固定资产比特和保存的Render 重新播放。TypeScript 在 Node 24 中通过了这些案例。Python 交叉运行时间确认仍在等待。

<a id="efficient-exchange-の再開ケース"></a>
### 重新启动 Efficient Exchange

[共通的维克特](../../../../sdk/fixtures/efficient-blob-cases.json) resume-with-retained-pieces 是用来补充缺点的路径,保持所测试的范围。通过 Node 24.19.0 的 TypeScript 源测试验证。虽然 Python 方面也包含了相同的输入和预期值,但 Python 运行时间无法使用。重新启动存储未被验证。

添加了两个SDK存储的请求和回复的重新检查API。TypeScript 确认了拒绝错误的答案和整个黑客的合并。Python 已完成,并且仍有执行确认。

固定案例04和其验证的衍生案例,确认了TypeScript的审查文件检测、标题编辑后Score、Production、DSP、Manifest的直播链、ZIP长的预测、资产比特保持。Python 添加相同的验证,并留下运行验证。

基于固定例04的相同资产的文件共享、重复绑定和不一致资产的测试被添加到两个SDK。TypeScript 源的运行确认,并留下 Python 的运行确认。

Core 5.4 资源线结构Validator 已添加到两个 SDK。TypeScript 已确认未宣布的项目、指示器的滑板、必备项目、旧字符保存。Python 运行和 OSTFP 会员护照的集合将继续存在。

從 OSTFP 獲得Score 資源線構造診斷的 API 加入了兩個 SDK。确认了在 TypeScript 中输入的Score 会员的位置以及 ZIP 和 Score 的完整字符。Python 仍然存在执行验证。

OSTFP的资源结构诊断对象添加了Portable DSP 1.0.0。TypeScript 已运行固定例04 和其衍生例。Python 验证和其他伴随文件的支持仍然存在。

OSTFP 添加了 Music Expression 1.0.0 到资源线的结构诊断。按固定例03和衍生例进行TypeScript验证后,Python的执行验证将留下。

基于固定例子09和10的Reproducibility和Generative Music的资源诊断已通过TypeScript验证。Python 运行和输入器的结构诊断仍然存在。

在固定例子09、10的衍生例中,DecodedAudio 和 extensions 的插件诊断、显示器的滑板、旧 ZIP 保持在 TypeScript 中确认。Python 已被验证。

在固定例04的衍生例中,我们通过TypeScript验证了Production asset行的使用条件和额外字段。Python 添加了平行执行和测试定义,并留下运行确认。

Manifest 的 Asset 和 Binding 的专门结构诊断添加到 SDK 两者。通过 TypeScript 确认了多种违规行为的集合,并保留了前 ZIP 和 Manifest 的完整字符。Python 已被验证。

添加了Manifest的路线、Score、伴随文件的基本结构和Score版本相应的Session的插图。TypeScript 已确认混合结构的集成。Python 已被验证。

在 Manifest 结构诊断中报告伴随文件的条件和没有必要的文件的束缚。TypeScript 已确认,Generation 版本的差异和重复,DSP 的同行文件缺乏。Python 尚未运行。

固定 5.4.0 OSTFP 的步骤 Validator 已向 SDK 发布。通过 TypeScript 检查所有 4 个阶段的诊断路径,然后让 Python 运行。

兩個 SDK 的 CLI 可用於固定 5.4.0 OSTFP 的階段測試。Node 源 CLI 的正常输出、ZIP 诊断、输入错误和论点已确认。通过 Python CLI 和分布器的操作未被验证。

兩個SDK的Validator CLI加入了單一Core 5.4.0的資源構造和Song参考模式。固定案例02和衍生案例的 Node 源 CLI 已运行。Python CLI 和分布未被验证。

Core Take Group 测试连接到 CLI 和 OSTFP Validator。已确认在 TypeScript 中输入的Score 的未解决轨道。Python 和固定版本的类型参考的额外诊断仍然存在。

固定 5.4.0 的交换资源参考连接到单一的核心 API、CLI 和OSTFP Validator。TypeScript 已执行声明确认、实用工作限制和缺乏时拒绝。Python 和模型转换的验证仍然存在。

TypeScript 确认了原件丢失时的碎片保持、不绑定和 Interchange 声明黑客的不一致性。Python 的运行确认仍在继续。

Interchange 的 mapped・estimated 转换先的类型和所有权的斯科普已通过 TypeScript 验证。在单一核心中延迟需要的参考,并在OSTFP无法解决的情况下返回错误。Python 仍在运行。

并添加了两SDK的Interchange路由器测试。通过 TypeScript 验证了 byteRange 的边界和 stale 保持。Python 未被验证。

兩個SDK的Interchange轉換記錄加上特點範圍及損失和出口資源的診斷。通过 TypeScript 验证缺陷和不一致性,并留下 Python 的运行确认。

已添加到两个SDK的原始提取物,指定了固定版本Interchange的Source ID。TypeScript 确认了准确的字节识别器和缺乏源、mapped、omitted 的参考诊断差异。Python 仍在运行。

Converter CLI 添加了保留原始输出。Node 的源 CLI 确认了完整的字符和输出前的非上文。Python 和包装同行命令的运行仍然存在。

添加了安装的成果的Smook验证。通过Node的实验转换,通过npm tgz引入了本地,并确认了与Validator Converter的输出竞争。正式的TypeScript构建和Python wheel未被验证。

固定案例02的单一Core旅行和例例09、10、12的证据重新发行的诊断和提取添加到共同验证。TypeScript 已运行,Python 未被验证。

添加了资源束缚到Generation・Reproducibility的证据提取,并在固定例子09、10、12中从TypeScript确认了资产的完整比特。Python 将继续运行和重新发布。

固定例10、12的Generation Context重新发布准备在两SDK实施。用 TypeScript 相匹配了旧的 Snapshot 和独立的顶限。Python 运行和创建新的背景。

固定案例10、12的要求、候选人、Context之间的响应和Snapshot诊断的传输在TypeScript上进行。Python 运行和创建新的 Context 仍然存在。

从历史Generation Context中添加了创建另一个ID的外部试用Context操作。TypeScript 确认了从固定例 12 创建、验证、历史 ZIP 的字符一致、ID 重复使用拒绝。Python 仍在运行。

在固定例12中,通过TypeScript进行了将新背景与过去候选人连接的SDK的历史测试。Python 未被验证。

对于基于转移的Context的新要求,在TypeScript中确认了固定例12的来史、Context识别器、新指示和历史要求ID的拒绝。Python 仍在运行。

使用固定例12的转换要求的候选人需要重新发布表达报告。TypeScript 确认了结构化错误和招聘库的无变化。Python 运行和报告重新发布。

固定例12的候选人以TypeScript创建和采用,保持转型ZIP的Expression报告。Python 运行和历史不一致的额外测试仍然存在。

固定案例12的衍生案例确认历史报告缺乏和拒绝修改。在招募历史化第一名候选人后,下名候选人将保持前ZIP的全职工作。TypeScript 的源路径已运行。Python 可验证。

固定例09的Reproducibility历史化和新未知的证据通过TypeScript验证。与 Python 共享资产的额外案例仍然存在。

通过 TypeScript 运行了由固定例09 和共享资产的衍生例的原始 ZIP 恢复。通过 Python 和 Converter CLI 的运行仍然存在。

在 SDK 的 Converter 中添加了 restore-source。使用实验性转换器安装的npm包中确认了原来的ZIP恢复和非上写。正式构建和Python未被验证。

固定案例09的规划、明确历史化、恢复已在Node源CLI上确认。在 npm 安装的路径中,确认了正常转移、默认拒绝和恢复。正式构建和Python未被验证。

固定例05的音频模型衍生例中,确认了由Node源的Converter明确重新发布和SDK输出一致。Python 运行和正式构建尚未验证。

在固定例05的衍生例中,从Node源的Converter转换器与转换Render相结合,并确认与SDK结果一致和没有转换记录的情况区别。Python 和正式分配的运行未被验证。

使用实验转换器安装的npm CLI,确认了Render的历史ID不一致,没有过渡记录,版差异的诊断。Python 和正式构建尚未验证。

在固定例05的衍生例中,从 Node 源 CLI 将 3 段的 Render 来历史结合起来,区分段数上限和未连接的结果。通过Python和分布的运行未被验证。

使用实验转换器安装的npm CLI,验证了试用历史的完整字节恢复、历史ID失踪、现有输出拒绝和破碎的Render历史。Python 和正式构建尚未验证。

<a id="ノート分割の保存"></a>
### 笔记分配保存

独立考试主持人确认了候选OSTFP的编辑草案改为SQLite,并确认了ZIP原始的完全恢复,通过拒绝竞争,保留不同的项目和Undo后重新连接。

与公开VST3 IID的独立测试工具分配的建议,在隔离TypeScript和Python SDK中存储到 5.4 和 6.0 候选人的OSTFP。兩個 SDK 重新加載的 Score 與 BIT 相一致,並保持非選項的 Notes 和候選人的插件狀態。独立主持人拒绝竞争和Undo之后的原始一致也确认了。

TypeScript 和 Python 的试用 API 适用于 Core 5.4.0 的单片的直接笔记。有限Performance Plan 将检查并保持 Visit、Section、Track 参考。Visit Part 的 PlayingRole 替代仅限于同一 Track 交叉区域的参考。pitchRange 测试音域和区域, improvisation 的 explicitScale 和 songScale 测试主音和间隔,而 EffectiveKeyScale 则解决并保持区域内的有效调节。harmonyScales 解决了按时参考,拒绝在区域内重复参考点。将分配的笔记附加到附加零件ID的发音顺序。OSTFP 1.4 允许没有伴侣或没有生产 0.7.0 的设备跟踪音频跟踪和巴士大师路由,并允许非循环的转换,可解决参考,并更新Score和Production的黑客参考。Channel 发送验证的混合器自动化和明确的本地连接的生产 `other` 资产或 `audioSource` 资产保留内容。通常的音频区域将与框架范围和配置相匹配保存。Comp 和没有选择的简单音频Take Group 会检查和保留穆特和候选人的所有权和区域。无转移的区域方式Comp检查选择状态和输出框架,基因,费德。如果有线形转移,则通过Validator检查出力和源区之间的一致性,并且与转移窗口不交叉的输出和从费德方向可以单意识别候选人的转移输出力,也将与框架盖因费德相匹配。线形转移的Comp将保存,如果所有输出的合并成功。由Validator检查,已排序的输出与前候选人没有共享资产声明。如果资产的束缚和再生选择是合理的,保存时也保持原始工作。探测雷达的历史是另一个项目。可保持性能计划的Score编辑,可以检查有限Visit的解决方案和区域交叉,并保持Visit的另一个音频Comp指定。直播选项的候选人和重量,检查选项历史的序列,并保持在历史上删除的Comp ID。Section 束縛與親Take 的解決、非循環性,並保持候選人的起源和評估。顯示的發行速度將轉移到所有分配先。顯示的確率0、1和所有發音的範圍內相對速度偏差也繼承。中间的可能性,固定驱动器和其他Companion依赖是不同的项目。 [API](../sdk/API_REFERENCE.md) · [共同的样本](../../../../sdk/fixtures/tool-note-split-cases.json) Core 5.4.0 的 Chord 会检查并保持单一的 ID、Tick 区域、标签、指定路径、半音间隔、基于声音。指 Chord 的 Scale 对象 ID 保持。Core 5.4.0 扩展指南检查并保持点的at 或 start 和 duration 区域,以及名称空间的参数。数据中的单独参考不被解释或转换,在单独的工具方面判断分配后应用。


阅读“readDraftScaleContext” / “read_draft_scale_context”的背景。Harmony 背景的阅读结果包括原始、PPQ、要求区和半开放间隔交叉的 Chord Scale。保持原始顺序和各个项目的所有字段。拒绝重复同类ID和不合法时刻,包括区域外。确认时的ID测试适用于整个Score。


在 Production Session 0.7.0 中,无论是有效、无效或Bipass状态,在原始VST3的utility或instrument中,可保留无可携带DSP、专用自动化的设备列,每个ID都有单一的所有权频道,并且经过路线检查时可存储。按顺序、启用、交换、插件描述和指定的onUnavailable 保持。与 Score 编辑相关的工具不会重新运行或重新生成列表。如果有 stateAssetId,则将明确绑定的本地pluginState 保持在原始字符中。如果状态参考未解决,则报告 production-plugin-state-unresolved。SDK 不会加载插件,发现是在主机侧的 IID 查询中进行的。


重新打开时保存的设备列按 channel.deviceIds 顺序获取。可以返回 enabled、bypass、plugin 描述器、onUnavailable 和状态资产的解决状态,并仅以原始资产获得已解决的本地资产。这是存储时间的值,自动化应用后的状态将单独评估。TypeScript 使用 project.inspectProductionDeviceChain(channelId),Python 使用 project.inspect_production_device_chain(channel_id)。

兩個 SDK 都展示了一個只閱讀的托管資料,為檢查的 OSTFP。它报告已宣布的版本和与原始ZIP身份的本地资产链接。基线落后预测证人将相同的ZIP上的两份报告进行比较。两套SDK套件还检查外部声明和无线资源是独立的。

兩個 SDK 都會檢查在獨立的 Core 5.4 Comp 發行速度編輯中進行擴展檢查。依赖编辑输出笔记需要审查。只提到链接和未改变的来源 Take Note 的扩展保留为 byte-for-byte。

OSTFP Note 分裂证据包含 Core 5.4.0 与 Manifest 1.4.0 和本地资产。兩個 SDK 都拒絕目前的延伸依賴於分裂源筆記,並以獨立的延伸和未改變的資產比特重新開啟包。合并生产 0.7.0 固定器确认,同行只会改变其分数消化,显现消化器匹配输出成员两者,而生产资产连接仍然解决相同的比特。

共享的核心速度证人确认一个未知的未经记录的延伸的比特保存,并在两个SDK中没有任何依赖范围的草案迁移、编辑和基线投影。

基线落后预测目击者发出固定基线项目、移民原住民草案、预定基线以及每个选择落后报告。兩個 SDK 都被檢查了這三個檔案。Playback 仍然是不可侵犯的。

该设计符合性检查器通过 SDK 预览 API 运行基线示例 09, 10 和 12 ,并检查了正确的封锁会员路径和源字节。示例 09 还检查了明确的可再生性档案迁移和准确的历史恢复。示例10和12还确认了明智的传记移民和准确的恢复。两套SDK套件都使用正确恢复的样本12档案,以验证新请求对移民历史候选人的拍摄。活跃一代结果证据的回报仍在此验证的路径之外。

<a id="core歌詞歌唱参照"></a>
## Core lyrics 歌曲 参见

TypeScript 与 Python 的 Core 引用检查覆盖 5.4.0、6.0.0-draft.1 和候选 6.0.0 中的本地歌词、Voice 和 VocalPerformance。即使输入没有 Special Tracks，仍会按声明顺序返回文档与 Voice ID，并返还原件。歌词转换和歌声合成是单独的操作。 [火焰参考](../sdk/API_REFERENCE.md)

候选人OSTFP的现有Audio Comp选项可用于TypeScript和Python存储。解除选项,现有输出的模块和Production黑客的更新已通过源SDK确认。包含附件的包装编辑和Render生成不符合。
