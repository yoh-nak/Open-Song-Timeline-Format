<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-001.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-001.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-001.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-001.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 1–100

<a id="2026-11-27--m3のlite変換の数値検査とutf-8出力の統一"></a>
## 2026-11-27 — M3的Lite转换的数字测试和UTF-8输出的统一

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§1、3、5、9 ,Lite 的字段扩展也适用了逆转和共通的十进值合并。BPM的精度被拒绝输入失去圆形。Python 的输出以 UTF-8 保持日本语等,以实际的符号化量来判断比特上限。
- 建筑型测试、测试案例未进行。接下来,我们将编写有关数字字母、Unicode和输出最高限的两种语言的兼容性确认数据。正式发布未完成。

<a id="2026-11-27--m3のsong言語一覧の損失許容変換"></a>
## 2026-11-27 — M3的Song语言列表损失可接受转换

- 基于固定 5.4.0 的核心歌曲方案和 docs/OSTF_LITE.md §10 添加了歌曲语言到两个SDK的明显缺陷范围。lyrics 文档的 language 留在重新部署照的对象,并在原来的位置报告失去的序列。
- SDK的响应范围适用于实施。具有稳定的ID的风格模式、一般音乐信息、OSTFP的损失可接受转换尚未实施。建筑型测试、测试案例未进行。接下来,我们将检查两SDK的输入界限和直列化差异。正式发布未完成。

<a id="2026-11-27--m3のsongメタデータの損失許容lite変換"></a>
## 2026-11-27 — M3的Song 金属数据损失可容纳Lite转换

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §10 添加了独立的核心转换,只忽略了两个 SDK 明确指定的副标题和描述。记录每个项目的损失和 I/O 标识符,其余进行严格的重组比较。
- 建筑型测试、测试案例未进行。接下来,我们将检查Lite转换的发布范围和剩余限制,并将损失可接受转换扩展到所有损失列表的范围。正式发布未完成。

<a id="2026-11-27--m3のlite逆変換候補の原本位置診断"></a>
## 2026-11-27 — M3的Lite逆转候选人的原始位置诊断

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§9–10 ,在两个SDK 中放置了原来的位置,以便在提名时拒绝创建 tempo ・ time signature、Section、代码和笔记,以应对相关损失代码。
- 建筑型测试、测试案例未进行。接下来的转换和所有损失可以明确的范围内开始损失可接受的转换。正式发布未完成。

<a id="2026-11-27--m3のostfp文書別拒否理由の集約"></a>
## 2026-11-27 — M3的OSTFP文件单独拒绝理由集合

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§9–10 将Manifest 和 Score 的独立拒绝理由列入同一报告中。如果您未能完成创建的Lite候选人的结构测试,则将其作为指示Score路线的拒绝原因返回。
- 建筑型测试、测试案例未进行。接下来,在候选人生成时更详细地确定原来的位置,安排严格转换和明显损失可容转换的残留工作。正式发布未完成。

<a id="2026-11-27--m3の厳密なlite逆変換拒否レポート"></a>
## 2026-11-27 — M3的严格小转换拒绝报告

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §10 和 schema/ostf-lite-1.0.schema.json,在报告中记录了 Core 和 OSTFP 的结构性拒绝。保持原始识别和观察的原因,忽略出力成果的记录。
- 报告仅限于可以发现的结构性原因。建筑型测试、测试案例未进行。接下来讨论了Manifest和Score的独立原因,以及在重新部署之前的拒绝。正式发布未完成。

<a id="2026-11-27--m3のlite逆変換の複数拒否診断"></a>
## 2026-11-27 — M3的Lite逆转多重拒绝诊断

- 基于固定 5.4.0 的 docs/OSTF_LITE.md §§9-10,在两个SDK 中收集了多种拒绝理由,从Core的重新部署比较和OSTFP Manifest的独立条件。保持传统的第一原因和位置,返回最多64个和超越旗帜。
- 如果不能创建转换候选人,提前拒绝。建筑型测试、测试案例未进行。接下来,理由应对规定的损失代码,处理拒绝报告,包括原始标识符。正式发布未完成。

<a id="2026-11-27--m3のlite変換成功レポート"></a>
## 2026-11-27 — M3的Lite转换成功报告

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §10 和 schema/ostf-lite-1.0.schema.json 的 ConversionReport 实施了严格的比特转换成功报告。记录指定的URI和实际的 I/O ID。
- 建筑型测试、测试案例未进行。接下来,收集独立拒绝的理由,并反映在拒绝报告中。正式发布未完成。

<a id="2026-11-27--m3の最小ostfpからliteへの厳密な逆変換"></a>
## 2026-11-27 — 从 M3 的最小OSTFP 到 Lite 的严格逆转

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §9 和 schema/ostf-package-manifest-1.4.schema.json 实现了最小OSTFP 的严格逆转。由于必需的projectId 没有默认值,所以呼叫方将与拉普特特定的值相匹配。如果有有意义的同包数据或不同于Score的Manifest曲名,则拒绝。
- 建筑型测试、测试案例未进行。接下来,将实施使用实际转换元和输出识别的正式报告。正式发布未完成。

<a id="2026-11-27--m3の厳密なlite逆変換の拒否診断"></a>
## 2026-11-27 — M3的严格小逆转拒绝诊断

- 固定 5.4.0 的 docs/OSTF_LITE.md 参见 §§9–10 并确保如果两个 SDK 的严格逆转发现结构不一致,返回原因和原来的 JSON Pointer 的错误。保持现有 SDK 错误代码。
- 第一個報告不一致的實施中,覆蓋全部損失的正式報告未實施。建筑型测试、测试案例未进行。下面是处理OSTFP的严格逆转,在没有有意义的合包文件、资产、甲数据范围内。正式发布未完成。

<a id="2026-11-27--m3の厳密なcoreからliteへのバイト逆変換"></a>
## 2026-11-27 — M3的严格的Core转换为Lite

- 固定 5.4.0 docs/OSTF_LITE.md 按照 §§9-10,使两SDK 能够获得独立的核心元字符串、Lite 输出、双方 SHA-256 和字符长。允许等值十字标记,拒绝在阅读时将数字旋转的输入。
- 建筑型测试、测试案例未进行。接下来是结构化严格转换拒绝原因,然后处理OSTFP的拉普。正式发布未完成。

<a id="2026-11-27--m3の厳密なcoreからliteへの論理値逆変換"></a>
## 2026-11-27 — M3 的严格的核心转换为Lite的逻辑值

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §9 组成标准的 Lite 标签,并将输入与重新部署的 Core 进行比较。生成ID、随机字段的忽略和序列等相匹配的情况下限于。
- 建筑型测试、测试案例未进行。接下来,添加了核心工作输入和结果识别器,并进行拒绝原因的结构化和OSTFP处理。正式发布未完成。

<a id="2026-11-27--m3のliteからのcoreバイト出力"></a>
## 2026-11-27 — M3的Lite的CoreBit输出

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§1、8、10 添加了 Lite 原始和 Core 输出的字符串和返回实际 SHA-256 字符长的转换 API。设置入力、出口工作和展览活动数量的最高限度。
- 正式的转换报告和逆转未实施。建筑型测试、测试案例未进行。接下来,我们将处理从核心到Lite的严格逆转和重新部署的逻辑价值相匹配。正式发布未完成。

<a id="2026-11-27--m3のliteバイト入力と時刻字句の検査"></a>
## 2026-11-27 — M3 的 Lite 字符输入和时间字符的测试

- 固定 5.4.0 的 docs/OSTF_LITE.md §§3–5, schema/ostf-lite-1.0.schema.json 跟随,在两个 SDK 中部署了 UTF-8 输入,并添加了保持原始字符串的 API。重复密钥和旋转到浮动小点,拒绝时刻在有效的标志上看到的数字。
- 建筑型测试、测试案例未进行。下面是处理CoreBit输出和转换元和转换结果的识别。正式发布未完成。

<a id="2026-11-27--m3のlite論理値展開"></a>
## 2026-11-27 — M3的Lite逻辑值发展

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§3–8 和 schema/ostf-lite-1.0.schema.json,在 TypeScript 和 Python 中测试 Lite 1.0.0 的逻辑值,并产生 Core 5.4.0 的时间线、代码、旋律和未同步的文本。接收生成事件数量的最高限度。
- 建筑型测试、测试案例未进行。下面是从原字行中进行重复关键、数字字句测试、转换成果的识别子、严格缩短。正式发布未完成。

<a id="2026-11-27--m2のostfp副題追加削除プレビュー"></a>
## 2026-11-27 — M2的OSTFP副标题添加、删除预览

- 按照固定 5.4.0 的 Core Song 方案和 docs/PACKAGE_AND_MIGRATION.md §2 实施了 OSTFP 副标题添加和删除预览。共享现有参考列表、确认对象、更新后SHA-256和ZIP32容量的计算。
- 建筑型测试、测试案例未进行。向下一个M3,确认了固定 5.4.0 docs/OSTF_LITE.md §§1–5 和实施配置文件的方向支持。下面是Lite 1.0.0的输入测试,并开始了默认值、条码、笔记时间的准确部署。正式发布未完成。

<a id="2026-11-27--m2の独立core副題プレビューとostfpでの追加削除"></a>
## 2026-11-27 — M2的独立核心副主题预览和OSTFP添加和删除

- 按照固定 5.4.0 的 Core Song 方案和 docs/PACKAGE_AND_MIGRATION.md §2 实施了独立的 Core 副标题添加和删除预览。区分空字列和项目的缺席。在 OSTFP 中,添加和删除存储也实施,并使用与现有有限编辑相同的日程更新处理。
- 建筑型测试、测试案例未进行。接下来,在OSTFP中实施副标题添加和删除预览。正式发布未完成。

<a id="2026-11-27--m2の独立core副題追加と削除"></a>
## 2026-11-27 — M2的独立核心副标题添加和删除

- 固定 5.4.0 schema/ostf-5.4.0.schema.json 的 Song 定义,并在 SDK 中实施了副标题的添加和明确的删除。将原件合并,添加在曲名托克后立即插入,删除副标题成员和1个卡门。
- 添加/删除预览和OSTFP的应用程序未实施。建筑型测试、测试案例未进行。接下来,我们将处理独立的Core添加和删除预览。正式发布未完成。

<a id="2026-11-27--m2のostfp副題編集プレビュー"></a>
## 2026-11-27 — M2的OSTFP副主题编辑预览

- 按照固定 5.4.0 的 Core Song 计划和 docs/PACKAGE_AND_MIGRATION.md §2 添加了 OSTFP 副标题预览。在曲名和共同处理中,请参见,确认对象,更新后SHA-256和ZIP32输出容量。
- 相同值,则对象和确认对象的列表是空的。如果有同包文件等的确认对象,则将忽略更新后参考直径和ZIP32容量。建筑型测试、测试案例未进行。下面是处理副标题不存在的情况下插入和明确删除的规格。正式发布未完成。

<a id="2026-11-27--m2のostfp副題置換"></a>
## 2026-11-27 — M2的OSTFP副标题替换

- 请参见固定 5.4.0 的核心歌曲计划和 docs/PACKAGE_AND_MIGRATION.md §2 并添加 API 以替换 OSTFP 中的现有副标题。在同一处理中编辑曲名,更新相应的Production、Expression、DSP的参考和Manifest的直播,并保持本地资产和连接。
- 副标题预览的包装版和副标题的添加或删除未实施。建筑型测试、测试案例未进行。接下来,我们将实施包装版本的预览。正式发布未完成。

<a id="2026-11-27--m2の独立core副題編集プレビュー"></a>
## 2026-11-27 — M2的独立Core副主题编辑预览

- 按照固定 5.4.0 schema/ostf-5.4.0.schema.json 的 Song 定义,在两个 SDK 中返回现有副标题的变更前后值,SHA-256、比特长度和变更指标。预览和保存使用相同的替代处理。相同的值,变更点是空的。
- 建筑型测试、测试案例未进行。接下来,确认OSTFP的同包文件依赖关系,并确定对副标题替换重新结合处理的应用范围。正式发布未完成。

<a id="2026-11-27--m2の独立core副題置換"></a>
## 2026-11-27 — M2的独立核心副标题替换

- 请参见固定 5.4.0 schema/ostf-5.4.0.schema.json 的歌曲定义和 COMPLETE_MANUAL.md 的副标题描述。通过 TypeScript 和 Python 将原始识别符合并并并将现有 /song/subtitle 字符串代替单独的操作添加到公开 API。如果值相同,则返回原件。
- 添加、删除或应用于OSTFP 未存在副标题的输入。建筑型测试、测试案例未进行。接下来,添加副主题编辑的预览。正式发布未完成。

<a id="2026-11-27--m2のostfp曲名編集でのzip32出力容量"></a>
## 2026-11-27 — M2的OSTFP曲名编辑中的ZIP32输出容量

- 基于固定 5.4.0 的 docs/PACKAGE_AND_MIGRATION.md 包装结构,并在两个 SDK 中保存和共享不压缩的 ZIP32 尺寸计算。當變化並沒有確認的對象,預測將返回預測工作長和超過上限的旗帜。當地資產的業務長也包括在計算中。
- 建筑型测试、测试案例未进行。接下来,确认与固定 5.4.0 图表相匹配的文档依赖关系,并开始编辑除了曲名以外的 Core Meta 数据的有限编辑。正式发布未完成。

<a id="2026-11-27--m2のostfp曲名編集プレビューと出力の共通化"></a>
## 2026-11-27 — M2的OSTFP曲名编辑预览和输出共享

- 根据固定 5.4.0 docs/PACKAGE_AND_MIGRATION.md §2 的文档更新处理,并在 SDK 共享,并在每个参考变更后返回 SHA-256。如果有外部资产声明,则将Manifest列入确认对象中。
- 如果有确认对象,则将忽略后值。建筑型测试、测试案例未进行。接下来,我们将以预览处理ZIP32的尺寸和输出限制。正式发布未完成。

<a id="2026-11-27--m2のexpressionとportable-dspを含むostfp曲名再結合"></a>
## 2026-11-27 — 包含 M2 的Expression 和 Portable DSP 的OSTFP 曲名重新连接

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §2、`docs/MUSICAL_EXPRESSION.md` §9、`docs/PORTABLE_DSP.md` 并参见两 1.0 图。在 SDK 的有限输出中,先更新Score 参考,并更新Expression DSP 和 Manifest 文档 链接,以参见 Production。
- 历史、Expression 报告、DSP 的替代列表、Production 的音频模型、扩展等。建筑型测试、测试案例未进行。接下来,分享输出处理,并在预览中发布每份文件变更后的直播。正式发布未完成。

<a id="2026-11-27--m2のproductionのみを持つostfp曲名再結合"></a>
## 2026-11-27 — M2 的 Production 只配备 OSTFP 曲名重新连接

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 参见 § 2 并添加了在 SDK 中的Score、Production、Manifest 的序列集合的曲名编辑输出。保持本地资产和连接。
- 音频模型 `scoreSha256` 主持人扩展被排除在对象中,因为需要单独确认,并添加到预视确认对象中。D6-111、响应范围、API、验证例更新。
- 建筑型测试、测试案例的执行和公开未进行。下面是关于Expression和Portable DSP重新连接的应用范围。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2のローカル素材付きostfp曲名限定出力"></a>
## 2026-11-27 — M2 的本地资产 与OSTFP 曲名限制输出

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 按照第1条、第3条,让两SDK 都能够更新 OSTFP 的曲名和Score 直播。保持资产的通行字符串和连接,并保持三名成员专门的API的响应范围。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理仅生产的包装的有限重组。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2の最小ostfp曲名限定出力"></a>
## 2026-11-27 — M2 的最小OSTFP 曲名限制输出

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 按照 § 1 将原始 ID 连接到 SDK 并返回 ZIP32 更新了 3 名成员的 OSTFP 的 Score 和 Manifest 的 Dajest。原件、原件和未修改的文件工作将保留。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理不变的本地资产和包装的输出。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2のostfp曲名編集影響プレビュー"></a>
## 2026-11-27 — M2的OSTFP曲名编辑影响预览

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 根据第1条、第2条,将与文件通道和JSON Pointer一起报告在两个SDK中影响得分变更时的Manifest原始文档的直播参考。历史和不透明的数据可以被确认。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下次将处理最小OSTFP整合的Score·Manifest的有限输出。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2の独立core曲名編集プレビュー"></a>
## 2026-11-27 — M2的独立Core曲名编辑预览

- 固定 5.4.0 `song.title` 基于M2政策,在两SDK中添加了编辑前后识别和曲名和变点报告的预览。共享相同的字节生成,在实际编辑中重新连接原始识别器。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是对OSTFP Score 变化影响的分数的参考先调查。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2の独立core曲名限定編集"></a>
## 2026-11-27 — M2的独立核心曲名限编辑

- 固定 5.4.0 架构 `song.title` 根据M2的有限编辑政策,两SDK都添加了与原始SHA-256·拜特长相匹配的曲名编辑。只取代相应的 JSON 字符串,保留其他字符和原始字符。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是编辑预览和结果识别。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit-clip-choice依存診断"></a>
## 2026-11-27 — M1的固定Visit Clip Choice依赖诊断

- 固定 5.4.0 `dependencies` 和 `ref` Core Validator 测试与 SDK 的固定Visit 检查共享。如果与Clip Choice的共享依赖有矛盾,则将返回输入位置,并将持有候选人的固定跟踪报告为不响应。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是M2的独立Core标题编辑的原始合并和变更范围。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のclip-choice素材音源識別情報依存"></a>
## 2026-11-27 — M1的Clip Choice Asset 音源、识别信息依赖

- 固定 5.4.0 Core `ref` 查看列表和各个存储位置。兩個 SDK 的獨立 Core Validator 可查看其餘類型的存储 ID 等資產、音源設定、貢獻者和信用、句子圖書館、生成及歷史等。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、外部资产的获取和公开未进行。接下来,我们将讨论固定Visit照会中的依赖解决方案的共享。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のclip-choiceハーモニー歌詞依存"></a>
## 2026-11-27 — M1 的 Clip Choice 和谐 Lyrics 依赖

- 固定 5.4.0 `ref`、`harmony`、`timeline`、`lyrics` 我看见了。在SDK中,保存代码、规模、调节变更、文档、句子、单元和语音依赖的依赖以ID解决。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是对资产、音源设置和识别信息的依赖。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のclip-choice依存参照validator診断"></a>
## 2026-11-27 — M1的Clip Choice依赖参考Validator诊断

- 固定 5.4.0 `dependencies`、`ref`、`clipChoices` 相继Core参见第67条。在SDK中,检查依赖的扫描和参考的重复,并在JSON Pointer上报告当前相应类型的缺陷和模糊。保持非当前的参考,区分不符合的类型。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是关于和谐和lyrics依赖的解决方案。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-clip-choice-validator診断"></a>
## 2026-11-27 — M1 Core Clip Choice Validator 诊断

- 固定 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` 和继承Core §67、§77、Take/Comp §4 参见。在JSON Pointer上报告选项和候选人的参照,重复,与Take Group的所有权竞争,不同组之间的未解决共享。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将检查Clip Choice的依赖参考和状态处理。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore保存済みvisit上書きvalidator診断"></a>
## 2026-11-27 — M1的核心保存Visit上写Validator诊断

- 固定 5.4.0 `takeVisitSelection51` 和继承Take/Comp 参见第 9.1 条。兩個SDK的獨立的Core Validator,有限Plan、Visit、實際來源區域、上記組的重複和Comp参照。使用 Production 相同的处理,在每个输入字段中显示 Plan 和 Visit 的参考错误。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Core Clip Choice的候选人和选择参考诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compクロップ対応validator診断"></a>
## 2026-11-27 — M1的Audio CompCrop支持Validator诊断

- 基于固定 5.4.0 继承Take/Comp §8 的现有克罗普合并连接到 SDK 包 Validator。位相、基因、费德包的差异和部分费德的表达不可能在出口区域的位置显示,并添加合并结果。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试、例的执行、音频编码、公开未进行。下面是处理Core保存的Visit上写的独立Validator诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-comp構成regionメタデータvalidator診断"></a>
## 2026-11-27 — M1的Audio Comp组成区域数据Validator诊断

- 固定 5.4.0 的Production 0.7 Region·audioSource 和继承Take/Comp 参见第 8 条。在 SDK 和候选人和出口的费德总干事,资产参考和宣言框架范围的不一致报告与区域或资产领域的 JSON Pointer。Audio Visit 和测试共享。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、编码、公开未进行。接下来,将基因福特包的克罗普诊断连接到Validator。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compトランジションvalidator診断"></a>
## 2026-11-27 — M1的Audio Comp转换Validator诊断

- 固定 5.4.0 的生产 0.7 `takeTransition51` 基于Take/Comp §8的继承,从两SDK的包Validator获得了宣言窗口,候选人范围,输出重复和保存费德的诊断。共享 Audio Visit 测试,并报告每个 Comp 的第一次不一致性。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将讨论该地区的费德总干事和资产框架范围的详细诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと無音のvalidator診断"></a>
## 2026-11-27 — M1 Core MIDI Comp 笔记链接与无声的Validator诊断

- 固定 5.4.0 `takeNoteLink51` 根据Take/Comp §6、§7的继承,在两个SDK的Core Validator中,将两端链接、组重复、输出Note ID的碰撞和输出门的明显无声侵入报告与JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理Audio Comp的转换窗口、输出重复和费德长的Validator诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcomp実体化済み出力validator診断"></a>
## 2026-11-27 — M1的Comp实体化出力Validator诊断

- 固定 5.4.0 的继承Take/Comp 参见 § 4 、§ 6。在 SDK 中的输出无属、属、区域、保存旗、管理对象的重复使用和 MIDI 输出剪辑的重复报告与 JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Core MIDI Comp的笔记链接和明显无声。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcomp編集マップvalidator診断"></a>
## 2026-11-27 — M1的Comp编辑地图Validator诊断

- 固定 5.4.0 `midiCompRegion51`生產率 0.7 `audioCompRegion51` 和继承Take/Comp 参见第 5 条。在SDK的Core和Production Validator中,编辑地图的差距、重复、范围之外,候选人和Take的响应和无声区之间的参考报告与JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,将处理实体化出力无存在、属、保存时旗的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のtake-group区間validator診断"></a>
## 2026-11-27 — M1的Take Group区Validator诊断

- 基于固定 5.4.0 的继承Take/Comp §3、§4 ,在SDK的Core和Production Validator中,将同一所有者的组重复、同一Take的候选重复、参考和属范围、未属资产的重复报告与JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Comp编辑地图的区域分布和候选参考的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のsectionアンカーと親takeのvalidator診断"></a>
## 2026-11-27 — M1的Section anchor和父母Take的Validator诊断

- 基于固定 5.4.0 的继承Take/Comp §3、§4 ,在Core 和Production 的 SDK Validator 中,将与 JSON Pointer 报告 Section Anker 不一致、Take ID 重复、父母参考的缺陷和循环。分享了重生和测试。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将讨论群体和候选人区域和属范围的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のlive選択と履歴のvalidator診断"></a>
## 2026-11-27 — M1的现场选择和历史的Validator诊断

- 固定 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` 和继承Take/Comp 参见 § 9.2  § 12。在SDK的Core和Production Validator中,与JSON Pointer一起报告现场候选人和重量和历史顺序的诊断。分享了重生和测试。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理Section anchor和父母Take参考诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio保存済みvisit上書きvalidator"></a>
## 2026-11-27 — M1 的 Production Audio 保存 Visit 上写 Validator

- 固定 5.4.0 `takeVisitSelection51` 和继承Take/Comp §9.1 ,两SDK的包Validator保存了音频上写的重复,参考错误,不有效的来源选择和非交叉诊断。返回生产的文档通道和参考位置,设定了默认100,000的工作上限。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是直播政策和历史发生点的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio保存時選択validator"></a>
## 2026-11-27 — M1 的 Production Audio 存储时选择Validator

- 固定 5.4.0 的Production 0.7 和继承Take/Comp § 4–6 的存储时选择诊断,从 SDK 的包 Validator 获得。文件通道,JSON Pointer,对象ID返回,并保持了传统的照明诊断代码。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是关于Audio Visit上写的参考诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-take-group-validator"></a>
## 2026-11-27 — M1 Core Take Group Validator 可供使用

- 固定 5.4.0 的继承Take/Comp §4 和 §5 符合的限制Validator 添加到两SDK。通过诊断代码和 JSON Pointer 返回组、Comp ID、所有权跟踪和存储时选择问题,并共享有限Visit 查看和测试。
- STATUS、D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来将Production Audio存储时选择诊断连接到包Validator。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のtake-group識別子と保存時選択"></a>
## 2026-11-27 — M1 的 Take Group ID 和保存时间选择

- 固定 5.4.0 的继承Take/Comp 参见 § 4·§ 5。在 SDK 的 Core Visit 照明中,无论跟踪的实现政策如何,都要检查组 ID、所有者跟踪、保存时的Comp 参考。除了现有音频诊断之外,还检查了集团所有渠道的缺陷和种类违规。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,Validator将处理Take Group的诊断和发生点。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のtake-group-live選択と選択履歴"></a>
## 2026-11-27 — M1 的 Take Group Live 選擇與選擇歷史

- 固定 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` 和继承Take/Comp 参见 § 9.2  § 12。在SDK中,检查现有现场候选人和重量、历史顺序,并保持历史的删除ID。共享音频直播和测试。
- 如果有限的候选体重总数超过数字范围,则音频直播选项将以最大重量调整比例。D6-111、响应范围、API、验证例更新。
- 建筑型测试、测试案例的执行和公开未进行。下面是处理Take Group的识别和存储时选择的一致性。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-take区間所有"></a>
## 2026-11-27 — M1 的 Production Audio Take 區域所有

- 固定 5.4.0 的生产 0.7 `audioTake51`、`audioTakeGroup51` 和继承Take/Comp 参见 §3·§4。在两个SDK中,检查相同的Take内候选人、相同频道的组、未属区域和组的半开放间隔的重复。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是直播选项和历史的当前和过去参考。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compクロップのフェード包絡"></a>
## 2026-11-27 — M1的Audio Comp克洛普的Fed包装

- 固定 5.4.0 的Production 0.7 RegionFeed 规则和继承Take/Comp 参见第 8 条。兩個SDK的原始福德是否會保持在電力中,或者因為切断了一部分燈,並且不能用現有區域的福德表達。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试、例的执行、音频编码、公开未进行。下面是关于Audio Take中的候选区之间的重复和频道内的组范围。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compクロップのゲインと端数フレーム"></a>
## 2026-11-27 — M1的Audio Comp克罗普的基因和端数框

- 固定 5.4.0 的 生产 0.7 区域 `gainDb` 和继承Take/Comp 参见第 8 条。兩個 SDK 將保存基因一致和可計算的理想框範圍返回分別項目。点数以准确的字符串组返回,不会进行旋转或保存数据的更新。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试、例的执行、音频编码、公开未进行。接下来,我们将讨论原来的Fed包的维持和表达可能性。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-compクロップ照合"></a>
## 2026-11-27 — M1的Production Audio Comp

- 基于固定 5.4.0 的Production 0.7 和继承Take/Comp §8 ,在两个SDK 相应的单个候选人无转换区域输出。fit 是开始位置和速度,native 是按 tempo 积分检查开始位置和疲劳考虑后结束位置。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、编码、公开未进行。接下来,我们将讨论基因和端数框的近似披露。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-comp構成regionの素材範囲"></a>
## 2026-11-27 — M1 的Production Audio Comp 配置区域的资产范围

- 基于固定 5.4.0 的Production 0.7 Region·audioSource 和继承Take/Comp §8 检查候选人和全输出组范围,总费德长和宣言框范围。共享现有资产框架上限测试。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、编码、公开未进行。接下来,我们将处理native/fit的克罗普位数和利率测试。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproduction-audio-comp線形出力フェード"></a>
## 2026-11-27 — M1的Production Audio Comp线形输出费

- 固定 5.4.0 的Production 0.7 Region 和继承Take/Comp §8 基于,在 SDK 两者 `regions` 出力重复、宣言窗、费德总裁一致检查。音频和存储值不会改变。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理该地区的费德总干事和存码资产的范围。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproduction-audio-compトランジション窓"></a>
## 2026-11-27 — M1的Production Audio Comp转换窗口

- 固定 5.4.0 的生产 0.7 `takeTransition51` 和继承Take/Comp 参见第 8 条。在两SDK中,检查转换窗口的连接点,两个候选人的源点范围,窗户之间的重复和输出模式的整合。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理实体化区域的重复和保存费德的整合。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-comp編集マップ"></a>
## 2026-11-27 — M1的Production Audio Comp编辑地图

- 固定 5.4.0 的生产 0.7 `audioComp51`、`audioCompRegion51` 和继承Take/Comp参见第5条第6条。兩個SDK的Audio Visit 會議保存的Comp的整個區域覆蓋,檢查候選區域的參考和區域內包,源與出口的無合併。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,检查过渡窗口的连接点、候选范围和输出模式。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 的 Production Audio Take Group 安卡和父母参见

- 固定 5.4.0 的生产 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` 和继承Take/Comp 参见 §3·§4。与Core MIDI在SDK中分享了 Section anchor的交叉、父母参考的集体内解决和循环测试。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是Audio Comp编辑地图的区域、候选参考和转换界限。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の保存済みproduction-audio-visit上書き"></a>
## 2026-11-27 — M1 保存的Production Audio Visit上写作

- 固定 5.4.0 的生产 0.7 `audioTakeGroup51`、`takeVisitSelection51` 和继承Take/Comp 参见第 9.1 条。在 SDK 中,还可以检查存储在另一个有限Plan/Visit 中的 Audio Comp 上的字体。在Core和Audio上分享了组一致性和源区之间的测试。
- 修正了源区之间的共通化和偏离的音频区间助理的参考,并将Visit总干事和照会Tick变成另一个变量。D6-111、响应范围、API、验证例更新。
- 建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理Audio Take Group的Section anchor、父母参考和Audio Comp地图。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の保存済みcore-midi-visit上書き"></a>
## 2026-11-27 — M1 保存的 Core MIDI Visit 上写

- 固定 5.4.0 `takeVisitSelection51` 并参见集成手册的继承Take/Comp §9.1。兩個SDK,固定跟踪保存的有限計劃/訪問,組重複,Comp参照和來源區間的交叉檢查。源区解决方案与现有Audio Visit 图像共享。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,将同等测试应用到Production Audio Take Group的存储上文。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Core MIDI Take Group 安卡和父母参见

- 固定 5.4.0 `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` 和統合手冊的繼承Take/Comp §3·§4 參考。在SDK中,检查安卡的参考解决方案和源区之间的交叉,组内父母的参考和循环。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,包括其他有限计划在内的保存时Visit上写的参考检查。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-takecomp-clip重複"></a>
## 2026-11-27 — M1 Core MIDI Take/Comp Clip 重复

- 固定 5.4.0 `clip`、`midiTake51`、`midiComp51`、`midiTakeGroup51` 和整合手册的继承Take/Comp参见 §3、§4、§6。
- 兩個SDK的固定訪問會,檢查同一Take內的候選人、同一Comp內的出口、同一Track的團體之間的重複以及與不屬於的Clip的半開間隔。保持保存顺序。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理 Section 安卡,父母Take 参考和循环,以及剩余的Comp 输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit入口bank-select"></a>
## 2026-11-27 — M1固定Visit入口银行选择

- 固定 5.4.0 `controlChangeEvent`、`programChangeEvent` 和統合手冊的繼承Core §86·§92 參考。在两个SDK中,每个输入的程序变更,将相同逻辑路径的前进CC 0、32连接起来,区分缺陷和顺序的冲突。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是Take和Comp的Clip区之间的重复,以及剩下的Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit入口midi値"></a>
## 2026-11-27 — M1的固定Visit入口MIDI值

- 固定 5.4.0 `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` 和統合手冊的繼承Core §86·§92 參考。在两SDK的入口列表中,报告逻辑路径和参数的最终输入值,并将最大顺序密钥的冲突视为未解决。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理银行选择和程序变更的响应,以及剩余的Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit入口midi順序キー"></a>
## 2026-11-27 — M1的固定Visit入口MIDI顺序密钥

- 固定 5.4.0 的 MIDI 事件定义和集成手册的继承 参见 Core §86 和 §92 。报告 CC、Program Change、Pitch Bend 的序列密钥,记录在连续区域之间的输入中,并在相同的逻辑路径上区分冲突和路径未解决。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理入口所描述的状态和剩下的Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit-midi論理経路"></a>
## 2026-11-27 — M1的固定Visit MIDI逻辑路径

- 固定 5.4.0 `midi`、`midiBus`、`trackMidi` 和统一手册的继承Core参见 §82-84,§92和§96。
- 兩個SDK的初始狀態警告,報告論理巴士的参考狀態和實用渠道。保持事件的存储值,并补充单频道跟踪错误。物理端口和设备的状态保持不解决。
- D6-111、响应范围、API、验证例更新。SDK建型测试、测试、例案的执行和公开未进行。接下来,我们将处理入口Tick中所描述的事件顺序和Comp输出剩余的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと明示的無音"></a>
## 2026-11-27 — M1 Core MIDI Comp 笔记本链接与清晰无声

- 固定 5.4.0 `takeNoteLink51` 基于Take/Comp §6、§7的统一手册继承,在两SDK中检查笔记链接的两端和组重复,输出门和无声区之间的交叉。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,MIDI Bus和频道的解决方案,明确的初始状态,Comp输出的剩余意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-compマップ検査"></a>
## 2026-11-27 — M1 Core MIDI Comp 地图测试

- 固定 5.4.0 `midiCompRegion51` 并参见集成手册的继承Take/Comp §5。
- 兩個SDK的固定訪問清單,檢查Comp地圖的整個區域間覆蓋、保存順序、來源的Take/Clip属性和區域內包、silence的参照禁令。
- D6-111、响应范围、API、开发人员确认例更新。建筑型测试、测试案例的执行和公开未进行。下面是按照第6条、第7条的笔记链接和明确无声检查,MIDI路径和初始状态诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の外部midi初期状態の警告"></a>
## 2026-11-27 — M1的外部MIDI初始状态警告

- 固定 5.4.0 Core `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` 并参见集成手册的固定Visit的发音和切断规则。
- 兩個SDK的固定訪客會議將在連續區域開始之前的對象事件分開為外部MIDI初期狀態警告。目前,Tick的事件列表和原件保持。
- D6-111、API、响应范围和开发人员确认例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Comp地图的参考、区域验证以及明确的MIDI路径、初始状态的照明。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit-clip-choice選択"></a>
## 2026-11-27 — M1 的固定Visit Clip Choice 选择

- 固定 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` 和整合手册的继承Core参见第67条,第77条。
- 在SDK中处理当前的明确候选人和null,保持Clip存储时有效状态。如果多个群体参见非当前或相同的剪辑,则将相关固定跟踪报告为不响应。
- D6-111、响应范围、API、开发人员确认例更新。建筑型测试、测试案例的执行和公开未进行。下面是对外MIDI的初始状态和Comp输出的意义验证。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1の固定visit-core-midi-comp選択"></a>
## 2026-11-27 — M1的固定Visit Core MIDI Comp选择

- 固定 5.4.0 Core `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` 和整合手册的继承Take/Comp参见第6条,第9.1条。
- 兩個SDK的固定Visit照明保存時Comp、Plan/Visit不同Comp、清晰無聲解決,處理實現的Clip的Note門和MIDI引用。保持原始和保存旗帜。
- D6-111 更新了 SDK 兼容范围、API 和开发人员确认例。建造、类型检查、测试、确认例的执行、音声处理、公开未进行。
- 下面是由继承Core §77的Clip Choice选择解决方案,外部MIDI初始状态,Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のfixed-visitノートゲートとmidi参照"></a>
## 2026-11-27 — M1的固定访问笔记门和MIDI参见

- 固定 5.4.0 的 Core Track、Clip、Note、midiEvent 定义和集成手册的固定Visit 中的发音、连续连接和切断。
- 在SDK中,检查指定的Tick的门和MIDI参考,并区分连续区域的持续、切断、有条件的可能性和未活跃的对象笔记。Core Take/Comp 和 Clip Choice 的对象跟踪可在本报告中列出不符合的列表。
- D6-111,API,手册和例子更新。建筑型测试、测试、音声、MIDI输出、例子的执行和公开未进行。
- 接下来的时间将处理Core侧有限Visit的Take/Comp输出、Clip Choice和MIDI初始状态。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の有限visit-core-track入力条件"></a>
## 2026-11-27 — M1的有限Visit Core Track输入条件

- 固定 5.4.0 的 Core 5.4.0 performancePlan、visitPart、Track.enabled 定义和集成手册的有限Visit、Production 频道和音源的独立性。
- 在 SDK 的有限Visit 通讯中,Track 的有效状态、Part/默认实施政策、兼容频道和Solo Master 路线旗帜将返回。Score 独立处理输入和生产区。
- D6-111、API、手册和验证例更新。SDK 构建、类型测试、测试、例子执行、音频处理、公开未进行。
- 接下来的会议将讨论在 Fixed Visit 中使用的Clip 的有效性和 Notes/MIDI 事件的发音和切断界限。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の有限visit内tickとproduction再生前提の合成"></a>
## 2026-11-27 — M1的有限Visit内Tick和Production再生前提合成

- 固定 5.4.0 的继承Take/Comp §9.1 和 Production 重新输入 §24.1–3 见。
- 在兩個SDK中,Visit 相對的 Tick 被描述為原來源Tick,並將選擇Comp 的 Tick 分數和當時的Production 狀態列入同一圖片。管理区域存储时只在阅读时写上图,并保持普通区域的自动化和存储数据。
- D6-111,API,开发者手册和例子更新。建造、类型检查、测试、例子执行、语音处理、公开未进行。
- 下次,有限Visit的Score由Track输入条件将与Production Region独立跟踪。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のsolosolosafeソース選択"></a>
## 2026-11-27 — M1的Solo/SoloSafe源选择

- 固定 5.4.0 集成手册的继承 参见Production §22.1–3 并记录了旧可携带选举候选人的位置在 6.0 草案。
- 在SDK中,从指定的Tick的输出和有效的Send到Solo bus的接入,反映了Track/audioTrack的Solo和SoloSafe。選擇後的主路候選人和關鍵信號候選人報告,並且不確定實際信號或聽力。
- D6-111,API,开发者手册,确认例子更新。建造、类型检查、测试、例子执行、语音处理、公开未进行。
- 下次将有限Visit的选择、源位数和指定Tick的Production状态结合在一起。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の指定tickの出力センドサイドチェーン"></a>
## 2026-11-27 — M1 指定 Tick 的输出、Sand 侧链

- 固定 5.4.0 集成手册的继承 参见生产的mute Sidechain 自动化规则和 § 22.3 的候选人描述。
- 两个SDK指定Tick报告输出/Sand/侧链的局部条件添加。连接Sendenabled、mute、followMute、设备enabled,并检查音频输出路径的master到达。根据条件可用,但通常不添加输出路径。
- D6-111,API,开发者手册和例子更新。建造、类型检查、测试、验证例、音频处理的执行、公开未进行。
- 下次将讨论Solo/SoloSafe的来源选择和侧链和主机信号可用性之间的差异。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1の指定ソースtick再生前提"></a>
## 2026-11-27 — M1 的指定源Tick 重生前提

- 固定 5.4.0 继承 生产自动化 Take/Comp 保存时选择和docs/PORTABLE_DSP.md §2 的有效/Bipass 规则见。
- 兩個SDK都加入了單一源Tick保存選項、區域/渠道轉換機器控制的閱讀專門合成。检查普通区域的混合解除和动态启动的设备的直接资产前提。频道穆特将独立报告资产的需求。
- D6-111、API、手册和验证示例更新。依赖引入、建造、型检、测试、音声处理、公开未进行。
- 接下来的时间将跟踪实用路由条件,包括Send有效值和侧链的followMute。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のソースtick-productionオートメーション"></a>
## 2026-11-27 — M1 源 Tick Production 自动化

- 固定 5.4.0 集成手册的继承 生产自动化和 §24.3, Take/Comp 管理区域规则, 生产 0.7.0 的自动化和自动化目标。
- 在 SDK 中,从源Tick 返回点、维持、线形补充和静值。在第一点之前,明确了OPAC设备值或区域区外的值,拒绝对象的模糊性、重复列点、类型和值区的不一致性。
- D6-111,API,手册和使用例更新。建造、类型检查、测试、例子执行、音频处理、外部公开未进行。
- 接下来的评估值将与频道/区域突变和设备选择相匹配,并符合指定的时间的播放前提。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のnative位相とフレーム窓枯渇"></a>
## 2026-11-27 — M1的native位面和框窗枯燥

- 固定 5.4.0 的 Take/Comp §9.1 , 集成手册的旧Production §24.2 , Core 5.4.0 速度, Production 0.7.0 audioSource 参见。已在 D6-111 中记录了前候选人的状态。
- 在 SDK 中,从区域的原始开始开始积累原速率,并报告原型模式的理想框架位置和宣言窗口的枯燥。分析的Binary64 BPM的合理数操作,显示速度不明、甲状数据不足、准确度上限。
- D6-111、API、开发者手册和预期值更新。SDK 构建、型检、测试、验证例、音频处理、公开未进行。
- 下次处理Production自动化的源Tick评估,以及在第一点之前未解决的设备值。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のvisit境界とfitモードの理想フレーム位相"></a>
## 2026-11-27 — M1的Visit界限和Fit模式的理想框架位置

- 查阅了 5.4.0 的 docs/COMPLETE_MANUAL.md 中 Take/Comp 第 9.1 节和继承的 Production“Performance Plan re-entry”第 24.1–2 节，以及 Production 0.7.0 中的 audioRegion。
- 在 SDK 中,报告原源区、Visit内相对Tick、连续、切断、Visit开始。使用区域的原始位置,计算Fed评估Tick Offset和Fit模式的理想框位置的准确分数。Native 模式将返回原始框窗口。
- D6-111,API,开发人员手册和预期值更新。SDK 构建、类型测试、测试、例子执行、音频处理、外部披露未进行。
- 下次为native模式积累原源 tempo,并确定框窗口枯燥。接下来,我们将处理源Tick的Production自动化。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の自由ライブcomp選択"></a>
## 2026-11-27 — M1的自由直播Comp选择

- 固定 5.4.0 的docs/COMPLETE_MANUAL.md 继承Take/Comp §9.2 和 Production 0.7.0 的takeLiveSelection51 和takeLiveCandidate51 见。
- 在 SDK 中,您可以选择 Fixed、Manual、Cycle、Random 和 Weighted。检查候选人ID、重量和主机输入。如果没有所需的启动号码、提取值或未找到指定的Comp,则有理由返回保存时选项。没有启动、保存旗帜更新或有限Visit的更改。
- D6-111、API、开发者手册和代码例子更新。SDK 构建、类型测试、测试、例子执行、音频处理、外部披露未进行。
- 下次将继续处理有限Visit的连接、切断界限和源时及位相,明确重复处理的前提。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の有限visitと音声compのソース区間"></a>
## 2026-11-27 — M1 的有限Visit 和音频Comp 的源区

- 在固定 5.4.0 的docs/COMPLETE_MANUAL.md 中继承Take/Comp §9.1–2,Core 5.4.0 的performanceVisit・performancePlan,Production 0.7.0 的takeVisitSelection51 和audioTakeGroup51 见。
- 并添加了两个SDK的API,指定有限Plan/Visit。将清晰的写作和保存选项与无音区分,并在非连续的源区内投影通常区域和选择Comp的实体化输出。将交叉定数设置为上限,保存时数据不会改变。
- D6-111,API,开发者手册更新。SDK 构建、类型检查、测试、验证例的执行、音频处理、外部披露未进行。
- 接下一次,我们将检查自由直播选择的政策,并处理Visit边界的源状态、位置和自动化。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のネイティブ装置状態と保持レンダー"></a>
## 2026-11-27 — M1的原始装置状态和维护雷达

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §2·§13,docs/COMPLETE_MANUAL.md 的继承设备状态规则,Production 0.7.0 的stateAssetId 和 Portable DSP 1.0.0 的 RenderAlternative 见。
- 在 SDK 中,报告设备状态的pluginState 用途和连接,保存时的 native 选择的必要性。保留列表将结合 Production Pin、设备、图、资产、区域源频道和Tick 范围,并将保留时的区域选项结合起来。
- D6-111,API、使用例和手册更新。建造、型检、测试、使用例的执行、音声处理、公开未进行。
- 下次讨论有限Visit的选项上写和直播选项规则。实际播放、替代列车配置、原信号阻止的完整检查、正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の保存時audio-region選択と素材前提"></a>
## 2026-11-27 — M1 存储时 Audio Region 选择和资产前提

- 固定 5.4.0 的 docs/COMPLETE_MANUAL.md 中的继承Take/Comp “Materialized output, saved flags and atomicity” § 6 , Production 0.7.0 的 audioRegion、audioTakeGroup51、audioComp51 见。
- 兩個SDK的保存時播放前提,加入了普通非穆特區和選擇Comp的實體化出口的直接資產檢查。区分候选人、非选项的Comp输出、突变的普通区域,并报告参见和保存旗帜的矛盾。在选择中,DSP将结合现有设备的不同结果。
- D6-111,API,手册,例子更新。构建、测试、测试、例子执行、音频处理和在GitHub上发布的信息未进行。
- 接下一次将合并本地租赁器的设备状态和替代租赁器的历史,然后处理Visit/Live选择和时间条件。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproduction宣言ルーティング"></a>
## 2026-11-27 — M1的生产声明路由

- 固定 5.4.0 的 docs/COMPLETE_MANUAL.md 继承的Production 输出、Send 侧链规则和 schema/ostf-production-session-0.7.schema.json 的频道、Send 侧链连接。
- 在 SDK 中的两个输出、Send 和 Side Chain 连接的声明图表。记录了参考和设备所有与对象类别的不一致性,并检查了 5.4 声明循环,包括无效设置的边缘。路由时间不评估。
- D6-111 更新了 API 参考、开发人员手册和使用例。建造、类型测试、测试、使用例的执行、公开未进行。
- 接下来的时间,你会确定选择的路由方式和实际的音频区域的播放前提,并将其区分为只剩下的替代资产。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproductionスロットと必須サイドチェーン"></a>
## 2026-11-27 — M1的生产插槽和必需侧链

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §2–3,docs/COMPLETE_MANUAL.md 中继承的Production 设备和侧链规则,以及Production 0.7.0 的 channel/SidechainConnection。
- 在 SDK 中,使用 DeviceIds 识别可携带设备的插槽,并将 Effect/utility 的图形宽合并。检查 targetPortId 的准确响应、音源、宽度、重复和禁用设置,并报告缺乏有效连接的必需端口。
- D6-111,API,开发者手册添加。SDK 构建、类型测试、测试、例子执行、音频处理、公开未进行。
- 下次将生产的输出路线、桑德和侧链依赖合并,以确认循环和选择时的重复要求。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のdsp型付き接続と瞬時循環"></a>
## 2026-11-27 — M1 DSP 型连接与即时循环

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §3–4 和 schema/ostf-portable-dsp-1.0.schema.json 的 Channels、InputPort、Connection 节点的定义。
- 在SDK中,选择图的信号类型、宽度、端点和名称端口、必需输入、本输出的连接进行检查。除即时依赖外,在正框延迟进入周围,检测所有节点的循环。出力祖先使用原始线路。
- D6-111 和 API 手册添加了预期值。只有源创建和参考,建筑、型测试、测试、例子执行、音频处理、外部公开未进行。
- 下次将Production频道与选择设备的插槽宽连接,检查侧链端口ID宽和必需输入。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のportable-dspデバイス選択と出力依存"></a>
## 2026-11-27 — M1 可携带 DSP 设备的选择和输出依赖

- 固定 5.4.0 docs/PORTABLE_DSP.md §2–4·§11.2、生产 0.7.0 设备和可携带 DSP 1.0.0 连接样品播放器的定义。
- SDK 添加了静态可携带选项和图形ID、角色、生产线的合并、连接端点和图形输出测试以及输出先祖列表。5.4 按照所有节点的评估,选择图中的资产参见不会被输出先祖削减。在有效的Bipass中保持。样品玩家的声明圈区也被检查。
- D6-111、API、手册、使用例更新。只确认源。建造、型测试、测试、例子执行、音频编码、外部公开未进行。
- 接下来的次要检查端点的信号类型、宽、必需端和延迟除外的即时因果顺序。接下来,将其扩展到生产频道和侧链。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のdsp素材メタデータとグラフ範囲"></a>
## 2026-11-27 — M1 的 DSP 资产 甲状数据和图表范围

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §9.3 、§11.2、可携带 DSP 1.0.0 的 Kernel、SamplePlayerNode 图形定义、Production 0.7.0 的 audioSource 定义。
- 在SDK中,外部FIR指数的声明工作长、样品播放器和音频IR的速度频道源框区之间进行检查,并以独立的结果报告连接状态。直接的资产参考中添加了 DSP 图标 ID,并在使用例中添加了图标 ID 列表。
- 更新 D6-111 和 API 开发者手册。只有源确认,依赖安装、SDK 构建、型测试、测试、例子执行、音频编码、公开未进行。
- 接下一次,我们将跟随Production设备的列表选择和图表内线,并检查每个操作的资产包。样品播放器的旋转区域也加入了测试对象。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のexpressionportable-dsp素材参照"></a>
## 2026-11-27 — M1 的Expression、Portable DSP 资产

- 固定 5.4.0 的 docs/MUSICAL_EXPRESSION.md、docs/PORTABLE_DSP.md、docs/PACKAGE_AND_MIGRATION.md §3–5 和每个 1.0.0 方案的词汇、修正、证据、FIR 样品播放器、替代音频。
- 兩個SDK的OSTFP測試結果,加上参照元JSON Pointer、對象文件、資產類型、ID、束縛狀態。没有宣言、种类不一致、无束缚、无生产、无生产线的区别。明确的皮因和实体的矛盾,如往常拒绝。
- D6-111 记录了参见点的检查和操作依赖包的区别。在使用例中显示参考结果,并添加了使用固定DSP例的预期值。建筑型测试、测试案例的执行和公开未进行。
- 下次将指数长和Production的样品数据与参考点相匹配,并将其范围限于所选择的图表和处理所需的资产。正式标准和SDK,发布的准备仍在继续。

<a id="2026-11-27--m1の素材台帳とreproducibility依存関係"></a>
## 2026-11-27 — M1的资产记录与Reproducibility依赖关系

- 固定 5.4.0 的 docs/PACKAGE_AND_MIGRATION.md §3–5,docs/REPRODUCIBILITY.md 的资源和处理依赖规则,继承包的资产绑定规则,Core、Production、Generation、Expression、DSP、Reproducibility 的固定方案。
- 在两SDK中,即使不受Manifest的约束,也会检查每份文件的ID重复、路基特、类型、用途、必需的比特甲数据。返回无束力的声明。Reproducibility 的资源依赖于同一记录中的存在、重复和循环。
- D6-111 记录了用途依赖封闭的思维方式和Production renderedAudio/Manifest 用途的图像挑战。添加了与无关的Core Asset的确认例子。建造、类型检查、测试、例子执行、公开未进行。
- 下次跟踪Expression和Portable DSP实际上引用的资产,并确定操作所需的依赖。所有依赖包,正式标准和SDK的发布准备仍在继续。

<a id="2026-11-27--m1のunicode-zipパス比較"></a>
## 2026-11-27 — M1的Unicode ZIP通道比较

- 固定 5.4.0 的继承手册“OSTF Project Package 1.1”§2、Manifest 1.4.0 的 #/$defs/path、Unicode 15.0.0 CaseFolding 和UAX #15 参见。
- 兩個 SDK 添加了 UTF-8 與 11 位,分配的 Unicode 15.0.0 尺寸值和 NFC 測試,固定案例文件夹的名稱衝突和先祖檔案測試。中央和地方的名字是生工作,Manifest完全一致。
- 在带的CPython中检查了Unicode数据版本,并在tools/build_unicode_paths.py中创建了两种语言的比较数据。并将 Unicode 许可证列入每个 SDK。SDK的构建、类型测试、单位测试、使用案例和匹配测试的执行、公开未进行。
- 接下来的时间将处理公司资源声明和未解决依赖,并明确资产依赖关闭。ZIP的其他字符代码、附加字段、可变长度、ZIP64、伴侣完整检查、正式标准和SDK的发布准备仍在继续。

<a id="2026-11-27--m1のmanifest構造と補助文書の照合"></a>
## 2026-11-27 — M1的Manifest结构和辅助文件的合并

- 固定 5.4.0 schema/ostf-package-manifest-1.4.schema.json 的路径 每个描述字符allOf,docs/PACKAGE_AND_MIGRATION.md §1–2,继承手册的辅助文件位置,参见每个辅助格式的路径识别字符。
- 兩個 SDK 都添加了Manifest 1.4.0 的關閉路線描述、必須鍵、任意和外部資產的任意 SHA-256 測試。Generation Exchange 1.0/1.1、Efficient Exchange 1.0、Implementation Profile 1.0 和 Lite 1.0 的辅助文件在角色、宣言版和实体识别符的结合下保持不透明。
- D6-111 更新了 SDK 文件,并添加了一例形式识别器不一致的例子作为作者创作的确认案例。依赖引入、建造、类型检查、测试、例子执行、外部公开未进行。6.0 格式和 SDK 尚未完成。
- 接下来,选择用于Unicode的ZIP通道比较的案例文件夹的定义和数据版本,并将其与SDK相结合。附加字段和合作伙伴的含义检查,资产依赖关闭后续。

<a id="2026-11-27--m1のデータディスクリプタとzip64"></a>
## 2026-11-27 — M1 数据显示器和 ZIP64

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 第1和 `docs/COMPLETE_MANUAL.md` 基于其继承“OSTF Project Package 1.1”§2、PKWARE APPNOTE §4.3.9、§4.3.14–16、§4.5.3 ,在两SDK中实施了与数据显示器相匹配的处理,无论有签名。中央指南、CRC、仓库主管和部署主管一致时,只能继续前进。
- 单磁盘固定长的ZIP64终端记录,路由器,成员添加0x0001额外的字段,64位磁盘。保持数字上限和部署前范围检查。Unicode 通道、其他附加字段、可变长 ZIP64 终端和多磁盘不适用。更新 D6-111。
- `examples/sdk/author_ostfp_descriptor.py` 添加了小型ZIP32和会员单位ZIP64输入生成例子。编写代码、规格、文件和源确认。SDK和生成案例的执行、建造、型测试、测试、合适验证、公开未进行。
- 接下来,我们将以两种语言查看Manifest 1.4.0的关闭对象领域类型和已知的辅助文件。接下来,我们将讨论Unicode的路径比较和资产和合作伙伴的依赖包。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のostfp読込m2の参照検査score投影"></a>
## 2026-11-27 — M1的OSTFP阅读,M2的参考测试,Score投影

- 基于固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` 继承“OSTF Project Package 1.1”§2-6和Core的歌曲参考规则,`docs/SDK_CONTRACT.md` 二、四、六、八、`schema/ostf-package-manifest-1.4.schema.json`、`schema/ostf-5.4.0.schema.json`、`schema/ostf-production-session-0.7.schema.json` 目前的各个公司。
- 兩個 SDK 都加入了 ZIP32 中央目錄、地元頭部會員範圍、Stored/Deflate、CRC-32、顯示的檔案會員數、開放量最高限、Manifest 1.4.0 和 Core 5.4.0 的會員範圍。SHA-256 和资产管理员确认,并通过文件通道、类型、ID 解决明确的关联。保留元ZIP和每个成员的完整字符串,并显示不透明的文件和未解决的外部资产。
- 開始 M2 並從歌曲地圖資料中檢查向 Melody Track Lyrics 文書的参考。作为转换器的第一条路径,我添加了Score投影到Core 5.4.0,留下旧OSTFP和遗弃成员列表。编辑、Lite 转换、旧版转换未实施。
- D6-111 记录了 Unicode Pass 的比较规则和 ZIP 功能的响应范围。现行安装仅限于没有ASCII通道、附加字段和数据显示器的单磁盘ZIP32。SDK 版本和原始文件的格式识别器保持。
- 工作仅用于阅读固定文件、计划和本地来源,编写代码、文档和使用例子。SDK 安装、构建、类型测试、测试、例子执行、计划验证、相互操作、DSP 和 AI 执行未进行。GitHub 和包装发布也没有进行。
- 下次将与签名/无数据显示器和ZIP64的小固定例子相匹配,并扩展SDK的地质测试。接下来,处理完整的Manifest结构,Unicode通道,伴侣的意义和必需处理要求,资源封锁。M2在Core上增加了参考和时间测试后,实施了未经旧的黑客的有限编辑。C++/Rust 是 Studio 的实代码和主机界限的确认。正式发布6.0 SDK 尚未完成。

<a id="2026-11-26--m0完了m1の入力検査と原本保存"></a>
## 2026-11-26 — M0 完成、M1 输入测试和原始保存

- `python` 和 `py` 因为我无法使用PowerShell。 `Get-FileHash` 和 `Expand-Archive` 我用了。固定ZIP的SHA-256、长度和89文件的所有SHA-256、长度和总文件数量 `baseline.lock.json` 我同意了。以前的ZIP没有改变。
- 5.4.0 的依据是 `reference/ostf-5.4.0/` 是的 `docs/SPECIFICATION.md` §1–3、`docs/SDK_CONTRACT.md` 二、四、八、九、`docs/IMPLEMENTATION_PROFILES.md` 3、第6至9条,`docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` 继承人OSTFP §1 - 2 ,`schema/ostf-5.4.0.schema.json` 路线和 `song/timeline/harmony/lyrics` 定义。下一篇: 宣言的进程 `schema/ostf-package-manifest-1.4.schema.json` 要看见。
- TypeScript 和 Python 添加了 Core 5.4.0 的曲名、PPQ 获取、输入上限、重复密钥、数字、必备收藏的测试、原始保存例和OSTFP 初始标题的测试。Validator 的输入测试和 Converter 也使用的字节保持的共同基础,格式间转换尚未实施。
- D6-110 提出了测试、合适判断、原始保存和转换结果的意义。SDK API、开发者手册和 5.4 全参考手册样本的参考路径。6.0 的原始格式和图表识别器尚未确定。
- 按照启动指示,SDK安装、构建、类型检查、测试样本执行、计划验证、DSP、AI执行未进行。Git 命令无法使用,即时下载此文件夹 `.git` 我无法确认。外部公开未进行。
- 接下来,将ZIP中央目录与本地标题结合起来,并在部署之前限制会员数量、通道、压缩方式和尺寸。阅读 Manifest 1.4.0,确认声明与实际数据一致,然后发布Score和资产。接下来,Core的完整结构、参考检查和Lite的明确转换。C++/Rust 是在 Studio 的真实代码和连接条件确认后开始。

<a id="2026-11-26--starter-010の作成"></a>
## 2026-11-26 — 创建 0.1.0 入门包

<a id="実際に作成したもの"></a>
### 真正创造的东西。

- 原始 5.4.0 ZIP 和 ZIP 89 存储文件的字符识别信息。
- 6.0的开发拖拉机,19计划的继承和判断计划。
- TypeScript/Python 的小SDK 模型和未来的使用例和测试。
- Codex的开发规则、初步、重新启动的普朗普特、逐步发展计划。
- 標準資料開發的補助工具,來源分配的ZIP包裝工具。

<a id="実行の記録"></a>
### 执行记录

阅读文件、创建文件和来源、标准文件的拜特识别信息计算、分发文件列表和ZIP创建。基准ZIP的身份是基于保留的工作识别信息。

SDK 的安装、构建、测试、类型检查、计划验证、DSP 雷达、AI 生成和交换服务没有运行。目前尚未在用户的Codex环境中运行标准文件部署工具。

<a id="現在の未完了範囲"></a>
### 目前未完成的范围

原始6.0格式确认、17种音乐SDK合同API、5.4 Core/OSTFP的SDK下载和保存、相互转换、音乐意义验证、DSP生成的实用处理、集成到工作室、远程发布未完成。SDK 中的字符串处理并不意味着这些功能已经完成。

<a id="次に行う具体的な作業"></a>
### 接下来的具体工作。

`prompts/START_CODEX.ja.txt` 准备 M0 到起点,并实施 M1 的 5.4 阅读、保存和写出。请不要从单一变名或同时扩展到所有语言开始。

<a id="次の作業記録の書式"></a>
## 下一篇 工作记录

每個工作中,請記下下列。`STATUS.json` 并将 API 连接表更新。

- 工作日及目标的米尔石
- 参见的准确版本、文件节。
- 已修改的文件和实施范围
- 實際執行的命令和結果(沒有執行未執行)
- 未实施、未验证、应对、环境依赖范围
- 具体的判断,如果需要的话,最小的具体例子。
- 接下来的最小集合

不要自动添加日期或成功结果,而是记录实际工作内容。

[离线参数均衡器](../sdk/portable-dsp/README.md#parametric-eq-wav) · Windows x64 上三项测试通过。按 37 帧和 512 帧分块的输出逐字节一致。

在 Windows x64 上，C++ 均衡交叉淡化以 37 帧和 512 帧分块时，192,000 帧立体声输出一致。尚未验证硬件播放。

立体声和乒乓延迟通过 Windows x64 的脉冲及 PCM16 检查。两个六秒输出的最大残差均为 0.75 个 PCM16 单位。

在 Windows x64 上验证了九组速度与时值的 PCM 输出。十三条无效命令均未生成 WAV。

Windows x64 上两组磁带延迟输出与独立计算的误差均小于一个 PCM16 单位。零湿声保留原始采样。

Windows x64 上三组合唱输出与独立插值计算的误差均小于一个 PCM16 单位。默认和弦合并为单声道后均方根电平降低 0.71 dB。

在 Windows x64 上关闭调制与反馈后，镶边效果抵消了 200 Hz 并保留了 400 Hz 的振幅。正负反馈输出与独立计算的误差均小于一个 PCM16 单位。

在 Windows x64 上验证了移相器的静态 1 kHz 响应和四组调制输出。与独立计算相比，均方根误差小于 0.37 个 PCM16 单位。

在 Windows x64 上验证了震音和自动声像的默认设置及 123.456 BPM 附点八分音符同步。深度为零时保留原始 PCM。

Windows x64 脉冲测试估计房间和大厅衰减 60 dB 分别需要 0.58 秒和 1.75 秒。已验证预延迟、高频衰减、宽度和原声保留。

Windows x64 上板式混响最初的 50 个区间均达到 −60 dBFS。房间与大厅的 WAV 输出与原来逐字节一致。

Windows x64 上七项失真与均衡测试通过。三种失真试听文件与原声的均方根电平差小于 0.001 dB。

Windows x64 上以 8 kHz 更新 44.1 kHz 立体声 PCM24，所有帧均与计算结果一致。37 帧和 512 帧分块的输出逐字节相同。

在 Windows x64 上动态均衡将较强的 1 kHz 音衰减 8.33 dB，同时将 250 Hz 音衰减 0.02 dB。19 项 WAV 测试通过。

Windows x64 上验证了三频段压缩的原声重建、延迟补偿和立体声联动。25 项 WAV 测试通过。

Portable DSP 离线噪声门和扩展器通过了 Windows 上的 31 项相关测试。gate_demo.py 中停顿区间的 RMS 分别下降了 44.24 和 6.27 dB。

Portable DSP 的 De-esser 通过了 Windows 上的 36 项相关测试。双音测试中 6500 Hz 衰减了 7.07 dB，250 Hz 变化小于 0.01 dB。

Portable DSP 的 Transient Shaper 通过了 Windows 上的 41 项相关测试。分别处理合成鼓声后，起音 RMS 提高 4.69 dB，余音 RMS 降低 6.47 dB。

Portable DSP 的 Ducker 在音符间隙保持 12 dB 衰减，乐句后恢复原音量。Windows 上的 46 项相关测试通过。

Portable DSP 的 Stereo Imager 通过了 Windows 上的 52 项相关测试。差分增益在 60 Hz 为 −46.15 dB，在 2 kHz 为 +3.52 dB。

WAV Auto Pan 通过了 Windows 上的 58 项相关测试。120 BPM 每四拍往返一次的输出与示例逐字节一致。

Auto Wah 通过了 Windows 上的 63 项相关测试。反转扫频方向后，双音测试中 400 Hz 和 2400 Hz 的响应互换。

Ring Modulator 通过了 Windows 上的 69 项相关测试。1000 Hz 与 250 Hz 相乘后，750 Hz 和 1250 Hz 边带的峰值振幅均为 0.25。

Windows 上的 PCM 分析、WAV 音高估计和移调共 12 项 Python 测试通过。440 Hz 合成音的估计值为 440.108 Hz。下一步是将结果绑定到源音频以供复用。

Frequency Shifter 通过了 Windows 上的 74 项相关测试。平移 ±200 Hz 后两个音的频率差仍为 600 Hz。

Windows 上 16 项 Python 测试通过。将 WAV 三个窗口中的中间窗口静音后，缓存复用两侧窗口，只重新计算中间窗口。结果与无缓存分析一致。

18 频段 Vocoder 通过了 Windows 上的 79 项相关测试。控制音从 500 Hz 切换到 2000 Hz 后，输出中的主导频率也随之改变。

C++17 频谱测试在 Windows 上通过。全部 513 个频点与直接 DFT 的误差均小于 4e-12。使用已安装头文件的双频带示例输出了五个窗口。

Granular Delay 通过了 Windows 上的 85 项相关测试。固定延迟保留了所有 PCM 采样，反向播放输出与示例逐字节一致。

Windows 两项频谱测试通过。向合成噪声加入 750 Hz 单音后，附近三个频点的总功率上升 46.6515 dB，3000 Hz 附近的变化保留四位小数为零。

Spectral Freeze 通过了 Windows 上的 89 项相关测试。双音测试在两秒时测得 440 Hz 和 1230 Hz 的振幅变化均小于 0.00003。

Windows 上的 WAV 转写通过六项测试。本地日语识别器定位了两段合成语音，静音时无识别结果。

Spectral Delay 通过了含 Spectral Freeze 在内的 94 项 Windows 相关测试。三个同时发声的音被依次错开 150 ms。

Windows 上通过 28 项 Python 测试和两项频谱测试。重复行分别始于 0.15 秒和 0.90 秒，持续伴奏声道拒绝分配两行。

Shimmer Reverb 通过了 Windows 上的 99 项相关测试。输入 400 Hz 且升八度比例为 100% 时，尾音以 800 Hz 为主。

Reverse Reverb 通过了 Windows 上的 104 项相关测试。在 48 kHz 脉冲测试中，混响在原声前 1200 帧结束。

八次合成鼓击均与 5 毫秒起音网格吻合。短促爆点从歌词区间排除，但保留为起音候选。Windows 两次运行共通过 23 项不同的 Python 测试。

Windows 上三项 C++ 测试通过。立体声示例的相关性为 0.60，左右声道平均后保留了 750 Hz，抵消了 3000 Hz。

Windows 上四项 C++ 测试通过。3000 Hz 侧声道音停止后的首个静音窗口实测值为零，平滑值为 0.148304，保持值为 0.176777。

Windows 上通过五项 C++ 测试和四项 WAV 测试。满幅 997 Hz 单声道信号为 −3.01026 LUFS。相位 45 度的 12 kHz 正弦波采样峰值为 −3.0103 dBFS，插值后为 +0.0447 dBTP。

Windows 上通过了 5 项 C++ 和 4 项 WAV 测试。EBU Loudness test set v05 © EBU 中 60 个立体声文件的 312 个绝对读数均在 Tech 3341 的相应容差内。最大绝对误差为 0.04645 LU 和 0.29540 dB。

使用 EBU Loudness test set v05 © EBU 的全部 6 项 Tech 3342 测试均在 ±1 LU 容差内。两段节目实测 4.97822 和 15.01113 LU。Windows 上通过了 5 项 C++ 和 4 项 WAV 测试。

在 44.1 和 48 kHz 下比较四种正弦波，短时响度差均小于 0.004 LU。44.1 kHz 下理论值为 0 dBTP 的正弦波测得 +0.0453 dBTP。Windows 上通过了 5 项 C++ 和 6 项 WAV 测试，与旧版 48 kHz 程序的 40 次比较中 JSON 逐字节一致。

Windows 通过了 5 项 C++ 和 9 项 WAV 与报告测试，48 kHz 的 40 项旧版比较完全一致。44.1 kHz 下与独立的 64 倍 FFT 插值相比，CC0 录音绝对差为 0.005879 dB，五个脉冲的最大绝对差为 0.137762 dB。

Portable DSP 08254fd79 在 Windows 通过六项已安装 C++ 库的独立测试。两种离线混响在另一进程恢复后 PCM 完全一致，与原示例相差最多一个 PCM24 量化单位。未进行实时宿主测试。

### 2026-12-20 · develop · Instrument DSP 0.25.0-rc.1

基于 968fe37a1。keys.hpp 可选递推不改默认值与格式。Windows x64 MSVC 五采样率、30 个 WAV 一致，12 项连续 32 声测试差异为零。快速宿主示例通过。[WASAPI 测量](../sdk/instrument-dsp/FAST_SINE.ja.md) 在 48 kHz、480 帧、32 声时，中位数 1568.05 → 636.25 µs，超时 8 → 3，空队列两次。8 声超时 1 → 4。其他系统及 DAW 未验证。待批准。

<a id="2026-12-20--develop--keys-0250-rc1-配布候補検証"></a>
### 2026-12-20 · develop · Keys 0.25.0-rc.1 候选验证

Keys 0.25.0-rc.1 · 已核对 31 个文件、校验和与链接。独立 MSVC x64 测试通过。待批准。

经批准从 641dae018 发布 Portable DSP 2026.12.20-rc.1 预发布版。公开 ZIP 的 350 项、七项 Windows 测试和七个 WAV 比较均通过。原 Hall 两个方向的设置和输出均一致。

批准后基于 c225bfe59 发布了 Portable DSP 2026.12.20-rc.2 预发行版。已检查公开 ZIP 的 353 项。Windows 上通过 13 项独立实现比较和另加的 24 项窗口边界检查。公开 ZIP 独立测量的 81920 次调用中有 20 次超过块时长。

经批准从 aeb999e4e 发布 Portable DSP 2026.12.20-rc.3 预发布版。在 Windows 验证公开 ZIP，18 项混响 C 测试和六项相关测试通过。独立实时响度表计时中 81920 次有 56 次超过块时长。未验证真实 DAW。

audio-analysis/1 通过了 8 项 Windows 测试。8 个合成起音得到 120 BPM。重新生成的四种参考编辑逐字节一致。编辑后首音偏差为 0.0192 音分，HPSS 重建均方根误差为 0.0000002413 FS。已测量 8 个合成歌声音符。尚未测试真实演唱或 DAW。

Windows 上的 11 项 audio-analysis 测试通过。每次读取 317 帧和 192000 帧均得到相同结果，9 次起音，120 BPM。48 kHz 的 v1 报告与之前逐字节一致。尚未验证实际录音和 DAW。

Windows 上的 15 项 audio-analysis 测试通过。四段 MusicNet 独奏共 257 个标注，频谱法在 20 ms 内匹配 91 个，在 50 ms 内匹配 166 个，多检 52 个。编辑建议不变。

Windows 上的 8 项 audio-analysis 起音测试通过。另两段 MusicNet 弦乐录音有 121 个标注，提前 20 ms 后在 20 ms 内匹配的数量从 19 增至 34。原有 60 对中 40 对改善，20 对变差。

Windows 上的 12 项 audio-analysis 起音测试通过。MusicNet 六个新片段共 405 个起音，20 ms 内匹配数分别为原始 116、固定偏移 147、逐个定位 137。逐个定位仅供评估。

Windows 上的 8 项 audio-analysis 测试通过。MusicNet 六个新片段在 50 ms 容差下，多检从 89 降至 70，低音量标注 115 个中保留了原有的 81 个匹配。总匹配数从 326 降至 314。

Windows 上的 8 项 audio-analysis 测试通过。在另外五段 MusicNet 录音中，瞬态规则找回了 50 ms 容差下丢失的 10 个匹配中的 5 个，包括 6 个短音中的 2 个。多检从 52 增至 58。

Windows 上的 8 项 audio-analysis 测试通过。在另外四段 MusicNet 录音中，谐波连续性判定保留了 50 ms 内的 232 个匹配，包括 9 次同音再发音中的 6 次。多检从 41 降至 37，改善仅来自一段钢琴录音。

Windows 上的 12 项 audio-analysis 测试通过。漏检的三次同音再发音在 50 ms 内的峰值均未超过阈值，音量低点定位未找回这三次。MusicNet 另四个片段中 12 次同音再发音在 20 ms 内的匹配从 7 增至 8，50 ms 内仍为 9。

Windows 上的 16 项 audio-analysis 起音测试通过。在 MusicNet 六个评估片段的 433 个标注中，优先选择强峰使 50 ms 容差下的漏检从 148 降至 120，多检从 91 增至 113。

Windows 上的 12 项 audio-analysis 测试通过。在 MusicNet 四个片段中，谐波相位使 27 次同音再发音在 50 ms 内的匹配从 20 增至 22。多检从 43 增至 59，20 ms 内仍匹配 11 次同音再发音。

Windows 上的 8 项 audio-analysis 测试通过。MusicNet 四个片段在 50 ms 内保留了全部 211 对匹配，包括 19 次同音再发音中的 16 次。宽松条件使多检从原相位方法的 72 降至 66。不按相位补检时为 49。

Windows 上的 12 项 audio-analysis 测试通过。均衡比较六段 MusicNet 钢琴录音后，相位补检使 24 次同音再发音在 50 ms 内的匹配从 12 增至 13，改善仅来自录音 2307。多检从 76 增至 116。编辑建议不变。

Windows 上的 9 项 audio-analysis 测试通过。在 MusicNet 六段录音的不同区间中，排除衰减候选后，50 ms 内的多检从 168 降至 163，同时损失两次正确匹配。59 个电平稳定且未匹配的新增候选中，44 个位于标注音符内。

Windows 上的 9 项 audio-analysis 测试通过。要求两个频带至少上升 3 dB 后，MusicNet 六段钢琴录音的相位新增候选保留 0/75 个，另七段保留 1/23 个。默认检测器不变。

Windows 上的 8 项 audio-analysis 测试通过。在 13 段 MusicNet 钢琴录音中，基础检测匹配者 350/688 和未匹配者 55/147 出现了持续上升 12 dB 的峰，98 个相位新增候选均未出现。默认检测不变。

Windows 上的 5 项 audio-analysis 测试通过。在 13 段 MusicNet 钢琴录音中，频谱通量峰处上升 6 dB 的条件在 50 ms 内增加一次匹配和三次误检。同音再发音未改善，默认处理保持不变。

Windows 上的 10 项 audio-analysis 测试通过。13 段 MusicNet 钢琴录音的估计起音使 20 ms 内的匹配从 376 增至 420。延后 10 ms 达到 437，但原有 688 对中有 296 对误差增大。默认处理不变。

Windows 上的 9 项 audio-analysis 测试通过。在 13 段 MusicNet 钢琴录音的不同区间中，延后 10 ms 使 20 ms 内的匹配从 403 增至 466。50 ms 内的同音再发音新增和丢失各两次匹配。默认处理不变。

经批准从 3c28cec63 发布 Portable DSP 2026.12.20-rc.5 预览版。Windows x64 的 24 个响度表汇总值与 rc.3 一致。八组打击后静音的线程周期中位数下降 74% 到 81%。仍有超时。

Portable DSP rc.5 宿主示例 e5b88b43e 在 48 kHz 下验证了 497 个 WASAPI 静音包的立体声增益与响度历史。DSP 未超出包时长。一次供给间隔达到 33.05 ms，30 ms 队列为空。延迟对照为 134.36 ms。原因与丢帧数尚未确定。

效果宿主 4347b434c 在 48 kHz 下使用 WASAPI 静音输出。正常 500 个包均有队列余量。延迟后恢复至少 200 ms 的首次测量显示时钟差相当于 4798.552 帧。四项记录检查通过。音频丢失未确认。

效果宿主 e5b043871 在三次暂停供给时冻结源位置，保留了 6000 帧立体声回声。48 kHz 下全部 240000 帧和 494 个读数一致。六次清除历史的离线对照均检测到差异。设备仅接收静音。

效果宿主 0433b4d68 在 48 kHz 三次跳转中内部处理 16800 帧。全部 240000 帧立体声与响度历史一致。另两次空队列未触发跳转。六项测试通过。WASAPI 仅输出静音。

Portable DSP rc.5 示例 f765dce08 在 44.1/48 kHz 验证六次立体声回声。48 kHz WASAPI 静音测试中三次强制暂停均使队列清空。重算保留的 16800 帧后峰值一致。七项记录测试通过。未验证听觉连续性。

Portable DSP rc.5 示例 43d23aace 在 44.1/48 kHz 与旧版逐位一致。48 kHz 五秒延迟处理耗时中位数从 3395.9 降至 818.5 µs。八项测试通过。WASAPI 静音测试中除三次强制暂停外，另一次供给间隔为 36.05 ms，队列为空。

Portable DSP rc.5 示例 64509e1b6 在 48 kHz WASAPI 静音输出下每种容量连续测试 30 秒。30 ms 下等待 52.89 和 35.93 ms 后队列为空。60 ms 下未空，一次服务耗时 12.20 ms。十项测试通过。

Portable DSP rc.5 示例 53538717a 在 48 kHz WASAPI 静音下交替测试三组，每次 30 秒。30 ms 下队列为空 3、1、11 次，60 ms 下均为零。每种设置各一次 DSP 耗时超过包时长。十二项测试通过。

Portable DSP rc.5 示例 205d8d357 在 48 kHz WASAPI 静音下记录线程 CPU 时间和周期。60 ms 设置下两个 480 帧包耗时 10.9478 和 13.9539 ms，CPU 时间增量均为零。最小正增量为 15.625 ms。十四项测试通过。

Portable DSP rc.5 示例 395bbb1e4 离线重放两组 48 kHz 分包。表头中位数为 3.366 亿和 3.402 亿周期，延迟均为 1560 万周期。合并表头输入的效果不稳定。十五项测试通过。

Portable DSP rc.5 示例 0b631908b 离线测量 30 秒反馈音频。三种分包下输入周期数为独立读取的 33 至 37 倍。全部实时读数及最终综合响度和范围一致。十六项测试通过。

Portable DSP rc.5 示例 884427fb8 在 44.1/48 kHz 双向核对六次 125 ms 交替回声。48 kHz 下四秒静音和尾音输入的表头周期中位数为 4400 万和 4350 万。十七项测试通过。

Portable DSP rc.5 示例 8639d6f9e 在 44.1/48 kHz 离线核对 48 次跳转。恢复波形与实时历史一致，检测到延迟清空与增益渐变缺失。十八项测试通过。

Portable DSP rc.5 示例 5df30934a 在 44.1/48 kHz 循环八次并保留交替回声。16 种条件下展开波形与表头历史一致。Python 核对 128 个回声位置。十九项测试通过。

Portable DSP rc.5 示例 accc1008b 在交替回声循环折返时延续输入增益渐变。44.1/48 kHz 下核对 420 个自动化位置及原有 128 个位置。二十项测试通过。

Portable DSP rc.5 示例 5dc6e6886 在折返后第 0、1、31 帧中断增益渐变。44.1/48 kHz 下 252 个位置的回声与独立计算一致。二十一项测试通过。
