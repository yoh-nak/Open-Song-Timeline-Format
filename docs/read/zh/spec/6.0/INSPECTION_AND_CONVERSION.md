<a id="入力検査と変換の境界ostf-60-開発草案"></a>
# 6.0 草案中的检查与转换边界

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/INSPECTION_AND_CONVERSION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/INSPECTION_AND_CONVERSION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/INSPECTION_AND_CONVERSION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](INSPECTION_AND_CONVERSION.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/INSPECTION_AND_CONVERSION.md)


<a id="d6-110--60採用"></a>
## D6-110 · 6.0 采用

在采用单个Score和OSTFP在共享SDK输入时,保持原始工作,并根据输入声明选择处理的版本。Core 5.4.0 和 6.0.0 、Manifest 1.4.0 和 2.0.0 的选择不需要创建的原始应用程序或扩展。对于单个版本的测试范围、上限和诊断,也适用于指定并打开该版本时。[共用阅读API](../../sdk/API_REFERENCE.md)

5.4 的 `docs/SDK_CONTRACT.md` 二、四、八、九和 `docs/IMPLEMENTATION_PROFILES.md` 第三条、第七条、第九条区分原与分析值、能力与基础、转换与损失。在 M1 中,您可以从单独显示曲名的客户端到使用相同的 SDK 的 Validator/Converter/DAW 来确定您在哪个阶段获得了结果。

| 处理 | 结果的含义 |
|---|---|
| 入口检查 | 返回已阅读的范围和原件。Core 的曲信息、ZIP 的物理结构等,根据测试对象显示范围。输入上限、结构错误、不响应形式的诊断区分。 |
| Validator | 完成的结构、参考和意义测试范围。包装的验证处理物理 ZIP、Manifest 和实体成员的响应、Digest 和文档间参考。如果未能查找必要的步骤,则保留适当判断。 |
| 原件保存 | 返回原来的完整字符串。哈希和长度相应于原始字符串。 |
| Converter | 输入、输出的形式和版本、转换方向、可表达的项目以及近似、不透明保持、损失。实际转换的输出提供新的工作识别。 |

5.4 的结构、必定意义和转变规则保持。根据这个规则,计划的变化,6.0的格式识别器,原始损失报告的添加,目前为零。在未来的转换中,目标方向的规则将被定义为单独,如果可能适用 5.4 Interchange 或 Lite 的默认报告,则将重复使用。

標準的 `examples/02-expanded-song.ostf` 例如,Core 5.4.0、曲名、PPQ。`original` 将其存储在另一个文件中。M1的来源在两种语言中进行了这条路径和OSTFP的先驱本地标题的测试。测试限制在 SDK API 中列出。这是M1的第一例。目前的考试结果是[發展進步](../../docs/PROGRESS.md)要记录。

[SDK API](../../sdk/API_REFERENCE.md) · [兼容性和转移](COMPATIBILITY_AND_MIGRATION.md)

<a id="54-audio-modelの検査範囲"></a>
## 5.4 音频模型的测试范围

固定 5.4.0 的 COMPLETE_MANUAL §9 AUDIO-RENDER-01 要求所有依赖源的 pin。也接受已知和符合Dajest的额外源点。§ 9.1 AUDIO-PLAY-01 的delta 应对在试验中所描述的范围、频道和样品格式的 1 对 1 反应。例如,将一个原始区域分为多个输出区域的配置合并报告为不响应。原始工作存储和转移的处理如往常,计划没有变化。

<a id="performance-visit全区間への拡張案"></a>
### Performance Visit 全域扩展

将测试对象指定为有限的Visit和其半开放间隔,分为区域开始、结束和保存选项变化的Tick。在各部分区域中,应对目标范围和原始和输出的选择。例如,如果输出区从Tick 240中选择,则区域(0,480)的两侧都不会适用相同的合规性。如果无法确定变点,则保留测试,并返回可以测试的范围。5.4 的 AUDIO-PLAY-01 和保存格式保持标准。兩個 SDK 的 6.0 測試,也包含參與區域的 Step 轉換自動化變更點。区间和边界比较次数由呼叫方限制。区域测试选项错误包含Visit 相对的半开放间隔、开始时的Score Tick、Render 和 Edit Plan ID。未解決的計劃的出力可以保留在未選擇的Comp中。在 Visit 上选择的输出区域不符合再生条件。不要改变遗产数据或图表。

区分保存Comp的选择和正常区域的Stepmute。根据 AUDIO-PLAY-01 如果有有效存储Render的参与区域的转换列车,则在有效区域中报告参与者转换自动化。例如,如果输出在Tick 1中被解除并在Tick 2中重新转换,则诊断区为 [1, 2)。未选择的区域将继续进行检查。还保持拒绝对管理対象区域进行自动化的继承规则。
