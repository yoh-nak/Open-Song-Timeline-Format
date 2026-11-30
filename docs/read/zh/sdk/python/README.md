<a id="open-song-timeline-format-sdk-for-python"></a>
# Python 版 OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/python/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/python/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/python/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/python/README.md)



[读取已保存的 MIDI 控制点](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素时序](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window)

[描述的语言参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/reference/python/README.md)

Python SDK 编辑 **0.6.0** 它在 GitHub 发布中作为一个轮子。它阅读核心分数和OSTFP包,保留原始比特,并提供精密编辑、验证和转换。运行时间操作使用 Python 标准图书馆。 [下载 SDK 0.6.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [规格和SDK范围](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0)

要在性能顺序中显示重复的行,请 `read_core_visit_note_window`是的每个结果都保持其源笔记和门在那个通道上听到。 [工作例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0/examples/sdk/visit-note-window) 一条路线现在可以明确地在一个通道上休息。 [路径例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-wheel"></a>
## 安装和检查本地轮子

使用 Python 3.11 或更高版本的项目虚拟环境。安装下载的轮子。

```sh
python -m pip install --no-index ./ostf_sdk_development-0.6.0-py3-none-any.whl
```

测试此分支构建的 0.10.0 候选包时，请在安装命令中使用实际候选包的文件名。安装后的 SDK 显示 0.10.0，并声明支持 serial-dsp-tanh。上方下载链接指向已发布的 SDK 0.6.0。

下面的例子列出了由安装的连接所宣布的报价。

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

用途 `ostf-validate --auto-core song.ostf` 要确认一个单独的分数。JSON 报告确定了执行的检查。SDK 还提供 `ostf-convert` 和 `ostf-lite`是的每个操作都有自己的支持输入、预算和诊断。 [API 参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="lite変換"></a>
### 稍微转换

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

转换先和报告中指定新文件名。如果无法执行严格的缩写,则可以通过报告查看拒绝的项目。使用前提交的最高限度 `--max-input-bytes`、`--max-output-bytes`、`--max-events` 是的。

<a id="develop-from-source"></a>
## 从源头发展

在存储库的根运行 `python tools/bootstrap_baseline.py`然后, `python -m unittest discover -s sdk/python/tests`是的在虚拟环境中使用源链,运行 `python -m pip install -e sdk/python`是的构建背景是粘贴到设置工具77.0.3。

SDK是MIT许可的。看 `LICENSE` 和 `UNICODE-LICENSE` 包含的通知。

[SDK 0.2.0 笔记窗示例和钢琴滚动](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#note-window)
