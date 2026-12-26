<a id="typescript--open-packages-and-resolve-resources"></a>
# TypeScript · 打开工程并解析资源

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](archive.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/archive.md)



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
| [CoreSourceFramePosition](#coresourceframeposition) | 查看接近半帧的音频事件最终放在哪一帧 | 保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。 |
| [CoreSourceTickPosition](#coresourcetickposition) | 找出音频事件对应的精确 Tick | 返回音频帧，并以分子和分母字符串表示精确源 Tick。 |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftScoreMetadataEditOptions](#draftscoremetadataeditoptions) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeRequest](#drafttrackfreezerequest) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [EditionOstfpPreflight](#editionostfppreflight) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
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
| [OpenedOstfp](#openedostfp) | 检查已打开项目的音频帧或侧链 | 保留原始字节和引用，并在读取结果中提供音频帧映射和侧链路由。 |
| [openProject](#openproject) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAutomationValue](#ostfpautomationvalue) | 显示播放光标位置应使用的参数值。 | 将控制轨、控制目标、值的来源及求值结果对应起来。 |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | 将 fit 区段的播放位置映射到波形游标 | 以分数读取精确素材帧位置，同时查看保存的音高策略。 |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpInspection](#ostfpinspection) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [OstfpLimits](#ostfplimits) | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 |
| [OstfpLiveAudioOptions](#ostfpliveaudiooptions) | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryState](#ostfpmidientrystate) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | 按原始素材和精确时间放置保存的区域 | 读取所引用的音频、裁剪范围、采样率以及精确的起止位置。 |
| [OstfpNativePhase](#ostfpnativephase) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpNativeRestoreRequest](#ostfpnativerestorerequest) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 |
| [OstfpProductionRoute](#ostfpproductionroute) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | 读取已保存的侧链来源、增益和声像 | 通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。 |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpSoloInspection](#ostfpsoloinspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [packageScore](#packagescore) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [preflightEditionOstfp](#preflighteditionostfp) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | 在绑定 WAV 前将已审查项目保存在历史中 | 指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。 |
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
| [UnboundOstfpResource](#unboundostfpresource) | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 |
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

[EN](../../../../en/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#addcandidateproductionhostextension)

**使用场景**　在已有制作会话中保存新的宿主扩展设置。

**可以获得什么**　得到已在受支持 Production 文档中添加扩展的包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

添加一个新的主机扩展到现有候选人生产成员。

~~~typescript
addCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**调用方式** `await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6850) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#addostfpscoresubtitle)

**使用场景**　为尚未设置副标题的乐谱添加副标题。

**可以获得什么**　得到添加了副标题的乐谱或项目字节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

添加一个失去的分数字幕,并返回支持的 OSTFP 伴侣。

~~~typescript
addOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**调用方式** `await addOstfpScoreSubtitle(source, expected, subtitle, limits)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6055) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**使用场景**　保存可恢复当前项目的检查点。

**可以获得什么**　将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

添加一个候选人检查点,并明确重申受影响的证据。

~~~typescript
appendCandidateHistorySnapshotAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**调用方式** `await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3564) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[EN](../../../../en/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [JA](../../../../ja/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [ES](../../../../es/sdk/reference/typescript/archive.md#assessostfpnativerestore)

**使用场景**　在另一宿主恢复插件保存状态前检查条件。

**可以获得什么**　检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

将宿主观察到的渲染器与已保存的活动设备和精确归档绑定。

~~~typescript
assessOstfpNativeRestore(project: OstfpInspection<CoreReadVersion>, request: OstfpNativeRestoreRequest): Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...
~~~

**调用方式** `await assessOstfpNativeRestore(project, request)`

**返回值** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[声明](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [操作约定](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [调用示例](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#attachdraftpackageevidence)

**使用场景**　把证据随项目交付，并注明它对应哪份资料。

**可以获得什么**　将证据绑定到指定资料，加入包时声明其角色。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

作者和附一个活跃的草案证据文件,而不强制自己的ZIP身份。

~~~typescript
attachDraftPackageEvidence(source: Uint8Array, limits: OstfpLimits, role: PackageEvidenceRole, id: string, path: string, maxDocumentBytes: number): Promise<ByteSequence>
~~~

**调用方式** `await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3519) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [JA](../../../../ja/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/typescript/archive.md#audiomodelplaybackerror)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
AudioModelPlaybackError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(readonly reason: "selection-conflict" \| "unresolved-plan" \| "participant-mute-automation", readonly renderId: string, readonly editPlanId: string, readonly sourceTick: number, readonly interval?: Readonly<{ planId: string; visitId: string; startTick: number; endTick: number }>): AudioModelPlaybackError` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L5750) · [操作约定](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[EN](../../../../en/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [JA](../../../../ja/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [ES](../../../../es/sdk/reference/typescript/archive.md#bindostfpproductionwave)

**使用场景**　重新使用包内未绑定的原始 WAV。

**可以获得什么**　核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

为未绑定的 Production 音频源暂存经验证的原始 PCM WAVE。

~~~typescript
bindOstfpProductionWave(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, resourceId: string, assetId: string, memberPath: string, wav: Uint8Array, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**调用方式** `await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [操作约定](../../API_REFERENCE.md#bind-the-original-production-wav) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection)

**使用场景**　让某个 Visit 恢复使用 Take Group 的默认 Comp。

**可以获得什么**　生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

清除有限 Visit 的覆盖设置，改用 Take Group 已保存的选择进行播放。

~~~typescript
clearOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**调用方式** `await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [操作约定](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## CoreSourceFramePosition

[EN](../../../../en/sdk/reference/typescript/archive.md#coresourceframeposition) · [JA](../../../../ja/sdk/reference/typescript/archive.md#coresourceframeposition) · [ES](../../../../es/sdk/reference/typescript/archive.md#coresourceframeposition)

**使用场景**　查看接近半帧的音频事件最终放在哪一帧。

**可以获得什么**　保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

一个 Source Tick、约分后的精确帧分数和半帧取偶数的采样索引。

~~~typescript
CoreSourceFramePosition
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `sourceTick: number` | — |
| `numerator: string` | 约分后的精确帧分子和分母，以十进制字符串表示。 |
| `denominator: string` | — |
| `sampleFrame: number` | 最近的采样索引，恰好半帧时舍入到偶数。 |

**使用的** [readCoreSourceFramePositions](archive.md#readcoresourceframepositions)

[声明](../../../../../../sdk/typescript/src/package.ts#L1527)

## CoreSourceTickPosition

[EN](../../../../en/sdk/reference/typescript/archive.md#coresourcetickposition) · [JA](../../../../ja/sdk/reference/typescript/archive.md#coresourcetickposition) · [ES](../../../../es/sdk/reference/typescript/archive.md#coresourcetickposition)

**使用场景**　找出音频事件对应的精确 Tick。

**可以获得什么**　返回音频帧，并以分子和分母字符串表示精确源 Tick。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

音频帧偏移及其精确约分后的源 Tick。

~~~typescript
CoreSourceTickPosition
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `audioFrame: number` | — |
| `numerator: string` | — |
| `denominator: string` | — |

**使用的** [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions)

[声明](../../../../../../sdk/typescript/src/package.ts#L1595)

## DraftAudioModelDeferredRender

[EN](../../../../en/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftAudioModelDeferredRender
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `renderId: string` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `blockedBy: DraftAudioModelDiagnostic` | — |

**使用的** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[声明](../../../../../../sdk/typescript/src/package.ts#L3457)

## DraftAudioModelDiagnostic

[EN](../../../../en/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftAudioModelDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

**使用的** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[声明](../../../../../../sdk/typescript/src/package.ts#L3452)

## DraftBoundTrackFreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftboundtrackfreeze)

**使用场景**　检查已保存的冻结是否与播放区间匹配。

**可以获得什么**　核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftBoundTrackFreeze
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: readonly ("unbound-render" \| "unsupported-pcm" \| "pcm-declaration-mismatch" \| "timing-unavailable" \| "render-length-mismatch")[]` | — |
| `observedFrameCount: number \| null` | — |
| `expectedFrameCount: number \| null` | — |

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L36)

## DraftOstfpTrackFreezeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection)

**使用场景**　检查已保存的冻结是否与播放区间匹配。

**可以获得什么**　核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftOstfpTrackFreezeInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `productionPath: string` | — |
| `records: readonly DraftBoundTrackFreeze[]` | — |

**使用的** [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes)

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L44)

## DraftScoreMetadataEditOptions

[EN](../../../../en/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions)

**使用场景**　修改草案项目乐谱的标题或副标题，并保持依赖文档一致。

**可以获得什么**　执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~typescript
DraftScoreMetadataEditOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `reissueAudioRenders?: boolean` | — |

**使用的** [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) · [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)

[声明](../../../../../../sdk/typescript/src/package.ts#L3594)

## DraftTrackFreezeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezeinspection)

**使用场景**　在 DAW 中显示已保存的冻结状态并检查断开的引用。

**可以获得什么**　获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftTrackFreezeInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `records: readonly DraftTrackFreezeRecordInspection[]` | — |

**使用的** [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes)

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L31)

## DraftTrackFreezeRecordInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection)

**使用场景**　在 DAW 中显示已保存的冻结状态并检查断开的引用。

**可以获得什么**　获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftTrackFreezeRecordInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `scoreSha256: string` | — |
| `inputProjectSha256: string` | — |
| `issues: readonly ( "missing-channel" \| "ambiguous-channel" \| "ineligible-channel" \| "stale-score" \| "missing-render-asset" \| "ambiguous-render-asset" \| "invalid-render-declaration" \| "channel-count-mismatch" )[]` | — |

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L19)

## DraftTrackFreezeRequest

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezerequest)

**使用场景**　将已验证的渲染保存为冻结音频。

**可以获得什么**　保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftTrackFreezeRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `inputProjectSha256: string` | — |

**使用的** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L50)

## DraftTrackFreezeStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezestaging)

**使用场景**　将已验证的渲染保存为冻结音频。

**可以获得什么**　保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftTrackFreezeStaging
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**使用的** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L57)

## DraftTrackUnfreezeAllStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging)

**使用场景**　一次解冻项目中的所有轨道。

**可以获得什么**　检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftTrackUnfreezeAllStaging
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: readonly DraftTrackFreezeRecordInspection[]` | — |

**使用的** [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall)

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L69)

## DraftTrackUnfreezeStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackunfreezestaging)

**使用场景**　解冻轨道并保留当前混音设置。

**可以获得什么**　获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
DraftTrackUnfreezeStaging
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| null` | — |

**使用的** [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze)

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L63)

## EditionOstfpPreflight

[EN](../../../../en/sdk/reference/typescript/archive.md#editionostfppreflight) · [JA](../../../../ja/sdk/reference/typescript/archive.md#editionostfppreflight) · [ES](../../../../es/sdk/reference/typescript/archive.md#editionostfppreflight)

**使用场景**　打开 OSTFP 前查看可用操作和额外检查。

**可以获得什么**　可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

可移植的打开评估。试听范围为项目内已保存的备用音频。

~~~typescript
EditionOstfpPreflight
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `version: 1` | — |
| `originalIdentity: ArtifactIdentity \| null` | — |
| `declaredVersions: Readonly<{ package: string; score: string }> \| null` | Manifest 声明的版本对。兼容性和验证结果请查看各项操作的判定。 |
| `documentVersions: Readonly<{ package: string; score: string; documents: readonly Readonly<{ path: string; family: string; version: string }>[]; }> \| null` | — |
| `scoreOverview?: Readonly<{ memberPath: string; version: "6.0.0"; title: string; ppq: number; identity: Readonly<ArtifactIdentity>; }> \| null` | 单独验证的乐谱元数据，仅在明确请求时提供。 |
| `verifiedExternalAssets?: readonly Readonly<{ id: string; pointer: string; identity: Readonly<ArtifactIdentity>; }>[]` | 所提供的字节与 Manifest 声明匹配的素材，按声明顺序排列。 |
| `operations: Readonly<Record<"read" \| "preserve" \| "edit" \| "preview" \| "offlineRender" \| "realTime", Operation> & { readScore?: Operation }>` | — |
| `retainedAudioCandidates: readonly Readonly<{ id: string; deviceId: string; graphId: string; assetId: string; assetStatus: string; savedRegionIds: readonly string[]; relationship: string \| null; issues: readonly string[]; }>[]` | — |
| `findings: readonly Finding[]` | — |

**使用的** [preflightEditionOstfp](archive.md#preflighteditionostfp)

[声明](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L109)

## EditionOstfpValidationReport

[EN](../../../../en/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [JA](../../../../ja/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [ES](../../../../es/sdk/reference/typescript/archive.md#editionostfpvalidationreport)

**使用场景**　打开 6.0 项目并查找选段或附属文档的问题。

**可以获得什么**　通过报告定位包内成员及 JSON Pointer。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

6.0 包限定检查的结果及可确定的位置。

~~~typescript
EditionOstfpValidationReport
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: OstfpInspection<"6.0.0"> \| null` | — |
| `diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string }>[]` | — |
| `error: Readonly<Diagnostic> \| null` | — |
| `errorMemberPath: string \| null` | — |
| `errorPointer: string \| null` | — |
| `errorTargetId?: string` | ▁在可用的情况下,识别以主错误命名的资源、资产或文档。 |

**使用的** [validateEditionOstfp](archive.md#validateeditionostfp)

[声明](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L16)

## extractOstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [JA](../../../../ja/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal)

**使用场景**　提取导入时保留的外部格式原件。

**可以获得什么**　获取指定来源资料的字节和标识，保留其原始媒体格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

提取一个明确保留的交换原始,而不转换其比特。

~~~typescript
extractOstfpInterchangeOriginal(source: Uint8Array, limits: OstfpLimits, sourceId: string): Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>
~~~

**调用方式** `await extractOstfpInterchangeOriginal(source, limits, sourceId)`

**返回值** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3208) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint)

**使用场景**　在空闲 Source Tick 上添加设备阶跃自动化点。

**可以获得什么**　核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备在已保存的设备阶跃自动化轨道的空闲 Source Tick 上添加一个归一化点。

~~~typescript
insertOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**调用方式** `await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6744) · [操作约定](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在更改默认 Audio Comp 选项之前检查保存的 Render 参考。

~~~typescript
inspectCandidateAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**调用方式** `await inspectCandidateAudioCompSelection(source, limits, groupId, compId)`

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6514) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes)

**使用场景**　检查已保存的冻结是否与播放区间匹配。

**可以获得什么**　核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

检查冻结草案内嵌的渲染和预期帧数，无需播放或改写项目。

~~~typescript
inspectDraftOstfpTrackFreezes(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftOstfpTrackFreezeInspection>
~~~

**调用方式** `await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)`

**返回值** `Promise<DraftOstfpTrackFreezeInspection>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [操作约定](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes)

**使用场景**　在 DAW 中显示已保存的冻结状态并检查断开的引用。

**可以获得什么**　获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

将已保存的冻结草案记录与已声明的 Production 输入及独立确认的 Score 摘要对照。

~~~typescript
inspectDraftTrackFreezes(source: Uint8Array, maxByteLength: number, activeScoreSha256: string): DraftTrackFreezeInspection
~~~

**调用方式** `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)`

**返回值** `DraftTrackFreezeInspection`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [操作约定](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [调用示例](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#inspecteditionostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspecteditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspecteditionostfp)

**使用场景**　连同关联文档打开正式 6.0 项目。

**可以获得什么**　检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

打开一个版包,只需阅读检查,包括所有支持的伴侣表格。

~~~typescript
inspectEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**调用方式** `await inspectEditionOstfp(source, limits, externalAssets)`

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3404) · [操作约定](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate)

**使用场景**　按指定候选版或早期草案版打开项目。

**可以获得什么**　在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

開啟 M5 候選人包在解散的伴侶合同中。

~~~typescript
inspectNativeOstfpCandidate(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**调用方式** `await inspectNativeOstfpCandidate(source, limits)`

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3398) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectnativeostfpdraft)

**使用场景**　按指定候选版或早期草案版打开项目。

**可以获得什么**　在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

打开一个草案1包,并保留准确的外部和历史会员字节。

~~~typescript
inspectNativeOstfpDraft(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>
~~~

**调用方式** `await inspectNativeOstfpDraft(source, limits)`

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3392) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfp)

**使用场景**　查看项目内的乐谱和资源。

**可以获得什么**　按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查一个有限的 Manifest 1.4.0 / Score 5.4.0 包,而不写到磁盘。

~~~typescript
inspectOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OpenedOstfp>
~~~

**调用方式** `await inspectOstfp(source, limits)`

**返回值** `Promise<OpenedOstfp>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3146) · [操作约定](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [调用示例](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在保存之前,检查固定 OSTFP 1.4.0 Audio Comp 选项。

~~~typescript
inspectOstfpAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**调用方式** `await inspectOstfpAudioCompSelection(source, limits, groupId, compId)`

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6521) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfphostinventory)

**使用场景**　加载前盘点宿主需处理的文档与素材。

**可以获得什么**　列出收到的项目内容，由宿主另行获取外部素材。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

返回保存的版本组合和检查的 OSTFP 的本地强制目标。

~~~typescript
inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>): Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>
~~~

**调用方式** `await inspectOstfpHostInventory(project)`

**返回值** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[声明](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpmigrationsource)

**使用场景**　迁移前评估旧版项目。

**可以获得什么**　查看原件、乐谱与包版本、文档和素材清单及阻碍项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查转移输入,而无需更改原始包比特或版本。

~~~typescript
inspectOstfpMigrationSource(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**调用方式** `await inspectOstfpMigrationSource(source, limits)`

**返回值** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4871) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpprefix) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpprefix)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

了解前两个地方记录。保持输入,而不提取任何成员。

~~~typescript
inspectOstfpPrefix(source: Uint8Array, maxByteLength: number): OstfpPrefixInspection
~~~

**调用方式** `inspectOstfpPrefix(source, maxByteLength)`

**返回值** `OstfpPrefixInspection`

[声明](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension)

**使用场景**　将制作会话的宿主扩展交给兼容的适配器。

**可以获得什么**　定位扩展数据及所属文档，由适配器解释其内部格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

阅读一个模糊的制作主机扩展,而不改变包或源字节。

~~~typescript
inspectOstfpProductionHostExtension(source: Uint8Array, limits: OstfpLimits, namespace: string, version: string, options: { readonly candidate?: boolean } = {}): Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>
~~~

**调用方式** `await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)`

**返回值** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6341) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfptoolseditscope)

**使用场景**　请求力度编辑、音阶添加或音符拆分前检查附属文档。

**可以获得什么**　获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

检查编辑依赖项。规范版包可选用已授权的外部素材字节。

~~~typescript
inspectOstfpToolsEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**调用方式** `await inspectOstfpToolsEditScope(source, limits, options)`

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6309) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

在提交速度编辑之前,检查包和伴侣审查要求。

~~~typescript
inspectOstfpVelocityEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**调用方式** `await inspectOstfpVelocityEditScope(source, limits, options)`

**返回值** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6331) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset)

**使用场景**　检查另行取得的声音素材是否为项目要求的文件。

**可以获得什么**　将宿主已取得的字节与声明比对，由调用方控制外部获取。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查由主机授权后提供的比特,而无需抓住URI。

~~~typescript
inspectSuppliedOstfpExternalAsset(project: OstfpInspection<CoreReadVersion>, assetId: string, source: Uint8Array, maxByteLength: number): Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>
~~~

**调用方式** `await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)`

**返回值** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate)

**使用场景**　我想把和弦候选应用到现有 OSTFP 的副本。

**可以获得什么**　核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

核对和声候选与原 ZIP 的身份，并返回新的 OSTFP 2.0。

~~~typescript
materializeOstfpHarmonyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate): Promise<ByteSequence>
~~~

**调用方式** `await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6161) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate)

**使用场景**　将旋律候选应用到现有项目的片段。

**可以获得什么**　核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回新的 OSTFP 2.0，将旋律音符写入一个片段，并更新纯路由 Production 的绑定。

~~~typescript
materializeOstfpMelodyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate): Promise<ByteSequence>
~~~

**调用方式** `await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6174) · [操作约定](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate)

**使用场景**　一次将三个声部的乐句应用到现有项目。

**可以获得什么**　校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回包含三个已校验声部的 OSTFP 2.0，并更新仅含路由配置的 Production 引用。

~~~typescript
materializeOstfpPhraseCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate): Promise<ByteSequence>
~~~

**调用方式** `await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6187) · [操作约定](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L160)

## OpenedOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#openedostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#openedostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#openedostfp)

**使用场景**　检查已打开项目的音频帧或侧链。

**可以获得什么**　保留原始字节和引用，并在读取结果中提供音频帧映射和侧链路由。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

包读取结果，支持计算源帧和检查检测器路由。

~~~typescript
OpenedOstfp
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `inspectFitAudioRegionFrame(regionId: string, sourceTick: number, maxChecks: number): OstfpFitAudioRegionFrame` | 读取 fit 区段指定源节拍处的精确素材位置及音高策略。 读取已绑定 fit 区段在范围内源节拍处的精确素材帧。 |
| `inspectPlanSourceTicks(planId: string, outputFrames: readonly number[], sampleRateHz: number, maxChecks: number): readonly OstfpPlanSourceTick[]` | 将有限 Plan 的输出帧映射到对应 Visit 和原始源节拍。 将有序有限 Plan 开始后的输出帧映射到精确的原始源节拍。 |
| `inspectFitAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly OstfpFitAudioRegionFrame["sourceFrame"][]` | 同时指定整数或分数源节拍，按输入顺序获取 fit 区段的素材帧位置。 一次查找已绑定区段，按输入顺序映射整数或有理数源节拍。 |
| `inspectNativeAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly (OstfpPlanSourceTick["sourceTick"] \| null)[]` | 将 Source Tick 映射到原生音频裁剪区间，没有源帧的位置返回 null。 |
| `inspectNativeAudioRegionPlacement(regionId: string, maxChecks: number): OstfpNativeAudioRegionPlacement` | — |
| `inspectNativeAudioRegionPlacements(regionIds: readonly string[], maxChecks: number): readonly OstfpNativeAudioRegionPlacement[]` | — |
| `inspectProductionSidechain(connectionId: string): OstfpProductionSidechain` | — |
| `inspectProductionSidechains(deviceId: string): readonly OstfpProductionSidechain[]` | — |
| `inspectNativeSidechainBinding(connectionId: string, port: OstfpNativeSidechainPort): OstfpNativeSidechainBindingStatus` | — |

**使用的** [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [inspectOstfp](archive.md#inspectostfp) · [makeFullProjectInventory](exchange.md#makefullprojectinventory) · [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory)

[声明](../../../../../../sdk/typescript/src/package.ts#L429)

## openProject

[EN](../../../../en/sdk/reference/typescript/archive.md#openproject) · [JA](../../../../ja/sdk/reference/typescript/archive.md#openproject) · [ES](../../../../es/sdk/reference/typescript/archive.md#openproject)

**使用场景**　在编辑器中打开用户选择的 .ostf 或 .ostfp。

**可以获得什么**　从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

通过其比特和宣布版打开一个单独的分数或 OSTFP。

~~~typescript
openProject(source: Uint8Array, limits: OstfpLimits): Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**调用方式** `await openProject(source, limits)`

**返回值** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3174) · [操作约定](../../API_REFERENCE.md#edition-companion-resources) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpAudioCropCheck

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiocropcheck)

**使用场景**　检查已采纳 take 的裁切、增益和淡入淡出是否偏移。

**可以获得什么**　借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpAudioCropCheck
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `groupId: string` | — |
| `compId: string` | — |
| `outputRegionId: string` | — |
| `candidateRegionId: string \| null` | — |
| `status: "exact" \| "differs" \| "unresolved"` | — |
| `gainStatus: "exact" \| "differs" \| "unresolved"` | — |
| `fadeStatus: "exact" \| "differs" \| "unrepresentable" \| "unresolved"` | — |
| `idealFrameRange: Readonly<{ start: Readonly<{ numerator: string; denominator: string }>; end: Readonly<{ numerator: string; denominator: string }>; }> \| null` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L239)

## OstfpAudioSelectionDiagnostic

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic)

**使用场景**　检查已采纳 take 的裁切、增益和淡入淡出是否偏移。

**可以获得什么**　借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpAudioSelectionDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: "missing-region" \| "conflicting-region" \| "invalid-take-group-channel" \| "missing-active-comp" \| "managed-region-automation" \| "duplicate-visit-override" \| "unresolved-finite-visit" \| "invalid-visit-source" \| "visit-override-outside-group" \| "unresolved-visit-comp" \| AudioTransitionCode \| AudioMemberCode \| AudioCropDiagnosticCode \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `subjectId: string` | — |
| `cropCheck?: OstfpAudioCropCheck` | — |

**使用的** [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) · [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups)

[声明](../../../../../../sdk/typescript/src/package.ts#L158)

## OstfpAudioVisitInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection)

**使用场景**　在反复或跳转时确定实际播放哪条 take 的哪一段。

**可以获得什么**　将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpAudioVisitInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `cropChecks: readonly OstfpAudioCropCheck[]` | — |
| `groups: readonly { readonly groupId: string; readonly compId: string \| null; readonly source: "saved" \| "visit" }[]` | — |
| `segments: readonly OstfpAudioVisitSegment[]` | — |
| `slices: readonly OstfpAudioVisitSlice[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L253)

## OstfpAudioVisitSegment

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment)

**使用场景**　在反复或跳转时确定实际播放哪条 take 的哪一段。

**可以获得什么**　将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpAudioVisitSegment
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `sourceStartTick: number` | — |
| `sourceEndTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `entry: "visit-entry" \| "continuous" \| "hard-cut"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L205)

## OstfpAudioVisitSlice

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitslice)

**使用场景**　在反复或跳转时确定实际播放哪条 take 的哪一段。

**可以获得什么**　将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpAudioVisitSlice
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `regionId: string` | — |
| `assetId: string` | — |
| `segmentIndex: number` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `regionStartOffsetTicks: number` | — |
| `regionEndOffsetTicks: number` | — |
| `regionDurationTicks: number` | — |
| `phase: Readonly< OstfpNativePhase \| { mode: "fit"; denominator: string; startNumerator: string; endNumerator: string } >` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L222)

## OstfpAutomationValue

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpautomationvalue)

**使用场景**　显示播放光标位置应使用的参数值。

**可以获得什么**　将控制轨、控制目标、值的来源及求值结果对应起来。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpAutomationValue
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `laneId: string` | — |
| `targetKind: string` | — |
| `targetId: string` | — |
| `parameter: string` | — |
| `source: "static" \| "point" \| "linear" \| "held" \| "unresolved-baseline" \| "outside-region"` | — |
| `value: number \| boolean \| null` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L274)

## OstfpFitAudioRegionFrame

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe)

**使用场景**　将 fit 区段的播放位置映射到波形游标。

**可以获得什么**　以分数读取精确素材帧位置，同时查看保存的音高策略。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

已绑定 fit 音频区段在已保存源节拍处的精确素材帧。

~~~typescript
OstfpFitAudioRegionFrame
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sourceTick: number` | — |
| `sourceFrame: Readonly<{ numerator: string; denominator: string }>` | — |
| `pitchPolicy: "followRate" \| "preserve"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L1545) · [操作约定](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFixedVisitEvents

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpfixedvisitevents)

**使用场景**　调度跨越有限 Visit 边界的 MIDI 音符和事件。

**可以获得什么**　将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpFixedVisitEvents
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `midiEntryPrograms: readonly OstfpMidiEntryProgram[]` | — |
| `midiEntryState: readonly OstfpMidiEntryState[]` | — |
| `midiEntryOrder: readonly OstfpMidiEntryOrder[]` | — |
| `midiEntryWarnings: readonly OstfpMidiEntryWarning[]` | — |
| `gates: readonly { readonly trackId: string; readonly clipId: string; readonly noteId: string; readonly sourceAttackTick: number; readonly sourceReleaseTick: number; readonly onset: boolean; readonly cut: boolean; readonly conditional: boolean }[]` | — |
| `midiEvents: readonly { readonly trackId: string; readonly clipId: string; readonly eventId: string; readonly targetNoteId: string \| null; readonly status: "untargeted" \| "target-not-active" \| "conditional-target" \| "target-active" }[]` | — |
| `unsupportedTrackIds: readonly string[]` | — |
| `clipChoiceDependencyDiagnostics: readonly CoreTakeGroupDiagnostic[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L371)

## OstfpInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpinspection)

**使用场景**　查看项目内的乐谱和资源。

**可以获得什么**　按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `inspectPreparedSessionRoute(): Readonly<{ planId: string; visitId: string; anchorIndex: number; route: ReturnType<typeof inspectBoundScorePerformancePlanRoute> }> \| null` | 查看已准备的会议保存的开始条件和游戏路径。 |
| `inspectPerformancePlanRoute(planId: string): ReturnType<typeof inspectBoundScorePerformancePlanRoute>` | 遵循有限的播放计划,看看得分的哪个区域将以哪个顺序播放。 |
| `inspectProductionDeviceChain(channelId: string): readonly OstfpProductionDeviceSlot[]` | 接收频道的设备插槽和存储状态的配置顺序。 |
| `inspectAudioVisitOverrideDiagnostics(maxChecks: number, includeSavedSelection?: boolean): readonly OstfpAudioSelectionDiagnostic[]` | Visit 与对象一起显示由另一个 take 指定产生的音频选择问题。 |
| `inspectVisitPlayback(planId: string, visitId: string, visitTick: number, maxChecks: number): OstfpVisitPlaybackInspection` | 在 Visit 中查看卡索尔位置的选择和生产状态。 |
| `inspectPlaybackAt(sourceTick: number): OstfpPlaybackAtInspection` | 在 score 上指定的tick 中查看播放所需的材料和准备状态。 |
| `inspectProductionAutomation(sourceTick: number): readonly OstfpAutomationValue[]` | 按 score 上指定的tick,评估存储的自动化列的值。 |
| `inspectLiveAudioComp(groupId: string, options?: OstfpLiveAudioOptions): OstfpLiveAudioInspection` | 在现场启动条件下查看所选的Comp,并保持保存的选项。 |
| `validateVisitAudioModel(planId: string, visitId: string, maxChecks: number, maxIntervals: number): { readonly checkedIntervals: number; readonly visitEndTick: number }` | 在 Visit 中检查音频模型,并获得确认区域数量和Visit的终端。 |
| `inspectAudioVisit(planId: string, visitId: string, maxChecks: number): OstfpAudioVisitInspection` | 在重复播放的Visit中,我们将检查哪个Comp的音频区域使用。 |
| `storedRenderers: OstfpStoredRenderersInspection \| null` | — |
| `playback: OstfpPlaybackInspection \| null` | — |
| `productionRouting: OstfpProductionRoutingInspection \| null` | — |
| `portableDeviceDependencies: readonly OstfpPortableDeviceInspection[]` | — |
| `scope: "manifest-member-bindings"` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection<Version>` | — |
| `history?: Awaited<ReturnType<typeof validateNativeOstfpHistory>>` | — |
| `scorePath: string` | — |
| `memberPaths: readonly string[]` | — |
| `opaqueDocumentPaths: readonly string[]` | — |
| `requiredOpaqueDocumentPaths: readonly string[]` | — |
| `dspGraphIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |
| `unboundResources: readonly UnboundOstfpResource[]` | — |
| `unresolvedExternalAssetIds: readonly string[]` | — |
| `resolveExternalAsset(assetId: string): ByteSequence` | 返回宿主提供的 Manifest 外部素材的已验证快照。 |
| `readMember(path: string): ByteSequence` | 将包中的文件列入指定的路径。 |
| `resolveResource(documentPath: string, resourceKind: string, resourceId: string): ByteSequence` | 使用文档参考的资产。 |

**使用的** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) · [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) · [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) · [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) · [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext)

[声明](../../../../../../sdk/typescript/src/package.ts#L394) · [操作约定](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpLimits

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfplimits) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfplimits) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfplimits)

**使用场景**　限制打开大型项目时的内存用量。

**可以获得什么**　由调用方指定归档大小、成员数和解压量等可接受上限。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpLimits
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `maxArchiveBytes: number` | — |
| `maxMembers: number` | — |
| `maxExpandedBytes: number` | — |

**使用的** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)

[声明](../../../../../../sdk/typescript/src/zip.ts#L18) · [操作约定](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpliveaudioinspection)

**使用场景**　演奏时按手动指定或激活顺序等条件选择 take。

**可以获得什么**　提供实时选择条件，查看生效的 comp、区域及回退选择的原因。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpLiveAudioInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `groupId: string` | — |
| `compId: string \| null` | — |
| `source: "saved" \| "manual" \| "cycle" \| "random" \| "weighted" \| "fallback"` | — |
| `fallbackReason: "unknown-manual-comp" \| "missing-launch-index" \| "missing-unit-draw" \| null` | — |
| `regionIds: readonly string[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L266)

## OstfpLiveAudioOptions

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpliveaudiooptions)

**使用场景**　演奏时按手动指定或激活顺序等条件选择 take。

**可以获得什么**　提供实时选择条件，查看生效的 comp、区域及回退选择的原因。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpLiveAudioOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `manualCompId?: string \| null` | — |
| `launchIndex?: number` | — |
| `unitDraw?: number` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L260)

## OstfpMidiEntryOrder

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientryorder)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpMidiEntryOrder
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: number \| null` | — |
| `order: number` | — |
| `value: number` | — |
| `orderStatus: "unique-key" \| "tied-key" \| "unresolved-route"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L346)

## OstfpMidiEntryProgram

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientryprogram)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpMidiEntryProgram
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bankMsb: number \| null` | — |
| `bankLsb: number \| null` | — |
| `status: "explicit" \| "missing-bank" \| "ambiguous-order"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L364)

## OstfpMidiEntryState

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientrystate)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpMidiEntryState
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `busId: string` | — |
| `channel: number` | — |
| `eventType: OstfpMidiEntryWarning["eventType"]` | — |
| `controller: number \| null` | — |
| `sourceEntryTick: number` | — |
| `value: number \| null` | — |
| `status: "explicit" \| "tied-key"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L354)

## OstfpMidiEntryWarning

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientrywarning)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpMidiEntryWarning
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `eventId: string` | — |
| `eventType: "controlChange" \| "programChange" \| "pitchBend"` | — |
| `channel: number \| null` | — |
| `sourceEventTick: number` | — |
| `sourceEntryTick: number` | — |
| `busId: string \| null` | — |
| `busStatus: "resolved" \| "undeclared" \| "missing" \| "ambiguous"` | — |
| `effectiveChannel: number \| null` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L333)

## OstfpNativeAudioRegionPlacement

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement)

**使用场景**　按原始素材和精确时间放置保存的区域。

**可以获得什么**　读取所引用的音频、裁剪范围、采样率以及精确的起止位置。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

已保存原生 Audio Region 的精确位置及绑定源的裁剪范围。

~~~typescript
OstfpNativeAudioRegionPlacement
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sampleRateHz: number` | — |
| `sourceStartFrame: number` | — |
| `sourceFrameCount: number` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L1556) · [操作约定](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativephase) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativephase) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativephase)

**使用场景**　从音频区域中段播放时，计算应从原素材何处读取。

**可以获得什么**　保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
type OstfpNativePhase = Readonly<{ mode: "native"; sourceStartFrame: number; sourceFrameCount: number; } & ( { status: "missing-sample-rate" | "invalid-tempo-map" | "missing-tempo" | "precision-limit" } | { status: "integrated"; start: { readonly numerator: string; readonly denominator: string }; end: { readonly numerator: string; readonly denominator: string }; exhaustion: "exhausted-at-entry" | "reaches-window-end" | "within-window" } )>
~~~

[声明](../../../../../../sdk/typescript/src/package.ts#L213)

## OstfpNativeRestoreRequest

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativerestorerequest)

**使用场景**　在另一宿主恢复插件保存状态前检查条件。

**可以获得什么**　检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpNativeRestoreRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `channelId: string` | — |
| `deviceId: string` | — |
| `expectedArchiveSha256: string` | — |
| `renderer: { readonly format: string; readonly pluginId: string; readonly version?: string; readonly namespace?: string; } \| null` | — |

**使用的** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore)

[声明](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L5)

## OstfpNativeSidechainBindingStatus

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus)

**使用场景**　检查已保存侧链是否匹配宿主观察到的端口。

**可以获得什么**　比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
type OstfpNativeSidechainBindingStatus = "device-mismatch" | "port-mismatch" | "width-mismatch" | "disabled" | "matched"
~~~

[声明](../../../../../../sdk/typescript/src/package.ts#L459)

## OstfpNativeSidechainPort

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativesidechainport)

**使用场景**　检查已保存侧链是否匹配宿主观察到的端口。

**可以获得什么**　比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

宿主适配器在已加载设备上观察到的侧链输入。

~~~typescript
OstfpNativeSidechainPort
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `deviceId: string` | — |
| `format: "clap" \| "vst3" \| "au"` | — |
| `pluginId: string` | — |
| `portId: string` | — |
| `channels: number` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L451) · [操作约定](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativestateinspection)

**使用场景**　找到恢复插件已保存状态所需的素材。

**可以获得什么**　核对设备与状态素材的对应和可用性，再交给合适的宿主。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpNativeStateInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `deviceId: string` | — |
| `assetId: string` | — |
| `requiredBySavedSelection: boolean` | — |
| `status: OstfpStoredAssetStatus \| "missing-plugin"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L180)

## OstfpPlanSourceTick

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplansourcetick)

**使用场景**　查找重复或跳转时输出帧在原曲中的位置。

**可以获得什么**　确定 Visit 和区段，并取得未取整的原始源节拍。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

有序有限 Plan 的输出帧对应的原始源节拍。

~~~typescript
OstfpPlanSourceTick
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `outputFrame: number` | — |
| `visitId: string` | — |
| `segmentIndex: number` | — |
| `sourceTick: Readonly<{ numerator: string; denominator: string }>` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L1537) · [操作约定](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackatinspection)

**使用场景**　显示指定 tick 的候选区域及静音状态。

**可以获得什么**　追踪该位置的选择和路由，判断区域或通道是否参与播放。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpPlaybackAtInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `sourceTick: number` | — |
| `regions: readonly OstfpPlaybackAtRegion[]` | — |
| `deviceStates: readonly { readonly deviceId: string; readonly enabled: boolean; readonly bypass: boolean }[]` | — |
| `portableDevices: readonly OstfpPortableDeviceInspection[]` | — |
| `nativeStateRequirements: readonly Pick<OstfpNativeStateInspection, "deviceId" \| "assetId" \| "status">[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L311)

## OstfpPlaybackAtRegion

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackatregion)

**使用场景**　显示指定 tick 的候选区域及静音状态。

**可以获得什么**　追踪该位置的选择和路由，判断区域或通道是否参与播放。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpPlaybackAtRegion
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `assetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `regionMuted: boolean` | — |
| `channelMuted: boolean \| null` | — |
| `status: OstfpPlaybackRegionInspection["status"]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L283)

## OstfpPlaybackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackinspection)

**使用场景**　列出歌曲各区域预定使用的音频素材。

**可以获得什么**　根据保存的素材选择及问题位置确定可播放区域。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpPlaybackInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `selectionDiagnostics: readonly OstfpAudioSelectionDiagnostic[]` | — |
| `regions: readonly OstfpPlaybackRegionInspection[]` | — |
| `selectionIssues: readonly string[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L172)

## OstfpPlaybackRegionInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection)

**使用场景**　列出歌曲各区域预定使用的音频素材。

**可以获得什么**　根据保存的素材选择及问题位置确定可播放区域。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpPlaybackRegionInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `sourceAssetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `status: "not-required" \| "selection-conflict" \| "invalid-channel" \| "undeclared" \| "wrong-kind" \| "source-frame-range" \| "bound" \| "unbound"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L150)

## OstfpPlaybackRouteAt

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackrouteat)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpPlaybackRouteAt
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `gate: "passes" \| "disabled" \| "muted" \| "unresolved"` | — |
| `tapPoint: "preFader" \| "postFader" \| null` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L293)

## OstfpPlaybackRoutingAt

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackroutingat)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpPlaybackRoutingAt
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `solo: OstfpSoloInspection \| null` | — |
| `edges: readonly OstfpPlaybackRouteAt[]` | — |
| `masterPathChannelIds: readonly string[] \| null` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L305)

## OstfpPortableDeviceInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection)

**使用场景**　检查以 Portable DSP 运行设备所需的图及连接。

**可以获得什么**　查看输出节点、资源引用及所需侧链，为运行作准备。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~typescript
OstfpPortableDeviceInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `routing: OstfpPortableRoutingInspection \| null` | — |
| `deviceId: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `graphId: string \| null` | — |
| `status: "disabled" \| "missing-graph" \| "role-mismatch" \| "missing-production-pin" \| "invalid-connections" \| "instantaneous-cycle" \| "mapped"` | — |
| `outputNodeIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L123)

## OstfpPortableRoutingInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpportableroutinginspection)

**使用场景**　检查以 Portable DSP 运行设备所需的图及连接。

**可以获得什么**　查看输出节点、资源引用及所需侧链，为运行作准备。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~typescript
OstfpPortableRoutingInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `channelId: string \| null` | — |
| `slotStatus: "missing-slot" \| "ambiguous-slot" \| "slot-width-mismatch" \| "mapped"` | — |
| `sidechains: readonly OstfpSidechainInspection[]` | — |
| `missingRequiredSidechainPortIds: readonly string[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L116)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpprefixinspection)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpPrefixInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `scope: "local-header-prefix"` | — |

**使用的** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[声明](../../../../../../sdk/typescript/src/ostfp.ts#L3)

## OstfpProductionDeviceSlot

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot)

**使用场景**　按保存的顺序和状态显示混音器效果链。

**可以获得什么**　查看设备启用、旁通状态及各槽位指定的插件和保存状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpProductionDeviceSlot
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `deviceId: string` | — |
| `role: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `onUnavailable: "reportAndPreserve" \| "preserveAndBypass" \| "preserveAndSilence" \| null` | — |
| `plugin: Readonly<RecordValue> \| null` | — |
| `state: OstfpNativeStateInspection \| null` | — |
| `stateBytes: ByteSequence \| null` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L479)

## OstfpProductionRoute

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionroute) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionroute) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionroute)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpProductionRoute
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: "output" \| "send" \| "sidechain"` | — |
| `sourceChannelId: string` | — |
| `targetChannelId: string` | — |
| `enabled: boolean` | — |
| `id?: string` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L134)

## OstfpProductionRoutingInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpProductionRoutingInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `edges: readonly OstfpProductionRoute[]` | — |
| `issues: readonly { readonly path: string; readonly code: string }[]` | — |
| `cycleStatus: "detected" \| "indeterminate" \| "not-detected"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L142)

## OstfpProductionSidechain

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionsidechain)

**使用场景**　读取已保存的侧链来源、增益和声像。

**可以获得什么**　通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

已解析的 Production 路由图中保存的连接、目标和源控制值。

~~~typescript
OstfpProductionSidechain
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `sourceChannels: 1 \| 2` | — |
| `sourceGainDb: number` | — |
| `sourcePan?: number` | Production 声道声明的源声像。 |
| `sourceMuted: boolean` | — |
| `targetChannelId: string` | — |
| `targetDeviceId: string` | — |
| `targetPortId: string` | — |
| `tapPoint: "preFader" \| "postFader"` | — |
| `followMute: boolean` | — |
| `gainDb: number` | — |
| `enabled: boolean` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L462) · [操作约定](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection)

**使用场景**　缺少插件时查找已保存的替代渲染。

**可以获得什么**　核对素材声明对应的设备或区域及可用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpRenderAlternativeInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `relationship?: "unassessed" \| "approximation"` | — |
| `basis?: "author-declaration" \| "authored-fixture"` | — |
| `deviceId: string` | — |
| `graphId: string` | — |
| `assetId: string` | — |
| `assetStatus: OstfpStoredAssetStatus` | — |
| `regionIds: readonly string[]` | — |
| `savedRegionIds: readonly string[]` | — |
| `issues: readonly string[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L187)

## OstfpResourceMetadataIssue

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue)

**使用场景**　查明图或附属文档引用的素材为何不可用。

**可以获得什么**　追查引用来源、目标资源、解析状态及元数据问题。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
type OstfpResourceMetadataIssue = | "coefficient-byte-length" | "sample-rate" | "audio-channels" | "source-frame-range" | "sample-loop-range"
~~~

[声明](../../../../../../sdk/typescript/src/package.ts#L90)

## OstfpResourceUseInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpresourceuseinspection)

**使用场景**　查明图或附属文档引用的素材为何不可用。

**可以获得什么**　追查引用来源、目标资源、解析状态及元数据问题。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpResourceUseInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `dspGraphId: string \| null` | — |
| `metadataIssues: readonly OstfpResourceMetadataIssue[]` | — |
| `documentPath: string` | — |
| `sourcePointer: string` | — |
| `targetDocumentPath: string \| null` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |
| `status: "bound" \| "unbound" \| "undeclared" \| "wrong-kind" \| "missing-production" \| "missing-production-pin"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L97)

## OstfpScoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测一个 Score 子标题的替代。

~~~typescript
OstfpScoreSubtitleEditPreview
~~~

**使用的** [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)

[声明](../../../../../../sdk/typescript/src/package.ts#L4965)

## OstfpScoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预览添加或删除 Score 子标题。

~~~typescript
OstfpScoreSubtitlePresenceEditPreview
~~~

**使用的** [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) · [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)

[声明](../../../../../../sdk/typescript/src/package.ts#L4967)

## OstfpScoreTitleEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测一个分数标题的替代。

~~~typescript
OstfpScoreTitleEditPreview
~~~

**使用的** [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)

[声明](../../../../../../sdk/typescript/src/package.ts#L4964)

## OstfpScoreTitleImpact

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoretitleimpact)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpScoreTitleImpact
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |
| `targetPath: string` | — |
| `kind: "score-digest" \| "companion-digest" \| "production-digest"` | — |
| `currentSha256: string` | — |
| `resultingSha256?: string` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L4945)

## OstfpSidechainInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpsidechaininspection)

**使用场景**　检查独奏或侧链下仍然生效的信号路径。

**可以获得什么**　查看选中的音源通道、侧链连接及启用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpSidechainInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `targetPortId: string` | — |
| `enabled: boolean` | — |
| `status: "unknown-port" \| "duplicate-target" \| "invalid-target" \| "missing-source" \| "invalid-source" \| "width-mismatch" \| "disabled" \| "mapped"` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L108)

## OstfpSoloInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpsoloinspection)

**使用场景**　检查独奏或侧链下仍然生效的信号路径。

**可以获得什么**　查看选中的音源通道、侧链连接及启用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpSoloInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `active: boolean` | — |
| `selectedSourceChannelIds: readonly string[]` | — |
| `sourceChannelIdsWithMasterPath: readonly string[]` | — |
| `eligibleSidechainIds: readonly string[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L298)

## OstfpStoredRenderersInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection)

**使用场景**　缺少插件时查找已保存的替代渲染。

**可以获得什么**　核对素材声明对应的设备或区域及可用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
OstfpStoredRenderersInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `nativeStates: readonly OstfpNativeStateInspection[]` | — |
| `alternatives: readonly OstfpRenderAlternativeInspection[]` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L200)

## OstfpVelocityEditReview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvelocityeditreview)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
OstfpVelocityEditReview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `documentPath: string` | — |
| `role: string` | — |
| `reasons: readonly string[]` | — |

**使用的** [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) · [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)

[声明](../../../../../../sdk/typescript/src/package.ts#L6295)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
OstfpVelocityEditReviewError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(readonly reviews: readonly OstfpVelocityEditReview[]): OstfpVelocityEditReviewError` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L6301) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVisitPlaybackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection)

**使用场景**　判断同一小节重奏时各轨道是否发声。

**可以获得什么**　结合同次 Visit 的实现方式、独奏状态和主输出路由判断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpVisitPlaybackInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `fixedEvents: OstfpFixedVisitEvents` | — |
| `scoreTracks: readonly OstfpVisitScoreTrackInspection[]` | — |
| `visitTick: number` | — |
| `segmentIndex: number` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L385)

## OstfpVisitScoreTrackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection)

**使用场景**　判断同一小节重奏时各轨道是否发声。

**可以获得什么**　结合同次 Visit 的实现方式、独奏状态和主输出路由判断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
OstfpVisitScoreTrackInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `trackId: string` | — |
| `channelId: string \| null` | — |
| `enabled: boolean` | — |
| `realization: "fixed" \| "open" \| "silent" \| "unspecified"` | — |
| `realizationSource: "part" \| "plan-default"` | — |
| `playingRole: string \| null` | — |
| `playingRoleSource: "visit-part" \| "direction" \| "track" \| null` | — |
| `status: "track-disabled" \| "fixed-input" \| "requires-realization" \| "silent" \| "unspecified"` | — |
| `soloSelected: boolean \| null` | — |
| `masterPath: boolean \| null` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L320)

## packageScore

[EN](../../../../en/sdk/reference/typescript/archive.md#packagescore) · [JA](../../../../ja/sdk/reference/typescript/archive.md#packagescore) · [ES](../../../../es/sdk/reference/typescript/archive.md#packagescore)

**使用场景**　把手头的独立乐谱以项目形式交付。

**可以获得什么**　得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

创建一个三位一体的 OSTFP 从一个单独的分数,保留其原始字节。

~~~typescript
packageScore(source: Uint8Array, limits: OstfpLimits, projectId: string, title: string): Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**调用方式** `await packageScore(source, limits, projectId, title)`

**返回值** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3153) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#preflighteditionostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#preflighteditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#preflighteditionostfp)

**使用场景**　打开 OSTFP 前查看可用操作和额外检查。

**可以获得什么**　可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查能否打开文件和逐字节保留原始数据。可以选择获取单独验证的乐谱概览。

~~~typescript
preflightEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>, options: Readonly<{ includeScoreOverview?: boolean; expectedArchiveSha256?: string }> = {}): Promise<EditionOstfpPreflight>
~~~

**调用方式** `await preflightEditionOstfp(source, limits, externalAssets, options)`

**返回值** `Promise<EditionOstfpPreflight>`

[声明](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition)

**使用场景**　向歌曲添加首个副标题前预览修改。

**可以获得什么**　取得新增副标题的预览，并与原件标识比对。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测输入失踪的分数子标题的包效应。

~~~typescript
previewOstfpScoreSubtitleAddition(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**调用方式** `await previewOstfpScoreSubtitleAddition(source, subtitle, limits)`

**返回值** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5966) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

Inventory 消化受现有 Score 子标题的替代影响的链接。

~~~typescript
previewOstfpScoreSubtitleEdit(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitleEditPreview>>
~~~

**调用方式** `await previewOstfpScoreSubtitleEdit(source, subtitle, limits)`

**返回值** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5957) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测删除现有 Score 子标题的包效应。

~~~typescript
previewOstfpScoreSubtitleRemoval(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**调用方式** `await previewOstfpScoreSubtitleRemoval(source, limits)`

**返回值** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5975) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoretitleedit)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

存储由一个评分标题编辑影响的验证的本地消化结合。

~~~typescript
previewOstfpScoreTitleEdit(source: Uint8Array, title: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreTitleEditPreview>>
~~~

**调用方式** `await previewOstfpScoreTitleEdit(source, title, limits)`

**返回值** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L5948) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## ProductionWaveEvidenceReview

[EN](../../../../en/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [ES](../../../../es/sdk/reference/typescript/archive.md#productionwaveevidencereview)

**使用场景**　在绑定 WAV 前将已审查项目保存在历史中。

**可以获得什么**　指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~typescript
ProductionWaveEvidenceReview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `historyId: string` | — |
| `historyPath: string` | — |
| `newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>` | — |
| `maxDocumentBytes: number` | — |

**使用的** [bindOstfpProductionWave](archive.md#bindostfpproductionwave) · [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) · [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) · [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) · [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove)

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L11) · [操作约定](../../API_REFERENCE.md#bind-the-original-production-wav)

## readCoreSourceFramePositions

[EN](../../../../en/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [ES](../../../../es/sdk/reference/typescript/archive.md#readcoresourceframepositions)

**使用场景**　把含速度变化的乐曲事件换算成音频采样位置。

**可以获得什么**　按原始 BPM 积分，返回精确帧分数及舍入后的位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按指定采样率将有序 Source Tick 换算为精确帧和最近采样索引，半帧时取偶数。

~~~typescript
readCoreSourceFramePositions(source: Uint8Array, sourceTicks: readonly number[], sampleRateHz: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceFramePosition[]
~~~

**调用方式** `readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)`

**返回值** `readonly CoreSourceFramePosition[]`

[声明](../../../../../../sdk/typescript/src/package.ts#L1569) · [操作约定](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[EN](../../../../en/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [ES](../../../../es/sdk/reference/typescript/archive.md#readcoresourcetickpositions)

**使用场景**　从 WAV 起点将音符候选放到乐曲时间线上。

**可以获得什么**　沿速度变化将音频帧位置转换为约分后的源 Tick。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

依据记录的速度图，将从明确源 Tick 开始的非递减音频帧偏移转换为源 Tick。

~~~typescript
readCoreSourceTickPositions(source: Uint8Array, audioFrames: readonly number[], sampleRateHz: number, originSourceTick: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceTickPosition[]
~~~

**调用方式** `readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)`

**返回值** `readonly CoreSourceTickPosition[]`

[声明](../../../../../../sdk/typescript/src/package.ts#L1602) · [调用示例](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[EN](../../../../en/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [JA](../../../../ja/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [ES](../../../../es/sdk/reference/typescript/archive.md#readostfpdocumentbytes)

**使用场景**　从包中按原样提取指定乐谱或附属文档。

**可以获得什么**　核对声明路径与摘要后得到目标文档的字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

阅读一个独特地宣布的分数或伴侣,其准确的存储路径和消化。

~~~typescript
readOstfpDocumentBytes(source: Uint8Array, limits: OstfpLimits, path: string): Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>
~~~

**调用方式** `await readOstfpDocumentBytes(source, limits, path)`

**返回值** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4847) · [操作约定](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#removecandidateproductionhostextension)

**使用场景**　仅移除项目中指定的宿主扩展。

**可以获得什么**　取得已移除唯一指定扩展的包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

从候选人生产中删除一个独特地识别的主机扩展。

~~~typescript
removeCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string): Promise<ByteSequence>
~~~

**调用方式** `await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6880) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint)

**使用场景**　从设备的阶跃自动化中删除一个点。

**可以获得什么**　核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备从至少有两个点的已保存设备阶跃自动化轨道中删除一个点。

~~~typescript
removeOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number): Promise<ByteSequence>
~~~

**调用方式** `await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6752) · [操作约定](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#removeostfpscoresubtitle)

**使用场景**　删除已保存的副标题。

**可以获得什么**　得到已移除副标题字段的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

删除现有 Score 子标题,并将支持的 OSTFP 伴侣重新联系起来。

~~~typescript
removeOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits): Promise<ByteSequence>
~~~

**调用方式** `await removeOstfpScoreSubtitle(source, expected, limits)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6062) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence)

**使用场景**　更改项目名后，使证据仍关联到更新的 Manifest。

**可以获得什么**　得到更新了包标题及受影响证据绑定的输出。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑候选人宣言标题,并明确重复其内置的证据。

~~~typescript
replaceCandidatePackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**调用方式** `await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3555) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension)

**使用场景**　将已复核的宿主扩展设置应用到项目。

**可以获得什么**　取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在候选人 OSTFP 中取代一个现有模糊的付费负担,而无需重新绑定得分。

~~~typescript
replaceCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**调用方式** `await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6842) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidatescoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

编辑一个候选人 OSTFP 中的分数标题,并在分散的 metadata rewrite 合同中编辑。

~~~typescript
replaceCandidateScoreTitle(source: Uint8Array, limits: OstfpLimits, title: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**调用方式** `await replaceCandidateScoreTitle(source, limits, title)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3574) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence)

**使用场景**　更改项目名后，使证据仍关联到更新的 Manifest。

**可以获得什么**　得到更新了包标题及受影响证据绑定的输出。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑《宣言》标题,并明确重申所有包含的证据。

~~~typescript
replaceDraftPackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**调用方式** `await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3539) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence)

**使用场景**　修改草案项目乐谱的标题或副标题，并保持依赖文档一致。

**可以获得什么**　执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑得分标题,拒绝允许的同伴,并重新提交证据。

~~~typescript
replaceDraftScoreTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**调用方式** `await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3546) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

生产一个新的最低 OSTFP 与更改的分数标题和匹配的 Manifest 消化。

~~~typescript
replaceMinimalOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**调用方式** `await replaceMinimalOstfpScoreTitle(source, expected, title, limits)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6034) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint)

**使用场景**　编辑设备已保存的一个阶跃自动化点。

**可以获得什么**　核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备修改已保存的设备阶跃自动化轨道上某个现有 Source Tick 的归一化值。

~~~typescript
replaceOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**调用方式** `await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6736) · [操作约定](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfppluginstate)

**使用场景**　将编辑后的状态保存到现有插件插槽。

**可以获得什么**　核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备替换 OSTFP 2.0 中专门绑定到一个插槽的原生插件状态。

~~~typescript
replaceOstfpPluginState(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, channelId: string, deviceId: string, pluginFormat: "vst3" | "clap" | "au", pluginId: string, state: Uint8Array): Promise<ByteSequence>
~~~

**调用方式** `await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6606) · [操作约定](../../API_REFERENCE.md#replace-saved-plug-in-state) · [调用示例](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle)

**使用场景**　修正已有副标题的文字。

**可以获得什么**　得到已替换目标副标题的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

取代现有 Score 子标题,并重新连接支持的 OSTFP 合作伙伴。

~~~typescript
replaceOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**调用方式** `await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6048) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpscoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

在 OSTFP 中取代一个分数标题,同时保留所有声明的本地资产和债券。

~~~typescript
replaceOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**调用方式** `await replaceOstfpScoreTitle(source, expected, title, limits)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6041) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpsidechaingain)

**使用场景**　保存发送到压缩器等处理器检测输入的静态增益。

**可以获得什么**　核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

暂存对 Production 中一条已保存的侧链连接的静态增益修改。

~~~typescript
replaceOstfpSidechainGain(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, connectionId: string, targetDeviceId: string, gainDb: number): Promise<ByteSequence>
~~~

**调用方式** `await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6679) · [操作约定](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [调用示例](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#setcandidatescoresubtitle)

**使用场景**　为独立 6.0 乐谱或受支持的项目包设置副标题。

**可以获得什么**　取得单独的编辑输出，保留原始输入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置一个候选人分数子标题,或者通过提供零来删除它。

~~~typescript
setCandidateScoreSubtitle(source: Uint8Array, limits: OstfpLimits, subtitle: string | null): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**调用方式** `await setCandidateScoreSubtitle(source, limits, subtitle)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3580) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence)

**使用场景**　修改草案项目乐谱的标题或副标题，并保持依赖文档一致。

**可以获得什么**　执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

设置一个草案 Score 子标题,或者通过提供 null 来删除它。

~~~typescript
setDraftScoreSubtitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, subtitle: string | null, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**调用方式** `await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3586) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackfreeze)

**使用场景**　将已验证的渲染保存为冻结音频。

**可以获得什么**　保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

将外部渲染的 PCM WAVE 暂存为显式冻结草案。宿主负责条件式保存。

~~~typescript
stageDraftTrackFreeze(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**调用方式** `await stageDraftTrackFreeze(source, limits, request, render, externalAssets)`

**返回值** `Promise<DraftTrackFreezeStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [操作约定](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackrerender)

**使用场景**　将冻结轨道切换到新渲染。

**可以获得什么**　获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

用宿主的新渲染替换一个已保存的冻结，并保留原 WAVE 供现有引用使用。

~~~typescript
stageDraftTrackRerender(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**调用方式** `await stageDraftTrackRerender(source, limits, request, render, externalAssets)`

**返回值** `Promise<DraftTrackFreezeStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [操作约定](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [调用示例](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze)

**使用场景**　解冻轨道并保留当前混音设置。

**可以获得什么**　获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备移除一条冻结记录，同时保留渲染和现有的全部混音设置。

~~~typescript
stageDraftTrackUnfreeze(source: Uint8Array, limits: OstfpLimits, channelId: string, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeStaging>
~~~

**调用方式** `await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)`

**返回值** `Promise<DraftTrackUnfreezeStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [操作约定](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [调用示例](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall)

**使用场景**　一次解冻项目中的所有轨道。

**可以获得什么**　检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

验证已保存的全部冻结轨道，在一个候选中清除记录并保留全部渲染素材。

~~~typescript
stageDraftTrackUnfreezeAll(source: Uint8Array, limits: OstfpLimits, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeAllStaging>
~~~

**调用方式** `await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)`

**返回值** `Promise<DraftTrackUnfreezeAllStaging>`

[声明](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [操作约定](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [调用示例](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection)

**使用场景**　让某一遍重复区间使用其他录音或静音。

**可以获得什么**　生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

为带有受支持的 Production 路由和附属文档的 OSTFP 生成有限 Visit 的选择候选。

~~~typescript
stageOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, compId: string | null, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**调用方式** `await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [操作约定](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop)

**使用场景**　修改已绑定 WAV 的起始帧与播放帧数。

**可以获得什么**　核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在已审核的 OSTFP 中准备已绑定原生音频区段的源帧裁剪。

~~~typescript
stageOstfpNativeAudioRegionCrop(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, sourceStartFrame: number, sourceFrameCount: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**调用方式** `await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [操作约定](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove)

**使用场景**　将已绑定的音频区段移到歌曲中的另一位置。

**可以获得什么**　准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在已审核的 OSTFP 中准备已绑定原生音频区段的时间线移动。

~~~typescript
stageOstfpNativeAudioRegionMove(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, startTick: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**调用方式** `await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [操作约定](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension)

**使用场景**　将已复核的宿主扩展设置应用到项目。

**可以获得什么**　取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

从固定 OSTFP 1.4 来源向候选人申请主机审查的付款负担。

~~~typescript
transferReviewedProductionHostExtension(source: Uint8Array, expectedSource: Readonly<ArtifactIdentity>, target: Uint8Array, expectedTarget: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, reviewedPayload: Uint8Array): Promise<ByteSequence>
~~~

**调用方式** `await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6858) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## UnboundOstfpResource

[EN](../../../../en/sdk/reference/typescript/archive.md#unboundostfpresource) · [JA](../../../../ja/sdk/reference/typescript/archive.md#unboundostfpresource) · [ES](../../../../es/sdk/reference/typescript/archive.md#unboundostfpresource)

**使用场景**　根据文档资源 ID 找到包内素材。

**可以获得什么**　按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
UnboundOstfpResource
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `documentPath: string` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |

[声明](../../../../../../sdk/typescript/src/package.ts#L84)

## validateCandidateAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatecandidateaudiomodel)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在候选人 OSTFP 包中报告音频模型的发现。

~~~typescript
validateCandidateAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**调用方式** `await validateCandidateAudioModel(source, limits)`

**返回值** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3490) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[EN](../../../../en/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups)

**使用场景**　播放前发现 take 组或 comp 的引用错误。

**可以获得什么**　可在受支持的 Production 文档中定位归属与选择问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

报告保存了生产音频采集集团对候选人OSTFP包的选择诊断。

~~~typescript
validateCandidateAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**调用方式** `await validateCandidateAudioTakeGroups(source, limits, maxChecks)`

**返回值** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4931) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatedraftaudiomodel)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

报告来自本地包阅读器的音频模型发现。

~~~typescript
validateDraftAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**调用方式** `await validateDraftAudioModel(source, limits)`

**返回值** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3485) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#validateeditionostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateeditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateeditionostfp)

**使用场景**　打开 6.0 项目并查找选段或附属文档的问题。

**可以获得什么**　通过报告定位包内成员及 JSON Pointer。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查 6.0 OSTFP 的绑定成员、Take Group、Generation Context 和 Reproducibility 引用图。

~~~typescript
validateEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<EditionOstfpValidationReport>
~~~

**调用方式** `await validateEditionOstfp(source, limits, externalAssets)`

**返回值** `Promise<EditionOstfpValidationReport>`

[声明](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfp)

**使用场景**　向用户说明打开项目失败在哪一步。

**可以获得什么**　结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

运行有限的基线包检查,在一个阶段失败时保留捕获的比特。

~~~typescript
validateOstfp(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>
~~~

**调用方式** `await validateOstfp(source, limits)`

**返回值** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3292) · [操作约定](../../API_REFERENCE.md#ostfpの段階別validator) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpaudiomodel)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

检查一个基线 OSTFP 项目的支持的音频模型语法。

~~~typescript
validateOstfpAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**调用方式** `await validateOstfpAudioModel(source, limits)`

**返回值** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3495) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups)

**使用场景**　播放前发现 take 组或 comp 的引用错误。

**可以获得什么**　可在受支持的 Production 文档中定位归属与选择问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

该报告保存了生产音频采集集团对OSTFP包的选择诊断。

~~~typescript
validateOstfpAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**调用方式** `await validateOstfpAudioTakeGroups(source, limits, maxChecks)`

**返回值** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L4926) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure)

**使用场景**　查找内嵌乐谱中的无效资源声明。

**可以获得什么**　通过目标成员和诊断位置找到需修正的声明。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

报告资源结构的发现,在实际的Manifest Score成员路径。

~~~typescript
validateOstfpCoreResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**调用方式** `await validateOstfpCoreResourceStructure(source, limits)`

**返回值** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3257) · [操作约定](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure)

**使用场景**　读取素材清单与资源绑定前发现写错的条目。

**可以获得什么**　对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告显示资产和强制结构,而不解决声明。

~~~typescript
validateOstfpManifestAssetStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**调用方式** `await validateOstfpManifestAssetStructure(source, limits)`

**返回值** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3227) · [操作约定](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpmanifeststructure)

**使用场景**　单独检查 Manifest 文档。

**可以获得什么**　可区分 Manifest 的结构问题与项目包整体的验证结果。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告限制了Manifest 1.4.0结构,在会员或资源解决之前。

~~~typescript
validateOstfpManifestStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**调用方式** `await validateOstfpManifestStructure(source, limits)`

**返回值** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3234) · [操作约定](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpresourcestructure)

**使用场景**　集中检查乐谱和 DSP 文档的资源条目。

**可以获得什么**　按受支持文档分别取得资源结构的问题位置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告基线分数和支持的伴侣资源结构发现。

~~~typescript
validateOstfpResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**调用方式** `await validateOstfpResourceStructure(source, limits)`

**返回值** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/package.ts#L3265) · [操作约定](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#writecandidateaudiocompselection)

**使用场景**　切换下次打开项目时选中的音频 comp。

**可以获得什么**　得到已更新选中项的项目包，切换后的音频合成由播放端处理。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在 OSTFP 候选人中更改已保存的 Audio Comps 选项。

~~~typescript
writeCandidateAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null, retirement?: { readonly renderIds: readonly string[]; readonly historyId: string }): Promise<ByteSequence>
~~~

**调用方式** `await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6384) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpaudiocompselection)

**使用场景**　切换下次打开项目时选中的音频 comp。

**可以获得什么**　得到已更新选中项的项目包，切换后的音频合成由播放端处理。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

更改保存的选项,同时保持 OSTFP 1.4.0 和 Core 5.4.0。

~~~typescript
writeOstfpAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null): Promise<ByteSequence>
~~~

**调用方式** `await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6395) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities)

**使用场景**　修改已采纳 comp 输出音符的力度。

**可以获得什么**　取得已更新相应输出音符力度的乐谱或项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

准备一个 OSTFP 速度编辑限制到所谓的 Comp 的输出笔记。

~~~typescript
writeOstfpCompOutputVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**调用方式** `await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6128) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpnotesplits)

**使用场景**　分割并保存含素材的 OSTFP 项目内的音符。

**可以获得什么**　先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

![将Pitch 60的持久声音分为相同高度的2个声音。](../../../../../images/api/zh/note-split.svg)

在此独立 Core 示例中，原本在 800～1040 tick 持续发声的音符拆为两个同音高音符，分别占 800～900 和 920～1040 tick。中间的 20 tick 为休止。

准备一个笔记分成一个 OSTFP 1.4 包与可选路由 - 仅生产。

~~~typescript
writeOstfpNoteSplits(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**调用方式** `await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6200) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpnotevelocities)

**使用场景**　调整并保存 OSTFP 项目中的音符力度。

**可以获得什么**　在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

![3 音速的比较。只有兩個選擇的聲音會改變。](../../../../../images/api/zh/velocity.svg)

在这个独立 Core 编辑示例中，第一个音符的力度从 60 改为 70。第二个原本未设置力度，现设为 50。选区外音符的力度保持为 55。

直接写下 Score Note 速度的变化与可选路由 - 仅生产。

~~~typescript
writeOstfpNoteVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; readonly reviewedScore?: Readonly<ArtifactIdentity>; } = {}): Promise<ByteSequence>
~~~

**调用方式** `await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6076) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpscaleadditions)

**使用场景**　把已协商的音阶写入歌曲，使其他应用能直接读取。

**可以获得什么**　得到已在选中区间添加音阶的乐谱或受支持的项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

将尺寸添加到 OSTFP 1.4 得分,可选路由 - 仅生产。

~~~typescript
writeOstfpScaleAdditions(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, startTick: number, endTick: number, proposal: Uint8Array, options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**调用方式** `await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6146) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpvelocitybatch)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

准备一个基线或候选 OSTFP 输出,以便多次直接剪辑编辑。

~~~typescript
writeOstfpVelocityBatch(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, edits: readonly DraftClipVelocityEdit[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**调用方式** `await writeOstfpVelocityBatch(source, expected, limits, edits, options)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/package.ts#L6113) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
