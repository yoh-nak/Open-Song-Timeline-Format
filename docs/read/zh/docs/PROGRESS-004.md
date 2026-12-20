<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-004.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-004.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-004.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-004.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 301–400

<a id="2026-11-28--試作ostfpの素材の完全性と参照先を照合"></a>
## 2026-11-28 — 试用OSTFP的资产的完整性和参考点

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 查看资产的条例。同一 ZIP 交付给两SDK,确认接受正确的声明,并拒绝将大字母和小字母的差异,声明长的差异,SHA-256在相同长度不同的实际工作,与未声明的资源的束缚。四是拒绝。 `SDK.INVALID_MANIFEST`是的。在 Node 24.19.0、Python 3.13.9 和 Ajv 8.17.1 中进行了试用程序测试。SDK本库的变化和分配物重建没有。

下面是有效的核心资源束缚的解决方案,以及文档方面的媒体型和黑客长度的不一致性。

<a id="2026-11-28--zip階層の通常ファイルとディレクトリを照合"></a>
## 2026-11-28 — 连接 ZIP 层的常规文件和目录

清晰、隐藏的父母指南和,大小字母折叠时与父母相匹配的常规文件的案例安排。在 Node 24.19.0 和 Python 3.13.9 的 SDK 中,前两次阅读和后两次阅读。 `SDK.INVALID_PACKAGE_HEADER` 我确认了。试验规格的例子。SDK本库的变化和分配物重建没有。

接下来,从试验Manifest的ZIP输入测试转到资产绑定测试,并通过共同输入诊断声明通道和资产的实际工作不一致。

<a id="2026-11-28--unicodeのzip名と衝突を両sdkで検証"></a>
## 2026-11-28 — 用SDK验证 Unicode 的 ZIP 名称和冲突

固定Manifest 1.4 `#/$defs/path` 和SDK的Unicode 15处理,添加了NFC的真实名称,分解形状的真实名称,并在Unicode案例文件夹中碰撞的两个共同ZIP的测试。Node 24.19.0 和 Python 3.13.9 的 SDK 都接受了 NFC 名称,分解和冲突。 `SDK.INVALID_PACKAGE_HEADER` 我拒绝了。现有 AJV 8.17.1 测试也成功了。SDK本体没有变化。

下面是层名文件与目录的冲突,以及明确目录和隐藏目录的处理。

<a id="2026-11-28--manifestの実メンバー参照を照合"></a>
## 2026-11-28 — 参见 Manifest 的真实成员

固定 5.4.0 的 Manifest `#/$defs/path` 并参见了两SDK的名称处理,并在试用规格中描述了与真实名称完全一致。真名 `score.json` 只对声明。 `Score.json` 加入了共同的ZIP。Ajv 8.17.1 接受宣言的格式,并在 Node 24.19.0 和 Python 3.13.9 的 SDK 两者 `SDK.INVALID_MANIFEST` 我拒绝了。SDK本体没有改变。

接下来,您可以使用相同的ZIP验证Unicode 15的正规化和案例文件夹冲突。

<a id="2026-11-28--任意補足文書の保持と移行診断"></a>
## 2026-11-28 — 随意补充文件的保留和过渡诊断

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 并参见Manifest 1.4,并记录了试验Manifest的补充文件的接受条件的规格和SDK应对表。在两SDK中,如果已知的补充声明有不正当的JSON本文,转移计划也保持了原来的ZIP,并修正以便将诊断返回对象通道。

Ajv 8.17.1、Node 24.19.0 和 Python 3.13.9 相同的 4 个输入。已知的随意补充文件在转移和5.4投影中保持了全职工作,必备、未知、不正当的本文的补充文件被转移计划拒绝。TypeScript 5.9.3 正式构建、45 个 TypeScript 和 36 个 Python 成功。分配物的重建尚未进行。

接下来,关于Manifest的路径限制,试验计划的结构测试和两SDK的实际成员名称和冲突判断。

<a id="2026-11-28--manifest履歴参照を両sdkで照合"></a>
## 2026-11-28 — Manifest 历史参考与 SDK 相结合

添加了同样的OSTFP转移到TypeScript和Python的开发时测试。Ajv 8.17.1 不包含历史字段 `migration` 拒绝,接受了与空的历史序列相关的参考结构。此参考前 ID 不存在的 ZIP 和 Node 24.19.0 和 Python 3.13.9 的 SDK `SDK.INVALID_MANIFEST` 我拒绝了。目前已进行的JV测试。

下面是关于随意补充文件,比较已知家庭的接受、强制指定拒绝、未知家庭的转移时保留和诊断。

<a id="2026-11-28--coreとmanifestのスキーマ継承を照合"></a>
## 2026-11-28 — Core和Manifest的斯基马遗产

对于固定 5.4.0 核心和OSTFP Manifest 1.4 方案,D6-101 和 D6-103 的试用差异被记录在转换记录中。生產計劃的測試中添加了固定元的比特合和差區位置的雙方向合,並在測試規格中列出變化範圍及意義測試的對象。

在 Node 24.19.0 中,我们创建了 18 个图表,并在 Ajv 8.17.1 中确认了 2 个继承许可证和现有转移、编写和拒绝例。在另一个测试目录的Core `song` 改變,並確認被拒絕為沒有帳號的差別。可见,我看到了19个类别的合适性记录。SDK 来源没有变化,语言单独测试和分配材料的重建在该项目中未进行。

接下来,将Manifest的随机补充文件的处理和历史宣言的相互参考进行比较,并在计划和SDK中使用相同的输入。

<a id="2026-11-28--配布検査の再実行と正式リリース条件の整理"></a>
## 2026-11-28 — 重新进行分配检查和正式释放条件的安排

`tools/check_sdk_distribution.mjs` 添加了。确认已固定的TypeScript和setuptools,并在Git管理之外的新目录中构建npm档案和Python轮子,并在离线安装本地,并进行共享分布的CLI测试。成功之时 `verification.json` 在运行环境的版本,两分配物的SHA-256和记录长度。

在Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3上运行了脚本,并成功进行了正式的构建、双分配的重新安装、CLI的审查和Validator和Converter的测试。在开发计划中,记录了6.0的标准本文、识别标、转移和合适性、各SDK的响应范围、目标环境和使用前所剩下的工作。

随后,我们创建了固定 5.4.0 到 18 图表,并进行了 Ajv 8.17.1 Draft 2020-12 的所有现有测试。转移的例子03、04、05、试验的会议、证据、产出和拒绝的例子、重新发布的固定0.7事件的预期结果确认。接下来将 D6-101 和 D6-103 试用 Core 和 Manifest 的变更与固定 5.4.0 相匹配,并确定正式化所需的额外验证。

<a id="2026-11-28--インストール済みcliでのpcm監査検証"></a>
## 2026-11-28 — 已安装的CLI的PCM审计验证

`tools/check_installed_sdk_clis.mjs` 扩展并从安装的npm SDK固定 5.4.0 例09 衍生OSTFP 和合成 PCM 组成。对于由频道不一致创建的本地审计记录,将通过CLI分发正常重新审查和共诊表的6个案例进行检查。如果您已交付 Python 运行路径,请在安装的 wheel 的输入点检查相同的输入。

通过 TypeScript 5.9.3 进行类型测试,修复了 SDK 的资源 ID、文档范围和序列访问等类型错误。在 Python 3.13.9 运行中发现的审计测试的变量上写下,修复了转换测试未进口、旧标准投影不足的论点以及转换时的 JSON 空白差异。现有共同维克特的预期保持。

TypeScript 正式构建、针对构建产物的 45 项测试、针对 TypeScript 源码的 45 项测试，以及针对 Python 源码的 36 项测试全部通过。隔离安装了本地 npm 包和 Python wheel。两个 CLI 均通过包含一个正常审计和六个诊断用例的分发检查。已核对 19 类符合性记录的引用。构建依赖为 TypeScript 5.9.3 和 setuptools 77.0.3。下一步整理可复现的隔离环境配置，并核对剩余发布条件。

<a id="2026-11-28--pcm監査cliの共通診断表"></a>
## 2026-11-28 — PCM审查CLI的常见诊断表

添加了两SDK的混合PCM测试中阅读的诊断表。对于外部资产的缺陷、变更、输入文件的缺陷、资产 ID 的重复、16 MiB 以上的单元资产、64 MiB 以上的外部资产总额,请注意终止代码、阶段和诊断代码。最高限度测试在测试期间产生临时文件,并将数字和诊断预期值存储在记录中。

TypeScript 的源 CLI 确认了 6 个案例的预期结果,并确认了符合性记录 19 分类的参考点。Python 运行和正式的 TypeScript 构建未执行。接下来,安装的CLI可以运行两种语言的相同案例的验证路径。

<a id="2026-11-28--旧pcm監査レコードのcli範囲指定"></a>
## 2026-11-28 — 指定旧PCM审计记录的CLI范围

兩個SDK `--pcm-audit` 為 `--scope` 添加了。即使没有测试范围的版本1记录,也可以选择直接资产或包括依赖、过程、观测环境的组合。在保留范围的审计中,拒绝明确指定矛盾。指定的忽视时的行为和外部本地资产的上限保持。

在混合PCM的TypeScript对象测试中,确认了旧审查和明确范围指定的CLI合并、范围忽视和矛盾、重复托克的拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,将CLI的证据输入限制和失败时诊断总结为两种语言的共同执行验证表。

<a id="2026-11-28--pcm監査のcli照合"></a>
## 2026-11-28 — PCM审计的CLI

兩個SDK的Validator CLI `--pcm-audit` 添加了。审计和个人资料的JSON,Claim ID,证据指数,OSTFP,报告会员名称输入,外部资产只阅读明确的资源ID和本地文件组。单独应用16 MiB,总64 MiB的最高限度,并呼叫现有包装审计API。使用保存的测试范围。

TypeScript 对象测试中,CLI 和 SDK 的结果一致,资产缺失时的终端代码 1 和重复的外部 ID 的终端代码 2 被验证。Python 运行和正式的 TypeScript 构建未执行。接下来,在CLI中为没有测试范围的版本1的审计记录设置明确的范围指定。

<a id="2026-11-28--パッケージpcm監査の一括照合"></a>
## 2026-11-28 — 包装PCM审查一集

按照固定 5.4.0 的资源连接和完整的字符合规则,并添加了包装审查的单一测试API到两SDK。报告和任何OSTFP识别,Manifest的供应区分,选择的观测的资产 ID集,内部和外部资产的完整工作。使用相同的资产解决方案处理API重新计算,不收购URI或PCM比较。

在混合PCM的TypeScript对象测试中,确认了对单一合并、外部资产的缺陷和变更、总比特上限、供应区分正确但需要依赖资产在审计列表中缺乏的情况拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将制定CLI可用的测试范围和结果的形式。

<a id="2026-11-28--pcm監査レコードのostfp全体の識別子"></a>
## 2026-11-28 — PCM审计记录的OSTFP整体识别器

按照固定 5.4.0 的完整比特合规原则,并确保从包装中产生的 PCM 审计记录随意保存OSTFP 整体 SHA-256 和长度。可预定保存,可以明确忽略。审计供应区分检查,如果有识别符,将符合全职工作。没有标识符的现有版本1将报告和Manifest连接在传统范围内。

TypeScript 对象测试确认原始包的接收、仅改变 Manifest 的改编而拒绝重新包装、忽略识别标签的审查,同样的重新包装的束缚可以相匹配。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,制定供应区分和覆盖性可以通过一次操作检查的范围。

<a id="2026-11-28--監査記録の供給区分とmanifestの照合"></a>
## 2026-11-28 — 审计记录的供应区别与Manifest相匹配

使用固定 5.4.0 Reproducibility 资源连接,并添加了 API 将 PCM 审计记录的外部供应 ID 与包装相匹配。报告的完整工作和观测的描述,将资产的识别符合并并并确认对审计列表中的每个资产的Manifest无关紧要和外部供应ID的整合。此测试不包括外部工作重收或整个ZIP的身份证。

TypeScript 对象测试确认了正确的供应区分和外部 ID 添加、缺乏或不同报告拒绝。可见,我看到了19个类别的合适性记录。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将制定如何在审计记录中随机保留整个原始包装。

<a id="2026-11-28--processと観測環境を含む監査範囲の共通検証"></a>
## 2026-11-28 — 审计范围的共同验证,包括过程和观测环境

按照固定 5.4.0 Reproducibility 段落 3 至 5 、8 ,两 SDK 的混合 PCM 测试中,添加了三个资产,即过程的参数,其流动依赖和不同的观测环境的组成。将审计记录重新阅读为 JSON,并在没有额外的范围的情况下将所有资产重新编写。如果三种资产中的任何一个都缺席,则拒绝。

TypeScript 的 45 個來源測試成功,並確定了符合性帳 19 分類的参考點。Python 运行和正式的 TypeScript 构建未执行。接下来,审计记录的外部供应ID可以与原始OSTFP的Manifest连接相匹配的范围。

<a id="2026-11-28--pcm監査レコードに検査範囲を保存"></a>
## 2026-11-28 — 在 PCM 审计记录中保存检查范围

固定 5.4.0 Reproducibility 的观测与区分管理的本地审计格式版本 1 到任何 `evidenceScope` 添加了。兩個SDK的出力以三個真實值記錄,包括依賴、過程和觀察環境的資產。覆盖性检查使用记录的条件,如果呼叫方的明确指示矛盾,则拒绝。在传统版本1记录中,呼叫方可以指定范围。

TypeScript 对象测试中,确认了保存范围恢复、旧版本 1 记录接受、矛盾和虚假拒绝。可见,我看到了19个类别的合适性记录。Python 运行和正式的 TypeScript 构建未执行。接下来,安排了实际添加进程和观测环境资产的存储和重新审查的共同案例。

<a id="2026-11-28--選択した観測に対する監査素材の網羅性"></a>
## 2026-11-28 — 对所选择的观测进行审计资产的覆盖性

固定 5.4.0 Reproducibility 3、5、8 节中的资产参考的现有处理重新利用,并将审计记录的选择范围检查添加到两SDK。Implementation Profile 解决了 PCM 观测所需的资产,并将审计记录列表和 ID 集合结合起来。依赖、流程、环境是否由呼叫方选择。还可以使用现有列表中的资产重新连接的API。

在混合PCM的TypeScript对象测试中,确认了接受正确的列表、缺乏选择资产、完全比特相匹配范围之外的资产拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,制定后面兼容的方法,以保持对审计记录的审计范围声明。

<a id="2026-11-28--ローカル監査レコードの証拠再照合"></a>
## 2026-11-28 — 重新审查当地审计记录的证据

按照固定 5.4.0 Reproducibility 段落 3 和 8 ,在 SDK 中的版本 1 的 PCM 审计记录中列出的报告和资产的完整字符重新结合的 API 添加。报告的观测ID、Claim ID、报告状态和基础,并将每个记录的资产与审计记录和报告的资源声明相匹配。比较的重新执行或在审计记录中列出的资产的覆盖性不包括在审计范围内。

共用混合PCM测试添加了JSON保存后重新调整、报告状态的变化和外部资产缺陷的拒绝。Python 运行和正式的 TypeScript 构建未执行。接下来,审计记录的资产列表是否符合选项范围的检查。

<a id="2026-11-28--pcm比較不能のローカル監査記録"></a>
## 2026-11-28 — PCM 不可比拟的本地审计记录

固定 5.4.0 Reproducibility 3、8 节中的证据同一性和观测的区别 `PcmComparisonUnavailableError` 添加了可转换为JSON的本地审计记录的API。版本 1 包含报告和合并资产的 SHA-256 长度,Claim 和 Observation ID,原始报告状态和基础,不一致值,外部供应 ID。原始字符串和计算值不包含。

混合PCM的对象测试中添加了审计记录的JSON行程、资产的同一性和原始报告状态的保留。Python 运行和正式的 TypeScript 构建未执行。接下来,将审计记录与原始报告和资产重新结合的范围定义。

<a id="2026-11-28--比較条件が不一致の場合の照合済みpcm証拠"></a>
## 2026-11-28 — 比较条件不一致的情况下,符合PCM证据

固定 5.4.0 Reproducibility 3、6.3 和 6.4 节,两SDK 均可与 PCM 比较条件相匹配 `PcmComparisonUnavailableError` 扩展到。完成完整工作、解码声明、选项窗的合并时,保留证据和不一致点和两值。如果您将包内外的资产结合起来,则还会保留外部提供的资产 ID。现有SDK诊断代码继承,并不会产生比较值。

TypeScript 对象测试发现了频道框架数量不一致、外部输入的原比特和报告状态保持以及外界诊断的区别。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将考虑一个可持久的审计形式,而无需发出比较不合理的原因和验证结果。

<a id="2026-11-28--混合pcmのレートチャンネル診断"></a>
## 2026-11-28 — 混合PCM的速度频道诊断

固定 5.4.0 Reproducibility 符合 6.3 和 6.4 节的比较条件,在两个 SDK 中单独诊断 PCM 的样品率、频道数量和选择框数量的不一致性。共用维克特,添加了48kHz的斯特里奥包装资产与44.1kHz的斯特里奥或48kHz的单元外部WAVE的比较条件。外部资产的黑客和解码声明与各WAVE相匹配,以检查比较条件的不一致性。

TypeScript 对象测试,两个案例 `SDK.UNSUPPORTED_FORMAT` 并确认了包括实验条件的诊断。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将考虑在比较不可能的情况下保持验证资产的事实的结果形式。

<a id="2026-11-28--混合pcmの無効な比較窓と診断位置"></a>
## 2026-11-28 — 混合PCM的无效比较窗口和诊断位置

按固定版 5.4.0 Reproducibility 第 6.3、6.4 节，共用 PCM 向量新增两种情况：包内素材与外部素材的显式窗口长度不同，以及外部引用窗口越过文件末尾。两个 SDK 的越界诊断均附有报告中对应 Claim 和比较窗口的 JSON Pointer。

TypeScript 测试,长度不一致 `SDK.UNSUPPORTED_FORMAT` 而在范围之外。 `SDK.UNRESOLVED_RESOURCE` 好吧 `/claims/0/reference/selector/window` 我确认了。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。下面是混合PCM的样品率频道不一致,并检查每个诊断范围。

<a id="2026-11-28--パッケージ内外のpcmと異なる開始位置のrms比較"></a>
## 2026-11-28 — 与包内外的PCM与不同起点的RMS比较

根据固定 5.4.0 Reproducibility 6.4 和 8 节,添加了对共用 PCM 维克特的框架 1 和外部参考框架 0 的比较条件。在两种SDK测试中,RMS的预期值为0.375、比较框数1和报告的测量值相匹配。比较窗口在一个框架上,可以连接完整WAVE的总值为104位。

TypeScript 对象测试成功,并确认了 103 位的拒绝。Python 运行和正式的 TypeScript 构建未执行。接下来,通过将包内外的资产结合的路径检查显示窗口的长度不一致和范围之外。

<a id="2026-11-28--パッケージ内外のpcm素材を併用する共通検証"></a>
## 2026-11-28 — 包含包内外的PCM资产的共同验证

根据固定 5.4.0 Reproducibility 3、6.3、8 节,已在现有共用 PCM 维克特中添加了将包内对象与外部供应的比较参考结合的条件。兩個SDK的測試從相同的StereoPCM列組成WAVE,並重新計算出來的OSTFP沒有外部資產的Manifest連結的最大絕對錯誤。2个框架,总限度为104位,外部资产的缺陷和相同尺寸的变化也被检查。

TypeScript 的 45 個來源測試成功。Python 运行和正式的 TypeScript 构建未执行。接下来,在相同的资产配置中检查与 RMS 不同开始位置的明示窗口,并记录SDK的执行验证范围。

<a id="2026-11-28--明示的に供給したパッケージ外証拠の照合"></a>
## 2026-11-28 — 清晰提供的包装外部证据。

固定 5.4.0 Reproducibility 第三、八节的资源同一性和 URI 处理,并将外部资产地图添加到两SDK 包装重新计算 API。只接受在选项范围内的无限ID,并将Manifest的无限资产与共同的班位上限合并到完整的班位。重新计算结果将返回用于外部供应的ID。URI 或 Manifest 未进行更改。

TypeScript 对象测试确认了外部依赖的补充、共享上限的边界、相同长度的修改、被绑定ID的上写和对外ID的拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,将包装和外部资产结合的PCM重新计算的共同验证数据编制。

<a id="2026-11-28--パッケージ内証拠による観測値の再計算"></a>
## 2026-11-28 — 根据包内证据的观测值重新计算

根据固定 5.4.0 Reproducibility 节 3、6、8 添加了从两个 SDK 连接到 Manifest 的资产重新计算观测值的 API。重复使用现有比较处理,不受束缚的资产是错误。在复制资产之前,应用了个别和总比特上限,PCM要求框架上限。依赖跟踪是默认有效的,并且不会从URI获得资产。

TypeScript 对象测试确认了包内比特比较和 PCM 最大错误的重新计算、无束力依赖、比特上限和 PCM 框架上限。Python 的运行和正式的 TypeScript 构建尚未执行。接下来,我们将考虑召集包外资产的合约,如果双方明确提供。

<a id="2026-11-28--選択した観測のパッケージ内素材可用性"></a>
## 2026-11-28 — 选择的观察包内资产可用性

固定 5.4.0 `docs/REPRODUCIBILITY.md` 按照第3、5、8节,在两SDK中选择了Implementation Profile 留下的观测,并添加了API,以确认有必要的资产的Manifest 连接。共享现有完整的字符和资产的选择处理。在初始设置中依赖,过程和观测环境的资产可选。URI 没有得到。

TypeScript 的 45 個來源測試成功。已确认,将返回两份被绑定资产和一份不绑定依赖资产,排除无关的声明,并仅选择直接资产。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,我们将从此结果中使用包内提供的资产进行重新计算的API。

<a id="2026-11-28--manifestで束縛されていない証拠素材"></a>
## 2026-11-28 — 未经 Manifest 束缚的证据资产

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第三、十节和 `docs/PACKAGE_AND_MIGRATION.md` 他们确认了资源的限制。兩個SDK的OSTFP Validator在包裝檢查成功時返回最多32個Manifest無關的Reproducibility資源。CLI 也输出相同的可用性信息,终端代码保持成功。URI 保持,没有获得或身份估计。

TypeScript 对象测试和 CLI 显示,33 件中有 32 件被添加,并返回了错过旗帜,并确认正常的诊断是空中结束代码0。相应性簿19分类的参考先证。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,要制定所需的资产和依赖于其有限可用性相匹配。

<a id="2026-11-28--大規模依存グラフとostfpの所見上限"></a>
## 2026-11-28 — 大规模依赖图和OSTFP的可见上限

固定 5.4.0 `docs/SPECIFICATION.md` 和 `docs/PACKAGE_AND_MIGRATION.md` 我确认了。在Manifest 1.4中,最多有1个具有相同作用的活跃文件,因此使用单一 Reproducibility 报告来验证上限。两SDK的OSTFP Validator将资源依赖测试转化为专门阶段,并解决了周期成员测试先完成的问题。通常的播放拒绝循环,如往常一样。

TypeScript 的 45 個來源測試成功。确认了12000个依赖链末端的自我循环,OSTFP内33个独立循环的32个和上限诊断,并拒绝正常下载。Python 运行和正式的 TypeScript 构建未执行。接下来,在报告中进行检查后,我们将确认Manifest的资源限制无法提供的证据的诊断范围。

<a id="2026-11-28--独立した循環の集約"></a>
## 2026-11-28 — 独立循环集合

固定 5.4.0 Reproducibility 第 5 节的非循环性测试扩展,以便在两个 SDK 中循环的每个强化连接组件中恢复其可见性。同一组件中的路径差异不重复报告,组件的ID最多为16个。未使用返回,收集件数的最高限度与参考诊断共享。

共通的维克特 `sdk/fixtures/reproducibility-cycles.json` 使用,在TypeScript的对象测试中,确认了两个资源和过程的两个组成部分,除了仅依赖循环的行,最高限度1和2个边界。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,检查一个大依赖图和多份报告的包装诊断上限。

<a id="2026-11-28--依存配列の位置と循環の診断"></a>
## 2026-11-28 — 依赖序列的位置和循环的诊断

按照固定 5.4.0 Reproducibility 第 5 节,让两 SDK 返回 JSON Pointer 附加到依赖序列的未解决、重复元素。同一序列的解决区域用于循环测试。循环诊断包括从实际循环路径中最多16个ID,仅参见循环的线条除外。

TypeScript 对象测试同时确认来自未解决元素、重复元素和相同依赖序列的循环。相应性簿19分类的参考先证。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,将独立报告多个循环的范围和验证的维克特安排。

<a id="2026-11-28--資源依存とprocess単位の診断"></a>
## 2026-11-28 — 资源依赖和过程单位的诊断

根据固定 5.4.0 Reproducibility 第 5 节,在 SDK 和资源依赖和过程依赖进行单元检查。该过程的相关参考检查从依赖边界独立,以确保一方缺陷而不消失另一行诊断。循环将通过参考先可解决的依赖列表进行检查。解决问题的过程行,除已解决的列表外。

TypeScript 对象测试显示,资源、软件、Process 和 Claim 的 4 个未解决的参照同时返回位置。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,将依赖列表中的附件和循环相关的ID添加到诊断中。

<a id="2026-11-28--reproducibilityの複数所見と上限"></a>
## 2026-11-28 — 多种可再生性观点和上限

固定 5.4.0 报告中的独立参考检查可以集成到两种 SDK。站阿隆API的顶限由呼叫方指定。OSTFP Validator 将返回最多 32 件,如果发现额外的可见,则将进行最高诊断。常见的第一個錯誤。修复了在以前的 Python 实施中存在的Claim Observation 位置变量错误。

在 TypeScript 对象测试和 CLI 中,我们在同一 Observation 中确认了未解决的 Claim 环境参考。上限1、2的边界和合适性簿19分类的参考先点也确认。Python 运行和正式的 TypeScript 构建未执行。接下来,将过程和资源的图表诊断归还为单一组。

<a id="2026-11-28--reproducibility参照エラーの位置とcli照合"></a>
## 2026-11-28 — Reproducibility 参考错误位置和 CLI 相匹配

根据固定 5.4.0 报告结构,在 SDK 中的 Claim、Observation、Process 和 Environmental Asset 的参考诊断中添加了 JSON Pointer 作为报告成员的起点。像循环一样,不属于单一领域的诊断指向整个成员。接下来,实际上启动CLI的TypeScript,并与固定例09衍生包的SDK相同。 `/observations/0/claimId` 我确认要回来。Python 运行和正式的 TypeScript 构建未执行。接下来,将多个独立的参考错误集成到上限。

<a id="2026-11-28--ostfp-validatorへのreproducibility参照検査の統合"></a>
## 2026-11-28 — OSTFP Validator 的 Reproducibility 参考测试集成

固定 5.4.0 `docs/REPRODUCIBILITY.md` 3、5、7至8节应对的报告的参考检查,将其整合到两SDK的OSTFP Validator。ZIP、Manifest、会员和资源结构的检查后 `reproducibility-graph` 执行的。返回失败报告的会员名称,路由指标,诊断代码和详细信息,保持档案和下载项目。

TypeScript 的固定例子09 和仅在 Observation 的 Claim 引用中更改,重新计算 Manifest 的衍生包。Python 运行和正式的 TypeScript 构建未执行。接下来,将 JSON Pointer 插入报告中的参考错误,并在 CLI 和 SDK 中返回相同位置。

<a id="2026-11-28--reproducibility報告書全体の局所参照検査"></a>
## 2026-11-28 — Reproducibility 全局参考检查

固定 5.4.0 `docs/REPRODUCIBILITY.md` 按照第3至5、7至8节和相应的计划,在两SDK中添加了不需要观测选择的测试API。检查资源和过程的循环,环境资产,过程的本地参考。如下项目,Claim的资产、方法、过程和观察的Claim、环境、过程、证据的参考也被审查。保持原来的报告工作。

TypeScript 对象测试确认了固定例09 接收、原始字节、未选择的过程循环和未解决的Claim 拒绝。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,从OSTFP Validator 召回此测试,并将观点与目标成员相关联。

<a id="2026-11-28--公式developへの保存と再計算時の証拠範囲"></a>
## 2026-11-28 — 在官方开发中保存和重新计算时的证据范围

正式连接到GitHub,并承诺在开发中标准,SDK,文档和测试 `dbc0e26` 作为 `develop` 我把它推了。未来的操作记录在AGENTS.md上。固定 5.4.0 的原始 ZIP 符合 SHA-256 折叠,并排除部署的参考目录。

对等值比较和PCM错误的重新计算,并添加了对间接依赖、流程资产、观测环境资产的相应选择的论点。在比较您选择的资产的比率之前,共享现有上限。TypeScript 对象测试确认了环境资产的重新计算和资产缺陷的诊断。Python 运行和正式的 TypeScript 构建未执行。下面是固定 5.4.0 Reproducibility 宣言图的范围,从 Validator 无观察选择进行检查。

<a id="2026-11-28--observationが指定する環境素材の完全バイト照合"></a>
## 2026-11-28 — Observation 指定的环境资产的完整字符

固定 5.4.0 `docs/REPRODUCIBILITY.md` 3、4、8 和相应的方案的 Environment、Software、RandomStream 已验证。兩個SDK都使觀察環境宣告的構成、軟體成果、混數位和初始狀態可用於個別選項。如果没有程序,也可以使用。每个资产 ID 只计算一次在共通的顶限内,并将依赖跟踪结合起来,环境资产也加入起点。在不指定环境的人类评估中,返回空的ID列表。

TypeScript 的 44 個來源測試成功。共享资产、依赖跟踪、资产比特和声明的缺乏,总上限确认。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,直接,处理,观测环境的每个测试范围同时指定的情况使用例,并安排报告重新计算API的应用范围。

<a id="2026-11-28--process由来の素材の完全バイト照合"></a>
## 2026-11-28 — 过程源的资产的完整比特

固定 5.4.0 `docs/REPRODUCIBILITY.md` 参见3至5、8节和相应的方案,并实施了将Process 产生的资产添加到两SDK的证据合并的选项。除每个资产 ID 的重复外,在现有个别和总比特上限中确认长度和SHA-256。结合依赖跟踪选项,添加的资产也将成为起点。接下来,我们测试了合并时的起点和依赖的结果。

在 Node 24.19.0 中,有 44 个 TypeScript 源测试成功。混数西德的比特缺乏、修改、总上限、依赖跟踪的合并在对象测试中确认。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将考虑从没有过程的观察环境直接参考的资产的独立的分配范围。

<a id="2026-11-28--processと実行環境の局所参照"></a>
## 2026-11-28 — 查看过程和执行环境的地点

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第4、5、8节和 `schema/ostf-reproducibility-1.0.schema.json` 根据此,在SDK中检查到 Claim 和 Observation 引用的可访问的过程。确保过程依赖图没有循环,并在指定的环境中解决软件和混乱流。随后,添加了配置、运行文件、混数页和初始状态的资产ID在资源记录中解决的处理。参见的测试结果 `provenance` 作为返回。

TypeScript 源测试 44 次,确认到达顺序、循环、软件和侧面未解决的参考。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来的项目是召唤过程来源的资源,并明确包含在完整的字符串中的一面API和上限的设计和验证。

<a id="2026-11-28--観測証拠の間接依存素材"></a>
## 2026-11-28 — 观察证据的间接依赖资产

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第三、五、八节和 `schema/ostf-reproducibility-1.0.schema.json` 是的 `Resource.dependencies` 随后,添加了两个SDK直接从资产到达的依赖资产的完整比特的选项。共享依赖只计算一次,并适用现有个别和总比特的最高限度。循环判断重新利用包装资源图的检查。随后,他们为审计提供了起点ID和每个资产的依赖先ID。现有通话将直接与传统通话进行。

TypeScript 的 44 个主题和源测试成功。共享依赖、总上限界限、供应工作和声明缺席、循环和审计结果确认。在19个类别的合适性图书中确认了参考先行。Python 运行和正式的 TypeScript 构建未执行。接下来是第五条规则。 `Process` 并将观测环境的局部参考。

<a id="2026-11-28--外部手法評価プロトコルの証拠照合"></a>
## 2026-11-28 — 外部方法和评估协议的证据

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第三、七、八节和 `schema/ostf-reproducibility-1.0.schema.json` 随后,两SDK的证据。 `methodResourceId` 和 `protocolResourceId` 添加了。该资产在现有资产上限内将完整的资产合并,并保留原始报告和资产。人类的判断 `human-decision` 请求,返回原来的问题。作为下一项工作,添加了从报告方法的测量值、单位、密度值中确认报告中的整合性的处理。方法的执行和测量值的重复性确认留在外部。

TypeScript 的源测试发现了外部资产的缺陷、相同尺寸的变化、判断基础的不一致性、报告值的缺陷、一致性、不一致性、单元差异。Python 运行和正式的 TypeScript 构建未执行。接下来,使用第5节的资源依赖图,将直接从资产中获取的依赖的完整比特视为另一个检查范围。

<a id="2026-11-28--pcm誤差の再計算と測定記録の照合"></a>
## 2026-11-28 — PCM 错误的重新计算和测量记录

固定 5.4.0 `reference/ostf-5.4.0/docs/REPRODUCIBILITY.md` 6.3、6.4、8 和同一版本的 `schema/ostf-reproducibility-1.0.schema.json` 我看见了。在两SDK中,使用明确的解码器从16位PCM WAVE实现了最大绝对错误和RMS错误重新计算的API。确认所提供的资产的完整工作和解码声明,处理整体、共同窗户、个别框窗户。作为下一个项目,Masurement的值、单位、框数、频道数量也实现了。比较单位是正规化振幅,分别返回重新计算状态和测量记录的合并结果。

在 Node 24.19.0 中,有 44 个 TypeScript 源测试成功。共通的维克特 `sdk/fixtures/pcm-observation-comparison.json` 在最大错误差0.5、RMS约0.3535533905932738、范围选择、上限、甲状数据不一致,测量范围一致、不一致、不正值也在对象测试中确认。Python 运行时间和正式的 TypeScript 构建尚未实施。接下来是固定标准。 `identified-method` 和 `human-protocol` 将其外部成果与报告内容相结合,并保持属于执行和人类评估的信息。

<a id="2026-11-28--等価比較の測定記録との照合"></a>
## 2026-11-28 — 相同值比较的测量记录

固定 5.4.0 `REPRODUCIBILITY.md` 第8章 和 `ostf-reproducibility-1.0.schema.json` 是的 `Measurement` 参见,并通过两SDK的独立重新计算,确保相应测量记录的比较类型、单位、虚假值。缺点、类型、单位不足、多名候选人、一致、不一致等。与报告状态相矛盾,原来的报告不会改变。

Node 24.19.0 的 44 次源测试成功。使用从固定例09创建的测试专用衍生报告,测量值与重新计算相匹配,但报告状态相矛盾的案例,数字0、单位差、比较种差、重复测量确认。Python 和正式的 TypeScript 构建尚未实施。在接下来的研究中,确认现有PCM处理主要涉及资产和框架信息的检查。下面是定义固定标准 6.3 和 6.4 节的 PCM 错误可重新计算的输入和解码条件。

<a id="2026-11-28--reproducibilityのバイトjson値比較"></a>
## 2026-11-28 — Reproducibility 的 JSON 值比较

固定 5.4.0 `REPRODUCIBILITY.md` 3、6.1、6.2 和 `ostf-reproducibility-1.0.schema.json` 基于证据资产合并后,在SDK `bytes-equal` 和 `json-value-equal` 添加了重新计算的API。处理字段范围、JSON Pointer、局部ID,分发报告状态和重新计算结果。没有比较的参考。 `preserved-result` 工作比较,确认整个对象的标识符。

Node 24.19.0 的 44 次源测试成功。固定例09的不同标签的JSON在比特中不一致,并且在JSON值中不一致。范围和地方ID选择,重复ID,失去准确的数字,虚假Unicode也被检查。Python 和正式的 TypeScript 构建尚未实施。接下来将报告的测量中包含的比较类型、单位和值与重新计算结果相匹配。

<a id="2026-11-28--observationの対象証拠素材の直接照合"></a>
## 2026-11-28 — 观察对象、证据资产的直接接触

固定 5.4.0 `REPRODUCIBILITY.md` 第三、八节和 `ostf-reproducibility-1.0.schema.json` 是的 `Subject`、`Observation`、`Resource` 随后,在SDK。 `met`／`unmet` 和报告的观察对象,比较参考,必备资产,附加证据,与供应的全班的SHA-256的长度相匹配。相同的资产 ID 只计算一次,并检查观察员和日期记录和环境参考。报告的结果不会重新计算,测试范围仅限于直接资产组合。

Node 24.19.0 的 44 次源测试成功。固定例09 创建的专用测试衍生数据,包括资产的重复排除、资产不足、相同长度的变化、总比特上限、`not-run` 我确认了拒绝。Python 和正式的 TypeScript 构建尚未实施。接下来,将固定标准的比特比较和JSON值比较标准重新计算,使用完整的对象资产。

<a id="2026-11-28--implementation-profileの証拠参照照合"></a>
## 2026-11-28 — Implementation Profile 的证据

固定 5.4.0 `IMPLEMENTATION_PROFILES.md` 第9章 和 `REPRODUCIBILITY.md` 参见第 8 节,并将 SHA-256 位元的证据文件与两 SDK 相结合,并添加了 API 以记录 ID 解决 Reproducibility 1.0 的 Claim 或 Observation。Observation 确认同一报告中的 Claim 的参考。外部报告将返回完整的工作合并结果,内容不会被解释。

Node 24.19.0 的 44 個源測試成功,同時也成功的對象測試添加了相同長度的改變。固定例子07、09 `authored-fixture` 和 `not-run` 保留,引用前类别不同不一致与执行的改编到fixture 的拒绝确认。Python 和正式的 TypeScript 构建尚未实施。接下来,具体化执行、独立评估、人判断报告所拥有的证据和对象的相匹配。

<a id="2026-11-28--implementation-profileの単一offer要求照合"></a>
## 2026-11-28 — Implementation Profile 的单一Offer 要求

固定 5.4.0 `IMPLEMENTATION_PROFILES.md` 按照第 7 至 10 节,要求的模块、家庭版、行动和指定数字条件的单一报价相匹配的 API 添加到两个 SDK。查找符合各行要求的Claim,匹配上限和符合值集。如果不能确定限制范围,如果所要求的上限未被宣布,则具体的生成报价未解决的情况将不明地报告。依赖的使用不可和声明上的一致性分开处理。

Node 24.19.0 的 43 个源测试成功。固定案例07一致、版错误、未宣布操作、上限违规、单独对其他Offer操作、不可用依赖和生成Offer未解决的确认。Python 和正式的 TypeScript 构建尚未实施。接下来,请求方提供的报告的完整工作与证据参考相匹配的处理。

<a id="2026-11-28--implementation-profileのoffer条件"></a>
## 2026-11-28 — Implementation Profile 的优惠条件

固定 5.4.0 `ostf-implementation-profile-1.0.schema.json` 是的 `Limits` 和 `IMPLEMENTATION_PROFILES.md` 按照第7、8节,在两SDK中,Offer自己和参考Claim的上限和响应值相匹配。返回数字上限的最小值和相应值的积累,并明确空白的项目。依赖者将通过 ID 重复排除本报价和参考Claim 的分数,并在宣言时保持可用性。

Node 24.19.0 的 43 次源测试成功,确认了更严格的顶限、仅 48 kHz 的积累、频道不一致、与不同提供的分离、依赖的重复排除和违法限制的拒绝。Python 和正式的 TypeScript 构建尚未实施。接下来,当指定所需的家庭、操作、数字条件时,将继续到满足单一报价的条件或符合的项目。

<a id="2026-11-28--implementation-profile-10の宣言検査"></a>
## 2026-11-28 — Implementation Profile 1.0 的声明测试

固定 5.4.0 `ostf-implementation-profile-1.0.schema.json` 和 `IMPLEMENTATION_PROFILES.md` 基于2、6至9节,在两SDK中添加了阅读和API。保持输入的完整工作、宣布操作范围、Claim 报价依赖关系。拒绝重复本地ID,参考,家庭版本范围,无限的限制,仅基于声明参考的报告观察。外部证据的获取或验证不包括在本检查中。

Node 24.19.0 的 43 个源测试成功。第07章 固定工作 `authored-fixture` 保留、引用、版范围、范围和依据的缺陷,包括限制事项在结果后对象测试也成功。Python 和正式的 TypeScript 构建尚未实施。接下来,我们将与同一报价中的Claim和限制相匹配,并发现不相互条件。

<a id="2026-11-28--固定07チェックポイントの共通バイト検査"></a>
## 2026-11-28 — 固定 0.7 检查点的共用工作测试

兩個 SDK 都會使用相同的输入。 `sdk/fixtures/baseline-session-checkpoint.json` 添加了。包括日本语的Score,准备滑雪和接待事件保持在UTF-8的原行中,并以产品代码和独立组装创建了即时准备后、接待事件后的长度和SHA-256。切断,过长,版本差,空记录,接收记录的重复,Score的变化添加到两条连接的下载和更新测试。

Node 24.19.0 的 42 個源測試成功,Score 改變案例添加後的對象測試也成功。确认了与共同预期值的完整工作合并,并对各损坏案例拒绝、没有额外写作。Python 和正式的 TypeScript 构建尚未执行,语言之间的运行结果不一致。

查看下一个项目的标准资料。固定 5.4.0 `IMPLEMENTATION_PROFILES.md` 第六至第九节分别处理家庭版、操作、范围、依赖和证据。一方面,`sdk/SCOPE.json` 它是独立的开发记录,没有正式的个人资料识别器。下一篇 固定 `ostf-implementation-profile-1.0.schema.json` 从安全阅读的声明开始检查。

<a id="2026-11-28--固定07履歴の条件付き保存"></a>
## 2026-11-28 — 固定 0.7 历史条件保存

基于固定 5.4.0 的状态改造、重送规则和试用转移拖拉机,既存的SDK `EfficientCheckpointStorage` 添加了使用的API。将 Score、预备 snapshots 和接收事件保存在原件中,并在阅读时重新验证。比赛将保留保存的历史,并将其返回,同价重发不会被写入。如果答案丢失,则将确认现有完整的工作组合。

Node 24.19.0 的 41 个源测试成功。对 SQLite 的竞争,接受的重送,回复损失的折磨,重新启动后保持工作。Python 和正式的 TypeScript 构建尚未实施。接下来,将两种语言的存储格式与共同的测试数据相结合,并检查错误的框架和图书馆的拒绝。

<a id="2026-11-28--固定07の状態履歴検証"></a>
## 2026-11-28 — 固定 0.7 的状态历史验证

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 及继承的“Event and authority”规则是两个 SDK 新 API 的依据。该 API 从没有位置的就绪快照验证状态历史，复用已有的认证、Score 固定标识、事件和重传检查，并按接受顺序计算修订、Visit、时钟域及参与者的 Track 分配。它限制输入条数、总字节数和 Visit 遍历次数，并保留每个事件首次被接受时的字节。

Node 24.19.0 的 41 个源测试成功。启动、分配解除、Visit交换、停止后重送和不同时钟域、停止后新状态事件的拒绝。Python 和正式的 TypeScript 构建尚未实施。向持久化,使用现存版比较和一次更新的保存草案在转移德拉夫特中列出。

<a id="2026-11-28--固定07の受理済みイベント再送"></a>
## 2026-11-28 — 固定 0.7 已接受的事件重新发送

根据固定 5.4.0 的继承“事件和权威”和接受的事件重发规则,并添加了对两SDK的接收检查的论点,将主机书的原件传递给主持人。将发行人、会议、分数合并,接收的修正和相同ID的JSON值确认后重新处理。重送保持现有修正,并返回两个输入的完整工作。同一ID的不同值 `SDK.IDEMPOTENCY_CONFLICT`未经记录的旧修正 `SDK.STALE_ARTIFACT` 要是。

Node 24.19.0 的 41 个源测试成功,并确认了空白和顺序变化的同值重发、验证失败、内容冲突、未交付记录的旧事件。Python 和正式的 TypeScript 构建尚未实施。接下来,添加固定 0.7 接收的转移计算,并在多个事件中检查权限、Visit 时钟和分配状态。

<a id="2026-11-28--固定07の状態イベント内容検査"></a>
## 2026-11-28 — 固定 0.7 状态事件内容检查

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 和 `position`此分類上一篇: Event and Authority兩個SDK的接收檢查,以便與分配的參與者和Track、有限Visit上的位置、時鐘不確定、有效速度相匹配,並返回開始、Visit變更、分配、停止的類型。此前提到的Python的条件格式编写错误也被修复了。

在 Node 24.19.0 中,有 41 个源测试成功。未知的跟踪,Visit的来源Tick不一致,Score与不同的速度,没有日历日期拒绝。Python 和正式的 TypeScript 构建尚未实施。接下来,执行验证、Score pin验证后接受的事件ID和完整的JSON值相匹配的历史。

<a id="2026-11-28--固定07の状態イベント受信照合"></a>
## 2026-11-28 — 固定 0.7 状态事件接收

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 基于继承的“事件和权威”,并添加了与0.7状态事件的外部框架相匹配的API,两个SDK。可靠的权限扫描,认证发行人,参与者记录,得分完整工作,有限计划,主机的现有修订,保持原始3输入。添加了重新发行状态事件接收方的例子。

Node 24.19.0 的 41 个源测试成功。如果权限不一致,旧修正,只有Score终点改变,否认虚假发行人。Python 和正式的 TypeScript 构建尚未实施。接下来,将安排状态事件的包装检查和处理收到的ID的重发的接收方历史的合同。

<a id="2026-11-28--distributed-07再発行のスキーマ検査経路"></a>
## 2026-11-28 — Distributed 0.7 重新发布的图表测试路径

`tools/check_native_draft_schemas.mjs` 此外,已添加了固定0.7 架构的 SHA-256 与图书馆相结合下载,并将从 SDK 输出的准备扫描和开始、Visit 更改、分配更改、停止检查的案例。只有固定版本才能在另一个AJV实例中使用。兩個SDK的測試,加上重複和未使用的證據,無限時鐘不確定性,並拒絕不必要的Tick在位置事件。

Node 24.19.0 的目标源测试成功,并确认了图表测试脚本的结构。AJV 2020 模块、Python 和 TypeScript 编译器在此环境中无法使用,AJV 固定 0.7 输出验证、Python 运行和正式构建未进行。接下来,安排出发的固定 0.7 事件的接收和重新检查所需的权限,Score pin,重复事件的规则。

<a id="2026-11-28--distributed-sessionライフサイクルの07再発行"></a>
## 2026-11-28 — 分布式会议生活周期0.7 重新发布

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `event`、`position`、`sessionStateChangedPayload` 与此同时,两SDK都添加了一个API,将试用生命周期作为新的0.7 会议输出。合并认证的发行人、书籍、试验历史和5.4投影评分。開始・Visit 變更不確定使用方的時鐘,分配・停止需要使用方的Performance Tick。停止Tick 作为观察背景输出,重新发送将集成到一个已接受的事件。返回输入记录的工作和重新发布结果。

Node 24.19.0 的 41 个源测试成功,并添加了专门的停止轴承的对象测试也成功。UTC转换、分配解除和Visit交换、停止、缺乏证据的拒绝确认。Python 运行,AJV 固定 0.7 输出测试,正式的 TypeScript 构建未进行。接下来,重新发布的SnapShots和所有事件类型以固定0.7计划进行验证。

<a id="2026-11-28--再生中の割当解除とイベントスキーマ"></a>
## 2026-11-28 — 播放中分配和事件计划

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 基于测试活动的四种形式 `native-session-event.draft-1.schema.json` 更清楚,添加了斯基马生成和结构测试的对象。在两项SDK测试中,Visit在播放中分配和同一字节重发后创建了前进的历史。

在 Node 24.19.0 中,目标源测试成功。返送不消耗改造,并确认分配前的手表安卡将保持。生產工具發出 18 個計劃,並與参考先線相結合。AJV的结构测试,Python运行,正式TypeScript构建没有进行。下面是固定0.7事件接收规则与试验事件的合并方法进行比较,并明确定义可转换的记录范围。

<a id="2026-11-28--distributed-sessionのtrack割当変更"></a>
## 2026-11-28 — 分布式Session的Track分配变化

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 基于继承的“事件和权威”,并添加了任何参与者登记簿到SDK和试用滑板的计划。授权人发出。 `assignmentChanged` 在准备或播放期间将替换固定记录上的参与者跟踪列表。保持访问和手表,拒绝以预备的Snapshot的5.4投影替换初始记录的操作。

Node 24.19.0 的 41 个源测试成功,并在投影时添加了图书一致性的对象测试也成功。准备状态的分配更新、未知参与者、跟踪、位置分配、发行人不一致的拒绝确认。Python 和正式的 TypeScript 构建尚未实施。接下来将重演中的分配解除和后续事件的安卡·修正,以连续的试用生命周期相匹配。

<a id="2026-11-28--distributed-sessionの前方visit切替"></a>
## 2026-11-28 — 分布式会议前面Visit交换

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 而继承。 `COMPLETE_MANUAL.md` 基于“事件和权威”的,在两个SDK中限于邻居Visit的试用转换扩展到前方任何Visit。固定有限计划的顺序和到达前的开始安卡。逆行,转向相同的Visit,拒绝未宣布的对象。更新了 SDK 和 Draft 的描述。

在 Node 24.19.0 的对象测试中,源Tick 返回的第 1 →第 3 次访问的滑落,累积Tick 和修改的更新,逆行和未宣布的Visit 拒绝的确认。Python 运行和正式的 TypeScript 构建未执行。接下来是固定版本。 `assignmentChanged` 試驗的參與者帳簿的差異,具体化權限和分配合同。

<a id="2026-11-28--distributed-sessionのイベント再送"></a>
## 2026-11-28 — 分布式会议活动重新发布

固定 5.4.0 `SPECIFICATION.md` 二、十节,`schema/ostf-distributed-session-0.7.schema.json`、`COMPLETE_MANUAL.md` 以“事件与权威”为主。在两SDK的试用生命周期中,修正了接受事件的完整拜特重发停止后也被视为接受。返送不更新状态版本或直前事件,如果同一ID的字符不同 `SDK.IDEMPOTENCY_CONFLICT`如果您使用新的 ID 旧状态 `SDK.STALE_ARTIFACT` 返回。接收件数量和尺寸限制也适用于重送。

在 Node 24.19.0 中,一个目标测试成功。停止前后重送,旧事件的顺序和工作岗位,空白只改变了相同的ID,新旧事件确认。Python 和正式的 TypeScript 构建尚未实施。接下来,试验的邻近Visit转移和固定版本的前滑。

<a id="2026-11-27--special-tracksの移行事前診断"></a>
## 2026-11-27 — 特殊轨道的过渡前诊断

固定 5.4.0 `COMPLETE_MANUAL.md`基于“Special Tracks Profile 1.0.0”第2至第5节的测试将其与两SDK的过渡预测相连。单一核心将返回专门的诊断,OSTFP `plan-migration` 和 `migrate-draft` 相同的输入标识符、ScorePass、`/specialTracks`在JSON上报告与冲突点的诊断。保持输入ZIP,如果不可转移,则不会产生输出ZIP。

在 Node 24.19.0 中,有41次源测试成功,确认了CLI的终端代码1、诊断、输入保留和输出点缺席。Python 运行和正式的 TypeScript 构建未执行。接下来,将分布式会议 0.7 的转移和试用生命周期的边界,以记录和固定规则为照。

<a id="2026-11-27--special-tracksの試作移行と54逆投影"></a>
## 2026-11-27 — 特殊轨道的试用转换和5.4逆投影

兩個SDK的單一核心和OSTFP測試轉移和逆投影,適用了Special Tracks的参考和ID衝突測試。固定 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0”第2至第5节,以及试用转移拖拉机的保留条件。TypeScript 的起源例子显示, 5.4 → 试用→ 5.4 的分数完全符合字符,并且从历史中原来的 OSTFP 也将以完整字符恢复。与不同标题ID的冲突在转移时和逆投影时被两方拒绝。

Node 24.19.0 的 41 个源测试成功。Python 同等测试已被描述,运行和正式的 TypeScript 构建未进行。接下来,在Converter的预定中显示此拒绝原因,使用户能够在出发前确定解决点。

<a id="2026-11-27--任意core機能のid宣言と局所id"></a>
## 2026-11-27 — 随机核心功能的ID声明和局部ID

固定 `schema/ostf-5.4.0.schema.json` 和 `COMPLETE_MANUAL.md` 继承Core第11、73至78节,并添加了Phrase Library、Presentation、Clip Choices、Generation Process和曲的Scale,并将其添加到SDK的Special Tracks冲突测试中。碰撞消息包含 JSON Pointer 的声明点。Phrase Template 中的笔记、虚假文档 ID 和参考先 ID 不被视为冲突。

在 Node 24.19.0 中,一个目标测试成功。与 Template、Role Definition、Candidate的冲突、本地笔记、文档ID、参考的同名允许。Python 和正式的 TypeScript 构建尚未实施。下面是 5.4→6.0 试用→5.4 路径中可以保持特殊轨道和声音,并检查已阅读的核心参考。

<a id="2026-11-27--段階別validatorのspecial-tracks検査"></a>
## 2026-11-27 — 步骤 Validator 的 Special Tracks 测试

兩個 SDK 的步驟OSTFP Validator 和單核心的 CLI `special-tracks` 添加了。接下來檢查 Take Group 後,通過時轉向Interchange。固定 `schema/ostf-5.4.0.schema.json` 放下声明,并将歌曲的分类、信用、调性变化、声音曲线、phoneme、历史记录等添加到ID冲突的对象中。固定版本 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0”第2节和继承Core的“11”。基于“Global Core ID Uniqueness”。

TypeScript 对象测试确认了正常的OSTFP 通行和与歌曲分类相冲突的阶段诊断和输入 ZIP 的完整比特保持。Python 和正式的 TypeScript 构建尚未实施。接下来,我们确定了在Phrase Library、Presentation、Clip Choices等中的声明与本地ID和参考区分的规则。

<a id="2026-11-27--special-tracksの所有関係とostfp往復"></a>
## 2026-11-27 — 特殊轨道的所有权关系与OSTFP之旅

固定 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” 第2、4节和继承Core的“11”。基于Global Core ID Uniqueness,Voice、Alignment和VocalPerformance的参考处理与现有试用Core在SDK上共享。Special Tracks ID 与 Notes、Clip、Direction、Voice 和 Visit 等核心声明相匹配。扩展或其他个人资料中的ID、参考对象本身不被添加到此附件。

在 Node 24.19.0 中,有 41 个源测试成功,并在OSTFP 返回案例添加后,对象测试也成功。与 Note ID 碰撞,未知的 VocalPerformance 笔记,OSTFP 旅行后确认了Score 的完整字符。Python 和正式的 TypeScript 构建尚未实施。接下来的步骤是连接到Validator,从固定程序中将Core ID 声明点排出,并补充未响应的声明。

<a id="2026-11-27--special-tracks参照検査"></a>
## 2026-11-27 — Special Tracks 参考测试

从19个家庭的记录开始,独特的测试没有注册的Special Tracks。固定 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0”第3至5节 `schema/ostf-special-tracks-1.0.schema.json` 基于,在 SDK 两者添加了文本和语音过滤器,语音声明,从Chorus到语音的参考检查API。保持原始核心工作。

在 Node 24.19.0 中,一个目标测试成功。前面参考,不同 lyrics 文档属的Voice拒绝,Lyrics 声明不能成为Chorus的成员。Python 运行和正式构建尚未实施。接下来,我们将检查与整个Core的ID冲突和VocalPerformance的所有权关系,并继续对包装进行旅行验证。

<a id="2026-11-27--生成候補の採用前依存検査"></a>
## 2026-11-27 — 生成候选人招聘前依赖测试

正常生成候选人和Render替代候选人的两项招聘API在保存之前获得了共同的结果验证。任何外部资产留下的候选人,即使提供正确的Context ID `SDK.UNRESOLVED_RESOURCE` 回来,并添加到两SDK的测试,SQLite检查点的版本,项目的完整比特和招聘记录是相同的。基于规格的固定 5.4.0 `COMPLETE_MANUAL.md`3.2 History-free context snapshot 和试用转移拖拉机的依赖条件。

在 Node 24.19.0 中,一个目标测试成功。Python 运行和正式的 TypeScript 构建未执行。接下来,关于19个家庭的规则继承和试验应对,将从图书馆重新审查公开准备不足的验证、文件和实施。

<a id="2026-11-27--試作context証拠と生成利用時の依存検査"></a>
## 2026-11-27 — 试用Context证据和生成使用时依赖测试

固定 5.4.0 `COMPLETE_MANUAL.md`已将“3.2 History-free context snapshot”与 6.0 迁移草案核对。两个 SDK 均保留原型 Context 证据完整的字节标识。当用作请求基准或结果时，会拒绝外部素材、未绑定的声明、无法解析的素材使用及不透明的必需文档。对于包含可选外部素材的派生 ZIP，证据核对通过，而创建请求或结果时会 `SDK.UNRESOLVED_RESOURCE` 将测试添加到两种语言。

Node 24.19.0 的 40 個來源測試成功。返回案例添加后,对象测试1件成功。Python 和正式的 TypeScript 构建尚未实施。接下来,试验候选人的招聘入口确认依赖测试适用的范围,并反映在适当性记录中对候选人进行。

<a id="2026-11-27--generation-exchangeと試作移行の閉包確認"></a>
## 2026-11-27 — Generation Exchange 和试用转换的封闭验证

从固定例子10和11中,在两种语言中创建了附属例子,并添加了未经格式使用的无关指数声明,并将其添加到输入者的DSP。子,父母,Submit的直径和长度重新计算,并添加了测试,以确保所有现有图表参考都可以解决。固定 5.4.0 `COMPLETE_MANUAL.md`基于“3.2 History-free context snapshot”的常见测试,TypeScript的Submit 和 6.0 试用Context 都无法创建。 `SDK.UNRESOLVED_RESOURCE` 我把回来。

Node 24.19.0 的 40 個來源測試成功。转移的阿塞션添加后,目标测试1次成功。Python 和正式的 TypeScript 构建尚未实施。接下来,将直接创建的6.0试验的外部Context证据证明的范围与转换器关闭的5.4扫描应用的条件相匹配。

<a id="2026-11-27--組み込み生成スナップショットの閉包"></a>
## 2026-11-27 — 集成生成Snapshot的包装

固定例子10的输入器Manifest添加任何外部资产描述器的衍生例,并以两种语言创建。更新外部Manifest和Generation的ZIP黑客长度,保持传统音乐资产的状态,TypeScript的步骤Validator `SDK.UNRESOLVED_RESOURCE` 回来并确保保持输入。固定 5.4.0 `COMPLETE_MANUAL.md`根据《3.2 History-free context snapshot》的规定,在两SDK的Generation Exchange和Validator共享的阅读路径中,无参考的宣布资产也需要内部连接。

Node 24.19.0 的 39 个源测试成功。Python 和正式的 TypeScript 构建尚未实施。接下来,我们将直接确认对未引用的宣布资产的转换路径拒绝,并确认与6.0试用转换的封锁检查的响应。

<a id="2026-11-27--生成コンテキスト照合と親の任意外部素材"></a>
## 2026-11-27 — 生成背景照和父母任意部分资产

固定Manifest 1.4 的外部资产描述中没有所有文件的信息。兩個SDK,父母的未解決 `onMissing: "warn"` 它留在测试结果,并修正以确认音乐所有者的内部连接所需的资产。与外部资产的Snapshot的拒绝保持。根據是固定的。 `schema/ostf-package-manifest-1.4.schema.json` 是的 `#/$defs/externalAsset`、`GENERATION_INTEGRATION.md` 第五章 和 `COMPLETE_MANUAL.md` 此分類上一篇: 3.2 History-free context snapshot

在固定例10中,TypeScript确认了如果父母添加任何外部描述,并拒绝在DSP因素的内部连接除外。Node 24.19.0 的 39 个源测试成功。Python 测试已被描述,运行和正式的 TypeScript 构建未执行。下面是将外部描述子放在Snapshot侧的衍生例子,将关闭依赖关系的要求重新检查。

<a id="2026-11-27--生成コンテキストのdsp素材差分"></a>
## 2026-11-27 — 生成背景中的 DSP 资产差异

从固定 5.4.0 的例子 10 到父母的 FIR 因子 1 个更改,并将 DSP 资源、Manifest 资产和 DSP 文件 SHA-256 相互更新的衍生例添加到 SDK 的两项测试。保留了 Score、Production、Expression 和原始的 snapshots。在父母和Snapshot的两者中,相同的资源ID在不同的字符串中解决,步骤Validator `SDK.STALE_ARTIFACT` 我把回来。根據是 `docs/GENERATION_INTEGRATION.md` 第五节。

在 Node 24.19.0 中,有 39 个 TypeScript 源测试成功。Python 和正式的 TypeScript 构建尚未实施。以下是关于同节的历史例外规则,如果未解决的无意外资产仅属于父母历史,并根据固定Manifest的计划比较音乐依赖的情况。

<a id="2026-11-27--固定版ostfpの生成コンテキスト照合"></a>
## 2026-11-27 — 固定版OSTFP的生成背景

固定 5.4.0 `docs/GENERATION_INTEGRATION.md` 第五章 和 `schema/ostf-generative-music-1.1.schema.json` 基于此,两SDK的步骤Validator添加了 generation-context。与现有专用API共享合并处理,并在结构和参考检查后使用相同的父母项目。故障时,返回文件通道、JSON Pointer、SDK诊断代码,并保持输入ZIP的完整字符。继承的规则要求没有任何变化。

在 Node 24.19.0 的源 CLI 中,固定案例03、04、05、09、10、12 未经诊断。10 和 12 到达了 generation-context。从固定例子10到父母的Expression仅改变的衍生例子被添加到两种语言测试中。TypeScript 源测试成功了 39 个,结果例子 `SDK.STALE_ARTIFACT` 并确认了入口工作。19 家人的记录也被确认了。Python 的运行和正式的 TypeScript 构建尚未执行。接下来,只使用 DSP 的依赖资产变化的衍生例子,以确保每个连接是否有效。

<a id="2026-11-27--試作履歴スナップショットの復元"></a>
## 2026-11-27 — 试用史Snapshot的恢复

在 SDK 中的两者都选择了历史 ID 的试用OSTFP,并添加了一个 API 将单独的 ZIP 顶限和识别符合并返回原始完整的字节。转换器的 restore-snapshot 以现有独家输出程序编写结果。试用版的历史是指定的操作,固定版本的转换源由 restore-source 处理。

在使用 Node 24.19.0 的实验转换器的npm包的离线引入后,确认了历史恢复、不存在的ID、现有输出拒绝和破碎的Render历史的跟踪。Python 和正式构建尚未验证。接下来,将各个标准家庭的释放准备,以应对高优先级合适性不足。

<a id="2026-11-27--render来歴の段階追跡cli"></a>
## 2026-11-27 — Render 歷史的階段追蹤 CLI

兩個SDK的Converter 添加了 trace-render DRAFT.ostfp RENDER_ID [--max-hops N]。通过现有历史测试,将Score编辑和转换,限制历史ZIP的段数、累积档案长、累积扩展长。到达固定版本,未连接的历史,直到中途的合并分为状态,以JSON返回合并的段和诊断。

TypeScript 源测试成功了 38 次。固定案例05的衍生案例中,确认了3段来史、1段上限的途中结果、未连接、负引数拒绝、输入比特保持。Python 没有时间。Python 和正式构建尚未验证。接下来,检查已安装的路径和试用历史的完整工作恢复。

<a id="2026-11-27--不正render来歴の配布cli検証"></a>
## 2026-11-27 — 虚假的Render传记分布CLI验证

从现有试用替代例子中,Production的Digest是有效的,但Render不存在的历史ID指示衍生ZIP,并添加到安装的CLI的Smoke验证。兩個SDK的CLI,即使無法開始接收歷史等包裝版本差異,也會在JSON上返回無效和SDK診斷。在此情况下,文档通道和点数将成为零。

使用 Node 24.19.0 的试用转换器引入了 npm 包,并确认了虚假历史ID、没有转换记录、包装版本差异和输入维持。Python 和正式的 TypeScript 构建未被验证。接下来,添加了多个历史的Render历史阅读CLI。

<a id="2026-11-27--移行済みrenderのcli照合"></a>
## 2026-11-27 — 已转移的Render的CLI

兩個SDK的Converter 添加了 verify-render-migrations DRAFT.ostfp。将转移源的Render记录与现有单一Validator相结合,并以JSON返回可验证的Render的原 ID、历史ZIP、存储的输出识别和诊断。如果没有可识别的记录,则将返回缺席。输出文件或重新排序不会发生。

TypeScript 源测试成功了 38 次。固定案例05的衍生案例重新发布Render与SDK结果和CLI结果一致,输入ZIP的完整字节保持,没有转移记录的情况下确认了缺席。Python 没有时间。Python、正式构建和异常历史的CLI测试未被验证。接下来,将扩大不正当历史的诊断例和分配物的验证。

<a id="2026-11-27--converterのaudio-render再発行オプション"></a>
## 2026-11-27 — 转换器的Audio Render重新发布选项

在 SDK 的 plan-migration 和 migrate-draft 中添加了 --reissue-audio-renders。计划和输出的 JSON 包含选项值。--archive-reproducibility 将被字面承认,拒绝重复指定相同的选项。使用现有试验转移的可否定判断,在重新发行时保留存储的输出比特和旧ZIP。

TypeScript 的 38 個來源測試成功。基于固定例05创建的音频模型衍生例,确认了默认拒绝、明确重新发行、SDK和CLI的完全输出一致、重复引数拒绝。Python 没有时间。Python 和正式构建尚未验证。接下来,添加了通过CLI阅读和验证已转移的Render历史的路径。

<a id="2026-11-27--converter-cliでの計画確認と試作移行"></a>
## 2026-11-27 — 在 Converter CLI 中确认计划和测试转换

在 SDK 的 Converter 中,添加了 plan-migration 和 migrate-draft。JSON 包含转移元识别、对象版、转移可否及诊断。如果需要在默认路径上重新发行证据,则不能输出,只有明确的 Reproducibility 文档可以通过 --archive-reproducibility 进行记录。创建时使用现有独家输出处理。

固定案例09的默认拒绝、明确的历史化伴随的计划和转移,以Node的源CLI进行了原始ZIP的完整拜特恢复。使用实验转型包的npm包的离线引入后,也确认了转移、拒绝和恢复。正式的TypeScript构建和Python尚未验证。接下来,我们将检查CLI和固定例子,可以说明Audio Render的重新发布。

<a id="2026-11-27--converter-cliでの移行元復元"></a>
## 2026-11-27 — 在 Converter CLI 中恢复转换元

兩個SDK的ostf-convert 添加了 restore-source DRAFT.ostfp OUTPUT。将独立的默认ZIP上限应用到历史,并输出已测试的原始ZIP。使用与现有转换器相同的独家输出处理,成功报告中包含历史ID和原始ZIP识别符。

使用 Node 24.19.0 的实验转换器在线引入了本地npm包,并确认已安装的Validator、原始提取、转换元ZIP的完整字符恢复和现有输出拒绝。正式的TypeScript构建、Python运行时间和轮子确认未进行。接下来,从转移计划的确认中添加CLI路径,以创建试用ZIP。

<a id="2026-11-27--共有素材の保持と移行元zipの復元"></a>
## 2026-11-27 — 共享资产的保留和转移的ZIP恢复

兩個 SDK 都會發現從測試OSTFP 的 Migration.sourceHistoryId 起源的 1.4.0 OSTFP,並添加一個 API,在另一個 ZIP 上限和識別子連結上返回完整的字符。在固定例09的衍生例中,我们将Reproducibility和Score的资源绑在同一资产上,并确认只有Score的资产在历史化后可以通过现有集合解决。专用资产将留在ZIP历史上。

TypeScript 源测试成功了 38 次。固定案例和衍生案例的恢复字符一致,并确认了内部ZIP的上限。Python 没有时间。Python 和正式构建尚未验证。接下来,将转换器 CLI 连接到原始 ZIP 恢复以验证分配物品。

<a id="2026-11-27--reproducibility履歴と新規対象の分離"></a>
## 2026-11-27 — Reproducibility 历史与新对象的分离

根据固定 5.4.0 的 REPRODUCIBILITY.md 和试验历史规则,添加了一个转换选项,将明确指定的 Reproducibility 文件保留到前 ZIP。从试用版的现行集合中删除与旧文件、附属文件和其他文件不共享的附属资产。对新对象的外部证据具有新的ID和无名,不重写旧观测。预定的转移拒绝仍在继续。

TypeScript 源测试成功了 38 次。固定例09确认了新的证据、旧文件的标识符、旧ZIP的完整比特、专用资产的历史化。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将进一步检查共享资产的保留,并明确地安排出原始ZIP的路径。

<a id="2026-11-27--expression履歴不一致と後続候補の検証"></a>
## 2026-11-27 — Expression 历史不一致与后续候选人验证

兩個SDK的固定例子12的衍生測試添加。历史 ZIP 中缺乏或修改的表达报告,即使Manifest 和历史 数据集合相同,则拒绝取消现有报告的候选人。从固定例子中明确保持历史的候选人从采用的结果中创建了下列笔记变更候选人,并确认原来的历史ZIP的完整工作符合。

TypeScript 源测试成功了 38 次。Python 没有时间。Python 和正式构建尚未验证。下面是固定例09的Reproducibility观测史和新对象识别器连接的重新发布的准备。

<a id="2026-11-27--履歴保持を伴うexpression報告の整理と候補採用"></a>
## 2026-11-27 — 与历史保持的Expression报告安排和候选人招聘

兩個SDK的試用候選人組成,只要召喚者透露文件的路徑,還添加了取消舊Score的 authored-fixture 報告從目前的候選人的集合的選項。转换器的固定 1.4.0 历史 ZIP,其表达文件的通道和报告的整体一致性要求。候选人的验证将重新确认相同的条件,不允许历史ZIP或其他实际工作变更。没有新的评估结果。

TypeScript 源测试成功了 38 次。在固定例12中确认了默认拒绝、保持明确的历史、笔记变更1件、候选人招聘。Python 没有时间。Python 和正式构建尚未验证。接下来,添加了未来的报告缺席和内容发生变化的情况下的负例。

<a id="2026-11-27--移行済み要求の候補とexpression報告の再発行"></a>
## 2026-11-27 — 已转移的申请人和Expression报告的重新发布

对于固定例12而言,已转移的输出内容为标准创建了针对整个先头笔记的新要求,仅手动更改了点数。确认,申请人被拒绝,因为需要重新发布Expression.json的报告。添加了文件通道和相关字段,并保持了传统的SDK诊断代码。当未能创建候选人时,我们确认招聘商店的旧ZIP和接收历史没有改变。

TypeScript 的 38 個來源測試成功。Python 没有时间。固定案例12的候选人出力和招聘,由于Expression报告的重新发布未实施未达成。接下来,将设计明确的重新发布和历史化,将报告的清晰度与原证保持相结合,并将其连接到候选人创作。

<a id="2026-11-27--移行済みcontextを基準とする新規要求"></a>
## 2026-11-27 — 已转移的Context基准的新要求

兩個SDK都加入了與試用Context和原來的候選人相結合的來自歷史後,創造新的要求的API。跟踪、点击范围和指示从呼叫源中明确输入,拒绝重复使用过去的要求ID。将试用ZIP和外部接口固定到相同的获取字符,并单独返回要求和历史。

TypeScript 源测试成功了 38 次。从固定例12创建的试用要求重新验证,并确认拒绝新的指示、外部联系人识别和历史要求ID。Python 没有时间。Python 和正式构建尚未验证。接下来,将这些要求基于合成的候选人和结果,并检查编辑范围和招聘界限。

<a id="2026-11-27--新規contextとgeneration候補の来歴照合"></a>
## 2026-11-27 — 接下来的Context和Generation候选人

兩個SDK都添加了一個與新Context和過去候選人明確指定相匹配的API。选择的候选人的标准/输出Context,返回旧项目和Generation文件的标识符、要求、候选人、Context ID、新内容和试用ZIP的标识符。验证历史ZIP一致性,从旧SnapShot重新运行试用转移,并将输出识别符合并。请求内容的复制或招聘不会进行。

TypeScript 源测试成功了 38 次。例如12的输出与Context一致,并确认拒绝相同的新文件符合标准Context的情况。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将检查新背景为明确创造的试验要求标准使用的路径。

<a id="2026-11-27--移行スナップショットからの新規context作成"></a>
## 2026-11-27 — 從轉移 SnapShot 創建新文脈

兩個 SDK 都指定了固定 5.4.0 歷史文脈,並添加了一條路徑,將已整合的原始幻灯片轉移到現有的測試轉移處理,創造新的外部世代文脈。要求新的ID,并将旧的SnapshotZIP保持在历史上。以前的项目要求和候选人将被视为历史记录,而不会复制到新的文档。

TypeScript 源测试成功了 38 次。固定例12的输出Context创建的新背景与现有证据Validator相结合,确认历史ZIP的完整字符和ID拒绝重复使用。Python 没有时间。Python 和正式构建尚未验证。接下来,将新背景明确输入的重新发行操作与过去要求和候选人的识别符相关。

<a id="2026-11-27--過去のgeneration要求候補とcontextの対応"></a>
## 2026-11-27 — 上一代的要求、候选人和Context的响应

固定 5.4.0 的 GENERATION_INTEGRATION.md 和 ostf-generative-music-1.1.schema.json 的请求和候选人,并添加了要求和候选人的参考簿,以便准备重新发布 SDK。符合要求的标准Context、候选人的原要求和标准、出力Context。参考缺陷、标准内容不一致、Snapshot测试所产生的诊断分辨和返回。

TypeScript 源测试成功了 38 次。固定案例10和12确认了要求和候选人的响应,前Snapshot上限的诊断传输。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将从转换的音乐幻灯片中实施创建新一代文档的步骤。

<a id="2026-11-27--generation文脈の再発行準備"></a>
## 2026-11-27 — 重新发布世代背景

基于固定 5.4.0 的 GENERATION_INTEGRATION.md,将过去的Context和SnapShot相匹配的计划API添加到两个SDK。从证据提取结果来应对原始项目资源、完整的工作识别器、过去的 activeContextId、Score/Production的黑客和个别诊断。将独立的ZIP上限应用到Snapshot。過去的活性指定不被採用為現在的主張,轉移可用性符合原來的計劃。

TypeScript 源测试成功了 38 次。固定例 10、12 的 snapshots 和上限超越相匹配。Python 没有时间。Python 和正式构建尚未验证。接下来,确认原始要求、候选人记录和Context的响应,并将其连接到创建新的Context。

<a id="2026-11-27--移行前の証拠素材の台帳"></a>
## 2026-11-27 — 转移前证据资产的记录

按照固定 5.4.0 的 PACKAGE_AND_MIGRATION.md 第 3 节,通过两SDK 的证据提取,将文件通道和资源类型、ID 与Manifest 连接。資源宣言,重生可依賴的ID,連結資源的資產通道和完整的退款。未束缚的资源也保持声明,并不会获得URI。

TypeScript 源测试成功了 38 次。固定例子09、10、12 与资源ID、资产的哈什和长度、完整比特相匹配。Python 没有时间。Python,正式构建,证据的重新发布未经验证或实施。接下来,将Generation的背景纳入起点,将提取的识别符纳入一个明确的重新发布计划。

<a id="2026-11-27--固定例の移行判定と証拠抽出"></a>
## 2026-11-27 — 固定案例转变判决和证据提取

固定 5.4.0 的例子02 添加到单一核心的完整字符返回案例中,并将例子09、10、12 添加到需要重新发行证据的情况下。兩個SDK的新API,除了轉移計劃之外,還會返回需要重新發行的Reproducibility・Generation文件的原件和識別符。输出是测试结果,可转换到试用版的可根据现有规则确定。

TypeScript 源测试成功了 38 次。例02的逆投影的完整字符一致,例09、10、12的固定ZIP识别,对文档的完整字符,未重新发行的转移拒绝确认。Python 运行时间和正式的 TypeScript 编译器不适用,Python 和正式的构建器未被验证。接下来,将从证据文件中提到的资产记录,并将其连接到重新发行程序。

<a id="2026-11-27--インストール済みsdk-cliの検証手順"></a>
## 2026-11-27 — 已安装的SDK CLI验证程序

添加 tools/check_installed_sdk_clis.mjs。从安装的npm包中组建验证OSTFP,并将Validator、Converter的原始字母和识别器和现有输出的非上文结合在不同的目录中。如果您已转移到 Python 虚拟环境,则从安装的 meta 数据中识别console_scripts,并执行相同的输入和预期值。

Node 24.19.0 的实验转换器提供的临时JS 通过 npm pack 和 npm install 推出,安装的 npm 路线的 Smook 验证成功。官方的TypeScript 5.9.3编辑器无法使用,并且在新的离线现金中不存在。Python 没有时间。正式建造、型测试、Python wheel 尚未验证。没有发送到任何分配记录。

<a id="2026-11-27--原本抽出converter-cli"></a>
## 2026-11-27 — 原始提取Converter CLI

并将 ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT 添加到两个 SDK。重新利用现有的原始提取API和Validator的输入限制,并在同一父母指南中写下临时输出后,通过硬链接的独家创建确定。保留现有输出,并在新输出成功时返回 JSON 的标识符。

Node 24.19.0 源测试 38 次成功。在 Converter 子过程中,确认了原始字符和标识符、现有输出拒绝和留字符。Validator 的固定例子04 和 Converter 的帮助也被确认。Python 添加了实施和测试,但没有运行环境。正式建造和安装的CLI未被验证。接下来,将从包装中进行验证,使两种CLI可重复。

<a id="2026-11-27--interchange保持原本の抽出と損失参照"></a>
## 2026-11-27 — Interchange 保持原始提取和损失 参见

固定版Interchange的源与损失,以及COMPLETE_MANUAL.md的Interchange第2、第5节。兩個SDK都指定了OSTFP的源 ID,並加入了原始預備宣言和連結黑客的操作,以返回原始字符。损失记录的Mapped·approximated转换点与模型参考里佐尔栏连接。被遗弃的参考将保持为历史。

TypeScript 的 38 個來源測試成功。确认了原始的完整的字符和标识符,不存在的源,无法解决的地图参考和omitted保持。Python 没有时间。Python 和正式构建尚未验证。接下来将保留原始提取物连接到Converter CLI,以保护输出先的现有文件。

<a id="2026-11-27--interchange変換記録と損失申告"></a>
## 2026-11-27 — Interchange 转换记录和损失声明

固定版 COMPLETE_MANUAL.md 的Interchange 第 5 节和 schema/ostf-interchange-1.0.schema.json 的Conversion Loss 相匹配。在SDK中,检查损失行的必需字符列、分区、重度、原文参考和在semanticSubset中表示的各个特征的响应记录。宣布存储输出的OSTFP将其资源束缚,byteIdentical的存储输出将与保存原始黑客相匹配。外部输出的实际工作测试和转换的执行在这个阶段之外。

TypeScript 源测试成功了 38 次。未登记的特性,无法解决的原材料,输出束缚缺乏,byteIdentical的黑客不一致确认。Python 没有时间。Python、正式构建和所有符合标准未被验证。接下来,我们将检查损失线的模型转换先和保存原始使用的输出操作。

<a id="2026-11-27--interchangeロケータの構文と元バイト範囲"></a>
## 2026-11-27 — Interchange 路由器的结构和前工作范围

固定版 COMPLETE_MANUAL.md 的Interchange 3 至 4 节和 schema/ostf-interchange-1.0.schema.json 的Locator 相匹配。在SDK中,检查路由器的形状、byteRange和midiEvent的十层文本、pageRegion的正规化坐标以及名称空间的字符串类型。OSTFP 可以从 OSTFP 获取的原材料的实用范围相匹配,而 stale、unresolved、conflicted 范围不会再适用于现有任务。XPath 包含的任何选择器都不会运行。

TypeScript 源测试成功了 38 次。长度零,终点,仅仅超越范围,确认保持作为钢。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将查看固定版Interchange的转换记录和损失记录中的资源参考。
