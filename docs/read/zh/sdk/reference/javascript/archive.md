<a id="javascript--open-packages-and-resolve-resources"></a>
# JavaScript · 打开工程并解析资源

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](archive.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/archive.md)



打开工程并解析资源

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [addCandidateProductionHostExtension](#addcandidateproductionhostextension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [addOstfpScoreSubtitle](#addostfpscoresubtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [appendCandidateHistorySnapshotAndReissueEvidence](#appendcandidatehistorysnapshotandreissueevidence) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [assessOstfpNativeRestore](#assessostfpnativerestore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [attachDraftPackageEvidence](#attachdraftpackageevidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [bindOstfpProductionWave](#bindostfpproductionwave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [clearOstfpAudioVisitCompSelection](#clearostfpaudiovisitcompselection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [extractOstfpInterchangeOriginal](#extractostfpinterchangeoriginal) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [insertOstfpDeviceAutomationPoint](#insertostfpdeviceautomationpoint) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspectCandidateAudioCompSelection](#inspectcandidateaudiocompselection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspectDraftOstfpTrackFreezes](#inspectdraftostfptrackfreezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspectDraftTrackFreezes](#inspectdrafttrackfreezes) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [inspectEditionOstfp](#inspecteditionostfp) | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 |
| [inspectNativeOstfpCandidate](#inspectnativeostfpcandidate) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspectNativeOstfpDraft](#inspectnativeostfpdraft) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspectOstfp](#inspectostfp) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [inspectOstfpAudioCompSelection](#inspectostfpaudiocompselection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspectOstfpHostInventory](#inspectostfphostinventory) | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 |
| [inspectOstfpMigrationSource](#inspectostfpmigrationsource) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [inspectOstfpPrefix](#inspectostfpprefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspectOstfpProductionHostExtension](#inspectostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [inspectOstfpToolsEditScope](#inspectostfptoolseditscope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspectOstfpVelocityEditScope](#inspectostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspectSuppliedOstfpExternalAsset](#inspectsuppliedostfpexternalasset) | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 |
| [materializeOstfpHarmonyCandidate](#materializeostfpharmonycandidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materializeOstfpMelodyCandidate](#materializeostfpmelodycandidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materializeOstfpPhraseCandidate](#materializeostfpphrasecandidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [openProject](#openproject) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [packageScore](#packagescore) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [preflightEditionOstfp](#preflighteditionostfp) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [readCoreSourceFramePositions](#readcoresourceframepositions) | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 |
| [readCoreSourceTickPositions](#readcoresourcetickpositions) | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 |
| [readOstfpDocumentBytes](#readostfpdocumentbytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [removeCandidateProductionHostExtension](#removecandidateproductionhostextension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [removeOstfpDeviceAutomationPoint](#removeostfpdeviceautomationpoint) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [removeOstfpScoreSubtitle](#removeostfpscoresubtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replaceCandidatePackageTitleAndReissueEvidence](#replacecandidatepackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceCandidateProductionHostExtension](#replacecandidateproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replaceCandidateScoreTitle](#replacecandidatescoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceDraftPackageTitleAndReissueEvidence](#replacedraftpackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceDraftScoreTitleAndReissueEvidence](#replacedraftscoretitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replaceMinimalOstfpScoreTitle](#replaceminimalostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceOstfpDeviceAutomationPoint](#replaceostfpdeviceautomationpoint) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replaceOstfpPluginState](#replaceostfppluginstate) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replaceOstfpScoreSubtitle](#replaceostfpscoresubtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replaceOstfpScoreTitle](#replaceostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceOstfpSidechainGain](#replaceostfpsidechaingain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [setCandidateScoreSubtitle](#setcandidatescoresubtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [setDraftScoreSubtitleAndReissueEvidence](#setdraftscoresubtitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [stageDraftTrackFreeze](#stagedrafttrackfreeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stageDraftTrackRerender](#stagedrafttrackrerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stageDraftTrackUnfreeze](#stagedrafttrackunfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stageDraftTrackUnfreezeAll](#stagedrafttrackunfreezeall) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stageOstfpAudioVisitCompSelection](#stageostfpaudiovisitcompselection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stageOstfpNativeAudioRegionCrop](#stageostfpnativeaudioregioncrop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stageOstfpNativeAudioRegionMove](#stageostfpnativeaudioregionmove) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [transferReviewedProductionHostExtension](#transferreviewedproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [validateCandidateAudioModel](#validatecandidateaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateCandidateAudioTakeGroups](#validatecandidateaudiotakegroups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validateDraftAudioModel](#validatedraftaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateEditionOstfp](#validateeditionostfp) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [validateOstfp](#validateostfp) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [validateOstfpAudioModel](#validateostfpaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateOstfpAudioTakeGroups](#validateostfpaudiotakegroups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validateOstfpCoreResourceStructure](#validateostfpcoreresourcestructure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [validateOstfpManifestAssetStructure](#validateostfpmanifestassetstructure) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [validateOstfpManifestStructure](#validateostfpmanifeststructure) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [validateOstfpResourceStructure](#validateostfpresourcestructure) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [writeCandidateAudioCompSelection](#writecandidateaudiocompselection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [writeOstfpAudioCompSelection](#writeostfpaudiocompselection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [writeOstfpCompOutputVelocities](#writeostfpcompoutputvelocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [writeOstfpNoteSplits](#writeostfpnotesplits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [writeOstfpNoteVelocities](#writeostfpnotevelocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [writeOstfpScaleAdditions](#writeostfpscaleadditions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [writeOstfpVelocityBatch](#writeostfpvelocitybatch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

## addCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#addcandidateproductionhostextension)

**使用场景**　在已有制作会话中保存新的宿主扩展设置。

**可以获得什么**　得到已在受支持 Production 文档中添加扩展的包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

添加一个新的主机扩展到现有候选人生产成员。

~~~js
await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6850) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#addostfpscoresubtitle)

**使用场景**　为尚未设置副标题的乐谱添加副标题。

**可以获得什么**　得到添加了副标题的乐谱或项目字节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

添加一个失去的分数字幕,并返回支持的 OSTFP 伴侣。

~~~js
await addOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6055) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**使用场景**　保存可恢复当前项目的检查点。

**可以获得什么**　将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

添加一个候选人检查点,并明确重申受影响的证据。

~~~js
await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3564) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[EN](../../../../en/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [JA](../../../../ja/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [ES](../../../../es/sdk/reference/javascript/archive.md#assessostfpnativerestore)

**使用场景**　在另一宿主恢复插件保存状态前检查条件。

**可以获得什么**　检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

将宿主观察到的渲染器与已保存的活动设备和精确归档绑定。

~~~js
await assessOstfpNativeRestore(project, request)
~~~

**返回值** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[声明](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [操作约定](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [调用示例](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#attachdraftpackageevidence)

**使用场景**　把证据随项目交付，并注明它对应哪份资料。

**可以获得什么**　将证据绑定到指定资料，加入包时声明其角色。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

作者和附一个活跃的草案证据文件,而不强制自己的ZIP身份。

~~~js
await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3519) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [JA](../../../../ja/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/javascript/archive.md#audiomodelplaybackerror)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~js
AudioModelPlaybackError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `new AudioModelPlaybackError(reason, renderId, editPlanId, sourceTick, interval)` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L5750) · [操作约定](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[EN](../../../../en/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [JA](../../../../ja/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [ES](../../../../es/sdk/reference/javascript/archive.md#bindostfpproductionwave)

**使用场景**　重新使用包内未绑定的原始 WAV。

**可以获得什么**　核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

为未绑定的 Production 音频源暂存经验证的原始 PCM WAVE。

~~~js
await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [操作约定](../../API_REFERENCE.md#bind-the-original-production-wav) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection)

**使用场景**　让某个 Visit 恢复使用 Take Group 的默认 Comp。

**可以获得什么**　生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

清除有限 Visit 的覆盖设置，改用 Take Group 已保存的选择进行播放。

~~~js
await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [操作约定](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## extractOstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [JA](../../../../ja/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal)

**使用场景**　提取导入时保留的外部格式原件。

**可以获得什么**　获取指定来源资料的字节和标识，保留其原始媒体格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

提取一个明确保留的交换原始,而不转换其比特。

~~~js
await extractOstfpInterchangeOriginal(source, limits, sourceId)
~~~

**返回值** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3208) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint)

**使用场景**　在空闲 Source Tick 上添加设备阶跃自动化点。

**可以获得什么**　核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备在已保存的设备阶跃自动化轨道的空闲 Source Tick 上添加一个归一化点。

~~~js
await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6744) · [操作约定](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在更改默认 Audio Comp 选项之前检查保存的 Render 参考。

~~~js
await inspectCandidateAudioCompSelection(source, limits, groupId, compId)
~~~

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6514) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes)

**使用场景**　检查已保存的冻结是否与播放区间匹配。

**可以获得什么**　核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

检查冻结草案内嵌的渲染和预期帧数，无需播放或改写项目。

~~~js
await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)
~~~

**返回值** `Promise<DraftOstfpTrackFreezeInspection>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [操作约定](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes)

**使用场景**　在 DAW 中显示已保存的冻结状态并检查断开的引用。

**可以获得什么**　获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

将已保存的冻结草案记录与已声明的 Production 输入及独立确认的 Score 摘要对照。

~~~js
inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)
~~~

**返回值** `DraftTrackFreezeInspection`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [操作约定](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [调用示例](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#inspecteditionostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspecteditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspecteditionostfp)

**使用场景**　连同关联文档打开正式 6.0 项目。

**可以获得什么**　检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

打开一个版包,只需阅读检查,包括所有支持的伴侣表格。

~~~js
await inspectEditionOstfp(source, limits, externalAssets)
~~~

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3404) · [操作约定](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate)

**使用场景**　按指定候选版或早期草案版打开项目。

**可以获得什么**　在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

開啟 M5 候選人包在解散的伴侶合同中。

~~~js
await inspectNativeOstfpCandidate(source, limits)
~~~

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3398) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectnativeostfpdraft)

**使用场景**　按指定候选版或早期草案版打开项目。

**可以获得什么**　在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

打开一个草案1包,并保留准确的外部和历史会员字节。

~~~js
await inspectNativeOstfpDraft(source, limits)
~~~

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3392) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfp)

**使用场景**　查看项目内的乐谱和资源。

**可以获得什么**　按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查一个有限的 Manifest 1.4.0 / Score 5.4.0 包,而不写到磁盘。

~~~js
await inspectOstfp(source, limits)
~~~

**返回值** `Promise<OpenedOstfp>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3146) · [操作约定](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [调用示例](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在保存之前,检查固定 OSTFP 1.4.0 Audio Comp 选项。

~~~js
await inspectOstfpAudioCompSelection(source, limits, groupId, compId)
~~~

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6521) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfphostinventory)

**使用场景**　加载前盘点宿主需处理的文档与素材。

**可以获得什么**　列出收到的项目内容，由宿主另行获取外部素材。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

返回保存的版本组合和检查的 OSTFP 的本地强制目标。

~~~js
await inspectOstfpHostInventory(project)
~~~

**返回值** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[声明](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpmigrationsource)

**使用场景**　迁移前评估旧版项目。

**可以获得什么**　查看原件、乐谱与包版本、文档和素材清单及阻碍项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查转移输入,而无需更改原始包比特或版本。

~~~js
await inspectOstfpMigrationSource(source, limits)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4871) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpprefix) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpprefix)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

了解前两个地方记录。保持输入,而不提取任何成员。

~~~js
inspectOstfpPrefix(source, maxByteLength)
~~~

**返回值** `OstfpPrefixInspection`

[声明](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension)

**使用场景**　将制作会话的宿主扩展交给兼容的适配器。

**可以获得什么**　定位扩展数据及所属文档，由适配器解释其内部格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

阅读一个模糊的制作主机扩展,而不改变包或源字节。

~~~js
await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)
~~~

**返回值** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6341) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfptoolseditscope)

**使用场景**　请求力度编辑、音阶添加或音符拆分前检查附属文档。

**可以获得什么**　获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

检查编辑依赖项。规范版包可选用已授权的外部素材字节。

~~~js
await inspectOstfpToolsEditScope(source, limits, options)
~~~

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6309) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

在提交速度编辑之前,检查包和伴侣审查要求。

~~~js
await inspectOstfpVelocityEditScope(source, limits, options)
~~~

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6331) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset)

**使用场景**　检查另行取得的声音素材是否为项目要求的文件。

**可以获得什么**　将宿主已取得的字节与声明比对，由调用方控制外部获取。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查由主机授权后提供的比特,而无需抓住URI。

~~~js
await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)
~~~

**返回值** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate)

**使用场景**　我想把和弦候选应用到现有 OSTFP 的副本。

**可以获得什么**　核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

核对和声候选与原 ZIP 的身份，并返回新的 OSTFP 2.0。

~~~js
await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6161) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate)

**使用场景**　将旋律候选应用到现有项目的片段。

**可以获得什么**　核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回新的 OSTFP 2.0，将旋律音符写入一个片段，并更新纯路由 Production 的绑定。

~~~js
await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6174) · [操作约定](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate)

**使用场景**　一次将三个声部的乐句应用到现有项目。

**可以获得什么**　校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回包含三个已校验声部的 OSTFP 2.0，并更新仅含路由配置的 Production 引用。

~~~js
await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6187) · [操作约定](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L160)

## openProject

[EN](../../../../en/sdk/reference/javascript/archive.md#openproject) · [JA](../../../../ja/sdk/reference/javascript/archive.md#openproject) · [ES](../../../../es/sdk/reference/javascript/archive.md#openproject)

**使用场景**　在编辑器中打开用户选择的 .ostf 或 .ostfp。

**可以获得什么**　从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

通过其比特和宣布版打开一个单独的分数或 OSTFP。

~~~js
await openProject(source, limits)
~~~

**返回值** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3174) · [操作约定](../../API_REFERENCE.md#edition-companion-resources) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [JA](../../../../ja/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~js
OstfpVelocityEditReviewError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `new OstfpVelocityEditReviewError(reviews)` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L6301) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## packageScore

[EN](../../../../en/sdk/reference/javascript/archive.md#packagescore) · [JA](../../../../ja/sdk/reference/javascript/archive.md#packagescore) · [ES](../../../../es/sdk/reference/javascript/archive.md#packagescore)

**使用场景**　把手头的独立乐谱以项目形式交付。

**可以获得什么**　得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

创建一个三位一体的 OSTFP 从一个单独的分数,保留其原始字节。

~~~js
await packageScore(source, limits, projectId, title)
~~~

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3153) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#preflighteditionostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#preflighteditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#preflighteditionostfp)

**使用场景**　打开 OSTFP 前查看可用操作和额外检查。

**可以获得什么**　可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查能否打开文件和逐字节保留原始数据。可以选择获取单独验证的乐谱概览。

~~~js
await preflightEditionOstfp(source, limits, externalAssets, options)
~~~

**返回值** `Promise<EditionOstfpPreflight>`

[声明](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition)

**使用场景**　向歌曲添加首个副标题前预览修改。

**可以获得什么**　取得新增副标题的预览，并与原件标识比对。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测输入失踪的分数子标题的包效应。

~~~js
await previewOstfpScoreSubtitleAddition(source, subtitle, limits)
~~~

**返回值** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5966) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

Inventory 消化受现有 Score 子标题的替代影响的链接。

~~~js
await previewOstfpScoreSubtitleEdit(source, subtitle, limits)
~~~

**返回值** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5957) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测删除现有 Score 子标题的包效应。

~~~js
await previewOstfpScoreSubtitleRemoval(source, limits)
~~~

**返回值** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5975) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoretitleedit)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

存储由一个评分标题编辑影响的验证的本地消化结合。

~~~js
await previewOstfpScoreTitleEdit(source, title, limits)
~~~

**返回值** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5948) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## readCoreSourceFramePositions

[EN](../../../../en/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [JA](../../../../ja/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [ES](../../../../es/sdk/reference/javascript/archive.md#readcoresourceframepositions)

**使用场景**　把含速度变化的乐曲事件换算成音频采样位置。

**可以获得什么**　按原始 BPM 积分，返回精确帧分数及舍入后的位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按指定采样率将有序 Source Tick 换算为精确帧和最近采样索引，半帧时取偶数。

~~~js
readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)
~~~

**返回值** `readonly CoreSourceFramePosition[]`

[声明](../../../../../../sdk/typescript/src/package.ts#L1569) · [操作约定](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[EN](../../../../en/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [JA](../../../../ja/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [ES](../../../../es/sdk/reference/javascript/archive.md#readcoresourcetickpositions)

**使用场景**　从 WAV 起点将音符候选放到乐曲时间线上。

**可以获得什么**　沿速度变化将音频帧位置转换为约分后的源 Tick。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

依据记录的速度图，将从明确源 Tick 开始的非递减音频帧偏移转换为源 Tick。

~~~js
readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)
~~~

**返回值** `readonly CoreSourceTickPosition[]`

[声明](../../../../../../sdk/typescript/src/package.ts#L1602) · [调用示例](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[EN](../../../../en/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [JA](../../../../ja/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [ES](../../../../es/sdk/reference/javascript/archive.md#readostfpdocumentbytes)

**使用场景**　从包中按原样提取指定乐谱或附属文档。

**可以获得什么**　核对声明路径与摘要后得到目标文档的字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

阅读一个独特地宣布的分数或伴侣,其准确的存储路径和消化。

~~~js
await readOstfpDocumentBytes(source, limits, path)
~~~

**返回值** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4847) · [操作约定](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#removecandidateproductionhostextension)

**使用场景**　仅移除项目中指定的宿主扩展。

**可以获得什么**　取得已移除唯一指定扩展的包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

从候选人生产中删除一个独特地识别的主机扩展。

~~~js
await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6880) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint)

**使用场景**　从设备的阶跃自动化中删除一个点。

**可以获得什么**　核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备从至少有两个点的已保存设备阶跃自动化轨道中删除一个点。

~~~js
await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6752) · [操作约定](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#removeostfpscoresubtitle)

**使用场景**　删除已保存的副标题。

**可以获得什么**　得到已移除副标题字段的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

删除现有 Score 子标题,并将支持的 OSTFP 伴侣重新联系起来。

~~~js
await removeOstfpScoreSubtitle(source, expected, limits)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6062) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence)

**使用场景**　更改项目名后，使证据仍关联到更新的 Manifest。

**可以获得什么**　得到更新了包标题及受影响证据绑定的输出。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑候选人宣言标题,并明确重复其内置的证据。

~~~js
await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3555) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension)

**使用场景**　将已复核的宿主扩展设置应用到项目。

**可以获得什么**　取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在候选人 OSTFP 中取代一个现有模糊的付费负担,而无需重新绑定得分。

~~~js
await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6842) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidatescoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

编辑一个候选人 OSTFP 中的分数标题,并在分散的 metadata rewrite 合同中编辑。

~~~js
await replaceCandidateScoreTitle(source, limits, title)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3574) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence)

**使用场景**　更改项目名后，使证据仍关联到更新的 Manifest。

**可以获得什么**　得到更新了包标题及受影响证据绑定的输出。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑《宣言》标题,并明确重申所有包含的证据。

~~~js
await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3539) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence)

**使用场景**　修改草案项目乐谱的标题或副标题，并保持依赖文档一致。

**可以获得什么**　执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑得分标题,拒绝允许的同伴,并重新提交证据。

~~~js
await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3546) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

生产一个新的最低 OSTFP 与更改的分数标题和匹配的 Manifest 消化。

~~~js
await replaceMinimalOstfpScoreTitle(source, expected, title, limits)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6034) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint)

**使用场景**　编辑设备已保存的一个阶跃自动化点。

**可以获得什么**　核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备修改已保存的设备阶跃自动化轨道上某个现有 Source Tick 的归一化值。

~~~js
await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6736) · [操作约定](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfppluginstate)

**使用场景**　将编辑后的状态保存到现有插件插槽。

**可以获得什么**　核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备替换 OSTFP 2.0 中专门绑定到一个插槽的原生插件状态。

~~~js
await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6606) · [操作约定](../../API_REFERENCE.md#replace-saved-plug-in-state) · [调用示例](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle)

**使用场景**　修正已有副标题的文字。

**可以获得什么**　得到已替换目标副标题的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

取代现有 Score 子标题,并重新连接支持的 OSTFP 合作伙伴。

~~~js
await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6048) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpscoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

在 OSTFP 中取代一个分数标题,同时保留所有声明的本地资产和债券。

~~~js
await replaceOstfpScoreTitle(source, expected, title, limits)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6041) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpsidechaingain)

**使用场景**　保存发送到压缩器等处理器检测输入的静态增益。

**可以获得什么**　核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

暂存对 Production 中一条已保存的侧链连接的静态增益修改。

~~~js
await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6679) · [操作约定](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [调用示例](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#setcandidatescoresubtitle)

**使用场景**　为独立 6.0 乐谱或受支持的项目包设置副标题。

**可以获得什么**　取得单独的编辑输出，保留原始输入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置一个候选人分数子标题,或者通过提供零来删除它。

~~~js
await setCandidateScoreSubtitle(source, limits, subtitle)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3580) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence)

**使用场景**　修改草案项目乐谱的标题或副标题，并保持依赖文档一致。

**可以获得什么**　执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

设置一个草案 Score 子标题,或者通过提供 null 来删除它。

~~~js
await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3586) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackfreeze)

**使用场景**　将已验证的渲染保存为冻结音频。

**可以获得什么**　保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

将外部渲染的 PCM WAVE 暂存为显式冻结草案。宿主负责条件式保存。

~~~js
await stageDraftTrackFreeze(source, limits, request, render, externalAssets)
~~~

**返回值** `Promise<DraftTrackFreezeStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [操作约定](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackrerender)

**使用场景**　将冻结轨道切换到新渲染。

**可以获得什么**　获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

用宿主的新渲染替换一个已保存的冻结，并保留原 WAVE 供现有引用使用。

~~~js
await stageDraftTrackRerender(source, limits, request, render, externalAssets)
~~~

**返回值** `Promise<DraftTrackFreezeStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [操作约定](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [调用示例](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze)

**使用场景**　解冻轨道并保留当前混音设置。

**可以获得什么**　获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备移除一条冻结记录，同时保留渲染和现有的全部混音设置。

~~~js
await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)
~~~

**返回值** `Promise<DraftTrackUnfreezeStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [操作约定](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [调用示例](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall)

**使用场景**　一次解冻项目中的所有轨道。

**可以获得什么**　检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

验证已保存的全部冻结轨道，在一个候选中清除记录并保留全部渲染素材。

~~~js
await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)
~~~

**返回值** `Promise<DraftTrackUnfreezeAllStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [操作约定](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [调用示例](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection)

**使用场景**　让某一遍重复区间使用其他录音或静音。

**可以获得什么**　生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

为带有受支持的 Production 路由和附属文档的 OSTFP 生成有限 Visit 的选择候选。

~~~js
await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [操作约定](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop)

**使用场景**　修改已绑定 WAV 的起始帧与播放帧数。

**可以获得什么**　核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在已审核的 OSTFP 中准备已绑定原生音频区段的源帧裁剪。

~~~js
await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [操作约定](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove)

**使用场景**　将已绑定的音频区段移到歌曲中的另一位置。

**可以获得什么**　准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在已审核的 OSTFP 中准备已绑定原生音频区段的时间线移动。

~~~js
await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [操作约定](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension)

**使用场景**　将已复核的宿主扩展设置应用到项目。

**可以获得什么**　取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

从固定 OSTFP 1.4 来源向候选人申请主机审查的付款负担。

~~~js
await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6858) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## validateCandidateAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatecandidateaudiomodel)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在候选人 OSTFP 包中报告音频模型的发现。

~~~js
await validateCandidateAudioModel(source, limits)
~~~

**返回值** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3490) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[EN](../../../../en/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups)

**使用场景**　播放前发现 take 组或 comp 的引用错误。

**可以获得什么**　可在受支持的 Production 文档中定位归属与选择问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

报告保存了生产音频采集集团对候选人OSTFP包的选择诊断。

~~~js
await validateCandidateAudioTakeGroups(source, limits, maxChecks)
~~~

**返回值** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4931) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatedraftaudiomodel)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

报告来自本地包阅读器的音频模型发现。

~~~js
await validateDraftAudioModel(source, limits)
~~~

**返回值** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3485) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#validateeditionostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateeditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateeditionostfp)

**使用场景**　打开 6.0 项目并查找选段或附属文档的问题。

**可以获得什么**　通过报告定位包内成员及 JSON Pointer。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查 6.0 OSTFP 的绑定成员、Take Group、Generation Context 和 Reproducibility 引用图。

~~~js
await validateEditionOstfp(source, limits, externalAssets)
~~~

**返回值** `Promise<EditionOstfpValidationReport>`

[声明](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfp)

**使用场景**　向用户说明打开项目失败在哪一步。

**可以获得什么**　结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

运行有限的基线包检查,在一个阶段失败时保留捕获的比特。

~~~js
await validateOstfp(source, limits)
~~~

**返回值** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3292) · [操作约定](../../API_REFERENCE.md#ostfpの段階別validator) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpaudiomodel)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

检查一个基线 OSTFP 项目的支持的音频模型语法。

~~~js
await validateOstfpAudioModel(source, limits)
~~~

**返回值** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3495) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups)

**使用场景**　播放前发现 take 组或 comp 的引用错误。

**可以获得什么**　可在受支持的 Production 文档中定位归属与选择问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

该报告保存了生产音频采集集团对OSTFP包的选择诊断。

~~~js
await validateOstfpAudioTakeGroups(source, limits, maxChecks)
~~~

**返回值** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4926) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure)

**使用场景**　查找内嵌乐谱中的无效资源声明。

**可以获得什么**　通过目标成员和诊断位置找到需修正的声明。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

报告资源结构的发现,在实际的Manifest Score成员路径。

~~~js
await validateOstfpCoreResourceStructure(source, limits)
~~~

**返回值** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3257) · [操作约定](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure)

**使用场景**　读取素材清单与资源绑定前发现写错的条目。

**可以获得什么**　对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告显示资产和强制结构,而不解决声明。

~~~js
await validateOstfpManifestAssetStructure(source, limits)
~~~

**返回值** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3227) · [操作约定](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpmanifeststructure)

**使用场景**　单独检查 Manifest 文档。

**可以获得什么**　可区分 Manifest 的结构问题与项目包整体的验证结果。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告限制了Manifest 1.4.0结构,在会员或资源解决之前。

~~~js
await validateOstfpManifestStructure(source, limits)
~~~

**返回值** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3234) · [操作约定](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpresourcestructure)

**使用场景**　集中检查乐谱和 DSP 文档的资源条目。

**可以获得什么**　按受支持文档分别取得资源结构的问题位置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告基线分数和支持的伴侣资源结构发现。

~~~js
await validateOstfpResourceStructure(source, limits)
~~~

**返回值** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3265) · [操作约定](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#writecandidateaudiocompselection)

**使用场景**　切换下次打开项目时选中的音频 comp。

**可以获得什么**　得到已更新选中项的项目包，切换后的音频合成由播放端处理。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在 OSTFP 候选人中更改已保存的 Audio Comps 选项。

~~~js
await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6384) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpaudiocompselection)

**使用场景**　切换下次打开项目时选中的音频 comp。

**可以获得什么**　得到已更新选中项的项目包，切换后的音频合成由播放端处理。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

更改保存的选项,同时保持 OSTFP 1.4.0 和 Core 5.4.0。

~~~js
await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6395) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities)

**使用场景**　修改已采纳 comp 输出音符的力度。

**可以获得什么**　取得已更新相应输出音符力度的乐谱或项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

准备一个 OSTFP 速度编辑限制到所谓的 Comp 的输出笔记。

~~~js
await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6128) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpnotesplits)

**使用场景**　分割并保存含素材的 OSTFP 项目内的音符。

**可以获得什么**　先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

![将Pitch 60的持久声音分为相同高度的2个声音。](../../../../../images/api/zh/note-split.svg)

在此独立 Core 示例中，原本在 800～1040 tick 持续发声的音符拆为两个同音高音符，分别占 800～900 和 920～1040 tick。中间的 20 tick 为休止。

准备一个笔记分成一个 OSTFP 1.4 包与可选路由 - 仅生产。

~~~js
await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6200) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpnotevelocities)

**使用场景**　调整并保存 OSTFP 项目中的音符力度。

**可以获得什么**　在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

![3 音速的比较。只有兩個選擇的聲音會改變。](../../../../../images/api/zh/velocity.svg)

在这个独立 Core 编辑示例中，第一个音符的力度从 60 改为 70。第二个原本未设置力度，现设为 50。选区外音符的力度保持为 55。

直接写下 Score Note 速度的变化与可选路由 - 仅生产。

~~~js
await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6076) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpscaleadditions)

**使用场景**　把已协商的音阶写入歌曲，使其他应用能直接读取。

**可以获得什么**　得到已在选中区间添加音阶的乐谱或受支持的项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

将尺寸添加到 OSTFP 1.4 得分,可选路由 - 仅生产。

~~~js
await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6146) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpvelocitybatch)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

准备一个基线或候选 OSTFP 输出,以便多次直接剪辑编辑。

~~~js
await writeOstfpVelocityBatch(source, expected, limits, edits, options)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6113) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
