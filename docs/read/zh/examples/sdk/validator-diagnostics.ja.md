<a id="validatorでostfとostfpの診断を読む"></a>
# 阅读 OSTF 和 OSTFP 验证器诊断

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/validator-diagnostics.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/validator-diagnostics.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/validator-diagnostics.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](validator-diagnostics.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/validator-diagnostics.ja.md)



在安装的环境中运行适用于固定 5.4 和 6.0 候选人的开发版本 SDK。npm 和 Python 版本可以以相同的命令名称启动。如果您要检查两者,则在每个安装环境中使用相同的输入。

```sh
ostf-validate --auto-core score.ostf
ostf-validate --auto project.ostfp
```

单个Score是JSON文本,包装将从ZIP中的Manifest的版本定义。如果是已知的版本,则固定版本 `--core` 或者只检查文件名或候选人。 `--candidate-core` 又是 `--candidate` 直接使用相同的检查。

```mermaid
flowchart TD
    Input["単体Score または OSTFP"] --> Read["入力を制限付きで読み取る"]
    Read -->|読み取り失敗| Io["input"]
    Read --> Detect["JSON本文またはManifestで版を判別"]
    Detect -->|判別失敗・未対応版| Format["format-detection"]
    Detect -->|固定5.4| Baseline["固定版の検証"]
    Detect -->|候補6.0| Candidate["候補版の検証"]
    Baseline --> Report["診断と終了コードを確認"]
    Candidate --> Report
```

<a id="audio-modelの診断と保留render"></a>
## 音频模型的诊断和保留Render

`ostf-validate --audio-model --auto project.ostfp` 出发的Render,因为没有Audio Model的诊断位置和前提,保留了测试。您可以查看两SDK的API例子。[使用音频模型的例子](ostfp-audio-model.md#candidate-ostfp-200)

<a id="診断の例"></a>
## 诊断的例子

以下两件是将相同的文件传输到单独安装的npm版和Python版本,并确认与终端代码1相同的JSON。

**草案 Core `6.0.0-draft.1` 以 `--auto-core` 如果你交给了**

```json
{
  "reportVersion": 1,
  "stage": "format-detection",
  "diagnostics": [],
  "error": {
    "code": "SDK.UNSUPPORTED_FORMAT",
    "message": "Expected an OSTF Core 5.4.0 or 6.0.0 Score."
  }
}
```

查看创建者使用的版本。当您将项目文件转换为候选人时,使用相应的Converter转换操作。

**候选人Core `ppq` 如果是0**

```json
{
  "reportVersion": 1,
  "stage": "candidate-core",
  "diagnostics": [],
  "error": {
    "code": "SDK.INVALID_STRUCTURE",
    "message": "Expected song.title and integer ppq in [1, 960000]."
  }
}
```

此输入已被列为候选版。原创的 `ppq` 修正到有效值,再检查。候选人OSTFP `SDK.INVALID_MANIFEST` 如果出现,请查看同包文件的版本、Score Production 参考和 SHA-256。诊断分裂和自动处理。 `stage` 和 `error.code` 用它,用人。 `message` 用来确认细节。

如果您想查看候选人Score的Chorus不存在的Vocal `SDK.UNRESOLVED_RESOURCE` 我将返回。单一的Score阶段 `candidate-core`在OSTFP `candidate-package` 是的。即使声明的形状符合方案,实际的语音也必须定义。由Chorus创建。 `memberTrackIds` 请在相同的Special Tracks中输入Vocal ID。

候选人单个Score的Interchange Source `SDK.UNRESOLVED_RESOURCE` 如果出去了,`interchange.sources[].resourceId` 答应的ID `resources` 确保它是否存在。`SDK.STALE_ARTIFACT` 出发时,源与资源宣言。 `sha256` 把它合成。对资产本身的SHA-256测试,会检测到对资产的OSTFP。

<a id="midiテイクの選択を確認する"></a>
## 查看 MIDI take 的選擇

`ostf-validate --auto-core examples/sdk/midi-take-selection.candidate.ostf` 因此,保持录制的剪辑,可以检查您选择的无声Comp的Score。复制样本。 `activeCompId` 以 `"absent"` 换到,Validator 将终止代码1。 `unresolved-active-comp` 我将返回。JSON Pointer 是 `/takeGroups/0/activeCompId` 是的。同一分数存储的OSTFP `--auto` 检查一下,诊断一下。 `memberPath` 其中包含在Manifest中指定的Score的路径。[候选人Score](../../../../../examples/sdk/midi-take-selection.candidate.ostf)

在同一选择的固定版本OSTFP中,`ostf-convert plan-migration project.ostfp` 可以检查是否有转移。如果输入结束,则将成为第1代码。`blockers` 从各个项目 `path` 和 `pointer` 打了什么。`migrate-draft` 而且在这个阶段结束,所以你可以保持输入和现有输出文件。

<a id="音声compの端数フレームを確認する"></a>
## 查看音频Comp的端数框

`ostf-validate --audio-take-groups --auto project.ostfp` 因此,您可以将保存的输出区域与原来的Take进行比较。例如,如果您将100框的资产分配给3个Tick,并且只使用中间1个Tick,则理想的开始位置为100/3和结束位置为200/3框。保存起点33、长度34框,即使基因和费德相匹配,保存区(33、67),与理想区域之间就会出现差异。

这个例子的诊断 `crop-phase-differs` 是的。展示出力区 `pointer` 在诊断中 `cropCheck.idealFrameRange` 请与我们一起看。

```json
{
  "start": { "numerator": "100", "denominator": "3" },
  "end": { "numerator": "200", "denominator": "3" }
}
```

分子和分子是10个字符串的序列。端点是原资产的框架坐标,不包含终点位置。诊断表明两区之间的差异。请在文件创建侧查看主持人采用的旋转方式。

<a id="終了コード"></a>
## 结束代码

| 结束代码 | 处理 |
|---|---|
| `0` | 已指定的验证通过。 |
| `1` | 通过形式识别或验证检测问题。JSON的 `stage`、`error`、`diagnostics` 记录了。 |
| `2` | 错误阅读文件或使用命令。阅读和失败是JSON的。 `input`使用错误确认标准错误。 |

[使用 Validator 的程序](../../sdk/README.md#ostfp-validator-cli) · [候选人的版与合适性](../../spec/6.0/CONFORMANCE_AND_VERSIONING.md#coremanifestproductionの版照合)
