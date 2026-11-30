<a id="ostfp-14のproduction添付資料"></a>
# OSTFP 1.4 的制作附件

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-production-attachment.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/ostfp-production-attachment.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-production-attachment.md) [![简体中文](../../../../images/nav/lang-zh.svg)](ostfp-production-attachment.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/ostfp-production-attachment.md)



例如,在不包含设备或音频区域的Production Session 0.7.0中收集附件,并在Score编辑后提取相同资产。生产的 `assets` 我将添加下一个声明。如下 `sha256` 為 `asset.bin` 将真正的SHA-256插入。

```json
{"id":"memo","purpose":"other","uri":"asset.bin","sha256":"<asset.binのSHA-256>"}
```

宣言的 `assets` 同一 SHA-256 的本地成员 `asset.bin` 资产 ID `asset` 登记了,`bindings` 添加下一个项目。

```json
{"documentPath":"production.json","resourceKind":"productionAsset","resourceId":"memo","assetId":"asset"}
```

重新阅读 Score 编辑的保存候选人,在 TypeScript 中 `resolveResource("production.json", "productionAsset", "memo")`在Python `resolve_resource("production.json", "productionAsset", "memo")` 您可以获得原始资产。生产的评分参考和Manifest的文件黑客将更新,附件的声明,条约,会员工作将保持。

如果要保持WAV,则要使用Production和Manifest。 `audioSource` 以生产宣言为准。 `mediaType`、`sampleRateHz`、`frameCount`、`audioChannels` 添加它。例如,如果48kHz的单音1框,则媒体类型 `audio/wav`其余的值分别为48000、1。空音或样品率0不能宣布。在保存之前的测试中,声音不会被解码。如果您要从正常音频区域引用,请指定Track 或 Audio Track 频道,并使用此示例中的 1 个框 `sourceStartFrame: 0` 和 `sourceFrameCount: 1` 我要指定。配置的Tick和Asset中的框架是独立的坐标。如果你有一个尚未招聘的录音候选人,请调整区域,并将其列入相同频道的音频Take Group。到集团 `comps: []` 和 `activeCompId: null` 设置后,您可以在此保存路径中保持候选人。如果您已经招募了候选人,请选择整个组的单个Comp区,与前候选人相同设置的单个ID的输出区,`outputMode: "regions"` 我准备好了。在多个区域中,您只会放出所选择的源范围,并释放无声区域。在线形交叉板上,将整个宣布的窗口的右侧输出重定为,并将其长度指定为左侧和右侧的交叉板。选择的Comp ID `activeCompId` 放置在,候选人保持模块,选择输出将解除模块。与此同时,WAV的候选人与WAV的候选人不同。 `audioSource` 使用宣言和本地束缚。此配置可通过 Take Group Validator 进行音频测试。Score 编辑保存后,候选人和排序的输出都分别 `productionAsset` 可以从束缚中获取。存储处理不会重生现有列表。如果一个有限Visit 单独无声,则声音Take Group `visitSelections` 為 `{"performancePlanId":"linear","visitId":"first","compId":null}` 添加它。例如,如果没有指定另一个Visit播放相同范围的Visit,则 `activeCompId` 它将被使用。通过有限Performance Plan 的输入检查的Score 将保持这些Visit 单选项,即使在备忘录分配保存后。Visit Part 与旧Track 的时间相匹配 `playingRole` 如果你想参加比赛,那就是党。 `replacesDirectionIds` 请指定该指南的ID。跟踪的 `pitchRange` 即使保持,分布的笔记的皮奇仍然是原始的。同样,在 improvisation 的 explicitScale `{"tonic":{"step":"D","alter":-1},"intervals":[0,2,7]}` 即使指定,也不能在分割中将原始 pitch 修复到音层。使用歌曲的音层。 `songScale` 是的 `song.scale` 我需要澄清。 `effectiveKeyScale` 请参见Direction有效期间的关键。使用Harmony Scale时刻 `{"type":"harmonyScales","scaleIds":["late","early"]}` 如同指定。哪个 Scale 已有效,而不是按下序列,取决于 Scale 的 Tick 区域。Scale 是 Notes `n2` 直接指示,分配。 `n2.split` 如果有更多的话,继续前进。 `n2.split` 将被添加。直播选择 `{"mode":"weighted","candidates":[{"compId":"comp","weight":2}]}` 如果使用,`comp` 它必须在当前的团体中存在。一方面,`takeSelectionHistory` 因此,您可以将已删除的Comp ID作为过去的记录留下。该集团的Tick范围交叉Score。 `sectionId` 可以指定。出生候选人 `parentTakeId` 指的是同一组的Take。`ratings[].score` 以 0 到 1 记录。Core 5.4.0 的 Chord 会检查并保持单一的 ID、Tick 区域、标签、指定路径、半音间隔、基于声音。指 Chord 的 Scale 对象 ID 保持。Core 5.4.0 扩展指南检查并保持点的at 或 start 和 duration 区域,以及名称空间的参数。数据中的单独参考不被解释或转换,在单独的工具方面判断分配后应用。


重新打开时保存的设备列按 channel.deviceIds 顺序获取。可以返回 enabled、bypass、plugin 描述器、onUnavailable 和状态资产的解决状态,并仅以原始资产获得已解决的本地资产。这是存储时间的值,自动化应用后的状态将单独评估。TypeScript 使用 project.inspectProductionDeviceChain(channelId),Python 使用 project.inspect_production_device_chain(channel_id)。
