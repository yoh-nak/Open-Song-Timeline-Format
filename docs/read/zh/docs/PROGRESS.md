<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[按音高引导提取](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · Python 示例 --refine-harmonics 在 64 种 80 至 200 毫秒合成混音中将误校正从 16 次减至 0 次。单独衰减音的 16 种 ±25 音分偏差均得到校正。

[按音高引导提取](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · Python 示例 --refine-harmonics 在 32 种合成混音中将误校正从 16 次减至 0 次。另一位歌手的四次录音中，8 种偏调条件有 7 种比未校正时的目标误差更低。

[按音高引导提取](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · Python 示例新增 --refine-harmonics。四段 VocalSet 元音的 24 种偏调条件下，目标误差均降低，伴奏泄漏最多增加 2.49 dB。

[按音高引导提取](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · Python 示例 steady-phase/3 支持音高稳定且呈指数衰减的声音。对 220 Hz 合成音的 +25 音分偏差，12 种条件中的成功校正数从 6 增至 12。96 种近邻音条件均无误校正。

[按音高引导提取](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · Python 示例采用 steady-phase/2 减少误校正。将 220 Hz 与 218 或 222 Hz 混合时，48 种条件中改动正确引导值的次数从 30 降至 0。

[按音高引导提取](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Python 示例新增可选音高校正。混合 220 和 277 Hz 时，±25 和 ±50 音分的目标误差均降低。残差信号的瞬态峰值仍位于第 72000 帧，保留 95.83% 的幅度。四段 VocalSet 元音在 +25 音分时无变化。不支持连续跟踪或乐器识别。

[按音高引导提取](../sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3)。Windows x64 动态及静态 C 宿主的三种分块结果一致。已测量四段 VocalSet 录音。同音及谐波会通过。未验证乐器分离、其他系统或实际 DAW。

[分离结果](../sdk/source-separation/README.md#separation-result) · HPSS 和乐器分轨为独立能力。在 Windows x64 上验证了动态及静态 C 宿主、44 个分块、中途失败，以及 Python 同时保存或丢弃两个 WAV 和 JSON。乐器分轨尚未提供或评估。


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

| 记录编号（最早为 1） | 日期 | 本页首个标题 |
|---|---|---|
| [3701–3724](PROGRESS-038.md) | 2026-12-20 | 2026-12-20 OSTFPの操作別判定と復元を公開SDKで照合 |
| [3601–3700](PROGRESS-037.md) | 2026-12-19 – 2026-12-20 | 2026-12-20 · mano から「あの」への声帯音源と音量 |
| [3501–3600](PROGRESS-036.md) | 2026-12-17 – 2026-12-19 | 「かさ」と「かざ」の短い子音 |
| [3401–3500](PROGRESS-035.md) | — | 在读取交付文件之前核对已审查的 OSTFP |
| [3301–3400](PROGRESS-034.md) | — | 在两个 DAW 中复核同一个源自 OSTF 的 Tuning 状态 |
| [3201–3300](PROGRESS-033.md) | — | 验证保存的增益变化与滤波、延迟的处理次序 |
| [3101–3200](PROGRESS-032.md) | — | 用 WASAPI 数据包时间区分缺失区间和波形差异 |
| [3001–3100](PROGRESS-031.md) | — | 在三种采样率下测量 CLAP 侧链回调 |
| [2901–3000](PROGRESS-030.md) | — | 导出时核对 WAV 和预览设置 |
| [2801–2900](PROGRESS-029.md) | — | 验证保留原生操作范围之外的已保存 AAX 数据 |
| [2701–2800](PROGRESS-028.md) | — | 移除 CLAP 后仅用 VST3 重新打开 OSTFP |
| [2601–2700](PROGRESS-027.md) | — | 在宿主内将 Core 与工具引用保存为同一修订 |
| [2501–2600](PROGRESS-026.md) | — | 在 Linux 上重放其他操作系统保存的侧链工程 |
| [2401–2500](PROGRESS-025.md) | — | 在 Visit 编辑中保留单声道音轨到立体声总线的路由 |
| [2301–2400](PROGRESS-024.md) | — | 通过 SDK 保存侧链连接增益 |
| [2201–2300](PROGRESS-023.md) | — | 将 Portable DSP 的 C 音源直接渲染到独立声道缓冲区 |
| [2101–2200](PROGRESS-022.md) | — | 将档案 014 全部 100 条记录列入四种语言索引 |
| [2001–2100](PROGRESS-021.md) | — | 使用项目的片段 ID 生成四小节 |
| [1901–2000](PROGRESS-020.md) | — | 在 Linux 复核 Windows 与 macOS 的记录 |
| [1801–1900](PROGRESS-019.md) | — | 去除 24 位 WAV 的直流偏移 |
| [1701–1800](PROGRESS-018.md) | — | 将底鼓与军鼓放在 6/8 的八分音符位置 |
| [1601–1700](PROGRESS-017.md) | — | 在独立 C++ 应用中使用单音正弦音源 |
| [1501–1600](PROGRESS-016.md) | — | 比较增益削波次数和输出 WAV 端点次数 |
| [1401–1500](PROGRESS-015.md) | — | 验证录音区段变速的接受记录 |
| [1301–1400](PROGRESS-014.md) | — | 和声读取来源滞后时仍更新曲名 |
| [1201–1300](PROGRESS-013.md) | 2026-11-30 | 将录音与项目内的参考音频比较 |
| [1101–1200](PROGRESS-012.md) | — | MIDI take 引用终止之前报告 |
| [1001–1100](PROGRESS-011.md) | — | 保存Render的重新发布与未知扩展的评论区分 |
| [901–1000](PROGRESS-010.md) | — | 通过 C++ Direction 概述,获得 VocalFreedom 的设置和候选人 |
| [801–900](PROGRESS-009.md) | 2026-11-29 | 固定 5.4.0 Validator 也检查歌曲参考 |
| [701–800](PROGRESS-008.md) | 2026-11-29 | 2026-11-29 — Rust SDK 的Expression、Generation、Reproducibility Asset 查看 |
| [601–700](PROGRESS-007.md) | 2026-11-28 – 2026-11-29 | 2026-11-29 — 候选人Production与OSTFP的有限速度保存验证 |
| [501–600](PROGRESS-006.md) | 2026-11-28 | 2026-11-28 — 候选人Render的历史验证CLI |
| [401–500](PROGRESS-005.md) | 2026-11-28 | 2026-11-28 — 音声Take的Section 束縛、衍生、起源、评估保持 |
| [301–400](PROGRESS-004.md) | 2026-11-27 – 2026-11-28 | 2026-11-28 — 试用OSTFP的资产的完整性和参考点 |
| [201–300](PROGRESS-003.md) | 2026-11-27 | 2026-11-27 — 交换的模型转换。 |
| [101–200](PROGRESS-002.md) | 2026-11-27 | 2026-11-27 — M5 分布式会议启动、停止验证 |
| [1–100](PROGRESS-001.md) | 2026-11-26 – 2026-11-27 | 2026-11-27 — M3的Lite转换的数字测试和UTF-8输出的统一 |
