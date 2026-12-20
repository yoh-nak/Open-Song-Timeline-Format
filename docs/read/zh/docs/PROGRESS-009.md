<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-009.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-009.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-009.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-009.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 801–900

<a id="固定540のvalidatorでも歌唱参照を検査"></a>
## 固定 5.4.0 Validator 也检查歌曲参考

TypeScript 和 Python 的单一 Core CLI 和逐步的 OSTFP Validator 将无特殊轨道输入未解决的语音报告为核心语音参考阶段。包装诊断保持完整的输入工作。两位CLI都拒绝了考试分数结束代码1的考试,两位SDK的包装回归考试通过。Windows 已有 59 個 TypeScript 和 49 個 Python 通行。

<a id="候補readerでspecial-tracksがない歌唱参照を検査"></a>
## 候选人在Reader上没有Special Tracks的歌曲参考检查

候选版单一OSTF、OSTFP开放的常规路径连接了歌曲参考测试。拒绝未解决的语音参考,即使没有特殊轨道。兩個SDK都通過了單一和包裝的回歸案例,Windows上通過了所有59台TypeScript和Python所有49台。此前的Commit e0dc2ae的公开配置审查在GitHub Actions 46234531573上也成功了,Ubuntu macOS。

<a id="正式発行までの未確定事項を検証記録と対応づけ"></a>
## 直到正式发行为止未确定的事项,检查记录。

公开政策,规范本文版、计划识别器、SDK公开面、兼容路径、材料的实验证据和残留工作。D6-109的附加语言和主机验证政策更新到现行产品不依赖政策。合适书簿的照明经过,候选版的身份证和公开状态保持。

<a id="公開配置の規範資料に未記載のファイルがないことを検証"></a>
## 确保公开配置规格文件中没有未列出的文件

候选人公开配置的验证,符合下列 normative 文件和中间目录标签的规定的集合。未列入的文件添加返回案例加入候选合格考试。Windows 拒绝了未登记的文件,并通过了现有成果和 15 个计划。

<a id="候補公開配置の再生成を配布監査へ追加"></a>
## 候选人公开配置重生添加到分配审计

标准本文包含的候选人公开配置从同一输入到两个目录,确认目录的完整字段与发布文件的识别信息相匹配。此照添加到分布审查和保存成果的验证器中。现有Windows分布记录也通过了。包括额外项目在内的整个CI将通过以下执行进行验证。

<a id="候補コンパニオン6役割の原典と意味条件を整理"></a>
## 候选公司6角色的原典和意义条件安排

固定 5.4.0 的包装规则、转会簿的候选版、活跃成员的识别和参考条件分别符合角色。重新生成候选人公开配置,确认了标准本文的同包和15个计划的离线编辑。正式发行未完成。

<a id="coreとmanifestの候補規則を固定原典へ対応づけ"></a>
## Core 和 Manifest 的候选规则符合固定原文

D6-106的核心版本选择、Manifest的Score宣言、资产束缚、补充文件和历史,符合5.4.0原件和候选条款和判例。合适图书的照合和固定Portable DSP例的候选转移、逆投影、原始恢复重新执行并通过。Python 启动的版本 46233946396 也成功运行了 Ubuntu 和 macOS。

<a id="候補sdk対応表に成果物再照合の証拠を反映"></a>
## 候选人SDK应对表中反映了结果重新审查的证据

Ubuntu 和 MacOS 的實驗記錄執行到 46233608780 更新,包括成果重視。Windows 审计的确认操作隔离 SDK 之间的歌曲参考、PCM 资产旅行,添加了三代 Core 的反应,不需要 Special Tracks 来对应表的参考检查。合适图书、现有Windows配件和SDK兼容范围的通讯已经通过。

<a id="両非windows環境で保存済み成果物の照合まで完了"></a>
## 兩個非Windows環境中保存的成果完成

在 GitHub Actions 46233608780 中,大约4237c的Ubuntu 和 MacOS 工作都完成了,分离分配兼容测试和保存成果的重新审查都通过了。Python 启动后的运行将被跟踪为 46233946396。

<a id="草案適合監査のpython起動を17回から1回に削減"></a>
## 计划兼容审计的Python启动从17次减少到1次

在Generation Exchange中,17个案例的范围和时间限制保持了独立的输入和诊断,并将其集成到一个Python运行中。在 Windows 的隔离npm 轮子中,整个设计方案符合性测试已通过,并确认了 17 个案例的执行。在 macOS 中,需要的时间重新启动。

<a id="macos監査の時間切れを確認"></a>
## 确认 macOS 审计时间结束

GitHub Actions 46232591868 的 macOS 工作完成了 600 秒的兼容测试子过程,并未能恢复存储的结果。保持案例,将macOS子过程的最高限度扩展到900秒。Ubuntu 的最大限度为 600 秒。

<a id="配布監査の長時間工程をログで識別"></a>
## 长时间的分配审查工作记录

在运行46232591868的Ubuntu工作中,确认了所有项目的成功,包括保存的成果的重组。macOS Jobs 在确认时正在进行分布审计步骤,包括候选人兼容性。以便在重新运行中跟踪等待点,单独显示隔离CLI、候选方案和ScoreOSTFP旅行的开始。结构测试和差异测试已通过。

<a id="各osの配布監査で保存済み成果物を再照合"></a>
## 每個OS的分配檢查中保存的成果重新考慮

Ubuntu 和 macOS 的分布审查中,我们添加了同一运行中产生的 npm、wheel、skema 和 log 重新从报告中下载并连接的过程。候选人分配规格中列出了审查结果和保存成果的回应。通过了Windows的现有结果的验证器。添加的CI项目可以通过在GitHub上运行进行验证。

<a id="同梱台帳の不一致を候補適合試験で常時検査"></a>
## 同包簿不一致的候选人适合考试时常检查

同包簿的名称空间和Production版本的转换分别,并添加了两个拒绝重新计算目录长度、SHA-256的回归案例到候选计划审查中。Windows 的现有隔离npm 和 wheel 已通过了整个候选合格考试,并通过公开 ID 重新验证了 15 个图表的编辑。

<a id="候補配布に収録した移行台帳とスキーマ識別子を照合"></a>
## 提交候选人分配的转会记录和斯基马识别符

在版2的公开配置审查中,收集的图书馆的名称空间、候选人和继承文件集和同行版转移与生成元值相匹配。反映了公共配置规则。既存的 Windows 审计结果通过了两个测试,并单独改变了名称空间和生产版本转换,以重新计算目录中的 SHA-256 被拒绝。公开URL的分发和正式发布未进行。

<a id="候補版のsdk対応範囲と移行台帳を照合"></a>
## 候选版的SDK响应范围和转会记录相匹配

在 SDK 支持范围内,记录了 Ubuntu 和 macOS 的分布审计工作、源委员会、处理系统和实测操作。公开政策应对候选版的版本结合、从5.4的转移、逆投影、运行时间的证据。合适簿的19分类、固定文件89件,以及Windows分配审计的SDK兼容范围已通过。正式版本的规则本文和斯基马识别符的确认继续。

<a id="linuxとmacosの隔離配布監査が通過"></a>
## Linux 和 MacOS 的分配隔离审查通过

在 GitHub Actions 运行 46231857910 中,bb38ea5 的 Ubuntu 24.04 和 macOS 15 工作都成功了。修正了现有工作树的建筑成果的例子和测试,从Node 22.13.1、Python 3.13.9的隔离npm轮到CLI、候选计划和歌唱资产的转移。对于 Windows 的原始 VST 3 ,请参见以前的 Windows 审计记录。接下来,将公布的应对范围和规则本文和兼容转会簿合并。

<a id="linuxとmacosの配布監査経路を追加"></a>
## 添加 Linux 和 MacOS 的分布审计路径

在GitHub Actions中,Ubuntu 24.04和macOS 15的配置被添加,以便在Windows以外也可以重复相同的分布评估。在 Node 22.13.1 和 Python 3.13.9 中部署固定原始,执行现有隔离安装和候选方案的审查。由于在本地的Windows上无法使用非Windows运行时间,所以判断是在主机上的运行日志中进行的。

<a id="候補版の共通往復検証を製品非依存の名称に整理"></a>
## 将候选人版本的共同回归验证安排为产品不依赖的名称

由于候选人Score和OSTFP的存储测试是使用固定可移动DSP案例的共同验证,所以他们将脚本、测试输出和新审计报告改名为候选人旅行验证。现有报告的字段和结果路径可在验证器中继续阅读。改名后生成,单个Score和OSTFP测试,现有分配审查和SDK响应范围的合并经过。全新名称的分配审查未进行。

<a id="隔離配布物で歌唱素材と候補スキーマを再検証"></a>
## 以隔离分配的歌唱资产和候选方案重新验证

在 Windows x64 上使用 Node.js 22.13.1 和 Python 3.13.9 从干净的 4f5af9b4e2a8c90a36174d5150900fbebfb9f255 构建。CLI 检查在默认的 180 秒后超时，改用 600 秒重试后完成了分发审计。隔离安装的 npm 包和 wheel 均通过歌唱引用及 PCM 往返测试。CLI、VST3 和候选版公开目录中的 15 个模式也通过检查。核对了 sdk-distribution-TCLJdj 的分发文件、日志、19 个草案文件和 16 个候选文件的标识及 SDK 覆盖范围。本次未审计其他系统。

<a id="候補ostfp素材移行修正後の全sdk回帰検証"></a>
## 候选人OSTFP资产转换修正后全部SDK返回验证

在 Windows 的清洁 6d07c3765a97d5c82077c360da16369abffeb5d4 中重建了TypeScript,并与OSTF_TEST_PYTHON一起运行了3个在package.json上注册的测试文件。已有59件。Python 的 Unittest Discovery 已有 49 件。接下来,重建最新的分布,从隔离安装到适应候选方案。

<a id="sdk間の歌唱素材往復でpcm-wavのフレームを照合"></a>
## SDK 之间的歌曲资产 旅行中将 PCM WAV 框架合并

将与歌曲参考相结合的明确束缚资产更新到有效的48kHz、16位PCM WAV。在TypeScript→Python→TypeScript的候选人OSTFP旅行中,使用Python标准波和TypeScript的PCM测试,确认了两个框架的格式和样本值。Windows 对象测试通过了两种语言。对象是测试音响恢复,市场DAW上播放未验证。

<a id="候補ostfpの歌唱データをsdk間で往復"></a>
## 候选人OSTFP的歌曲数据在SDK之间转移

在Windows的TypeScript SDK中存储的候选人OSTFP在Python SDK上下载,并确认了Lyrics·Voice参考和明确的附属资产。在Python中重新编辑和保存曲名,并在TypeScript侧重新阅读曲名、Voice、明确束縛资产和无束縛附件的原始字符。OSTF_TEST_PYTHON 已通过 1 个对象测试。市场主机和音频编码未被验证。

<a id="候補移行で明示束縛したcore素材を解決"></a>
## 候选人转会中明确束缚的Core Asset解决

5.4.0 源的歌曲参考和语音处理测试资产,OSTFP 重复了从草案转向候选人的故障,成为 standalone-resource-unverified。转移时的核心检查,修正了两SDK,以便交付已验证的包装的明确封锁。TypeScript 构建和两种语言的对象测试都通过了 1 个。候选版本的曲名更改和重新阅读后,也可以从束缚中获得资产比特。音频编码和独立主机之间的行程未经验证。

<a id="候補ostfpの歌唱参照と素材保持を再読込で確認"></a>
## 候选人OSTFP的歌曲参考和资产保留重新阅读

5.4.0 通过 6.0 草案将 OSTFP 转换为候选人,并在保存后更改了 Score 的曲名。重新审查了 lyrics 和 Voice 的内容,并将无限制的同名附件 voice.txt 的完整字符串合并。在Windows上,我每个人都进行了TypeScript和Python的现有对象测试,并通过了两次。接下来,我们将检查包括明确连接的歌曲相关资产在内的旅行和不同主机的存储结果。

<a id="歌唱参照とパッケージ素材の境界を明確化"></a>
## 歌曲参考和包装资产的界限清晰

固定 5.4.0 核心图标的 lyricDocument、lyricVoice、vocalProfile 和vocalPerformance 相匹配。它在6.0草案中描述了不间断地连接Core ID和Active Pass的继承规则,并添加了开发者指南的例子,以从候选OSTFP中提取Score并测试。接下来将此组合的保存和重新阅读例子连接到合适测试。

<a id="歌詞歌唱のローカル参照検査を公開"></a>
## lyrics ・歌曲的本地参考检查公布

TypeScript 和 Python 使 Core 5.4.0、6.0.0-draft.1 和 6.0.0 候选人的 Lyrics ・Voice ・VocalPerformance 引用能够在没有 Special Tracks 的情况下进行测试。返回宣言序列的ID和原始工作。TypeScript 构建和两种语言的对象测试都通过了 1 个。接下来,请查看包中的 lyrics asset 参考和外部歌曲数据的界限。

<a id="製品固有のsdk統合を撤去"></a>
## 取消产品独特的SDK集成

从公开资料中删除了专门为Studio的集成规格和导线。专门的接收样品,固定产品扩展检查器,产品二元和私人设置处理分配测试的分裂被删除。共同的OSTF工具合同和匿名VST3路线保持。在 Windows 中使用现有的隔离npm 轮子和匿名 VST3 ,check_installed_sdk_clis.mjs 以 0 结束代码完成。合适的图书馆19分类和固定文件89件也合并了。删除 C++ 产品展示专门测试输入,并将框架界限的共用维克特转移到任何第四个论点。C++ 未进行测试。接下来,我们将继续共同的Lyrics·歌曲参考的检查。

<a id="2026-11-29--製品非依存の配布監査で共通提案apiを検証"></a>
## 2026-11-29 — 产品不依赖的分销审查中检查共同建议API

清洁的 `618cdf9a035ec30fdd777e905f7279ed627a424c` 在Windows x64的Node.js 22.13.1和Python 3.11.9中重建。隔离npm和轮子API产生的扩展要求完全一致,独立VST3回应。与传统的 velocity 提案一致,拒绝不响应操作,CLI、SQLite、Render 和候选人公开计划已通过了 15 项。`sdk-distribution-rU8olV` 与其分配和记录相结合。下面是标准的其他常见功能和非Windows环境的验证。

<a id="2026-11-29--共通提案要求を配布試験に接続"></a>
## 2026-11-29 — 共同提议要求分配考试连接

在独立的VST3分布测试中,我们安装了速度和扩展操作要求,并从TypeScript SDK中产生。如果 Python Wheel 也指定,则要创建、分析和检查相同的扩展要求,并检查发送的字符是否符合。编辑和记录检查进行了。接下来,使用测试模块进行清洁的分配审查。

<a id="2026-11-29--両sdkで共通提案要求を組み立てる"></a>
## 2026-11-29 — 两SDK 共同提出建议。

TypeScript 和 Python 已从交谈的对象和操作中产生共用建议要求,并添加了 API 来检查受益者四个字段。保持操作独特的JSON在原始字段,拒绝未达成协议操作,对象不一致,超大小,额外的密钥,重复密钥。通过了14个TypeScript测试和12个Python测试。兩個SDK所產生的要求完全一致,獨立的Windows VST3返回了未註冊的擴展操作的建議。产品独特的处理和操作独特的输入验证将放在呼叫侧。

<a id="2026-11-29--sdkの公開面と配布検証から製品依存を除去"></a>
## 2026-11-29 — SDK 的公开面和分销验证将取消产品依赖

查看 TypeScript、Python、C++ 和 Rust 的公开页面。没有确认具有 Studio 名称的公开函数或固定 Studio 名称空间的 Core 实施。多功能的生产扩展API保留了呼叫方指定任何名称空间和版本。从 API 参考和共享测试中删除 Studio 独特的名称空间,并将 SDK 兼容表的验证转换为无产品分发审查。产品审计将作为任何集成记录保持。隔离的13个TypeScript、11个Python、无产品二元分销记录和现有任何产品分销记录的连接已经通过。

共同提议转移的C++试验中,保持了每个现有提议的IID。建立了独立的Windows测试工具,并获得了相同的常见IID的传统速度提议和未注册的测试扩展操作,并确认拒绝不响应操作。隔离分配物的CLI测试已通过。实际产品共享运输的相互操作未被验证。

<a id="2026-11-29--汎用sdkの開発方針と拡張交渉を確認"></a>
## 2026-11-29 — 确认多用SDK的开发政策和扩展谈判

AGENTS.md 和开发计划反映了 SDK 的目标使用前、Studio 产生的多功能操作优先事项、产品独特处理分离、初始发布条件。目前的推荐检查、限制编辑和保存将与产品选择算法分开,Windows模块和默认预定设置依赖于任何分配测试。VST3的现有建议路线使用操作性IID,并在草案中列出了添加共享运输的政策。未登记操作到核心,相互互相应的扩展操作、必备功能和只一方提供的操作都以共同的维克特合并。已有 13 个 TypeScript 和 11 个 Python 隔离。接下来,保持现有操作,同时尝试共享转移,并将整个标准SDK的实施进行平行。

<a id="2026-11-29--studio本体で外部sdk作成の候補を開く"></a>
## 2026-11-29 — 在工作室中打开外部SDK创建的候选人

Windows 版 Studio(SHA-256 ) `be74c79e3c4f655c8206dcc79170a09c0dcb37483e0def933b3145f3e6337b2d`)在隔离SDK生成的单一6.0候选人和候选人OSTFP,SDK改名的候选人OSTFP开启启启动考试通过。更改后候选人 ZIP(SHA-256 `29f7c9b722853c030e39198424cb33e56c7735ec17e0aba6205dd7240ce490c7`)持有2個資產和1個歷史,在Studio開放的前後工作相匹配。固定 5.4 时间线考试也通过了。由 Studio 本部编辑的候选人保存未经验证。

<a id="2026-11-29--studio実製品3種を同じ配布監査で検証"></a>
## 2026-11-29 — Studio 实质产品 3 种 同一分销审查

在第一次审查中,平行建筑更新了Studio的Note Split,并发现了输入黑客的不一致性,并停止了它。将二元固定在分配外的工作文件夹上,清洁 `f1da73fa06e4c06fe2461918ae0e55c22b456084` 然后再执行了。`sdk-distribution-I3XtxU` 在Scale Editor的状态恢复、Velocity Shaper的外语旅行、Note Split的保存、重新阅读、竞争和Undo的验证,并以单独的命令将15个公开方案和分配物合并。SDK的响应范围也记录了实际产品3模块的黑客。该工作室的现有概述阅读测试和Note Split的单一核心OSTFP 1.4磁盘旅行测试也通过了。Studio本体的候选编辑保存和第三方DAW的相互流动未经验证。

<a id="2026-11-29--studio製note-splitの提案を確定再読込undo"></a>
## 2026-11-29 — Studio 制作的 Notes Split 的提议确认、重新阅读、Undo

交付CLI审计 `OSTF_STUDIO_NOTE_SPLIT_MODULE` 添加了。Windows 独立流量获得的实际产品使用 2 个笔记,每个 4 个发音,在隔离的 TypeScript 和 Python SDK 中保存 5.4 和 6.0 候选人的 OSTFP 并互相重新阅读。与候选人的Score byte,笔记的位置和速度,非选择的笔记相结合,拒绝在SQLite的旧选择和竞争,保持不同的项目,并在Undo后重新连接确认了原来的ZIP的完整一致性。通过 Studio 本体和第三方 DAW 的旅行未经验证。接下来,将实际产品3模块的测试总结为清洁分销审查。

<a id="2026-11-29--note-splitterの確定競合undoを独立ホストで検証"></a>
## 2026-11-29 — Note Splitter 确认、竞争、Undo 以独立主机验证

從公開IID獲得的試驗VST3分配提案,在選擇時改訂和主機預訂ID上進行了檢查。在现有SQLite检查点API中保留了候选人的OSTFP,并拒绝基于相同修正的竞争和旧选项的重复使用。保留了不同的项目的名称空间,然后关闭SQLite后重新打开,以确保与ZIP原始完全一致。产品DAW和Studio本体的Undo保存路线未被验证。

由 Studio 制作的 Note Split 的现有 Windows 模块(SHA-256 ) `9530fdfe4e641b62ecec5c7be6857edcd66fa45eb03223f7828ea694eb59dabd`他们在独立的流程中发现。公开提案的2个笔记,每个4个发音都经过了两种语言的隔离SDK测试。接下来,该产品提议也将通过候选人OSTFP的确认、重新阅读、Undo考试。

<a id="2026-11-29--公開vst3のnote-splitter提案をostfpに保存"></a>
## 2026-11-29 — 将 VST3 的 Notes Splitter 提议保存到 OSTFP

由独立的Windows Prolov从VST3考试中获得的公开IID分配提议,在隔离的TypeScript和Python SDK中存储到5.4和6.0候选人的OSTFP。在相互重新阅读中,Score的完整字符一致,分配后Note ID、时间、速度、空点提议的Note和选外的Note保持,候选OSTFP的插件状态保持。接下来,我们将继续通过主机的修订和Undo连接公开建议的确认路径,并在实际产品模块中进行验证。

<a id="2026-11-29--note-splitterの公開vst3試作iid"></a>
## 2026-11-29 — Note Splitter 的 VST3 试用 IID

在工作室中使用SDK的Note分割建议测试开始,所以随意 `split-notes` 在公开VST3的试用IID添加。实施了C++的公开界面和主助,并建立了Windows的测试VST3和独立流程。通常的VST3类被排除,从测试工具中获得的建议与隔离TypeScript和Python SDK的现有分子相匹配。采用到实际产品和由公开IID获得的建议编辑确认和保存之路未经过验证。

<a id="2026-11-29--lf版規範文書を含む配布監査完走"></a>
## 2026-11-29 — LF版规格文件的分发审查完成

Windows x64 的 Node.js 22.13.1 和 Python 3.11.9 清洁 `7baff02fd942b84adc5520a5c1b823915ba812f0` 然后再进行分配审查。`sdk-distribution-2GGbqT` npm、wheel、CLI、SQLite 和 Render 方案已经过验证,并将 15 个候选方案和 6 个标准源文件合并。相包的标准源与原创委员会的Git blob完全一致。在此运行中使用的OSTF Tools是测试输入。

<a id="2026-11-29--規範文書付き配布監査と改行の再現性"></a>
## 2026-11-29 — 標準文件與分配檢查及改變的重複性

清洁的 `6a2a6ab433fd6bdce2c9680786113c8264127a3d` 使用 Windows x64 的 Node.js 24.19.0 和 Python 3.13.9 `sdk-distribution-TeARVU` 审查已经完成了。實產品Scale Editor的設定恢復,Velocity Shaper的外語旅行,公開15個計劃的編輯,同包標準來源的黑客傳播通過。随后,解决了工作树的CRLF产生的差异,并将标准源分发到LF。播放的 6 个文件与同一组文件完全相匹配,15 个图表可以编译。改造统一后分布式的重新审查和Windows以外的环境未进行。

<a id="2026-11-29--公開候補の規範文書を配布目録に束縛"></a>
## 2026-11-29 — 将公开候选人的标准文件绑在分发目录中

在目录版本2中,候选人规则4文件、转会簿和CC0许可证在原来的相对通道上记录,使其能够匹配长度和SHA-256。15 确认了计划的离线编辑,旧目录的验证,从候选文件列表中删除和同长度的修改拒绝。接下来,将以新目录重新进行分配审计,并继续确认正式发布所需的文件单式。

<a id="2026-11-29--公開候補目録に版結合と継承元zipを固定"></a>
## 2026-11-29 — 公开候选人目录中将版合并与继承人ZIP固定

此分類上一篇: Core、Manifest Score 與固定 5.4 ZIP 版本、長度、SHA-256 相結合所有 16 名重新生成的会员的识别信息已被审查,符合 JVPL03 ,15 个图表可以在线编译。分别修改目录版、Score版本连接和继承人ZIP黑客的对立输入被拒绝。还检查了旧记录。下面是可以跟踪标准文档版本的候选文件,并在Windows以外进行分发验证。

<a id="2026-11-29--公開配置コンパイル込みの低バージョン配布監査"></a>
## 2026-11-29 — 公共配置编辑包含的低版本分布审查

Windows x64 的 Node.js 22.13.1 和 Python 3.11.9 清洁 `cd696ceebc773ad7d8ce96bc683c0132bb35a7c2` 然后再进行分配审查。`sdk-distribution-JVPL03` 在 npm、wheel、CLI、SQLite、Render 草案和候选人的合适性测试中,公开配置的 CLI 报告了 15 个计划的编译。以另一个命令重新查看分布物・Log Schema的识别信息。发展宪章添加了候选人版、标准优先关系、转会记录和验证范围的参考顺序。接下来,将候选人的版本和标准文本固定到分销目录中,并继续在Windows以外的分销验证。

<a id="2026-11-29--nodejs-22で公開配置の単独コンパイルを確実に実行"></a>
## 2026-11-29 — 在 Node.js 22 中安全运行公开配置的单个编辑

Node.js 22.13.1 中的 `import.meta.main` 由于未定义,上次审计的公开配置CLI单独没有进行编辑。修正了输入点评估,并确保分配审计中,CLI报告了编辑件数。上次的 `Xfoc5I` 在修正后的CLI上从Node.js 22.13.1和24.19.0的公开配置编译离线,并确认了15个图表。在 Node.js 22.13.1 中,因缺乏论点而被确认失败。

<a id="2026-11-29--nodejs-22とpython-311で配布監査完走"></a>
## 2026-11-29 — Node.js 22 和 Python 3.11 的分布审查完成

清洁的 `bf737d5220d30da5c7d584f70be34ed566f9e433` 从那时起,在Windows x64的Node.js 22.13.1、Python 3.11.9中重建npm和wheel,隔离CLI、OSTF Tools的测试输入、SQLite、Render、草案和候选方案的审查完成。`sdk-distribution-Xfoc5I` 与其分配和Log的Hash相结合。使用新轮子的Python测试48行,并通过了Unicode 15.0正式NFC和NFD正规化维克特19.074行。在此分布审计中,没有实行原始VST3。接下来,我们将继续对Windows以外的分布验证,并确认官方版本的规则文本和识别符。

<a id="2026-11-29--python-311でunicode-15のzipパスを検査"></a>
## 2026-11-29 — 使用 Python 3.11 测试 Unicode 15 的 ZIP 通道

重新审查经过Render项目后,由于Python 3.11包含Unicode 14而停止了非ASCII名称输入的草案计划审计。在 Unicode 15 中添加的 10 个字符的连接类,保持了 UTF-8 旗帜、NFC 和小字符的冲突判断。在Python 3.11.9中,我完成了一次回归测试,并与Python 3.13.9的定义和比较密钥和3,004输入相匹配。接下来的修正后创建轮子,并重新执行整个分配审计。

<a id="2026-11-29--配布監査のrender試験からソースローダー依存を除去"></a>
## 2026-11-29 — 从分布审计的Render测试中取消源载器依赖

在 Node.js 22.13.1 和 Python 3.11.9 中重建了 npm 轮子,并通过了 CLI、工具编辑和 SQLite 工程。由于Render测试启动并停止了Node.js 24的源载器,所以分布审查修复了将隔离安装的JavaScript直接下载。修正后的Render对象考试在同一轮时间通过。接下来,我们将以清洁的委托重新执行整个分配审计。

<a id="2026-11-29--windows-x64で最低版に近い配布実行を検証"></a>
## 2026-11-29 — 在 Windows x64 中检查最小版本附近的分布运行

Node.js 22.13.1 和 Python 3.11.9 的组合也完成了两种语言的 CLI 测试。确认了 velocity 编辑和 Notes Splitter 的相互重新阅读。

正式的Node.js 22.0.0 和 22.13.1 与分布式 SHA-256 相匹配,Python 3.11.9 的集成分布也发行。使用现有审计的隔离npm,在Node.js 22.0.0上完成了Validator Converter、候选人的参考诊断、保存、转移和恢复的CLI考试。Python 3.11.9 已安装的轮子离线,与 Node.js 22.13.1 交换检查点,从完全一致的重新传输,SQLite 转移,竞争,保存回应损失的恢复经过。这次考试使用了现有分配。在每个环境中,重建和Windows以外的分布测试将留下。

<a id="2026-11-29--ランタイム条件とsqliteの追加実測"></a>
## 2026-11-29 — 运行时间条件和SQLite的额外实验

在兼容性记录测试中,我们将SDK的版本和运行时间条件与npm和Python包定义相匹配。在 Node.js 22 系列中将 SQLite 适配器用于标准启动的条件添加到 API 参考文献中。在 Node.js 24.22.3 和 Python 3.13.9 重新执行现有隔离分配的检查点测试,并通过了完全一致的重传、SQLite 转移、竞争和保存回应损失的恢复。在 Node.js 22 和 Python 3.11 中,分布和运行仍在受验证。

<a id="2026-11-29--sdk対応範囲と配布監査を直接照合"></a>
## 2026-11-29 — SDK 接收范围和分配审计直接

成果检测器 `--scope sdk/SCOPE.json` 添加了。现有的 `sdk-distribution-OJG6jU` 相比之下,记录的源委员会、运行时间、候选人公开计划和Studio实品的测试证据都合并了。在对比考试中,他们分别拒绝了兰时间、候选人Manifest版和源委员会的不同意见。接下来,将验证的组合放入正式版本的响应环境和操作范围。

<a id="2026-11-29--sdkの機械可読な対応範囲を候補版に照合"></a>
## 2026-11-29 — SDK的机械可读的响应范围适用于候选版

`sdk/SCOPE.json` 在Windows x64的建筑隔离安装经验,验证运行时间,Core 6.0.0和Manifest 2.0.0版本的结合,候选人的验证对象操作记录。在合适性图书的测试中,将记录的候选版本转换图书和TypeScript SDK的版本与包定义相匹配。正式标准的发行、SDK的响应声明和其他环境将继续单独确认。

<a id="2026-11-29--実製品を含む配布一式の監査"></a>
## 2026-11-29 — 包括真实产品在内的分配单式审查

`07fa1f02f57e9d8cfd59c7a84dc422766d3949ca` 清洁的工作树。 `sdk-distribution-OJG6jU` 审查已经完成了。Scale 编辑器的非默认设置恢复和 Velocity Shaper 的候选OSTFP 相互重新阅读通过了隔离npm 轮子。在不同的命令中,将CLI日志、分配物、草案和候选方案、候选考试日志和Studio入口的识别信息结合起来。在合成数据的对抗测试中,拒绝了相同长度的记录更改和实际产品记录的缺乏。接下来,正式版的规则本文、版本识别器和SDK表示响应的操作将与确认的证据相匹配。

<a id="2026-11-29--配布cliログとネイティブ試験入力の識別"></a>
## 2026-11-29 — 分布的CLI日志和原生考试输入的识别

分布审计安装了CLI的日志和其黑客。如果要进行VST3的随机测试,则先行测试模块和实际产品模块的长度与执行后进行黑暗。结果物验证器应对记录和指定测试输入的作用。Node 编辑和现有 `sdk-distribution-jB3RIO` 检查已经通过了。接下来,将新的审计结果与实际产品日志和识别信息相结合。

<a id="2026-11-29--実製品の非既定設定を復元"></a>
## 2026-11-29 — 恢复真实产品未定设置

在 Studio Scale Editor Windows Synth 测试中,已将已获得的默认组件状态的窗口宽度从 1120 转换为 1320。实际产品接受设置并将重新输出状态存储在OSTFP,并从另一个重新阅读的过程中重新应用候选OSTFP。重新获取的设置与原来的存储字符相匹配,代码的公开建议也相匹配。控制器的状态、其他设置、产品DAW的配置恢复未被验证。

<a id="2026-11-29--scale-editorの実製品コンポーネント状態を再適用"></a>
## 2026-11-29 — 重新应用 Scale Editor 的实际产品组件状态

Windows 验证流程 `--capture-state` 添加了。指定班级 `IComponent::getState` 获得高达65,536位元,并使用从Studio Scale Editor获得的默认状态为 5.4 和 6.0 候选人的 OSTFP 的资产绑定。從OSTFP重新閱讀的候選人狀態到不同過程的同一班級 `setState` 交付后,同一状态获得的代码的公开提案一致。两种语言的SDK也确认了Score和Production文件和状态资产的一致性。除了默认值之外的设置,控制器侧状态,产品DAW的恢复未被验证。接下来,检查可区分的默认值和设置的恢复。

<a id="2026-11-29--scale-editor構成を伴うostfpの編集保存"></a>
## 2026-11-29 — 保存 OSTFP 的编辑与 Scale Editor 配置

Windows Synth 版本 Scale Editor 的已知 IID 所获得的实际产品提议已确定为 5.4 和 6.0 候选人 OSTFP 与 Production Session 的两种语言隔离SDK。重新阅读后得分,生产文件,连接状态字符,并确认工具和音源的顺序,维帕斯,不使用时政策,竞争拒绝和Undo。组成状态使用不透明的字符串进行维持测试。接下来,从实际产品中获取的状态,分别检查设置恢复和恢复后公开建议。

<a id="2026-11-29--実製品scale提案を両言語の隔離sdkで比較"></a>
## 2026-11-29 — 實際產品Scale提案與兩種語言隔離SDK比較

已安装的CLI的任何Studio产品测试扩展。从实际产品中获得的相同的Scale建议,分离TypeScript和Python的固定 5.4 和 6.0 候选人的OSTFP 分别确定。兩個SDK重新加載的Score在比特單位上一致,拒絕競爭,並確認在Undo完全恢復原始ZIP。成果先行。 `sdk-distribution-jB3RIO` 我重新利用了它。接下来,在Scale Editor的Production Session配置的候选OSTFP中,确定的Score和工具设置都符合。工作室 `467a6cc064dca7b0689eb607cf27f28e86b9e7f9` 因此,6.0候选人使用阅读专门的概述显示,所以Studio 和第三方DAW 的编辑保存和重新阅读的实际产品测试需要相应的建筑。

<a id="2026-11-29--配布一式の再検証とstudio製scale-editorの公開契約"></a>
## 2026-11-29 — 分布式重新验证和Studio Scale Editor的公开合同

`3b02c192b2e4a087a66a5828381ad76022abfd74` 在清洁的工作树,使用TypeScript 5.9.3和Python 3.13.9重新检查隔离npm 轮子。第一次安装的CLI项目在180秒内结束,下项目的最高限度转换为600秒的重试成功。`sdk-distribution-jB3RIO/verification.json` 与分配物、计划、候选日志、工作室考试输入的识别信息相结合。固定 0.7 检查点的外语交换、SQLite 转换、竞争和回应损失恢复也重新确认。

在使用相同的隔离分配的单独运行中,我们在主机中发现了具有公开IID的Studio Scale Editor的Windows Synth版本,并在TypeScript SDK中确定了主机创建代码的建议。5.4 和 6.0 候选人从单个Score 和OSTFP 重新下载的Score 的比特一致,拒绝旧编辑,Undo 确认 ZIP 原始恢复。工作室 `tools/check_scale_sdk.py` 但是,同一产品模块在Python参考主机上进行了测试,并通过了Core 5.4/OSTFP 1.4的建议、确认、重新阅读和原始恢复。产品模块SHA-256 `79db8c4e6827157423d0dc18a5fb16ff7803ec2759897e18f48bfd3d3dcf85e3`是的。Studio 應用程式與第三方 DAW 的相互重新儲存,並且在候選人中恢復工具配置未被檢查。接下来,将相同的产品建议与候选人OSTFP进行比较,并在Python的隔离分配中确定。

<a id="2026-11-29--distributed-sessionのホスト適合条件を明文化"></a>
## 2026-11-29 — 分布式会议的主持人符合条件

合适性本文中分开独立历史、持久化、认证、手表、交货,并列出由主机授权的 ID、手表安卡和实时同步和认证的验证条件。API 参考添加了重新打开和重新发送,如果保存结果不明。合适性记录的19系列和固定89名成员的检查通过了。运行代码没有改变。接下来,将产品边界的剩余条件和标准和分发SDK的发行条件相匹配。

<a id="2026-11-29--sqlite保存応答喪失後の固定07復旧"></a>
## 2026-11-29 — SQLite 保存回复损失后固定 0.7 恢复

隔离分布的TypeScript和Python两者在SQLite事件输入后立即保存回复和即时重新加载失去情况模拟,SDK `unknown` 我确认要回来。在另一方的SDK上打开DB,并重新发送相同的事件时,修正2的确认状态和共用维克特的字符串保持,并被视为重新发送。对象的分配考试单元和记录检查通过。产品内部的恢复和OS的强制停止、停电未被验证。

<a id="2026-11-29--sqliteチェックポイントの異言語プロセス間競合"></a>
## 2026-11-29 — SQLite 检查点的外语过程之间的竞争

隔离分布的TypeScript和Python SDK从不同的过程连接到相同的SQLite DB,两者在阅读修改1后与相同的保存候选人竞争。保守只有一个成功,对手回归了竞争。最终修正为2 ,保存工作符合确认记录。分配审查中包含的对象考试单独进行。产品主机、故障发生时的回归、时钟同步、通信交付是另一个验证。

<a id="2026-11-29--配布sdk間でsqliteの固定07チェックポイントを再開"></a>
## 2026-11-29 — 在分布SDK之间重新启动SQLite的固定0.7 点检查

以分离分布的TypeScript SDK准备到SQLite DB,保存固定状态0.7,关闭连接,在Python SDK中打开相同的DB,确认事件。通过 TypeScript 重新打开,确认与常见维克特完全兼容,旧保存修复拒绝更新,重发时修复和维持字符串。分布审查的对象考试单元和合适性记录检查进行了。这次使用的是连续连接到相同的本地DB,产品主机、认证、同步时钟、网络交付和同时访问时的耐受性未被验证。

<a id="2026-11-29--固定07チェックポイントの配布sdk間交換"></a>
## 2026-11-29 — 固定 0.7 检查点分配 SDK 间交换

在隔离安装的两个SDK,阅读了互相保存的准备检查点,并确定了相同的固定0.7事件。预备记录1748位和确认后2312位都与共用维克特相匹配,并确认Python的确认记录在TypeScript中重新阅读、重新发送,并且没有额外写入。将考试纳入分配审计中。额外的考试单元和记录检查已经进行,补充后分配审查的全部重新执行尚未进行。接下来,将真正的主持人保存路径和时钟和通信的适当范围相匹配。

<a id="2026-11-29--固定07の独立履歴と共通チェックポイントを検証"></a>
## 2026-11-29 — 固定 0.7 的独立历史和共同检查点的验证

与分离分布的TypeScript、Python SDK,已输入固定0.7的准备文件和4个事件的独立历史API。同一停止状态、修正4、最终Visit引出,不接受同一拜特的重发,拒绝了破坏顺序的历史。接收的事件和准备的文件的完整工作。除了草案计划审查之外,在两SDK中进行了共通检查点的保存工作和损坏拒绝的来源测试。接下来是分配SDK之间直接交换保存检查点的考试。

<a id="2026-11-29--固定distributed-session-07のイベント保全"></a>
## 2026-11-29 — 固定分布式 Session 0.7 的事件保存

固定 0.7 重新发布的开始、分配变更、签证变更和停止的四种,分别记录在一个 5.4 分布式测试 ZIP。隔离安装的TypeScript、Python SDK的草案计划审查,所有4种预测试 `draft-companion-unsupported` 返回,确认评论提取物保留了事件文件和每个元ZIP的完整字符。收集和保存的历史和正在进行的状态转移是此验证范围之外。接下来,将分布范围和固定版本的独立生命周期测试与合适性记录相匹配。

<a id="2026-11-29--固定distributed-session-07の変換拒否と原本保全"></a>
## 2026-11-29 — 固定分布式会议 0.7 的转换拒绝和原始保存

由候选人明确向 5.4 投影的固定 0.7 已准备的文档在隔离安装的 TypeScript 和 Python SDK 中进行了测试。5.4 从草案到草案的沉默转移 `draft-companion-unsupported` 返回文档通道,作者拒绝转换。评论的提取保留了文件和ZIP原始的完整字母,并拒绝指定超过一个字母的最高限度。候选人斯基马审查已通过。接下来,我们将检查固定 0.7 的运行中事件系列分别保存的路径和响应范围。

<a id="2026-11-29--役割別の変換診断と配布試験を対応付け"></a>
## 2026-11-29 — 角色不同转型诊断和分配测试

合适的笔记本 `companionDiagnosticEvidence` 在固定 5.4 的预检查和从候选人到 5.4 的逆投射确认的诊断注册。以隔离安装的TypeScript、Python SDK重新执行候选方案审查,并确认为什么阻止Generation、Reproducibility、Prepared Session的逆投影以及每个会员护照。固定 0.7 文件到草案未回应的诊断将留下专门的角色分配测试。下面是固定 0.7 的转换拒绝和历史保存的确认。

<a id="2026-11-29--付属文書の変換診断とrust証拠診断の整合"></a>
## 2026-11-29 — 附件的转型诊断和Rust证据诊断的集成

转换合同的角色不同转换阻碍的原因和Writer的诊断。Rust的候选人Package Evidence区分了结构欺诈和现实Manifest的对象不一致,后者 `SDK.STALE_ARTIFACT` 要做。Windows Rust 1.85.1 已通过 18 个单一和 1 个共享集成测试,其中包括有效和旧的证据。TypeScript 和 Python 的转换 API 没有改变。接下来将与版和诊断表相匹配的分布测试的证据连接到书簿中。

<a id="2026-11-29--60候補のアクティブ付属文書を継承規則に対応付け"></a>
## 2026-11-29 — 6.0 候选人的活跃附件符合继承规则

他分别列出了6个角色,并列出了固定5.4系列、候选人的家庭版、重新绑定和历史保留的条件。符合性图书工具将表的角色和版本与转换图书相匹配。19系列、固定89名成员、草案带19个文件和65个文件之间的参考测试经过。由于 SDK 的代码和图表的值没有改变,分布测试将参见现有证据。下面是角色转换失败和诊断的反应表。

<a id="2026-11-29--60候補の規範適用順を明文化"></a>
## 2026-11-29 — 6.0 候选人的标准适用顺序 明文化

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` 其中,从版本连接中选择规则的程序,固定 5.4 和候选差异的优先关系,撤回的草案差异,结构与意义的相匹配,转换时重新连接,候选URL与同包依赖的处理。D6-106 被更新为开发招聘判决。合适性簿的19系列、固定89名成员的检查和差异检查经过。由于文件变更,分发的SDK考试没有重新进行。接下来将附件文件的活跃版本和继承条款列入一表。

<a id="2026-11-29--typescriptpythonの隔離配布監査を再実行"></a>
## 2026-11-29 — 重新启动 TypeScript 和 Python 的隔离分布审查

清洁的 `cab2ce2` 使用Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3。當地npm輪的生成和隔離設置,兩個SDK的CLI,OSTF工具的JSON幻想,轉移和恢復,草案18和候選15計劃,公開預算配置,工作室接收檢查通過。审计记录是 `artifacts/sdk-distribution-dkUdZW/verification.json`是的。与产品版Studio 或第三方DAW 的旅行不包括在此重新运行中。接下来确定了规范本文的采纳和正式宣布操作的其他验证范围。

<a id="2026-11-29--候補スキーマ再監査とrust適合性台帳"></a>
## 2026-11-29 — 候选人计划重新审查和Rust合适性记录

候选人15计划和公开预定配置16文件播放,在Node 24.19.0和本地AJV 2020中从固定5.4的差异,公开预定ID参考,TypeScript候选人Reader进行测试。Python Lancers 无法使用,而在本次候选人审查中,Python 路径尚未实施。在Rust 1.85.1中,单独通过了18件和全部集成10件,并将对象操作和测试的位置添加到合适性记录中。接下来,通过包括Python在内的分布路径重新验证,更新标准采用的残留条件。

<a id="2026-11-29--rust-sdkの調性読取とリリース条件再点検"></a>
## 2026-11-29 — Rust SDK 的兼容阅读和发布条件重新检查

固定 5.4 核心 `key`・`keyChange` 根据定义,保持初步的调整和调整变化,主音的写作,未注册的模式名称,不调整和未指定的区别。Windows Rust 1.85.1 已通过 18 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。确认公开政策的残条件,正式识别和标准本文的确认,应对声明整体的适当性,对所涉及环境的分配验证继续必要。接下来,更新合适性记录和候选方案的确认。

<a id="2026-11-29--rust-sdkのspecial-tracks-id衝突とボーカル値域"></a>
## 2026-11-29 — Rust SDK 的 Special Tracks ID 碰撞和语音值范围

Python SDK 的 Special Tracks 参考测试,并检查 Harmony、MIDI、Take Group 等概述未投影声明和 Special Tracks ID 的冲突。按语音管的补充、单位和参数、有限值和正规化值范围以及Technique Breath Event的强度进行测试。Windows Rust 1.85.1 已通过 17 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。下面是剩下的Core参考验证和发布条件的重新检查。

<a id="2026-11-29--rust-sdkのspecial-tracksとchorusメンバー照合"></a>
## 2026-11-29 — Rust SDK 的 Special Tracks 和 Horus 會員連結

固定 5.4 `ostf-special-tracks-1.0.schema.json` 按照《特殊轨道》章节,将Lyrics、Vocal、Chorus的概述返回宣言顺序。lyrics 文档和语音属性,语音响应的核心跟踪,同一语音的语音声明重复,Chorus 成员检查是否指的是相同的个人资料的语音声明。Windows Rust 1.85.1 通过了 17 个单一和 1 个 TypeScript 生成候选人的 ZIP 集成。与未投影的核心区域的ID冲突,所有方案项目,语音值范围是下一个项目。

<a id="2026-11-29--rust-sdkのボーカルイベント時刻とカーブ範囲"></a>
## 2026-11-29 — Rust SDK 的语音事件时间和卡布范围

符合固定 5.4 全网路手册的语音时间规则,拒绝对相同的音频、剪辑、启动点的 phoneme 事件进行无序的混合和顺序值的重复。事件的绝对起点、Clip终端、卡布点的单调增加、Pitch Curve点的对象笔记门内(半开放间隔)合并。Windows Rust 1.85.1 已通过 17 个单一和 1 个候选 ZIP 集成。下面是Chorus成员参考和语音参数的含义限制。

<a id="2026-11-29--rust-sdkのボーカルカーブとイベント参照"></a>
## 2026-11-29 — Rust SDK 的语音卡和事件查看

符合固定 5.4 核心方案和全网路手册的语音所有权规则,在剪辑中的语音重复、字体和事件的ID、语音所有权笔记的明确参考、Pitch Curve 的字符笔记和Phoneme Event 的字符文件属性。TypeScript 生成候选人 ZIP 添加了 Pitch Curve 和 Phoneme Event。Windows Rust 1.85.1 已有 16 个单一和 1 个集成。下面是相同的字符串的phoneme事件顺序, 圆圈范围, 参见Chorus成员。

<a id="2026-11-29--rust-sdkのvocal-performance所有参照と歌詞付き候補zip"></a>
## 2026-11-29 — Rust SDK 的 Vocal Performance 所有权参考和 lyrics 与 ZIP 候选人

固定 5.4 `vocalPerformance` 根据定义,性能的声音属于剪辑的跟踪,显示笔记列表只包含相同剪辑的笔记,并检查所有相同的声音的局部Alignment。他用TypeScript SDK创建和阅读了包括Lyrics、Voice、Alignment、Vocal Performance在内的候选ZIP,并与Rust同步。Windows Rust 1.85.1 已有 15 个单一和 1 个集成。下面是语音卡布事件的参考和Chorus成员组成。

<a id="2026-11-29--rust-sdkの歌詞内部とvoiceの参照検査"></a>
## 2026-11-29 — Rust SDK 的 Lyrics 内部和语音的参考测试

固定 5.4 `lyricPhrase`、`lyricUnit`、`lyricAlignment`、`lyricVoice` 根据定义,将列入 lyrics 中的参考先、Note Track 链接、Alignment 中的 Lyrics 文档和 Track 属性。无语指定的Alignment 会确认存在。Windows Rust 1.85.1 已通过 15 个单件和 1 个候选 ZIP 返回考试。lyrics 链接的正确例子在单一考试中确认。下面是Lyrics的候选人ZIP,Vocal Performance的参考和未符合的核心区域的测试。

<a id="2026-11-29--rust-sdkの主歌詞文書参照と歌詞素材id"></a>
## 2026-11-29 — Rust SDK 的主 lyrics 文档参考和 lyrics ・ asset ID

固定 5.4 `schema/ostf-5.4.0.schema.json` 与Python SDK的Song参考,`primaryLyricDocumentId` 查看 lyrics 文档的指示,并返回概述。lyrics 文件、句子、单位、Alignment、Voice 和 Asset 声明的 ID 添加到现有 Core 概述的 ID 索引中。在 Windows Rust 1.85.1 中,有 15 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。下面解决了 lyrics 内部的链接和参考到 Notes Track。

<a id="2026-11-29--rust-sdkのscore主要idとメロディートラック参照"></a>
## 2026-11-29 — Rust SDK 的Score 主要 ID 和 Melody Track 查看

符合固定 5.4 Core ID 规则和 Python SDK 的 Song 参考测试,拒绝跟踪、剪辑、笔记、音频插槽 部分之间的 ID 冲突。主旋律和旋律列表的跟踪,列表中的重复,主旋律列表中的属性也被检查并作为总结返回。Windows Rust 1.85.1 通过了 15 个单元和 1 个 TypeScript 生成候选人 ZIP 的集成。接下来,请查看 lyrics 文档参考和其他不包含在概述中的 Core ID 区域。

<a id="2026-11-29--rust-sdkのクリップ表示とノートid照合"></a>
## 2026-11-29 — Rust SDK 的 clip 显示和 note ID 相匹配

在 Score 概述中,返回 clip 的任何显示名称和有效状态。固定 5.4 `docs/COMPLETE_MANUAL.md` 按照Core ID的规则,每个读者的 clip ID 和 note ID 都会在整个Score 中相匹配。在 Windows Rust 1.85.1 中,有 15 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。包括其他类型的ID在内的整个文件的检查是下一个工作。

<a id="2026-11-29--rust-sdkのscoreノート概要"></a>
## 2026-11-29 — Rust SDK 的 Score Note 概述

5.4 和 6.0 候选人的评分概述,将笔记的剪辑相对位置、绝对位置、长度、Pitch 或Sound Slot、Vesity 或有效状态。剪辑开始前的笔记,如果绝对位置不负。Sound Slot 声明索引,未解决的笔记参考将返回诊断。在 Windows Rust 1.85.1 中,已有15个单一和1个TypeScript生成候选人的ZIP集成测试。下面是剪辑的显示名称和有效状态,以及笔记 ID 的含义检查。笔记编辑和整个Score的兼容性验证是不同的工作。

<a id="2026-11-29--rust-sdkのscore概要に拍子とsectionを追加"></a>
## 2026-11-29 — 将 Time Signature 和 Section 添加到 Rust SDK 的 Score 概述中

符合 C++ 参考概述的相应点,获得 time signature 列、拍集、Section、任何曲长和 bar 原点。time signature 的时间、分数、拍集组总和Section ID 区域进行检查。在 Windows Rust 1.85.1 中,已有15个单一和1个TypeScript生成候选人的ZIP集成测试。接下来是阅读个别笔记和Sound Slot参考。

<a id="2026-11-29--rust-sdkの参照用score概要"></a>
## 2026-11-29 — Rust SDK 的参考Score概述

查看 Studio 协作的 C++ 参考概述,并从 5.4 和 6.0 候选人的单个分数和验证的 OSTFP 获取标题、PPQ、速度列、轨道、剪辑区和笔记数量。在候选人ZIP路线上,Manifest和Score的版本也相匹配。在 Windows Rust 1.85.1 中,已有15个单一和1个TypeScript生成候选人的ZIP集成测试。time signature、Section、Note 内容和参考整合性测试是下一个工作。

<a id="2026-11-29--rust-sdkのprepared-session演奏位置api"></a>
## 2026-11-29 — Rust SDK 的 Prepared Session 播放位置 API

Python SDK 的 Prepared Session 验证结果,并将验证的 Visit 返回播放顺序 `candidate_prepared_route` 添加了。返回每个Visit的起始源,累积播放,长度和Snapshot的标准Visit的序列位置。在 Windows Rust 1.85.1 中,有 14 个单件和 1 个不同源序和播放序的 TypeScript 生成候选人 ZIP 集成测试。接下来,我们将审查Rust的Score阅读和意义验证的响应表,并根据Studio使用优先级的范围扩展。

<a id="2026-11-29--rust-sdkのprepared-session有限演奏プラン検証"></a>
## 2026-11-29 — Rust SDK 的 Prepared Session Limited 播放计划验证

Python SDK 使用 `_ordered_finite_visits` 和 `_visit_source_ranges` 参见,并与Visit ID连续的ordinal、明确区域或Section参见、Visit内区域重复、累积播放技巧的顶限。如果需要,则单次索引。在 Windows Rust 1.85.1 中,有 14 个单一和 1 个 TypeScript SDK 生成候选人 ZIP 集成。Section 路径和上限超越单独确认。播放位置的公开API和整个Score的含义验证仍然存在。

<a id="2026-11-29--rust-sdkのprepared-session参加者とトラック割当"></a>
## 2026-11-29 — Rust SDK 的 Prepared Session 參與者與 track 分配

Prepared Session 候选人名单与 5.4 继承Score 的 track ID 相匹配。如果有參與者表,請檢查會議授權者的存在、參與者 ID 的一致性、規則的類型、參與者內分配重複和未定義的 track。在 Windows Rust 1.85.1 中,有 14 个单一的 ZIP 和 1 个 TypeScript SDK 生成的集成测试。整合考试包括实际的 track 比例。下面是有限播放计划的Visit顺序、区域参考、播放技巧的验证。

<a id="2026-11-29--typescript生成候補zipとrust-sdkの相互運用"></a>
## 2026-11-29 — TypeScript 生成候选人 ZIP 和 Rust SDK 的相互操作

通过 TypeScript SDK 的创建、附加和转移 API,我们创建了配备分布式会议和Generation Reproducibility 包装证据的候选 ZIP。TypeScript 候选人在 Reader 中进行测试,并在 Rust 中确认了原始 ZIP 的完整保留,有 3 个角色的存在,得分、Visit 参考和证据的对象Manifest。Windows Rust 1.85.1 共通过了 13 个单一和 1 个相互操作测试。在Rust的参与者分配和游戏路径的含义验证仍然存在。

<a id="2026-11-29--rust-sdkのpackage-evidence数値照合"></a>
## 2026-11-29 — Rust SDK 的包装证据

候选人将Manifest和Package Evidence的主体进行结构比较,数值将以10进度为准,而不转向双向浮动小点。非零值,其指数在正常化后超过64位字符的范围,仅适用于相同的数字图标。Windows Rust 1.85.1 已共通 13 个单元和 1 个共享集成。在ZIP集成测试中,Manifest的整体资产长和证据方面的小数标记相匹配,旧主题如往常拒绝。接下来是与现有SDK生成的预备会议和包装证据候选人ZIP的相互操作考试。

<a id="2026-11-29--rust-sdkの候補package-evidence対象照合"></a>
## 2026-11-29 — Rust SDK 候选人 包装证据

候选人和Python `_package_evidence.py` 根据,除了两份证据的描述,Manifest,Generation和Reproducibility的 `subject` 和合并。证据的ID、类型、版本和 Reproducibility `assertion` 也要检查。JSON 对象的关键顺序被忽视,但数字的标记在当前阶段需要一致性。Windows Rust 1.85.1 通过了 12 个单一和 2 个共享集成,证据文件本身的黑客有效但拒绝了旧对象。接下来是数字合并差异解除和SDK产生的证据、准备会议的候选ZIP考试。

<a id="2026-11-29--rust-sdkのprepared-distributed-session参照検査"></a>
## 2026-11-29 — Rust SDK 的 Prepared Distributed Session 参考测试

`spec/6.0/native-session-snapshot.draft-1.schema.json` 请参见候选人系列和Python候选人阅读器,并检查预备分布式会议 0.1.0 的Score 完整字符识别、文档 ID 和重新审视 ID、有限的游戏计划和Visit 一致参考。Windows Rust 1.85.1 有 12 個單位和 2 個統合。Snapshot考试是单一的,候选人ZIP的Snapshot照明、参与者表和播放路径的意义验证未进行。接下来是Package Evidence的活跃主体。

<a id="2026-11-29--rust-sdkの候補production-sessionピン検証"></a>
## 2026-11-29 — Rust SDK 候选人 生产会议 点击验证

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` 遵循完整的工作限制,候选人的Score接入API `productionSha256` 也要检查。不依赖文档顺序,拒绝参考点的缺陷或JSON等值也改变了工作文件。Windows Rust 1.85.1 已有 11 个单一和 2 个集成。到现有工作室 `portable-dsp.candidate.ostfp` 与Score和Production相结合。下面是预备分布式会议和包装证据的参考验证。

<a id="2026-11-29--rust-sdkの候補manifest文書idとscoreピン"></a>
## 2026-11-29 — Rust SDK的候选人Manifest文件ID和ScorePin

Python 候选人Reader 文件描述和 ScorePin 限制,候选人Manifest 文件 ID 格式和重复 `required` 检查它的类型。从本文的生产会议、表达和可携带DSP中,还添加了与Score版本、SHA-256、指定文件ID和重新视觉ID相匹配的API。Windows Rust 1.85.1 共有 10 次和 2 次共享测试。在Expression的测试中,确认资产束缚有效,但如果Scorepin不一致,则拒绝。接下来是添加到Production的Pin,与其他附件文件的Score相关的实际样本。

<a id="2026-11-29--rust-sdkの60候補manifest役割検査"></a>
## 2026-11-29 — Rust SDK 的 6.0 候选人Manifest 角色测试

`spec/6.0/DRAFT_SCHEMA_BUNDLE.md` 与Python候选人Reader相匹配,在阅读OSTFP 2.0.0的附件时,检查6个角色重复的活跃附件文件,每个角色序列和版本,资产附件的所有文件和类型。补充的 DSP 案例应随意处理。固定 5.4 路径如往常。Windows Rust 1.85.1 已有 10 个单一和 4 个集成。下面是候选人附属文件的本文与Score的联系,以及Manifest文件ID等的检查。本次检查不包含本文的意义合适性。

<a id="2026-11-29--rust-sdkのmanifest素材束縛一括照合"></a>
## 2026-11-29 — Rust SDK的Manifest Asset 连接

文件通道、资产类型、资产 ID 指数了束缚,并将其共享到现有个别清单和 5.4 Reproducibility 的依赖参考。新一括照合API将Manifest的明确束縛集成在同一文件、类别,并与本文的宣言相匹配。Windows Rust 1.85.1 已通过 9 个单一和 4 个集成(包括 6 个固定 5.4 分配例)。未受约束的声明和所有文件的含义验证,不适用。接下来,将6.0候选人包阅读时所需的Manifest意义测试与现有SDK相匹配。

<a id="2026-11-29--rust-sdkの共有依存と54-expression素材束縛の検証"></a>
## 2026-11-29 — Rust SDK 共享依赖与 5.4 Expression Asset 连接的验证

添加了共享幻想,使用固定 5.4 的Expression 1.0.0 和 Reproducibility 1.0.0 的资产声明。确认了SHA-256不一致,仅在依赖资产中获得了Expression的嵌入资产,两枝共享的依赖ID的重复排除和获取顺序。在 Windows Rust 1.85.1 中,共有 9 次和 2 次共享虚拟测试。试用包用于对有限资产参考的验证,并未对整个文件进行合适性验证。接下来是Manifest束縛一結照和参考指數的改善。

<a id="2026-11-29--rust-sdkのreproducibility依存素材の一括参照"></a>
## 2026-11-29 — Rust SDK 的 Reproducibility 依赖资产的概述

使用固定 5.4 Reproducibility 1.0.0 的资源依赖关系和OSTFP 1.4.0 的资产束缚,添加了收集起点和流动依赖资产的原始比特的API。取得顺序是以起点为首的宣言顺序深度优先。Windows Rust 1.85.1 通过了 9 个单一和 3 个共享幻想测试,拒绝了连接缺陷和循环。在目前的项目中,实际分配例的重执行和全文书的意义验证未进行。下面是 5.4 Expression 的 Asset 附属案例和依赖共享案例的验证。

<a id="2026-11-29--rust-sdkの固定54配布例での素材参照検証"></a>
## 2026-11-29 — Rust SDK 的固定 5.4 分布案例中的资产参考验证

固定 5.4 ZIP `examples/` 在其中包含的六个OSTFP原件中,确认了原始工作保留和Manifest的成员合并。`09-reproducibility.ostfp` 兩件,`10-generative-portable-project.ostfp` 在Generation、Production Session、Portable DSP中,有四个工作岗位与相应的成员相同。`03-musical-expression.ostfp` 无束缚的光照返回了空的结果。由于这种分配例没有Expression asset的束缚,所以5.4 Expression的束缚案例需要单独。Windows Rust 1.85.1 的 9 个单件和 1 个分布案例测试,将 Node 转换为 Deflate 后端。下面是依赖资产的概述。
