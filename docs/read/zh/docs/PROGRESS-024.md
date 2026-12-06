<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-024.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2301–2306

<a id="pythonから先読みリミッターの末尾を左右別に取り出す"></a>
## 从 Python 将前瞻限幅器尾音读入独立声道

独立 Python 限幅器示例支持分声道处理，前瞻版本还能分声道读出尾音。测试在同一句柄上交替使用两种布局，并验证未写入的输出区域保持原样。较早的库也通过了交错处理与尾音读取测试。

<a id="先読みリミッターの末尾をチャンネル別バッファで受け取る"></a>
## 将前瞻限幅器尾音输出到独立声道缓冲区

Portable DSP 的 C 与 C++ API 可将前瞻限幅器的尾音读入独立声道。外部 C 示例在前瞻处理中切换布局，分别以交错和分声道方式读取两帧待输出音频。

<a id="pythonのコンプレッサーを左右別のバッファで使う"></a>
## 使用分离的立体声缓冲区运行 Python 压缩器

独立 Python 示例 `Compressor` 新增 `supports_planar` 和 `process_planar`。分声道与交错处理共享包络，并通过不同异常报告无效缓冲区和非有限值。还在加入分声道支持前的库上验证了交错处理。

<a id="portable-dspのcコンプレッサーを左右別のバッファで使う"></a>
## 使用分离的立体声缓冲区运行 Portable DSP C 压缩器

C ABI 增加了压缩器分声道输入和输出。外部 C 示例验证左声道峰值会使左右声道按同一比例衰减，并确认拒绝重叠缓冲区或非有限值后，切回交错处理时释放状态依旧连续。

<a id="pythonのディレイをチャンネル別バッファで処理する"></a>
## 使用分声道缓冲区处理 Python 延迟

独立 Python 示例 `FixedDelay` 增加了 `supports_planar` 和 `process_planar`。它借用各声道缓冲区，并与同一句柄的交错处理共享延迟历史。加载较早的 ABI 1 库时也验证了交错处理。

<a id="portable-dspのcディレイをチャンネル別バッファで処理する"></a>
## 使用独立声道缓冲区处理 Portable DSP C 延迟

C ABI 新增分声道延迟输入和输出。外部 C 示例使用不同的左右声道信号，验证切换到分声道输出再切回交错输出时，两帧延迟历史能够延续。示例还测试了输出重叠和声道数不匹配。
