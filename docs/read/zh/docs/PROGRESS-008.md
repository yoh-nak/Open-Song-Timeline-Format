<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-008.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-008.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-008.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-008.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 701–800

<a id="2026-11-29--rust-sdkのexpressiongenerationreproducibility素材参照"></a>
## 2026-11-29 — Rust SDK 的Expression、Generation、Reproducibility Asset 查看

6.0 候选人符合Expression 1.1.0 和固定 5.4 的Expression 1.0.0、Generation 1.1.0 和 Reproducibility 1.0.0 的资产声明。Reproducibility 检查缺失ID、重复边缘、循环。6.0 候选人Generation Reproducibility 遵循现有证据文件政策。参考基于固定 5.4 响应方案 `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` 角色和束缚规则。Windows Rust 1.85.1 共有 9 个单一的虚拟测试(7 个案例)。5.4 Expression 的实际包装测试,依赖资产本身的单一解决,整个文件的意义验证仍然存在。


<a id="2026-11-29--rust-sdkの参照元文書の素材宣言検証"></a>
## 2026-11-29 — Rust SDK 的参考原文档的资产 声明验证

Score、Production Session、Portable DSP 附加了本文中的资源声明和Manifest 的资产信息相关的输入。在 Windows Rust 1.85.1 中,他从两个候选人的附件中获得了资产,并在共享Score考试中拒绝了SHA-256不一致、声明缺乏和重复ID。共9次,共6次考试通过。接下来是表达、世代、重生能力的宣言和依赖验证。

<a id="2026-11-29--rust-sdkの埋め込み素材バインディング"></a>
## 2026-11-29 — Rust SDK 的内置资产连接

在 Manifest 中添加了从文件通道、类型、资源ID中提取嵌入资产的输入。对象文件、资产声明和重复可以检查,并在所有会员的生意合并后可以参见资产。在 Windows Rust 1.85.1 中,我从候选OSTFP的Production Session和Portable DSP中获取了资产,并确认了种类差异和不存在的ID的处理。共9次,共5次考试。接下来是参见旧文件的声明。

<a id="2026-11-29--rust-sdkのmanifest-jsonデコーダー"></a>
## 2026-11-29 — Rust SDK 的 Manifest JSON 存储器

添加了Rust内置的JSON编码器来阅读本地会员声明。UTF-8、JSON 文法、深度上限、斯凯普解决后重复密钥进行测试,并将声明上的长度作为安全的非负数。Windows Rust 1.85.1 已通过了 9 个单一和候选OSTFP 的所有声明会员。候选人使用内置的JSON和SHA-256。接下来,请参见Binding和Actset。

<a id="2026-11-29--rust-sdkの内蔵sha-256"></a>
## 2026-11-29 — Rust SDK 内置 SHA-256

根据 FIPS 180-4 添加了 SHA-256 字符串,并在候选人OSTFP 的 Manifest 照明测试中取代了外部黑客处理。在Windows的Rust 1.85.1中,空入、短入、多区块的插入已知值相匹配,单一7次和候选人Manifest考试通过。接下来,拒绝重复密钥的Manifest JSON记录器和资产参考解决。

<a id="2026-11-29--rust-sdkのmanifest素材識別検証"></a>
## 2026-11-29 — Rust SDK 的 Manifest Asset 身份验证

由主持人分析的Manifest宣言,添加了相应版本,当地成员的过度和重复,长度,SHA-256验证,并返回Score的原始字段的API。在Windows的Rust 1.85.1中使用候选OSTFP的真实Manifest,确认了所有会员在试用Node适配器中不一致,资产黑客不一致,长度缺陷,资产声明缺陷拒绝。严格的JSON装饰器和SHA-256实施的合并,参考解决方案仍然存在。

<a id="2026-11-29--rust-sdkの単一ディスクzip64"></a>
## 2026-11-29 — Rust SDK 的单磁盘 ZIP64

ZIP64的终端、火箭、中央和本地的64位额外字段、签名和无签名显示器的API添加。Windows Rust 1.85.1 共有 6 个单一和 4 个共享幻想。ZIP64资产获得,火箭不一致,压缩大小顶部32位不一致的拒绝确认。接下来是Manifest和资产SHA-256的合并。

<a id="2026-11-29--rust-sdkのdeflateコールバックと固定54原本"></a>
## 2026-11-29 — Rust SDK 的 Deflate 通话和固定 5.4 原始

ZIP32的压缩会员加入了主机API,将其部署到确认的顶端输出滑板上。在Windows的Rust 1.85.1和测试的Node zlib,我读了6个固定 5.4压缩OSTFP原件和签名显示器的候选资产,并确认了原件保持和会员CRC。拒绝了Decoder的失败和CRC的不一致性。单独6件,共享3件幻想通过。Rust 同包的 Deflate 实施、ZIP64、Manifest 文本验证仍在留下。

<a id="2026-11-29--rust-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — Rust SDK 的 ZIP32 数据显示器

非压缩会员的签名、未签名的纪录片应以以下物理本地标题或中央目录的长度确定。在Windows的Rust 1.85.1中,共有6个单一和2个共享幻想测试。确认与签名相同的CRC值无签名格式、CRC尺寸相匹配、尺寸不一致的拒绝。接下来是Deflate成员的上限。

<a id="2026-11-29--rust-sdkの非圧縮zip32検査"></a>
## 2026-11-29 — Rust SDK 不压缩 ZIP32 测试

保留原创,将中央目录与物理顺序相匹配,以便在CRC确认后可以参见部署上限内的会员。在 Windows 的 Rust 1.85.1 中,有 5 次常规测试和 1 次候选OSTFP 的实文件测试。在实际文件测试中,拒绝了CRC不一致、终端切断、件数和尺寸上限。下面是Deflate数据显示器兼容和Manifest的声明验证。

<a id="2026-11-29--rust-sdkのostfp先頭ヘッダー検査"></a>
## 2026-11-29 — Rust SDK 的 OSTFP 首头标题测试

Rust 的原始保留,添加了一个API,以识别Manifest的本地标题,其次是前面的非压缩mimetype。正式的Rust 1.85.1编辑器和标准图书馆被黑客化,并将其分布在工作文件夹中,并在Windows MSVC上进行了Rust的4个测试。确认了原始工作、切断、不响应旗和上限诊断。接下来是ZIP中央目录和成员CRC的检查。

<a id="2026-11-29--juce接続試験のcmake再現"></a>
## 2026-11-29 — JUCE连接考试的CMake重新启动

添加了任何JUCE目标到外部CMake主机。在 Windows 的 MSVC 2022 和 Ninja 将 JUCE 9.0.5 和 SDK 连接到相同的建筑,并确认 5.4 分布案例、6.0 候选人、Studio 旧版本、版本不一致时的卡索尔恢复。Studio 集成到下载屏幕的整合仍未被验证。

<a id="2026-11-29--juce-fileinputstreamとc-sdkの接続試験"></a>
## 2026-11-29 — JUCE FileInputStream 和 C++ SDK 的连接测试

将 JUCE 输入连接到 SDK 的绝对外套下载,并添加了参考例子,以便在正常结束和错误时返回原始卡索尔位置。与 Studio 相同的 JUCE 9.0.5 和 MSVC 2022 的 C++20 一起,测试了 5.4 分布案例、6.0 候选人、Studio 旧版示范和版本不一致的 4 件。JUCE因拒绝MinGW而在MSVC实施。工作室的UI 将继续整合。

<a id="2026-11-29--studioの入力ストリームとsdkの接続"></a>
## 2026-11-29 — Studio 输入流和 SDK 连接

工作室 `MainComponent::loadSong` 和 `songReader_` 确认,并添加了与定义的最高限度的下载API到SDK。Windows 外部 CMake 主机确认 5.4 候选人、Studio 旧版本的下载、短下载拒绝、超越上限的呼叫回报。Studio 方面的工作布兰奇有针对UI 文件的未承诺编辑,本体的更改在该项目中没有进行。接下来将参考专用显示连接到工作侧的工作。

<a id="2026-11-29--c-sdkのホスト向け参照専用読込入口"></a>
## 2026-11-29 — C++ SDK 主持人参考专用下载输入

ZIP、Unicode、JSON的组合、清晰的下载限制、版本分布 `inspectOstfpReadOnly` 我收集了。将独立例子和外部CMake主机转换为同一API,在Windows 5.4、6.0候选人的概述,Studio旧版本的现有读者分配,并确认拒绝Score版不一致。接下来,在 Studio 应用程序中呼叫这个输入,并检查现有 UI 的显示和版本的分布。

<a id="2026-11-29--外部cmakeホストからのc-sdkリンク"></a>
## 2026-11-29 — 从外部CMake主机的C++ SDK链接

SDK 的 `add_subdirectory` 进去,主人。 `ostf::package` 添加了一个独立的考试项目,仅链接。在 Windows C++17 中,我们可以查看 5.4 分布例和 6.0 候选人的曲名,并将 Studio 旧版本的演示列为现有读者路径。工作室的UI 将继续整合。

<a id="2026-11-29--c-sdkのcmakeビルド入口"></a>
## 2026-11-29 — C++ SDK 的CMake 建筑输入

`ostf::zip` 随机的Windows。 `ostf::package` 作为CMake的目标添加。在现有CMake、Ninja、LLVM-MinGW、zlib 和jsoncons 中组成和构建最小主机,并确认了 5.4、6.0 候选人、Studio 旧版本的示威分配。接下来,从Studio 的CMake 中插入并在实用应用程序中验证下载。

<a id="2026-11-29--cのostfp参照専用ホスト例"></a>
## 2026-11-29 — C++ 的OSTFP 参考专用主机例

SDK 的公开API 仅限于读取原文,并添加了例子,以 JSON 返回参考专用概述或现有主机下载指示。在Windows C++17中,确认了 5.4 正式分发案例、6.0 候选人、Studio 旧版示范的输出和版本不一致的拒绝。接下来将这个界限连接到Studio本体的文件选择和显示,并通过实际应用程序验证。

<a id="2026-11-29--cとtypescriptのサンプルフレーム分数の照合"></a>
## 2026-11-29 — C++ 和 TypeScript 的样品框分数相匹配

TypeScript SDK 的多重长度操作产生了四种PPQ、四种样品率和七种区域预期值。在 Windows C++17 中,已有112个数字相匹配。小型BPM 包括多个区域之间的分数加算、速度界限、空区间。超過 C++ 的 64 位演奏範圍的入口和 Studio 實際播放,不受此一致確認的範圍。

<a id="2026-11-29--c-sdkのサンプルフレーム分数"></a>
## 2026-11-29 — C++ SDK 的示例框分数

重新利用了 tempo 区域之间的共用处理,并添加了样品框交换 API,以将 BMM 的双准确值视为分数。在 Windows C++17 中,确认了完整的框架、44.1 kHz 的 1 tick 端数、小型 BPM 和 64 位演算上限的诊断,并通过了现有OSTFP 回归测试。TypeScript 的多倍长范围和 Studio 播放的集成仍然存在。

<a id="2026-11-29--c-sdkのテンポ区間による経過秒"></a>
## 2026-11-29 — C++ SDK 的速度 按区域分秒

每個 BPM 變點都會積累 Score tick 範圍,並添加一個返回顯示秒的 API。如果在 Windows C++ 17 中,多个区域、变量界限、空区或起始位置没有有效的速度,则已确认更改位置重复。5.4 分布案例、6.0候选人、Studio旧版示威的回归考试也经过。样品位置的严格计算和Studio本体的整合仍然存在。

<a id="2026-11-29--c-sdkのセクションと調の参照専用概要"></a>
## 2026-11-29 — C++ SDK 部分和序列的参考专用概述

部分范围和`song.key` 初步和 `timeline.keyChanges` 更改已添加到 C++ 概述中。在 Windows C++17 中,确认了部分长度、婴儿写作、保留独特模式名称、不调变、tick 0 调变的拒绝。5.4 分布案例、6.0候选人、Studio旧版示威的回归考试也经过。接下来是时间转换,以计算 tempo 区域,并确认实际的 Studio 显示。

<a id="2026-11-29--c-sdkのテンポと拍子の参照専用概要"></a>
## 2026-11-29 — C++ SDK 的速度和时间签名的参考简介

参考专用评分概述添加了节奏变化、时间签名变化、任何额外的拍数组、曲长度和字符串起点的声明值。Windows C++17 确认了一些小型BPM和多个变更,7/8的加算组,条点起点,拍集组总不一致的拒绝。5.4 分布案例、6.0候选人、Studio旧版示威的回归考试也经过。接下来是显示部分和关键签名、时间转换和在Studio 集体中进行集成验证。

<a id="2026-11-29--c-sdkの音符表示とsound-slot参照"></a>
## 2026-11-29 — 顯示 C++ SDK 的筆記和 Sound Slot 參閱

参见专门的评分概述中添加了笔记的相对、绝对点数、长度、Pitch 或Sound Slot、随机速度和有效状态。Windows C++17 确认负相对标签成为有效的绝对位置,保持速度忽略,未宣布的Sound Slot拒绝。5.4 分布案例、6.0候选人、Studio旧版的回归考试也经过。接下来是时间线显示,包括 tempo 和 time signature 以及在 Studio 中验证。

<a id="2026-11-29--c-sdkのクリップ表示用概要"></a>
## 2026-11-29 — C++ SDK 的剪辑显示概述

在 Score 概述中,添加了 clip ID、任何名称、启动标签、长度、启用和笔记的数量。在 Windows C++17 中,共存了 5.4 正式分发的 Music Expression 例子的 2 个剪辑,并确认了零长度拒绝。6.0候选人和Studio旧版示威的现有考试也通过了。下面是参考专用视图中的使用和笔记本文/参考的验证。

<a id="2026-11-29--c-sdkの参照専用score概要"></a>
## 2026-11-29 — C++ SDK 的参考专用Score概述

5.4 和 6.0 候选人得分,并添加了获得曲名、PPQ、轨道 ID、名称和剪辑数量的 API。在 Windows C++17 中,我们检查了6个固定 5.4 分布案例和6.0 候选人,并确认了空的轨道的正规样本。概述的对象字段将被检查,但 clip 本文和整个乐曲的含义仍然存在验证。接下来,我们将检查工作室的参考专用视图中的使用。

<a id="2026-11-29--c-sdkの単体score版識別と参照専用読込の拒否試験"></a>
## 2026-11-29 — C++ SDK 的单个Score 版本识别和参考专用下载拒绝测试

在单一OSTF和嵌入式Score中添加了共同的版本识别API。候选人Manifest和Score的SHA-256相匹配,只有本文创造了一个OSTFP宣布5.4。在 Windows C++17 中,我们单独识别了两项声明,并确认参考专门的API拒绝不一致。5.4 分布案例和6.0候选人,Studio 演示的现有考试也通过了。接下来,我们将继续对参考专用显示所需的Score结构进行验证。

<a id="2026-11-29--studio向け参照専用scoreの受け渡し"></a>
## 2026-11-29 — 向 Studio 提交专用Score

C++ SDK 将 5.4 和 6.0 候选人的版本组合定义,并添加了参考专门的 API 来检查所有声明成员的 Score 标题,以返回 Score 原始字符。在 Windows C++17 上,有 5.4 分布的OSTFP 6 和 6.0 候选人、旧 Studio 演示版识别、混合版分类。接下来是Studio本体的参考专用显示,并对其前提的Score整体的含义验证。

<a id="2026-11-29--studio読込経路に向けたc版識別"></a>
## 2026-11-29 — C++ 版本识别到 Studio 录制路径

工作室 `src/ui/OstfpPreview.cpp` 确认了Manifest版本限制,并添加了C++ SDK的版声明阅读控制线的API。在 Windows C++17 中,工作室演示文件中有两个OSTFP 1.1.0/Core 5.1.0、OSTFP 1.2.0/Core 5.2.0 和候选人OSTFP 2.0.0/Score 6.0.0。现有SDK考试也通过了。下面是Studio本体侧的阅读先分区和参考专用显示的整合。

<a id="2026-11-29--c-unicode-150公式正規化ケース"></a>
## 2026-11-29 — C++ Unicode 15.0 正式定制案例

已确定 Unicode Consortium 的 15.0.0 NormalizationTest.txt 的 SHA-256。从19.074行5列中获取的95,370输入通过Windows C++17的OSTFP通道,通过与官方NFC列一致的接收和拒绝,并在接收时确认固定文件夹密钥。传统差异302,718件也重新执行。接下来,我们将检查Studio的实际OSTFP录制路径中的整合。

<a id="2026-11-29--c-unicode-15パス照合の差分試験"></a>
## 2026-11-29 — C++ Unicode 15 通道差异测试

固定Unicode 15的全集代码点,正规分解形状,多个连接字母以及由Python 3.13.9的NFC和固定案例文件夹产生的预期值。在 Windows C++17 中,有 302,718 个密钥与非 NFC 拒绝结果相匹配。Unicode Consortium 的官方多字符兼容测试和Studio 集成尚未进行。接下来是托管中的加载API的集成和合适范围的确认。

<a id="2026-11-29--c-sdkのunicode-15パス照合実装"></a>
## 2026-11-29 — C++ SDK 的 Unicode 15 通道合并实施

重新利用现有SDK的固定字体范围和所有案例文件夹,并产生相同字体范围的正常分解和合成数据,并添加了C++的任何适配器。在 Windows C++17 中,确认了日语名称、所有案例文件夹冲突、Hangul合成、引用字母和Kawi的连接顺序。5.4 分布案例和候选人OSTFP也重新测试。Unicode 将与所有合适的数据相匹配,并保持 Studio 集成。

<a id="2026-11-29--c-sdkのutf-8パスとunicode照合境界"></a>
## 2026-11-29 — C++ SDK 的 UTF-8 通道和 Unicode 接口界限

在 C++ 的OSTFP 阅读中,我们检查了 UTF-8 旗帜、符号化和相对通道,并添加了一个 API,将 Unicode 15 的 NFC 字体范围和案例文件夹交给主持人。地元和中央的名称与以前的工作相比。Windows C++17的试用通话和TypeScript的现有实施,确认了日本资产名称的保留和所有案例文件夹的冲突拒绝。C++ 的多元化Unicode 15实施和实体主机的集成验证仍在继续。

<a id="2026-11-29--c-sdkのreproducibility依存グラフ"></a>
## 2026-11-29 — C++ SDK 的 Reproducibility 依赖图

Reproducibility asset 获取时,在文档中的依赖图进行非回归检查。在Windows C++17和TypeScript中,确认了相同的四个案例,接受了依赖链,拒绝了参考缺点、相同依赖的重复和循环。5.4 正式分配例和候选人OSTFP的现有考试也通过了。下面是ZIP的非ASCII通道规则和意义验证的响应范围。

<a id="2026-11-29--zip64ディスクリプターのsdk間照合"></a>
## 2026-11-29 — ZIP64 顯示器的 SDK 連接

ZIP64 磁盘和 32 位压缩尺寸的顶部只有 ZIP64 磁盘,并且没有签名,产生了不同的错误。Windows C++17 和 TypeScript 的 ZIP 加密验证了相同的 3 件,并将正常的资产获取与虚假的拒绝一致。ZIP64 以外的附加字段不适用于现有 SDK 的两个字段。接下来,我们将符合路线规则和Reproducibility依赖图。

<a id="2026-11-29--c-sdkのzip64終端とメンバーサイズ"></a>
## 2026-11-29 — C++ SDK 的 ZIP64 终端和会员大小

添加了一个单磁盘ZIP64下载API。将终端、路由器、中央指南和本地头部的64位信息合并。在 Windows C++17 中,解决了 ZIP64 的资产参考,并确认错误的位置被拒绝。ZIP64 显示器的专门测试,未知的附加字段,非 ASCII 通道仍然存在。

<a id="2026-11-29--c-sdkのzip32中央ディレクトリ順とdeflateディスクリプター"></a>
## 2026-11-29 — C++ SDK 的 ZIP32 中央目录顺序和Deflate 显示器

中央目录以本地标题的外套顺序进行处理,以确保它与物理记录相匹配,而不依赖于中央目录的描述顺序。在 Windows C++17 中,我们将所有目录元件转顺,并从OSTFP中获得了正确的资产比特,其中最终的Deflate 资产具有签名的显示器。传统的非压缩磁盘、5.4 原件和候选OSTFP 也重新测试。下面是处理ZIP64的终端信息和会员大小。

<a id="2026-11-29--c-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — C++ SDK 的 ZIP32 数据显示器

ZIP32 数据显示器是由非先驱成员签署的,并且没有,以长度确定到下一个本地标题或中央目录,并添加了与 CRC 相匹配的处理和两大小。在 Windows C++17 中,没有压缩签名和压缩大小不一致的拒绝被验证,并测试了传统候选人和固定分配案例。如果与 Deflate 和 磁盘相结合的个别图形,ZIP64,指南顺序与物理顺序不同,则下列验证范围。

<a id="2026-11-29--c-sdkでdeflate付きostfp原本を読込"></a>
## 2026-11-29 — 使用 C++ SDK 加载 OSTFP 原始

添加了任何zlib适配器和API,将ZIP32的会员扩展交给主机。在 Windows C++17 和 Studio 的 Zlib 1.3.2 中,我们没有重新存储 6 个固定 5.4 分布例,并将所有声明成员和 15 个资产链接结合起来,并确认原始字符的保留。空流、切断、后续数据和部署长度不一致也被验证。ZIP64,数据显示器,依赖图表如下范围。

<a id="2026-11-29--c-sdkで54正式配布例の素材照合"></a>
## 2026-11-29 — C++ SDK 5.4 正式分配例的资产合并

固定分配ZIP和6个部署OSTFP的SHA-256被锁定。通过 TypeScript SDK 将每个 OSTFP 部署到非压缩 ZIP 32 重新存储,并确保所有会员的比特完全一致。在 Windows C++17 中,有6个Manifest宣言和所有本地成员以及15个资产链接。在分发时的OSTFP原件都包括压缩成员。原始C++下载所需的Deflate兼资源依赖图表的验证。

<a id="2026-11-29--c-sdkの付属文書リソース種別の照合"></a>
## 2026-11-29 — C++ SDK 附件文件资源类型

通过C++参考解决方案测试了固定 5.4 和候选人版本的组合,并对候选人Musical Expression 和固定 5.4 的Generative Music 和 Reproducibility 进行了回应。Windows C++17 确认了 3 个附件文档虚拟,Score 的 URI 缺陷和虚假类别拒绝,现有候选人生产会议和可携带 DSP 的解决方案。接下来,检查实际的固定 5.4 分布例和依赖图。

<a id="2026-11-29--c-sdkのscore素材バインディング試験"></a>
## 2026-11-29 — C++ SDK 的 Score Asset 连接测试

TypeScript 的现有 ZIP32 编写器中,仅限于 Score 资源声明的 4 个测试OSTFP。Windows C++17 确认可以从正确的声明中获取资产,Score 本身的黑客是正确的资产 SHA-256 不一致,声明缺乏,拒绝重复 ID。此外,已通过了现有生产会议和可移动DSP考试。接下来,将其他附件的资源类型和必需字段与标准相匹配。

<a id="2026-11-29--c-sdkの文書内リソース宣言の照合"></a>
## 2026-11-29 — C++ SDK 文档中的资源声明

对于 Score、Production Session 和 Portable DSP 而言,我阅读了 Manifest 的参考文档,并添加了与宣布的资源 ID 和资产 meta 数据相匹配的 API。在Windows LLVM-MinGW的C++17中,解决了来自候选OSTFP的生产会议和可携带DSP的参考,并确认与资产 ID直接获得的比特相匹配。Score 路径的实际文件测试,文档声明不一致的测试,其他附件文件和完整的含义验证的目标如下:

<a id="2026-11-29--c-sdkのmanifest素材バインディング"></a>
## 2026-11-29 — C++ SDK 的 Manifest Asset 连接

C++ 的候选人OSTFP 阅读中添加了从文档通道、资源类型、资源ID 获取嵌入资产的 API。在 Manifest 上确认文件和资产声明,拒绝从同一参考来源重复链接。在Windows LLVM-MinGW的C++17中,确认候选OSTFP的所有连接将返回相同的比特,直接获得资产 ID,拒绝未宣布的资产重复连接。接下来,将文档的资源声明和链接合并。

<a id="2026-11-29--c-sdkの埋め込み素材id解決"></a>
## 2026-11-29 — C++ SDK 集成资产 ID 解决

在任何jsoncons 适配器中,您可以阅读Manifest 的内置资产 ID,并添加 API 从 ID 获取资产后,所有本地成员的资产。Windows LLVM-MinGW的C++17警告错误处理的候选人OSTFP验证,并确认所有宣布的资产的SHA-256,不存在的ID,重复的ID拒绝。接下来,我们将与文档的起点相关的资产链接。外部资产和Studio产品的集成未被验证。

<a id="2026-11-29--c-sdkの候補manifest-jsonデコーダー"></a>
## 2026-11-29 — C++ SDK 候选人Manifest JSON 编码器

添加了使用现有jsoncons 1.5.0(Boost Software License 1.0)的任何编码器到 Studio 侧。C++ 只读了候选人OSTFP 的 Manifest 文本,并在 Windows 中运行了包括Score、Asset 和历史的实体会员。包括斯凯普的重复密钥,插入器重复,评论,后续JSON,无效UTF-8,深度超越拒绝确认。所有方案的含义验证和参考解决,与Studio产品的集成未完成。

<a id="2026-11-29--c-sdkのmanifestメンバー宣言の一括照合"></a>
## 2026-11-29 — C++ SDK 的 Manifest 會員宣言

添加了一个API,将原始Manifest交给主机的JSON编码器。返回的声明,固定 5.4 或候选人版本组合,会员的过度,长度,SHA-256 确认,并返回得分比。在 Windows 中,使用候选人Manifest获得的声明,检查正常系统、错误版本、黑客不一致性、资产长度缺陷、未宣布资产、重复通道和下载上限。在 C++ 中,JSON 存储器的集成和参考解决方案仍然存在。

<a id="2026-11-29--c-sdkのostfpメンバー識別照合"></a>
## 2026-11-29 — C++ SDK 的OSTFP 会员识别

从测试的非压缩ZIP32获得了指定的通道的完整比特,以达到最高限度,使其能够匹配长度和SHA-256。建造了Windows版本,并确认了候选OSTFP的Score和资产的Manifest声明的一致性,缺陷的路径,长度和黑暗不一致,超越上限。在测试中,我们在Python中获得了Manifest宣言,而C++的Manifest分析和参考解决方案尚未实施。

<a id="2026-11-29--c-sdkの非圧縮zip32メンバー検査"></a>
## 2026-11-29 — C++ SDK 不压缩 ZIP32 会员测试

添加了C++ API,符合中央目录和本地标题、CRC、会员范围、数量和部署大小上限。在Windows的LLVM-MinGW阅读了候选人OSTFP,并确认原始保持,修改CRC和当地声明的不一致,切断,超越上限的拒绝。支持 ASCII 通道的连续非压缩 ZIP32。Manifest本文,资产的SHA-256,参考解决方案如下范围。

<a id="2026-11-29--c-sdkのostfp先頭検査"></a>
## 2026-11-29 — C++ SDK 的 OSTFP 初步测试

固定 5.4 和候选人OSTFP 共享的mimetype 和 Manifest 的先驱本地标题识别的 C++ API 添加。使用类似于 TypeScript 和 Python 的初级测试和诊断。在工作室的LLVM-MinGW,候选人检查了ZIP,超越比特上限,mimetype名称差异,描述器旗帜,切割。中央指南和Manifest本文·资产的实际工作是后续实施的对象。

<a id="2026-11-29--c-sdkのwindows原本識別"></a>
## 2026-11-29 — C++ SDK 的 Windows 原始识别

使用 Windows CNG 的 C++ 原始识别 API 已实施。返回字母长和小字母SHA-256。在工作室的LLVM-MinGW中,我们进行了警告错误处理的建筑,并结合了空入口、前泡更改后二元、16 MiB以上的分割输入。二元和分配输入的预期值在Node中计算。其他OS的识别和格式阅读尚未实施。

<a id="2026-11-29--c-sdkの上限付き原本保持"></a>
## 2026-11-29 — C++ SDK 保持原始限度

C++ 添加了原件的独立副本和上限范围副本。TypeScript 和 Python 相同的安全整数范围、超大小、超范围的诊断顺序。在工作室的LLVM-MinGW中,C++17以警告错误处理构建,从输入变更进行分离、范围复制、终端空白范围和失败时进行诊断。在 C++ 中,SHA-256、OSTF/OSTFP 阅读和 Studio 实施的集成未完成。

<a id="2026-11-29--rust-sdkの原本保持プリミティブ"></a>
## 2026-11-29 — Rust SDK 的原始保留优先

Rust 开发信件的输入副本、阅读专用访问、上限范围副本和共享诊断实施。TypeScript 和 Python 的安全整数界限和测试顺序,并添加测试,以确认原始独立性和范围界限。由于 Cargo 和 Rustc 无法使用,Rust 的编辑和运行未完成。Cargo.toml 分析和源分配的对象文件选择已验证。将Rust的建筑输出排除添加到分销工具中,现有日本语README也被注册为分销对象。接下来,在Rust运行环境中检查并添加SHA-256和格式下载。

<a id="2026-11-29--cの公開iid診断と現行最小ホスト"></a>
## 2026-11-29 — C++ 公开的 IID 诊断和现行最小主机

C++ 发现测试中添加了视觉失败、成功处理的 null、大小取得失败、复制失败、阶段、输出保持、参考释放。使用 Studio 的现有LLVM-MinGW 和 JUCE 9.0.5 相包的 VST3 标题,重建并运行单个测试、最小主机和测试模块。考试模块的编辑建议和通常VST3的区别通过。现有产品的Velocity Shaper发现,Scale Editor Effects版本重新确认在IID视图中返回Tresult 1。Rust 编译器无法在工作环境中的 PATH 和默认配置中找到,Rust 运行未进行。

<a id="2026-11-29--証拠付き候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — 与证据的候选人OSTFP的检查点添加

两SDK都添加了一个API,将历史附件和Generation Reproducibility重新发行集成到一个经过测试的输出。6 角色包含的候选文件中重新发布了两项证据,并从保存的历史中完全恢复了原来的 ZIP。TypeScript 也确认了必需 ID 缺乏的拒绝,两个源SDK 的候选匹配考试结束代码为 0。兩個Converter 添加了附加命令,並重新發行證據。兩個來源CLI指定了新的Generation Reproducibility ID,並從互相的出口恢復了原始ZIP,並確認SHA-256一致性。添加分配的补充和恢复回归测试,隔离npm 轮(sdk-distribution-d8ZuWL)的分配测试结束代码0。另一份重新发行两项证据的确认,相互恢复的ZIP的SHA-256与输入相匹配。分配物品、候选人匹配日志、公开预定配置和Git的记录重新合并。

<a id="2026-11-29--候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — 候选人OSTFP的检查点

兩個 SDK 都添加了 API 以指定歷史 ID 和路由器添加输入 ZIP 本身。通过 TypeScript 保持现有会员的字符,确认了两次添加后恢复历史记录的第一次回复,并拒绝重复历史ID。Python 也确认了添加和恢复的原个字符一致性,候选人合格考试结束代码为 0。添加了两个转换器的附加命令,并将源CLI从相互输出中恢复相同的输入ZIP,并将SHA-256合并。返回考试处理了隔离CLI的补充和恢复。隔离npm 轮分配验证(sdk-distribution-ZtuP3D)的终端代码为0。恢复相互输出,并与入口ZIP的SHA-256相匹配。以入侵证据为基础,CLI两人无力拒绝。将目录和成果重新结合起来,并与证据重新发布的附件进行下列工作。

<a id="2026-11-29--候補ostfpの履歴スナップショットの復元"></a>
## 2026-11-29 — 候选人OSTFP的历史Snapshot恢复

TypeScript 和 Python SDK 添加了以历史 ID 恢复候选人的 ZIP 的公开 API。候选人合格考试结束代码0。兩個 SDK 存储的 ZIP 黑客和外部原始保留,內部獨立的尺寸上限確認。TypeScript 也拒绝将候选人 ZIP 宣布为旧版本的例子。将历史恢复命令添加到两个Converter。兩個來源CLI儲存的候選人ZIP與出力的完整比特一致,缺乏ID和已有的出力拒絕確認。sdk-distribution-56Bo2w的隔离npm 轮子分配测试完成。兩個轉換器的恢復 ZIP 與存储的 ZIP 相同的 SHA-256 。配件、候选匹配日志和公开预定计划重新审查,并在开始和结束时清洁的HEAD c360385标签中确认。接下来,我们将考虑安全添加候选人Snapshot的API。

<a id="2026-11-29--60候補識別子の開発基準を採用"></a>
## 2026-11-29 — 6.0 採用候選人識別子發展標準

在 D6-101 中,Core 6.0.0、Manifest 2.0.0 和版的公开配置被采用为候选人的开发标准。固定5.4、第1草案和候选人应答表在转会合同的开始。重新审查了候选人的分配记录和斯基马。正式发行和公开分配未进行。接下来确定候选人支持的历史恢复和投影操作界限。

<a id="2026-11-29--配布目録のgit作業ツリー記録"></a>
## 2026-11-29 — 分布目录的Git工作树记录

在分发运行开始和结束时记录Git HEAD和工作树的状态在验证目录。Git 无信息的源分发和传统目录也处理。斯克里普特结构测试和上次结果的重新审查成功。委托6cb0bd7的隔离分配验证结束代码0。sdk-distribution-HAt6z5的目录中,开始和结束都记录了相同的HEAD和clean:true。npm 轮子、架构目录、候选匹配日志、Studio 接收合成输入也重新调整。

<a id="2026-11-29--converterで候補のタイトル変更と証拠再発行"></a>
## 2026-11-29 — 在 Converter 中更改候选人的标题和重新发行证据

两种语言的Converter添加了一个子命令,改变了候选人Manifest的标题和重新发布证据。兩個來源在CLI保存相同的输入,候選人Validator接受了兩個出口沒有診斷。确保现有输出在两CLI中成为终端代码1 ,SHA-256不会改变。还添加了CLI的回归考试。在重建的隔离npm 轮(sdk-distribution-WaBZBz)中,在候选人Validator中重新编写了两个证据的新ID的输出,并与报告的输出识别符相匹配。如果 ID 缺席,确保 CLI 将返回终端代码 1 并无法创建输出文件。整个分配的考试结束代码为0。npm、wheel、草案、候选人、公开计划、候选人匹配日志、Studio接收的合成输入重新加入了目录。接下来,将符合产品匹配的剩余条件和候选版的标准范围。

<a id="2026-11-29--公開予定スキーマの配布ファイルを台帳化"></a>
## 2026-11-29 — 公开计划的Skyma的分发文件记录

转会记录中列出10个候选方案和固定5.4的5个计划许可证,以便审查公开预算目录的过度缺陷。添加了缺席、拒绝额外项目的回归考试。新生成和15个方案的编辑,现有分配品的重组,候选合格考试的TypeScript路径通过。生成器也连接了相同的笔记本连接,如果目录有过度缺陷,则在创建输出指南之前拒绝。新配置的生成、编译和现有回归测试重新运行,结束代码0。公开的Uri仍然是候选人。

<a id="2026-11-29--公開配置のmanifest履歴参照を照合"></a>
## 2026-11-29 — 以公开配置的Manifest历史参考

对公开预定配置的审查,添加了Manifest的history·migration和共同SHA-256·ID定义的参考。现有 15 个计划在非线上成功编辑。history 被替换为现实的移民定义,拒绝更新目录的长度和黑客的衍生输入。4 参见 添加了所有错误线到候选合格考试。被替换到实际的定义,拒绝了四个案例更新目录的长度和SHA-256的候选人适合的TypeScript路径的考试结束代码0。正式公认的招聘和公开未进行。

<a id="2026-11-29--velocity-shaper製品の候補ostfp相互読込"></a>
## 2026-11-29 — Velocity Shaper 产品候选人OSTFP 相互阅读

最小的Windows主持人获得的实际产品提议,适用于相同的候选OSTFP在分布的npm和wheel的两个SDK。互相重新阅读保存结果,确认得分的完整比特一致和维持VST3保存状态。两SDK拒绝了旧档案识别器。第三方DAW和Studio本部的相互操作,以及Scale Editor的产品验证仍然存在。

<a id="2026-11-29--velocity-shaper製品提案の候補ostfp保存"></a>
## 2026-11-29 — Velocity Shaper 产品提议的候选人OSTFP 保存

在公开的IID中发现的现有Studio Velocity Shaper的实质建议已被隔离npm的候选人OSTFP Writer确认。通过重新加载选择的笔记的更改、未对象的笔记和保存的VST3状态字符,拒绝使用旧档案识别器进行重新编辑。最小是主机的验证,第三方DAW和Studio本体的执行验证仍然存在。

<a id="2026-11-29--証拠再発行のsdk保存例"></a>
## 2026-11-29 — 重新发行证据的SDK存储例

在分布npm 轮子(sdk-distribution-Y57Hdd)中,从同一候选人OSTFP执行了指南列出的两个代码例子。输出在候选人Validator重新阅读,没有诊断,并确认Score的SHA-256一致性。通过 SDK 使用程序引导样本。接下来,我们将继续在以公开IID为基础的Scale Editor建筑中接收产品。

<a id="2026-11-29--証拠再発行の配布検証とstudio製品試験"></a>
## 2026-11-29 — 证据重新发行分配验证和Studio产品测试

sdk-distribution-Y57Hdd的隔离npm·wheel的候选人Manifest标题编辑和证据重新发行包括分配验证结束代码0。结果、计划和候选合适日志的标识符重新调整。工作室主机HEAD e9f97ca的预览来源将继续接受Manifest 1.2.0。目前的Windows产品模块在最小主机单独测试,Velocity Shaper(SHA-256 04c80d02328bb84c44950a9e40ee3554a4b88beab8b31a49c91ccebd6818ac98)在公开IID中发现,并确认编辑建议和OSTFP重新阅读。Scale 编辑器的Effects 建筑(6d3d37cf443736737b150d7c8665e347ba493f10881d389a812a4b08cdf380e8)和Synth 建筑(7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6)返回了QueryInterface 1 ,未完成产品编辑测试。现有Binary的元建筑委员会尚未确认。确认了 Studio 的 ScaleEditor.cpp,确定了 VST3 照会处理了 Studio 中的两个 IID 并将公开的 IID 交给 JUCE。附上合作指南产品方面的接收条款。接下来,我们将重新测试提供公开合同的产品建筑。

<a id="2026-11-29--候補manifestのタイトル変更と証拠再発行"></a>
## 2026-11-29 — 候选人Manifest的标题更改和证据重新发布

兩個SDK都添加了一個公開API,改寫了候選人Manifest的標題,並以新的ID重新發行證據。保存和重新阅读6个角色包,并在TypeScript中重新阅读Python输出。证据 JSON 的含义相匹配,其他文件和资产相匹配于原始工作。SDK 之间的 ZIP 整体 SHA-256 不同。TypeScript 型测试和两个源SDK 的候选匹配考试通过。SDK API 引用添加了论点、输出和拒绝条件。更新后,我开始通过分离npm轮的分布验证,并确认了TypeScript 5.9.3的建筑过渡。

<a id="2026-11-29--6役割が共存する候補ostfpの適合"></a>
## 2026-11-29 — 6 角色共存的候选人OSTFP合适

由 ZIP 组成,包括所有 6 份文件、Score 和 附属资产。Score 生产参考和两项证据被解决,隔离npm 轮子输入的 ZIP 保持在完整的字段。仅改變宣言的標題,兩個SDK都拒絕了舊的證據,而在TypeScript中也拒絕編輯沒有證據重新發行的Score標題。合适考试,包括候选人计划的本地和公开安排,结束代码为0。接下来,将更新时重新发布和保存的验证扩展。

<a id="2026-11-29--候補ostfpの同梱本文と役割の照合"></a>
## 2026-11-29 — 候选人OSTFP的本文和角色相匹配

Distributed Session、Generation、Reproducibility的本文被替换为旧版、草案版,保留了候选人Manifest的声明并确认拒绝。Reproducibility 角色也添加了在候选方案中放置合适的 Generation 文本的例子。尝试了原始和重新计算的黑客,分离npm轮的诊断代码一致。候选斯基马考试和差异考试通过。接下来,检查6个角色共存的实际包装依赖和保存界限。

<a id="2026-11-29--候補manifestの6役割の版照合"></a>
## 2026-11-29 — 候选人Manifest的6个角色版

从转移图书中发表了6个角色系列和版本的合适性草案。候选计划的本地配置和公开安排,确认了六个角色共存、额外三个角色旧版、草案版、草案系列以及重复拒绝。sdk-distribution-gIKAJ3的隔离npm和wheel指定的候选人合格考试结束代码0。接下来,我们将对这篇文章的附加3个角色,不仅是Manifest的宣言,还会检查旧版和草案版本的组合。

<a id="2026-11-29--候補単体scoreのinterchange検査"></a>
## 2026-11-29 — 候选人单个Score的Interchange测试

将 TypeScript 和 Python 的候选单读者连接到现有 Interchange 测试。固定 5.4 Interchange 1.0 所规定的附加资源的参考,SHA-256 和父母源的完整性在下载时相匹配。从单个文件中下载外部资产的处理没有添加。TypeScript 类型测试和差异测试通过。在两SDK中,执行了3个符合候选方案的案例。合理的源被接受,缺乏的资源是SDK.UNRESOLVED_RESOURCE,不一致的指示返回SDK.STALE_ARTIFACT。合适性草案明确了单一读者应对的声明和OSTFP应对的实际工作界限。包括现行实施的隔离npm 轮的分配验证以终端代码0完成。sdk-distribution-gIKAJ3的候选匹配日志、npm、wheel、草案、候选人、公开计划和Studio考试幻想的相同性重新考虑。Validator 的诊断例中添加了 Interchange 的确认点。接下来的规则文本与未确定的版本相结合。

<a id="2026-11-29--候補参照診断の配布試験を追加"></a>
## 2026-11-29 — 候选人参考诊断分配考试添加

在隔离npm和wheel中,添加了Musical Model的时钟和Notation的Span Anker可以解决的例子和缺少的例子,以单个Score和OSTFP测试案例。通过明确指定和自动判断,将终止代码和诊断JSON相匹配。测试脚本的编写检查,现行草案图表的生成和目录检查,TypeScript 5.9.3 建筑通过。隔离npm和wheel的两Validator确认了对象案例一致(`artifacts/sdk-distribution-9rMPVv`)。经过此验证,Python CLI的后续测试时间为默认180秒,验证目录未创建。限制600秒,全检查重新进行,完成后重新调整结果。

<a id="2026-11-29--候補musical-modelnotationの参照検査"></a>
## 2026-11-29 — 候选人Musical Model/Notation的参考测试

确认了从固定 5.4 的参考规则,并将现有草案的参考测试连接到候选人单点的音乐模型和笔记,以及候选人OSTFP的笔记。在符合方案的候选人,Time Map指示的时钟和Span的事件栏安卡都与SDK相结合,不存在的参考被拒绝,创建的例子保留了原始字符。接下来,在隔离安装的分布Validator中检查相同的测试。

<a id="2026-11-29--候補special-tracksの配布validator適合"></a>
## 2026-11-29 — 候选人Special Tracks的分配Validator合适

在隔离npm和wheel的Validator,空的Special Tracks和不存在的Vocal参考Chorus在单个Score和OSTFP进行测试。明确指定和自动判断的接受或拒绝的JSON一致,缺少的参考返回SDK.UNRESOLVED_RESOURCE。公开计划的配送经证通过,`artifacts/sdk-distribution-DhpVnc/verification.json` 把分配物和斯基马目录重新结合起来。接下来,请参见候选形式的Musical Model/Notation依赖性参考。

<a id="2026-11-29--継承profileの照合と候補special-tracks参照検査"></a>
## 2026-11-29 — 继承个人资料和候选人Special Tracks参考测试

固定 5.4 的 19 系列和候选方案阅读器的范围安排在 SDK 响应表中。在候选人的单个Score和OSTFP中,应用了现有验证处理到Special Tracks的参考测试。提到在图表上合理或不存在的Vocal,Chorus拒绝了SDK.UNRESOLVED_RESOURCE。接下来,在候选人Validator的分发版本中确认相同的参考拒绝。Studio 实际产品未被验证。

<a id="2026-11-29--validator診断の実測例と利用手順"></a>
## 2026-11-29 — Validator 诊断的实例和使用程序

隔离npm和wheel的草案Core和PPQ交给了0的候选Core,并确认两者将返回相同的JSON结束代码1。实验JSON,判断流、终止代码、阶段处理的使用例子上发布。下面是从固定 5.4 继承的每个档案,根据候选人Reader 计划和 Validator 的响应范围。

<a id="2026-11-29--単体coreのvalidator版自動判定"></a>
## 2026-11-29 — 单核心的Validator版本自动判断

兩個CLI `--auto-core` 添加了。Core 5.4.0 和 6.0.0 候选人的正常输入返回了同样的报告,当明确指定时,不正当的候选人 PPQ 拒绝了候选人的诊断,草案版在诊断项目的诊断。在源和隔离npm 轮子上确认了相同的案例。接下来,将CLI的诊断样本安排为用户适当程序。

<a id="2026-11-29--validator-cliのostfp版自動判定"></a>
## 2026-11-29 — Validator CLI 的 OSTFP 版本自动判断

npm 和 Python 的 Validator `--auto` 添加了。在Manifest中选择固定1.4和候选人2.0。识别后错误将返回您选择的Reader的诊断。兩個來源在CLI結合了候選人的成功報告和識別人。在隔离npm和wheel,确认了固定和候选人的成功报告,未回应的Manifest拒绝,候选人和旧版本的声明和这篇文章混合的4组诊断。`artifacts/sdk-distribution-kSsmAb/verification.json` 重新安装了npm 轮子识别器。这一次,我们忽略了斯基马。接下来,将与Validator的操作程序和候选人发布的诊断列表相匹配。

<a id="2026-11-29--候補productionの版不一致と診断を照合"></a>
## 2026-11-29 — 候选人Production版不一致与诊断相匹配

固定版、草案版的Production宣言、草案版的本文、草案Core指向的Production参照添加了4件。在正确的会员哈什上,隔离npm和轮子的候选人Reader都确认SDK.INVALID_MANIFEST返回,并确定了当地和公开计划计划的结构。候选人的版本结合和诊断被添加到合适性文件中。接下来,我们将检查以相同的方式自动检测的CLI版本和诊断组合。

<a id="2026-11-29--候補編集の操作別適合範囲を照合"></a>
## 2026-11-29 — 候选人编辑的适当范围

候选人Core和OSTFP的编辑分别进行操作,并将对目的版、响应范围和基础集成到SDK响应表中。隔离npm,wheel,公开计划15计划,候选人合适的日志的标识符重新结合。匿名VST3的验证,有限Visit的额外验证和Studio实体产品的残留条件记录。接下来,将安排公布的候选人Core·Manifest·Production的版本组合和诊断声明。

<a id="2026-11-29--候補note-splitterの有限performance-plan保持"></a>
## 2026-11-29 — 候选人Note Splitter的有限性能计划保持

固定 5.4 Performance Plan 的音频项目转移到候选OSTFP,并比较分配前后计划、Track Direction 3 Visit 的 Comp 选择和现有 Render 的 Asset 比特。无声的明确指定,保存的选项,Visit独特的选项保留,并拒绝取代不存在的方向的候选人得分。在源和隔离安装的环境中,有13个TypeScript和11个Python通过。接下来,将符合候选人Score编辑的合适范围和发布对象列表。

<a id="2026-11-29--候補note-splitterの配布版相互再読込"></a>
## 2026-11-29 — 候选人Note Splitter的分布版相互重新阅读

同一个候选人OSTFP分为隔离安装的npm和wheel,并在两方向重新加载确认Score byte一致和VST3状态保持。候选人添加了 Notes Splitter 的两种语言使用例子。此外,还通过了包括公开计划的分配方案在内的单一分配验证。`artifacts/sdk-distribution-THIOzk/verification.json` 已重新查看分配物、目录和候选人登记器。工作室产品的操作未被验证。接下来,将符合候选形式的有限Performance Plan和分配参考的合适性。

<a id="2026-11-29--候補形式のnote-splitter保存"></a>
## 2026-11-29 — 提名格式的 Notes Splitter 保存

在SDK中,候选人Core和候选人OSTFP的直接Note分配已被启用。单元和包的Score字符一致,保持和音和本地插件状态,确认了旧ZIP识别器拒绝。候选人单个分数的Harmony Scale保持原始笔记参考,并添加新的分数ID。通过了 13 个 TypeScript 构建和 11 个 Python 目标。接下来,重新检查分配候选格式的隔离安装的SDK。

<a id="2026-11-29--レビュー済み拡張の配布sdk検証"></a>
## 2026-11-29 — 已审查的扩展分布SDK验证

新npm和wheel离线构建,隔离安装,审查的扩展注册,候选人Score的比特保持,前ZIP和候选人ZIP双方拒绝改进竞赛等对象考试确认。通过了 13 个 TypeScript 和 11 个 Python。添加了两个ZIP相匹配的SDK使用例子。包括公开计划的分配计划的单一分配检查也完成,`artifacts/sdk-distribution-UO5h73/verification.json` npm、wheel、候选人登录和斯基马目录重新编辑。Studio 实际产品未被验证。接下来,检查候选人Score的Note Splitter保存和其参考保存。

<a id="2026-11-29--所有ホストのレビュー済み拡張を候補へ引き継ぐ"></a>
## 2026-11-29 — 所有主持人审查的扩展将转移到候选人

固定1.4和候选人OSTFP两方的识别符合并,确认原名空间和版本,然后将审查的数据注册为候选人添加到两个SDK的API。候选人得分保持工作,并确认拒绝了前ZIP和候选人ZIP的旧标识符。接下来,再检查隔离分配。Studio 实际产品未被验证。

<a id="2026-11-29--固定54ホスト拡張の移行レビューと原本抽出"></a>
## 2026-11-29 — 固定 5.4 主持人扩展的过渡评论和原始提取

5.4 OSTFP 的标准转移拒绝与 Studio 类型的主机扩展,与目标生产通道相关的评论提取,ZIP 和文档的原始字母,提取超越上限的拒绝在 SDK 两者确认。已有 13 个 TypeScript 和 11 个 Python 已通过。主持人补充了依赖性确认程序。接下来,让拥有主持人具有原文和转会对象的明确身份证的转会判断交给SDK。

<a id="2026-11-29--ホスト拡張編集の配布検証とsdk使用例"></a>
## 2026-11-29 — 主机扩展编辑的分布验证和SDK使用例子

在新npm 轮的隔离安装中,确认了候选人Production主机扩展的注册、更换、删除和依赖文件的更新拒绝。包括公开计划的分配计划,经过一次性分配验证,`artifacts/sdk-distribution-e9Ok6D/verification.json` 其分配物、目录、候选人登记。添加了 TypeScript 和 Python 主机使用例子。例如,一个代码片段描述了与SDK对象考试相同的API。Studio 实际产品未被验证。接下来是从固定 5.4 到主机扩展的过渡,并安排了可以更新参考的条件,而不会失去扩展。

<a id="2026-11-29--候補productionのホスト拡張を登録削除"></a>
## 2026-11-29 — 注册和删除候选人Production的主机扩展

兩個SDK加入了候選Production的註冊和刪除。主持人没有扩展的Production初始注册,重复拒绝,删除后重新加载和Score字节保持验证。在公开计划的合适性测试中,还添加了关于Production的Expression DSP时拒绝更新的情况。接下来,以隔离分配物进行注册、更新、删除和依赖拒绝的确认。

<a id="2026-11-29--候補productionの既存ホスト拡張を限定更新"></a>
## 2026-11-29 — 候选人Production的现有主机扩展限制更新

并添加了一个API,仅取代了名称空间和版本所指定的现有扩展数据。保持得分参考,更新Manifest的Production黑客。依赖于黑客、嵌入式证据和保存的音频模型列车的配置需要评论。包括资产的候选人确认更新结果和旧Score状态文件一致,旧ZIP识别器拒绝。配件和Studio的产品未被验证。下面是依赖文件的拒绝和扩展的新注册或删除合同的验证。

<a id="2026-11-29--候補productionのホスト拡張を適合試験に組み込み"></a>
## 2026-11-29 — 加入候选人Production的主机扩展到合适的考试

候选人将返回固定 5.4 架构的点记录在继承书中,并组合了草案和候选人的差异审查。候选人合适考试,名称空间的格式测试,引用生产的Expression和DSP的黑客合并,以及SDK的原始阅读,反投影拒绝。新 NPM 轮子分离验证已通过。`artifacts/sdk-distribution-s0IMOn/verification.json` npm 轮子,候选人合适的日志和公开计划的 15 个计划的标识符重新结合。Studio 实际产品未被验证。接下来,我们将考虑更新候选人包的主机扩展的合同,而不会改变Score参考。

<a id="2026-11-29--候補productionのホスト拡張を読み取り可能に"></a>
## 2026-11-29 — 候选人可以阅读Production的主机扩展

候选人计划和SDK的读者都接受了同一固定5.4的Production主机扩展结构,并使其能够在名称空间和版本中获得。Score 更改时,除了现有有限保存之外,还对产生的参考更新和逆投影进行了审查。候选人的原始工作和Production成员一致,如果版本不同,未检测,限制保存拒绝在SDK两者确认。创建草案、候选方案,并在AJV确认同一扩展草案拒绝和候选人接受。接下来,将进行公开计划计划和隔离分配物组合的验证。

<a id="2026-11-29--候補productionのホスト拡張制約を再現"></a>
## 2026-11-29 — 候选人Production的主机扩展限制重新启动

在候选人OSTFP中添加了Studio类型的不透明的Production扩展,并将Manifest的文档黑客也更新到SDK的案例。候选人Reader拒绝了非空的主机扩展,并确认固定 5.4 API 可以获得原始插件和原始。通过了 13 个 TypeScript 构建和 11 个 Python。接下来,我们将同时修改候选人和Reader,并定义在阅读、保存和转换中允许的范围。

<a id="2026-11-29--候補ostfpのベロシティ編集事前検査"></a>
## 2026-11-29 — 候选人OSTFP的 velocity 编辑前检查

TypeScript 和 Python 的预先测试 API 添加了候选人Reader 指定。生产链的候选人返回了相同的ZIP识别,包装甲数据的候选人提前要求审查,并确认拒绝保存。通过了 13 个 TypeScript 构建和 11 个 Python 目标。配件和产品未被验证。下面是候选OSTFP的Production主机扩展的阅读路径。

<a id="2026-11-29--studio-scale-editor向け候補形式の受入条件"></a>
## 2026-11-29 — Studio Scale 编辑器的候选格式入学条件

产品模块的随机入学考试也扩展到候选人OSTFP。在同一公开的VST3建议中,比较单核心和OSTFP的Score比特,并确认竞争确认拒绝和Undo完全恢复。隔离连接到npm,匿名VST3进入产品指标字段的对抗案件中,旧版和候选版本的两条接收路径经过。产品适配器尚未确认。接下来,我们将通过具有公开IID的Studio制作模块和第三方主机进行入学考试。

<a id="2026-11-29--匿名vst3提案の候補ostfp受入試験"></a>
## 2026-11-29 — 匿名VST3提议的候选人OSTFP入学考试

在分布的CLI考试中,从匿名VST3获得的相同的Scale建议被证实为SDK候选OSTFP参考主机,并添加了Score比特一致性,竞争拒绝性,Undo之后的原始一致性验证的路径。`artifacts/sdk-distribution-P8Oao1` 隔离的npm和wheel运行,确认旧OSTFP和候选OSTFP的确认、重新阅读、Undo。CLI、OSTF Tools 和 Render 转型测试也经过,重新合并了 npm 和 wheel 的识别信息。在此分配过程中,我们忽略了斯基马测试。独立流程的Studio的section-tools-windows同步Scale Editor(SHA-256) `7d540c80319749317988faf6591df253cfdfe99e0e673e40afbc1d841eb19680`)也确认,公开的IID的照明返回了Tresult1。产品编辑确认需要具有公共界面的建筑。

<a id="2026-11-29--候補scaleの参照ホストと一括配布検証"></a>
## 2026-11-29 — 候选人Scale的参考主持人和一次性分配验证

延长限制的单一分配检查已完成。`artifacts/sdk-distribution-JGbywS/verification.json` 在隔离SDK的CLI、OSTF Tools、草案和候选方案进行了验证,并重新结合了成果和目录的识别。随后,两SDK的Scale参考主机添加了候选OSTFP的选择、阶段和确认。在13个TypeScript和11个Python的源测试中,Undo拒绝确认竞争和恢复ZIP原创。参考主机添加后重新分发验证和Studio产品未被验证。接下来将使用匿名VST3的候选人OSTFP的参考主机考试添加到分发验证。

<a id="2026-11-29--隔離インストール済みsdkで候補tools編集を検証"></a>
## 2026-11-29 — 隔离安装SDK的候选工具编辑验证

建立新的npm和wheel离线,`artifacts/sdk-distribution-5d7AeK` 安装在隔离前。指定已安装的SDK,直接运行OSTF Tools 测试,并通过 13 个 TypeScript 和 11 个 Python。包括候选人Scale的单一包装旅行和候选人Velocity的单一Clip、单一Comp输出。由于单次分配测试在CLI项目中超过了默认180秒,所以设置延长并单途重新运行。Studio ScaleEditor.cpp 的视图路径使用专门的界面,并继续对产品进行验证,包括公共适配器。

<a id="2026-11-29--候補coreostfpのscale-editor読み取りと保存"></a>
## 2026-11-29 — 候选人CoreOSTFP的Scale Editor阅读和保存

在两SDK中,我阅读了候选人Score的主机创建代码,并将相同的规模提议存储在单个Score和候选人OSTFP上。重新加载的Score字符一致,保持本地状态,确认了旧ZIP识别器拒绝。通过了 13 个 TypeScript 构建和目标测试,11 个 Python 测试。分布物和Studio Scale Editor的实用机尚未验证。接下来,我们将通过分布的SDK重新审查候选人的编辑路径。

<a id="2026-11-29--候補ostfpのcomp出力ベロシティ保存"></a>
## 2026-11-29 — 候选人OSTFP的Comp输出速度保存

两SDK的Comp输出存储API可处理候选OSTFP。包括生產的 5.4 來源的候選 ZIP 保存了所選擇的 Comp 出力筆記的速度,並確認重新閱讀後的值和範圍外的筆記拒絕。通过了 13 个 TypeScript 构建和目标测试,11 个 Python 测试。配件和产品未被验证。接下来的项目是候选人Core和OSTFP的Scale Editor阅读和保存路径。

<a id="2026-11-29--候補ostfpの複数clipベロシティ編集を一括保存"></a>
## 2026-11-29 — 提名OSTFP的多个Clip velocity编辑同时保存

兩個SDK一連保存API可指定候選人Reader。保存了两个不同的剪辑在一个候选人的ZIP,并验证了Score编辑结果,资产历史的比特保持,旧的ZIP识别器和第二个旧的编辑前值的单一拒绝。通过了 13 个 TypeScript 构建和目标测试,11 个 Python 测试。配件和Studio的产品未被验证。接下来的项目将确认Comp输出的候选保存与所有权关系和保存范围。
