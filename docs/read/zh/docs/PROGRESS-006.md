<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-006.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-006.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-006.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-006.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 501–600

<a id="2026-11-28--候補renderの履歴検証cli"></a>
## 2026-11-28 — 候选人Render的历史验证CLI

兩個轉換器 `verify-candidate-render` 添加了。保留Render和两个证据的输入从CLI重新发行到候选版本,并确认两CLI的候选ZIP和历史的重复结果相匹配。编辑Manifest 被 CLI 拒绝在 STALE_ARTIFACT 中。这次是CLI考试。接下来的工作将与保存Render的候选人转换和历史验证分发CLI也进行。

<a id="2026-11-28--候補ostfpへの変換を両配布cliに追加"></a>
## 2026-11-28 — 加入候选人OSTFP转换为两分配CLI

`ostf-convert migrate-candidate` 添加了。隔离安装的npm和wheel固定案例04由来的草案转换,报告,输出工作,现有输出的非上文。保存Render 选项已向 CLI 发布,但此分配测试不包含保存Render 输入。當地記錄 `artifacts/sdk-distribution-Oj3eSi/verification.json`是的。接下来的项目将使候选人Render的历史验证能够通过CLI进行操作。

<a id="2026-11-28--隔離配布版の候補validatorを検証"></a>
## 2026-11-28 — 隔离分配版的候选人Validator 检查

在安装的npm从固定案例04产生候选OSTFP,并确认从分布的npm和轮子的CLI的版本、长度、SHA-256与相同的报告返回。已确认,如果将固定 5.4 交付给候选模式的拒绝,并在正常模式接受。當地記錄 `artifacts/sdk-distribution-W5jJ4K/verification.json`是的。这次,我们进行了CLI和OSTF Tools的分布测试,并且没有重新执行计划测试。接下来的项目将使候选人包的转换能够从分布CLI操作。

<a id="2026-11-28--両validator-cliから候補ostfpを検査"></a>
## 2026-11-28 — 兩個 Validator CLI 的候選人OSTFP 檢查

`--candidate` 添加,并从候选人Reader的结果返回版本和档案评分的共享 JSON 格式识别器。接入案例04的候选人,两CLI的报告一致。固定 5.4 案例在候选路线上被拒绝,并确认通过现有 CLI 路线接受。接下来的项目将安装候选人的测试,并添加到CLI的分配考试。

<a id="2026-11-28--studio受入用の候補ostfpを生成"></a>
## 2026-11-28 — 创建工作室接收的候选人OSTFP

隔离安装的npm从Portable DSP例04的候选人写出并产生 `expected.json` 确认其长度 SHA-256 与实际文件相匹配。工作室 `7e1dbd8` 预览的接收差距为 1.0.0 至 1.2.0。2.0.0 候选人的产品接收未进行。接下来的项目是处理候选形式的产品路径的实施和接收。

<a id="2026-11-28--配布検証に候補スキーマの識別情報を固定"></a>
## 2026-11-28 — 将分配验证的候选人斯基马的识别信息固定

隔离分配测试重新进行,并在考试前后确认候选带16文件的长度与SHA-256相匹配。當地的 `artifacts/sdk-distribution-4tQCc9/verification.json` 从npm,wheel,草案19文件,候选16文件重新审查。考验副本的候选人Core相同长度的案例被拒绝,SHA-256不一致。接下来的项目将符合官方版本的分发结构和产品接收的证据。

<a id="2026-11-28--配布版sdkで候補ostfpの適合試験"></a>
## 2026-11-28 — 在 SDK 中分布式OSTFP 候选人合格考试

`check_sdk_distribution.mjs` 加入了候选人考试,在隔离环境中安装了新的npm和wheel。候选人执行了15个计划,固定案例03至05的转移,候选人资产绑定,嵌入证据,准备会议,草案合适性和现有CLI和OSTF工具考试也通过。當地記錄 `artifacts/sdk-distribution-Lw4uSX/verification.json`是的。接下来的项目将候选人计划的身份信息也固定在分配验证记录中。

<a id="2026-11-28--埋込証拠の改変拒否と保存renderとの併用"></a>
## 2026-11-28 — 嵌入证据的修改拒绝和保存与Render的结合

兩個SDK都拒絕改變了世代證據的對象,並更新了描述的SHA-256的候選人ZIP。在两种证据和保存Render结合的转型草案中,一个历史记录保持了原始ZIP,并在两个SDK中与候选ZIP的SHA-256一致。历史上的重新发行文件也通过了。接下来的项目将适用于候选人的合适考试分发SDK。

<a id="2026-11-28--generationreproducibilityの埋込証拠を候補へ再発行"></a>
## 2026-11-28 — Generation・Reproducibility的入门证件重新发送给候选人

候选人系列OSTF-Package-Evidence 0.1.0 添加到图书馆、候选人计划和SDK。在两项有证据的草案中,确认了前ZIP的完整工作保持,两项证据都指向同一候选人Manifest的射影,Reproducibility是未知的,两SDK的候选人ZIP的SHA-256一致。考验了15个候选人。接下来的项目是修改的候选人证据和保存Render相结合的案例验证。

<a id="2026-11-28--準備済みdistributed-sessionを候補ostfpへ移行"></a>
## 2026-11-28 — 准备好将分布式会议转移到候选人OSTFP

候选人系列是OSTF-Prepared-Distributed-Session 0.1.0,并在两SDK中实施了准备的Snapshot的转换和重新录制。JSON 数字托克的重新排序中产生的语言差异被转换为版本托克的范围编辑,并解决了。候选人14计划,参见候选人Score,确认了相同的候选人ZIP的SHA-256。接下来的项目是对Generation和Reproducibility的嵌入证据的回应。

<a id="2026-11-28--保存renderの候補zipを草案履歴から検証"></a>
## 2026-11-28 — 保存Render的候选人ZIP从草案历史验证

兩個SDK選擇的草案歷史在獨立的ZIP上限開放,重新發行並添加了一個API,將候選人的整個ZIP識別符合成。确认了两SDK的重复一致,在TypeScript中超越历史上最高限度和拒绝修改Manifest。接下来的项目将符合未确定的候选版的活跃文件合同。

<a id="2026-11-28--保存renderを候補ostfpへ明示的に再発行"></a>
## 2026-11-28 — 保存 Render 向候选人 OSTFP 明确重新发布

兩個 SDK 加入保存 Render 的重新發行。保持原始的ZIP,音频工作,现有历史,并将新的Render与候选人分数连接起来。在同一草案输入中,两SDK的候选人ZIP的SHA-256一致,并在TypeScript考试中结合了历史和声音的完整比特。接下来的项目是从候选人Reader的历史中重新发布的路径。

<a id="2026-11-28--候補ostfpの移行対象と拒否ケースを検証"></a>
## 2026-11-28 — 候选人OSTFP的转会对象和拒绝案例检查

通过草案将固定案例03、04、05从两SDK转换为候选版,并确认候选ZIP的SHA-256一致和资产史的完整工作保持。具有活跃的Generation证据的ZIP草案在两SDK中都被拒绝。包含保存Render的输入拒绝已在TypeScript的现有Audio Model测试中确认。接下来的项目将创建保存Render的候选转会规则和验证。

<a id="2026-11-28--両sdkで草案ostfpを候補版に変換"></a>
## 2026-11-28 — 在SDK中将OSTFP草案转换为候选版

固定案例04转移到草案,确认两SDK的候选转换将返回相同的ZIP标识符。候选人重新阅读ZIP,保持原始、资产、现有历史的完整比特,并与更新Manifest和Score结构相结合。接下来的项目将延伸未回应的角色、保存Render的拒绝和候选转变的验证对象。

<a id="2026-11-28--両sdkで候補ostfpの読み込み"></a>
## 2026-11-28 — 在 SDK 中,您可以使用OSTFP 提名。

候选人Manifest 2.0.0 和 Core 6.0.0 的公开阅读器都加入了 SDK。重新利用现有ZIP、资源束缚和历史检查,拒绝在候选人中未确定招聘范围的活跃角色。重新构建 TypeScript 并在 SDK 中阅读相同资产的候选人 ZIP,并确认资产和原件保持。候选人编辑是下一个项目。

<a id="2026-11-28--両sdkの単体core候補変換"></a>
## 2026-11-28 — 兩個SDK的單一核心候選人轉換

添加了公开API将Core的草案版本转换为候选人6.0.0和候选人Core的测试API。使用现有 5.4 投影和重新转换的完整字符串,保持输入版本的代币之外。TypeScript 构建和候选人方案合适的例子,Python 的公开 API 保留原始,输出字符和候选人的重新加载。接下来的项目是OSTFP的合作伙伴,资产和历史保持的候选人转换。

<a id="2026-11-28--候補ostfpのexpression素材束縛を検査"></a>
## 2026-11-28 — 候选人OSTFP的Expression Asset 绑定测试

候选人加入了ZIP的Expression资产,跟随了文件通道、资源ID、资产ID,并将实际工作长度与SHA-256相匹配。同一长度的资产修改,不存在的资源ID,拒绝对其他文件的约束。13名候选人计划的生成和测试进行了重新执行。这是测试工具中的一个例子,两SDK的候选版本转换尚未实施。接下来的项目将在SDK方面实施通用转移程序,将输入重新绑定。

<a id="2026-11-28--候補ostfpのzip実バイトと参照を照合"></a>
## 2026-11-28 — 候选人OSTFP的ZIP实际工作和参考

重新生成候选人13个图表,并添加了通过TypeScript的ZIP组件的适应性测试。Score 和 3 文档的 SHA-256 是真实的,正确的 ZIP 也记录了旧例子和文件记录更新,而 Score Production 参考却拒绝了旧例子。候选人版的公开SDK和资产转换未被验证。接下来的项目将与资产包的束缚和转移路径相结合。

<a id="2026-11-28--候補コンパニオンの文書本体を検査"></a>
## 2026-11-28 — 查看候选人公司的文件本体

加入了 Production、Expression、DSP 的候选文件。从候选人Score和Production的JSON比特计算SHA-256并接受文件和Manifest设置的例子,并确认3文件分别拒绝固定版和草案版本的Payload和草案的Score指定。ZIP 中的黑客和 SDK 的候选版本的阅读和写作未被验证。接下来的项目将这些例子存储在实际OSTFP中,并添加了修改时的测试。

<a id="2026-11-28--候補coreとmanifestの受理拒否例"></a>
## 2026-11-28 — 候选人Core和Manifest的接受或拒绝案例

候选人创建了13个新方案,并用可重复的测试工具编译。候选人Core和Manifest的接受,旧版和草案的版本指定,角色重复,候选人未定的角色拒绝确认。这次在斯基马的结构测试中,SDK和ZIP的意义验证没有进行。接下来的项目将测试与资产合作伙伴ZIP的变更后的Score和文档哈什的相匹配。

<a id="2026-11-28--m5再束縛対象の候補スキーマを生成"></a>
## 2026-11-28 — M5 重新绑定对象的候选人计划

生成工具 `--candidate-rebind` 添加了。候选人在Ajv上编写了13个图表,并确认了Manifest的Core指定3个角色和随机补充版本。常规草案18计划也重新生成,通过了记录审查。此时,SDK的操作还没有重新运行。接下来的项目将测试候选人包的积极合适例子,并在转移时进行Pin更新。

<a id="2026-11-28--再束縛するコンパニオンの版候補"></a>
## 2026-11-28 — 重新连接的公司版候选人

生产 0.8.0、Expression 1.1.0 和 DSP 1.1.0 被列为 M5 的候选人,并符合 5.4 版本、草案系列和更新的束缚顺序。18个计划重新创建,包括6个角色在内的记录审查通过。这一次,SDK没有重新启动。接下来的项目反映了确定的结构差异在候选方案的产生。

<a id="2026-11-28--coreとmanifestの正式版候補の版結合"></a>
## 2026-11-28 — Core和Manifest的正式版候选人版本合并

D6-101 和转移记录中注册了 Core 6.0.0,OSTFP Manifest 2.0.0,Manifest 的Score指定为 6.0.0。在台帳監査中,檢查了標準目標、草案系列和Manifest的Score指定的一致性。SDK 的 I/O 更改或重新运行将远离此范围。接下来的项目将与每个合作伙伴的版候选人和兼容差异相匹配,反映在候选转变的实施中。

<a id="2026-11-28--m5で正式版候補に引き継ぐ移行試験"></a>
## 2026-11-28 — M5 正式提交候选人转会考试

在开发计划中,从固定 5.4 的过渡、编辑后原始恢复和现状投影、版与角色不一致、草案的过渡到正式版候选人。确认了现有分布SDK考试的相关案例。这一次,标准文件的更新和差异检查进行了,SDK没有重新执行。接下来的项目将采用的变更集和每个写入版本的回应。

<a id="2026-11-28--配布sdkの適合試験を草案ワイヤ版と照合"></a>
## 2026-11-28 — 配布SDK的合适性考试与草案线版相匹配

在离线重建和安装npm和wheel,并进行了两分布的CLI,编辑和草案兼容性测试。验证报告 `testedDraftWireVersions` 与草案列表相匹配。试用副本拒绝将Manifest的Score版本更改为5.4.0,旧格式的报告也继续可验证。接下来的项目是M5的招聘情况和正式版候选人所需的转会案例。实际产品接收验证是单独的。

<a id="2026-11-28--配布目録にワイヤ版の組み合わせを記録"></a>
## 2026-11-28 — 在分发目录中记录了线路版本的组合

草案目录中提交了Core、OSTFP、Manifest的 Score 版本和随机补充的组合。正式版候选人符合的方案和两SDK的条件在分发文件中列出。在新的临时目录中,我们创建了18个图表,并确认了6个角色、19个文件、65个参考的审查和目录输出。SDK的重新执行不包括在此验证中。接下来的项目将连接到分布SDK的合适测试结果标签的线路版本。

<a id="2026-11-28--公式リポジトリ名に対応する公開スキーマid候補"></a>
## 2026-11-28 — 符合官方存储名称的公开计划ID候选人

公开计划版的名称空间候选人被记录在转移登记簿。草案目录将输出候选人ID,并检查与继承的固定5.4 ID的冲突。在 Ajv 中,他没有网络连接的候选人登记,并编制了18个方案,以便与传统的正例和不例例的判断相匹配。

台帳監査和Ajv和SDK兩項草案的合適性檢查進行。URL 的配置未被验证。接下来的项目将符合招聘候选人的电缆版本的组合,以及正式分配带的兼容条件。

<a id="2026-11-28--正式リリース条件を成果物ごとに照合"></a>
## 2026-11-28 — 正式释放条件,以满足每个成果。

公开政策的现状表从初步开始更新。固定 5.4 資料、6.0 草案、兩個 SDK、兼容轉移、工作室、第三方主機、分配的各項目,列出已確認範圍及正式版留下的條件。保存的npm、wheel、目录和Skema19文件通过识别子检查重新验证。这一次,SDK没有重新启动。

接下来的项目将具体化公共身份证和M5招聘条款所需的条件。由产品构建的接收将独立跟踪。

<a id="2026-11-28--保存済み配布検査の成果物を再照合"></a>
## 2026-11-28 — 保存已分配的测试结果重新查看

`tools/verify_sdk_distribution_artifacts.mjs` 添加了。隔离分布目录的npm、wheel、草案图表和所有记录在目录中的文件都以SHA-256的长度相匹配。以前的项目 `sdk-distribution-DrIJIV` 在19文件中确认,并以另一个试用副本将Core 图像变更为相同长度时,哈希不一致拒绝。

这一次,我们检查了结果的相同性。接下来的项目将验证的分配物和规格草案的版本列入正式版所需条件列表。

<a id="2026-11-28--配布検査で同じスキーマの目録を保存"></a>
## 2026-11-28 — 在分布测试中保存相同的图表目录

`check_sdk_distribution.mjs` 将图表复制到测试目录,并将其副本的目录生成和分发进行SDK测试。生成的目录的SHA-256和长度与npm和轮子识别器相同 `verification.json` 要记录。记录在旧目录复制目录中的 19 个文件的识别符一致,解决了 65 个文件间参考。

分布式CLI、OSTF Tools、AJV和SDK的兼容性测试成功。目录的识别和验证JSON也确认了一致性。行程在Git管理之外 `artifacts/sdk-distribution-DrIJIV/`是的。接下来的项目将使用此验证记录,以满足每件发行所需的结果的验证范围和剩余条件。

<a id="2026-11-28--配布版converterで移行操作を検証"></a>
## 2026-11-28 — 分布版Converter 检查转换操作

npm 和 wheel 在离线重建并安装在隔离点,转移评论文档的提取和Generation 历史转移在分布SDK进行。确认了原文的完整一致性,现有输出的非上写,固定例12的原 ZIP 恢复。现有分配CLI、OSTF Tools 测试和 AJV 和 SDK 的草案兼容性测试也经过。

`artifacts/sdk-distribution-6qxHAS/` 在分配物品的识别和测试结果 `verification.json`同样的检查系统的独立审查 `schema-audit.json` 保存了它。接下来的项目将配布测试中包含斯基马目录的同时输出,并将正式版本的残留条件应对各成果。

<a id="2026-11-28--generation履歴移行を両converter-cliへ接続"></a>
## 2026-11-28 — 将 Generation 历史转换连接到 Converter CLI

`plan-migration` 和 `migrate-draft` 為 `--archive-generation PATH` 添加了。在固定例12中,确认了没有明确指定的保留、指定时的计划和转移、同一指定的重复拒绝。移行后活跃的Generation文件除外,CLI `restore-source` 以前的ZIP完全一致。

Ajv 和 SDK 的草案兼容性测试和 CLI 测试进行了。接下来的任务是重建本地分布,并从分布中重新执行附加的CLI操作。

<a id="2026-11-28--converter-cliから移行レビュー文書を抽出"></a>
## 2026-11-28 — 从 Converter CLI 提取转换评论文档

TypeScript 和 Python 转换器 `extract-migration-review` 添加了。只在新文件中写出明确的会员护照的旧文件,并将诊断和旧 ZIP 文件的识别标记返回 JSON。在共同测试中,确认了两者CLI的报告、出力班、对外通道的拒绝、现有出力的非上写。

Ajv 和 SDK 的草案合适性和 CLI 测试进行了。接下来的项目是重新执行包括新的提取物的本地分布测试,并连接CLI的Generation历史转换选项。

<a id="2026-11-28--移行前の確認対象を元バイトのまま抽出"></a>
## 2026-11-28 — 转移前的确认对象将被提取到旧工作中

添加了前合作伙伴的提取API,这两个SDK都需要有限重新绑定评论。除了原始ZIP的完整字符和标识符,还返回对象通道、诊断、文件的完整字符和标识符。在 Production、Expression 和 DSP 的未知扩展操作中,检查了与相关文件完全相匹配,并通过指定低于 1 比特的提取上限拒绝。

TypeScript Building、Ajv 和 SDK 的设计兼容性测试。接下来的项目将使评论材料的提取物从开发CLI中获取。

<a id="2026-11-28--空の拡張欄を含むexpressiondspの往復移行"></a>
## 2026-11-28 — 包含空白扩展栏的Expression 和 DSP 的转移

Expression 和 Portable DSP 文档路径,DSP 图 `extensions` 如果是空的对象,就让SDK和草案计划都接受了。固定案例03和05的衍生案例转移到草案,返回5.4并合并了相关文件的工作。未空的未知扩展将继续在事先检查中保留。

TypeScript 构建和 AJV 和 SDK 的设计兼容性检查。接下来,如果存在未知的扩展,将与重束无伴存储、提取的路径的应对范围相匹配。

<a id="2026-11-28--固定版コンパニオンの未知拡張と移行診断を検証"></a>
## 2026-11-28 — 固定版本的合作伙伴未知扩张和过渡诊断验证

从固定例子03、05 创建了产品 0.7.0、Expression 1.0.0、Portable DSP 1.0.0 各个未知扩展的包。固定版本的计划和Reader接受了文件,该草案的过渡预检查显示了目标通道。两SDK保持了包括原始ZIP和扩展的文件的完整字符,并确认拒绝了实际转移。

Ajv 和 SDK 的草案符合性检查。接下来的项目将考虑,如果可以解决明确的扩张依赖的情况下,可以允许保持或重新绑定的条件。

<a id="2026-11-28--草案コンパニオンの継承元と移行方式を版台帳へ記録"></a>
## 2026-11-28 — 草案公司的继承和转移方式记录到版簿

所有6个活跃角色都应对固定 5.4 系列、版和计划,并将项目的转型方式列出标志。生产,表达,DSP是有限的重新绑定,分布为准备的新创作的SnapShots,Generation和Reproducibility记录为历史保存和新证据创作。官方版号的字段尚未确定。

创建了草案带,并审查了固定版本系列和图表,6个角色,19个文件和65个文件之间的参考。此更改适用于笔记本和验证工具,SDK操作没有重新运行。下篇文章将对被限制重封拒绝的有效 5.4 文件保持和新版本的阅读方式相匹配。

<a id="2026-11-28--全6役割でコンパニオン本体の版を検証"></a>
## 2026-11-28 — 查看所有 6 個角色的公司本體版本

从每个角色的有效作例中,只改变了文档本体的版本,并保持了Manifest的版本,更新了文档黑客。考验了Ajv和SDK两者都拒绝。生成和重演性嵌入证据的读者将本体系列和版本的差异视为结构诊断,并将相应证据的对象与旧案例的诊断区分。

TypeScript 构建、Ajv 和 SDK 的设计兼容性测试、TypeScript 的所有 58 件和 Python 的所有 47 件都进行了。接下来的项目将符合与正式版合并相应的文件和SDK范围。

<a id="2026-11-28--固定版草案未発行版の版結合を検証"></a>
## 2026-11-28 — 固定版、草案、未出版版的版本连接验证

從同一最小的Score,使用固定版本和草案的正確組合,Manifest和Score描述器的混合,描述器和成員實體的混合,未發行版本的7個ZIP。SDK 的固定版Reader 和草案Reader 只接受了相应的正例,保留了原始 ZIP 并拒绝了其余版本不一致。

Ajv 和 SDK 的草案合适性检查进行了。此测试旨在区分版本,官方版本的兼容性和公开识别不确定。接下来,正式候选人将分别安排每个合作伙伴继承固定版本的意义的条件。

<a id="2026-11-28--スキーマ識別子の切替をオフラインで検証"></a>
## 2026-11-28 — 查看滑板识别器的替换离线

6.0 草案的图表复制,分配了确认的绝对ID。从草案到另一个文件的参考,以验证的ID或固定5.4的现有ID解决,继承方案没有改变注册。通过 Ajv 编译了 18 个文件,并确保现有正例和不例例的结构测试与原始带相匹配。

由 Ajv 和 SDK 两项草案的合适性检查进行。ID 交换的附件是由 AJV 的结构检查,无线版本的变更未被验证。接下来,将发布的每个系列版本连接和名称空间与固定 5.4 的兼容条件相匹配。

<a id="2026-11-28--草案スキーマの参照先を配布目録で検査"></a>
## 2026-11-28 — 提交的目录 提交的目录 提交的目录

生成器和目录审查使用相同的参考解决方案。从创建的带输入参考元、参考字符串、参考先文件标签,并将相同文件和不同文件的JSON Pointer合并。其他文件有65个参照,Manifest的历史参照不存在的显示器的副本在审查中被拒绝。

班德制作和记录审查成功。该项目没有添加SDK的执行验证。接下来将转移到公开识别人时的参考先候选人,使用此目录进行审查。

<a id="2026-11-28--草案の役割とスキーマファイル名を台帳で照合"></a>
## 2026-11-28 — 草案的角色和斯基马文件名在图书中列出

所有6个角色的文件名都被记录在转移记录中,并从构建审查和兼容性检查中获取参考。在草案目录中输出角色、系列、版本和文件名。分布式会议的幻灯片和事件是不同的文件,Generation 和 Reproducibility 参见共同的证据图。

创建的 18 个图表和许可证 19 个文件与以前的带完全相匹配,图书检查和 AJV 和 SDK 的设计兼容性检查成功。公开的SkymaID尚未确定。接下来的项目将从草案目录中确认,在正式提名时应更新的身份证和参考。

<a id="2026-11-28--草案manifestの重複役割を読込時に診断"></a>
## 2026-11-28 — 草案Manifest的重复作用在阅读时诊断

TypeScript 和 Python 的 OSTFP Reader 在解释伴侣内容之前,检查了 Manifest 的活跃角色重复。宣布所有6个角色有不同的ID和通道的2名成员,并确认两SDK将返回相同的诊断,包括角色名称。固定 5.4 阅读规则如往常一样。

TypeScript 构建和 AJV 和 SDK 的设计兼容性测试成功。接下来的项目将考虑到将其留在公开版招聘候选人中,合作伙伴版名和文件名的完整性。

<a id="2026-11-28--草案manifestの全6役割を版系列件数で照合"></a>
## 2026-11-28 — 草案Manifest的所有6个角色都以版、系列、件数照

从试用记录中组成了所有六个角色的描述子,在Ajv中接受了正确的组合结构,并确认拒绝了不同的版本、系列和重复角色。我在SDK中阅读了完整的ZIP,包括不同的版本,并确认了Manifest诊断的全部角色。

草案计划和SDK的合适性检查。此测试是对描述和版本的组合进行的,试验版识别器将继续使用。接下来的项目将检查与实体相同的角色重复,并在两个SDK进行验证。

<a id="2026-11-28--配布sdkでostf-tools編集試験を実行"></a>
## 2026-11-28 — 使用 OSTF Tools 编辑测试

在本地分布测试中,我们添加了在隔离前安装的npm和wheel上进行共同的OSTF Tools测试的项目。后续的Clip依赖冲突导致单曲编辑拒绝,Core扩展保持,Production重新绑定分发SDK检查。13 個 TypeScript 和 11 個 Python 成功。将分配程序添加到SDK指南中。

接下来的项目是OSTF Tools的产品主持人接收和对草案计划正式化的未确定的项目进行调整。

<a id="2026-11-28--一括ベロシティ編集の拡張依存衝突を検証"></a>
## 2026-11-28 — 查找一带 velocity 编辑的扩展依赖冲突

在 2 个剪辑中,我添加了 5.4 个例子,仅依赖于有效的扩展编辑后续剪辑的笔记。首页单曲编辑成功,单曲处理拒绝返回与SDK的Core和OSTFP API的扩展指标。OSTFP 重新加载输入字符,并确保Score 和本地资产完全相匹配。

13个TypeScript工具测试,11个Python工具测试成功。对象是SDK的候选人创建,产品主机的文件更换未被验证。接下来,分布SDK也将同样的编辑诊断结合起来,反映在发布审查中。

<a id="2026-11-28--comp出力の編集でcore拡張の依存を検証"></a>
## 2026-11-28 — 通过编辑 Comp 输出来验证 Core 扩展的依赖性

Core 5.4 明确选择的 Comp 输出速度 更改路径,输出笔记依赖的扩展需要评论,并确认在两个 SDK 中,仅依赖于元Take 的笔记依赖的扩展将保持在比特单位。更新了标准草案和SDK应对范围。

TypeScript 的 13 個工具測試,Python 的 11 個工具測試成功。这次扩展的Comp考试将针对单一Core。接下来,输出转换为多个Clip的编辑,确保部分依赖冲突时不会回来结果。

<a id="2026-11-28--拡張保持とproduction再束縛を同時に検証"></a>
## 2026-11-28 — 延伸保持和生产重新连接同时验证

包括 Core 5.4.0 的扩展,Manifest 1.4.0 的OSTFP 结合了 Production Session 0.7.0 的路由、混合器自动化和资产连接。笔记分割后重新阅读,测试了Score和Production的黑客、单编辑与相同的Score、Score黑客以外的Production字符、连接前资产的完整一致性。

TypeScript 的 13 个工具测试和 Python 的 11 个工具测试成功。考试是限量分配和保存的,再生未进行。接下来,比较对采用的Comp的编辑和其他ID变更操作的依赖确认。

<a id="2026-11-28--拡張付きostfpのnote分割と再読込を検証"></a>
## 2026-11-28 — 通过扩展OSTFP的笔记分割和重新阅读验证

在固定Core 5.4.0 和 Manifest 1.4.0 的例子中,依赖于分配的笔记的扩展OSTFP 被拒绝与目标指标。依赖于独立笔记的扩展,OSTFP在保存后重新阅读,单个编辑和Score字符一致,同包资产也完全一致。更新了标准草案和验证范围。

TypeScript 的 13 個工具測試,Python 的 11 個工具測試成功。测试包不包含生产文件。接下来的项目是扩展与同时重新连接生产的组合,以及其他ID变更路径的结合。

<a id="2026-11-28--core拡張の依存確認をnote分割へ適用"></a>
## 2026-11-28 — 将核心扩展依赖验证应用到笔记分割

兩個 SDK 直接使用相同的依賴確認來改變和分割 Notes 的速度。即使在固定 5.4 分割中将旧笔记 ID 留在第一片中,依赖于旧笔记的有效扩展也需要审查。依赖于其他Note的扩展保留了包含空白和数字标记的原比特。更新了标准草案和API参考。

13个TypeScript构建和工具测试,11个Python工具测试成功。将继续直接验证扩展OSTFP的分配的情况,并适用于分配以外的ID变更。

<a id="2026-11-28--局所参照を持つcore拡張とベロシティ編集を照合"></a>
## 2026-11-28 — 与本地参考的Core扩展和Vesity编辑相结合

兩個SDK的直接Clip編輯,現在有效的擴展的本地引用以型和ID解決。更改的笔记和附属的Clip Track参考需要评论,并且可以随意解决的无关的笔记扩展保持了原始工作。还确认了未解决的参考拒绝。未能确定影响范围的其他参考类型被审查。

TypeScript 的 1 个目的是构建,Python 的 11 个工具测试成功。更新了标准草案和API参考。接下来,请确保编辑 ID 或属性变更,如 Notes 分割等,可以应用相同的参考保护。

<a id="2026-11-28--文書全体に依存するcore拡張の編集前確認"></a>
## 2026-11-28 — 依赖于整个文档的Core扩展编辑前确认

兩個SDK的直接Clip velocity Writer,現在有效的文書依賴的整體擴展拒絕評分的價值變化,並返回對象的JSON Pointer。固定 5.4 和 6.0 草案的输入检查了拒绝,并确认了保持不依赖的未验证扩展的现有案例。更新了标准草案和SDK参考。

TypeScript 构建和所有 58 个,Python 运行了 47 个。接下来的 `scope: objects` 使用本地参考,区分影响的编辑和独立编辑。

<a id="2026-11-28--限定編集を挟んだ未知core拡張の保持を検証"></a>
## 2026-11-28 — 限制编辑中未知的Core扩展保持检查

状态 `unverified`依赖范围 `none` 在一个常见的例子,包括未知的扩展,从 5.4 Core 转移到试用核心,然后编辑选项笔记的速度,然后返回 5.4。完全符合预期的分数,并保持了扩展中的滑板、指数标记和空白。该标准草案中列出了此验证范围。

TypeScript 的 1 个对象和 Python 的 11 个工具测试成功。对于宣布目前依赖的未知扩展,在编辑前后可以保持状态的条件将单独检查。

<a id="2026-11-28--固定54からの継承と60草案の境界を照合"></a>
## 2026-11-28 — 固定 5.4 的继承与 6.0 草案的边界相匹配

在合适性书簿的19系列中,记录了继承方案、试验差异、历史和证据试验、固定版本参考的系列差异。在审查中检查系列的过缺和参考草案本文。斯基马班德尔文件中描述了区别的意义。

`check_conformance_inventory.mjs` 19系列,89标准成员,草案带19文件被验证。在此项目中没有添加SDK操作考试。接下来,通过个别采购判断,可以保持现有扩展和成果的读者和编辑时条件相匹配。

<a id="2026-11-28--草案スキーマ配布物の版とバイト識別を監査"></a>
## 2026-11-28 — 草案计划分配物的版本和工作识别审查

审计工具允许输出创建目录的文件识别器。将复制的固定程序和许可证与原始工作相匹配,并检查草案没有公开声明的ID。18个计划和许可证成功,改变许可证的考试输入被拒绝。用法草案的使用方式。下一篇 工作将明确继承的章节与替换的章节的边界,在决定正式识别人之前。

<a id="2026-11-28--ローカル配布npmでgeneration履歴サンプルを検証"></a>
## 2026-11-28 — 在本地分布npm验证Generation历史样本

`check_sdk_distribution.mjs` 从新包装和安装的npm输入运行现有样本,并检查一个变更和Expression报告路径。将输出存储在分配测试的JSON中。与开发树的执行结果进行比较,包括要求和候选人的标识符一致。

建造了本地npm和Python轮子离线,安装的CLI和草案方案符合性测试成功。在正常运行中无法访问现有 Python 环境中的setuptools 数据,因此在允许的运行中重新测试包装测试。接下来的项目是正式的计划的残留条件和Studio实际产品的接收范围。

<a id="2026-11-28--generation履歴から候補を作る実行例を追加"></a>
## 2026-11-28 — 從 Generation 歷史中創建候選人 添加執行例子

`examples/sdk/generation_from_history.mjs` 在固定 5.4 案例 12 从历史中完全恢复,创建新的背景和要求,并将手写的 1 笔记变更作为候选人验证。预先确认的对象、识别符的合并以及旧Expression报告的明确历史记录可以从API参考中查看。

在 Node 中运行并确认输出 1 个更改笔记、存储历史的Expression 文档通道、要求和候选人的身份证。例如,提交候选人的编制和验证。接下来的工作是确认可以从分布SDK执行相同的例子,并符合6.0的剩余合适条件。

<a id="2026-11-28--generation履歴から新しい要求を発行する経路を検証"></a>
## 2026-11-28 — 從 Generation 歷史發行新要求的路徑檢查

固定例12存储历史后恢复,并为已有候选人输出能力转移的成果创造了新的要求。在两SDK中,检查了旧ZIP的完整一致性、候选人的到来历史和新要求的对象标识符。制定了标准草案和API参考程序。

所有 58 個 TypeScript 和 47 個 Python 都成功了。新生成处理和结果的重新发布没有进行。现有考试手稿候选人的认可和招聘也成功了。接下来,让这次旅行作为独立使用SDK的例子进行。

<a id="2026-11-28--固定54のgenerationを保持して草案へ移行"></a>
## 2026-11-28 — 保持固定 5.4 世代,转向草案

TypeScript 和 Python 的转换 API 已添加了显示 Manifest 的 Generation 文档路径并将其存储在历史上的选项。共享现有可再生性存储路径,并与活跃文件共享资产。在标准草案和API参考中提到固定例子。

TypeScript 构建和 Ajv 和 SDK 的设计兼容性检查,转移固定例 10、12 以完全恢复原始 ZIP 并确认现有路径的例09。活跃证据的重新发行和Studio产品的接收未被验证。接下来,我们将重新发布和检查对历史保留包的Generation要求的对象合并。

<a id="2026-11-28--固定54の再現性生成例で移行境界を検証"></a>
## 2026-11-28 — 固定 5.4 的重复性和生成例验证过渡界限

固定案例09、10、12被添加到两SDK的过渡前检查中。在正常的转移中,报告了对文件的通道,并确认保留了原来的ZIP。例09 以清晰的历史保存转移,并确保活跃文件中没有旧 Reproducibility 留下,并且可以完全恢复原来的 ZIP。標準草案和SDK應用表中列出使用例子。

`tools/check_native_draft_schemas.mjs` 兩個 SDK 進行了 AJV 和 SDK。Generation 证据的活跃重新发行和 Studio 产品的接收未被验证。接下来,将转型条件与草案的证据格式和现有Generation候选API相匹配。

<a id="2026-11-28--studio向けostfp受入用データを生成"></a>
## 2026-11-28 — 为工作室提供OSTFP接收数据

与 SDK 相结合, Studio 加载功能的保存版本、外部资产条件和尺寸上限在协作指南中列出。从固定例05添加了原创、6.0草案、5.4投影的3个文件和预期值的例子。使用 Production 的资源 ID 将替代资产绑定,并与 ZIP 内资产的 SHA-256 相匹配。

运行生成例子,从Python重新下载3个文件,以确保TypeScript列表与保存的替代区域相匹配。工作室的接收和重建未进行。接下来,在Studio的目标建筑中记录产品下载结果,并在标准方面添加未验证的兼容性和转换项目的合适数据。

<a id="2026-11-28--ホスト向け一覧に外部素材の宣言を追加"></a>
## 2026-11-28 — 添加外部资产声明到主机列表

固定Manifest 1.4.0 的外部资产声明可通过 TypeScript 和 Python SDK 列表 API 获取。保存URI将被视为阅读和专用信息。未解决的外部 ID 和文档中的无限制资源将单独返回。更新了草案的阅读界限和工作室的程序。

TypeScript 构建和所有 58 件,Python 所有 47 件都成功了。固定 5.4 由来的测试确认了外部警告声明和无限 DSP 资源的列表。Studio 真实产品上的下载和播放未被验证。接下来的项目是创建Studio侧的下载上限和SDK可接受的存储版本的响应表,并将其与使用固定例子的产品侧的接收测试相关联。

<a id="2026-11-28--studio向けのostfp版素材束縛一覧"></a>
## 2026-11-28 — STUDIO 的OSTFP 版本、资产链接列表

TypeScript 和 Python 添加了从已测试的 OSTFP 获得原始 ZIP 识别器、Manifest Score 附件文件的保存版本和资产绑定的 API。连接的密钥是文档通道、资源类型、资源ID组,可以确认无连接、外部未解决、必然不透明的各个项目。使用现有宣言的表达式。在工作室的协作文件中提到使用例子。

与 TypeScript 构建 `check_native_draft_schemas.mjs` 它成功了。Manifest 1.4.0 的投影 ZIP 被测试为 SDK,结果列表相匹配,并确保Production 的新声音和 DSP 的旧声音分别以正确的资产解决。接下来的项目是包含无束缚、外部参考的列表示例,以及Studio 侧的 Manifest 1.4.0 接受条件的验证。Studio 真实产品上的下载和播放未被验证。

<a id="2026-11-28--フォールバック置換の54投影とstudio読込条件を照合"></a>
## 2026-11-28 — 5.4 跟踪替换的投影和Studio下载条件相匹配

兩個 SDK 都將其替代的試用OSTFP 投影為 5.4 ,並確認了 Manifest 1.4.0、Production 0.7.0、Portable DSP 1.0.0。重新阅读后,原源也被转换,新保持音响负责目标区域,旧音响作为证据获得了相同的字符。Python 也重新加载了 TypeScript 投影的 ZIP。

check_native_draft_schemas.mjs 在 AJV 和 SDK 上取得了成功,并在兼容性记录中取得了成功。引用的Studiosrc/ui/OstfpPreview.cpp接受到Manifest 1.2.0。此时的 1.4.0 的真实产品下载未经验证,需要 Studio 接收路径的处理。接下来的项目将安排Studio兼容性版本和参考条件,并将SDK方面未经验证的兼容范围平行解除。


<a id="2026-11-28--インストール済み配布sdkでフォールバック確定を検証"></a>
## 2026-11-28 — 安装的分布式SDK验证后退确认

在分布测试中,可以指定已产生的试用方案和AJV。将 npm 轮子安装到隔离点,从 npm 上加载 TypeScript 集体和 SQLite 适配器,而 Python 则在隔离模式下说明了安装点。跟踪确认的平行重新发送,不同ID的竞争,同一ID的不同候选人的拒绝,保存的ZIP的完全一致性确认了两分配SDK。

在Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3中,本地分布和CLI、Windows的测试VST3和试用程序测试成功。该分配物的识别和测试结果记录在Git管理之外的Artifacts/sdk-distribution-2lQONY/verification.json上。接下来的项目将与Studio 的现有文件下载路径 5.4 兼容投影和播放选项相结合。工作室的重建尚未进行。


<a id="2026-11-28--portable-dspフォールバック置換を原子的に確定"></a>
## 2026-11-28 — Portable DSP 原子定位后尾替换

连接到两个SDK的现有Draft Adoption存储的后置替换。固定可携带 DSP §13 的衍生候选人进行检查,并在原始识别符和保存前修订相匹配后将候选人的 ZIP 和确认记录同时保存。同一 ID 和候选人的平行要求只保存一个,另一方将返回相同的记录。如果不同候选人使用相同的ID,拒绝,如果发送旧原件与不同的ID,则将返回竞争。

TypeScript 构建和所有 58 个, Python 47 个,以及 SDK 的check_native_draft_schemas.mjs 都成功了。在 SQLite 中,确认了候选人的 ZIP 和 1 个接收记录的完整一致性。接下来的任务是重新构建Fallback替换的分配物,以及在Studio中重新阅读主持人保存的播放选项的路径。机的音效尚未验证。


<a id="2026-11-28--portable-dspフォールバック置換の差分検証api"></a>
## 2026-11-28 — Portable DSP 跟踪替换的差异验证 API

兩個SDK,實施了原始識別子和創建的候選人相匹配API。单个替代ID 符合的生产区域,与相同音频形状的新本地资产,并接收的候选人,只取代相关的黑客。Score 和其他会员将保持在字符单位,拒绝对现有资产或文档进行参考更改。API 返回已验证的候选人,持久性由呼叫方负责。

TypeScript 构建、check_native_draft_schemas.mjs 的 SDK 测试和兼容性图表合并都成功了。基准例05的候选人,区分了正确的替代,旧的原始和无关的生产笔记的变化。接下来的项目是保存存储侧重新调整的确认和重送考试。机上的音频动作未被验证。


<a id="2026-11-28--portable-dspフォールバックの素材差し替えを検証"></a>
## 2026-11-28 — Portable DSP 跟踪器的资产交换验证

基于固定可携带 DSP §13 和例05 新保持音频被绑定到生产区和DSP替代声明。在试用版的两张SDK中,确认了原源的穆特、新资产选择的重复计划、旧资产的证据绑架和转变元ZIP的完整恢复。旧的生产黑客和区域资产不一致被拒绝。新音频为测试的字节变更,音频雷达没有进行。

check_native_draft_schemas.mjs 在 AJV 和 TypeScript 和 Python 中取得了成功,并在兼容性图书馆中获得了成功。斯基玛没有变化。接下来的项目是明确的追踪替代交易,旧原件或无关的变更拒绝条件的安排。这一次范围是候选包的重新阅读,专用确认API尚未实施。


<a id="2026-11-28--レンダー置換でexpressionとdspの共有証拠を保持"></a>
## 2026-11-28 — 将Expression 和 DSP 的共享证据保留在 Render 交换中

draft-interop-cases.json 的音频模型 delta 列车替换,添加了共享旧输出的Expression 和 Portable DSP 的证据资产。在 TypeScript 和 Python 採用路徑中,播放計劃引用了原入和新出力,並確認了兩者Companion 繼續引用旧出力原入。被迫将证据的束缚转换为新的输出,两SDK都拒绝,并保持了保存的项目。没有音频雷达。

check_native_draft_schemas.mjs 在 AJV 和 SDK 上取得了成功,并在 19 个家庭中获取了一份名单。斯基玛没有变化。接下来的任务是除了取代Audio Model之外,Portable DSP选择的跟踪列表本身的取代和参考保持。


<a id="2026-11-28--候補採用と旧expression報告の履歴化で共有素材を保持"></a>
## 2026-11-28 — 在招聘候选人和旧Expression报告的历史化中保持共享资产

对于固定例03的共享资产衍生案例,创建了一个生成候选人,在试验转移后改变了第一个笔记点。作者创建的旧Expression报告的历史化,并从两个SDK的SQLite采购路径重新阅读保存的项目。目前的Expression 已采用 SHA-256 的评分,并从 Core 和 Expression 获得共享资产的预算。包括旧报告的转型ZIP从历史上完全恢复。

check_native_draft_schemas.mjs 在 AJV 和 SDK 上取得了成功,并在 19 家属的兼容性记录中获得了成功。斯基玛没有变化。下一个任务是在更换DSPレンダー时保持共享资产和选择。分配物重建和Studio的实际产品转移未进行。


<a id="2026-11-28--expression参照更新時の共有素材を検証"></a>
## 2026-11-28 — Expression 参考更新时查看共享资产

基于固定 5.4.0 案例03 ,Core 和有效的Expression 添加了相同的Manifest 资产相互连接的案例。在 6.0 试用转移和 5.4 的投影中,Expression 表示现行Score 的 SHA-256 并确保共享资产的比特和两份文件都保持着联系。从历史上,整个转移的OSTFP完全恢复了。没有改变图表或存储格式。

check_native_draft_schemas.mjs 在 AJV、TypeScript 和 Python 的 SDK 上取得了成功,并通过了兼容性图书馆。接下来的项目将确认在候选人招聘中记录旧Expression报告的路径,或者替换有效的DSPレンダー的路径的共享资产。分配物重建和Studio的实际产品转移未进行。


<a id="2026-11-28--共有素材を保持したscore編集移行復元"></a>
## 2026-11-28 — 共享资产保存的Score编辑、转移、恢复

Fixed Package and Migration §3 的共享资产规则是由Core 和 Production 从文件中的不同 memo 声明中引用相同的本地资产的例子。加 Scale 更新了 Score 和 Production 的黑客链,并保留了所有比特,除了资产、双束和 Production 的黑客参考。使用其他资源的投票被拒绝。通过转移到试用版和投影到5.4的两条束缚解决了,历史恢复与编辑转换元ZIP和比特单位一致。

共有 13 个 TypeScript 相关测试和 47 个 Python 相关测试成功。在合适性记录中记录了对象和考试文件。接下来的操作是检查是否能够保持资产的所有范围,即使是活跃的Expression或重新发行DSP操作。分布物重建和Studio Scale Editor的实机转换尚未进行。


<a id="2026-11-28--固定基準資料と60試作の版結合を照合"></a>
## 2026-11-28 — 符合固定标准文件和6.0试用版的结合

合适性记录的确认,添加了 5.4.0 部署原件 89 件长度和 SHA-256 件和 19 件家庭所列的标准条例提款的相匹配。指定生成方案时,转会合同簿将确认Core版本、OSTFP的Score版本固定、6种活跃Companion和随机补充文件的版本连接。官方身份证没有改变。

创建了 18 个图表,并在 TypeScript 和 Python 中成功测试了版本连接和现有check_native_draft_schemas.mjs。除DraftSafix外,从所产生的Expression计划中取代的例子被拒绝。下一步是编辑固定Manifest的共享资产从多个文档中进行参考的兼容性测试。正式版的合适性声明和Studio制作的Scale Editor的公开适配器仍然工作。


<a id="2026-11-28--配布sdk再構築とstudio-scale-editor製品受け入れ検査"></a>
## 2026-11-28 — 分布式SDK重建和Studio Scale Editor产品接受测试

包括 Scale 要求编码器的 npm 轮子固定依赖于离线构建,独立的 Windows 测试 VST3 的 Scale 行程,Studio 制作的 Velocity Shaper 的提议确认,以及 SDK 相互加载和分配的 CLI 重新验证。

在 tools/check_installed_sdk_clis.mjs 中添加了OSTF_STUDIO_SCALE_MODULE。从指定VST3获得公开IID的提议,并将相同的提议应用的单一核心和OSTFP的分数,以及Undo之后的ZIP。考试VST3进来,就完成了。工作室的piano-dynamics-windows同包Scale Editor(SHA-256 7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6)在测试中在公开IID审查时返回kResultFalse,因此产品兼容性未确认。接下来的项目是产品建筑中重新验证,包括公共适配器,并在Studio本库中重新阅读。


<a id="2026-11-28--公開scale要求のsdkエンコードとstudio接続箇所"></a>
## 2026-11-28 — 公开Scale要求的SDK编码和Studio连接点

TypeScript 添加了公开Scale 要求的编码器到 Python。只发送 PPQ、半开放间隔、代码和尺寸,原件或修正将保留给主机。UTF-8 拒绝超过 65,536 位元的要求。研究室的ScaleEditor.cpp的VST3图点和现有ProjectWriter路径,并在官方记录中记录了公共适配器的连接和接受条件。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。SDK 所产生的要求将其转移到 Windows 测试 VST 3 ,并实际上获得了 Scale 提议。分布测试更新,呼吁新的API,但在这种变更中,分布物重建尚未进行。接下来的项目是Studio侧的公开适配器和实际的二进制旅行。


<a id="2026-11-28--pythonのscale参照ホストと配布sdk間の照合"></a>
## 2026-11-28 — Python Scale 参考主机与分发 SDK 之间的联系

将 DraftOstfpScaleHost 添加到 Python SDK。根据原件和修改,创建OSTFP的保存候选人,并通过锁保护状态转移。拒绝与其他主机的选择和竞争的确认,并应对候选人的破坏和原来的档案的Undo。Core / OSTFP 的图表没有更改。

Python 的 47 个工具和 Tools/check_sdk_distribution.mjs 成功了。与独立的Windows主持人相同的VST3建议,分布版Python和TypeScript确认后Score字段一致,并确认在Undo恢复原始ZIP。在 Studio 的 ScaleEditor.cpp 中,已经实施了 Studio 专用 IID,并且无法确认公开的 IScaleProposal 连接。接下来的项目是工作室制作的适配器和实际产品的旅行验证。


<a id="2026-11-28--vst3-scale提案のostfp確定とundo"></a>
## 2026-11-28 — VST3 Scale 提议的OSTFP 确认和Undo

添加了 TypeScript 的 DraftOstfpScaleHost。从 OSTFP 1.4 阅读选项背景,并在现有 Score 存储器中创建候选档案。根据修正,确认并在Undo恢复原来的整个档案。不同主机的选择,确保竞争,消耗交易,拒绝Undo之后的旧选择。文件格式没有更改。

tools/check_sdk_distribution.mjs 已成功。独立的Windows主机将VST3答案转移到分布式版本TypeScript SDK,并确认单核心和重新加载的OSTFP的Score字符相匹配,Undo之后的ZIP原件完全相匹配。添加 Python 参考主机,工作室制作的 Scale Editor 适配器和实际产品的旅行是剩余的工作。


<a id="2026-11-28--scale-editor用vst3提案iidの草案と実バイナリ試験"></a>
## 2026-11-28 — Scale Editor 的 VST3 提案 IID 草案和实用二进制考试

共识的edit-scale 添加了试用IScaleProposal 和 C++ 的readScaleProposal。主持人的PPQ、半开放间隔、Chord和Scale交付的两阶段巴法合同以及处理额外提案的定义在草案中。现有Velocity ABI和Core架构没有任何变化。SDK API 参考和实施程序更新。

重新构建了Windows试用二进制。主持人将包含 G 代码的请求转移到 VST3 ,并将收到的提议存储在分布式 TypeScript SDK 中,并从 Core 5.4.0 重新阅读代码和新 Scale。tools/check_sdk_distribution.mjs 的离线构建和双分布的 CLI 测试成功。接下来的任务是Studio Scale Editor的适配器和原生Scale建议的OSTFP保存·Undo验证。


<a id="2026-11-28--studio製velocity-shaperの非ゼロ編集をostfpで検証"></a>
## 2026-11-28 — 通过OSTFP验证Velocity Shaper的非零编辑

相同的以前工作室制作的Windows VST3(SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73)使用。产品独特的 JUCE 状态,指定 Selection offset +10 用于测试,从OSTFP 1.4 的明确束缚中获取并在独立主机上应用。由公开IID返回的60→70的提议存储在分布版TypeScript SDK中,并将其重新阅读并保持非对象笔记和原值未指定笔记和状态资产。

tools/check_sdk_distribution.mjs 的非线npm 轮子建设,产品二进制的额外测试,现有匿名VST3的SDK旅行和分发CLI测试都成功了。产品编辑确认通过TypeScript路径进行验证。在 Studio 集群中重新下载和 Undo 和 Scale Editor 的公开 IID 兼容是下一个项目。


<a id="2026-11-28--studio製velocity-shaperの公開iidと変更なし提案を検証"></a>
## 2026-11-28 — 由 Studio 制作的 Velocity Shaper 公开 IID 和 未修改的提议 验证

工作室的piano-dynamics-windows分配的Velocity Shaper(SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73)在独立的Windows主机中发现。公开提议的IID以默认值返回空序列,传统的两SDK都拒绝了。使空序列可以无变阅读,并添加了《不发放Undo和保存的合同》草案。

重建了 C++ 考试主机,并将 VST3 的真实答案转交给两SDK。与 TypeScript 构建相关的 13 个测试,Python 的 47 个测试成功。已确认的 Scale 编辑器在 IID 图中返回 kResultFalse。在非零设置中,Velocity 编辑确认、Scale Editor 发现、Studio 旅行未验证。接下来的项目是实行Velocity设置的应用和确认。


<a id="2026-11-28--ostfpから試験vst3のコンポーネント状態を復元"></a>
## 2026-11-28 — 从 OSTFP 恢复 VST3 测试的组件状态

Windows 测试主机从重新打开的 OSTFP 1.4 的 Production Session 0.7.0 获得保存的类 ID 和明确的状态资产。同一班的初步化,并通过专门阅读的IBStream将其转移到IComponent::setState。在试用工具中,同一选择的建议从70到66被改变,不合适的状态被拒绝。更新了标准草案和C++程序,包装格式没有改变。

在 C++17 中重建了测试模块和主机,并通过tools/check_sdk_distribution.mjs 进行了非线npm 轮子建设、相互重新阅读和分发的 CLI 测试。接下来的项目是Studio制作的适配器和官方版本的残留条件。控制器状态、实际产品状态恢复和重建未经验证。


<a id="2026-11-28--保存済みvst3クラスidで試験ホストを再接続"></a>
## 2026-11-28 — 保存 VST3 类 ID 重新连接考试主机

Windows 测试主机将从 VST3 工厂获得的类 ID 以 GUID 字段顺序输出。在Core 5.4.0/OSTFP 1.4分布测试中,我们将获得的值存储在Production Session 0.7.0的pluginId中,并在重新打开后只产生相应的类。重新获得了测试工具的能力和建议,并确认与普通班级的区别,未知ID的拒绝,16字符的大字母小字母。现有随机插件ID 标签和标准格式保持。

通过固定编辑器重建了Windows测试模块和主机,并在tools/check_sdk_distribution.mjs的离线npm轮子建设,相互重新阅读和分发CLI测试成功。由于从正常环境中无法运行编辑器,经过批准的运行重新尝试。接下来的项目是对实际组件的状态应用的测试。Studio 实际产品未被验证。


<a id="2026-11-28--windows-vst3の提案を配布sdkで保存相互再読込"></a>
## 2026-11-28 — Windows VST3 提议在 SDK 中存储和相互重新阅读

Windows的独立主机发现了VST3试验二进制的IID,并在安装的npm轮子上检查了返回的Velocity建议。Core 5.4.0 / OSTFP 1.4 保存后,我们确认对手SDK 可以阅读相同的Score。OSTFP 配备了 Production Session 0.7.0 的 utility 和 instrument 和 Local Status 资产,并将序列、政策和原始字段重新阅读。

tools/check_sdk_distribution.mjs 的离线构建、安装和分发CLI测试成功。由于旧充电器没有接受测试论点,所以使用现有试验,实施了建议。固定 Python 依赖通常无法在 Sandbox 中阅读,因此在允许的运行中被验证。存储状态和插槽识别器是测试数据。接下来的项目将检查存储的插件ID和实类的响应和状态应用。Studio 实际产品未被验证。


<a id="2026-11-28--同一trackのvst3音源とツールをscore編集後も保持"></a>
## 2026-11-28 — 保持相同跟踪的 VST3 音源和工具在编辑结果后

Production Session 0.7.0 使用现有的device.role 和channel.deviceIds,并添加了原始的 VST3 工具到有限的分数保存。重新加载的 API 也返回onUnavailable,未指定则为 null/None。更新了标准草案、API、响应表和使用例。斯基玛没有变化。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。為 Scale 和 Velocity 的工具,後段的音源放在一個Track 上,在 Scale 確定後重新閱讀順序、當地狀態的 Asset 跟隨指示。接下来的项目是主持人执行时的恢复和额外依赖。实际产品的恢复和状态未被验证。


<a id="2026-11-28--有効なネイティブvst3-utilityを含むscore保存"></a>
## 2026-11-28 — 有效的原始VST3实用性含有Score保存

根据 Production Session 0.7.0 的 Device 定义,保存的 VST3 utility 已有效且非バイ帕斯,允许路径单意连接并仅依赖于本地资产的有限Score 编辑。onUnavailable 的现有 3 值和保存的旗帜、顺序和状态资产。Portable DSP、设备自动化和未经验证的列纳依赖将留在现有验证对象中。斯基玛没有改变。

TypeScript 构建和所有 58 件,Python 的 47 件都成功了。非Bipass Scale 插槽和Bipassed Velocity 插槽的混合物,本地状态字符串,确认后保存了指定的跟踪政策。接下来的项目是由同一Track上包含原始音源的组成组合。实际的插件操作未被验证。


<a id="2026-11-28--ホスト向けに保存済みデバイス列の読取apiを追加"></a>
## 2026-11-28 — 为主机添加保存的设备列阅读API

使用 Production Session 0.7.0 的channel.deviceIds,并在 SDK 中返回频道中的设备列和存储的旗帜、字符串和本地状态解决方案的结果。顺序不取决于设备声明的顺序。更新了标准草案、API、响应表和使用例。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。宣言顺序和逆转的插槽顺序、束缚状态工作、不束缚诊断重新阅读确认。与实体主机状态应用和有效设备列相关的Score存储未验证。接下来的项目将确认有效工具列的依赖关系。


<a id="2026-11-28--バイパス済みvst3ツールの状態素材を保持"></a>
## 2026-11-28 — 保留VST3工具的状态资产

使用 Production Session 0.7.0 的stateAssetId 和 OSTFP 1.4 的productionAsset 连接。如果现有测试可以解决PluginState的本地连接,那么在Score编辑后,在SDK中保持状态字符。如果未解决,则报告 production-plugin-state-unresolved 并拒绝保存。標準草案和SDK資料更新,標準計劃保持。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。在编辑Scale之后,未经文本状态的字符被重新阅读与同一束缚,并确认是否删除束缚的诊断。接下来的工作是确认有效工具列的依赖关系和实际主机的恢复条件。对插件的应用状态未被验证。


<a id="2026-11-28--score編集後にバイパス済みvst3ツール構成を保持"></a>
## 2026-11-28 — Score 编辑后,维持 VST3 工具配置

使用 Production Session 0.7.0 的 Device、Plugin 和 Channel.deviceIds 保持 VST3 实用性,没有被转移到有限的Score 编辑状态资产。TypeScript 测试主机将 IID 的能力连接到相同的行程。在两SDK中,我确认了2个插槽的顺序和设置,更新后的Score。斯基玛没有改变。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。接下来的项目是状态资产的保留条件和实际产品的旅行验证。实际插件的运行和存储与状态资产的组成未被验证。


<a id="2026-11-28--scale-editorのostfp往復試験"></a>
## 2026-11-28 — Scale 编辑器的OSTFP 旅行测试

在不依赖于Studio的SDK测试中,主持人从OSTFP 1.4中阅读了创建的Core 5.4.0代码,并使用路径提出了Scale。修正与附带的步骤,保存后重新阅读代码和新的Scale,资产的原始。还确认将旧档案识别器重新保存,也被拒绝。OSTF Tools 草案中记录了考试范围。

TypeScript 的 13 次相关测试,Python 的 47 次成功。接下来的项目将发现和工具组成的保存连接到这次旅行。Studio 产品的相互操作未被验证。


<a id="2026-11-28--scale-editorの和声文脈を読むapi"></a>
## 2026-11-28 — 阅读 Scale Editor 的 Harmony 背景 API

基于核心 5.4.0 的 harmony.chords 和 harmony.scales 和 OSTF Tools 草案,在两个 SDK 中编辑的半开放间隔和交叉的 Harmony 提取。保持原创歌曲的时间和顺序、和谐元素、PPQ、原创。OSTFP 可以从现有Score 阅读结果中获取。标准草案、应对表、API参考更新。

与 TypeScript 构建相关的 13 个测试,Python 47 个成功。排除与边界相匹配的代码,从范围开始之前获得的代码,保留原始,重复ID拒绝,单一Core写下新Scale后重新加载。接下来的项目将从阅读到编辑确认和重读连接为独立主机。Studio 实际产品未被验证。


<a id="2026-11-28--scale-editorの確定候補で既存scale-idを検査"></a>
## 2026-11-28 — 在 Scale Editor 的确认候选人中检查现有 Scale ID

与 Studio 的单一 Core 和 OSTFP 的额外存储路径以及主机使用的确认候选 API 相结合。否认现有Scale ID 的缺点、空值和重复,作为两个SDK的结构错误。在Python中,现有区域之间的项目缺陷也被统一到SDK诊断。Core 5.4.0 的 harmony.scales 图表没有改变。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。接下来的项目将与现有阅读API相匹配,并将其传递给Scale Editor的 harmony 背景。目前,在 Studio 产品上没有进行返回验证。


<a id="2026-11-28--note-splitterで拡張directionを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持扩展Direction

Core 5.4.0 的固定方案是 vendorPointDirection、vendorRangeDirection、vendorDirectionParameters 和 COMPLETE_MANUAL.md 的第 98 条、第 110 条至 111 条。在SDK中,检查时间和名称空间的参数,并在分配后保持单独的数据。Score 中的独特参考的含义和播放时的动作是未经验证的。

13 个 TypeScript 构建和 Tool-negotiation 和 47 个 Python 成功。OSTFP旅行中确认了点和区间方向的内容。Studio 实际产品验证和分配物重建未进行。就释放条件开始了。STATUS.json 未确定原始格式和正式格式,并且未确认 SDK 的正式兼容性。接下来的项目将符合 Studio 的存储API 和实际产品旅行所需的验证范围。


<a id="2026-11-28--note-splitterでchordを指すharmony-scaleを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持 Harmony Scale 指示Chord。

Core 5.4.0 的harmony.chords 可单独查询,以解决 Scale 的 Chord 对象。将 Chord 和 Scale ID 预订为新 Notes 零件 ID 的接收号。通过 OSTFP 编辑和重新加载,保留了无代码基础、扩展字符串、重复音响和未指定速度。指的是不存在的Chord,Scale拒绝。更新了标准草案、API参考、SDK兼容表和使用例。

TypeScript 的 npm run build 和 npm test (58 件),Python 的 -m unittest discover -s sdk/python/tests (47 件) 成功。配件重建和Studio实品的转移未进行。接下来的项目是扩展Direction的合同和保存条款的遵守。


<a id="2026-11-28--分割したnoteにharmony-scale対象を引き継ぐ"></a>
## 2026-11-28 — 将 Harmony Scale 转移到分割的 Notes

如果 Core 5.4.0 中的 Scale 直接指向分割的 Notes,则保持旧 ID 的主题 字符串,然后立即将新片 ID 添加到发音顺序中。Scale 区域和其他对象保持。目标添加在工作限内进行,途中候选人不会向外公开。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。在 n2 指向的 Scale 中添加了 n2.split,如果没有分割,则将保留前Score 的所有字符。配件重建和Studio实品的转移未进行。

作为下一个项目,我们确认Chord会随时在Harmony和Scale对象中出现。通过包括Chord在内的Score,可以使用稳定的Chord ID来验证条件。延伸指南的处理仍在继续。

<a id="2026-11-28--note-splitterで時刻付きharmony-scale参照を保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持Harmony Scale 与时钟的参考

Core 5.4.0 的 improvisation 处理 HarmonyScales。两SDK 都检查了 Scale 的音层、区域、ID,并解决了对 Section、Track、Clip 和 Note 的现有联系。在方向和每个Scale的交叉区之间,如果参考先相互重复,则拒绝。直接连接到分割的笔记被拒绝保持未解决的编辑意义,而其他Scale声明和参考不会改变。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP的Score分割和重新阅读保持时间与Scale和Clip的束缚,并确认拒绝对1Tick的重复和直接连接到分割对象的Note。分配物重建和Studio实际产品转移未进行。

作为下一个项目,我确认可以指定Note对Scale的对象。分割后将对Note ID的对象束缚的规则与旧ID和新ID的处理相匹配。包括Chord在内的Harmony和扩展Direction这一次不适用。

<a id="2026-11-28--note-splitterでsong音階と有効なkey参照を保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持音层和有效的关键参考

Core 5.4.0 的 improvisation 保持 SongScale 和 Effective KeyScale。第一個會檢查明示的歌曲層,後一個會在開始時與有效的Key和半開間隔內的Key變化相匹配。兩個SDK都沒有改變現有的Note、Key、音階宣言的意義,也沒有推測未知的調節。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP的分割和重新录制中,使用Song音层和区域内关键更改的Direction保持。明确的Song音层缺乏和区域内未知模式拒绝,结束Tick确认没有任何不调整在区域判断中包含。分配物重建和Studio实际产品转移未进行。

接下来的项目将检查 HarmonyScales 引用的按时 Scale 的范围、重复和对 Notes 剪辑等的对象束缚。直接连接到分割的Note的Harmony Scale处理需要单独判断。扩展指南也未能解决。

<a id="2026-11-28--note-splitterでexplicitscaleのimprovisationを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持 explicitScale 的 improvisation

Core 5.4.0 编辑对象跟踪中的 improvisation 的explicitScale 保持。主音的写作,不重复的半音间隔,包括0,严格/偏好,半开放Tick范围,同类Direction的非重复。旧笔记的Pitch不会改变。更新了规格草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 分割和重新阅读后,Direction 和 pitch 也一致,拒绝对 0 间隔的缺陷和间隔的重复。工作室实用产品的旅行和分配物品的重建未进行。

如下工作,确认了固定 5.4.0 文件。effectiveKeyScale使用有效的Key和Key更改,SongScale需要明确的Song音层。harmonyScales 使用引用的 Scale 时刻,并且在重量化引用中没有序列顺序优先。这些参考类型的存储和扩展方向的响应尚未完成。

<a id="2026-11-28--note-splitterでpitchrange-directionを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持 pitchRange Direction

Core 5.4.0 编辑对象Track 中保持pitchRange。兩個SDK中半開Tick區間,同類區間的非重複,0至127上限順序,檢查指定的工具音域的包含。播放和生成的音域指定保持在原文中,而不是在特定笔记分配中更改原始字符。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 重新加载后,与 Direct 分开的 Notes 字符串仍然保持,拒绝转换上限。分配物重建和Studio实用产品的转移未进行。

在下一个项目中,将 improvisation 的匹配词典分为直接在Direction内持有的explicitScale 和参考关键歌曲和Harmony的方式。编辑对象Track中的improvisation和扩展Direction此时不响应。

<a id="2026-11-28--note-splitterでvisit-partのplayingrole置換を保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持Visit Part的PlayingRole 替代

Core 5.4.0 的单片直接笔记分配,处理编辑的Track 的playingRole Direction 和有限Visit Part 的replacesDirectionIds。交换点属于相同的Track,仅限于与Visit源区交叉的playingRole。竞争的角色需要明确的替代。原始的Direction Visit 部分不可替换。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 可以分割和重新阅读,以保持Direction 和 Visit 指定,拒绝替代竞争对手角色漏洞和未知 ID 指定。分布物重建,在Studio实产品之旅,这一次没有进行。

作为下一个工作,我们确认了编辑Track的标准Direction中尚未允许的improvisation和pitchRange的定义。确认笔记的分割与字典和音域限制的关系,并确定可以保持其他类型的Direction的范围。

<a id="2026-11-28--note-splitterで有限performance-planを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持有限性能计划

Core 5.4.0 的直接笔记分配使有限Performance Plan 可保持。在SDK中,Plan和Visit的ID、序号、源区和Section参见、Part的Track和播放方式进行检查。方向的替代部分是不同的项目。有限Visit的诊断重新利用了现有顺序和源范围测试。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 被分割保存和重新加载后,计划一致,并在三个Visit中保持了无声、保存选项、Visit独特选项的结果。序数拒绝重复计划。分布物重建和Studio实产品之旅,这一次没有进行。

在下一个项目中,我们将研究Core 5.4.0的Visit Part取代的Direction参照,并在分割之前确定属性跟踪和范围测试,以保持角色指定的意义。
