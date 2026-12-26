<a id="反復ごとのテイク選択コンピング"></a>
# 重复选择和计算

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TAKE_COMP_EDITING.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TAKE_COMP_EDITING.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TAKE_COMP_EDITING.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](TAKE_COMP_EDITING.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/TAKE_COMP_EDITING.ja.md)


OSTFP将录音存储在Audio Take Groups中. ▁每个编组选择的间隔及其音频区域。 Python, TypeScript和JavaScribt SDKs可以按回放顺序将已保存的Comp指定给一次访问.

| 操作 | 指定 SDK | 重新装入操作 |
|---|---|---|
| ▁只针对此重复使用不同的comp | `stage_ostfp_audio_visit_comp_selection` 将标识输入到 | ▁在选中的访问中使用该comp |
| ▁这个迭接只发出无声 | Python▁到同一个API `None`, Java 脚本 `null` | ▁在指定的访问中让目标群体保持沉默 |
| ▁未指定 | `clear_ostfp_audio_visit_comp_selection` | 返回组中保存的默认选择 |

类型脚本和 JavaScript `stageOstfpAudioVisitCompSelection` 和 `clearOstfpAudioVisitCompSelection` 使用:您需要 OSTFP 标识符,音频取取取组ID,性能计划ID,以及访问ID. Hold 不同迭代规格,组默认,Core分数,原始音频材料. Repeation of same profile 或 un未指定访问将返回OSTFP的原版.

```mermaid
flowchart LR
  A["Audio Take Groupと既定のComp"] --> B["対象のVisit"]
  B --> C["別のComp、無音、または指定の解除"]
  C --> D["変更後のVisitで使う素材を照合"]
  D --> E["ホストが候補を確認して保存・Undoを管理"]
  D --> F["不足素材を診断"]
  F --> G["正しい素材を結合し再検査"]
  G --> D
```

▁如果您想要通过取消来切换comp并返回默认的时区,请检查目标所选择的新时区再生区所需的材料组合. 简言之. `SDK.UNRESOLVED_RESOURCE` 返回。如果您可以禁用原始的 PCM WAV `bind_ostfp_production_wave` 检查保存了媒体信息,然后根据新的OSTFP身份对结果进行约束和核实。

稳定性包括在有文件证明的生产、表达和便携式DSP条件下的有限访问选择。 记录,构建新的comp,编辑边界,创建交叉花纹和外部实时 DAW 播放回放是单独的任务.

▁在构建了TypeScript版本后,您可以选择并释放同为OSTFP的Python和JavaScribt,回收材料,保存并再加载,并比较Undo和48 kHz参考PCM.

```sh
python -B tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

[公开API](API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [▁按函数排列的性质](../../../../sdk/features/maturity.zh.md#scope-audio-visit-comp-selection) · [复制测试](../../../../tools/check_production_wave_binding.py)
