<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-014.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 1301–1331

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## 用五张图说明 OSTF Tools

以四种语言图解发现与协商、编辑提交、同步、VST3 传输和保存位置。

[OSTF Tools 如何工作](../../../OVERVIEW.zh.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## 将 OSTF Tools 的同步客户端应用到 SDK

TypeScript 和 Python 工具方面添加了基于最新修正的重新获取、旧回复破坏、切断时视图禁用。在两种语言中,运行相同的和谐编辑和Undo,并确保旧回复或其他订阅回复没有进入显示视图。事实VST3也确认了旧回复拒绝、重复通知、阅读权限更改的重新连接。正式发布保留。

[工具侧的同步程序](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## 将 OSTF Tools 的同步主机应用到 SDK

添加了 TypeScript 和 Python 的订阅、修改通知和扫描图。即使编辑了 harmony,同时保持笔记侧的选择,内部的 harmony 也被更新,Undo 也确认在两种语言中将作为新的修改。正式发布保留。在Windows上打开相同的VST3两次,并确认编辑和Undo的视图都将更新。在独立的DAW中保持确认。

[项目同期规格](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## 打开OSTF Tools的项目同步

添加了通知所有订阅的工具,无论屏幕显示范围如何,同一项目的变更的规格。每个工具都会自动更新允许的背景数据,旧的建议无法确定。SDK 订阅处理和连接到 VST3 尚未实施。

[项目同期规格](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## 向第三方DAW公开接受程序

将外部主机连接到实际VST3的共同考试,使DAW的存储、重新录制、Undo能够合并。参考主机连接到外部入口,检查了测试器。第三方DAW的合适性结果在该DAW的适配器进行同样的考试。

[第三方DAW的考试程序](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## 真实的VST3的共同建议和SQLite的Undo验证

从匿名的Windows VST3接受了3操作的共同IID的建议,并在单一Core和OSTFP比较。Python 参考主持人重新连接 SQLite 并确认拒绝旧修正,Undo 后原始一致和其他项目的维护。在第三方DAW中,仍然有同样的测试输入的实际编辑和连接到Undo并验证的项目。

[VST3考试的重复程序](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## 共用OSTF Tool 连接两个参考主机

同样的测试工具连接到JavaScript和Python的参考主机,并将单个分数与OSTFP编辑、重新阅读、Undo比较。接下来,我们将检查共同建议的实际插件转移和独立DAW存储和连接到Undo。

[2 主持人重建程序](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## OSTF Tools 编辑文件

兩個DAW定義了同一工具的筆記操作和音層添加的共同合同,以確定、保存和重新閱讀。接下来,将共通路径连接到参考主机,并使用相同的工具与输入进行两位主机的结果比较。

[编辑档案](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## 冷冻和解除保存规格

定义了 Production Session 的冷冻状态、列车参考、保持原行的交换、解除和失败时处理。结构测试以 JSON 图表的碎片进行。SDK实施和实音之旅考试是下一个项目。

[弗里斯特](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## 制作四语言 JSON 结构图并核对格式清单

生成英语、日语、西班牙语和简体中文的完整字段图。索引收录规范的 19 个格式系列及 7 个固定 JSON 入口。在原有 57 个架构之外增加了 13 个开发草案及 OSTF Tools 运行时消息图。

已确认四种语言的行号和引用目标一致。本次文档改动未运行 SDK 测试。今后更新架构时，同时更新变更说明的翻译和字段全图。

[打开 JSON 字段全图](../../../OVERVIEW.zh.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## 将全部 JSON 参数生成为静态规范图

静态图包含完整层级、架构说明和引用编号。索引提供各格式与跨文件引用图。

[JSON 参数静态图](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## 从架构生成相互链接的 JSON 树

生成器为当前版本创建可浏览的参数树。可选离线包加入 5.4 基线固定的全部架构。

[JSON 参数树](../../../OVERVIEW.zh.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## 图解 MIDI、乐谱转换与插件状态

六张图说明 MIDI 2.0、表情、DAWproject、MusicXML、乐谱标记与插件状态。提案保留原标记并记录生成播放值的决策。

[转换与播放设计](../../../guides/zh/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## 图解歌唱数据与编辑器交换

三张图说明声部时序、演唱表情和传给 Synthesizer V 或 VOCALOID 的设计。原生项目转换及来回验证尚未完成。

[DAW](../../../guides/zh/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## 图解作品与项目的 JSON

图中用真实样例区分作品 tick、相对片段的音符位置、原音采样帧和 ZIP 素材绑定，也标出了运行时走带、反复演奏、录制选段及自动化。

[DAW](../../../OVERVIEW.zh.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## 追踪轨道数据与混音器的连接

四种语言的图说明轨道、MIDI、歌唱、音源、录音输入、混音控制与总线的关联。示例包含同一通道的直接输出和发送。

[DAW](../../../OVERVIEW.zh.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## 将两个通道发送到同一总线

旋律和录音都发送到同一并行总线。整个混音器的发送 ID 须唯一，停用的发送也遵守此规则。报告用 duplicate-send-id 标出后出现的重复项。

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## 说明人声轨道与原生服务器请求

总览将旋律、和声人声、显示歌词和发音对应到字段。C++ 打开 OSTFP，Rust 打开 Core，两种示例都向浏览器返回曲名和轨道名。

[DAW 轨道](../../../OVERVIEW.zh.md#daw-tracks) · [服务器请求路径](../../../OVERVIEW.zh.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## DAW 轨道与主通道的保存位置

总览图将五类 DAW 轨道对应到 Lite、Core 和 Production Session。含制作文档的示例将旋律与录音送至同一个主通道，仅含 Core 的示例没有制作文档。Windows 上无图形界面的 C++ 和 Rust 示例读出了相同的曲名和轨道名。Web 接口由应用提供。

两张图均已用四种语言渲染，文字均位于面板内。读取 Core 原始速度的实现通过了 Windows、Linux 和 macOS 上的全部五项 CI 作业。

[DAW](../../../OVERVIEW.zh.md#daw-tracks) · [SDK](../../../OVERVIEW.zh.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## 按保存的速度计算音频边界

在 Windows 上，C++ 和 Rust 示例分别通过 65 项检查，包括与原始十进制数独立算出的分数对比及拒绝无效输入。两个 C++ 示例共用文件读取代码后，录音素材识别示例的 54 项检查也全部通过。

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## 在音频选区边界保留帧的小数部分

Rust 读取原始十进制速度，在 44100 Hz 下测得首个源 tick 为 441/10 帧、两拍为 63504/1 帧。Windows 库测试通过 22 项，跳过 10 项需要外部样例的测试。示例程序的结果符合 112 个 C++ 参考向量和 72 个独立计算的分数时长。

Lite 扩展名修订的五个 CI 作业已在 Windows、Linux 和 macOS 上全部通过。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

C++ 概览以 double 保存 BPM，帧数分数精确对应此存储值。在 480 PPQ 和 44100 Hz 下，120.1 BPM 的一个 tick 在 C++ 概览中为 64651283713228800/1408547695956241，Rust 从源文件读取则为 55125/1201。120 BPM 时两者都是 735/16。

<a id="liteの曲を-ostfl-で保存する"></a>
## 将 Lite 歌曲保存为 .ostfl

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

两个 SDK 展开了五个重命名样例和一个 5.4 原版样例，得到相同的歌曲内容。六个样例用 Python CLI 往返转换后内容一致。五个重命名文件的 SHA-256 均保持原值。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## 在 Rust 预览版中计算选区时长

Rust 预览版测得跨越 62.5 和 125 BPM 的两拍共 1.44 秒。Windows 库测试通过 20 项，跳过 10 项需要外部测试样本的用例。

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## 试用两个 3/4 拍小节

两种安装后的 SDK 均展开了图示的两个 3/4 拍小节，并还原了相同的音乐数据。Python CLI 报告与实际输入输出字节一致。每种 SDK 还验证了九个用例，涉及重复键、数值舍入、修改 ID、超出段落的音符时值，以及歌曲语言与歌词语言的区别。

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## 切换歌曲后仍可识别转换来源

验证了五种公开 JavaScript 转换操作和一次项目导出拒绝。通过继承的 getter 提供 URI，并在调用后切换文件。每份报告仍记录初始选择和项目中的 Score 路径。

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## 根据打开的文件选择导出操作

两个 SDK 现在分别声明独立 Score 和仅含 Score 项目的有限转换能力。两种语言各通过两项能力声明与选择测试。先前超时的 CLI 测试使用相同的安装包重新运行后通过。另一项 JavaScript 检查发现，导出期间切换文件会把新 URI 与原 Score 指纹关联起来。下一步将保存调用时的输入和输出 URI。

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## 从仅含 Score 的项目导出四个和弦

JavaScript 和 Python 从 music/rehearsal.ostf 中导出四个和弦，逐项记录允许省略的字段。测试覆盖语言列表未经授权、项目 ID 不符和存在附属文档三种拒绝情形。输出指纹按各 SDK 实际生成的字节计算。TypeScript 严格类型检查下可以访问完成报告中的省略项。

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Lite 导出被拒绝时保留原曲

只允许省略副标题时，原先两种 SDK 仅返回语言列表的位置，没有拒绝报告。开发版现在记录完整输入的身份、请求的策略和剩余的拒绝原因。JavaScript 和 Python 各通过三项针对性回归测试。四种语言的指南复用相同和弦进行图。下一步将该投影扩展到仅含乐曲的可省略封装，同时验证原始项目身份和乐曲成员路径。

在 Windows 上，安装后的 npm 包和 wheel 返回了相同的拒绝报告。示例 Score 和报告均通过各自的模式验证。在仅含 Score 的项目中，两种严格转换均识别了归档文件，并在子目录中的 Score 内定位到副标题和语言列表。

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## 候选版测试统一使用已安装的验证器

在 d15fae7c，混合位深示例与双向审计交换通过全部五项 CI。9b6edad0 新增的隔离测试调用了源码树中的验证器，但 Linux 环境未编译源码。修正后，图和审计检查均使用待验证 npm 安装包中的验证器。

修正测试后，Windows 本地安装包验证已通过。根据维护者的选择，本次仅在 develop 分支开发，正式发布暂缓。

下一个 Lite 里程碑已复现一个问题：输入同时含副标题和语言列表，但调用方只允许省略副标题。SDK 返回了语言列表的位置，却没有提供能标识输入的拒绝报告。下一项检查将核对输入身份、请求策略、拒绝原因以及没有生成 Lite 输出。

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## 保留微弱差异并固定 SDK 候选版范围

在 d15fae7c 中，先计算 33 个最大差值，再计算 34 个单步差值，得到的均方根为 1.4036199695327995。在容差 1.4036199695328 下，调换样本对的顺序竟会改变判定。修正后两种 SDK 以两种顺序均得到 1.4036199695328022，与整数和 Decimal 独立计算一致。安装包验证现包含完整观测回归测试。

从干净提交验证 SDK 0.11.0 候选版。在三个 CI 环境核对安装包身份、能力声明、两个 PCM 示例和双向审计交换，检查源码 ZIP 及校验和。固定候选版内容后继续开发计划内的下一项通用操作。

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## 跨 SDK 交换声道数不匹配的审计记录

Windows 上安装的 JavaScript 和 Python SDK 分别为含 24 位立体声录音和 16 位单声道参考的测试项目生成了审计记录。两个验证器均核对了对方保存的记录、项目和两份录音的标识，并拒绝六种无效输入。未计算峰值差或均方根。四种语言的指南通过两个帧的样本解释了停止比较的原因。

dedc7a76 的分发 CI 发现三个生成的 API 页面仍指向旧测试，未指向新的可运行示例。已重新生成这些页面及各语言版本。下一步验证干净提交的分发任务，并按既定录音比较范围固定候选版。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/zh/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
