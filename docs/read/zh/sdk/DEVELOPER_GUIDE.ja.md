<a id="ostf-sdk-開発者マニュアル"></a>
# SDK 开发者手册

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/DEVELOPER_GUIDE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/DEVELOPER_GUIDE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/DEVELOPER_GUIDE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](DEVELOPER_GUIDE.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/DEVELOPER_GUIDE.ja.md)



[读取提前进入的辅音](../../../guides/zh/score.md#phoneme-window) · [读取所选唱段的音符和歌词](../../../guides/zh/score.md#lyric-window)

[按应用用途选择 SDK，并运行 C++ 和 Rust 示例](../../../OVERVIEW.zh.md#choose-sdk)

SDK 0.5.0 支持在同一首歌的每次 Visit 中，选择让一条轨道播放指定录次或休止。[让伴奏在第二次演奏时休止](../../../guides/zh/score.md#visit-parts)

单个分数编辑屏幕上使用 Source Tick 和 Performance Tick 播放,包括重复。只有第二次可以用不同的Comp用两种语言尝试例子。 [图与程序](../../../guides/zh/score.md#visit-note-window)

[图解 API 参考](../../../../sdk/reference/README.zh.md)

[在 SDK 0.5.0 中尝试笔记区间搜索](../../../guides/zh/score.md#note-window) · [API 的引用和回归值](API_REFERENCE.md#read-a-lite-note-window)

如果您将分布式版本集成到新应用程序中,[图像与安装程序](../../../guides/zh/start.md)又是[使用Codex和Claude Code](../../../guides/zh/build.md)可以从开始。

[代码和字符串交付](../../../guides/zh/score.md) · [合作与创造](../../../guides/zh/sessions.md) · [音频处理部分介绍](../../../guides/zh/audio.md)

[MIDI](../../../guides/zh/score.md#midi-messages) · [JavaScript](../../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../../examples/sdk/score-expression/read-midi.py)

<a id="分散生成再現性のある新規プロジェクトを開く"></a>
## 開發分散、生產、再生性新項目

[只使用标准图书馆。](../../../../examples/sdk/full_companions.py)以 `python examples/sdk/full_companions.py exercise.ostfp` 以执行。指定未使用的输出名称。存储原始音乐状态的Snapshot ZIP,由生成背景和播放性文档共享。各文档的相同资源ID `base` 因此,也指定了参考文件的路径和类型。

```python
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=16)
project = open_project(Path("exercise.ostfp").read_bytes(), limits)
snapshot = project.resolve_resource("generation.json", "generationResource", "base")
assert open_project(snapshot.copy_bytes(), limits).score.original.copy_bytes() == project.score.original.copy_bytes()
```

上一篇 ZIP `ostf-validate --auto exercise.ostfp` 运行后,将生成SnapShot的实际工作与所有者的其他资源相结合,并检查重复性文档的参考图。如果Snapshot的Score 被替换为另一个歌曲,则外部的所有 SHA-256 都会重新计算。 `generation.json` 是的 `/contexts/0/projectResourceId` 返回诊断。

TypeScript 相同的输入 `openProject` 和 `resolveResource("generation.json", "generationResource", "base")` 使用。上面的例子确保原始Score字符相匹配。音源的执行、会议权限转让、生成候选人招聘,需要各自相应操作。

<a id="単体スコアとプロジェクトを同じ入口で開く"></a>
## 单个分数和项目在同一门口打开

DAW、Web应用程序和转换器接收的工作交付。從回歸價值獲得曲名,`original` 可以从入口中恢复相同的工作。在解决资产时,保持OSTFP的操作。例如,输入量为 2 MB,部署总量为 2 MB,会员数量为 100 个。

```typescript
import { openProject } from "ostf-sdk-development";
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
const opened = await openProject(inputBytes, limits);
const title = ("score" in opened ? opened.score : opened).title;
const savedBytes = opened.original.copyBytes();
```

```python
from ostf_sdk import OstfpInspection, OstfpLimits, open_project
limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=100)
opened = open_project(input_bytes, limits)
title = (opened.score if isinstance(opened, OstfpInspection) else opened).title
saved_bytes = opened.original.copy_bytes()
```

<a id="自作スコアを新規プロジェクトとして保存する"></a>
## 将自己创建的分数保存为新项目

[空中6.0分](../../../../examples/sdk/empty-score.ostf)960 PPQ、120 BPM、4/4 可用于新项目,无笔记和资产。上面的例子 `limits` 我读了这份文件。 `scoreBytes` 又是 `score_bytes` 使用,指定主持人管理的项目ID和显示名称。

```typescript
import { packageScore } from "ostf-sdk-development";
import { writeFile } from "node:fs/promises";
const project = await packageScore(scoreBytes, limits, "song-001", "最初の曲");
await writeFile("song-001.ostfp", project.original.copyBytes(), { flag: "wx" });
```

```python
from ostf_sdk import package_score
project = package_score(score_bytes, limits, "song-001", "最初の曲")
with open("song-001.ostfp", "xb") as destination:
    destination.write(project.original.copy_bytes())
```

宣言的标题由召唤方指定,存储的Score的标题和完整字符将保持原始。5.4 也可以使用相同的步骤。保存包含额外资产的现有项目时,使用整个项目的管理器。

<a id="portable-dspでステレオ音声を遅延させる"></a>
## Portable DSP 延迟钢音

样品OSTFP `inspectOstfp` 又是 `inspect_ostfp` 打开了。对于主持人提供的48kHz的斯特里奥输入,图表将振宽倍,延迟2个框。下一个Python例子处理一个框的输入和两个框的图标。[入口项目](../../../../examples/sdk/serial-delay.ostfp)・[图表的定义](../../../../examples/sdk/serial-delay.dsp.json)

```python
import struct
options = dict(sampleRateHz=48000, channels=2, includeTail=True,
               maxFrames=3, maxNodeSamples=12, maxDelaySamples=4)
result = render_portable_dsp_serial(project, "delayed-inversion", struct.pack("<2d", 1, -0.5), options)
if result["status"] == "complete":
    print(struct.unpack("<6d", result["output"].copy_bytes()))  # (0, 0, 0, 0, -2, 1)
```

在 TypeScript 中 `await renderPortableDspSerial(project, "delayed-inversion", inputF64le, options)` 使用。输入和输出是小印第安人,保持框架内的频道顺序。样品 `compensationFrames` 因此,当主持人放置在歌曲中时,从生力框的位置取出1。当不限值出现时 `failure` 其位置和 `completedFrames` 要确认。

<a id="保存したjsonをバイト単位と値単位で比較する"></a>
## 将保存的 JSON 与值单位进行比较

将标准文件部署并构建 TypeScript 后,从存储库的路径运行下列一个。

```text
node examples/sdk/observe_equality.mjs
python examples/sdk/observe_equality.py
```

固定例09 的 2 個檔案表示 JSON 相同的值,而存储字符在 25 位元和 36 位元不同。例如 `different-stored-bytes` 评估,并在标准输出中提交4个观察文件。最后的 `unmet` 但是,在这个实验中,前三件事物是作者保存的。 `not-run` 是的。原来的OSTFP可以继续参见。将其纳入主机时,将其交给实体观察员和平台,并将其与结果附加的旧文件SHA-256与目标项目相匹配。[可用的比较和上限](API_REFERENCE.md#record-a-packaged-equality-observation)

<a id="expressionのカーブを曲の時計で読む"></a>
## 用歌曲的手表阅读表达式。

固定例子03 `inspectOstfp` 又是 `inspect_ostfp` 打开,从曲线上寻求15、360 Source Tick的能量。读取的最高限度是列入此列的3点。

```ts
const sample = await sampleExpressionSourceLane(project, "energy.main", 15360, 3);
console.log(sample.value, sample.unit); // 0.5 normalized
```

```python
sample = sample_expression_source_lane(project, "energy.main", 15360, 3)
print(sample["value"], sample["unit"])  # 0.5 normalized
```

这个值是从雷恩的角度计算的。64 分钟笔记等音价不需要转换,如果您在Clip中输入位置,则先将其修复到Score上方的位置。终端 61,440 没有值,而Score 的初始笔记中将留下作者保存的速度 80。用来计算的版本是回报值。 `archiveIdentity` 和 `expressionSha256` 可以合并。[样品和边界例子](../../../../sdk/fixtures/expression-source-lanes.json)

<a id="expressionの値をノートのベロシティへ写す"></a>
### 将表达值写入笔记中的速度。

固定例子03 `velocity.main` 它将旋转的能量为 0.25 在 40 至 120 中。下面的例子是主持人确认本输入笔记的限制,并允许60个提议后使用。真正的主持人使用在评论期间保留的直播器。

```ts
const permits = request => request.archiveSha256 === reviewedArchiveSha256 &&
  request.trackId === "lite.melody" && request.clipId === "lite.clip.1" &&
  request.noteId === "lite.note.1.1" && request.atTick === 0 && request.velocity === 60;
const { report } = await interpretExpressionVelocity(project, "velocity.main", "measured.1", 3, permits);
console.log(report.evaluations[0].value); // 60
```

Python 同樣的評論。 `interpret_expression_velocity(project, "velocity.main", "measured.1", 3, permits)` 交给我。竞争例是Interpretation ID。 `velocity.conflict`将总点数列为4个。相同的两条线具有不同的值,结果是 `priority-tie`是的。在任何计算后,Score的存储值为80,主机在招聘前重新确认输入的清晰度。[执行案例](../../../../sdk/fixtures/expression-velocity.json)

<a id="編集前後のスナップショットから提案を作る"></a>
## 编辑前的SnapShot后创建建议

编辑前和编辑后提供固定 5.4 OSTFP。使用相同的项目ID,并将所需的文件和资产包装在一起。如果你想从包括历史的父母项目开始,首先 `projectOstfpMusicalSnapshot`／`project_ostfp_musical_snapshot` 创建音乐Snapshot。

符合固定例08 的输入例允许更改Score的曲名和重定向ID,并保护时间线、文本和轨道。入口例子 `origin` 是的 `authored-fixture` 是的。用户提出的建议 `user-authored` 我要指定。[入口例子](../../../../examples/sdk/score-proposal-intent.json)

```js
const intent = await readFile("examples/sdk/score-proposal-intent.json");
const proposal = await makeEfficientProposal(beforeBytes, afterBytes, intent, {
  ...zipLimits, maxInventoryBytes: 10000, maxRecordBytes: 30000,
  maxProposalBytes: 10000, maxMessageBytes: 30000
});
const message = proposal.original.copyBytes();
```

```python
intent = Path("examples/sdk/score-proposal-intent.json").read_bytes()
proposal = make_efficient_proposal(before_bytes, after_bytes, intent, zip_limits,
                                   max_inventory_bytes=10000, max_record_bytes=30000,
                                   max_proposal_bytes=10000, max_message_bytes=30000)
message = proposal.original.copy_bytes()
```

接收者将发送一封信和两份目录。TypeScript 中的每个目录 `baseInventory.original`・`resultInventory.original`在Python `base_inventory.original`・`result_inventory.original` 您可以从转让工作中获得工作。接收者可以重新使用持有目录的标识符,并要求缺乏资产。公开的API 会在提议创建时返回诊断,如果发现非声明的变化或保护值的变化。

<a id="テンポが変わる区間を秒数上限と比較する"></a>
## 速度的变化区域与秒数的最高限度进行比较。

使用 Source Tick 在 磁盘上的区域。请输入候选人Score的原件和您选择的JSON报价的原件。在下面的例子中,从480 Tick 到960 Tick 点选择。第一個 480 Tick 的時間為 0.48 秒,其餘的時間為 0.24 秒,所以最高限度為 0.72 秒。[使用的Score](../../../../examples/sdk/decimal-clocks.candidate.ostf)

```js
const offer = new TextEncoder().encode('{"maxDurationSeconds":0.72}');
const status = compareCandidateSourceDurationLimit(scoreBytes, offer, 50000, { startTick: 480, durationTicks: 960 });
```

```python
status = compare_candidate_source_duration_limit(score_bytes, b'{"maxDurationSeconds":0.72}', 50000,
                                                 start_tick=480, duration_ticks=960)
```

在同一曲的演奏顺序下, `compareDraftVisitDurationLimit`／`compare_draft_visit_duration_limit` 使用,指定计划ID和Visit ID。例子 `reversed` 计划从快速B区开始,所以从游戏开始480 Tick是0.24秒。

<a id="音声素材の末尾から03秒を選ぶ"></a>
## 在音频资产的结尾中选择 0.3 秒

固定例子 `04-portable-dsp.ostfp` 转换为候选版,生产。 `source-audio` 音量为48,000 Hz,48,000 框。从33600个框架到最后将有14400个框架。无论资产设置的轨道的速度如何,资产在自己的手表上只有0.3秒。

```js
const draft = await migrateOstfpToNativeDraft(originalBytes, limits);
const candidate = await migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
const offer = new TextEncoder().encode('{"maxDurationSeconds":0.3}');
const result = await compareCandidateFrameDurationLimit(candidate.output.copyBytes(), limits, offer, 1000,
  { assetId: "source-audio", startFrame: 33600, frameCount: 14400 });
```

```python
draft = migrate_ostfp_to_native_draft(original_bytes, limits)
candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
result = compare_candidate_frame_duration_limit(
    candidate.output.copy_bytes(), limits, b'{"maxDurationSeconds":0.3}', 1000,
    asset_id="source-audio", start_frame=33600, frame_count=14400)
```

两者的结果是 `within-limit` 是的。上限的原始 `0.299999999999999999` 要替换。 `incompatible` 会是。您所提供的 ID 是 Production 文档中的 Asset ID。Manifest 侧的同包文件的 ID 是另一个参考。[在两种语言中使用的输入和预期值](../../../../sdk/fixtures/source-frame-limits.json)

<a id="ostfp全体を転送する目録を作る"></a>
## 创建整个 OSTFP 传输的目录

阅读固定 5.4 包,并获得每个成员的路径,长度,SHA-256。生成史和原始音频也包括在传输对象中。固定例子 `04-portable-dsp.ostfp` 因此,8个成员和2个资产的束缚将被结合起来。

```js
const { project, inventory } = await makeFullProjectInventory(packageBytes, limits, 100000, 300000);
const record = inventory.original.copyBytes(); // 送信するBoundInventory
const score = project.readMember(project.scorePath); // 要求に応じて渡す原本
```

```python
result = make_full_project_inventory(package_bytes, limits, 100000, 300000)
record = result.inventory.original.copy_bytes()
score = result.project.read_member(result.project.score_path)
```

最后两项论点分别是记录本和Base64等传输记录的最大比特数量。后来,当你提到目录时, `inventory.inventoryIdentity`／`inventory.inventory_identity` 我用它。原来ZIP的标识 `project.original.identify()` 你可以得到。如果引用未解决或有未知的必备文件,解决原因后重新创建。

<a id="音楽スナップショットを編集の起点にする"></a>
## 音乐SnapShot将成为编辑的起点

固定例子10 `contexts/base.ostfp` 它是一个独立的OSTFP,包括Score、Production、Expression、DSP和两个资产。在下面的例子中,您将阅读合并的原始ZIP,并将其所有成员列为编辑的起点。

```js
const source = project.readMember("contexts/base.ostfp").copyBytes();
const snapshot = await makeMusicalSnapshotInventory(source, limits, 100000, 300000);
const host = new EfficientCommitHost(snapshot.inventory, 32);
```

```python
source = project.read_member("contexts/base.ostfp").copy_bytes()
snapshot = make_musical_snapshot_inventory(source, limits, 100000, 300000)
host = EfficientCommitHost(snapshot.inventory, 32)
```

例如10的父母项目有生成历史,所以父母的ZIP将交给这个函数。 `SDK.UNSUPPORTED_FORMAT` 会是。

如果你从父母的现状开始编辑,先投影父母。以前保存的生成背景和目前的播放状态可以分开处理。

```js
const result = await projectOstfpMusicalSnapshot(parentBytes, limits);
const { inventory } = await makeMusicalSnapshotInventory(result.snapshot.original.copyBytes(), limits, 100000, 300000);
```

```python
result = project_ostfp_musical_snapshot(parent_bytes, limits)
inventory = make_musical_snapshot_inventory(result.snapshot.original.copy_bytes(), limits, 100000, 300000).inventory
```

除了投影之外的路线 `omittedMemberPaths`／`omitted_member_paths` 我可以检查一下。前ZIP `result.original` 我留在。在里波迪特里的路线上 `node examples/sdk/musical_snapshot.mjs` 运行时,您可以查看固定例子10的父母,生成的ZIP和编辑使用的目录中的三个标识符。[运行样品](../../../../examples/sdk/musical_snapshot.mjs)

<a id="許可した素材の一部を返す"></a>
## 返回允许的资产的一部分

主持人首先决定需要资产的用户可以阅读的范围。如下 `allowedBlobs` 和 `allowed_blobs` 该词典仅包含允许该客户共享的资产。SDK 保持完整资产的值 `ByteSequence` 我将保存。

```js
const reply = await readBlobRange(requestBytes, "reply-1",
  request => allowedBlobs.get(request.blob.sha256) ?? null,
  { maxBlobBytes: 1048576, maxChunkBytes: 4096, maxMessageBytes: 8192 });
```

```python
reply = read_blob_range(request_bytes, "reply-1",
    lambda request: allowed_blobs.get(request.blob.sha256),
    max_blob_bytes=1048576, max_chunk_bytes=4096, max_message_bytes=8192)
```

答案包含所需区域的字符串和其黑客。在固定例子08中,从746位Score返回前160位。SDK在复制选区之前将其与SHA-256相匹配。

<a id="生成入力を選び同じファイルで再開する"></a>
## 选择创建输入,并将其重新启动到相同的文件中

一旦候选人收到OSTFP,他们将发送在Manifest中选择的生成背景的ID。将您第一次获得的完整 ZIP 识别存储在创建工作记录中,您可以在重新启动时检测到文件的更换。

```js
const input = await inspectCandidateGenerationInput(packageBytes, limits, contextId);
const resumed = await inspectCandidateGenerationInput(reopenedBytes, limits, contextId, input.archiveIdentity);
```

```python
input_view = inspect_candidate_generation_input(package_bytes, limits, context_id)
resumed = inspect_candidate_generation_input(reopened_bytes, limits, context_id, input_view.archive_identity)
```

成功的时候 `resumed.context` 您可以从中获取合并的文件工作。原始OSTFP可能包含历史。向外部服务提供的范围由应用程序单独选择。

<a id="保存された代替音源の申告を表示する"></a>
## 显示存储的替代音源声明

5.4 以便显示作者对替代音源的声明,`inspectOstfp` 返回了。 `storedRenderers.alternatives` 我用它。Python 的 `stored_renderers.alternatives` 但是,各元素 `relationship` 和 `basis` 同等值的入口。例如, `approximation` 和 `author-declaration` 可以表示为“作者接近和声明”。实际上,该地区正在重建。 `savedRegionIds`在Python `saved_region_ids`)我会确认。

<a id="未知の拡張を含む同梱文書を取り出す"></a>
## 包含未知扩展的同包文件

主持人收到OSTFP的字符串和下载上限,Manifest `documents[].path` 我要指定。下一个例子是 `expression.json` 已宣布的包装。返回的字符串包含原始修改、空白和未知扩展。

```js
const result = await readOstfpDocumentBytes(packageBytes, limits, "expression.json");
const expressionBytes = result.member.copyBytes();
```

```python
result = read_ostfp_document_bytes(package_bytes, limits, "expression.json")
expression_bytes = result.member.copy_bytes()
```

当您更改和保存 Score 时,请确保扩展中的参考也遵循编辑。只读到宣言和哈希一致的文件,依赖关系的确认不会完成。[火灾与诊断](API_REFERENCE.md#read-a-declared-ostfp-document)

此处汇集能力查询、离线 DSP 及独立宿主测试命令。 [第三方接入与验收](../docs/SDK_ADOPTION.md)

<a id="sdkの対応機能を取得する"></a>
## SDK的功能可用。

如果您已获得分配考试结果,`verification.json` 是的 `implementationProfiles` 打开记录的每一个 JSON,在启动 SDK 之前,您可以阅读该建筑的声明。標準側的Score Manifest版是候選人目錄的版本 `wireVersions` 我可以检查一下。[配件的相应方式](../docs/RELEASE_POLICY.ja.md)

通过联系您安装的SDK,您可以获得其实施的ID、版本、相应转换方向以及输入限制。下一个例子是针对单一Lite和Core相互转换的主机。

```js
import { describeCapabilities, inspectImplementationProfile } from "ostf-sdk-development";
const profile = inspectImplementationProfile(describeCapabilities(), 16384);
const offer = profile.offers.find(item => item.id === "standalone-lite");
for (const claim of profile.claims.filter(item => offer?.claimIds.includes(item.id))) {
  console.log(claim.featureIds, claim.limitations);
}
```

```python
from ostf_sdk import describe_capabilities, inspect_implementation_profile
profile = inspect_implementation_profile(describe_capabilities(), 16384)
offer = next(item for item in profile["offers"] if item["id"] == "standalone-lite")
for claim in profile["claims"]:
    if claim["id"] in offer["claimIds"]:
        print(claim["featureIds"], claim["limitations"])
```

在严格的缩写中,实际数据可以确定是否可以重新部署并重复原来的Score内容。主持人在转换时将输入和输出比特事件的最高数量交付,而非对象的Score则可在转换报告中获取损失。[SDK API](API_REFERENCE.md)

相同的照片 `serial-dsp` 選擇,您可以獲得相容的 Portable DSP 版本和直行基因及整數延遲限制。上面的两种语言 `standalone-lite` 以 `serial-dsp` 请取代它。主持人是 `org.ostf.sdk.serial-gain-delay.v1` 如果您能理解,请将输入图、样品率和泡沫的顶限合并,并查看排序API的结果。以普通的选择返回。 `unknown` 只有在宣言中,才无法确定是否满足要求。[雷达的例子](../../../../examples/sdk/serial-delay.dsp.json)

<a id="複数のofferから選ぶ"></a>
### 从多种报价中选择

在存储路线上执行下列例子时,宣布固定Lite的缩小,并可用依赖关系。 `local-converter` 我选择了。例如,个人资料是用来解释的。在实用操作中,请提交您从使用前收到的个人资料的字符串。[使用的样品](../../../../examples/sdk/implementation-offers.json)

```python
from pathlib import Path
from ostf_sdk import select_offer

profile = Path("examples/sdk/implementation-offers.json").read_bytes()
request = {"requirements": [{"module": "lite", "family": "OSTF-Lite", "version": "1.0.0",
                             "action": "convert", "featureIds": ["lite.collapse"]}]}
result = select_offer(profile, 16384, request)
print(result["selectedOfferId"])
for assessment in result["assessments"]:
    print(assessment["offerId"], assessment["status"], assessment["findings"])
```

在此例子中,只宣布展现的状态。 `unknown`外部发动机不存在。 `unavailable` 会是。如果所有候选人的一部分要求未得到解决,结果将 `selectedOfferId` 是的 `None` 是的。原来的声明是结果。 `original` 可以从那里得到。

<a id="core-を読み原本を別ファイルへ保存する"></a>
## 阅读 Core 并将原件保存到另一个文件中

在路由器上部署标准版本,如果是TypeScript [SDK README](README.md) 使用建造程序。在存储路径中,选择使用的语言命令。

```powershell
node examples/sdk/preserve_core.mjs reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-ts.ostf
python examples/sdk/preserve_core.py reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-py.ostf
```

样品不会上传现有输出,并且在成功时显示曲名、版本和PPQ。如果需要原始 SHA-256 或长度 `original.identify()` 我用它。例如,16 MiB的上限是SDK的测试上限。在应用程序中,请限制拥有 I/O 的主机侧的下载量。

<a id="lite-100から候補coreへ楽曲を渡す"></a>
## Lite 1.0.0 将歌曲交给候选人 Core

没有编码的酒吧。 `null` 要指定。例如, `{"name":"A","bars":4,"chords":["C","G",null,null]}` 不会在最后2bar上创建代码事件。四个元素可以得到严格返回Lite。如果没有代码在所有条形,则正常输出。 `chords` 自己被忽略了。[使用入境考试。](../../../../sdk/fixtures/lite-collapse-cases.json)

保持 Lite 文件,以固定 Core 5.4.0 的扩展,转移到草案,并顺序呼吁创建候选 Core。下面是您在Python中阅读的Lite文件的转换例子。

```python
from pathlib import Path
from ostf_sdk import (
    convert_core_to_lite, convert_lite_to_core, migrate_core_to_native_draft,
    migrate_draft_core_to_candidate, project_candidate_core_to_baseline,
)

source = Path("reference/ostf-5.4.0/examples/01-song.ostfl.json").read_bytes()
limit = 100_000
fixed = convert_lite_to_core(source, limit, limit, 1000)
draft = migrate_core_to_native_draft(fixed.output.copy_bytes(), limit)
candidate = migrate_draft_core_to_candidate(draft.output.copy_bytes(), limit)
projected = project_candidate_core_to_baseline(candidate.output.copy_bytes(), limit)
lite = convert_core_to_lite(projected.output.copy_bytes(), limit, limit, 1000)
expanded = convert_lite_to_core(lite.output.copy_bytes(), limit, limit, 1000)
assert fixed.original.copy_bytes() == source
assert fixed.output.copy_bytes() == projected.output.copy_bytes() == expanded.output.copy_bytes()
```

按 TypeScript 顺序 `convertLiteToCore`、`migrateCoreToNativeDraft`、`migrateDraftCoreToCandidate`、`projectCandidateCoreToBaseline`、`convertCoreToLite` 以 `await` 是的。Lite 侧的限制是输入字符数、输出字符数、事件数量顺序。回到固定核心后,如果严格的Lite转换被拒绝,则将诊断返回呼叫源并保持原始Score。

<a id="呼び出し側で扱う結果"></a>
## 接到呼叫方的结果。

Core 获取结果可在 UI 中显示曲名或 PPQ。错误是 TypeScript 的。 `SdkError.diagnostic.code`与Python `SdkError.diagnostic.code` 用在分裂中。`SDK.RESOURCE_LIMIT` 它的尺寸和深度,`SDK.UNSUPPORTED_FORMAT` 它包含版本和不适用的存储方式。即使在测试失败时,主持人保持的输入工作也不会改变。

对于STFP。 `inspectOstfpPrefix` / `inspect_ostfp_prefix` 我用它。结果是斯科普。 `local-header-prefix` 是的。Manifest 和明确的 Asset 连接测试使用下列包 API。

在 DAW 和插件中,分析和 I/O 在非实时方面进行,并将输入尺寸限制和输出位置的决定放在主机上。保存操作的原始 `ByteSequence` 使用,在未来的编辑处理后处理新的原文。

[API 和诊断列表](API_REFERENCE.md) · [OSTF Tools 相互操作草案](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<a id="ostfpを検査し原本を保存する"></a>
## 检查 OSTFP 并保存原件

```powershell
node examples/sdk/inspect_ostfp.mjs reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-ts.ostfp score-ts.ostf
python examples/sdk/inspect_ostfp.py reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-py.ostfp score-py.ostf
```

输出限于新文件。指定最后一个输出点时,仅投影Score,并显示错过的文件成员。SDK 的 `readMember` 我将送给Manifest的会员护照。对资产的看法 `resolveResource` 在文件中指定护照、类型、ID。Python 是一個Snake Case。主持人不使用ZIP内部的名称作为输出,请在主持人方面也应用阅读的顶限。

| 变更点(未执行的确认案例) | 期待的结果 |
|---|---|
| 只在中央目录中更改CRC。 | 与本地主持人相遇失败 |
| 同名单上的另一个字符 `Assets/x.wav` 和 `assets/x.wav` 登记 | 小字符的冲突失败 |
| 定义会员和CRC是有效的,但只有Manifest的资产SHA-256不一致。 | `SDK.INVALID_MANIFEST` |
| 连接现有资产中不存在的文件中的资源ID | `SDK.INVALID_MANIFEST` |
| 保持有效的附加不透明的辅助文件 | 可以获取原件和目标成员,护照在不透明文件列表中。 |
| 歌曲的主要 lyrics 将文档ID变成未定义ID | Scoped Validator 可用 `SDK.UNRESOLVED_RESOURCE` 返回 |

<a id="m1-の確認ケース実行前の期待値"></a>
## M1 确认案例(执行前预期值)

| 入口 | 期待的价值 |
|---|---|
| 固定版 `examples/02-expanded-song.ostf` | 曲名 `A path into the chorus`PPQ 960,保存的字符串与输入相同 |
| 同一文件后立即添加更改 | 歌曲信息相同。存储的字符串中将留下添加的修改。 |
| 相同的对象 `"title"` 和 `"ti\u0074le"` 宣告 | `SDK.DUPLICATE_KEY` |
| `ppq` 以 `960.00000000000001` 替换 | `SDK.NUMBER_RANGE` |
| `version` 以 `6.0.0` 替换 | `SDK.UNSUPPORTED_FORMAT` |
| 固定版 `examples/03-musical-expression.ostfp` | 首先是2个记录的测试。结果无法判断Manifest和Acts的完整性。 |
| 首先的 `mimetype` 将其替换为压缩方式8 | `SDK.INVALID_PACKAGE_HEADER` |

<a id="データディスクリプタの確認用入力未実行"></a>
## 数据显示器的验证输入(未运行)

下面的例子是创建一个小OSTFP,存储在无缝输出。ZIP64 选项将Score 会员的本地大小表达和显示器为 64 位。这个例子是由会员单位ZIP64创建的。

~~~powershell
python examples/sdk/author_ostfp_descriptor.py descriptor32.ostfp
python examples/sdk/author_ostfp_descriptor.py --zip64-member descriptor64.ostfp
~~~

在现有inspect_ostfp 样本中,我们预计两张输入的Score 将保持相同的内容,并且每个副本都保留了原始 ZIP 的所有字符。在另一个验证案例中,没有签名的32位磁盘分为12位,64位是20位,CRC与签名值相匹配。如果您的尺寸和CRC与中央目录不一致,则将期待 SDK.INVALID_PACKAGE_HEADER。

<a id="manifestと既知の補助文書の確認例未実行"></a>
## Manifest 和已知辅助文件的确认例(未执行)

固定 5.4.0 的 Lite 样品可以作为与现有 Score 独立的辅助文件存储。

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --lite-supplement reference/ostf-5.4.0/examples/01-song.ostfl.json lite-supplement.ostfp
~~~

预期值是Manifest和Lite的标识符一致,source.ostfl.json在不透明文档列表中出现,并且读取的会员输入相同的字符串。如果将附加输入替换为 02-expanded-song.ostf,则将产生的Manifest SHA-256 符合其输入,但由于实体的格式识别器不同,我们将期待 SDK.INVALID_MANIFEST。即使在 Manifest 即时添加非宣言密钥的情况下,也预计会出现相同的错误,并且在 Extensions 对象中添加的值将被原始保留。

<a id="unicodeパスの確認例未実行"></a>
## Unicode Pass 验证例(未运行)

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --score-path '楽譜/曲.ostf' unicode-score.ostfp
~~~

在 Unicode 15.0 或更高版本的正常化可用的环境中,预计阅读结果的 Score Pass 将显示乐谱/歌曲.ostf。在比较测试的例子中,如果将Straße.wav和STRASSE.wav两者放在同一个目录中碰撞,而由分解式e和连接轴组成的非NFC名称将被误导。如果只改變大字母小字母的Manifest,它會失去與ZIP名稱完全一致。

<a id="未束縛リソースの確認例未実行"></a>
## 未束縛資源的確認例(未執行)

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --unbound-resource unbound-resource.ostfp
~~~

如果您将此文件转移到两个SDK的 inspect_ostfp 使用例子,则预计在Score 中宣布的 demo-audio 将被列入无限列表。由于没有明确的限制, resolveResource / resolve_resource 可以返回 SDK.UNRESOLVED_RESOURCE 并保存原始 ZIP。如果您已将 Reproducibility 资源依赖性转换为未宣布的 ID 或循环,则将期待 SDK.INVALID_MANIFEST。

<a id="expressionとportable-dspの素材参照未実行"></a>
## Expression 和 Portable DSP 的资产参见(未运行)

如果将固定版本的 examples/04-portable-dsp.ostfp 转移到 inspect_ostfp 的例子,则预计外部 FIR 函数和 Production 侧样品的参考位置将显示在 resourceUses 中。为了确认,只删除资产束缚的输入中,除了 unbound、资产声明以外的连锁也除外的输入中 undeclared、因子声明替换到不同类型的输入中,期待 wrong-kind。在原始包中,我们将分别评估实际上播放哪些图表。

<a id="dsp素材メタデータの確認例未実行"></a>
## DSP Asset 甲状数据确认例(未运行)

inspect_ostfp 示例显示图表 ID 列表和每个参考的 metadataIssues(Python 资源参考中的 metadata_issues)。若要直接确认资产,请将已确认存在的图表ID 限制到参考列表中的 dspGraphId / dsp_graph_id。

| 参考与资产的组合 | 期待的数据结果 |
|---|---|
| 3个因素,资产声明16个字符,Manifest 连接一致 | Coefficient-byte 长度封锁状态是 bound |
| 图48kHz,生产资产44.1kHz | 样品率 |
| 将物品共享IR中指定斯特里奥资产 | 音频频 |
| 资产 总框 1000,开始900,长度100 | 区间不一致。 |
| 相同的资产与长度101 | 源框架范围 |

音频资产的实际样品值、因素限制性或可播放性不包括在此确认范围内。

<a id="productionの選択とdspグラフの確認例未実行"></a>
## 生产选择和 DSP 图的确认例(未执行)

在 inspect_ostfp 的例子中,如果您阅读固定版本 examples/04-portable-dsp.ostfp,则预计 portableDeviceDependencies 将显示图表ID、输出侧节点和所有资产参考。

| 入口 | 期待的价值 |
|---|---|
| 此分類上一篇:Bypass:true | 保持在选中的图表中的资产参考 |
| 标签: 假 | disabled, 处理资产 参考是空的 |
| 在选项图中输出未连接的资产节点添加 | 即使不属于出力祖先,资产仍在参考中。 |
| 二重连接到图表的输出 | 无效连接 |
| 源窗口 [100,200),gate-loop [150,201) | 样品 - 路普范围 |

SDK 显示静态选项。音频播放和按时选择的评估需要单独处理。

<a id="dsp接続の確認例未実行"></a>
## DSP连接的确认例(未运行)

在现有 inspect_ostfp 的 portableDeviceDependencies 中,查看选项图的状态。

| 选择图中的变化 | 期待的价值 |
|---|---|
| 1 频道的尺寸控制输出 gain 的音频连接到 | 无效连接 |
| 必需的 gain in 忽略,或任意因素 仅不连接 | 第一個是 invalid-connections。最后一个是有效的,如果其他是Mapped |
| 不连接到输出的节点之间创建瞬间循环 | 即时循环 |
| 有效 1 框延迟通过相同的返回 | 如果其他人有效,Mapped |
| DelayFrames = 0 返回 | 无效连接 |

此测试的 maped 表示选择、连接、即时旋转范围。资产方面的结果和执行条件将单独进行检查。

<a id="productionサイドチェーンの確認例未実行"></a>
## 生产侧链确认例(未执行)

现有 inspect_ostfp 使用例显示每个设备的 portableDeviceDependencies 中路由结果。

| 入口 | 期待的价值 |
|---|---|
| 将物品的效果图放在斯特里奥的deviceIds插槽上 | slot-width-mismatch |
| 将设备包含在多个 DeviceIds 中 | 双重锁 |
| 连接到另一个非主管的单频道有效的必需物品端口 | 连接是地图的,目标端口不会出现在缺点列表中 |
| 关闭相同的线路。 | 连接已被禁用,目标必备端口在缺点列表中出现 |
| 将斯特里奥源连接到必备门口 | width-mismatch,目标必备端口在缺点列表中出现 |
| 必需端口名称,而不是标签线 | 未知港口 |
| 同一端口的两个连接。 | duplicate-target,目标必备端口在缺点列表中出现 |
| 不连接随意的侧链 | 缺少的门户外 |

但是,如果不解决的资产和实际信号条件是单独确认的。

<a id="productionのルーティング確認例未実行"></a>
## 生产路由验证例(未执行)

inspect_ostfp 使用例子将输出 productionRouting。没有生产,就没有零。在报告的 edges 和 issues 中,您可以查看已解决的声明和文档中的问题点。

| 宣言 | 期待的价值 |
|---|---|
| track → bus → master,循环或没有参考 | 未被发现 |
| track → 巴士的输出和 bus → track 上 Effect 的侧链 | 被发现。除非关闭侧链,否则声明图表上的结果也是一样的。 |
| 从 track 到未宣布频道。没有其他循环。 | Unknown Channel 和 Indeterminate |
| 侧链对象设备属于多个频道 | invalid-sidechain - 目标。客观频道没有估计,没有其他循环,不确定 |

这是宣言的结果。要确定播放路径和实际信号可用性,需要对设备的选择、时间状态、资产进行额外检查。

<a id="保存時audio-region選択の確認例未実行"></a>
## 保存时 Audio Region 选项的确认例(未运行)

inspect_ostfp 使用例子将输出 playback。您可以将存储时选项的直接源资产范围与portableDeviceDependencies选项中的 DSP 资产一起查看。

| 宣言 | 期待的价值 |
|---|---|
| 已交换Take候选人 | 候选人 / 不需要 |
| activeCompId 的未突变实体化输出 | Selected-comp 是源用途、框架范围、束缚检查 |
| activeCompId 以 null 组转换的 Comp 输出 | 不活跃/不需要 |
| 未选择的Comp输出不突变保存 | 冲突 / 选择冲突 |
| 選擇的區域將超過 1 個框架的 Asset 結尾 | 源框架范围 |

此报告使用保存值。Visit 直播选项和自动化等播放前提是未来的工作。

<a id="保持レンダーと装置状態の確認例未実行"></a>
## 保持雷达和设备状态的确认例(未运行)

如果您在使用 inspect_ostfp 的例子中阅读固定版本 examples/05-dsp-fallback.ostfp,则预计storedRenderers 会显示替代音频和区域相关性。

| 宣言 | 期待的价值 |
|---|---|
| native 选择有效的设备被绑定,请参阅pluginState | 状态是 bound,包含在保存时选择的前提 |
| 保持相同状态的设备可携带选择。 | 報告狀況,但保留時退出native的前提 |
| 替代音频被束缚,参见区域在穆特中 | 声音是 bound,savedRegionIds是空的 |
| 替代记录和参考区域指定单独的资产 | 区域资产混合 |
| 宣言范围的Tick终端超越安全的全数上限 | 无效覆盖范围 |

比较是指宣言和束缚,不取代再生或原信号。

<a id="有限visitの音声comp確認例未実行"></a>
## 有限Visit 的音频Comp确认例(未运行)

除了在访问前保存时测试结果之外,请指定已知的计划 ID 和 Visit ID。第三个论点是交叉判决的最高限度。

~~~javascript
const visit = pkg.inspectAudioVisit("plan.example", "visit.example", 10000);
console.log(visit.groups, visit.slices);
~~~

~~~python
visit = package.inspect_audio_visit("plan.example", "visit.example", 10_000)
print(visit.groups, visit.slices)
~~~

与相应的计划/Visit 的确认输入,如果Visit 选择 [0,100) 和 [200,300] 并且通常区域位于 [80,220) ,则预期两个源点区为 [80,100) 和 [200,220) 。如果 Comp 上没有写作,则使用保存时选项,在明确的null中不选择组输出,也不会添加候选区域。如果超越交叉定位上限,请期待 SDK.RESOURCE_LIMIT。

<a id="自由ライブ起動のcomp選択例未実行"></a>
## 自由直播启动的Comp选项例(未运行)

如果目标组以循环方式宣布候选人A、B,则0开始的启动号2将返回A。

~~~javascript
const selected = pkg.inspectLiveAudioComp("group.example", { launchIndex: 2 });
console.log(selected.compId, selected.regionIds);
~~~

~~~python
selected = package.inspect_live_audio_comp("group.example", launch_index=2)
print(selected.comp_id, selected.region_ids)
~~~

在手动中显示null/none 时,选择无声。在 random/weighted 中,您可以通过 unitDraw/unit_draw 输入主机的提取值。无值的动态选项以理由返回保存时选项。此示例不会返回选项结果,开始播放或保存时更改区域的mute。

<a id="visit境界と音声位相の確認例未実行"></a>
## Visit 界限及音声位置相符的确认例(未执行)

在 inspectAudioVisit / inspect_audio_visit 中的分区中,在 Visit 中开始的点数从 0 开始。源 [0,100) 即时后,如果 [100,200] 即将到来,则是连续的;如果 [200,300] 即将到来,则需要硬切割。无论是第二区内Visit的开端都为100。

长度1920 Tick、11025 框,开始框0的Fit Region从960 Tick在路上读到,阶段的开始分子是“10584000”,分子是“1920”,理想位置是5512.5 框。对于原来的区域,Fed Offset也将保持960 Tick。在 native 中,显示原始框窗口,实际框位置需要源节奏的积累。

<a id="nativeモードのソース位相未実行"></a>
## native 模式的源位置(未运行)

PPQ 960,120 BPM,48000 Hz,从区域开始960 Tick的源位置预计“24000”/“1”。如果区域宣言框窗口是 [0,24000),则该位置的slice 是 exhausted-at-entry。如果路途中有节奏变化,则从区域开始到slice,Visit 错过的区域也将以原始BPM积累。

如果没有区域开始时的速度,我们会期望失去时间。maxChecks 除了传统的交叉判断之外,还包括节奏区之间的计算。此结果在声明上的位置上,不检查所有存储资产的长度。

<a id="productionオートメーションの確認例未実行"></a>
## 生产自动化验证例(未执行)

~~~javascript
const values = pkg.inspectProductionAutomation(960);
~~~

~~~python
values = package.inspect_production_automation(960)
~~~

例如,如果静态gainDb=-12、第一个点是Tick 960和6则,那么Tick 959则会预期静态/-12和960则会预期点/6.随后点在Tick 1920中是0、线点在Tick 1440中是3。点前的opaque device 参数为 unresolved-baseline,区域终端的自动化为 outside-region。即使訪問不通過中間點,也會要求從前列的整個價值。

<a id="指定tickの再生前提未実行"></a>
## 指定Tick的重生前提(未执行)

~~~javascript
const snapshot = pkg.inspectPlaybackAt(960);
~~~

~~~python
snapshot = package.inspect_playback_at(960)
~~~

如果在Tick 960中解除一个普通区域的mute,则该Tick将直接对源资产进行测试。频道mute 将显示为另一个。该设备在Tick 960上启用,即使在Bipass中,选择的可携带图表中的资产参考也将保持在必要的前提。旧包和存储值不会改变。

<a id="指定tickの経路条件の確認例未実行"></a>
## 指定Tick的路线条件确认例(未执行)

查看 inspectPlaybackAt / inspect_playback_at 的路由器。如果发送源频道是突变的,则通常输出和传输是突变的。已被Sendenabled在自动化中伪造的Tick 已被禁用。如果目标插槽和端口已解决,而目标设备已有效的可携带侧链,则followMute:false 将发送源转换为转换或转换为转换,而 true 则将转换为转换。侧链不会为 masterPathChannelIds 做出贡献。如果声明图中有循环或缺点,则列表为零。

<a id="solosolosafeの確認例未実行"></a>
## Solo/SoloSafe 确认例(未运行)

在 inspectPlaybackAt / inspect_playback_at 中查看 routing.solo。如果在Tick 960中关闭唯一连接到单人公交车的信号,则该消息来源将被排除在Tick 960选项中,如果没有自己的Solo/soloSafe。只有SoloSafe的巴士,不选择其他上流源。模拟的单元来源仍然在选项列表中,但不属于主路线。如果上流未选择,则不会进入 eligibleSidechainIds。

<a id="有限visitの指定tickの確認例未実行"></a>
## 有限Visit指定Tick的确认例(未执行)

~~~javascript
const snapshot = pkg.inspectVisitPlayback("plan.example", "visit.example", 100, 10000);
~~~

~~~python
snapshot = package.inspect_visit_playback("plan.example", "visit.example", 100, 10_000)
~~~

如果源量为 [0,100) 和 [200,300),则Visit 相对Tick 100 指第二区之间的源量Tick 200。在点前不使用Visit值,并评估源Tick 200的自动化。上面的Comp输出将显示一个Tick分的位数。明顯無聲的情況下,不需要管理出力,一般區域應有獨立的mute規則。要指定 Visit 终端,请参阅 SDK.INVALID_ARGUMENT。

<a id="有限visitのcore-track入力未実行"></a>
## 有限Visit的Core Track输入(未运行)

请参见 inspectVisitPlayback / inspect_visit_playback 的 scoreTracks / score_tracks。

| 入口 | 期待的价值 |
|---|---|
| Track.enabled 被忽略,显示部分已修复 | enabled 是 true,fixed-input,实现政策的来源是 part |
| Track.enabled 与 false 相同的 Production 频道独立的 Audio Region | 核心侧是track-disabled。区分自己的选择和穆特。 |
| 明顯 沒有 部分 計劃 預定 不 指定 | 未定义 |
| 部分开放 | 要求实现 |
| Core Track 支持的生产频道没有 | channelID和路径旗是null,Core的状态继续报告 |

此列表是Track 单元的输入条件。它不包含实际的笔记发音或主机的雷达动作。

<a id="fixed-visitのゲート確認例未実行"></a>
## fixed Visit 门的确认例(未执行)

请参见 inspectVisitPlayback / inspect_visit_playback 的 fixedEvents / fixed_events。在源 [0,100], [100,200], [300,400] 中发音90 结束350 的笔记,在源100 中预计会有 onset:false、结束200、cut:true。在源300中不会再发音原始笔记。如果源100中有针对同一笔记的MIDI参考,则目标活跃,如果切断后,则目标不活跃。

如果存储时的Comp 是 A,而指定计划/访问者选择 B,则B 的实体化输出单曲仅是组内输入。B 将保留旗帜。如果上文明确为null,则所有组的候选人和输出都将从输入中删除。如果上文被忽略,则使用 A 输出。

Clip Choice 的确认例(未运行)。如果候选人 A 查看 Clip 1、2、候选人 B 查看 Clip 2、3 而当前的组选择 B,则仅在保存时有效的 Clip 2、3 才会被提及在候选人中。如果选项为 null,则将排除三个选项,而非集体的有效剪辑则可继续观看。

外部 MIDI 初始状态的确认例(未执行)。如果 Visit 的源区为 [0,100], [200,300], [300,400] 并且在源150 中有 CC 没有引用注明到有效的剪辑,则源200和300 列表将返回警告,显示入口200和事件150。在源200中记录的Program Change 会出现在源200事件列表中。被忽略的频道是零。

路径的确认例(未执行)。跟踪 `busId:"synth"`、`mode:"singleChannel"`、`channel:3` 把它拿到文件中。 `synth` 如果有一个,错过了频道的CC警告是原来的。 `channel:null` 和,`busStatus:"resolved"`、`effectiveChannel:3` 我将返回。同一频道号码,另一个公交车是不同的路线。如果没有公交车前线 `missing` 我将返回。

入口顺序的确认例(未执行)。同一入口点击,同一解决的巴士频道CC0和Program Change,CC `order` 被忽略,计划变更 `order` 如果有1个,那么两个关键就变成1个。 `tied-key` 我将返回。如果有 2 个项目变更,那么两者 `unique-key` 会是。即使你看到连续连接点,入口诊断也将参见连续区域之间的第一个点。

入口值的确认例(未执行)。在同一解决的公交车频道的入口中,CC7在顺序1的值为80和顺序2的值为96记录时,CC7在顺序1的值为96。 `explicit` 96 返回。在顺序2中记录另一个CC7。 `tied-key` 值是零。如果 CC 11 没有记录,则不会出现 CC 11 行。在 Program Change 值列表中,您将输入程序号码。

银行的确认例(未执行)。在同一入口Tick和同一巴士频道中,CC 0 以顺序 1 的值 5 ,CC 32 以顺序 2 的值 9 ,Program Change 以顺序 3 的值,相关银行的顶级值 5 ,下级值 9 `explicit` 我会回来。如果 CC 32 被忽略 `missing-bank`程序变更的顺序3。 `ambiguous-order` 是的。

Clip 重复确认例(未执行)。相同的Take [0,100) 和 [100,200) 被允许为邻居。如果将其更改为 [99,200),则相同的Take 会出现重复错误,但可以作为另一个Take 的候选人保存。当同一跟踪中的组为 [0,200] 时,该组以外的 Clip [190,210) 会出现重复错误。

安卡和父母的确认例(未执行)。因此,可以指定为安卡,因为组 [80,120) 与 Section [0,100] 交叉。[120、200] 部分仅接近,所以看图是错误。同一组的 A→B→C 是有效的,但如果您添加了 C→A 的循环或指定另一个组的 Take ID 作为父母,则会出现视图错误。

已保存的Visit上写的确认例(未执行)。对于固定跟踪组(100、200)则选择不同计划的Visit(0,100)和200、300),则上文是视图错误,因为它与组不交叉。如果 Visit 选择 [190,210) 并指定本地Comp 或明确的 null,则将通过参考测试。

生产的确认例(未执行)。即使音频接收集团位于 [100,200] 和可观看的Visit是 [0,100],则在另一个Visit中存储的上文也会被检查。如果Visit 选择 [150、180] 并指定相同的 Audio Take Group 的 Comp ID,则将通过参考测试。如果没有Comp ID 或有两个相同的计划/访问标签,则会出现视图错误。

Audio Take Group 的安卡和父母的确认例子(未运行)。[100,200] 的组可以将 [150,220) 的部分安卡。只需将 Section 更改为 [200,220] ,就出现了视图错误。同一组的Take A的父母可以指定B,而B的父母可以做A是循环错误。

Audio Comp 地图的确认例(未运行)。在100、200的组中,如果Take T 的候选人区域R在120、180,则无声(100、120)、T/R(120、180)和无声(180、200)的编辑地图将被认为通过区域测试。源的结尾为181 是因为超越 R 范围的视图错误。

转移的确认例(未执行)。如果从 A 到 B 的 Tick 是 150,而两个候选人覆盖整个 [140,160] ,则窗口 [140,160) 预计将通过连接点和候选人范围的测试。将窗口变成 [150,160] 是因为连接点开始时出现了视图错误。`equalPower` 如果使用,则输出模式 `rendered` 需要的。

實現的FED的確認例(未執行)。`regions` 宣言的窗口是 [140,160) ,如果输出区域是 [100,160) 和 [140,200] ,先前的 `fadeOutTicks` 而后者。 `fadeInTicks` 如果有20个,可以通过重复测试。如果一方有19或没有响应的声明,则是视图错误。

资产范围的确认例(未执行)。长度 60 Tick 的候选人区域允许FedIn 20 出40,而 Out 41 会出现视图错误。如果资产的声明框数为48000,则启动47000、长度1000是允许的,长度1001是视图错误。

克罗普的确认例(未执行)。開始框 0 至 1000 框 `fit` 當候選人占有 [0,100] 時,如果以相同的資產和匹配政策發出 [20,60] ,開始200、長400。 `exact` 我期待你。开始200到长度1000流,以便利率改变 `differs` 我期待你。

端数和基因的确认例(未执行)。开始0、100框分配给0、3。 `fit` 切断候选人的 [1,2) ,理想的开始和结束是100/3和200/3框架。候选人 `gainDb` 但是,如果有3、输出2 `gainStatus:"differs"` 会是。循环值不会自动从图表结果中返回。

福德包的确认例(未执行)。如果候选人是 [0,100] 和 FedIn 20 Tick,则将 [0,40] 切断并保持 FedIn 20。 `fadeStatus:"exact"`若要在 [20、40] 的输出中添加新的Fedin `differs`10、40 如果你从原来的福特中切断。 `unrepresentable` 我期待你。

Audio Take 区域确认例(未运行)。候选人 [100、130) 和 [130,160) 可以通过同一Take 接受。[129,160) 更改为相同Take中的重复错误。如果一个群体在 [100,200] 频道中没有属于的区域 [190,210) ,我们会期望看到错误,尽管没有穆特。不同频道的相同区域不受此测试的对象。

選擇歷史的確認例(未執行)。已删除Comp `old` 以历史为 `sequence:2` 保持它,`sequence:5` 為 `compId:null` 可以记录。`old` 以 `liveSelection` 是的 `cycle` 加上候选人,或者将历史顺序从5到2返回,则是视图错误。在有限Visit中,使用指定Visit的选项。

确认组ID和保存时选项的例子(未运行)。即使是另一个Track,Core Take Group的相同ID也是一种重复错误。`open` 跟踪的 `activeCompId` 如果在组内不存在,也会出现错误。生产的公交车拥有运河的Audio Take Group,无选、无声 `invalid-take-group-channel` 是诊断的对象。

Validator 确认例(未执行)。核心的第二组与第一组共享ID,第二组与第一组共享ID。 `activeCompId` 如果他们不在团体内,`validateCoreTakeGroups` / `validate_core_take_groups` 是的 `/takeGroups/1/id` 為 `duplicate-id`、`/takeGroups/1/activeCompId` 為 `unresolved-active-comp` 我想回来。

包 Validator 的确认例(未运行)。首页 > 制作文档 > Audio Take Group `activeCompId` 如果没有解决,请与Manifest会员护照 `/audioTakeGroups/0/activeCompId` 持有 `missing-active-comp` 我想回来。没有生产文件的包装 `productionPresent:false`是Python。 `production_present`以此区分。

Audio Visit 上写的确认例(未运行)。参见前一组的第二个上文的Visit,如果源区和Section列表同时指定,则在Production文件中 `/audioTakeGroups/0/visitSelections/1/visitId` 為 `invalid-visit-source` 我想回来。

Live 政策和历史的确认例(未执行)。如果第一个Core Take Group的第二个直播候选人指的是第一个相同的Comp`/takeGroups/0/liveSelection/candidates/1/compId` 為 `duplicate-live-comp` 我想回来。如果在第二个历史中,序列下降,`/takeGroups/0/takeSelectionHistory/1/sequence` 為 `invalid-history-sequence` 我将返回。

Section 安卡和父母Take 的 Validator 确认例(未运行)。如果您指定没有前列组的Section,则Core `/takeGroups/0/sectionId` 為 `unresolved-section-anchor` 我想回来。如果您以此顺序保存 A→B→A,则将关闭循环 B。 `/takeGroups/0/takes/1/parentTakeId` 為 `cyclic-parent-take` 我将返回。

区域 Validator 确认例(未执行)。如果您在第一个Core Take中指定了 [0,100) 和 [99,200) 的候选人剪辑,则下一个候选人将 `/takeGroups/0/takes/0/clipIds/1` 為 `overlapping-take-candidates` 我想回来。其他Take的候选人之间的重复是允许的。

Comp 地图的 Validator 验证例(未运行)。如果Comp 对 [0,200] 组存储 [0,80) 和 [90,200] ,则第二个区域 `/takeGroups/0/comps/0/compRegions/1/startTick` 為 `comp-map-gap` 我想回来。如果同一个区域引用另一个Take的候选人,`clipId` 為 `unresolved-comp-source` 我也会回来。

输出 Validator 确认例(未执行)。源区在Comp `outputClipIds` 如果是空的,`/takeGroups/0/comps/0/outputClipIds` 為 `comp-output-presence` 我想回来。存储时未选择的Comp的输出Clip `enabled:true` 如有,请参见所需的输出 `saved-material-flag` 我将返回。

笔记的Validator确认例(未运行)。從候選人Note S中存取兩次來源Note A的連結後,第二個 `noteLinks` 對項目 `duplicate-comp-note-link` 我想回来。當無音 [100,200) 有效的出力門 [80,101) 交叉時,出力剪輯的相關筆記 `comp-note-in-silence` 我将返回。

Audio Comp 的 Validator 确认例(未运行)。如果在窗口 [140,160) 上保存费 19 Tick,`/audioTakeGroups/0/comps/0/transitions/0` 為 `transition-fade-mismatch` 我想回来。

资产范围的Validator确认例(未执行)。如果您在第一个管理区域中为长度60 Tick指定FedIn20 Out41 ,`/audioRegions/0/fadeOutTicks` 為 `region-fade-total` 我想回来。如果资产的声明框数量超过 `/sourceFrameCount` 為 `region-frame-window-outside-asset` 我将返回。

如果原始基因是 -3 dB,输出区域2的基因是 -2 dB,预期的诊断是 `/audioRegions/2/gainDb` 是的 `crop-gain-differs` 是的。端数框的分位差异是两CLI `cropCheck.idealFrameRange` 我可以检查一下。从Python的SDK `crop_check.ideal_frame_range` 接入开始和结束顺序。[100 框分为 3 Tick 的输入和输出](../examples/sdk/validator-diagnostics.ja.md#音声compの端数フレームを確認する)

Core Visit 上写的确认例(未执行)。如果你看到前一组的前面写作不存在的计划,`/takeGroups/0/visitSelections/0/performancePlanId` 為 `unresolved-finite-visit` 我想回来。计划是存在的,其中只有Visit必须存在。 `/visitId` 我要展示。

Clip Choice 的确认例(未运行)。如果你选择一个不存在于当前领先组的候选人,`/clipChoices/groups/0/selectedCandidateId` 為 `unresolved-clip-choice-selection` 我将返回。同一组中的多个候选人可以共享剪辑,如果您已查看Take Group管理的剪辑 `clip-choice-take-conflict` 我将返回。

依赖的参考例(未执行)。目前的 `clipChoices.dependencies.refs[0]` 如果你指示一个不存在的Track,`/clipChoices/dependencies/refs/0/id` 為 `unresolved-clip-choice-dependency` 我将返回。如果相同的数据是Stale,则保持参考,并不会发出缺陷诊断。参考描述格式和相同组的重复,无论情况如何,都会进行检查。

和谐和lyrics的确认例子(未执行)。依赖现状。 `type:"chord"` 和 `id:"c1"` 指定它,`harmony.chords` 為 `c1` 如果有一个,我会解决。Lyrics 的 `type:"lyricUnit"` 但是 `lyrics.units` 如果没有ID `unresolved-clip-choice-dependency` 我想回来。即使同一 ID 存在于不同类型中,则不会用来解决此参考。

资产和识别信息的确认例(未执行)。`type:"resource"` 是核心。 `resources` 请参见这里的ID。`type:"credit"` 是的 `song.credits`、`type:"contributor"` 是的 `contributors` 要照明,同一字符串也按类型区分参考点。不允许您访问 URI 的资产。

<a id="独立coreの曲名変更確認例は未実行"></a>
### 独立核心的曲名更改(确认例未执行)

在 TypeScript 中 `await replaceCoreTitle(source, expected, "新しい曲名", limit)`在Python `replace_core_title(source, expected, "新しい曲名", limit)` 我用它。`expected` 这是编辑之前获得的准确原始SHA-256和工作主管。例如 `/song/title` 只要它改变。 `extensions` 保持空白、数字标签、关键顺序。如果原名相同,则返回原名相同的字符串。

`previewCoreTitleEdit` / `preview_core_title_edit` 在编辑之前,您可以查看 SHA-256 字节长、旧和新曲名、更改点。應用時將原始預測的識別人 `replaceCoreTitle` / `replace_core_title` 我把它交给。例如,如果原件在另一个编辑中更新,则标识符不匹配。`SDK.STALE_ARTIFACT` 会是。如果同一曲名,则变点是空的,假设两位识别符相匹配。

在OSTFP `previewOstfpScoreTitleEdit` / `preview_ostfp_score_title_edit` 我用它。如果有生产文件,Manifest和Production文件 `/score/sha256` 和Manifest的回应。 `/documents/{index}/sha256` 以此为主,以此为主,以此为主。

在最小OSTFP中,预览的包装识别器 `replaceMinimalOstfpScoreTitle` / `replace_minimal_ostfp_score_title` 我把它交给。出力是 `mimetype`、`manifest.json`此分類上一篇: ZIP32 的原始Score Pass順序保存格式更新 Score 的曲名和 Manifest 的Score SHA-256 并保持独立的 Manifest 的显示名。

如果有本地资产 `replaceOstfpScoreTitle` / `replace_ostfp_score_title` 我用它。例如,如果Score 通过 Manifest 连接到 Lyrics 文档的本地文件,则编辑输出将保持相同的路径字符串的分配链接(确认例未执行)。

即使相关文档仅包含Production 0.7,Audio Model 和主机扩展也无法使用相同的 API。新SHA-256的评分 生产 `/score/sha256` 反映在,改变后生产的SHA-256的Manifest `/documents/0/sha256` 我反映了。

固定Visit依赖确认例(未执行)。`current` 当Clip Choice不存在的资产 ID依赖时,依赖参考JSON Pointer `clipChoiceDependencyDiagnostics` 返回,带有候选人Clip的固定Track `unsupportedTrackIds` 我会把它放下。与 Clip Choice 无关的固定Track 仍被视为视图。

Comp 地图的确认例(未执行)。如果一个群体是 [0,200] 和 T 候选人是 [20,100] Clip,那么无声(0,20),T/C(20,100) 和无声(100,200) 预计将通过区域测试。如果 T/C 结束到 101 超越候选人范围,如果删除结尾无声,则将不受覆盖的组结尾,因此两者都预计会出现视图错误。

笔记链接和无声确认例(未运行)。候选人Note S 可与Note A 和 B 连接。如果您记录了相同的 S-A 组两次,或者如果您参见了另一个Comp 的输出,则会出现错误。如果无声是 [100,200),则输出门 [80,100) 只接近边界,而 [80,101) 则会因为与无声交叉而出现错误。

<a id="generation-exchange-11-の固定例"></a>
### Generation Exchange 1.1 的固定例子

固定 5.4.0 `examples/13-generation-exchange.json` 是的 `setup.requestProject` 和 `setup.resultProject` 将其交付到每个相应的旧OSTFP的工作和阅读上限,并将其交付到结果测试API。请求方相同。 `setup` 是的 `requestBytes.path`、`sha256`、`byteLength` 请求会员使用。以呼叫方允许的方式获得工作。重新创建 ZIP 时,内部文档可能会失去原始档案识别。

提交的例子是固定的。 `11-generation-submit.json` 和 `10-generative-portable-project.ostfp` 使用前任工作,请求成员 `resources/request.json` 要指定。每個訊息和解號後的要求都會交付上限。

固定例子13 `candidate` 和訊息 `setup.jobId`已合并的固定例11的Submit,原来的 `12-generation-candidate.ostfp` 将其交给候选人API。每个回报值的两个背景都可以用作存储字符。

在候选人许可的固定例子12中,可以从标准和输出背景的回报值中查看各个Score和已知资产参考。所交付的OSTFP上限适用于外部和每个内包档案。

固定案例13名候选人,选择出力 `out-expression` 和 `out-dsp` 出现后,文档路线的点数将被解决。必需 ID 列表空白表示,候选人正在参见每个必需 ID。

固定例12的结果与ZIP和例13的候选人通知相匹配时,活跃背景的比较结果 `match` 要是。相比之下,主要的音乐文档和直接的逻辑资产连接。

将固定例子 10 和 11 传输到 Submit API,可以获得标准背景的OSTFP 和与父母的音乐状态相匹配的结果。

固定例13的Expression 和 Portable DSP 输出,因为选择、对象、覆盖范围的路线显示器集合相匹配。`coverageStatus` 但是 `corroborated` 要是。

固定例子12的输出Score `tracks` 又是 `timeline.sections` 然后选择ID。`domain: "core"` 和 `type: "track"` 又是 `"section"` 创建参考,可以通过适当的候选人输出权选择与稳定ID相匹配。

源长300tick,前Visit是40tick,下Visit是20tick,后Visit的全球性能区 `[40, 60)`是的。指定相同的Visit `startTick: 39` 然后越过边界。

5 框架的 PCM WAV `startFrame: 2, frameCount: 3` 选择到资产的终点。将框数为4时,它将远离范围。资产是从目标背景中的ProductionBinding中解决的。

如果标准Score的长度为100tick,则继续写作。 `source-ticks` 是的 `startTick: 100, durationTicks: 0` 指定时,可以将终点定义为。`readContext` 是的 `protected` 它不会扩展写作的对象。

Core Note 引用 `ownerId` 在 包含 笔记的 Clip ID,在 Core Clip 参考中指定包含 Clip 的 Track ID。生产资产 `domain: "production", type: "asset"` 在输出背景中指定资产 ID。

`domain: "audio", type: "operation", id: "op", ownerId: "plan-b"` 它在输出背景的Production Audio Model中的plan-b中相匹配。即使 plan-a 有相同的操作,也可以在 plan-b 中单意解决。

5 框架的连接完整数 PCM WAV 以继续写作为主题 `startFrame: 5, frameCount: 0` 是资产的终点。Asset ID 指定标准背景中的 Production 的 audioSource。

固定案例13中有2名候选人出力 `resourceIds` 相同的 `snapshot-output` 指示的。兩個引用點的合結結果,各自返回,可以與連結的資產的識別子與出力背景的比特相比較。

限制的 `continuity.stateResourceIds` 要指定,就照相结果。 `source` 是的 `request` 要是。选择发动机 `configurationResourceIds` 为了让他们从同伴中获取。 `companion` 又回来。

选择 Audio 的 Render 可以从相应的 Edit Plan 和 Input Source 到 Production Asset 获取相应的插件结果。如果您的资产已被宣布并且没有连接 `unbound` 又回来。

如果同一操作ID在多个编辑计划中,则选择 `ownerId` 决定对象。波形源的参见 `waveform.sourceId` 以依赖为结果。

Notation 事件 `musicalObjectId` 跟着模型对象, `members` 以Core Track为解决方案。 `scoreDependencies` 我可以确认。

Notation 标志 `anchor.eventId` 和 `harmony.coreRefs` 它将与同一输出背景的Notation Event和Core Chord相结合。

音频对象 `musicalObjectId` 模型对象,以及 `members` Core Track 可以根据音频依赖和Score依赖的结果进行调整。

Render 入口 `assetSha256` 它必须符合源和附属资产。如果候选人提到旧的Score `scoreSha256` 相应的结果 `digest-mismatch` 要是。

模型 `members` 如果指的是音频对象,而音频对象则指的是另一个模型对象,则双方的依赖性视图结果将显示后续参考。

固定案例13的候选人,并将其回报值交给候选人Validator,可以获得应对范围内的诊断。依赖诊断 `evidenceIndex` 要看取出源的依赖结果。

将固定例13的第一个提交与固定例11的提交相结合,并将返回的Job Snapshot转移到下一个Job State接口。顺序的旧消息保持现状。

固定案例13的候选人在第一次接收后有公开顺序,则与初步状态相匹配 `awaiting-job-state` 又回来。候选人身份登记后,可以重新登记。

固定例子13 `statusRequest` 和应对 `jobState` 将其交付到第一次接收时保留的状态。比卡索尔的时刻更古老的回应被拒绝。

固定例13的早期取消,答案 `requested` 乔布斯州将随后报告 `cancelled` 每个人都处理。成功工作的延迟取消将保持成功的终结。

固定例13的顺序0、1、3以任何顺序转移到保存历史API时,只有现有顺序才会顺序。提交候选人投票结果后,可以确认公开顺序和列表的整合。

固定例13的查询和答案,并比较固定例11的合并Submit和Offer。无法确认未包含过滤答案的可用性。

固定案例13的独立诊断可以符合要求的诊断,并与历史相结合。如果没有工作ID的诊断,即使返回值,工作ID也不会被指定。

如果要求的音频格式为48kHz,而可选的Offer只提供44.1kHz,则适用。 `audioFormat` 不一致的出现。即使另一个报价提出了所需的格式,则不会被列入选项报价的结果。

能力的 `engine.configurationResourceIds` 其中包含的ID是广告。 `resources` Submit 的 Generative Music Asset 宣言和OSTFP 附件将需要双方。

480 PPQ,120 BPM 的一定速度,1920 tick 的转换对象为 2 秒。1秒的上限不适合,2秒的上限在范围内。如果速度在路途中改变,实际装置将返回未确认。

480 PPQ 的第一 480 点是 120 BPM,下一 480 点是 60 BPM,总值为 1.5 秒。如果你指定240tick到720tick,它将是0.75秒。

报价时间限制可以将有限Visit 的指定范围投影到源区进行检查。在 PCM 范围内,使用由附属资产确认的样品率。例如,在48,000 Hz上,48,000 框的范围为 1 秒。

即使同一客户将相同的Submit重新发送到另一个消息ID或另一个路由器,如果工作识别符一致,会计师将返回现有工作ID。

在恢复笔记本时,指定相同服务名称空间。失效,乔布斯的回报。 `IDEMPOTENCY_EXPIRED` 回来,记录了失去状态的记录。 `SERVICE_STATE_LOST` 又回来。

如果保存固定例13的终端,则包括候选人通知和原始结果ZIP。如果在持有候选人名单时缺乏实体,则在查点写入之前会出现错误。

当供应商共同检查点更新时,将提供现存版本。终端后失效的工作可以从实体保存中删除,但不等性记录的失效信息保留。

提供者可以发送包含在确认答案中的Submission。如果存储结果不明,请不要通知接收,重新阅读记录的存储状态,并将其重新发送或连接到状态记录。

在正在进行的供应商职位的候选人通知中,设置下列顺序号码。从确定的存储的回报值可以获得候选人通知和Job State,返送时间将与已保留的候选人相匹配。

由主持人认证的客户将交给供应商的JOB API。第一次取消接收将返回旗帜的运行或等待状态,并在重发时不会继续顺序号。

工人将提供现有存储版本和一个接下来的序列号的完整工作状态。每个候选人列表的添加和取消要求旗帜的更新都使用专门的API。

通过固定例12进行过渡前检查,可以获得包含Generation 1.1.0的文件声明和原始ZIP。在旧版本中,您可以通过相同的API获取声明列表,`inventoryStatus` 但是 `declared-only` 文件和资产的依据未被验证。

单核心的过渡前测试将旧版本的JSON和未知字段保持原始字段。如果您看到目前的Core 的 Song 不存在的旋律轨道,则Song 参考诊断将返回。

<a id="インストール済みcliのスモーク検証"></a>
### 已安装的CLI的Smoke验证

在使用 TypeScript SDK 的环境中,运行 sdk/typescript 的 npm run build 和 npm pack --ignore-scripts。指定所生成的tgz 的绝对通道,并将 npm install --offline --ignore-scripts --no-audit --no-fund 引入空暂时目录。

如果 Python 也需要验证,请在 Python 3.11 或更高版本的构建环境中从 sdk/python 创建轮子,并在虚拟环境中使用 python -m pip install --no-index --no-deps 引入轮子。基于构建的 setuptools 77.0.3 已固定到包装中的数据。

在存储中,运行 node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON]。第一个论点是暂时安装的 node_modules/ostf-sdk-development,第二个论点是随机的虚拟环境的Python运行文件。测试是npm的bin对象,并在指定时从安装的Python console_scripts的结果中呼叫。不要发送到分配记录。

安装的 CLI 的 Smook 验证,随后进行转移的 ZIP 的 restore-source,并确认与原始OSTFP 的完整字符一致和输出前的非字符。

安装的CLI的Smoke验证,区分不存在的Render历史ID,没有转移记录,版本的不同输入。对于不正常的到来历史,将产品会员护照、JSON Pointer 和输入字符保持相匹配。

<a id="共通のツール提案要求を組み立てる"></a>
### 建立共同的工具提案要求

找到了描述。 `parseDraftToolDescription` 在阅读中,提供主持人实施的操作和可用的功能。例如,当主机和工具的两方都应对一系列剪辑的测试操作时,可以产生如下要求。

```ts
const operation = "example.org/quantize-clip-v1";
const target = "clip-selection";
const host = {
  revisions: [1],
  operations: [{ operation, target, requiredHostFeatures: ["edit-transaction"] }],
};
const input = new TextEncoder().encode('{"clipId":"clip1","startTick":121}');
const request = encodeDraftToolProposalRequest(
  host, toolCapabilities, target, new Set(["edit-transaction"]), operation, input,
);
```

`toolCapabilities` 分析了从接口前获得的能力描述子。在VST3的测试中,`request` 共同工作提议 IID `readToolProposal` 交给我。工具返回的提议将根据操作规则进行检查,并仅在选择或修改与现有相匹配的情况下交付给主持人交易。在Python中使用相同的输入 `encode_draft_tool_proposal_request` 可以处理。[共用的API](API_REFERENCE.md#共通のツール提案要求)

<a id="ノート分割提案からostfpの保存候補を作る"></a>
### 笔记分配提案中创建OSTFP的保存候选人

[共同的样本](../../../../sdk/fixtures/tool-note-split-cases.json)提供相同格式的提议,并在选择时获得的旧ZIP ID、Track/Clip ID、选择Note ID、主机预订的新ID。 `writeOstfpNoteSplits`在Python `write_ostfp_note_splits`(我会把它交给。分割的笔记的初始发音保持原来的ID,明确的发行速度,概率0或1,速度偏差将由每个发音承担。例如,如果从偏差+50的笔记中创建 velocity 80 的发音,则保存候选人不会返回,因为端点为130。如果有路由专门的Production 0.7.0,则将更新到Score的参考。从 Track 直接出发到 Master 的配置将列车的输出连接到 Master。如果输出或输出循环,或者没有参考点,则无法创建保存候选人。频道发送[自动化例子](../../../../sdk/fixtures/tool-mixer-automation.json)也可以保存。如果您以相同的Score Tick评分重新下载的候选人,则在此例子中的Tick 480中,基因为−6dB,而桑德则将被关闭。如果您将附件或音频资产放在 Production 中,[资产的束缚例子](../examples/sdk/ostfp-production-attachment.md)如存储资产在 ZIP 中,并明确将Production的资源ID连接到Manifest的资产ID。返回值是保留候选人。请重新检查现有项目的修订,并在主机的Undo单元中采用。

<a id="ostfpのscoreに含まれる歌詞歌唱参照を検査する"></a>
### OSTFP的Score中包含的Lyrics·歌曲参考检查

经过OSTFP测试后,将获得的Score的原始字符指定为上限,并将其转移到Core参考测试。例如,TypeScript。 `source` 进入工作,`packageLimits` 主持人OSTFP的最高限度`maxScoreBytes` 这是Core测试的最高限度。

```ts
const project = await inspectNativeOstfpCandidate(source, packageLimits);
const vocal = validateCoreVocalReferences(project.score.original.copyBytes(), maxScoreBytes);
console.log(vocal.documentIds, vocal.voiceIds);
```

在Python `inspect_native_ostfp_candidate` 返回了。 `project.score.original.copy_bytes()` 以 `validate_core_vocal_references` 我把它交给。5.4.0 OSTFP 适用于每个语言 `inspectOstfp` 又是 `inspect_ostfp` 我用它。资产的存在和完整性由明确的束缚确认。 [参考和资产的标准界限](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#歌詞歌唱参照とostfp素材の境界60草案)

<a id="未解決のvoice参照を移行前に確認する"></a>
### 在转移之前检查未解决的语音参考

5.4.0 项目转移之前,`plan-migration` 请检查转换的可用性。例如,如果有VocalPerformance指的是下一个输入中不存在的Voice,则Converter 将结尾代码1和诊断为 `vocal-references-unverified` 我将返回。诊断 `path` 是OSTFP中的ScorePass,`pointer` 这是在Score中进行的修正。

```text
ostf-convert plan-migration input.ostfp
ostf-convert extract-migration-review input.ostfp score.ostf score-review.ostf
```

第二行 `score.ostf` 将其替换为已诊断的路径。提取结果是目标成员的原始工作。输出名称指定新路径。`sourceIdentity` 以前的OSTFP,`identity` 可以识别所获得的分数。

若要修正,请使用主机的编辑和保存功能编辑,以便与所意图的语音相匹配。新OSTFP的Score宣言、参考和直播集成并保存,`plan-migration` 将重新执行。计划的 `eligible` 但是 `true` 在此情况下,从入口。 `migrate-draft` 可以执行。 [转会合同](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#変換手順と失敗)
