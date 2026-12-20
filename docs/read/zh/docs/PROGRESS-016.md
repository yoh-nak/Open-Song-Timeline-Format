<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-016.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-016.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-016.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-016.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 1501–1600

<a id="ゲイン処理でクリップした件数を出力wavの端点件数と比較する"></a>
## 比较增益削波次数和输出 WAV 端点次数

从 `d373ee51` 开始，四语言指南用 MCP 串联分析、增益和重新分析。输入有 1 个端点样本，输出有 3 个，处理时实际削波 2 个。样本 16,384 经此增益恰到正端点 32,767。Windows 独立 MCP 与指南示例核对了 PCM、计数和原文件保留。 [检查增益前后](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

`ff87d287` 的 Ubuntu CI 通过连续试验。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 比较左右同一时刻的样本。相同、反极性、内积为零、单侧静音和空范围的归一化内积参考位于 `artifacts/wav-stereo-similarity-reference-03yu1ryl/reference.json`。后两种比值未定义，返回 `null`。外部 AI 未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47291002192/job/144899122343)

<a id="wavでpcm16の端点に達したサンプルを数える"></a>
## 统计 WAV 中到达 PCM16 端点的样本

从 `61f24589` 开始，`--include-pcm16-limits` 为分析增加端点计数。JSON 与 MCP 通过 `includePcm16Limits` 在各通道 `pcm16Limits` 中返回 −32,768 和 32,767 的次数。计数覆盖选区，独立于峰值窗口。 [四语言指南](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

Windows 核对全 4,103 帧、从 4,094 起 9 帧和空范围，保留输入。两个 CTest、MCP、四语言 JSON 示例及生成检查均通过。下一步确认 Ubuntu CI，并在 `test_wav_gain_mcp.py` 核对增益前后，分别显示端点次数和实际削波次数。外部 AI 未验证，正式发布暂缓。

<a id="極性反転からモノラル化へつなぐ"></a>
## 将极性反转接到单声道转换

从 `8c5f0d2c` 开始，MCP 把相同的三帧左右声道仅右侧反转，再混为单声道。Windows 得到 PCM `[0, -1, 0]` 和峰值 `1/32768`，输入保留。饱和帧的均值 −0.5 舍入为 −1。四语言指南加入步骤和数值例，生成检查通过。 [验证反转后的相消](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

`33c14294` 的 Ubuntu CI 通过连续处理。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 分通道计数 PCM16 端点。端点不能证明过去是否发生过削波。全 4,103 帧、从 4,094 起 9 帧及空范围的参考位于 `artifacts/wav-pcm16-limits-reference-m39z52eb/reference.json`。外部 AI 未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47286721622/job/144885049691)

<a id="ローカルjsonとmcpでwavの極性を反転する"></a>
## 通过本地 JSON 和 MCP 反转 WAV 极性

从 `d8692fe2` 开始，JSON 提供 `describe_polarity` 与 `invertPolarity`，MCP 提供 `portable_dsp_wav_invert_polarity`。可选择通道，返回不同文件名及饱和次数。Windows 两个 CTest 和 MCP 通过。运行四语言指南的 JSON 后，只有右通道反转，饱和 1 次。Ubuntu 原生 CI 通过。 [四语言指南](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [原生 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47285682626/job/144881692759)

下一步检查适配器 Ubuntu CI，并在 `test_wav_gain_mcp.py` 连接单侧反转与单声道转换，验证同波形抵消与 PCM16 上限。外部 AI 客户端未验证，正式发布暂缓。

<a id="独立cliでwavの極性を反転する"></a>
## 用独立 CLI 反转 WAV 极性

从 `7ced3a55` 开始，`--invert-polarity` 与 `--describe-polarity` 输出新 WAV，可反转单声道或立体声全部通道，也可选一侧。−32,768 反转后饱和至 32,767，并计数。 [四语言指南](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Windows 左、右与双通道的 4,103 帧均匹配参考，饱和数为 821、821、1,642。覆盖单声道、空输入和拒绝覆盖的两个 CTest、MCP 回归和四语言生成均通过。下一步验证 Ubuntu，并将 `--describe-polarity` 接入 JSON 与 MCP。正式发布暂缓。

<a id="mcpで無音追加後に元の音声を取り出す"></a>
## 通过 MCP 在添加静音后恢复原音频

从 `2c46aa2c` 开始，四语言指南将填充返回的文件名与帧信息传给提取。Windows 复现四个示例，PCM 和格式一致。独立 MCP 从填充后的 7 帧中从第 2 帧恢复原始 4 帧。 [串联静音填充和提取](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

`187165a1` 的 Ubuntu CI 通过 MCP 连续处理。使用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284807292/job/144878797329)

下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 实现 PCM16 极性反转。左、右、双通道反转的 4,103 帧参考与反转 −32,768 时的饱和计数记录在 `artifacts/wav-polarity-reference-f21fd9yh/reference.json`。

<a id="ローカルjsonとmcpでwavに無音を追加する"></a>
## 通过本地 JSON 和 MCP 添加 WAV 静音

从 `5f9eb8ea` 开始，JSON 提供 `describe_padding` 与 `padSilence`，MCP 提供 `portable_dsp_wav_pad_silence`。Windows 验证前后长度、空输入、RIFF 上限和拒绝覆盖。用返回的起始位置及原帧数提取可以恢复逐字节一致的 PCM。四语言指南新增调用并保留布局图。 [为 WAV 添加静音](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

`2c46aa2c` 的 Ubuntu CI 通过 CTest 与 MCP stdio。Windows 的四语言示例与 12,308 帧参考 PCM 一致。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284416370/job/144877538426)

<a id="独立cliでwavの先頭と末尾に無音を追加する"></a>
## 用独立 CLI 给 WAV 首尾添加静音

从 `0f612f51` 开始，`--pad-silence` 与 `--describe-padding` 在单声道或立体声 PCM16 前后添加指定的静音帧，原 PCM 保持不变。检查输出头部上限后创建新 WAV，返回前后新增数及原始帧数。 [四语言指南](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

Windows 为 8,201 帧在头部加 7 帧、尾部加 4,100 帧，12,308 帧 PCM 匹配 `903a4761000afbf72b544e8047d7416ca49d2c53b189e4119a7ccec823c167ec`。参考位于 `artifacts/wav-padding-reference-swmsc4pf/reference.json`。两个 CTest、MCP 回归及四语言命令通过，`3c64d514` 的 Ubuntu 单体任务也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47283029222/job/144872977689)

<a id="ローカルjsonとmcpでpcm16-wavを逆再生用に書き出す"></a>
## 通过本地 JSON 和 MCP 反向输出 PCM16 WAV

从 `b51f034a` 开始，JSON 提供 `describe_reverse` 与 `reverse`，MCP 提供 `portable_dsp_wav_reverse`。Windows 中单声道、立体声及零帧文件反转两次后恢复原字节。拒绝目录外输入输出及覆盖。四语言指南新增 JSON 调用并保留帧反转图。 [反向输出 WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

`0f612f51` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 运行四语言示例，与 8,201 帧参考 PCM 一致。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47282603822/job/144871574900)

<a id="独立cliでpcm16-wavを逆再生用に書き出す"></a>
## 用独立 CLI 反向输出 PCM16 WAV

从 `30a598d9` 开始，`--reverse` 与 `--describe-reverse` 从末尾逐块读取，并反转各块内的帧顺序。新 WAV 保留样本值、通道顺序、采样率和帧数。 [四语言指南](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Windows 处理 8,201 帧立体声，与参考 PCM SHA-256 `effc17f239e4e95c8a17753480303e0a59566de21f1bc2b6fffae01044ac49b8` 一致。参考位于 `artifacts/wav-reverse-reference-k8hwg55f/reference.json`。两个 CTest、MCP 回归及四语言命令通过，`8c8047e3` 的 Ubuntu 单体任务也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281968339/job/144869478126)

<a id="ローカルjsonとmcpでpcm16-wavを再生順につなぐ"></a>
## 通过本地 JSON 和 MCP 按播放顺序拼接 PCM16 WAV

从 `9a6ed3f7` 开始，JSON 提供 `describe_concatenation` 与 `concatenate`，MCP 提供 `portable_dsp_wav_concatenate`。Windows CTest 和 stdio 核对了传递提取结果、两种输入顺序、连接帧数和空输入。四语言指南新增 JSON，并保留 CLI 帧示意图。 [拼接 WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another)

`30a598d9` 的 Ubuntu CI 通过 CTest 与 MCP stdio。Windows 的四语言 JSON 示例与 4,103 帧参考 PCM 一致。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281558455/job/144868152828)

<a id="独立cliでpcm16-wavを再生順につなぐ"></a>
## 用独立 CLI 按播放顺序拼接 PCM16 WAV

从 `c039d600` 开始，`--concatenate` 与 `--describe-concatenation` 按指定顺序拼接采样率和通道数一致的 WAV。两段 PCM 原样复制，第一段帧数就是连接点。 [四语言指南](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Windows 将 4,097 帧与 6 帧连接成 4,103 帧，匹配参考 PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`。两个 CTest、MCP 回归和指南命令通过。参考位于 `artifacts/wav-concat-reference-j8w_94tu/reference.json`；`8e437fc3` 的 Ubuntu 单体任务也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280566756/job/144864865893)

<a id="mcpでステレオwavを左右に分けて再結合する"></a>
## 用 MCP 分离并重组立体声 WAV

从 `7e06c87b` 开始，四语言指南分离左右通道，再根据返回的通道标签和文件名构造组合请求。Windows 执行各示例并确认 PCM 与音频格式一致。独立 MCP 也确认交换输入顺序会交换左右通道。 [复现分离与组合](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

`c039d600` 的 Ubuntu CI 通过 MCP 测试。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280167336/job/144863541310)

<a id="ローカルjsonとmcpでモノラルwav-2本をステレオに組み立てる"></a>
## 通过本地 JSON 和 MCP 将两个单声道 WAV 组合成立体声

从 `d33374d0` 开始，JSON 提供 `describe_stereo_join` 和 `joinStereo`，MCP 提供 `portable_dsp_wav_join_stereo`。Windows CTest 与 MCP stdio 确认两个输入均须位于音频目录，并拒绝不匹配及覆盖。分离再组合恢复原始 PCM。四语言指南新增调用示例并保留左右布局图。 [组合两个单声道 WAV](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

`f946352b` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 运行了四语言 JSON 示例。独立 JSON 将 4,103 帧分离再组合，与参考 PCM 一致。报告：`artifacts/wav-stereo-join-reference-oc47vdrm/round-trip-qbbqdmqx/report.json`。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279567967/job/144861562380)

<a id="独立cliでモノラルwav-2本をステレオに組み立てる"></a>
## 用独立 CLI 将两个单声道 WAV 组合为立体声

从 `245a1b80` 开始，`--join-stereo` 与 `--describe-stereo-join` 接受采样率和帧数一致的两个 PCM16 WAV，第一个写入新文件的左声道，第二个写入右声道。 [四语言指南](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Windows 的 4,103 帧与参考 PCM 标识 `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb` 一致。还验证了采样率和长度不匹配、RIFF 头上限以及拒绝覆盖。两个 CTest、MCP 回归和四语言生成通过，`d33374d0` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279204269/job/144860367378)

<a id="ローカルjsonとmcpでステレオwavの片側を取り出す"></a>
## 通过本地 JSON 与 MCP 导出立体声的单侧通道

从 `9ce5bdb1` 开始，JSON 提供 `describe_channel_selection` 与 `selectChannel`，MCP 提供 `portable_dsp_wav_select_channel`。Windows CTest 和 stdio 核对左右输出 PCM、所选通道、峰值及拒绝无效选择。四语言指南保留原图并增加 JSON 示例。 [导出单侧通道](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

`e2940919` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 运行四语言指南的 JSON 并核对参考 PCM。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47278283334/job/144857301509)

将左右单声道逐样本交错后，4,103 帧参考与原始立体声 PCM 一致。采样率或长度不同的输入位于 `artifacts/wav-stereo-join-reference-oc47vdrm/`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 实现立体声组合并核对 `reference.json` 的 PCM SHA-256。

<a id="独立cliでステレオwavの片側を取り出す"></a>
## 用独立 CLI 导出立体声 WAV 的单侧通道

从 `39c26a52` 开始，`--select-channel` 与 `--describe-channel-selection` 将左或右侧 PCM16 复制到单声道 WAV，并返回所选通道与输出峰值。 [四语言指南](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Windows 的左右各 4,103 帧与独立参考逐字节一致。两个 CTest、MCP 回归和四语言生成通过，`9ce5bdb1` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277957826/job/144856239489)

<a id="mcpでトリム後にフェードをかけて元の位置を記録する"></a>
## 用 MCP 对修剪后的片段淡变并保留源位置

从 `20358b32` 开始，四语言指南将修剪输出交给淡变，并由客户端记录原始起始帧。Windows 运行各示例后，输出对应源帧 2 至 6 的 5 帧 PCM 一致。独立 MCP 还拒绝了超出修剪后长度的淡变。 [复现连续处理](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

`594079b4` 的 Ubuntu CI 通过 MCP 连续测试。本地 JSON 的独立结果位于 `artifacts/trim-fade-reference-z_jw0ngg/report.json`。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277316857/job/144854116456)

从 4,103 帧立体声提取左右参考 PCM，SHA-256 和处理边界样本位于 `artifacts/wav-channel-reference-2dk1_0mj/reference.json`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 加入将指定通道写到单声道 WAV 的处理。

<a id="ローカルjsonとmcpでwavの先頭と末尾を切り詰める"></a>
## 通过本地 JSON 与 MCP 修剪 WAV 两端

从 `89659873` 开始，JSON 提供 `describe_trim` 和 `trim`，MCP 提供 `portable_dsp_wav_trim`。返回输出名、原 WAV 的起始帧和前后帧数。Windows 确认了参考 PCM 一致和拒绝覆盖。独立 MCP 分析零帧 WAV，两个通道的峰值及 RMS 均为零。现有图仍适用于相同阈值和范围选择，继续保留在四语言指南中。 [修剪 WAV 两端](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

`20358b32` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 直接运行四语言指南的 JSON，与参考 PCM 一致。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276885711/job/144852689992)

<a id="独立cliでwavの先頭と末尾を切り詰める"></a>
## 使用独立 CLI 修剪 WAV 两端的低电平内容

从 `9aaabb51` 开始，`--trim` 和 `--describe-trim` 找到任一通道超过阈值的首尾帧，并将两者之间的 PCM 原样复制到新 WAV。若所有帧均不超过阈值，则生成零帧文件。输出返回原始帧数和保留区间的起始帧。 [四语言指南](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Windows 修剪 8,195 帧立体声素材，从第 4,095 帧起保留 3 帧，与参考 PCM 逐字节一致。参考见 `artifacts/wav-trim-reference-vithhg9i/reference.json`。两个 CTest、MCP 回归和四语言命令通过，`27670061` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276168674/job/144850331300)

<a id="ローカルjsonとmcpでwavのdcオフセットを補正する"></a>
## 通过本地 JSON 与 MCP 校正 WAV 直流偏移

从 `08a3ba74` 开始，JSON 提供 `describe_dc_removal` 和 `removeDcOffset`，MCP 提供 `portable_dsp_wav_remove_dc_offset`。按通道顺序返回前后偏移并汇总削波数。Windows 核对了单声道、立体声 PCM 和残留值、削波数及拒绝覆盖。独立 MCP 重新测量校正后的 WAV，与报告值一致。 [四语言指南](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

`9aaabb51` 的 Ubuntu CI 通过 CTest 与 MCP stdio。Windows 运行四语言指南的 JSON 并核对立体声参考 PCM。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47275765289/job/144849008712)

<a id="独立cliでwavのdcオフセットを補正する"></a>
## 用独立 CLI 校正 WAV 直流偏移

从 `469ef105` 开始，`--remove-dc-offset` 与 `--describe-dc-removal` 从每通道扣除平均值并舍入为整数 PCM16，再写入新 WAV。结果返回前后实测偏移和削波数。 [四语言指南](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Windows 与参考 PCM 逐字节一致。4 帧单声道校正后均值为零；4,100 帧立体声中 2,050 个样本削波，剩余偏移左约 −0.125008、右 0.125。参考位于 `artifacts/dc-removal-reference-ia21389v/reference.json`。两个 CTest、MCP 回归及四语言命令通过，`31e8ecfa` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274918951/job/144846234130)

<a id="ローカルjsonとmcpでwavのdcオフセットを測る"></a>
## 通过本地 JSON 与 MCP 测量 WAV 直流偏移

从 `0c081462` 开始，当可执行程序支持时，JSON 与 MCP 接受 `includeDcOffset`。为 true 时每通道增加 `dcOffsetLinear`。Windows 验证了正负值、空范围为零、拒绝无效类型及默认分析和峰值比较兼容性。运行四语言指南的 JSON 后，从第 4,094 帧起的 5 帧得到左右 0.175 和 −0.175。 [四语言指南](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

`469ef105` 的 Ubuntu CI 通过 CTest 和 MCP stdio。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274473088/job/144844762140)

<a id="独立cliでwavのdcオフセットを測る"></a>
## 用独立 CLI 测量 WAV 的直流偏移

从 `d630b290` 开始，`--inspect --include-dc-offset` 返回 PCM16 各通道带符号的平均振幅 `dcOffsetLinear`，可与范围选择和分段峰值合用。 [四语言指南](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Windows 核对 4,101 帧的全文件偏移左 `5129/32808`、右 `-769/4101`，以及从第 4,094 帧取 5 帧的左 `7/40`、右 `-7/40`。验证了空范围、PCM16 正负上限和默认 JSON。参考位于 `artifacts/dc-offset-reference-0c8z097e/reference.json`。两个 CTest、MCP 回归及四语言指南通过，`d64c1385` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273815411/job/144842598420)

<a id="mcpでモノラル変換したwavのレベルを測る"></a>
## 用 MCP 测量转为单声道后的 WAV 电平

从 `efdbc178` 开始，四语言指南将单声道输出文件名交给 MCP WAV 分析。Windows 运行各示例，前两帧峰值 0.25、后两帧静音、全文件 RMS 约 0.1768，均符合预期。独立 MCP 确认分析没有改变文件字节和音频目录的文件列表。 [复现步骤](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

`d630b290` 的 Ubuntu CI 通过独立 MCP 连续操作测试。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273340438/job/144841022205)

<a id="ローカルjsonとmcpからステレオwavをモノラルへ変換"></a>
## 通过本地 JSON 与 MCP 将立体声 WAV 转为单声道

从 `c97b2fc6` 开始，JSON 提供 `describe_downmix` 和 `downmix`，MCP 提供 `portable_dsp_wav_downmix`。在音频目录生成新单声道 WAV，返回输入输出通道数、文件名和峰值。Windows CTest 和 MCP stdio 验证了 PCM、架构、拒绝单声道输入和拒绝覆盖。 [四语言指南](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

`2b68fdb8` 的 Ubuntu CI 通过 CTest 和 stdio。Windows 直接执行了四语言指南的 JSON，与参考 PCM 一致。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272753160/job/144839067683)

本地 JSON 分析了 4,101 帧单声道转换结果，峰值 1.0、RMS 约 0.505，与独立计算一致。报告位于 `artifacts/downmix-reference-xs1if33m/downmix-inspect-iajnpboz/report.json`。

<a id="独立cliでステレオwavをモノラルへ変換"></a>
## 用独立 CLI 将立体声 WAV 转为单声道

从 `add0f74e` 开始，`--downmix` 和 `--describe-downmix` 对左右 PCM16 逐样本取平均，中间值向远离零的整数舍入。单声道新 WAV 保留采样率和帧数，结果返回实测峰值。 [四语言指南](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Windows 的 4,101 帧输出与独立参考 PCM SHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` 一致。验证了相消、正负上限、舍入、4,096 帧处理边界、空输入和拒绝覆盖。两个 CTest、MCP 回归与四语言生成通过；`c97b2fc6` 的 Ubuntu CI 也通过 `portable-dsp-standalone`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272414558/job/144837971231)

<a id="mcpでwavを切り出して両端にフェードをかける"></a>
## 通过 MCP 提取 WAV 片段并在首尾淡变

从 `a60b281f` 开始，四语言指南将提取结果文件名交给淡变调用。Windows 直接运行四个示例，从 8 帧输出预期的 6 帧。独立 MCP 验证了日文文件名、保留源 WAV 和提取文件，以及拒绝超过片段长度的淡变。 [复现 MCP 连续处理](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

`516b92c9` 的 Ubuntu CI 通过独立 MCP 测试。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47271694297/job/144835574115)

为立体声转单声道准备了 4,101 帧参考，覆盖中间值远离零舍入、通道相消和正负上限。PCM SHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` 记录在 `artifacts/downmix-reference-xs1if33m/reference.json`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 实现 CLI 并核对参考值。

<a id="ローカルjsonとmcpからwavにフェードをかける"></a>
## 通过本地 JSON 和 MCP 对 WAV 淡入淡出

从 `df1e299b` 开始，JSON 提供 `describe_fade` 和 `fade`，MCP 提供 `portable_dsp_wav_fade`。在音频目录创建新 WAV 并返回文件名和实测峰值。Windows 的 CTest 和 stdio 验证 PCM、无效长度、重叠及保留已有文件。四语言指南增加了调用示例。 [WAV 淡变](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

`06053926` 的 Ubuntu CI 通过 CTest 与 MCP。Windows 另从 4,100 帧的第 4,090 帧起提取 10 帧，并对前 2 帧和后 3 帧淡变，全部 10 帧 PCM 一致。报告位于 `artifacts/fade-reference-n47jb99r/extract-fade-ji057ryn/report.json`。 [Ubuntu 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270993698/job/144833266296)

<a id="独立cliでwavの先頭末尾にフェードをかける"></a>
## 用独立 CLI 对 WAV 首尾淡变

从 `b2d96bf4` 开始，`--fade` 和 `--describe-fade` 对各通道应用共同的线性增益，帧数含增益 0 和 1 两端。零表示省略，一帧或重叠会在输出前拒绝。GainTimeline 与 GainSmoother 保留跨块状态。 [四语言指南](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Windows 比对了 4,100 帧立体声前 5 帧和后 9 帧的结果，参考 PCM SHA-256 为 `c0134d25f284a0cb9c2d8f2647fd574f1da55113fe3cdf69d8bd02f940c31fc6`。两个 CTest、MCP 回归和四语言生成通过，`df1e299b` 的 Ubuntu `portable-dsp-standalone` 也通过。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270610271/job/144832032975)

<a id="mcpでwavを正規化して前後を比較"></a>
## 通过 MCP 归一化 WAV 并比较前后

从 `ccd5cec9` 开始，四语言指南包含立体声示例生成及两次 MCP 调用。Windows 客户端用归一化结果的文件名比较，前两帧峰值左从 0.5 降至 0.25、右从 1 降至 0.5，后两帧保持静音。左右 RMS 均减半，比较不改变文件字节。 [复现对比](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

`bbe044fe` 的 Ubuntu CI 通过 MCP。Windows 复现了四语言指南的代码和 JSON。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。真实 AI 客户端未验证，正式发布暂缓。 [Ubuntu 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269892291/job/144829641221)

独立计算了 4,100 帧立体声前 5 帧和后 9 帧的线性淡变。PCM SHA-256 位于 `artifacts/fade-reference-n47jb99r/reference.json`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 中实现，并核对首尾静音及 4,096 帧处理边界。

<a id="ローカルjsonとmcpからwavのピークを正規化"></a>
## 通过本地 JSON 和 MCP 归一化 WAV 峰值

从 `2138361b` 开始，JSON 提供 `describe_normalization`、`normalize`，MCP 提供 `portable_dsp_wav_normalize`。在配置目录中创建新 WAV，返回目标值、实测峰值和增益。Windows 两个 CTest 与独立 MCP stdio 验证单声道及立体声 PCM 精确一致、日文文件名、无效目标、拒绝目录外输出、保留已有文件。 [归一化 WAV 峰值](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

`42c08a2d` 的 Ubuntu CI 通过 `portable-dsp-standalone`。Windows 另用本地 JSON 处理 4,100 帧立体声，33 个窗口的最高峰值从 0.5 变为 0.75。结果见 `artifacts/portable-dsp-wav-inspection-reference/normalization-comparison-ymtt5d79/comparison.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269360855/job/144827882047)
<a id="wavのピークを指定値に正規化"></a>
## 将 WAV 归一化到目标峰值

从 `f50ab092` 开始，CLI `--normalize` 用所有通道的最大绝对样本计算共同增益，并输出实测峰值与削波数。Windows 将 0.5 调至 0.75 的 PCM SHA-256 与独立参考一致。检查了正负上限、零目标、静音或空输入、无效目标以及拒绝覆盖。两个 CTest、MCP 回归与四语言生成通过。 [归一化 WAV 峰值](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

`2138361b` 的 Ubuntu CI 通过包含归一化的 `portable-dsp-standalone`。用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 复测。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268750407)

<a id="ローカルjsonとmcpからwavを切り出す"></a>
## 通过本地 JSON 与 MCP 提取 WAV

从 `724b506d` 开始，可在配置的音频目录中提取 PCM16。Windows MCP 检查了架构、PCM 精确匹配、日文文件名、保留输入和禁止覆盖。本地 JSON 拒绝越界并拒绝目录外引用。两个 CTest、MCP 和四语言生成通过。 [提取 WAV 范围](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

下一步验证峰值归一化。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测，正式发布暂缓。

`0235f76d` 的 Ubuntu CI 通过 JSON 与 MCP 提取。将峰值从 0.5 调至 0.75 的 1.5 倍增益和独立计算的 PCM SHA-256 位于 `artifacts/portable-dsp-wav-inspection-reference/peak-normalization-reference.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268083147)

<a id="pcm16-wavの指定範囲を別のファイルに切り出す"></a>
## 将 PCM16 帧提取到新 WAV

从 `835ef34f` 开始，CLI `--extract` 将指定帧写入新 WAV。Windows 第 4095 至 4097 帧及样本 SHA-256 与独立 WAV 逐字节一致。验证了全部帧、末尾空范围、日文文件名、拒绝越界和拒绝覆盖。两个 CTest、MCP 回归和四语言生成通过。 [提取 WAV 范围](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

`724b506d` 的 Ubuntu CI 通过 CLI 提取与已有 MCP 回归。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267725240)

<a id="wavの解析範囲全体でrmsの変化を比較"></a>
## 比较 WAV 选定范围的 RMS 变化

从 `f4fe54df` 开始，CLI、JSON 与 MCP 的比较可以附带各通道 RMS。Windows 5 帧 0.5 倍增益与独立计算一致，RMS 差左约 −0.158113883、右约 −0.223606798。验证了分段峰值、默认格式、空范围为零、拒绝缺失 RMS 和输出架构。两个 CTest、MCP 与四语言指南通过。 [纳入 RMS 变化](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

下一步精确提取 PCM16。使用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测 MCP。正式发布暂缓。

`c5a40ee4` 的 Ubuntu CI 通过。第 4095 至 4097 帧的独立参考 WAV 和 SHA-256 位于 `artifacts/portable-dsp-wav-inspection-reference`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267074269)

<a id="ローカルjsonとmcpから2つのwavを直接比較"></a>
## 通过本地 JSON 和 MCP 直接比较两个 WAV

从 `b7394bca` 开始，配置目录中的文件可只读比较分段峰值。Windows 的本地 JSON 与 MCP 核对差值符号、输出架构、没有改动文件，以及拒绝目录外引用和不同采样率。两个独立 CTest、MCP 和四语言生成通过。 [直接比较文件](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

`d8ea1c50` 的 Ubuntu CI 通过 JSON 与独立 MCP 比较。5 帧的 RMS 参考位于 `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/rms-reference.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47266421503)

<a id="wav加工前後の区間ピーク差をjsonで取得"></a>
## 将 WAV 的分段峰值差导出为 JSON

从 `6b85e77d` 开始，独立示例输出每段前后峰值和差值。Windows 的独立 PCM 参考确认首段为 −0.25、−0.5，静音为零，交换输入后符号反转。验证了原文件保留、拒绝覆盖与不匹配、既有 SVG，两个 CTest、MCP 和四语言生成均通过。 [导出峰值差](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

`b7394bca` 的 Ubuntu CI 通过独立示例和 MCP。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47265999624)

<a id="wav加工前後のピークを同じ時間軸で比較"></a>
## 比较 WAV 处理前后的峰值

从 `5e909c15` 开始，预览可接受两个分析 JSON。Windows 核对应用增益 0.5 后 PCM 振幅减半，SVG 在同一帧坐标上的高度减半。采样率、通道、范围或窗宽不同会被拒绝。单输入显示、Chrome、两个 CTest、MCP 回归及四语言生成通过。 [比较波形图](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

下一步以 JSON 返回分段差值。用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 复测。外部 AI 和远程连接未验证，正式发布暂缓。

`824885fc` 的 Ubuntu CI 通过图形再生成和 MCP。独立计算的 PCM 峰值差保存于 `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/delta-reference.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47264606338)

<a id="wavの区間ピークをsvgで表示"></a>
## 把 WAV 分段峰值绘制为 SVG

从 `cba34c23` 开始，独立 Python 样例从 JSON 按通道绘制柱形。Windows 的 2、2、1 帧分段对应宽度 200、200、100，高度对应峰值。还在 Chrome 验证了显示及重生成一致、空或无效输入和拒绝覆盖。两个 CTest、MCP 及四语言生成通过。 [绘制波形预览](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

下一步在同一时间轴显示处理前后。用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 复测。外部 AI 和远程连接未验证，正式发布暂缓。

`014be7be` 的 Ubuntu CI 通过再生成与 MCP。`artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200` 保存分析与 SVG，独立 PCM 读取确认增益 0.5 使所有 5 帧振幅减半。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47263603136)

<a id="wavの波形プレビュー向けに区間ピークを取得"></a>
## 获取波形预览的分段峰值

从 `bc90e027` 开始，分析返回每段起始位置、实际帧数和各通道峰值。Windows 核对第 4095 至 4099 帧的 2、2、1 分段，覆盖跨读取块、空范围、无效段长和 4096 段上限。两个 CTest、MCP 数值和错误及四语言指南通过。 [使用波形分段峰值](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

下一步绘制独立波形。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测 MCP。外部 AI 与远程连接未验证，正式发布暂缓。

`acdfd449` 的 Ubuntu CI 通过相关测试。`artifacts/portable-dsp-wav-inspection-reference/preview-layout-reference.json` 将 2、2、1 帧分配为总宽 500 中的 200、200、100。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47261930615)

<a id="wavの指定フレームだけを解析"></a>
## 只分析 WAV 的指定帧范围

从 `a2e67643` 开始，CLI、JSON 和 MCP 接受起始帧及长度。Windows 取 4,100 帧中从 4095 开始的 3 帧，峰值左 0.5、右 1.0，RMS 左 0.408248290463863、右 0.577350269189626，与参考一致。末尾零帧、越界、全文件分析和增益也已验证。两个独立测试、MCP 和四语言生成通过。 [选择分析范围](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

下一步是波形预览的分段峰值。使用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 和 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。外部 AI 与远程连接未验证，正式发布暂缓。

`cb7749a6` 的 Ubuntu CI 通过单体和 MCP。`artifacts/portable-dsp-wav-inspection-reference/envelope-reference.json` 保留从 4095 起 5 帧、按每段 2 帧划分的峰值参考。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47259809478)

<a id="wavの解析ゲイン結果にmcpの出力スキーマを追加"></a>
## 为 WAV 分析和增益添加 MCP 输出架构

从 `a3a4695f` 开始，MCP 工具列表发布分析和增益的成功结果架构。Windows 客户端核对实际响应，并验证拒绝越界测量值和结构错误的增益结果。下一步加入指定帧范围。

`3d72429d` 的 Ubuntu CI 通过单体及架构测试。`artifacts/portable-dsp-wav-inspection-reference` 的参考中，从 4095 帧起 3 帧的 RMS 为左约 0.408248290463863、右约 0.577350269189626。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258844690)

<a id="pcm16-wavのピークとrmsをclimcpで取得"></a>
## 通过 CLI 和 MCP 测量 PCM16 WAV 的峰值和 RMS

从 `d40854dd` 开始，CLI `--inspect`、本地 JSON `inspect` 与 MCP `portable_dsp_wav_inspect` 共享只读 PCM16 RIFF 读取和结果格式。48 kHz 立体声 4 帧得到峰值左 0.5、右 1.0，RMS 左 0.3535533905932738、右 0.5。Windows 的两个单体测试和独立 MCP 验证覆盖 4,100 帧处理边界、单声道、空与损坏输入、保留源文件及增益。四语言指南已更新。 [测量峰值和 RMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Ubuntu CI 的单体和 MCP 测试通过。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。外部 AI 与远程连接未验证，正式发布暂缓。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258511632)

<a id="ローカルmcpからportable-dspのwav処理を呼ぶ"></a>
## 通过本地 MCP 调用 Portable DSP 的 WAV 处理

从 `6cae72d7` 开始，独立 MCP 适配器公开 WAV 增益。MCP Python SDK 1.30.0（MIT）固定在独立环境，并复用本地工具的输入架构、处理和错误。Windows Python 3.12 的独立 JSON-RPC 客户端验证了 2025-11-25 初始化、工具发现、日文文件名、输出 PCM、结构化结果及拒绝覆盖、目录外引用和无效增益。也核对了 2 个独立示例和四语言指南。 [连接步骤](../sdk/portable-dsp/README.md#connect-a-local-mcp-client) · [官方 MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v1.30.0)

`12f82099` 的 Ubuntu CI 通过独立 MCP、单体 C++ 和 WAV 测试，也通过 Ubuntu CLAP 与 Windows 独立验证器。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47257646696)

下一步加入只读 PCM16 WAV 分析，分别验证各通道峰值与 RMS。用 `python -B examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测 MCP。外部 AI 应用连接、远程通信及真实 DAW 的 CLAP 重开仍待验证，正式发布暂缓。

本地 `artifacts/portable-dsp-wav-inspection-reference` 中创建了 48 kHz 立体声 4 帧样例。将 PCM16 除以 32768 后，预期峰值左 0.5、右 1.0，RMS 左 0.3535533905932738、右 0.5。

<a id="ローカルの外部ツールにwav処理を公開"></a>
## 向本地外部工具开放 WAV 处理

从 `25a9169c` 开始，本地适配器通过 UTF-8 JSON 接受能力发现与 WAV 处理。发现使用可执行程序实际支持的格式和增益范围生成输入架构。处理接受配置的音频目录内的文件名，返回新 WAV 文件名及结果或错误码。Windows Python 3.12 的 2 个独立测试核对了日文文件名、PCM、绝对及父路径、设备名、输入缺失和拒绝覆盖。四语言指南生成通过。 [本地 JSON 工具](../sdk/portable-dsp/README.md#use-the-local-json-tool)

`45bb6b4a` 的 Ubuntu CI 通过 4 个核心及 2 个独立示例测试，也拒绝了指向音频目录外 WAV 的符号链接。Ubuntu CLAP 和 Windows 独立验证通过。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47256689281)

下一步接入可选 MCP 标准输入输出适配器，并用独立客户端核对发现、执行与错误。回归命令为 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`。REST 和真实 DAW 的 CLAP 重开仍未验证，正式发布暂缓。

<a id="外部pythonプロセスからportable-dspのwav処理を呼ぶ"></a>
## 由外部 Python 进程调用 Portable DSP 的 WAV 处理

从 `4e58a6ee` 开始，Python 标准库示例用独立进程运行 WAV 工具，`--json-errors` 给出带版本的错误码。Windows 的两个安装库 CTest 通过，核对了发现、PCM、结果 JSON，以及无效增益、输入缺失、损坏 WAV、不支持的格式、拒绝覆盖和缺少可执行文件。四语言指南生成通过。 [外部 Python 客户端](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

`e6c30acd` 的 Ubuntu CI 通过 4 个核心和 2 个含外部 Python 客户端的独立示例测试。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47255804945/job/144782678416)

下一步以 `sdk/portable-dsp/examples/standalone/wav_gain_client.py` 为边界，向本地外部工具提供能力发现与执行。使用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 回归验证。真实 DAW 的 CLAP 项目重开仍待隔离环境，正式发布暂缓。

<a id="portable-dspのwav処理とパラメーターを取得"></a>
## 查询 Portable DSP 的 WAV 处理和参数

从 `f9f2f4f2` 开始，`portable_dsp_wav_gain --describe` 返回操作名、契约和结果版本、支持的音频及通道数，以及增益的单位、数值表示和范围。Windows 通过 4 个核心测试及 2 个独立示例测试，参数上下限的输出样本与预期一致。下一步用外部调用者验证发现、执行与结构化错误。 [使用说明](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`6baf5a7e` 的 Ubuntu CI 也通过 4 个核心及 2 个独立示例测试。GCC 关于文件关闭函数属性的警告通过用 lambda 包装关闭操作修正。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254961970)

<a id="portable-dspでwavを加工する独立cli"></a>
## 用独立 Portable DSP CLI 加工 WAV 文件

从 `e64b6392` 开始，`portable_dsp_wav_gain` 使用已安装的 Portable DSP 读单声道或立体声 PCM16，应用线性增益，输出单独的 WAV 和 JSON。Windows Clang 23.1.6 通过 4 个核心测试和 2 个独立示例测试。Python 标准库核对了 4,100 帧立体声、JSON、单声道削波、奇数长度的辅助块、日文文件名、截断输入及拒绝覆盖。四语言指南生成通过。 [为 WAV 应用增益](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`f9f2f4f2` 的 CI 通过 Ubuntu 单体与 CLAP 及 Windows CLAP 验证。MCP、REST、其他格式和真实 DAW 重新加载 CLAP 仍待验证。正式发布暂缓。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254671339)

<a id="clapの状態復元と処理中のオートメーションを検証"></a>
## 验证 CLAP 状态恢复与音频处理中的自动化

从 `643cc847` 开始，测试宿主在获取事件时暂停音频线程，由主线程恢复相同的增益 0.5。继续后，当前块应用自动化增益 0，下一块用恢复的 0.5。Windows 测试宿主、独立 `clap-validator` 0.4.1 的 CTest 和四语言指南生成检查通过。 [保存和恢复 CLAP 增益](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

针对 `244f418e` 的 CI 47252970247 通过 Ubuntu CLAP 与单体运行，以及 Windows 宿主与独立验证器。未更新修订的本地对照版本被拒绝。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47252970247)

隔离的 REAPER 7.86 在启动时扫描现有 VST3 超时，项目试验未开始。下一步是在干净环境验证 CLAP 增益保存、重新打开和 PCM 一致性。本地准备文件位于 `artifacts/reaper-786-test`。正式发布暂缓。

<a id="独立clap検証をwindows-ciに追加"></a>
## 将独立 CLAP 验证加入 Windows CI

从 `4b06c25b` 开始，可选 CTest 使用官方 `clap-validator` 0.4.1。Windows 核对发行 ZIP 的 SHA-256 并运行增益效果的 44 项，32 项通过、12 项不适用，无失败和警告。验证包括状态字节、短流读写及带样本位置的自动化。四语言指南与 Windows CI 使用同一发布物。真实 DAW 项目重新读取未验证，正式发布暂缓。 [运行独立 CLAP 验证](../sdk/portable-dsp/README.md#run-independent-clap-validation)

针对 `3642f390` 的运行 47247740907 通过 Windows 独立 CLAP、Ubuntu CLAP 以及不依赖 CLAP 的 Ubuntu 单体测试。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47247740907)

<a id="clapゲインの状態を保存して別インスタンスで復元"></a>
## 保存 CLAP 增益状态并在另一实例恢复

从 `5cc6de7f` 开始，通过 `clap.state` 保存和恢复增益，使用含标识和版本的 12 字节记录，支持流的多次短读写。Windows 验证了增益 0.5 的保存字节、在另一实例读取和出音、向宿主发送更新通知。也检查了读写错误、版本不符、非有限值和尾部多余字节。无效读取不改变增益。四语言指南已更新。真实 DAW 项目重新读取未验证，正式发布暂缓。 [保存和恢复 CLAP 增益](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

针对 `b5ae1246` 的 Ubuntu CI 运行 47246977958 通过 CLAP 状态保存恢复测试及独立的无 CLAP 测试。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246977958)

<a id="portable-dspの任意clapゲインエフェクトを試作"></a>
## 用 Portable DSP 试作可选的 CLAP 增益效果

从 `8b9a40ae` 开始，独立 CMake 项目仅依赖安装后的 Portable DSP 与官方 CLAP 1.2.7。立体声 Float32 的 Gain 参数按帧生效，同一帧采用最后一个值。Windows 测试宿主实际加载 `.clap`，验证独立输出、原地处理、无效事件拒绝及参数生效。CLAP 头文件固定在 `29ffcc273be7c7c651f6c9953b99e69700e2387a`。新增 Ubuntu CI 和四语言指南。真实 DAW、状态保存和专用界面待验证，正式发布暂缓。 [CLAP 示例](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

针对 `d46dd54d` 的运行 47246172335 在 Ubuntu 通过 CLAP 模块加载及处理，独立的无 CLAP 任务也通过。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246172335)

<a id="portable-dspで別々の入力出力バッファーを扱う"></a>
## 处理独立的输入和输出缓冲

从 `ceb25228` 开始，通道独立的平滑器和延迟加入单独输出的重载。独立输入保持原样，仅允许同通道的完全重合做原地处理。部分重叠、跨通道输入输出重叠及输出间重叠会在处理前拒绝。Windows 验证了样本一致、混合原地和独立输出、拒绝后重试与延迟历史。4 个库测试与独立应用通过，更新了四语言指南。插件宿主与实时性能未验证，正式发布暂缓。 [独立输出契约](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

针对 `12eb78da` 的运行 47245174093 在 Ubuntu 通过独立构建、测试、安装和外部应用运行。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47245174093)

<a id="portable-dspでチャンネル別の音声バッファーを処理"></a>
## 使用 Portable DSP 处理各通道独立缓冲

从 `2b5abe32` 开始，`GainSmoother` 与 `Delay` 通过 `process_planar` 直接处理通道独立的 Float32 数组。增益和延迟输出逐样本与交错处理一致，处理中切换布局也保留状态。空通道、越界事件、延迟通道数不匹配均在不改变音频与状态的情况下被拒绝。Windows 的 4 个库测试和独立安装库应用通过，此前 Ubuntu 的独立任务 47243500937 也通过。真实插件宿主和实时性能未验证，正式发布暂缓。 [处理各通道独立缓冲](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

针对 `a63e504a` 的运行 47244326725 在 Ubuntu 通过独立构建、测试、安装和外部应用运行。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47244326725)

<a id="portable-dspでシーク直後のゲインを復元"></a>
## 恢复 Portable DSP 跳转后的增益

从 `8bef4aa9` 开始，`GainTimeline::restore_before` 只处理此前的预定点，恢复重播帧之前的平滑器状态，无需重新处理音频。正好位于跳转帧的事件留给正常分块处理。Windows 从 14 帧的每一帧重播都与连续播放一致，并检查了斜坡中途、目标变更边界、64 位上限及无效初始增益。3 个库测试、独立安装库应用和四语言生成通过。插件宿主和实时性能未验证，正式发布暂缓。 [恢复跳转后的增益](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

<a id="portable-dspでゲインの予定を音声ブロックに割り当てる"></a>
## 将预定增益变更分配到 Portable DSP 音频块

`e58d0fff`。`GainTimeline` 将宿主绝对帧上的变化点映射为块相对的 `GainRampEvent`。边界点位于下一块偏移 0。输出容量不足时返回所需事件数，不消耗事件，可重试同一块。Windows 验证了超过 2 的 53 次方的帧位置、64 位上限及整段与分块输出一致。三个库测试、使用已安装库的独立应用和四语言指南检查通过。定位跳转后的平滑器恢复和真实插件宿主接入留待后续实现。 正式发布暂缓。 [将预定增益映射到音频块](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks)

<a id="portable-dspでブロックをまたぐゲインのランプを処理"></a>
## 使用 Portable DSP 处理跨块增益斜坡

`c87343ed`。`GainSmoother` 从事件帧起，在指定帧数内把线性振幅增益改变到目标。状态跨块保留，目标中途改变时从最近应用的增益开始新的斜坡。重置可指定固定值。Windows 核对了整块和分块一致、斜坡中断、空块、重置及无效事件不改状态。两个库测试和使用已安装库的独立应用通过。四语言指南加入示例和图。插件宿主接入及实时性能未验证。 正式发布暂缓。 [跨音频块调整增益](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

<a id="portable-dspでフレーム単位のゲイン変更を処理"></a>
## 使用 Portable DSP 逐帧修改增益

`3bf6e7b2`。`process_gain_events` 从指定帧起切换所有通道的增益。块边界的事件位于下一块的偏移 0。立体声整块与分块处理的输出及传递到下块的增益均一致。超范围、重复、无序或非有限事件会在改写音频和状态前被拒绝。Windows 的两个库测试和独立应用测试通过，四语言指南和图也已更新。下一步验证宿主在块边界传递变更及平滑契约。 正式发布暂缓。 [增益事件 API](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block)

<a id="portable-dspの単体cに固定長ディレイを追加"></a>
## 为独立的 Portable DSP C++ 加入固定长度延迟

`cf4b999a`。`ProcessSpec` 指定采样率、最大块长和通道数，`Delay` 以整数帧实现延迟。准备阶段分配历史缓冲，处理阶段不分配。立体声整块与分三块处理的输出和延迟尾部一致。无效准备或处理保持历史，重置后从静音开始。Windows 的两个库测试和使用已安装库的独立应用测试通过。四语言指南补充示例和处理图。插件宿主和实时性能未验证。 正式发布暂缓。 [跨块延迟音频流](../sdk/portable-dsp/README.md#delay-a-stream-across-blocks)

<a id="portable-dspの単体c実行を開始"></a>
## 以独立 C++ 应用运行 Portable DSP

`90b1b967`。开发计划将 Portable DSP 作为 OSTF SDK 的独立组件。Windows 仅复制 `sdk/portable-dsp` 即可用 Clang 23.1.6 和 CMake 构建、测试并安装。位于另一目录的 C++ 应用加载已安装目标，两个立体声帧输出为 `0.25, -0.25, 0.5, -0.5`。新增四语言指南和 MIT 通知。推送到 develop 后确认 Ubuntu 独立任务。适配器、实时性能和 Studio 迁移尚未验证。下一步设计采样率、最大块长、准备和重置的处理契约。 正式发布暂缓。 [独立 C++ 预览](../sdk/portable-dsp/README.md)

<a id="拡張wavヘッダーの整数pcmを照合できるようにした"></a>
## 核对扩展 WAV 头中的整数 PCM

`305510f1`。TypeScript 与 Python 的通用 PCM 检查支持 `WAVE_FORMAT_EXTENSIBLE` 整数 PCM，范围为单通道或双通道且有效位深等于存储位深。验证器核对扩展大小、子类型和通道掩码。DAW 核对读取了 16 位单声道 WAV，并验证样本与原文件 SHA-256。84 项 MusicXML 测试、TypeScript 的 24 位立体声回归和两个 SDK 之间的 64 个冻结案例在本地通过。四语言指南与 API 使用条件已更新。 独立 DAW 输出尚未验证。 正式发布暂缓。 [DAW 诊断指南](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics) · [WAV 扩展头规范](https://learn.microsoft.com/en-us/windows/win32/api/mmreg/ns-mmreg-waveformatextensible)

<a id="dawの出音検証でriffwaveの構造も確認"></a>
## 验证 DAW 音频时也检查 RIFF/WAVE 结构

`17748e3f`。验证器使用 SDK 的 PCM RIFF/WAVE 结构检查。即使样本值相同，字节率不一致、重复数据块或 RIFF 边界外有多余字节也会返回 `wav-invalid`。带有正确填充的辅助块的 WAV 可以通过。83 项 MusicXML 测试以及 12 kHz、48 kHz 共 12 个诊断案例在本地通过。四语言指南记载了格式标记 1 的条件。 独立 DAW 输出尚未验证。 正式发布暂缓。 [音频诊断](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics)

<a id="daw診断を48-khzでも照合"></a>
## 增加 48 kHz 的 DAW 诊断核对

`844a58c6`。复现工具可分别生成 12 kHz 和 48 kHz 的 6 个案例，`--check` JSON 带有已验证的采样率。48 kHz 采样率错误样例将头部设为 12 kHz，同时保持帧数。本地两种采样率共 12 个案例通过，12 kHz 的 `expectations.json` 逐字节一致。develop 的 Ubuntu 任务分别执行并保留报告，四语言指南加入 48 kHz 命令。 正式发布暂缓。 [复现诊断检查](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)

针对 `576311bb` 的 GitHub Actions 运行 47236406998 中，两种采样率均通过且报告已保存。尚未采集独立 DAW 输出。适配器可用后，将用 48 kHz 请求核对音频和保存历史。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47236406998)

<a id="dawアダプターの保存タイミング証跡を必須にできるようにした"></a>
## 允许要求 DAW 适配器提供保存和时间证据

`3e33d1b3`。`run-adapter --require-evidence` 可要求保存历史、冲突前后的定时接受记录和原始 MusicXML。验证器将记录与保存的 OSTFP 核对，并在 JSON 中汇总缺失文件。原有只检查音频的路径仍可选用证据。两种路径的 82 项 MusicXML 测试在本地通过，四语言命令与参照链接已核对。此前运行 47235036012 的 6 项 DAW 诊断通过，Ubuntu 分发停在翻译检查。 独立 DAW 输出尚未验证。 正式发布暂缓。 [要求适配器提供证据](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#require-adapter-evidence)

<a id="dawの書き出し診断を4言語で案内"></a>
## 以四种语言说明 DAW 导出诊断

针对 `28e45e31` 的运行 47233073116 通过 DAW 诊断、Windows 和 macOS 分发及 Ubuntu 和 macOS 原生验证。Ubuntu 分发在多语言资料检查时停止。独立的四语言指南对应 6 个案例的步骤与错误代码。本地 6 个案例通过，其中旧撤销案例返回退出码 2 和修订号 3、2。下一步用 `tools/render_reader_editions.py collect` 的分文件报告核对 MusicXML 文档中的数值、采样位置和术语。 独立 DAW 输出尚未验证。 正式发布暂缓。 [四语言诊断指南](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47233073116)

<a id="daw診断のci成功を確認しオフライン配布資料のリンクを修正"></a>
## 确认 DAW 诊断通过并修正离线分发链接

针对 `276ab9cf` 的运行 47232017411 通过独立诊断任务并保存 6 份 JSON。Ubuntu 分发验证通过 API 索引，随后因离线规范链接到开发中的冻结规范而停止。从规范入口移除该开发章节并重新生成四种语言，本地候选架构及分发布局验证通过。总览仍提供冻结规范链接。按文件和语言汇总的新报告确认，21 个文件所缺的 4999 个片段与修改前相同。 独立 DAW 输出尚未验证。 正式发布暂缓。 [诊断结果与分发验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47232017411)

<a id="ciを止めていたapi用例へのリンクを修正"></a>
## 修正导致 CI 停止的 API 示例链接

针对 `42edd05e` 的 GitHub Actions 运行 47231389051 在三个系统上均未通过 TypeScript API 文档时效检查。示例调用位置移动后，重新生成了 TypeScript 和 JavaScript 两个页面。本地 API 索引和 6 个 DAW 诊断均通过。诊断移到独立 Ubuntu 任务，便于单独查看结果。加入这条进度前，本地目录仍缺 4990 个翻译片段。下一步确认独立任务并继续补齐翻译。 独立 DAW 输出尚未验证。 正式发布暂缓。 [修复前的 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47231389051)

<a id="developのciで診断再現データを照合"></a>
## 在 develop CI 中核对诊断复现数据

`35abf899`。Ubuntu SDK 验证任务加入生成及核对 6 类 DAW 诊断并保存 JSON 的步骤。相同命令在本地通过。下一步确认 GitHub Actions 结果，并在取得实际导出后用 48 kHz 请求进行核对。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用诊断复现数据](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="6つの診断例を実際の検証コマンドで一括照合"></a>
## 用实际验证 CLI 批量核对 6 个诊断案例

`d2087c8f`。`--check` 运行全部案例，检查退出码以及标准输出或标准错误中的必要 JSON 字段。即使有不匹配，仍返回全部案例的 CI 可读结果。只恢复缺失的 WAV 时，仅该案例因未返回预期错误而失败。下一步在 develop CI 自动执行并保留 JSON。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用诊断复现数据](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="アダプター向けの診断再現データを追加"></a>
## 添加面向适配器的诊断复现数据

`17119917`。12 kHz 样例可在不启动 DAW 的情况下复现 6 个案例。缺少 WAV、采样率错误、保存阶段错误、撤销修订过期、接受记录过期和保存历史 JSON 无效，均返回预期的退出码及 JSON 字段。81 项 MusicXML 测试通过。下一步是在 CI 中统一执行。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用诊断复现数据](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="証跡ファイルの読み取りエラーを切り分け"></a>
## 区分证据文件的读取错误

`8458c94e`。验证用 JSON 的语法、编码和大小错误与保存历史或接受记录的内容不匹配分别诊断，依次返回行列、字节偏移或大小上限。可选证据先于音频比较读取。81 项 MusicXML 测试通过，两个 SDK 的 12 kHz 与 48 kHz 合成自检一致。下一步为适配器开发者提供诊断代码和字段的复现示例。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="保存履歴と受け入れ記録の失敗箇所をjsonで返す"></a>
## 以 JSON 返回保存历史及接受记录的具体失败位置

从 `fb90fac4` 开始，保存历史错误会返回失败的操作、字段、预期值和实际值。接受记录错误会说明是在冲突前还是冲突后、所核对的阶段，以及 OSTFP 和 MusicXML 摘要。CLI 检测到了引用旧修订的撤销和复用冲突前的记录。两个 SDK 的 48 kHz 合成自检通过。下一步将证据 JSON 的编码或语法错误与内容核对失败区分开。 独立 DAW 的输出尚未验证，正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="wav書き出しの設定違いとアダプターの失敗を区別"></a>
## 区分 WAV 导出设置偏差与适配器失败

从 `fffd70df` 开始，WAV 采样率、通道数、位深或帧数有差异时返回预期值和实际值。无效 WAV 头、PCM 截断、文件缺失、异常退出及超时各有独立代码。两个 SDK 的 12 kHz 和 48 kHz 合成自检通过。下一步在 JSON 中区分保存历史和接受记录的失败阶段以及预期值与实际值。 独立 DAW 的输出尚未验证，正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="取り違え診断をアダプター向けのjsonでも返す"></a>
## 以适配器可读的 JSON 返回文件混淆诊断

从 `af3fda7f` 开始，验证命令增加 `--diagnostics-json`。代码区分 OSTFP 状态、源 WAV 变化、录音素材引用和音频不匹配，并可提取首个偏差帧及匹配候选项。即使本地适配器写入标准错误，验证器也只返回一条 JSON。72 项 MusicXML 测试和两个 SDK 的 48 kHz 合成自检通过。下一步结构化采样率、通道数、帧数、缺失文件和超时错误。 独立 DAW 的输出尚未验证，正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="ostfpの保存段階と録音の参照先を診断"></a>
## 诊断 OSTFP 保存阶段和录音素材引用

从 `afdc9a63` 开始，即使提交的 OSTFP 重新压缩过，只要内容对应其他阶段，验证器也会指出该阶段。若两个源 WAV 都保留但区段引用变化，则报告区段、通道及实际和预期素材 ID。70 项 MusicXML 测试和两个 SDK 的 48 kHz 合成自检通过。下一步将这些诊断以适配器可处理的 JSON 返回。 独立 DAW 的输出尚未验证，正式发布暂缓。 [诊断文件混淆](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="書き出したwavのチャンネルと保存段階の取り違えを診断"></a>
## 诊断导出 WAV 的通道及保存阶段混淆

从 `afafadc9` 开始，若 OSTFP 内的源 WAV 变化，验证器显示文件名、通道、实际 SHA-256 和预期值。若逐通道输出不匹配，则逐帧与其他参考 WAV 比较并列出匹配项。样例把冲突保存的音频放入正常保存的 WAV，结果同时指出音频相同的冲突阶段和撤销阶段。两个 SDK 的 48 kHz 合成自检通过。下一步诊断 OSTFP 阶段错误和素材引用变化。 独立 DAW 的输出尚未验证，正式发布暂缓。 [诊断文件混淆](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="アダプターの部分出力と時間切れを検出"></a>
## 检测适配器输出不完整和超时

从 `df53ee5b` 开始，验证器会逐一列出缺失的 OSTFP、WAV 和 MusicXML。它拒绝正常退出但缺少 3 个文件的合成适配器，并验证超时和退出码 7 的诊断。已生成的部分文件会保留供排查。66 项 MusicXML 测试和两个 SDK 的 48 kHz 自检均通过。下一步检测导出时混淆的保存阶段或通道。 独立 DAW 的输出尚未验证，正式发布暂缓。 [运行并验证适配器](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="指定したdawアダプターを実行しその出力を照合"></a>
## 运行指定的 DAW 适配器并核对输出

从 `14cde333` 开始，新增命令检查准备好的输入及 SHA-256，再调用本地适配器并验证导出的 OSTFP、WAV 及可选的保存历史和接受记录。48 kHz 合成适配器在两个 SDK 中均通过验证。输入变化、目标已存在或适配器正常退出但返回旧接受记录时，命令会拒绝结果。64 项 MusicXML 测试通过。下一步验证部分导出和超时。 独立 DAW 的输出尚未验证，正式发布暂缓。 [运行并验证适配器](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="外部daw向けに操作と出力を定義した依頼を生成"></a>
## 为外部 DAW 生成定义操作和输出的请求

从 `beb009dc` 开始，12 kHz 与 48 kHz 的 `prepare` 请求新增源 OSTFP 与 MusicXML 的 SHA-256、包含保存冲突的 6 个操作，以及 5 个 OSTFP 和 10 个 WAV 的文件名。拒绝的保存无需导出。请求定义撤销应恢复对方状态，重做应恢复导入速度后的状态。两种采样率的摘要均已核对，61 项 MusicXML 测试通过。下一步是运行本地适配器并验证输出。 独立 DAW 的输出尚未验证，正式发布暂缓。 [外部适配器请求](../examples/sdk/musicxml-playback/README.md#capture-adapter-request)

<a id="daw向けの再現データ一式を出力"></a>
## 导出 DAW 验证所需的完整复现数据

从 `502d5bfc` 开始，参考宿主可一起导出 5 个以 SQLite 保存的 OSTFP、10 个合成 WAV、保存历史、接受记录、MusicXML 和采集来源信息。标准验证命令重新读取 48 kHz 版本的 19 个文件，两个 SDK 的结果一致。导出操作保留已有目录和“参考数据”标识。60 项 MusicXML 测试通过。下一步将外部宿主的文件名和操作流程写入机器可读请求。 尚未采集独立 DAW 的输出，正式发布暂缓。 [导出参考采集数据](../examples/sdk/musicxml-playback/README.md#export-the-reference-capture)

<a id="競合前後のテンポ受け入れ記録を照合"></a>
## 核对冲突前后的速度接受记录

从 `c7bcef5c` 开始，验证器将冲突前后的接受记录与提交的 OSTFP 和原始 MusicXML 核对。它能检测对方移动录音后仍使用旧记录、MusicXML 被重新排版，以及保存或重做未采用已审核播放位置的情况。48 kHz 合成样例同时验证保存历史和接受记录。60 项 MusicXML 测试通过。下一步将参考宿主实际保存的文件与两类记录一起导出。 独立 DAW 的输出尚未验证，正式发布暂缓。 [核对重新审核所用的记录](../examples/sdk/musicxml-playback/README.md#submitted-review-proof)

<a id="提出された保存履歴を5時点のostfpと照合"></a>
## 将提交的保存历史与 5 个 OSTFP 快照核对

从 `9244e69d` 开始，可选验证会检查冲突中被拒绝的保存是否保持存储修订不变，以及重试保存、撤销和重做是否引用正确的修订及 ZIP。若历史记录了重新压缩后的撤销 ZIP 自身的 SHA-256，也能核对它。两个 SDK 均验证了 48 kHz 合成样例，58 项 MusicXML 测试通过。下一步核对冲突前后的速度接受记录。 独立 DAW 的输出尚未验证，正式发布暂缓。 [提交用保存历史的格式](../examples/sdk/musicxml-playback/README.md#submitted-save-trace)

<a id="sqliteに保存したostfpを出音の検証に接続"></a>
## 用 SQLite 保存的 OSTFP 验证音频输出

从 `c00f62ee` 开始，12 kHz 和 48 kHz 自检接入参考宿主的 SQLite 保存流程。另一编辑者先保存录音移动后，宿主拒绝旧候选项目和接受记录，再重新审核。自 SQLite 读取包含保存、撤销和重做的 5 个时点的 OSTFP，两个 SDK 得到的 ZIP 标识和录音位置一致。55 项 MusicXML 测试通过。逐通道 WAV 来自合成音频。下一步是将外部提交的保存历史与相应 ZIP 核对。 尚未采集独立 DAW 的输出，正式发布暂缓。 [验证 DAW 保存和音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="提出されたostfpを両sdkで照合"></a>
## 在两个 SDK 中核对提交的 OSTFP

从 `5a918798` 开始，离线命令使用 Python 核对原生 Visit，也可选择让 JavaScript 验证相同字节。48 kHz 合成样例中，重新压缩的保存 ZIP 与 SDK 生成的重做 ZIP 具有不同的 SHA-256，但两个 SDK 得到的录音位置一致。55 项 MusicXML 测试和已有的录音移动冲突案例通过。下一步将 48 kHz 样例接入 SQLite 的保存、撤销和重做。 独立 DAW 的输出尚未验证，正式发布暂缓。 [验证 DAW 保存和音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="48-khzのsdk候補と再圧縮したostfpを照合"></a>
## 核对 48 kHz SDK 候选项目和重新压缩的 OSTFP

从 `827237a2` 开始，自检读取 SDK 生成的保存与重做候选项目，覆盖 12 kHz 和 48 kHz。48 kHz 候选项目可用 DEFLATE 重新压缩，同时保持 ZIP 前两个成员的规定顺序。SHA-256 会变化，但录音状态、源 WAV 和逐通道 WAV 一致。修改第二个源 WAV 并更新其引用哈希的项目会被拒绝。55 项 MusicXML 测试通过。下一步是在两种 SDK 中核对提交的 OSTFP 的播放位置。 独立 DAW 的输出尚未验证，正式发布暂缓。 [运行 48 kHz 验证](../examples/sdk/musicxml-playback/README.md#capture-at-48-khz)

<a id="48-khzのdaw書き出しを照合できるようにする"></a>
## 验证 DAW 的 48 kHz 导出

从 `94e5770b` 开始，样例增加了 48 kHz 素材与单声道 PCM16 导出，并保留 12 kHz 版本。Python 和 JavaScript 在两个采样率下对照了 5 个时点和 2 个通道。48 kHz 保存后，第二段录音从第 43200 帧开始，于第 59200 帧用尽素材。53 项 MusicXML 测试通过。下一步加入 SDK 生成的候选项目与重新压缩的 ZIP。 尚未采集独立 DAW 的输出，正式发布暂缓。 [核对 DAW 音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="daw検証のフレーム位置を両sdkで照合"></a>
## 在两个 SDK 中核对 DAW 验证所用的帧位置

从 `39d39e9c` 开始，Python 与 JavaScript 的原生 Visit 在 5 个时点、2 个通道的帧位置一致。验证器会报告首个不匹配的帧、实际值、预期值和最大误差。合成输入在第 10800 帧暴露了一帧延迟，在第 15000 帧发现了静音区间残留的音频。52 项 MusicXML 测试通过。下一步为无法导出 12 kHz 的 DAW 增加 48 kHz 选项。 独立 DAW 的输出尚未验证，正式发布暂缓。 [核对 DAW 音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="dawの保存ファイルとチャンネル別wavを照合する手順を追加"></a>
## 新增 DAW 保存文件与各通道 WAV 的核对流程

从 `966bb830` 开始，离线流程检查两个通道的速度修改、撤销和重做。验证 5 个时点的 OSTFP 及 10 个单声道 WAV，并核对源 WAV、播放起点、源帧位置和静音区间。52 项 MusicXML 测试和 CLI 通过。验证器能发现延迟一帧、静音区间出现声音以及撤销时误还原其他编辑者位置的情况。实际 DAW 输出尚未采集，正式发布暂缓。下一步用两个 SDK 的原生 Visit 核对手算预期值。 [验证 DAW 保存和渲染音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="録音の配置を変更した相手の編集をundo後も保持"></a>
## 撤销后保留其他编辑者移动的录音位置

从 `ed3dfb9a` 开始，保存冲突样例将第二段录音从 tick 1440 移到 720。新位置跨越 144 BPM 变化点，因此重新审核会重算秒位置和静音区间。速度修改后，录音从 `144/173` 秒开始；撤销后，从 `3/4` 秒开始。保存、撤销和重做都保留对方选定的 tick 及两个 WAV。Python 和 JavaScript 的 ZIP 与 SQLite 记录一致，48 项 MusicXML 测试通过。下一步是验证实际 DAW 保存文件与逐通道音频。正式发布暂缓。 [复现录音移动冲突](../examples/sdk/musicxml-playback/README.md#multiple-recordings-move)

<a id="別の編集者が差し替えたwavを再確認とundoで保持"></a>
## 在重新审核和撤销时保留其他编辑者替换的 WAV

从 `d03dae2c` 开始，样例让另一编辑者修改第二个 WAV 读取区间内的一个采样，更新 Production 和 Manifest 的引用哈希并先保存。Core、第一个 WAV 及两段录音的秒位置不变。两个参考宿主都拒绝旧候选项目，并在重新审核时记录新 WAV 的哈希。重新应用、撤销和重做均保留替换后的 WAV，ZIP 和 SQLite 记录也一致。48 项 MusicXML 测试通过。下一步验证第二段录音位置变更的冲突。实际 DAW 未验证，正式发布暂缓。 [复现 WAV 替换冲突](../examples/sdk/musicxml-playback/README.md#multiple-recordings-replacement)

<a id="複数録音のテンポ変更で保存競合とundoredoを照合"></a>
## 核对多录音速度编辑的保存冲突、撤销和重做

从 `3166c6cf` 开始，两个实现都复现了另一编辑者先保存含两个 WAV 的 OSTFP Manifest。即使 Core 不变，旧接受记录也会失效，只有经过重新审核的候选项目才能保存。撤销和重做后的 OSTFP 与各阶段 ZIP 逐字节一致，并保留两个通道的录音位置、WAV、后续速度和记谱速度标记。Python 和 JavaScript 也读取并核对了对方的 SQLite 保存记录。48 项 MusicXML 测试通过。下一步验证仅替换第二个 WAV 的冲突。实际 DAW 未验证，正式发布暂缓。 [保存和恢复多个录音](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)

<a id="複数の録音を確認した記録からostfp候補を生成"></a>
## 根据多录音审核记录生成 OSTFP 候选项目

从 `14fced30` 开始，使用多录音接受记录生成 OSTFP 候选项目，并重新打开核对全部区段的通道、位置、源帧和 WAV。按字节比较，仅开头的 BPM 和受影响的引用哈希变化。JavaScript 读取实际候选项目，并与独立 OSTFP 样例核对两个通道。48 项 MusicXML 测试和 CLI 通过。下一步是验证多录音的保存冲突、撤销和重做。实际 DAW 输出未验证，正式发布暂缓。 [生成多录音候选项目](../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

<a id="複数の録音をまとめて確認済みとして記録"></a>
## 为多个录音一并记录审核确认

从 `1b306d54` 开始，Python 参考命令加入多录音接受记录，核对完整比较结果以及原始 OSTFP、Core、MusicXML 和每个 WAV 的 SHA-256。第二个 WAV 改一个采样、只保存 Manifest、以及调换记录中的 WAV 顺序均会被拒绝。47 项 MusicXML 测试、CLI 生成和重新验证以及两种 SDK 的预览核对通过。下一步是核对所有已确认录音并生成候选项目。实际 DAW 输出未验证，正式发布暂缓。 [确认并重新验证多个录音](../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

<a id="チャンネルごとに異なるwavを使う録音の位置を両sdkで照合"></a>
## 在两个 SDK 中核对使用不同 WAV 的录音

从 `7aa7ef84` 开始，一个 OSTFP 分别绑定 8,000 Hz 和 11,025 Hz 的 WAV。速度变化前后的 Python 预览结果与 JavaScript 原生 Visit 一致。第二段录音虽移动了起点，仍保留源范围 `[1000,5000)` 和 `95/1764` 秒的静音。45 项 MusicXML 测试、原有录音帧与 Comp 核对以及两个单区段保存恢复示例通过。下一步是统一记录所有区段和 WAV 的审核结果。实际 DAW 输出未验证，正式发布暂缓。 [核对多个录音](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="同じテンポ変更が複数の録音に与える影響を比較"></a>
## 比较同一速度编辑对多个录音的影响

从 `ae8cee26` 开始，Python 参考示例增加 `--all-recordings`，用于比较分别位于两个音频通道的录音。第二段录音处在 144 BPM 区间内，即使歌曲中的秒位置移动，播放时长和源结束帧也保持不变。45 项 MusicXML 测试和双语言的两个既有保存、恢复示例通过。多个区段的审核属于只读操作，下一步使用 JavaScript 原生 Visit 核对绑定了不同 WAV 的双通道位置。实际 DAW 未验证，正式发布暂缓。 [复现多录音对比](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="録音区間の途中でテンポが切り替わる場合の保存と復元"></a>
## 保存并恢复跨越速度变化点的录音

从 `22f89c41` 开始，验证样例在录音内部的 tick 960 设置 144 BPM 速度变化。JavaScript 将 Core 的 BPM 原始数值读为有理数，并将跨速度区间的播放时长与 SDK 的源帧结果核对。Python 和 JavaScript 的保存冲突、重新应用、撤销和重做、录音秒位置、WAV 与 ZIP 标识及 SQLite 保存记录均一致，原有样例也重新验证。下一步将只读审核扩展到多个录音区段。实际 DAW 音频输出未验证，正式发布暂缓。 [复现录音速度验证](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済み録音テンポの保存と復元を両sdkで照合"></a>
## 在两个 SDK 中核对已确认速度的保存和恢复

从 `4ac3af4c` 开始，JavaScript 参考宿主对照原始 ZIP、Core、MusicXML 和 WAV 验证接受记录，并复现保存冲突、重新应用、撤销和重做。各阶段的 ZIP 标识、录音位置及静音区间与 Python 一致。双方读取对方的 SQLite 数据库，均找到 4 条成功保存记录，拒绝时无记录。下一步是比较录音区段内部还有速度变化的情况。实际 DAW 未验证，正式发布暂缓。 [两个宿主的复现步骤](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポを条件付き保存とundoに接続"></a>
## 将已确认的录音速度接入条件保存和撤销

从 `4c5c5b1a` 开始，Python 参考宿主复现了另一个编辑者先保存 Manifest 的冲突。即使包内 Core 未变，接受记录也会失效，只有重新审核并生成的候选项目才能保存。撤销和重做恢复了各阶段的 ZIP、录音位置和静音区间，WAV 和记谱速度标记也一致。下一步是在 JavaScript 参考宿主中核对保存记录和原生播放位置。正式发布暂缓。 [保存和恢复录音速度](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポからostfp候補を生成"></a>
## 根据已确认的录音速度生成 OSTFP 候选项目

从 `b7dd2877` 开始，参考命令重新验证接受记录，再更新开头的播放 BPM 和受影响的引用哈希。录音 tick、源帧范围、后续速度、记谱标记和 WAV 均保留。6 项测试通过，CLI 候选生成、拒绝过期记录、6.0 架构验证，以及 JavaScript 重新读取 WAV 和原生播放位置均通过。下一步是接入条件保存、撤销和重做。正式发布暂缓。 [根据已确认的速度生成候选项目](../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)
