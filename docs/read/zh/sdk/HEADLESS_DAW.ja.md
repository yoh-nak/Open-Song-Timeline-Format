<a id="画面を持たないdaw機能とピアノロール編集"></a>
# DAW▁不编辑屏幕和钢琴卷功能

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/HEADLESS_DAW.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/HEADLESS_DAW.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/HEADLESS_DAW.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](HEADLESS_DAW.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/HEADLESS_DAW.ja.md)


DAW 钢琴卷帘、OSTF Tool、乐器编辑器和外部脚本可共享 Core 音符与 MIDI 事件 ID。宿主管理界面、写入权限、修订、保存和撤销。SDK 负责读取、验证和生成修改候选。

<a id="dawの操作と保存先"></a>
## DAWOperation 和目的地

| DAWContact ▁我们 | 在哪里保存核心 | SDK 范围 |
|---|---|---|
| 钢琴滚动范围显示 | `tracks[].clips[].notes[]` | Python 键 `read_core_note_window` 读取音标和原音符间隔 |
| 输入注释 | `notes[].start`、`duration`、`pitch` | Python 键 `stage_core_note_placements` 预览插入到空旋律夹中 |
| 移动、 更改、▁删除注释 | `notes[].start`、`duration`, NoteID | Python 键 `stage_core_note_edits` 在独立 Core 6.0.0 中预览直接音符编辑 |
| 编辑启动速度和分拆音符 | `notes[].velocity`、`notes[]` | ▁在 Python TypeScript.Create 中通过匹配以上注释来编辑配置文件 r1 |
| CC | `midiEvents[]` 是的 `controlChange` | 保留控制器号码并编辑值 0-127 |
| PC | `programChange.program` | 方案0-127。 ▁主机预览与Bank Select CC 0和CC 32的组合. |
| 弯曲 | `pitchBend.value14` | 0^16383,中间为8192. 向圣的转换遵循了音源弯曲范围. |
| 触摸后 | `channelPressure.value`、`polyPressure.value` | 值 0~127. 已分离的频道单元和关键单元,已存在 `targetNoteId` 联系我们 |

下半行是毕通 `read_core_midi_event_window` 抬头看`stage_core_midi_event_values` 编辑预览中已有事件的值。 Events `start` ▁是剪切相对的 Tick。 Source Tick 的半开放分数 `[start, end)` . ▁回放主机在重复扩展后确定位置,并将其映射到音频帧.

<a id="順番に検証できる編集経路"></a>
## 编辑工作流程以进行校验

```mermaid
flowchart LR
  A["DAWのピアノロール / OSTF Tool / プラグイン / 外部スクリプト"] --> B["ホストが選択・権限・改訂を確定"]
  B --> C["SDKでノートとMIDIイベントを参照"]
  C --> D["IDと変更前後の値で提案"]
  D --> E["SDKが検査し保存候補を生成"]
  E --> F["ホストでプレビュー・確定・Undo"]
  F --> G["再読込して結果を照合"]
  G --> H["必要な次の操作を選ぶ"]
  H --> C
```

▁要用工具与插件通过上述建议,▁请检查目标操作对主机和对方的响应, 并固定项目ID, 修订版,▁Track, Clip ID, 以及主机侧面的选定事件ID 。▁您可以使用现有的编辑配置文件 r1 来编辑和分拆音符速度 。▁在此 SDK 预览中,▁您可以独立执行 Python 编辑 MIDI 事件值 。▁当在 通用▁Transport 中发布此编辑时, 添加一个专用的操作 ID 和 修订版, 并只能在连接中明确显示响应 。 Plug- in 实时 MIDI输入/出输出和参数操作需要不同的能力和校正测试 。

▁在连接规格草案中,操作 `edit-midi-event-values` 联系我们 `midi-event-selection` 谈判和使用现有的提案▁Transport. Hosts将选择和修改与现有的编辑会话连接起来.▁例如,从工具收到的以下一行修改:

```json
[
  {"eventId": "expression-1", "before": 48, "after": 80},
  {"eventId": "bend-1", "before": 8192, "after": 10240}
]
```

▁主机检查重复行,无效的ID和修改,然后根据选取快照准备一个候选人.

<a id="画面なしで再現する"></a>
### ▁没有图形用户界面的复制

▁在寄存器的根中运行以下内容: 引用示例更新了CC, PC, Bend, 和Channel Poly的后触, 以确认存储, 重新加载, 撤销和拒绝案件 。

```sh
python -B examples/sdk/tools-editing/check_headless_midi_edit.py sdk/python/src
```

[▁可运行的示例](../../../../examples/sdk/tools-editing/check_headless_midi_edit.py) · [火焰参考](API_REFERENCE.md#stage-existing-core-midi-event-values) · [函数 :](../../../../sdk/features/maturity.zh.md#area-midi-editing) · [编辑配置文件](../examples/sdk/tools-editing/README.md)

<a id="direct-note-edits"></a>

<a id="ノートの移動長さ変更削除"></a>
### 移动、 更改、▁删除注释

`stage_core_note_edits` 取经审查的SHA-256,跟踪和剪辑的ID,选择的音符ID并用音符ID来编辑. 用于移动和调整使用大小 `(開始, 終了)` 出处勾选,▁删除 `None` . 端盘是独有的. 将新间隔保留在同一个剪辑和歌曲内.

SDK检查最多64个单个片段的音符并返回一个更改候选. 保留所要保存的音符的ID,音量,速度和顺序.▁例如,您可以通过ID单独编辑音高相同的音符. Reject 分数包含歌词,MIDI事件,天平,Take程序,播放计划和其他不响应的引用.▁主机确认候选并管理保存和Undo.

```sh
python -B examples/sdk/tools-editing/check_direct_note_edits.py sdk/python/src
```

[注释编辑 API](API_REFERENCE.md#stage-direct-core-note-edits) · [复制测试](../../../../examples/sdk/tools-editing/check_direct_note_edits.py)

<a id="次の実装と受入条件"></a>
### 今后的实施和接受条件

1. ▁在 TypeScript 中重现相同的输入和拒绝,然后与两个独立的工具主机比较承诺,重开和撤销.
2. 重用 TypeScript 的注释编辑并检查歌词,每注表达式,Take and Comp 保存. 分别检查 MIDI 插入,移动和删除 。
3. OSTFP确认所附文件和材料的效果,修改后的参考和文摘对齐. 验证回放,与所保存的结果分开制作.

功能目录区分了阅读,候选生成,保存和Undo,主机集成和每个操作的实时证据.

<a id="piano-roll-tools"></a>

<a id="ostf-toolsからピアノロールを操作する"></a>
## ▁从 OSTF 工具操作钢琴卷

Python SDK 使用 `ostf-score-edit` 同意从"工具"描述符进行操作,并定义了指定单个 Core 的一个片段的范围.▁请参考注释并保存 MIDI, 输入注释到空片段, 移动并删除所选的注释, 并更改现有的 CC/ PC/pitch 弯曲通道/ polyponic 后触碰功能 。

▁这是关于从"工具"返回的编辑建议. Hosts匹配了选择的ID,源盘和分数盘并保存已确认的建议.▁主机还管理了Undo以返回所保存的正本. Python Preview是可用的.

[行动ID、JSON格式、行动确认程序](../examples/sdk/tools-editing/README.md#piano-roll-tools)
