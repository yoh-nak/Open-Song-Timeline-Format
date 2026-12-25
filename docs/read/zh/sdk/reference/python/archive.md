<a id="python--open-packages-and-resolve-resources"></a>
# Python · 打开工程并解析资源

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](archive.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/archive.md)



打开工程并解析资源

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [add_candidate_production_host_extension](#add_candidate_production_host_extension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [add_ostfp_score_subtitle](#add_ostfp_score_subtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [append_candidate_history_snapshot_and_reissue_evidence](#append_candidate_history_snapshot_and_reissue_evidence) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [assess_ostfp_native_restore](#assess_ostfp_native_restore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [attach_draft_package_evidence](#attach_draft_package_evidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [bind_ostfp_production_wave](#bind_ostfp_production_wave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [CandidateAudioCompRenderReference](#candidateaudiocomprenderreference) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [CandidateAudioCompSelectionInspection](#candidateaudiocompselectioninspection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [clear_ostfp_audio_visit_comp_selection](#clear_ostfp_audio_visit_comp_selection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [CoreSourceFramePosition](#coresourceframeposition) | 查看接近半帧的音频事件最终放在哪一帧 | 保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。 |
| [CoreSourceTickPosition](#coresourcetickposition) | 找出音频事件对应的精确 Tick | 返回音频帧，并以分子和分母字符串表示精确源 Tick。 |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioModelValidation](#draftaudiomodelvalidation) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [extract_ostfp_interchange_original](#extract_ostfp_interchange_original) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [insert_ostfp_device_automation_point](#insert_ostfp_device_automation_point) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspect_candidate_audio_comp_selection](#inspect_candidate_audio_comp_selection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspect_draft_ostfp_track_freezes](#inspect_draft_ostfp_track_freezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspect_draft_track_freezes](#inspect_draft_track_freezes) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [inspect_edition_ostfp](#inspect_edition_ostfp) | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 |
| [inspect_native_ostfp_candidate](#inspect_native_ostfp_candidate) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspect_native_ostfp_draft](#inspect_native_ostfp_draft) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspect_ostfp](#inspect_ostfp) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [inspect_ostfp_audio_comp_selection](#inspect_ostfp_audio_comp_selection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspect_ostfp_host_inventory](#inspect_ostfp_host_inventory) | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 |
| [inspect_ostfp_migration_source](#inspect_ostfp_migration_source) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspect_ostfp_production_host_extension](#inspect_ostfp_production_host_extension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [inspect_ostfp_tools_edit_scope](#inspect_ostfp_tools_edit_scope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspect_ostfp_velocity_edit_scope](#inspect_ostfp_velocity_edit_scope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspect_supplied_ostfp_external_asset](#inspect_supplied_ostfp_external_asset) | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 |
| [materialize_ostfp_harmony_candidate](#materialize_ostfp_harmony_candidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materialize_ostfp_melody_candidate](#materialize_ostfp_melody_candidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materialize_ostfp_phrase_candidate](#materialize_ostfp_phrase_candidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [open_project](#open_project) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioTakeGroupValidation](#ostfpaudiotakegroupvalidation) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [OstfpAudioVisitGroup](#ostfpaudiovisitgroup) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAutomationValue](#ostfpautomationvalue) | 显示播放光标位置应使用的参数值。 | 将控制轨、控制目标、值的来源及求值结果对应起来。 |
| [OstfpCoreResourceStructureDiagnostic](#ostfpcoreresourcestructurediagnostic) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpCoreResourceStructureInspection](#ostfpcoreresourcestructureinspection) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpDocumentBytes](#ostfpdocumentbytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | 将 fit 区段的播放位置映射到波形游标 | 以分数读取精确素材帧位置，同时查看保存的音高策略。 |
| [OstfpFitPhase](#ostfpfitphase) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitGate](#ostfpfixedvisitgate) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitMidiEvent](#ostfpfixedvisitmidievent) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFrameFraction](#ostfpframefraction) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpInspection](#ostfpinspection) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [OstfpInterchangeOriginal](#ostfpinterchangeoriginal) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [OstfpLimits](#ostfplimits) | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 |
| [OstfpManifestAssetStructureInspection](#ostfpmanifestassetstructureinspection) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [OstfpManifestStructureInspection](#ostfpmanifeststructureinspection) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryState](#ostfpmidientrystate) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMigrationSource](#ostfpmigrationsource) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | 按原始素材和精确时间放置保存的区域 | 读取所引用的音频、裁剪范围、采样率以及精确的起止位置。 |
| [OstfpNativePhase](#ostfpnativephase) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackDeviceState](#ostfpplaybackdevicestate) | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackNativeState](#ostfpplaybacknativestate) | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 |
| [OstfpProductionHostExtension](#ostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [OstfpProductionRoute](#ostfpproductionroute) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionRoutingIssue](#ostfpproductionroutingissue) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | 读取已保存的侧链来源、增益和声像 | 通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。 |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpResourceStructureInspection](#ostfpresourcestructureinspection) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpSoloInspection](#ostfpsoloinspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [OstfpValidationReport](#ostfpvalidationreport) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditScope](#ostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [package_score](#package_score) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [preflight_edition_ostfp](#preflight_edition_ostfp) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [preview_ostfp_score_subtitle_addition](#preview_ostfp_score_subtitle_addition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [preview_ostfp_score_subtitle_edit](#preview_ostfp_score_subtitle_edit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [preview_ostfp_score_subtitle_removal](#preview_ostfp_score_subtitle_removal) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [preview_ostfp_score_title_edit](#preview_ostfp_score_title_edit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | 在绑定 WAV 前将已审查项目保存在历史中 | 指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。 |
| [read_core_source_frame_positions](#read_core_source_frame_positions) | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 |
| [read_core_source_tick_positions](#read_core_source_tick_positions) | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 |
| [read_ostfp_document_bytes](#read_ostfp_document_bytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [remove_candidate_production_host_extension](#remove_candidate_production_host_extension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [remove_ostfp_device_automation_point](#remove_ostfp_device_automation_point) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [remove_ostfp_score_subtitle](#remove_ostfp_score_subtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replace_candidate_package_title_and_reissue_evidence](#replace_candidate_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_candidate_production_host_extension](#replace_candidate_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replace_candidate_score_title](#replace_candidate_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_draft_package_title_and_reissue_evidence](#replace_draft_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_draft_score_title_and_reissue_evidence](#replace_draft_score_title_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replace_minimal_ostfp_score_title](#replace_minimal_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_ostfp_device_automation_point](#replace_ostfp_device_automation_point) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replace_ostfp_plugin_state](#replace_ostfp_plugin_state) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replace_ostfp_score_subtitle](#replace_ostfp_score_subtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replace_ostfp_score_title](#replace_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_ostfp_sidechain_gain](#replace_ostfp_sidechain_gain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [set_candidate_score_subtitle](#set_candidate_score_subtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [set_draft_score_subtitle_and_reissue_evidence](#set_draft_score_subtitle_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [stage_draft_track_freeze](#stage_draft_track_freeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stage_draft_track_rerender](#stage_draft_track_rerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stage_draft_track_unfreeze](#stage_draft_track_unfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stage_draft_track_unfreeze_all](#stage_draft_track_unfreeze_all) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stage_ostfp_audio_visit_comp_selection](#stage_ostfp_audio_visit_comp_selection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stage_ostfp_native_audio_region_crop](#stage_ostfp_native_audio_region_crop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stage_ostfp_native_audio_region_move](#stage_ostfp_native_audio_region_move) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [transfer_reviewed_production_host_extension](#transfer_reviewed_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [UnboundOstfpResource](#unboundostfpresource) | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 |
| [validate_candidate_audio_model](#validate_candidate_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_candidate_audio_take_groups](#validate_candidate_audio_take_groups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validate_draft_audio_model](#validate_draft_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_edition_ostfp](#validate_edition_ostfp) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [validate_ostfp](#validate_ostfp) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [validate_ostfp_audio_model](#validate_ostfp_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_ostfp_audio_take_groups](#validate_ostfp_audio_take_groups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validate_ostfp_core_resource_structure](#validate_ostfp_core_resource_structure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [validate_ostfp_manifest_asset_structure](#validate_ostfp_manifest_asset_structure) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [validate_ostfp_manifest_structure](#validate_ostfp_manifest_structure) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [validate_ostfp_resource_structure](#validate_ostfp_resource_structure) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [write_candidate_audio_comp_selection](#write_candidate_audio_comp_selection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [write_ostfp_audio_comp_selection](#write_ostfp_audio_comp_selection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [write_ostfp_comp_output_velocities](#write_ostfp_comp_output_velocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [write_ostfp_note_splits](#write_ostfp_note_splits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [write_ostfp_note_velocities](#write_ostfp_note_velocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [write_ostfp_scale_additions](#write_ostfp_scale_additions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [write_ostfp_velocity_batch](#write_ostfp_velocity_batch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

## add_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#add_candidate_production_host_extension)

**使用场景**　在已有制作会话中保存新的宿主扩展设置。

**可以获得什么**　得到已在受支持 Production 文档中添加扩展的包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

添加一个新的主机扩展到现有候选人生产成员。

~~~python
add_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**调用方式** `add_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7147) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1720)

## add_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#add_ostfp_score_subtitle)

**使用场景**　为尚未设置副标题的乐谱添加副标题。

**可以获得什么**　得到添加了副标题的乐谱或项目字节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

添加一个失去的分数字幕,并返回支持的 OSTFP 伴侣。

~~~python
add_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**调用方式** `add_ostfp_score_subtitle(source, expected, subtitle, limits)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6615) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## append_candidate_history_snapshot_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence)

**使用场景**　保存可恢复当前项目的检查点。

**可以获得什么**　将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

添加一个候选人检查点,并明确重申受影响的证据。

~~~python
append_candidate_history_snapshot_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**调用方式** `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3898) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assess_ostfp_native_restore

[EN](../../../../en/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [JA](../../../../ja/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [ES](../../../../es/sdk/reference/python/archive.md#assess_ostfp_native_restore)

**使用场景**　在另一宿主恢复插件保存状态前检查条件。

**可以获得什么**　检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

将宿主观察到的渲染器与已保存的活动设备和精确归档绑定。

~~~python
assess_ostfp_native_restore(project: OstfpInspection, request: Mapping[str, object]) -> dict[str, object]
~~~

**调用方式** `assess_ostfp_native_restore(project, request)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_ostfp_native_restore.py#L10) · [操作约定](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [调用示例](../../../../../../examples/sdk/check-native-restore-preflight.py#L79)

## attach_draft_package_evidence

[EN](../../../../en/sdk/reference/python/archive.md#attach_draft_package_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#attach_draft_package_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#attach_draft_package_evidence)

**使用场景**　把证据随项目交付，并注明它对应哪份资料。

**可以获得什么**　将证据绑定到指定资料，加入包时声明其角色。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

添加一个活跃的证据文件与计划的宣言有关。

~~~python
attach_draft_package_evidence(source: bytes | bytearray, limits: OstfpLimits, role: Literal['generation', 'reproducibility'], identifier: str, path: str, max_document_bytes: int) -> ByteSequence
~~~

**调用方式** `attach_draft_package_evidence(source, limits, role, identifier, path, max_document_bytes)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3865) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/python/archive.md#audiomodelplaybackerror) · [JA](../../../../ja/sdk/reference/python/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/python/archive.md#audiomodelplaybackerror)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
AudioModelPlaybackError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, reason: Literal['selection-conflict', 'unresolved-plan', 'participant-mute-automation'], render_id: str, edit_plan_id: str, source_tick: int, interval: tuple[str, str, int, int] \| None=None)` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6413) · [操作约定](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bind_ostfp_production_wave

[EN](../../../../en/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [JA](../../../../ja/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [ES](../../../../es/sdk/reference/python/archive.md#bind_ostfp_production_wave)

**使用场景**　重新使用包内未绑定的原始 WAV。

**可以获得什么**　核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

为未绑定的 Production 音频源暂存经验证的原始 PCM WAVE。

~~~python
bind_ostfp_production_wave(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, resource_id: str, asset_id: str, member_path: str, wav: bytes | bytearray, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**调用方式** `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav, review=review)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L65) · [操作约定](../../API_REFERENCE.md#bind-the-original-production-wav) · [调用示例](../../../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py#L895)

## CandidateAudioCompRenderReference

[EN](../../../../en/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [JA](../../../../ja/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [ES](../../../../es/sdk/reference/python/archive.md#candidateaudiocomprenderreference)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
CandidateAudioCompRenderReference
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `render_id: str` | — |
| `region_id: str` | — |
| `pointer: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7048)

## CandidateAudioCompSelectionInspection

[EN](../../../../en/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [JA](../../../../ja/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [ES](../../../../es/sdk/reference/python/archive.md#candidateaudiocompselectioninspection)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
CandidateAudioCompSelectionInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `document_path: str` | — |
| `existing_comp_id: str \| None` | — |
| `requires_review: bool` | — |
| `render_references: tuple[CandidateAudioCompRenderReference, ...]` | — |

**使用的** [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) · [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7055)

## clear_ostfp_audio_visit_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection)

**使用场景**　让某个 Visit 恢复使用 Take Group 的默认 Comp。

**可以获得什么**　生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

清除有限 Visit 的覆盖设置，改用 Take Group 已保存的选择进行播放。

~~~python
clear_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**调用方式** `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, review=review)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L158) · [操作约定](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## CoreSourceFramePosition

[EN](../../../../en/sdk/reference/python/archive.md#coresourceframeposition) · [JA](../../../../ja/sdk/reference/python/archive.md#coresourceframeposition) · [ES](../../../../es/sdk/reference/python/archive.md#coresourceframeposition)

**使用场景**　查看接近半帧的音频事件最终放在哪一帧。

**可以获得什么**　保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

一个 Source Tick、约分后的精确帧分数和半帧取偶数的采样索引。

~~~python
CoreSourceFramePosition
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_tick: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |
| `sample_frame: int` | — |

**使用的** [read_core_source_frame_positions](archive.md#read_core_source_frame_positions)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1794)

## CoreSourceTickPosition

[EN](../../../../en/sdk/reference/python/archive.md#coresourcetickposition) · [JA](../../../../ja/sdk/reference/python/archive.md#coresourcetickposition) · [ES](../../../../es/sdk/reference/python/archive.md#coresourcetickposition)

**使用场景**　找出音频事件对应的精确 Tick。

**可以获得什么**　返回音频帧，并以分子和分母字符串表示精确源 Tick。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

音频帧偏移及其精确约分后的源 Tick。

~~~python
CoreSourceTickPosition
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `audio_frame: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |

**使用的** [read_core_source_tick_positions](archive.md#read_core_source_tick_positions)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1872)

## DraftAudioModelDeferredRender

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodeldeferredrender)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftAudioModelDeferredRender
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `blocked_by: DraftAudioModelDiagnostic` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3803)

## DraftAudioModelDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodeldiagnostic)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftAudioModelDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3795)

## DraftAudioModelValidation

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodelvalidation)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftAudioModelValidation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `diagnostics: tuple[DraftAudioModelDiagnostic, ...]` | — |
| `deferred_renders: tuple[DraftAudioModelDeferredRender, ...]` | — |
| `scope: str` | — |

**使用的** [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) · [validate_draft_audio_model](archive.md#validate_draft_audio_model) · [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3811)

## DraftBoundTrackFreeze

[EN](../../../../en/sdk/reference/python/archive.md#draftboundtrackfreeze) · [JA](../../../../ja/sdk/reference/python/archive.md#draftboundtrackfreeze) · [ES](../../../../es/sdk/reference/python/archive.md#draftboundtrackfreeze)

**使用场景**　检查已保存的冻结是否与播放区间匹配。

**可以获得什么**　核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftBoundTrackFreeze
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: tuple[str, ...]` | — |
| `observed_frame_count: int \| None` | — |
| `expected_frame_count: int \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L40)

## DraftOstfpTrackFreezeInspection

[EN](../../../../en/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#draftostfptrackfreezeinspection)

**使用场景**　检查已保存的冻结是否与播放区间匹配。

**可以获得什么**　核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftOstfpTrackFreezeInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `production_path: str` | — |
| `records: tuple[DraftBoundTrackFreeze, ...]` | — |

**使用的** [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes)

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L48)

## DraftTrackFreezeInspection

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezeinspection)

**使用场景**　在 DAW 中显示已保存的冻结状态并检查断开的引用。

**可以获得什么**　获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftTrackFreezeInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `records: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**使用的** [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes)

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L34)

## DraftTrackFreezeRecordInspection

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezerecordinspection)

**使用场景**　在 DAW 中显示已保存的冻结状态并检查断开的引用。

**可以获得什么**　获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftTrackFreezeRecordInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `channel_id: str` | — |
| `render_asset_id: str` | — |
| `end_tick: int` | — |
| `score_sha256: str` | — |
| `input_project_sha256: str` | — |
| `issues: tuple[str, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L24)

## DraftTrackFreezeStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezestaging) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezestaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezestaging)

**使用场景**　将已验证的渲染保存为冻结音频。

**可以获得什么**　保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftTrackFreezeStaging
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**使用的** [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) · [stage_draft_track_rerender](archive.md#stage_draft_track_rerender)

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L55)

## DraftTrackUnfreezeAllStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackunfreezeallstaging)

**使用场景**　一次解冻项目中的所有轨道。

**可以获得什么**　检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftTrackUnfreezeAllStaging
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**使用的** [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all)

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L69)

## DraftTrackUnfreezeStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackunfreezestaging)

**使用场景**　解冻轨道并保留当前混音设置。

**可以获得什么**　获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftTrackUnfreezeStaging
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| None` | — |

**使用的** [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze)

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L62)

## EditionOstfpValidationReport

[EN](../../../../en/sdk/reference/python/archive.md#editionostfpvalidationreport) · [JA](../../../../ja/sdk/reference/python/archive.md#editionostfpvalidationreport) · [ES](../../../../es/sdk/reference/python/archive.md#editionostfpvalidationreport)

**使用场景**　打开 6.0 项目并查找选段或附属文档的问题。

**可以获得什么**　通过报告定位包内成员及 JSON Pointer。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

6.0 包限定检查的结果及可确定的位置。

~~~python
EditionOstfpValidationReport
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `error_member_path: str \| None` | — |
| `error_pointer: str \| None` | — |
| `error_target_id: str \| None` | — |

**使用的** [validate_edition_ostfp](archive.md#validate_edition_ostfp)

[声明](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L22)

## extract_ostfp_interchange_original

[EN](../../../../en/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [JA](../../../../ja/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [ES](../../../../es/sdk/reference/python/archive.md#extract_ostfp_interchange_original)

**使用场景**　提取导入时保留的外部格式原件。

**可以获得什么**　获取指定来源资料的字节和标识，保留其原始媒体格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

提取一个明确保留的交换原始,而不转换其比特。

~~~python
extract_ostfp_interchange_original(source: bytes | bytearray, limits: OstfpLimits, source_id: str) -> OstfpInterchangeOriginal
~~~

**调用方式** `extract_ostfp_interchange_original(source, limits, source_id)`

**返回值** `OstfpInterchangeOriginal`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3560) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1055)

## insert_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [JA](../../../../ja/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#insert_ostfp_device_automation_point)

**使用场景**　在空闲 Source Tick 上添加设备阶跃自动化点。

**可以获得什么**　核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备在已保存的设备阶跃自动化轨道的空闲 Source Tick 上添加一个归一化点。

~~~python
insert_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**调用方式** `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7441) · [操作约定](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L64)

## inspect_candidate_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在更改默认 Audio Comp 选项之前检查保存的 Render 参考。

~~~python
inspect_candidate_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**调用方式** `inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)`

**返回值** `CandidateAudioCompSelectionInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7063) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1190)

## inspect_draft_ostfp_track_freezes

[EN](../../../../en/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes)

**使用场景**　检查已保存的冻结是否与播放区间匹配。

**可以获得什么**　核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

检查冻结草案内嵌的渲染和预期帧数，无需播放或改写项目。

~~~python
inspect_draft_ostfp_track_freezes(source: bytes, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftOstfpTrackFreezeInspection
~~~

**调用方式** `inspect_draft_ostfp_track_freezes(source, limits, external_assets=external_assets)`

**返回值** `DraftOstfpTrackFreezeInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L164) · [操作约定](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L113)

## inspect_draft_track_freezes

[EN](../../../../en/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_draft_track_freezes)

**使用场景**　在 DAW 中显示已保存的冻结状态并检查断开的引用。

**可以获得什么**　获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

使用声明和调用方当前 Score 的摘要检查已保存的冻结草案记录。

~~~python
inspect_draft_track_freezes(source: bytes, max_byte_length: int, active_score_sha256: str) -> DraftTrackFreezeInspection
~~~

**调用方式** `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)`

**返回值** `DraftTrackFreezeInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L98) · [操作约定](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [调用示例](../../../../../../examples/sdk/track-freeze/check.py#L48)

## inspect_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#inspect_edition_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_edition_ostfp)

**使用场景**　连同关联文档打开正式 6.0 项目。

**可以获得什么**　检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

可使用宿主授权且由哈希固定的外部字节来检查 OSTFP 2.0.0。

~~~python
inspect_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpInspection
~~~

**调用方式** `inspect_edition_ostfp(source, limits, external_assets=external_assets)`

**返回值** `OstfpInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4136) · [操作约定](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [调用示例](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L34)

## inspect_native_ostfp_candidate

[EN](../../../../en/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_native_ostfp_candidate)

**使用场景**　按指定候选版或早期草案版打开项目。

**可以获得什么**　在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

開啟 M5 候選人包在解散的伴侶合同中。

~~~python
inspect_native_ostfp_candidate(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**调用方式** `inspect_native_ostfp_candidate(source, limits)`

**返回值** `OstfpInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4130) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/compare-high-pass-biquad.py#L121)

## inspect_native_ostfp_draft

[EN](../../../../en/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_native_ostfp_draft)

**使用场景**　按指定候选版或早期草案版打开项目。

**可以获得什么**　在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

打开一个草案1包,并保留准确的外部和历史会员字节。

~~~python
inspect_native_ostfp_draft(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**调用方式** `inspect_native_ostfp_draft(source, limits)`

**返回值** `OstfpInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3788) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1709)

## inspect_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp)

**使用场景**　查看项目内的乐谱和资源。

**可以获得什么**　按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查一个有限的 Manifest 1.4.0 / Score 5.4.0 包,没有文件系统访问。

~~~python
inspect_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**调用方式** `inspect_ostfp(source, limits)`

**返回值** `OstfpInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3494) · [操作约定](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [调用示例](../../../../../../examples/sdk/check-adoption.py#L62)

## inspect_ostfp_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection)

**使用场景**　改用另一条人声 take 前，找出受影响的渲染。

**可以获得什么**　可追踪已保存的 comp ID 以及更换时需复核的渲染引用。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在保存之前,检查固定 OSTFP 1.4.0 Audio Comp 选项。

~~~python
inspect_ostfp_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**调用方式** `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)`

**返回值** `CandidateAudioCompSelectionInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7072) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1012)

## inspect_ostfp_host_inventory

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_host_inventory)

**使用场景**　加载前盘点宿主需处理的文档与素材。

**可以获得什么**　列出收到的项目内容，由宿主另行获取外部素材。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

返回主机存储库,不下载或重新编写项目内容。

~~~python
inspect_ostfp_host_inventory(project: OstfpInspection) -> dict[str, object]
~~~

**调用方式** `inspect_ostfp_host_inventory(project)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L8) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map.py#L80)

## inspect_ostfp_migration_source

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_migration_source)

**使用场景**　迁移前评估旧版项目。

**可以获得什么**　查看原件、乐谱与包版本、文档和素材清单及阻碍项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查转移输入,而无需更改原始包比特或版本。

~~~python
inspect_ostfp_migration_source(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationSource
~~~

**调用方式** `inspect_ostfp_migration_source(source, limits)`

**返回值** `OstfpMigrationSource`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5328) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L902)

## inspect_ostfp_prefix

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_prefix)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

识别前两个本地记录,并保留供应的比特。

~~~python
inspect_ostfp_prefix(source: bytes | bytearray, max_byte_length: int) -> OstfpPrefixInspection
~~~

**调用方式** `inspect_ostfp_prefix(source, max_byte_length)`

**返回值** `OstfpPrefixInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L18) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension)

**使用场景**　将制作会话的宿主扩展交给兼容的适配器。

**可以获得什么**　定位扩展数据及所属文档，由适配器解释其内部格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

阅读一个模糊的制作主机扩展,并保留源字节。

~~~python
inspect_ostfp_production_host_extension(source: bytes | bytearray, limits: OstfpLimits, namespace: str, version: str, *, candidate: bool=False) -> OstfpProductionHostExtension | None
~~~

**调用方式** `inspect_ostfp_production_host_extension(source, limits, namespace, version, candidate=candidate)`

**返回值** `OstfpProductionHostExtension | None`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6885) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1658)

## inspect_ostfp_tools_edit_scope

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope)

**使用场景**　请求力度编辑、音阶添加或音符拆分前检查附属文档。

**可以获得什么**　获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

检查编辑依赖项。规范版包可选用已授权的外部素材字节。

~~~python
inspect_ostfp_tools_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**调用方式** `inspect_ostfp_tools_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**返回值** `OstfpVelocityEditScope`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6849) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.py#L540)

## inspect_ostfp_velocity_edit_scope

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

在提交速度编辑之前,检查包和伴侣审查要求。

~~~python
inspect_ostfp_velocity_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**调用方式** `inspect_ostfp_velocity_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**返回值** `OstfpVelocityEditScope`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6868) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.py#L542)

## inspect_supplied_ostfp_external_asset

[EN](../../../../en/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset)

**使用场景**　检查另行取得的声音素材是否为项目要求的文件。

**可以获得什么**　将宿主已取得的字节与声明比对，由调用方控制外部获取。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查由主机授权后提供的比特,而无需抓住URI。

~~~python
inspect_supplied_ostfp_external_asset(project: OstfpInspection, asset_id: str, source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**调用方式** `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L46) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map.py#L85)

## materialize_ostfp_harmony_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate)

**使用场景**　我想把和弦候选应用到现有 OSTFP 的副本。

**可以获得什么**　核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

核对和声候选与原 ZIP 的身份，并返回新的 OSTFP 2.0。

~~~python
materialize_ostfp_harmony_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate) -> ByteSequence
~~~

**调用方式** `materialize_ostfp_harmony_candidate(source, expected, limits, request, candidate)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6729) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/compose-offline.py#L81)

## materialize_ostfp_melody_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate)

**使用场景**　将旋律候选应用到现有项目的片段。

**可以获得什么**　核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回新的 OSTFP 2.0，将旋律音符写入一个片段，并更新纯路由 Production 的绑定。

~~~python
materialize_ostfp_melody_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate) -> ByteSequence
~~~

**调用方式** `materialize_ostfp_melody_candidate(source, expected, limits, request, candidate)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6743) · [操作约定](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-melody.py#L25)

## materialize_ostfp_phrase_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate)

**使用场景**　一次将三个声部的乐句应用到现有项目。

**可以获得什么**　校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回包含三个已校验声部的 OSTFP 2.0，并更新仅含路由配置的 Production 引用。

~~~python
materialize_ostfp_phrase_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate) -> ByteSequence
~~~

**调用方式** `materialize_ostfp_phrase_candidate(source, expected, limits, request, candidate)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6757) · [操作约定](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [调用示例](../../../../../../examples/sdk/compose-offline.py#L110)

## open_project

[EN](../../../../en/sdk/reference/python/archive.md#open_project) · [JA](../../../../ja/sdk/reference/python/archive.md#open_project) · [ES](../../../../es/sdk/reference/python/archive.md#open_project)

**使用场景**　在编辑器中打开用户选择的 .ostf 或 .ostfp。

**可以获得什么**　从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

通过其比特和宣布版打开一个单独的分数或 OSTFP。

~~~python
open_project(source: bytes | bytearray, limits: OstfpLimits) -> CoreInspection | OstfpInspection
~~~

**调用方式** `open_project(source, limits)`

**返回值** `CoreInspection | OstfpInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3525) · [操作约定](../../API_REFERENCE.md#edition-companion-resources) · [调用示例](../../../../../../examples/sdk/compose-offline.py#L75)

## OstfpAudioCropCheck

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiocropcheck)

**使用场景**　检查已采纳 take 的裁切、增益和淡入淡出是否偏移。

**可以获得什么**　借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAudioCropCheck
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `group_id: str` | — |
| `comp_id: str` | — |
| `output_region_id: str` | — |
| `candidate_region_id: str \| None` | — |
| `status: Literal['exact', 'differs', 'unresolved']` | — |
| `gain_status: Literal['exact', 'differs', 'unresolved']` | — |
| `ideal_frame_range: tuple[OstfpFrameFraction, OstfpFrameFraction] \| None` | — |
| `fade_status: Literal['exact', 'differs', 'unrepresentable', 'unresolved']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L367)

## OstfpAudioSelectionDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic)

**使用场景**　检查已采纳 take 的裁切、增益和淡入淡出是否偏移。

**可以获得什么**　借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAudioSelectionDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: Literal['missing-region', 'conflicting-region', 'invalid-take-group-channel', 'missing-active-comp', 'managed-region-automation', 'duplicate-visit-override', 'unresolved-finite-visit', 'invalid-visit-source', 'visit-override-outside-group', 'unresolved-visit-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| _AudioTransitionCode \| _AudioMemberCode \| _AudioCropDiagnosticCode` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `subject_id: str` | — |
| `crop_check: 'OstfpAudioCropCheck \| None'` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L237)

## OstfpAudioTakeGroupValidation

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation)

**使用场景**　播放前发现 take 组或 comp 的引用错误。

**可以获得什么**　可在受支持的 Production 文档中定位归属与选择问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAudioTakeGroupValidation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `production_present: bool` | — |
| `diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |
| `scope: Literal['ostfp-audio-take-group-selection']` | — |

**使用的** [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) · [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5229)

## OstfpAudioVisitGroup

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitgroup)

**使用场景**　在反复或跳转时确定实际播放哪条 take 的哪一段。

**可以获得什么**　将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAudioVisitGroup
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: Literal['saved', 'visit']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L289)

## OstfpAudioVisitInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitinspection)

**使用场景**　在反复或跳转时确定实际播放哪条 take 的哪一段。

**可以获得什么**　将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAudioVisitInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `groups: tuple[OstfpAudioVisitGroup, ...]` | — |
| `segments: tuple[OstfpAudioVisitSegment, ...]` | — |
| `slices: tuple[OstfpAudioVisitSlice, ...]` | — |
| `crop_checks: tuple[OstfpAudioCropCheck, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L379)

## OstfpAudioVisitSegment

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitsegment)

**使用场景**　在反复或跳转时确定实际播放哪条 take 的哪一段。

**可以获得什么**　将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAudioVisitSegment
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_start_tick: int` | — |
| `source_end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `entry: Literal['visit-entry', 'continuous', 'hard-cut']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L296)

## OstfpAudioVisitSlice

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitslice)

**使用场景**　在反复或跳转时确定实际播放哪条 take 的哪一段。

**可以获得什么**　将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAudioVisitSlice
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `region_id: str` | — |
| `asset_id: str` | — |
| `segment_index: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `region_start_offset_ticks: int` | — |
| `region_end_offset_ticks: int` | — |
| `region_duration_ticks: int` | — |
| `phase: OstfpNativePhase \| OstfpFitPhase` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L352)

## OstfpAutomationValue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpautomationvalue) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpautomationvalue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpautomationvalue)

**使用场景**　显示播放光标位置应使用的参数值。

**可以获得什么**　将控制轨、控制目标、值的来源及求值结果对应起来。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpAutomationValue
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `lane_id: str` | — |
| `target_kind: str` | — |
| `target_id: str` | — |
| `parameter: str` | — |
| `source: _AutomationSource` | — |
| `value: float \| bool \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L403)

## OstfpCoreResourceStructureDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic)

**使用场景**　查找内嵌乐谱中的无效资源声明。

**可以获得什么**　通过目标成员和诊断位置找到需修正的声明。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpCoreResourceStructureDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `member_path: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3581)

## OstfpCoreResourceStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection)

**使用场景**　查找内嵌乐谱中的无效资源声明。

**可以获得什么**　通过目标成员和诊断位置找到需修正的声明。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpCoreResourceStructureInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3636)

## OstfpDocumentBytes

[EN](../../../../en/sdk/reference/python/archive.md#ostfpdocumentbytes) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpdocumentbytes) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpdocumentbytes)

**使用场景**　从包中按原样提取指定乐谱或附属文档。

**可以获得什么**　核对声明路径与摘要后得到目标文档的字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpDocumentBytes
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `declaration: MigrationProfileDeclaration` | — |
| `member: ByteSequence` | — |
| `scope: str` | — |

**使用的** [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5293)

## OstfpFitAudioRegionFrame

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfitaudioregionframe)

**使用场景**　将 fit 区段的播放位置映射到波形游标。

**可以获得什么**　以分数读取精确素材帧位置，同时查看保存的音高策略。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

已绑定 fit 音频区段在已保存源节拍处的精确素材帧。

~~~python
OstfpFitAudioRegionFrame
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `source_tick: int` | — |
| `source_frame: OstfpFrameFraction` | — |
| `pitch_policy: Literal['followRate', 'preserve']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1814) · [操作约定](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFitPhase

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfitphase) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfitphase) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfitphase)

**使用场景**　从音频区域中段播放时，计算应从原素材何处读取。

**可以获得什么**　保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpFitPhase
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `denominator: str` | — |
| `start_numerator: str` | — |
| `end_numerator: str` | — |
| `mode: Literal['fit']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L344)

## OstfpFixedVisitEvents

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitevents)

**使用场景**　调度跨越有限 Visit 边界的 MIDI 音符和事件。

**可以获得什么**　将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpFixedVisitEvents
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `gates: tuple[OstfpFixedVisitGate, ...]` | — |
| `midi_events: tuple[OstfpFixedVisitMidiEvent, ...]` | — |
| `unsupported_track_ids: tuple[str, ...]` | — |
| `midi_entry_warnings: tuple[OstfpMidiEntryWarning, ...]` | — |
| `midi_entry_order: tuple[OstfpMidiEntryOrder, ...]` | — |
| `midi_entry_state: tuple[OstfpMidiEntryState, ...]` | — |
| `midi_entry_programs: tuple[OstfpMidiEntryProgram, ...]` | — |
| `clip_choice_dependency_diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L558)

## OstfpFixedVisitGate

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitgate)

**使用场景**　调度跨越有限 Visit 边界的 MIDI 音符和事件。

**可以获得什么**　将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpFixedVisitGate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `note_id: str` | — |
| `source_attack_tick: int` | — |
| `source_release_tick: int` | — |
| `onset: bool` | — |
| `cut: bool` | — |
| `conditional: bool` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L495)

## OstfpFixedVisitMidiEvent

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitmidievent)

**使用场景**　调度跨越有限 Visit 边界的 MIDI 音符和事件。

**可以获得什么**　将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpFixedVisitMidiEvent
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `target_note_id: str \| None` | — |
| `status: Literal['untargeted', 'target-not-active', 'conditional-target', 'target-active']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L507)

## OstfpFrameFraction

[EN](../../../../en/sdk/reference/python/archive.md#ostfpframefraction) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpframefraction) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpframefraction)

**使用场景**　从音频区域中段播放时，计算应从原素材何处读取。

**可以获得什么**　保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpFrameFraction
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `numerator: str` | — |
| `denominator: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L305)

## OstfpInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpinspection)

**使用场景**　查看项目内的乐谱和资源。

**可以获得什么**　按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `stored_renderers: OstfpStoredRenderersInspection \| None` | — |
| `playback: OstfpPlaybackInspection \| None` | — |
| `production_routing: OstfpProductionRoutingInspection \| None` | — |
| `portable_device_dependencies: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection` | — |
| `score_path: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `opaque_document_paths: tuple[str, ...]` | — |
| `required_opaque_document_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `unbound_resources: tuple[UnboundOstfpResource, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |
| `dsp_graph_ids: tuple[str, ...]` | — |
| `scope: str` | — |
| `history: NativeHistoryValidation \| None` | — |
| `resolve_external_asset(self, asset_id: str) -> ByteSequence` | 返回宿主提供的 Manifest 外部素材的已验证快照。 |
| `inspect_prepared_session_route(self) -> dict[str, object] \| None` | 查看已准备的会议保存的开始条件和游戏路径。 返回确认的截图轴承,并完成 Score 路线,如果存在。 |
| `inspect_performance_plan_route(self, plan_id: str) -> dict[str, object]` | 遵循有限的播放计划,看看得分的哪个区域将以哪个顺序播放。 检查验证的分数成员的最终路线。 |
| `inspect_production_device_chain(self, channel_id: str) -> tuple[OstfpProductionDeviceSlot, ...]` | 接收频道的设备插槽和存储状态的配置顺序。 在频道顺序中阅读保存的插槽和模糊的地方状态。 |
| `inspect_production_sidechain(self, connection_id: str) -> OstfpProductionSidechain` | 读取侧链连接保存的源、目标和控制值。 |
| `inspect_fit_audio_region_frame(self, region_id: str, source_tick: int, max_checks: int) -> 'OstfpFitAudioRegionFrame'` | 读取 fit 区段指定源节拍处的精确素材位置及音高策略。 读取已绑定 fit 区段在范围内源节拍处的精确素材帧。 |
| `inspect_plan_source_ticks(self, plan_id: str, output_frames: Sequence[int], sample_rate_hz: int, max_checks: int) -> tuple['OstfpPlanSourceTick', ...]` | 将有限 Plan 的输出帧映射到对应 Visit 和原始源节拍。 将有序有限 Plan 开始后的输出帧映射到精确的原始源节拍。 |
| `inspect_fit_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction, ...]` | 同时指定整数或分数源节拍，按输入顺序获取 fit 区段的素材帧位置。 一次查找已绑定区段，按输入顺序映射整数或有理数源节拍。 |
| `inspect_native_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction \| None, ...]` | 将 Source Tick 映射到原生音频裁剪区间，没有源帧的位置返回 None。 |
| `inspect_native_audio_region_placement(self, region_id: str, max_checks: int) -> 'OstfpNativeAudioRegionPlacement'` | 读取精确的源 Tick 位置和绑定的原生音频裁剪范围。 |
| `inspect_native_audio_region_placements(self, region_ids: Sequence[str], max_checks: int) -> tuple['OstfpNativeAudioRegionPlacement', ...]` | 用同一检查预算读取多个保存的原生位置。 |
| `inspect_production_sidechains(self, device_id: str) -> tuple[OstfpProductionSidechain, ...]` | 按 Production 文档顺序读取指向设备的已保存侧链连接。 |
| `inspect_native_sidechain_binding(self, connection_id: str, port: OstfpNativeSidechainPort) -> OstfpNativeSidechainBindingStatus` | 将一条保存的连接与适配器观察到的侧链端口进行比较。 |
| `inspect_audio_visit_override_diagnostics(self, max_checks: int, include_saved_selection: bool=False) -> tuple[OstfpAudioSelectionDiagnostic, ...]` | Visit 与对象一起显示由另一个 take 指定产生的音频选择问题。 |
| `validate_visit_audio_model(self, plan_id: str, visit_id: str, max_checks: int, max_intervals: int) -> tuple[int, int]` | 在 Visit 中检查音频模型,并获得确认区域数量和Visit的终端。 返回已检查的间隔计算和独家访问终点点。 |
| `inspect_visit_playback(self, plan_id: str, visit_id: str, visit_tick: int, max_checks: int) -> OstfpVisitPlaybackInspection` | 在 Visit 中查看卡索尔位置的选择和生产状态。 将最终的访问决议与生产状态相结合,在一个与访问相关的点。 |
| `inspect_playback_at(self, source_tick: int) -> OstfpPlaybackAtInspection` | 在 score 上指定的tick 中查看播放所需的材料和准备状态。 报告在原始来源Tick上限制播放前提条件。 |
| `inspect_production_automation(self, source_tick: int) -> tuple[OstfpAutomationValue, ...]` | 按 score 上指定的tick,评估存储的自动化列的值。 评估作者自动化线在一个原始来源Tick。 |
| `inspect_live_audio_comp(self, group_id: str, *, manual_comp_id: object=_ABSENT, launch_index: object=_ABSENT, unit_draw: object=_ABSENT) -> OstfpLiveAudioInspection` | 在现场启动条件下查看所选的Comp,并保持保存的选项。 检查免费发射,无需更新运输或保存的选择。 |
| `inspect_audio_visit(self, plan_id: str, visit_id: str, max_checks: int) -> OstfpAudioVisitInspection` | 在重复播放的Visit中,我们将检查哪个Comp的音频区域使用。 检查 Finite-Visit 源滑板,而无需转换保存的选择。 |
| `read_member(self, path: str) -> ByteSequence` | 将包中的文件列入指定的路径。 |
| `resolve_resource(self, document_path: str, resource_kind: str, resource_id: str) -> ByteSequence` | 使用文档参考的资产。 |

**使用的** [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) · [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) · [inspect_draft_history_project](migrate.md#inspect_draft_history_project) · [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) · [inspect_edition_generation_context](generation.md#inspect_edition_generation_context)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L629) · [操作约定](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpinterchangeoriginal)

**使用场景**　提取导入时保留的外部格式原件。

**可以获得什么**　获取指定来源资料的字节和标识，保留其原始媒体格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpInterchangeOriginal
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_id: str` | — |
| `resource_id: str` | — |
| `media_type: str` | — |
| `output: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

**使用的** [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3552)

## OstfpLimits

[EN](../../../../en/sdk/reference/python/archive.md#ostfplimits) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfplimits) · [ES](../../../../es/sdk/reference/python/archive.md#ostfplimits)

**使用场景**　限制打开大型项目时的内存用量。

**可以获得什么**　由调用方指定归档大小、成员数和解压量等可接受上限。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpLimits
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `max_archive_bytes: int` | — |
| `max_members: int` | — |
| `max_expanded_bytes: int` | — |

**使用的** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_zip.py#L12) · [操作约定](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpliveaudioinspection)

**使用场景**　演奏时按手动指定或激活顺序等条件选择 take。

**可以获得什么**　提供实时选择条件，查看生效的 comp、区域及回退选择的原因。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpLiveAudioInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: _LiveAudioSource` | — |
| `fallback_reason: _LiveAudioFallback \| None` | — |
| `region_ids: tuple[str, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L391)

## OstfpManifestAssetStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection)

**使用场景**　读取素材清单与资源绑定前发现写错的条目。

**可以获得什么**　对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpManifestAssetStructureInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3586)

## OstfpManifestStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmanifeststructureinspection)

**使用场景**　单独检查 Manifest 文档。

**可以获得什么**　可区分 Manifest 的结构问题与项目包整体的验证结果。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpManifestStructureInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3604)

## OstfpMidiEntryOrder

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientryorder) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientryorder) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientryorder)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpMidiEntryOrder
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: int \| None` | — |
| `order: int` | — |
| `order_status: Literal['unique-key', 'tied-key', 'unresolved-route']` | — |
| `value: int \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L530)

## OstfpMidiEntryProgram

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientryprogram) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientryprogram) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientryprogram)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpMidiEntryProgram
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bank_msb: int \| None` | — |
| `bank_lsb: int \| None` | — |
| `status: Literal['explicit', 'missing-bank', 'ambiguous-order']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L550)

## OstfpMidiEntryState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientrystate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientrystate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientrystate)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpMidiEntryState
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `bus_id: str` | — |
| `channel: int` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `controller: int \| None` | — |
| `source_entry_tick: int` | — |
| `value: int \| None` | — |
| `status: Literal['explicit', 'tied-key']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L539)

## OstfpMidiEntryWarning

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientrywarning) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientrywarning) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientrywarning)

**使用场景**　跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。

**可以获得什么**　查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpMidiEntryWarning
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `channel: int \| None` | — |
| `source_event_tick: int` | — |
| `source_entry_tick: int` | — |
| `bus_id: str \| None` | — |
| `bus_status: Literal['resolved', 'undeclared', 'missing', 'ambiguous']` | — |
| `effective_channel: int \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L516)

## OstfpMigrationSource

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmigrationsource) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmigrationsource) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmigrationsource)

**使用场景**　迁移前评估旧版项目。

**可以获得什么**　查看原件、乐谱与包版本、文档和素材清单及阻碍项。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpMigrationSource
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `profiles: tuple[MigrationProfileDeclaration, ...]` | — |
| `assets: tuple[MigrationAssetDeclaration, ...]` | — |
| `inventory_status: str` | — |
| `package_diagnostic: Diagnostic \| None` | — |
| `inspection: OstfpInspection \| None` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**使用的** [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) · [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5261)

## OstfpNativeAudioRegionPlacement

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement)

**使用场景**　按原始素材和精确时间放置保存的区域。

**可以获得什么**　读取所引用的音频、裁剪范围、采样率以及精确的起止位置。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

已保存原生 Audio Region 的精确位置及绑定源的裁剪范围。

~~~python
OstfpNativeAudioRegionPlacement
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `sample_rate_hz: int` | — |
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1827) · [操作约定](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativephase) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativephase) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativephase)

**使用场景**　从音频区域中段播放时，计算应从原素材何处读取。

**可以获得什么**　保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpNativePhase
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `status: Literal['integrated', 'missing-sample-rate', 'invalid-tempo-map', 'missing-tempo', 'precision-limit']` | — |
| `start: OstfpFrameFraction \| None` | — |
| `end: OstfpFrameFraction \| None` | — |
| `exhaustion: Literal['exhausted-at-entry', 'reaches-window-end', 'within-window'] \| None` | — |
| `mode: Literal['native']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L333)

## OstfpNativeSidechainBindingStatus

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus)

**使用场景**　检查已保存侧链是否匹配宿主观察到的端口。

**可以获得什么**　比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpNativeSidechainBindingStatus = Literal['device-mismatch', 'port-mismatch', 'width-mismatch', 'disabled', 'matched']
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L590)

## OstfpNativeSidechainPort

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativesidechainport) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativesidechainport) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativesidechainport)

**使用场景**　检查已保存侧链是否匹配宿主观察到的端口。

**可以获得什么**　比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

宿主适配器在已加载设备上观察到的侧链输入。

~~~python
OstfpNativeSidechainPort
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `device_id: str` | — |
| `format: Literal['clap', 'vst3', 'au']` | — |
| `plugin_id: str` | — |
| `port_id: str` | — |
| `channels: int` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L580) · [操作约定](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativestateinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativestateinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativestateinspection)

**使用场景**　找到恢复插件已保存状态所需的素材。

**可以获得什么**　核对设备与状态素材的对应和可用性，再交给合适的宿主。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpNativeStateInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `required_by_saved_selection: bool` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L261)

## OstfpPlanSourceTick

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplansourcetick) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplansourcetick) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplansourcetick)

**使用场景**　查找重复或跳转时输出帧在原曲中的位置。

**可以获得什么**　确定 Visit 和区段，并取得未取整的原始源节拍。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

有序有限 Plan 的输出帧对应的原始源节拍。

~~~python
OstfpPlanSourceTick
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `output_frame: int` | — |
| `visit_id: str` | — |
| `segment_index: int` | — |
| `source_tick: OstfpFrameFraction` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1804) · [操作约定](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackatinspection)

**使用场景**　显示指定 tick 的候选区域及静音状态。

**可以获得什么**　追踪该位置的选择和路由，判断区域或通道是否参与播放。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackAtInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `source_tick: int` | — |
| `regions: tuple[OstfpPlaybackAtRegion, ...]` | — |
| `device_states: tuple[OstfpPlaybackDeviceState, ...]` | — |
| `portable_devices: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `native_state_requirements: tuple[OstfpPlaybackNativeState, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L467)

## OstfpPlaybackAtRegion

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackatregion) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackatregion) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackatregion)

**使用场景**　显示指定 tick 的候选区域及静音状态。

**可以获得什么**　追踪该位置的选择和路由，判断区域或通道是否参与播放。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackAtRegion
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `region_muted: bool` | — |
| `channel_muted: bool \| None` | — |
| `status: _AudioRegionStatus` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L413)

## OstfpPlaybackDeviceState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackdevicestate)

**使用场景**　按保存的顺序和状态显示混音器效果链。

**可以获得什么**　查看设备启用、旁通状态及各槽位指定的插件和保存状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackDeviceState
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L424)

## OstfpPlaybackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackinspection)

**使用场景**　列出歌曲各区域预定使用的音频素材。

**可以获得什么**　根据保存的素材选择及问题位置确定可播放区域。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `regions: tuple[OstfpPlaybackRegionInspection, ...]` | — |
| `selection_issues: tuple[str, ...]` | — |
| `selection_diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L251)

## OstfpPlaybackNativeState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybacknativestate)

**使用场景**　找到恢复插件已保存状态所需的素材。

**可以获得什么**　核对设备与状态素材的对应和可用性，再交给合适的宿主。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackNativeState
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L431)

## OstfpPlaybackRegionInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackregioninspection)

**使用场景**　列出歌曲各区域预定使用的音频素材。

**可以获得什么**　根据保存的素材选择及问题位置确定可播放区域。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackRegionInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `source_asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `status: _AudioRegionStatus` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L210)

## OstfpPlaybackRouteAt

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackrouteat)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackRouteAt
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |
| `gate: _PlaybackRouteGate` | — |
| `tap_point: Literal['preFader', 'postFader'] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L441)

## OstfpPlaybackRoutingAt

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackroutingat)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpPlaybackRoutingAt
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `edges: tuple[OstfpPlaybackRouteAt, ...]` | — |
| `master_path_channel_ids: tuple[str, ...] \| None` | — |
| `solo: OstfpSoloInspection \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L460)

## OstfpPortableDeviceInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpportabledeviceinspection)

**使用场景**　检查以 Portable DSP 运行设备所需的图及连接。

**可以获得什么**　查看输出节点、资源引用及所需侧链，为运行作准备。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~python
OstfpPortableDeviceInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `routing: OstfpPortableRoutingInspection \| None` | — |
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `graph_id: str \| None` | — |
| `status: Literal['disabled', 'missing-graph', 'role-mismatch', 'missing-production-pin', 'invalid-connections', 'instantaneous-cycle', 'mapped']` | — |
| `output_node_ids: tuple[str, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L169)

## OstfpPortableRoutingInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpportableroutinginspection)

**使用场景**　检查以 Portable DSP 运行设备所需的图及连接。

**可以获得什么**　查看输出节点、资源引用及所需侧链，为运行作准备。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~python
OstfpPortableRoutingInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `channel_id: str \| None` | — |
| `slot_status: Literal['missing-slot', 'ambiguous-slot', 'slot-width-mismatch', 'mapped']` | — |
| `sidechains: tuple[OstfpSidechainInspection, ...]` | — |
| `missing_required_sidechain_port_ids: tuple[str, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L161)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpprefixinspection)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpPrefixInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `scope: str` | — |

**使用的** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[声明](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L13)

## OstfpProductionDeviceSlot

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductiondeviceslot)

**使用场景**　按保存的顺序和状态显示混音器效果链。

**可以获得什么**　查看设备启用、旁通状态及各槽位指定的插件和保存状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpProductionDeviceSlot
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `device_id: str` | — |
| `role: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `on_unavailable: Literal['reportAndPreserve', 'preserveAndBypass', 'preserveAndSilence'] \| None` | — |
| `plugin: Mapping[str, object] \| None` | — |
| `state: OstfpNativeStateInspection \| None` | — |
| `state_bytes: ByteSequence \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L613)

## OstfpProductionHostExtension

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionhostextension) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionhostextension) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionhostextension)

**使用场景**　将制作会话的宿主扩展交给兼容的适配器。

**可以获得什么**　定位扩展数据及所属文档，由适配器解释其内部格式。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpProductionHostExtension
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `production: ByteSequence` | — |
| `original: ByteSequence` | — |
| `data: object` | — |
| `inspection_scope: str` | — |

**使用的** [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6877)

## OstfpProductionRoute

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroute) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroute) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroute)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpProductionRoute
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L181)

## OstfpProductionRoutingInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroutinginspection)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpProductionRoutingInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `edges: tuple[OstfpProductionRoute, ...]` | — |
| `issues: tuple[OstfpProductionRoutingIssue, ...]` | — |
| `cycle_status: Literal['detected', 'indeterminate', 'not-detected']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L196)

## OstfpProductionRoutingIssue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroutingissue)

**使用场景**　追踪某个通道到主输出的音频路径。

**可以获得什么**　沿输入、输出连接核对路由，定位缺失的路径和发现的问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpProductionRoutingIssue
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `path: str` | — |
| `code: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L190)

## OstfpProductionSidechain

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionsidechain) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionsidechain) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionsidechain)

**使用场景**　读取已保存的侧链来源、增益和声像。

**可以获得什么**　通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

已解析的 Production 路由图中保存的连接、目标和源控制值。

~~~python
OstfpProductionSidechain
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `source_channels: int` | — |
| `source_gain_db: float` | — |
| `source_muted: bool` | — |
| `target_channel_id: str` | — |
| `target_device_id: str` | — |
| `target_port_id: str` | — |
| `tap_point: Literal['preFader', 'postFader']` | — |
| `follow_mute: bool` | — |
| `gain_db: float` | — |
| `enabled: bool` | — |
| `source_pan: float \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L594) · [操作约定](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfprenderalternativeinspection)

**使用场景**　缺少插件时查找已保存的替代渲染。

**可以获得什么**　核对素材声明对应的设备或区域及可用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpRenderAlternativeInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `device_id: str` | — |
| `graph_id: str` | — |
| `asset_id: str` | — |
| `asset_status: _StoredAssetStatus` | — |
| `region_ids: tuple[str, ...]` | — |
| `saved_region_ids: tuple[str, ...]` | — |
| `issues: tuple[str, ...]` | — |
| `relationship: Literal['unassessed', 'approximation'] \| None` | — |
| `basis: Literal['author-declaration', 'authored-fixture'] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L269)

## OstfpResourceMetadataIssue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourcemetadataissue)

**使用场景**　查明图或附属文档引用的素材为何不可用。

**可以获得什么**　追查引用来源、目标资源、解析状态及元数据问题。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpResourceMetadataIssue = Literal['coefficient-byte-length', 'sample-rate', 'audio-channels', 'source-frame-range', 'sample-loop-range']
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L130)

## OstfpResourceStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourcestructureinspection)

**使用场景**　集中检查乐谱和 DSP 文档的资源条目。

**可以获得什么**　按受支持文档分别取得资源结构的问题位置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpResourceStructureInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3654)

## OstfpResourceUseInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourceuseinspection)

**使用场景**　查明图或附属文档引用的素材为何不可用。

**可以获得什么**　追查引用来源、目标资源、解析状态及元数据问题。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpResourceUseInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `dsp_graph_id: str \| None` | — |
| `metadata_issues: tuple[OstfpResourceMetadataIssue, ...]` | — |
| `document_path: str` | — |
| `source_pointer: str` | — |
| `target_document_path: str \| None` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `status: Literal['bound', 'unbound', 'undeclared', 'wrong-kind', 'missing-production', 'missing-production-pin']` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L134)

## OstfpScoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测一个 Score 子标题的替代。

~~~python
OstfpScoreSubtitleEditPreview
~~~

**使用的** [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5427)

## OstfpScoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预览添加或删除 Score 子标题。

~~~python
OstfpScoreSubtitlePresenceEditPreview
~~~

**使用的** [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) · [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5432)

## OstfpScoreTitleEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoretitleeditpreview)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测一个分数标题的替代。

~~~python
OstfpScoreTitleEditPreview
~~~

**使用的** [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5422)

## OstfpScoreTitleImpact

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoretitleimpact)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpScoreTitleImpact
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `pointer: str` | — |
| `target_path: str` | — |
| `kind: Literal['score-digest', 'companion-digest', 'production-digest']` | — |
| `current_sha256: str` | — |
| `resulting_sha256: str \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5398)

## OstfpSidechainInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpsidechaininspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpsidechaininspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpsidechaininspection)

**使用场景**　检查独奏或侧链下仍然生效的信号路径。

**可以获得什么**　查看选中的音源通道、侧链连接及启用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpSidechainInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `target_port_id: str` | — |
| `enabled: bool` | — |
| `status: _SidechainStatus` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L152)

## OstfpSoloInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpsoloinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpsoloinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpsoloinspection)

**使用场景**　检查独奏或侧链下仍然生效的信号路径。

**可以获得什么**　查看选中的音源通道、侧链连接及启用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpSoloInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `active: bool` | — |
| `selected_source_channel_ids: tuple[str, ...]` | — |
| `source_channel_ids_with_master_path: tuple[str, ...]` | — |
| `eligible_sidechain_ids: tuple[str, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L452)

## OstfpStoredRenderersInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpstoredrenderersinspection)

**使用场景**　缺少插件时查找已保存的替代渲染。

**可以获得什么**　核对素材声明对应的设备或区域及可用状态。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

~~~python
OstfpStoredRenderersInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `native_states: tuple[OstfpNativeStateInspection, ...]` | — |
| `alternatives: tuple[OstfpRenderAlternativeInspection, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L283)

## OstfpValidationReport

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvalidationreport) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvalidationreport) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvalidationreport)

**使用场景**　向用户说明打开项目失败在哪一步。

**可以获得什么**　结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpValidationReport
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `stage: Literal['zip', 'manifest', 'members', 'resources', 'reproducibility-graph', 'take-groups', 'special-tracks', 'core-vocal-references', 'interchange', 'generation-context']` | — |
| `original: ByteSequence` | — |
| `manifest: ByteSequence \| None` | — |
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `unbound_evidence: tuple[UnboundOstfpResource, ...]` | — |
| `unbound_evidence_truncated: bool` | — |

**使用的** [validate_ostfp](archive.md#validate_ostfp)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3683)

## OstfpVelocityEditReview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditreview)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
OstfpVelocityEditReview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `role: str` | — |
| `reasons: tuple[str, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6830)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
OstfpVelocityEditReviewError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, reviews: tuple[OstfpVelocityEditReview, ...])` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6836) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVelocityEditScope

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditscope)

**使用场景**　修改包内音符力度前，找出需要复核的关联文档。

**可以获得什么**　可取得目标包的标识，并了解需复核哪些文档及其原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
OstfpVelocityEditScope
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `package_review_required: bool` | — |
| `reviews: tuple[OstfpVelocityEditReview, ...]` | — |

**使用的** [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) · [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope)

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6843)

## OstfpVisitPlaybackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvisitplaybackinspection)

**使用场景**　判断同一小节重奏时各轨道是否发声。

**可以获得什么**　结合同次 Visit 的实现方式、独奏状态和主输出路由判断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpVisitPlaybackInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `fixed_events: OstfpFixedVisitEvents` | — |
| `score_tracks: tuple[OstfpVisitScoreTrackInspection, ...]` | — |
| `visit_tick: int` | — |
| `segment_index: int` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L570)

## OstfpVisitScoreTrackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection)

**使用场景**　判断同一小节重奏时各轨道是否发声。

**可以获得什么**　结合同次 Visit 的实现方式、独奏状态和主输出路由判断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
OstfpVisitScoreTrackInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `track_id: str` | — |
| `channel_id: str \| None` | — |
| `enabled: bool` | — |
| `realization: _VisitRealization` | — |
| `realization_source: Literal['part', 'plan-default']` | — |
| `status: _VisitTrackStatus` | — |
| `solo_selected: bool \| None` | — |
| `master_path: bool \| None` | — |
| `playing_role: str \| None` | — |
| `playing_role_source: Literal['visit-part', 'direction', 'track'] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L481)

## package_score

[EN](../../../../en/sdk/reference/python/archive.md#package_score) · [JA](../../../../ja/sdk/reference/python/archive.md#package_score) · [ES](../../../../es/sdk/reference/python/archive.md#package_score)

**使用场景**　把手头的独立乐谱以项目形式交付。

**可以获得什么**　得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

创建和重新打开一个仅分数的 OSTFP,而无需重定向其分数。

~~~python
package_score(source: bytes | bytearray, limits: OstfpLimits, project_id: str, title: str) -> OstfpInspection
~~~

**调用方式** `package_score(source, limits, project_id, title)`

**返回值** `OstfpInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3501) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/check-addressed-note-ump-route.py#L264)

## preflight_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#preflight_edition_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#preflight_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#preflight_edition_ostfp)

**使用场景**　打开 OSTFP 前查看可用操作和额外检查。

**可以获得什么**　可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

评估打开与原始字节保留情况，并可先核对已审核归档的哈希。

~~~python
preflight_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None, include_score_overview: bool=False, expected_archive_sha256: str | None=None) -> dict[str, object]
~~~

**调用方式** `preflight_edition_ostfp(source, limits, external_assets=external_assets, include_score_overview=include_score_overview, expected_archive_sha256=expected_archive_sha256)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L111) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L36)

## preview_ostfp_score_subtitle_addition

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition)

**使用场景**　向歌曲添加首个副标题前预览修改。

**可以获得什么**　取得新增副标题的预览，并与原件标识比对。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测输入失踪的分数子标题的包效应。

~~~python
preview_ostfp_score_subtitle_addition(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**调用方式** `preview_ostfp_score_subtitle_addition(source, subtitle, limits)`

**返回值** `OstfpScoreSubtitlePresenceEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6521) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_edit

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

Inventory 消化受现有 Score 子标题的替代影响的链接。

~~~python
preview_ostfp_score_subtitle_edit(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitleEditPreview
~~~

**调用方式** `preview_ostfp_score_subtitle_edit(source, subtitle, limits)`

**返回值** `OstfpScoreSubtitleEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6510) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_removal

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

预测删除现有 Score 子标题的包效应。

~~~python
preview_ostfp_score_subtitle_removal(source: bytes | bytearray, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**调用方式** `preview_ostfp_score_subtitle_removal(source, limits)`

**返回值** `OstfpScoreSubtitlePresenceEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6532) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_title_edit

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_title_edit)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

存储由一个评分标题编辑影响的验证的本地消化结合。

~~~python
preview_ostfp_score_title_edit(source: bytes | bytearray, title: str, limits: OstfpLimits) -> OstfpScoreTitleEditPreview
~~~

**调用方式** `preview_ostfp_score_title_edit(source, title, limits)`

**返回值** `OstfpScoreTitleEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6499) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1189)

## ProductionWaveEvidenceReview

[EN](../../../../en/sdk/reference/python/archive.md#productionwaveevidencereview) · [JA](../../../../ja/sdk/reference/python/archive.md#productionwaveevidencereview) · [ES](../../../../es/sdk/reference/python/archive.md#productionwaveevidencereview)

**使用场景**　在绑定 WAV 前将已审查项目保存在历史中。

**可以获得什么**　指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
ProductionWaveEvidenceReview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `history_id: str` | — |
| `history_path: str` | — |
| `new_ids: Mapping[str, str]` | — |
| `max_document_bytes: int` | — |

**使用的** [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) · [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) · [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) · [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) · [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move)

[声明](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L20) · [操作约定](../../API_REFERENCE.md#bind-the-original-production-wav)

## read_core_source_frame_positions

[EN](../../../../en/sdk/reference/python/archive.md#read_core_source_frame_positions) · [JA](../../../../ja/sdk/reference/python/archive.md#read_core_source_frame_positions) · [ES](../../../../es/sdk/reference/python/archive.md#read_core_source_frame_positions)

**使用场景**　把含速度变化的乐曲事件换算成音频采样位置。

**可以获得什么**　按原始 BPM 积分，返回精确帧分数及舍入后的位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将有序 Source Tick 换算为精确帧分数及采样索引，半帧时取偶数。

~~~python
read_core_source_frame_positions(source: bytes | bytearray, source_ticks: Sequence[int], sample_rate_hz: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceFramePosition, ...]
~~~

**调用方式** `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

**返回值** `tuple[CoreSourceFramePosition, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1841) · [操作约定](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [调用示例](../../../../../../examples/sdk/check-addressed-note-mpe-route.py#L40)

## read_core_source_tick_positions

[EN](../../../../en/sdk/reference/python/archive.md#read_core_source_tick_positions) · [JA](../../../../ja/sdk/reference/python/archive.md#read_core_source_tick_positions) · [ES](../../../../es/sdk/reference/python/archive.md#read_core_source_tick_positions)

**使用场景**　从 WAV 起点将音符候选放到乐曲时间线上。

**可以获得什么**　沿速度变化将音频帧位置转换为约分后的源 Tick。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

依据记录的速度图，将从明确源 Tick 开始的非递减音频帧偏移转换为源 Tick。

~~~python
read_core_source_tick_positions(source: bytes | bytearray, audio_frames: Sequence[int], sample_rate_hz: int, origin_source_tick: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceTickPosition, ...]
~~~

**调用方式** `read_core_source_tick_positions(source, audio_frames, sample_rate_hz, origin_source_tick, max_input_bytes, max_checks)`

**返回值** `tuple[CoreSourceTickPosition, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1880) · [操作约定](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [调用示例](../../../../../../examples/sdk/audio-analysis/analysis.py#L83)

## read_ostfp_document_bytes

[EN](../../../../en/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [JA](../../../../ja/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [ES](../../../../es/sdk/reference/python/archive.md#read_ostfp_document_bytes)

**使用场景**　从包中按原样提取指定乐谱或附属文档。

**可以获得什么**　核对声明路径与摘要后得到目标文档的字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

阅读一个独特地宣布的分数或伴侣,其准确的存储路径和消化。

~~~python
read_ostfp_document_bytes(source: bytes | bytearray, limits: OstfpLimits, path: str) -> OstfpDocumentBytes
~~~

**调用方式** `read_ostfp_document_bytes(source, limits, path)`

**返回值** `OstfpDocumentBytes`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5302) · [操作约定](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L201)

## remove_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#remove_candidate_production_host_extension)

**使用场景**　仅移除项目中指定的宿主扩展。

**可以获得什么**　取得已移除唯一指定扩展的包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

从候选人生产中删除一个独特地识别的主机扩展。

~~~python
remove_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str) -> ByteSequence
~~~

**调用方式** `remove_candidate_production_host_extension(source, expected, limits, namespace, version)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7173) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1729)

## remove_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [JA](../../../../ja/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#remove_ostfp_device_automation_point)

**使用场景**　从设备的阶跃自动化中删除一个点。

**可以获得什么**　核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备从至少有两个点的已保存设备阶跃自动化轨道中删除一个点。

~~~python
remove_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int) -> ByteSequence
~~~

**调用方式** `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7449) · [操作约定](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L65)

## remove_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#remove_ostfp_score_subtitle)

**使用场景**　删除已保存的副标题。

**可以获得什么**　得到已移除副标题字段的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

删除现有 Score 子标题,并将支持的 OSTFP 伴侣重新联系起来。

~~~python
remove_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits) -> ByteSequence
~~~

**调用方式** `remove_ostfp_score_subtitle(source, expected, limits)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6623) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_package_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence)

**使用场景**　更改项目名后，使证据仍关联到更新的 Manifest。

**可以获得什么**　得到更新了包标题及受影响证据绑定的输出。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑候选人宣言标题,并明确重新提交内置的证据。

~~~python
replace_candidate_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**调用方式** `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3910) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_ostfp_tempo_save.py#L23)

## replace_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_production_host_extension)

**使用场景**　将已复核的宿主扩展设置应用到项目。

**可以获得什么**　取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在候选人 OSTFP 中更换一个现有模糊的负担,而无需将分数转移。

~~~python
replace_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**调用方式** `replace_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7139) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1734)

## replace_candidate_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_score_title) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_score_title)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

编辑一个候选人 OSTFP 中的分数标题,并在分散的 metadata rewrite 合同中编辑。

~~~python
replace_candidate_score_title(source: bytes | bytearray, limits: OstfpLimits, title: str)
~~~

**调用方式** `replace_candidate_score_title(source, limits, title)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3981) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/daw-extensions/reopen_shared_ostfp.py#L47)

## replace_draft_package_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence)

**使用场景**　更改项目名后，使证据仍关联到更新的 Manifest。

**可以获得什么**　得到更新了包标题及受影响证据绑定的输出。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑《宣言》标题,并明确重申所有包含的证据。

~~~python
replace_draft_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int) -> dict[str, object]
~~~

**调用方式** `replace_draft_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3891) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_draft_score_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence)

**使用场景**　修改草案项目乐谱的标题或副标题，并保持依赖文档一致。

**可以获得什么**　执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编辑得分标题,拒绝允许的同伴,并重新提交证据。

~~~python
replace_draft_score_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**调用方式** `replace_draft_score_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3920) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_minimal_ostfp_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

生产一个新的最低 OSTFP 与更改的分数标题和匹配的 Manifest 消化。

~~~python
replace_minimal_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**调用方式** `replace_minimal_ostfp_score_title(source, expected, title, limits)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6593) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_device_automation_point)

**使用场景**　编辑设备已保存的一个阶跃自动化点。

**可以获得什么**　核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备修改已保存的设备阶跃自动化轨道上某个现有 Source Tick 的归一化值。

~~~python
replace_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**调用方式** `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7433) · [操作约定](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [调用示例](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L140)

## replace_ostfp_plugin_state

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_plugin_state)

**使用场景**　将编辑后的状态保存到现有插件插槽。

**可以获得什么**　核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备替换 OSTFP 2.0 中专门绑定到一个插槽的原生插件状态。

~~~python
replace_ostfp_plugin_state(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, channel_id: str, device_id: str, plugin_format: Literal['vst3', 'clap', 'au'], plugin_id: str, state: bytes | bytearray) -> ByteSequence
~~~

**调用方式** `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7180) · [操作约定](../../API_REFERENCE.md#replace-saved-plug-in-state) · [调用示例](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L613)

## replace_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_score_subtitle)

**使用场景**　修正已有副标题的文字。

**可以获得什么**　得到已替换目标副标题的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

取代现有 Score 子标题,并重新连接支持的 OSTFP 合作伙伴。

~~~python
replace_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**调用方式** `replace_ostfp_score_subtitle(source, expected, subtitle, limits)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6607) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_score_title) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_score_title)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

在 OSTFP 中取代一个分数标题,同时保留所有声明的本地资产和债券。

~~~python
replace_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**调用方式** `replace_ostfp_score_title(source, expected, title, limits)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6600) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1201)

## replace_ostfp_sidechain_gain

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain)

**使用场景**　保存发送到压缩器等处理器检测输入的静态增益。

**可以获得什么**　核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

暂存对 Production 中一条已保存的侧链连接的静态增益修改。

~~~python
replace_ostfp_sidechain_gain(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, connection_id: str, target_device_id: str, gain_db: float) -> ByteSequence
~~~

**调用方式** `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7383) · [操作约定](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [调用示例](../../../../../../examples/sdk/replay-direct-sidechain-auditions.py#L202)

## set_candidate_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#set_candidate_score_subtitle)

**使用场景**　为独立 6.0 乐谱或受支持的项目包设置副标题。

**可以获得什么**　取得单独的编辑输出，保留原始输入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置一个候选人分数子标题,或者通过提供无来删除它。

~~~python
set_candidate_score_subtitle(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None)
~~~

**调用方式** `set_candidate_score_subtitle(source, limits, subtitle)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3987) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## set_draft_score_subtitle_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence)

**使用场景**　修改草案项目乐谱的标题或副标题，并保持依赖文档一致。

**可以获得什么**　执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

设置一个项目 评分字段,或通过提供 无来删除它。

~~~python
set_draft_score_subtitle_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**调用方式** `set_draft_score_subtitle_and_reissue_evidence(source, limits, subtitle, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3929) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## stage_draft_track_freeze

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_freeze) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_freeze) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_freeze)

**使用场景**　将已验证的渲染保存为冻结音频。

**可以获得什么**　保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

将外部渲染的 PCM WAVE 暂存为冻结草案。宿主负责条件式保存。

~~~python
stage_draft_track_freeze(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**调用方式** `stage_draft_track_freeze(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**返回值** `DraftTrackFreezeStaging`

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L221) · [操作约定](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L74)

## stage_draft_track_rerender

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_rerender) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_rerender) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_rerender)

**使用场景**　将冻结轨道切换到新渲染。

**可以获得什么**　获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

用宿主的新渲染替换一个已保存的冻结，并保留原 WAVE。

~~~python
stage_draft_track_rerender(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**调用方式** `stage_draft_track_rerender(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**返回值** `DraftTrackFreezeStaging`

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L230) · [操作约定](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [调用示例](../../../../../../examples/sdk/track-freeze/check-host.py#L161)

## stage_draft_track_unfreeze

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_unfreeze)

**使用场景**　解冻轨道并保留当前混音设置。

**可以获得什么**　获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

准备移除一条冻结记录，同时保留渲染和全部混音设置。

~~~python
stage_draft_track_unfreeze(source: bytes, limits: OstfpLimits, *, channel_id: str, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeStaging
~~~

**调用方式** `stage_draft_track_unfreeze(source, limits, channel_id=channel_id, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**返回值** `DraftTrackUnfreezeStaging`

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L326) · [操作约定](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L139)

## stage_draft_track_unfreeze_all

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all)

**使用场景**　一次解冻项目中的所有轨道。

**可以获得什么**　检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

验证已保存的全部冻结轨道，在一个候选中清除记录并保留全部渲染素材。

~~~python
stage_draft_track_unfreeze_all(source: bytes, limits: OstfpLimits, *, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeAllStaging
~~~

**调用方式** `stage_draft_track_unfreeze_all(source, limits, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**返回值** `DraftTrackUnfreezeAllStaging`

[声明](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L337) · [操作约定](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [调用示例](../../../../../../examples/sdk/check-frozen-mixed-live.py#L28)

## stage_ostfp_audio_visit_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection)

**使用场景**　让某一遍重复区间使用其他录音或静音。

**可以获得什么**　生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

为带有受支持的 Production 路由和附属文档的 OSTFP 生成有限 Visit 的选择候选。

~~~python
stage_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, comp_id: str | None, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**调用方式** `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, review=review)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L148) · [操作约定](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## stage_ostfp_native_audio_region_crop

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop)

**使用场景**　修改已绑定 WAV 的起始帧与播放帧数。

**可以获得什么**　核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在已审核的 OSTFP 中准备已绑定原生音频区段的源帧裁剪。

~~~python
stage_ostfp_native_audio_region_crop(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, source_start_frame: int, source_frame_count: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**调用方式** `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, review=review)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L125) · [操作约定](../../API_REFERENCE.md#stage-a-native-audio-region-crop)

## stage_ostfp_native_audio_region_move

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move)

**使用场景**　将已绑定的音频区段移到歌曲中的另一位置。

**可以获得什么**　准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

在已审核的 OSTFP 中准备已绑定原生音频区段的时间线移动。

~~~python
stage_ostfp_native_audio_region_move(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, start_tick: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**调用方式** `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, review=review)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L138) · [操作约定](../../API_REFERENCE.md#stage-a-native-audio-region-move)

## transfer_reviewed_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension)

**使用场景**　将已复核的宿主扩展设置应用到项目。

**可以获得什么**　取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [制作](../../../../../OVERVIEW.zh.md#production)

从固定 OSTFP 1.4 来源向候选人申请主机审查的付款负担。

~~~python
transfer_reviewed_production_host_extension(source: bytes | bytearray, expected_source: ArtifactIdentity, target: bytes | bytearray, expected_target: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, reviewed_payload: bytes) -> ByteSequence
~~~

**调用方式** `transfer_reviewed_production_host_extension(source, expected_source, target, expected_target, limits, namespace, version, reviewed_payload)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7155) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1708)

## UnboundOstfpResource

[EN](../../../../en/sdk/reference/python/archive.md#unboundostfpresource) · [JA](../../../../ja/sdk/reference/python/archive.md#unboundostfpresource) · [ES](../../../../es/sdk/reference/python/archive.md#unboundostfpresource)

**使用场景**　根据文档资源 ID 找到包内素材。

**可以获得什么**　按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
UnboundOstfpResource
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L122)

## validate_candidate_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_candidate_audio_model) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_candidate_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_candidate_audio_model)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在候选人 OSTFP 包中报告音频模型的发现。

~~~python
validate_candidate_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**调用方式** `validate_candidate_audio_model(source, limits)`

**返回值** `DraftAudioModelValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3834) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_candidate_audio_take_groups

[EN](../../../../en/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [ES](../../../../es/sdk/reference/python/archive.md#validate_candidate_audio_take_groups)

**使用场景**　播放前发现 take 组或 comp 的引用错误。

**可以获得什么**　可在受支持的 Production 文档中定位归属与选择问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

报告保存了生产音频采集集团对候选人OSTFP包的选择诊断。

~~~python
validate_candidate_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**调用方式** `validate_candidate_audio_take_groups(source, limits, max_checks)`

**返回值** `OstfpAudioTakeGroupValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5383) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1063)

## validate_draft_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_draft_audio_model) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_draft_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_draft_audio_model)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

报告来自本地包阅读器的音频模型发现。

~~~python
validate_draft_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**调用方式** `validate_draft_audio_model(source, limits)`

**返回值** `DraftAudioModelValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3829) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#validate_edition_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#validate_edition_ostfp)

**使用场景**　打开 6.0 项目并查找选段或附属文档的问题。

**可以获得什么**　通过报告定位包内成员及 JSON Pointer。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查绑定成员、Take Group、Generation Context 和 Reproducibility 引用图。

~~~python
validate_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> EditionOstfpValidationReport
~~~

**调用方式** `validate_edition_ostfp(source, limits, external_assets=external_assets)`

**返回值** `EditionOstfpValidationReport`

[声明](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L33) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.py#L385)

## validate_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp)

**使用场景**　向用户说明打开项目失败在哪一步。

**可以获得什么**　结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

运行有限的基线包检查,在一个阶段失败时保留捕获的比特。

~~~python
validate_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpValidationReport
~~~

**调用方式** `validate_ostfp(source, limits)`

**返回值** `OstfpValidationReport`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3694) · [操作约定](../../API_REFERENCE.md#ostfpの段階別validator) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L997)

## validate_ostfp_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_audio_model)

**使用场景**　重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。

**可以获得什么**　可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

该报告支持音频模型为OSTFP 5.4 的发现。

~~~python
validate_ostfp_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**调用方式** `validate_ostfp_audio_model(source, limits)`

**返回值** `DraftAudioModelValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3839) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1011)

## validate_ostfp_audio_take_groups

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups)

**使用场景**　播放前发现 take 组或 comp 的引用错误。

**可以获得什么**　可在受支持的 Production 文档中定位归属与选择问题。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

该报告保存了生产音频采集集团对OSTFP包的选择诊断。

~~~python
validate_ostfp_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**调用方式** `validate_ostfp_audio_take_groups(source, limits, max_checks)`

**返回值** `OstfpAudioTakeGroupValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5376) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L952)

## validate_ostfp_core_resource_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure)

**使用场景**　查找内嵌乐谱中的无效资源声明。

**可以获得什么**　通过目标成员和诊断位置找到需修正的声明。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

报告资源结构的发现,在实际的Manifest Score成员路径。

~~~python
validate_ostfp_core_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpCoreResourceStructureInspection
~~~

**调用方式** `validate_ostfp_core_resource_structure(source, limits)`

**返回值** `OstfpCoreResourceStructureInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3642) · [操作约定](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L955)

## validate_ostfp_manifest_asset_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure)

**使用场景**　读取素材清单与资源绑定前发现写错的条目。

**可以获得什么**　对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告显示资产和强制结构,而不解决声明。

~~~python
validate_ostfp_manifest_asset_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestAssetStructureInspection
~~~

**调用方式** `validate_ostfp_manifest_asset_structure(source, limits)`

**返回值** `OstfpManifestAssetStructureInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3593) · [操作约定](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L960)

## validate_ostfp_manifest_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_manifest_structure)

**使用场景**　单独检查 Manifest 文档。

**可以获得什么**　可区分 Manifest 的结构问题与项目包整体的验证结果。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告限制了Manifest 1.4.0结构,在会员或资源解决之前。

~~~python
validate_ostfp_manifest_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestStructureInspection
~~~

**调用方式** `validate_ostfp_manifest_structure(source, limits)`

**返回值** `OstfpManifestStructureInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3611) · [操作约定](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L961)

## validate_ostfp_resource_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_resource_structure)

**使用场景**　集中检查乐谱和 DSP 文档的资源条目。

**可以获得什么**　按受支持文档分别取得资源结构的问题位置。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

报告基线分数和支持的伴侣资源结构发现。

~~~python
validate_ostfp_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpResourceStructureInspection
~~~

**调用方式** `validate_ostfp_resource_structure(source, limits)`

**返回值** `OstfpResourceStructureInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3660) · [操作约定](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1231)

## write_candidate_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#write_candidate_audio_comp_selection)

**使用场景**　切换下次打开项目时选中的音频 comp。

**可以获得什么**　得到已更新选中项的项目包，切换后的音频合成由播放端处理。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

在 OSTFP 候选人中更改已保存的 Audio Comps 选项。

~~~python
write_candidate_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None, *, retire_render_ids: tuple[str, ...]=(), retirement_history_id: str | None=None) -> ByteSequence
~~~

**调用方式** `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id, retire_render_ids=retire_render_ids, retirement_history_id=retirement_history_id)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6931) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1103)

## write_ostfp_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection)

**使用场景**　切换下次打开项目时选中的音频 comp。

**可以获得什么**　得到已更新选中项的项目包，切换后的音频合成由播放端处理。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production)

更改保存的选项,同时保持 OSTFP 1.4.0 和 Core 5.4.0。

~~~python
write_ostfp_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None) -> ByteSequence
~~~

**调用方式** `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6940) · [操作约定](../../API_REFERENCE.md#保存済みaudio-compの選択) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L960)

## write_ostfp_comp_output_velocities

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities)

**使用场景**　修改已采纳 comp 输出音符的力度。

**可以获得什么**　取得已更新相应输出音符力度的乐谱或项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

准备一个 OSTFP 速度编辑限制到所谓的 Comp 的输出笔记。

~~~python
write_ostfp_comp_output_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange], *, candidate: bool=False) -> ByteSequence
~~~

**调用方式** `write_ostfp_comp_output_velocities(source, expected, limits, max_checks, group_id, comp_id, selected_note_ids, changes, candidate=candidate)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6680) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L285)

## write_ostfp_note_splits

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_note_splits) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_note_splits) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_note_splits)

**使用场景**　分割并保存含素材的 OSTFP 项目内的音符。

**可以获得什么**　先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

![将Pitch 60的持久声音分为相同高度的2个声音。](../../../../../images/api/zh/note-split.svg)

在此独立 Core 示例中，原本在 800～1040 tick 持续发声的音符拆为两个同音高音符，分别占 800～900 和 920～1040 tick。中间的 20 tick 为休止。

准备一个笔记分成一个 OSTFP 1.4 包与可选路由 - 仅生产。

~~~python
write_ostfp_note_splits(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str], *, candidate: bool=False) -> ByteSequence
~~~

**调用方式** `write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, candidate=candidate)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6713) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.py#L151)

## write_ostfp_note_velocities

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_note_velocities)

**使用场景**　调整并保存 OSTFP 项目中的音符力度。

**可以获得什么**　在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

![3 音速的比较。只有兩個選擇的聲音會改變。](../../../../../images/api/zh/velocity.svg)

在这个独立 Core 编辑示例中，第一个音符的力度从 60 改为 70。第二个原本未设置力度，现设为 50。选区外音符的力度保持为 55。

直接写下 Score Note 速度的变化与可选路由 - 仅生产。

~~~python
write_ostfp_note_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, *, track_id: str, clip_id: str, selected_note_ids: list[str], changes: list[DraftVelocityChange], candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None, reviewed_score: ArtifactIdentity | None=None) -> ByteSequence
~~~

**调用方式** `write_ostfp_note_velocities(source, expected, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes, candidate=candidate, external_assets=external_assets, reviewed_score=reviewed_score)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6636) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/tools-editing/host.py#L138)

## write_ostfp_scale_additions

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_scale_additions)

**使用场景**　把已协商的音阶写入歌曲，使其他应用能直接读取。

**可以获得什么**　得到已在选中区间添加音阶的乐谱或受支持的项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

将尺寸添加到 OSTFP 1.4 得分,可选路由 - 仅生产。

~~~python
write_ostfp_scale_additions(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, start_tick: int, end_tick: int, proposal: bytes, *, candidate: bool=False) -> ByteSequence
~~~

**调用方式** `write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, candidate=candidate)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6698) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.py#L126)

## write_ostfp_velocity_batch

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_velocity_batch)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [Core](../../../../../OVERVIEW.zh.md#core)

准备一个基线或候选 OSTFP 输出,以便多次直接剪辑编辑。

~~~python
write_ostfp_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, edits: Sequence[DraftClipVelocityEdit], *, candidate: bool=False) -> ByteSequence
~~~

**调用方式** `write_ostfp_velocity_batch(source, expected, limits, edits, candidate=candidate)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6665) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L368)
