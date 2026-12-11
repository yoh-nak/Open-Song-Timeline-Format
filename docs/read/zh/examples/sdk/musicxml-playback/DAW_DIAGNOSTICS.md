<a id="diagnose-an-ostf-capture-from-a-daw"></a>
# 诊断 DAW 的 OSTF 采集数据

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](DAW_DIAGNOSTICS.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)



本指南用于检查 DAW 适配器是否保存了正确的 OSTFP 检查点、保留了原始录音，并在预期位置导出了音频。六个示例使用合成数据，可以离线运行。

<a id="diagnostic-fixture"></a>

<a id="run-the-six-sample-captures"></a>
## 运行六个采集示例

请在仓库根目录运行命令，并使用此代码中的 Python SDK。激活虚拟环境后，按下文以可编辑模式安装 SDK。

```sh
python -m pip install -e sdk/python
python tools/bootstrap_baseline.py
```

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
```

第一条命令创建六个 12 kHz 用例，每个用例都故意包含一个错误。第二条命令将验证器的退出码和 JSON 与 `expectations.json` 中的预期结果进行比较，并汇总所有用例的结果。示例检查通过，表示验证器检测到了所有故意设置的错误。

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --check
```

48 kHz 示例覆盖相同的六种诊断。在采样率错误的用例中，验证器预期 48 kHz，实际读到 12 kHz。JSON 报告标明本次验证的采样率。

| 采集问题 | 预期错误代码 | 检查项 |
| --- | --- | --- |
| 缺少通道 WAV 文件 | `capture-files-missing` | 缺失的路径见 `missingFiles` |
| 采样率错误 | `wav-format-mismatch` | 音频格式见 `expected` 和 `observed` |
| OSTFP 检查点错误 | `archive-state-mismatch` | 出错的位置和部件见 `stage` 和 `part` |
| 撤销操作引用了过期的修订 | `save-trace-mismatch` | 出错的位置和部件见 `step` 和 `field` |
| 重复使用时序确认 | `review-acceptance-failed` |  `step`, `stage` 和 `reason` |
| 验证记录的 JSON 格式无效 | `capture-json-invalid` |  `file`, `line` 和 `column` （语法错误时） |

<a id="capture-json-diagnostics"></a>

<a id="read-a-capture-error"></a>
## 读取采集错误

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

此用例以状态码 2 退出，并向标准错误输出写入一个 JSON 对象。字段会指明被拒绝的撤销修订。请先比较 `expected` 和 `observed` ，再重新运行适配器。

验证工具接受单声道 16 位 PCM，可使用标准 WAV 文件头，也可使用声明整数 PCM 子类型且有效位深为 16 的 WAVE_FORMAT_EXTENSIBLE 文件头。验证同时检查 WAV 结构和采样值。即使采样值相同，字节率错误、数据块重复或 RIFF 容器外有多余字节也会返回以下错误。

```text
wav-invalid
```

遇到另一类错误 `stem-pcm-mismatch` 时， `frame` 给出第一个超出容差的帧。如果整个通道 WAV 与另一份参考输出匹配， `referenceMatches` 会列出匹配的输出名称。如果另一位编辑者的保存结果和撤销结果音频相同，则可能出现多个名称。

<a id="require-adapter-evidence"></a>

<a id="require-evidence-from-a-daw-adapter"></a>
## 要求 DAW 适配器提供验证记录

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --require-evidence --diagnostics-json
```

如果测试除了音频之外，还必须验证保存冲突、撤销以及冲突前后的两份时序确认，请使用此选项。

| 必需文件 | 记录内容 |
| --- | --- |
| `save-trace.json` | 保存、冲突、撤销和重做的修订记录 |
| `review-proof.json` | 冲突前后的时序确认记录 |
| `tempo.musicxml` | 审批时使用的原始 MusicXML |

缺少的文件会一并报告，输出目录会保留以供检查。默认模式会验证已提交的证据文件，也接受仅含必需的 OSTFP、WAV 文件和采集元数据的结果。

<a id="replay-capture-report"></a>

<a id="replay-a-retained-capture-report"></a>
## 重新验证已保存的采集报告

请将验证或适配器运行的 JSON 输出与采集文件一并保存。再次验证时，验证器会重复报告中记录的 JavaScript、保存记录和时序审批检查。保存记录或审批文件移动后，可以显式指定其路径。

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --verify-evidence daw-report.json --diagnostics-json
```

验证器比对 OSTFP 和 WAV 的标识，并在有记录时核对采集元数据、保存记录、审批文件和 MusicXML 的哈希。文件发生变化时会报告 `capture-report-mismatch` 并给出文件位置，音频分轨还会注明阶段和通道。旧版报告也可以用其记录的标识和检查项再次验证。

检查保存的 Manifest、Core 和 Production 状态时，验证器比较精确数值，并检查 JSON 类型。它接受等值的十进制写法，并将布尔值变为数值的情况报告为归档状态不匹配。

用途 `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` 记录所提供的 DAW 可执行文件与事务日志的 SHA-256。使用 `--source-commit COMMIT` 并提供完整的 Git SHA，可记录源码修订和验证器标识。两个选项均适用于 `verify` 和 `run-adapter`。复核时请使用生成报告时的同一组选项。这些文件与采集结果的对应关系由操作人员提供。
