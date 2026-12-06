# 单独集成一种音频功能

[![English](../../images/nav/lang-en.svg)](../en/audio.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/audio.md) [![Español](../../images/nav/lang-es.svg)](../es/audio.md) [![简体中文](../../images/nav/lang-zh.svg)](audio.md)

[![安装 SDK](../../images/nav/install-zh.svg)](start.md) [![用 AI 开发](../../images/nav/build-zh.svg)](build.md)

这六种设计都需要外部音频引擎。图中的波形是示意图。SDK 0.6.0 可以读取和保留原始素材，并检查其支持的绑定、编辑计划和已保存的渲染。音质和分离效果需要用选定的引擎评估。

例如，只想调低鼓声的练习应用可以单独实现分轨估计和试听。人声合成与音高编辑都可独立选择。每幅音乐示意图之后都有相应的开发流程图。

[![乐谱与歌声](../../images/nav/score-zh.svg)](score.md) [![协作与 AI](../../images/nav/sessions-zh.svg)](sessions.md) [![动手试听](../../images/nav/lab-zh.svg)](workshop.md#sound)

## 选择用途

- [只校正录音和弦中的一个音](#pitch)
- [剔除杂音，利用周围声音修补缺口](#repair)
- [从混音中估计各乐器的分轨](#stems)
- [分别处理音高、泛音、共振峰、辅音和气声](#timbre)
- [保持音高和起音，延长持续段](#warp)
- [从歌词、音高、发音和表情合成歌声](#singing)

读取素材的示例可使用已发布的 SDK 0.6.0。软饱和示例需要 0.10.0 候选版的 serial-dsp-tanh，16/24 位比较示例需要 0.11.0 开发版的 wave-pcm-comparison。JavaScript 示例使用 Node.js ES 模块运行。 [安装 SDK](score.md#setup)

单功能工具先检查素材 ID、哈希、长度和源帧范围，只向引擎提交它支持的操作。若目标未解析或功能不支持，保留原始素材并返回原因。将输出绑定为新素材，试听后再采纳。可用下方 CLI 检查已保存的项目。

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../read/zh/examples/sdk/ostfp-audio-model.md)

下列 JSON 是 Audio Model 1.0 的片段。集成时，请把示例 ID 绑定到项目中实际存在的对象、分析记录和素材。

<a name="hard-clip"></a>

## 用立体声采样检验硬削波

![输入振幅、削波信号和混合输出](../../images/workshop/hard-clip.svg)

横轴表示单个声道的输入振幅。虚线表示只经过效果器的信号。输入 0.75 经两倍增益变为 1.5，再削波到 0.5。与原信号各取一半后得到实线上的 0.625。另一声道独立采用同样的计算。

开发版 SDK 的输出符合图示曲线。主机选择此图前应检查硬削波能力声明。使用 SDK 0.8.0 尝试渲染此图时会报告暂不支持。

能力声明 · `serial-dsp-hard-clip`

[工程](../../../examples/sdk/serial-hard-clip.ostfp) · [处理图](../../../examples/sdk/serial-hard-clip.dsp.json) · [测试向量](../../../sdk/fixtures/serial-hard-clip.json) · [JavaScript](../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../examples/sdk/render-hard-clip.py)

<a name="pcm-depth"></a>

## 比较 24 位录音与参考音频

![只有右声道最后一个样本相差一个量化步长](../../images/workshop/zh/pcm-depth.svg)

图中每列代表一个立体声帧中的声道。将 16 位参考音频换算到 24 位录音的刻度后，第 1 帧左声道都为 256。右声道中，16 位文件保存的 −1 相当于 −256，录音的值为 −255。最大差值为一个 24 位量化步长，即归一化振幅的 1/8,388,608。

使用开发版 SDK 运行任一示例。程序按资源 ID 读取两个 WAV 文件，核对哈希值后比较两个帧。输出“unmet 2 1”依次表示超过零误差阈值、比较了两帧、最大差值为一个 24 位量化步长。要计算全部帧及声道的均方根误差，可选择 RMS 指标。

[JavaScript](../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../examples/sdk/pcm-depth/compare.py) · [report.json](../../../examples/sdk/pcm-depth/report.json)

要对照项目内的参考音频检查录音，请打开 reference-project.ostfp。清单将参考音频绑定到 audio/reference-16.wav。宿主只需按资源 ID subject 提供录音。两个示例均输出“subject unmet 2 1”，其中 subject 标明宿主提供的录音。图中右声道的峰值差保持一致。

[reference-project.ostfp](../../../examples/sdk/pcm-depth/reference-project.ostfp) · [JavaScript](../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../examples/sdk/pcm-depth/compare-project.py)

![每个立体声帧有两个样本，每个单声道帧只有一个](../../images/workshop/zh/pcm-channel-mismatch.svg)

如果录音是立体声，而参考文件是单声道呢？图中两段音频使用相同的时钟，数字是各自位深下存储的样本值。单声道样本不能分别确定左右声道的值。SDK 会报告两个声道数，并在测量峰值差之前停止。若合作者需要核对同一项目、报告和录音，可将诊断保存为审计记录，保留无法比较的原因。

峰值误差给出最大的样本差。均方根误差也计入响亮片段之后的微弱差异。两种输入均转换到有符号 24 位整数刻度。SDK 精确累加差值的平方，将总和转换为 binary64，除以样本数，取平方根，再除以 8,388,608。将相同的样本对重排不会改变结果。

<a name="soft-saturation"></a>

## 软饱和如何平滑峰值

![tanh 软饱和与硬削波的输入输出振幅对比](../../images/workshop/tanh.svg)

从横轴输入 1 沿绿色曲线可读出约 0.761594 的输出。虚线表示的硬削波在 1 处达到上限。软饱和在此之前已开始弯曲，随后逐渐趋近上限。立体声一帧中左右输入 +1 和 −1 时，两声道沿同一条曲线输出，符号相反。

示例将 drive、ceiling 和 mix 均设为 1。选择 soft 图并传入 48 kHz 的已解码采样。两个示例均以六位小数显示左右输出振幅。请求渲染前请检查开发版 SDK 是否声明支持 serial-dsp-tanh。

```text
0.761594 -0.761594
```

[OSTFP](../../../examples/sdk/serial-tanh.ostfp) · [JSON](../../../examples/sdk/serial-tanh.dsp.json) · [JavaScript](../../../examples/sdk/render-tanh.mjs) · [Python](../../../examples/sdk/render-tanh.py)

要验证另一种实现，可将左声道输入从 −8 到 +8 每次增加 1/128，并在右声道使用相反的符号。逐样本比较输出与输入的 tanh 值。在 Windows 上测量 4,098 个样本，JavaScript 的最大误差约为 1.39 × 10⁻¹⁶，Python 约为 7.04 × 10⁻¹⁷。两者的 PCM 哈希值不同，但都在 2⁻⁴⁸ 的绝对容差内复现了同一曲线。

<a name="biquad"></a>

## 用脉冲验证二阶滤波器

![二阶滤波器对两帧输入及四帧尾部的响应。](../../images/workshop/biquad-impulse.svg)

向 48 kHz 单声道图输入 `1` 和 `0` 两帧。启用 `includeTail` 后，SDK 额外处理四帧零输入。两个示例都输出 `[0.25, 0.625, 0.5, 0.09375, -0.078125, -0.0625]`。各声道分别从全零历史开始。

开发版 SDK 提供 `serial-dsp-biquad`。图需要五个有限的归一化系数和稳定分母。渲染用户提供的图之前，请查看系数和错误约定。

[OSTFP](../../../examples/sdk/serial-biquad.ostfp) · [图 JSON](../../../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../../../examples/sdk/render-biquad.mjs) · [Python](../../../examples/sdk/render-biquad.py)

增益 `0.5` → 二阶滤波器 → 一帧延迟会让响应晚一帧开始。测试使用五帧尾部以包含延迟。处理七帧单声道音频需要 `7` 帧、`21` 个节点采样及 `1` 个延迟采样的上限。 [JSON](../../../sdk/fixtures/serial-biquad.json)

<a name="inline-fir"></a>

## 应用三抽头脉冲响应

![一个输入脉冲和两帧零输入依次输出三个系数。](../../images/workshop/inline-fir-impulse.svg)

向 `fir` 图发送一个幅度为 `1`、采样率为 48 kHz 的单声道采样。图在 `kernel.coefficients` 中保存 `[0.5, 0.25, -0.125]`。启用 `includeTail` 后，两帧零输入会让三个系数完整出现在输出中。示例的工作量上限为 `9`，历史采样上限为 `3`。

[OSTFP](../../../examples/sdk/serial-inline-fir.ostfp) · [图 JSON](../../../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-inline-fir.mjs) · [Python](../../../examples/sdk/render-inline-fir.py)

<a name="resource-fir"></a>

## 跟踪 binary64 系数资源

![卷积核指定资源，清单将其绑定到素材，素材指向二进制文件。](../../images/workshop/resource-fir-binding.svg)

相同的三个系数也可以放在包内文件中。本示例的 `kernel.resourceId` 为 `response`。清单将其绑定到 `response-binary64`，后者指定 `dsp/response.f64le` 及其摘要。三个 binary64 系数恰好占用 24 字节。将 `examples/sdk/serial-resource-fir.ostfp` 作为参数传给任一 FIR 示例即可得到相同脉冲响应。

[OSTFP](../../../examples/sdk/serial-resource-fir.ostfp) · [资源图 JSON](../../../examples/sdk/serial-resource-fir.dsp.json)

<a name="wav-fir"></a>

## 用 WAV 片段作为 FIR 卷积核

![绑定的 PCM16 WAV 第 1 帧和第 2 帧作为 FIR 系数。](../../images/workshop/wav-fir-window.svg)

两个图都从第 `1` 帧起选取两帧。`mono-shared` 在左右声道使用相同响应。`parallel` 分别取素材的左右声道响应。解码器将有符号 PCM16 值除以 32768，保持所选采样的幅值关系。

[OSTFP](../../../examples/sdk/serial-wav-fir.ostfp) · [图 JSON](../../../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-wav-fir.mjs) · [Python](../../../examples/sdk/render-wav-fir.py)

<a name="wav-fir-projection"></a>

### 比较候选版本与 5.4 兼容输出的音频

安装 SDK 后，在仓库根目录运行以下命令。示例将使用 WAV 作为 FIR 系数的工程迁移成候选版本，再写出兼容 5.4 的副本。如需访问投影报告中列出的已省略历史，请保留候选 OSTFP。

```sh
ostf-convert migrate-draft examples/sdk/serial-wav-fir.ostfp fir-draft.ostfp
ostf-convert migrate-candidate fir-draft.ostfp fir-candidate.ostfp
ostf-convert project-candidate fir-candidate.ostfp fir-compatible.ostfp
node examples/sdk/render-wav-fir.mjs --candidate fir-candidate.ostfp
python examples/sdk/render-wav-fir.py --candidate fir-candidate.ostfp
```

对原始 `examples/sdk/serial-wav-fir.ostfp` 和 `fir-compatible.ostfp` 使用同一示例时，省略 `--candidate`。两种 SDK 都会为每个图输出相同的四个 Float64 样本，包含尾音。本例执行串行 FIR 图。工程也可保存需要其他渲染器才能处理的图。

<a name="wav24-fir"></a>

## 比较 PCM16 和 PCM24 的 FIR 响应

PCM16 的 `16384` 和 PCM24 的 `4194304` 都解码为幅度 `0.5`。此 OSTFP 包含 PCM16 的 `parallel` 及幅度等效的紧凑 PCM24 `parallel-pcm24`。给两个图输入同一个脉冲即可比较输出。

`extrema-pcm24` 使用所有位有效的扩展 WAV。最大正值为 `8388607 / 8388608`，最小负值为 `-1`。各声道最后一个抽头离零恰好一步，方向不同。该示例检验三个字节的有符号解码。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav24-fir.ostfp parallel parallel-pcm24 extrema-pcm24
```

[OSTFP](../../../examples/sdk/serial-wav24-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav24-fir.dsp.json)

<a name="wav32-fir"></a>

## 读取有符号 PCM32 作为 FIR 系数

`parallel`、`parallel-pcm24` 和 `parallel-pcm32` 用三种整数位宽表示相同幅度。`extrema-pcm32` 区间包含正负端点和距零一步的采样。解码器将 PCM32 整数除以 `2147483648`。以 32 位存储、24 位有效的 WAV 报告不支持。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav32-fir.ostfp parallel parallel-pcm24 parallel-pcm32 extrema-pcm32
```

[OSTFP](../../../examples/sdk/serial-wav32-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav32-fir.dsp.json)

<a name="float32-fir"></a>

## 使用 Float32 WAV 脉冲响应

Float32 图直接读取所选采样的值。支持标准 IEEE Float32 与扩展浮点子类型。标准示例的左声道首个抽头为 `1.5`，输入为 `1` 时首个输出也是 `1.5`。选定区间内任何声道出现非有限采样都会在卷积前报错。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav-float-fir.ostfp parallel-f32 extensible-f32
```

[OSTFP](../../../examples/sdk/serial-wav-float-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav-float-fir.dsp.json)

<a name="pcm8-fir"></a>

## 使用无符号 PCM8 WAV 响应

示例从单声道 WAV 选取 `0`、`128` 和 `255`，将系数 `-1`、`0` 和 `127 / 128` 应用于两个声道。五字节数据块之后的 RIFF 填充字节不进入系数区间。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav8-fir.ostfp pcm8-shared
```

[OSTFP](../../../examples/sdk/serial-wav8-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav8-fir.dsp.json)

<a name="sample-peak-limiter"></a>

## 对立体声左右声道使用相同的限幅增益

将采样峰值上限设为 0 dBFS、前瞻设为 0、释放设为一帧。第一帧由左声道触发衰减。第二帧的共享增益向 1 恢复。第三帧由右声道触发更强的衰减。图中数值经过舍入。

![三帧立体声的输入和输出。每帧的左右声道使用同一增益。](../../images/workshop/linked-sample-peak.svg)

```sh
node examples/sdk/render-limiter.mjs
python examples/sdk/render-limiter.py
```

[OSTFP](../../../examples/sdk/serial-limiter.ostfp) · [JSON](../../../examples/sdk/serial-limiter.dsp.json)

### 查看限幅器延迟后的输出位置

使用两帧前瞻时，原始输出第 2 帧对应输入第 0 帧。输入第 1 帧右声道的峰值为 4，因此输入第 0 帧的两个声道已按 0.25 倍衰减。原始输出的前两帧为静音。启用 includeTail 后，声明的两帧尾音以零作为输入，输出因延迟尚未处理的最后两对采样。从原始帧号减去 compensationFrames 即可在时间轴上放置结果。

![第 1 帧的峰值衰减第 0 帧的立体声采样，结果在原始输出第 2 帧出现。最后两对采样在尾音中输出。](../../images/workshop/limiter-lookahead.svg)

```sh
node examples/sdk/render-limiter.mjs --lookahead
python examples/sdk/render-limiter.py --lookahead
```

<a name="linked-compressor"></a>

## 用联动压缩器控制立体声动态

阈值设为 0 dBFS、压缩比设为 2:1 时，左声道振幅为 4 的采样会使两个声道都使用一半的增益。下一帧则由右声道决定共享增益。每帧中的左右音量比例得以保持。示例的启动、释放、拐点和补偿增益均为零。软拐点可让阈值附近的压缩逐渐变化。增加启动或释放时间可平滑检测到的振幅。

![较大的采样决定同一帧的共享增益。立体声输入 (4, −2) 变为 (2, −1)。](../../../sdk/portable-dsp/examples/standalone/linked-compressor.svg)

```sh
node examples/sdk/render-compressor.mjs
python examples/sdk/render-compressor.py
```

[OSTFP](../../../examples/sdk/serial-compressor.ostfp) · [JSON](../../../examples/sdk/serial-compressor.dsp.json)

<a name="pitch"></a>

## 只校正录音和弦中的一个音

能否保持原音色取决于素材、分离质量和处理引擎。

![在 C4 与 G4 之间，将估计出的 E4 提升 100 音分到 F4。](../../images/workflows/zh/pitch.svg)

*在 C4 与 G4 之间，将估计出的 E4 提升 100 音分到 F4。*

**实现**　由复音分析器估计音符，记录来源区间、假设和隔离状态。确认可用的波形或掩膜，以 `targetObjectId` 指定目标，写入 `pitch-shift` 和 `cents: 100`。外部引擎渲染后，等响度对比原音，检查串音和起音是否受损。

![在和弦中选出估计的 E4 → 对已分离波形或掩膜分量升高 100 音分 → 等响度对比 C4、G4 和起音 / 无法可靠分离时保留原音](../../images/implementation/zh/pitch.svg)

[试听和弦移调前后的区别](workshop.md#sound)

`$defs/Operation`

```json
{
  "id": "retune-e",
  "kind": "pitch-shift",
  "targetObjectId": "estimated-e4",
  "coordinateSpace": "original-source-frames",
  "cents": 100
}
```

<a name="repair"></a>

## 剔除杂音，利用周围声音修补缺口

歌声后面的一声咔哒可能与辅音同时出现，要先确定需要保留的声音。

![只重建中间缺失的源帧区间，两侧的声音提供上下文。](../../images/workflows/zh/repair.svg)

*只重建中间缺失的源帧区间，两侧的声音提供上下文。*

**实现**　选定噪声对象与源帧区间或时频掩膜。外部修复器根据前后文估计波形，结果作为新素材绑定。用 `replace` 和 `replacementRepresentationId` 记录替换，试听边界有无爆音、环境尾音是否连贯。

![标记要移除的咔嗒声 + 试听需保留的辅音与前后混响 → 修复器估计选区内的波形 → 绑定补片并试听边界和人声](../../images/implementation/zh/repair.svg)

[试听缺口及修复效果](workshop.md#sound)

`$defs/Operation`

```json
{
  "id": "patch-click",
  "kind": "replace",
  "targetObjectId": "click",
  "coordinateSpace": "original-source-frames",
  "replacementRepresentationId": "patch-wave"
}
```

<a name="stems"></a>

## 从混音中估计各乐器的分轨

练习应用可以让用户单独调低鼓声，再跟着原曲演奏。

![将混合波形估计为打击乐和持续音两条波形。](../../images/workflows/zh/stems.svg)

*将混合波形估计为打击乐和持续音两条波形。*

**实现**　调用分离器，记录 `source-separation` 分析。为各输出建立 `kind: stem` 对象，标明估计来源、假设和绑定的波形素材。对齐源帧，检查串音，再合成试听。独立录制的分轨需要相应的录制依据。

![原混音与起始帧 → 分离器返回时间对齐的估计分轨 → 单独试听估计的鼓轨 / 按原位置合成并检查串音](../../images/implementation/zh/stems.svg)

[分别试听估计出的中间音和其余部分](workshop.md#sound)

`$defs/Object`

```json
{
  "id": "drums",
  "kind": "stem",
  "sourceRange": {
    "sourceId": "mix",
    "startFrame": 0,
    "frameCount": 48000
  },
  "provenance": "estimated",
  "isolation": "estimated",
  "analysisId": "separate-1",
  "hypothesisId": "drums-h1"
}
```

<a name="timbre"></a>

## 分别处理音高、泛音、共振峰、辅音和气声

可以试着提亮元音，同时保留开头的辅音和结尾的吸气声。

![将基频、共振峰和气声控制分别应用到对应区间。](../../images/workflows/zh/timbre.svg)

*将基频、共振峰和气声控制分别应用到对应区间。*

**实现**　由分析引擎估计有声、无声区间、泛音包络和气声。支持时使用 `pitch-curve` 和 `formant-shift`；特定的泛音或气声操作用 `engine-operation` 记录功能标识与参数。向缺少相应功能的接收方提供已采纳的渲染音频。

![分析人声并标记辅音、元音与呼吸区间 → 为各区间选择引擎支持的控制项 → 调整元音基频、泛音和共振峰 / 调整辅音或气声并对照原发音](../../images/implementation/zh/timbre.svg)

[逐一试用五种歌声控制](workshop.md#voice)

| 控制项 | 传给引擎的对象 | 仅调整此项时的试听重点 |
|---|---|---|
| 音高 | 有声区间内的基频（F0）曲线 | 元音音色与辅音位置是否保持 |
| 泛音 | 有声区间内各泛音的强度 | 固定基频时音色是否改变 |
| 共振峰 | 元音的共振峰位置与偏移量 | 固定音高后能否分辨各元音 |
| 辅音 | 辅音时间区间及对应分量的增益 | /s/ 是否清晰，后续元音的起点是否保留 |
| 气声 | 估计的呼吸分量及增益 | 元音结尾与空间混响是否仍能听到 |

`$defs/Operation`

```json
{
  "id": "breath-level",
  "kind": "engine-operation",
  "targetObjectId": "breath",
  "coordinateSpace": "original-source-frames",
  "feature": "org.example.voice.breath-gain",
  "parametersAssetId": "breath-parameters",
  "engine": {
    "id": "org.example.voice",
    "version": "1.0.0"
  }
}
```

<a name="warp"></a>

## 保持音高和起音，延长持续段

可以只延长一句的尾音，让开头的敲击仍准确落在拍点。

![起音锚点固定，将结束位置从 24000 帧移到 36000 帧。](../../images/workflows/zh/warp.svg)

*起音锚点固定，将结束位置从 24000 帧移到 36000 帧。*

**实现**　设置源帧与输出偏移之间的单调锚点。固定起点和起音，只移动终点，在 `time-warp` 中指定 `pitchPolicy: preserve`。外部伸缩引擎完成渲染。与原音对照检查长度、音高、瞬态位置以及是否出现拖影。

![固定原起点与起音 + 将终点从第 24000 帧移至第 36000 帧 → 向伸缩引擎传入锚点和音高策略 → 与原音比较时长、音高及瞬态](../../images/implementation/zh/warp.svg)

`$defs/Operation`

```json
{
  "id": "extend-tail",
  "kind": "time-warp",
  "targetObjectId": "sustain",
  "coordinateSpace": "original-source-frames",
  "anchors": [
    {
      "sourceFrame": 0,
      "outputOffsetFrame": 0
    },
    {
      "sourceFrame": 12000,
      "outputOffsetFrame": 12000
    },
    {
      "sourceFrame": 24000,
      "outputOffsetFrame": 36000
    }
  ],
  "pitchPolicy": "preserve"
}
```

### 试听同一个音的两种长度

请依次播放两个 WAV。它们都是 440 Hz 的 A 音，第二个音从起音到收尾之间多了四分之一秒。下图根据下载文件的实际 PCM 每 5 ms 测量一次音量。

[原音（0.50 秒）](../../../examples/sdk/anchored-sustain/source.wav) · [延长后（0.75 秒）](../../../examples/sdk/anchored-sustain/extended.wav) · [重新生成 WAV 的 Python 示例](../../../examples/sdk/anchored_sustain.py)

![两条 RMS 包络的起音一致，末尾衰减从接近 500 ms 移至接近 750 ms。](../../images/workflows/zh/sustain-envelope.svg)

这个合成单音示例插入了两段相位对齐的 55 周期波形。开头与末尾各 12000 帧和原 PCM 完全一致。处理真实人声或和弦时，应选用适合素材的伸缩引擎并另行核对音高和起音。

<a name="singing"></a>

## 从歌词、音高、发音和表情合成歌声

同一段旋律可以换声线、换唱法，而无需重录歌词。

![对齐的三个元音和三个音符送入歌声引擎，输出音频素材。](../../images/workflows/zh/singing.svg)

*对齐的三个元音和三个音符送入歌声引擎，输出音频素材。*

**实现**　解析声部、音符和歌词关联，按速度图将 tick 转为时间。将音标映射至引擎词典，并传入它支持的力度和表情。绑定生成音频与原 Score，记录声线和配置，试听咬字、换气与乐句。自然度由外部歌声引擎决定。

![已关联的歌词、音素和音符 + 速度及支持的力度与演唱表情 → 匹配引擎词典并合成人声 → 将音频与乐谱关联，试听咬字和换气](../../images/implementation/zh/singing.svg)

[试听由曲谱合成的三个音节](workshop.md#voice)

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../read/zh/examples/sdk/ostfp-audio-model.md)

## 试用 SDK 自带的处理器

向自带的处理图传入一个 48 kHz 的立体声帧。该图将电平加倍、反转极性并延迟两帧。

```python
import struct
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project, render_portable_dsp_serial

limits = OstfpLimits(max_archive_bytes=1_000_000, max_members=25,
                     max_expanded_bytes=1_000_000)
project = open_project(Path("examples/sdk/serial-delay.ostfp").read_bytes(), limits)
result = render_portable_dsp_serial(
    project, "delayed-inversion", struct.pack("<2d", 1.0, -0.5),
    dict(sampleRateHz=48000, channels=2, includeTail=True,
         maxFrames=3, maxNodeSamples=12, maxDelaySamples=4))
print(result["status"], struct.unpack("<6d", result["output"].copy_bytes()))
```

`complete (0.0, 0.0, 0.0, 0.0, -2.0, 1.0)`

[serial-delay.ostfp](../../../examples/sdk/serial-delay.ostfp) · [Graph JSON](../../../examples/sdk/serial-delay.dsp.json)

## 参考资料

[![API 索引](../../images/nav/api-zh.svg)](../../read/zh/sdk/API_REFERENCE.md) [![下载](../../images/nav/download-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/zh/spec/6.0/SPECIFICATION.md) · [本分支的 SDK 支持范围](../../../sdk/SCOPE.json)
