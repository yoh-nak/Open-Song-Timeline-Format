# OSTF SDK C ABI 参考

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[API 参考](../reference/README.zh.md) · [C 函数声明](#c-abi)

C ABI 规定应用程序如何调用已编译的库。在表中按使用场景选择函数，即可查看参数和返回类型。

- [打开 OSTFP 工程前进行检查](#ostfp) · OSTFP (6)
- [处理或合成音频](#portable-dsp) · Portable DSP (70)
- [分离谐波与打击成分](#hpss) · HPSS (4)
- [查找分离方法或按音高提取声音](#separation) · Separation (3)

## OSTFP

[`package_c.h`](../cpp/include/ostf/package_c.h) · [C 示例](../../examples/sdk/check_ostfp_package_c.c)

请单独确认 `ostf_package_c_abi_version()` 返回 1，它与 DSP 独立。预检时传入 NULL 和零容量，获取不含终止符的 JSON 字节数。由调用方分配内存，保持输入不变并再次调用。即使返回 OK，也要检查报告中是否存在阻止打开工程的问题。

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`ostf_package_c_abi_version`](#ostf_package_c_abi_version) | 加载工程读取库 | 取得 ABI 版本号，与头文件核对。 |
| [`ostf_package_status_code_v1`](#ostf_package_status_code_v1) | 记录状态码 | 取得对应的诊断名称。 |
| [`ostf_package_check_archive_sha256_v1`](#ostf_package_check_archive_sha256_v1) | 读取素材前核对已审核的文件 | 无需打开 ZIP，内容不符时返回 OSTF_PACKAGE_C_STALE_ARTIFACT。 |
| [`ostf_package_preflight_external_assets_v1`](#ostf_package_preflight_external_assets_v1) | 查找缺失的录音 | 不访问 URI，JSON 报告列出问题和未解析的可选素材 ID。 |
| [`ostf_package_preflight_opening_v1`](#ostf_package_preflight_opening_v1) | 决定打开工程时启用哪些操作 | 查看各操作是否可用，若可读取还会提供乐曲摘要。 |
| [`ostf_package_preflight_reviewed_opening_v1`](#ostf_package_preflight_reviewed_opening_v1) | 重新打开已审核的工程 | 摘要不符时阻止打开，并在 JSON 中记录 SDK.STALE_ARTIFACT。 |

## Portable DSP

[`c_api.h`](../portable-dsp/include/portable_dsp/c_api.h) · [C 示例](../portable-dsp/examples/c-api/main.c)

确认 `portable_dsp_c_abi_version()` 返回 1。从索引 0 开始枚举功能 ID，直到返回 NULL，确认是否支持 `offline-pitch-v1` 等功能。对同一句柄的调用应串行执行，处理完最后一块后销毁句柄。增益处理使用采样点数，512 帧立体声应传入 1024。

[库与离线效果](#dsp-abi_version) · [增益与失真](#dsp-process_gain) · [延迟](#dsp-delay_create) · [滤波与均衡](#dsp-low_pass_create) · [压缩](#dsp-compressor_preflight) · [峰值限制](#dsp-sample_peak_limiter_create) · [正弦波音源](#dsp-sine_voice_create)

<a id="dsp-abi_version"></a>
### 库与离线效果

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`portable_dsp_c_abi_version`](#portable_dsp_c_abi_version) | 加载 DSP 库 | 处理音频前取得 DSP 的 ABI 版本号。 |
| [`portable_dsp_c_capability_id`](#portable_dsp_c_capability_id) | 只显示支持的效果 | 逐项获取功能 ID，遇到 NULL 时结束。 |
| [`portable_dsp_c_pitch_render`](#portable_dsp_c_pitch_render) | 离线修正短单声部乐句的音高 | 按音高曲线输出相同帧数的单声道 PCM16。 |
| [`portable_dsp_c_reverb_inspect`](#portable_dsp_c_reverb_inspect) | 为混响分配输出空间 | 渲染前获取输出长度、尾音和延迟的帧数。 |
| [`portable_dsp_c_reverb_render`](#portable_dsp_c_reverb_render) | 为录音添加空间感 | 写入带所选混响的 48 kHz 交错立体声音频。 |

<a id="dsp-process_gain"></a>
### 增益与失真

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`portable_dsp_c_process_gain`](#portable_dsp_c_process_gain) | 按固定倍率调整整段音量 | 原地修改采样值，倍率 0.5 使振幅减半。 |
| [`portable_dsp_c_gain_smoother_create`](#portable_dsp_c_gain_smoother_create) | 制作淡入淡出（准备） | 创建可连续处理多个块的增益平滑器。 |
| [`portable_dsp_c_gain_smoother_process`](#portable_dsp_c_gain_smoother_process) | 制作淡入淡出（交错） | 按事件位置平滑调整增益。原地更新输入缓冲区。 |
| [`portable_dsp_c_gain_smoother_process_planar`](#portable_dsp_c_gain_smoother_process_planar) | 制作淡入淡出（分声道） | 按事件位置平滑调整增益。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_gain_smoother_reset`](#portable_dsp_c_gain_smoother_reset) | 中止淡变 | 从下一帧起使用指定增益。 |
| [`portable_dsp_c_gain_smoother_destroy`](#portable_dsp_c_gain_smoother_destroy) | 结束使用增益平滑器 | 释放资源，此句柄不再有效。 |
| [`portable_dsp_c_process_hard_clip`](#portable_dsp_c_process_hard_clip) | 为鼓声添加硬失真 | 将放大后的信号硬削波，再与原声混合。 |
| [`portable_dsp_c_process_tanh_saturation`](#portable_dsp_c_process_tanh_saturation) | 用饱和效果柔化峰值 | 用 tanh 曲线平滑峰值，再与原声混合。 |

<a id="dsp-delay_create"></a>
### 延迟

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`portable_dsp_c_delay_create`](#portable_dsp_c_delay_create) | 将音频延后固定时长（准备） | 创建可连续处理多个块的延迟器。 |
| [`portable_dsp_c_delay_process`](#portable_dsp_c_delay_process) | 将音频延后固定时长（交错） | 将每个声道延后指定帧数。原地更新输入缓冲区。 |
| [`portable_dsp_c_delay_process_planar`](#portable_dsp_c_delay_process_planar) | 将音频延后固定时长（分声道） | 将每个声道延后指定帧数。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_delay_reset`](#portable_dsp_c_delay_reset) | 跳转后重置延迟器 | 清除上一段的状态，复用同一句柄开始下一段。 |
| [`portable_dsp_c_delay_destroy`](#portable_dsp_c_delay_destroy) | 结束使用延迟器 | 释放资源，此句柄不再有效。 |

<a id="dsp-low_pass_create"></a>
### 滤波与均衡

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`portable_dsp_c_low_pass_create`](#portable_dsp_c_low_pass_create) | 减弱刺耳的高音（准备） | 创建可连续处理多个块的低通滤波器。 |
| [`portable_dsp_c_low_pass_process`](#portable_dsp_c_low_pass_process) | 减弱刺耳的高音（交错） | 衰减截止频率以上的成分。原地更新输入缓冲区。 |
| [`portable_dsp_c_low_pass_process_planar`](#portable_dsp_c_low_pass_process_planar) | 减弱刺耳的高音（分声道） | 衰减截止频率以上的成分。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_low_pass_set_cutoff`](#portable_dsp_c_low_pass_set_cutoff) | 播放时改变音色亮度 | 保留滤波历史，从下一帧起使用新的截止频率。 |
| [`portable_dsp_c_low_pass_reset`](#portable_dsp_c_low_pass_reset) | 跳转后重置低通滤波器 | 清除上一段的状态，复用同一句柄开始下一段。 |
| [`portable_dsp_c_low_pass_destroy`](#portable_dsp_c_low_pass_destroy) | 结束使用低通滤波器 | 释放资源，此句柄不再有效。 |
| [`portable_dsp_c_design_first_order_high_pass`](#portable_dsp_c_design_first_order_high_pass) | 减弱低频隆隆声 | 计算供 biquad_create 使用的系数，音频保持不变。 |
| [`portable_dsp_c_design_peaking_eq`](#portable_dsp_c_design_peaking_eq) | 增强或衰减指定频率附近的频段 | 计算供 biquad_create 使用的系数，音频保持不变。 |
| [`portable_dsp_c_design_notch`](#portable_dsp_c_design_notch) | 抑制窄带共振 | 计算供 biquad_create 使用的系数，音频保持不变。 |
| [`portable_dsp_c_design_band_pass`](#portable_dsp_c_design_band_pass) | 让指定频带通过 | 计算供 biquad_create 使用的系数，音频保持不变。 |
| [`portable_dsp_c_design_low_shelf`](#portable_dsp_c_design_low_shelf) | 整体调整低频 | 计算供 biquad_create 使用的系数，音频保持不变。 |
| [`portable_dsp_c_design_high_shelf`](#portable_dsp_c_design_high_shelf) | 整体调整高频 | 计算供 biquad_create 使用的系数，音频保持不变。 |
| [`portable_dsp_c_biquad_create`](#portable_dsp_c_biquad_create) | 应用设计好的均衡系数（准备） | 创建可连续处理多个块的双二阶滤波器。 |
| [`portable_dsp_c_biquad_process`](#portable_dsp_c_biquad_process) | 应用设计好的均衡系数（交错） | 用复制的系数处理各声道。原地更新输入缓冲区。 |
| [`portable_dsp_c_biquad_process_planar`](#portable_dsp_c_biquad_process_planar) | 应用设计好的均衡系数（分声道） | 用复制的系数处理各声道。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_biquad_reset`](#portable_dsp_c_biquad_reset) | 跳转后重置双二阶滤波器 | 清除上一段的状态，复用同一句柄开始下一段。 |
| [`portable_dsp_c_biquad_destroy`](#portable_dsp_c_biquad_destroy) | 结束使用双二阶滤波器 | 释放资源，此句柄不再有效。 |
| [`portable_dsp_c_fir_create`](#portable_dsp_c_fir_create) | 应用有限冲激响应（准备） | 创建可连续处理多个块的FIR 滤波器。 |
| [`portable_dsp_c_fir_process`](#portable_dsp_c_fir_process) | 应用有限冲激响应（交错） | 将各声道与指定系数序列进行卷积。原地更新输入缓冲区。 |
| [`portable_dsp_c_fir_process_planar`](#portable_dsp_c_fir_process_planar) | 应用有限冲激响应（分声道） | 将各声道与指定系数序列进行卷积。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_fir_reset`](#portable_dsp_c_fir_reset) | 跳转后重置FIR 滤波器 | 清除上一段的状态，复用同一句柄开始下一段。 |
| [`portable_dsp_c_fir_destroy`](#portable_dsp_c_fir_destroy) | 结束使用FIR 滤波器 | 释放资源，此句柄不再有效。 |

<a id="dsp-compressor_preflight"></a>
### 压缩

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`portable_dsp_c_compressor_preflight`](#portable_dsp_c_compressor_preflight) | 估算压缩器所需内存 | 无需创建压缩器即可查看工作区字节数或无效字段。 |
| [`portable_dsp_c_compressor_create`](#portable_dsp_c_compressor_create) | 缩小人声音量差异（准备） | 创建可连续处理多个块的压缩器。 |
| [`portable_dsp_c_compressor_create_with_curve`](#portable_dsp_c_compressor_create_with_curve) | 在块内自动调整压缩曲线 | 为每块最多 max_events 次曲线变化预留空间。 |
| [`portable_dsp_c_compressor_process`](#portable_dsp_c_compressor_process) | 缩小人声音量差异（交错） | 用共用增益包络衰减较响的段落。原地更新输入缓冲区。 |
| [`portable_dsp_c_compressor_process_planar`](#portable_dsp_c_compressor_process_planar) | 缩小人声音量差异（分声道） | 用共用增益包络衰减较响的段落。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_compressor_process_sidechain`](#portable_dsp_c_compressor_process_sidechain) | 底鼓响起时降低贝斯音量 | 外部检测信号控制交错主音频的增益。 |
| [`portable_dsp_c_compressor_process_sidechain_planar`](#portable_dsp_c_compressor_process_sidechain_planar) | 对分声道缓冲区进行侧链压缩 | 检测信号为各主声道提供共用的增益包络。 |
| [`portable_dsp_c_compressor_process_sidechain_curve_planar`](#portable_dsp_c_compressor_process_sidechain_curve_planar) | 按节拍改变侧链压缩曲线 | 处理各声道指定帧前应用相应曲线事件。 |
| [`portable_dsp_c_compressor_reset`](#portable_dsp_c_compressor_reset) | 开始新一遍录音 | 清除包络并保留压缩曲线。 |
| [`portable_dsp_c_compressor_destroy`](#portable_dsp_c_compressor_destroy) | 结束使用压缩器 | 释放资源，此句柄不再有效。 |

<a id="dsp-sample_peak_limiter_create"></a>
### 峰值限制

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`portable_dsp_c_sample_peak_limiter_create`](#portable_dsp_c_sample_peak_limiter_create) | 控制采样峰值（准备） | 创建可连续处理多个块的零前瞻采样峰值限制器。 |
| [`portable_dsp_c_sample_peak_limiter_process`](#portable_dsp_c_sample_peak_limiter_process) | 控制采样峰值（交错） | 联动各声道增益以抑制峰值。原地更新输入缓冲区。 |
| [`portable_dsp_c_sample_peak_limiter_process_planar`](#portable_dsp_c_sample_peak_limiter_process_planar) | 控制采样峰值（分声道） | 联动各声道增益以抑制峰值。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_sample_peak_limiter_reset`](#portable_dsp_c_sample_peak_limiter_reset) | 跳转后重置采样峰值限制器 | 清除上一段的状态，复用同一句柄开始下一段。 |
| [`portable_dsp_c_sample_peak_limiter_destroy`](#portable_dsp_c_sample_peak_limiter_destroy) | 结束使用采样峰值限制器 | 释放资源，此句柄不再有效。 |
| [`portable_dsp_c_sample_peak_limiter_max_lookahead_frames`](#portable_dsp_c_sample_peak_limiter_max_lookahead_frames) | 按内存预算选择前瞻长度 | 获取最大前瞻帧数，零表示无法前瞻。 |
| [`portable_dsp_c_sample_peak_limiter_create_lookahead`](#portable_dsp_c_sample_peak_limiter_create_lookahead) | 提前检测输出峰值 | 在历史缓冲预算内按指定前瞻长度创建限制器。 |
| [`portable_dsp_c_sample_peak_limiter_latency_frames`](#portable_dsp_c_sample_peak_limiter_latency_frames) | 让限幅后的轨道与其他轨道对齐 | 获取补偿所需的实际延迟帧数。 |
| [`portable_dsp_c_sample_peak_limiter_drain`](#portable_dsp_c_sample_peak_limiter_drain) | 完成前瞻限幅导出 | 取出剩余交错音频及实际写入帧数。 |
| [`portable_dsp_c_sample_peak_limiter_drain_planar`](#portable_dsp_c_sample_peak_limiter_drain_planar) | 分声道取出末尾音频 | 将剩余音频写入各声道缓冲区并报告帧数。 |

<a id="dsp-sine_voice_create"></a>
### 正弦波音源

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`portable_dsp_c_sine_voice_create`](#portable_dsp_c_sine_voice_create) | 播放单音旋律（准备） | 创建可连续处理多个块的单音正弦波音源。 |
| [`portable_dsp_c_sine_voice_render`](#portable_dsp_c_sine_voice_render) | 播放单音旋律（交错） | 根据音符事件写入正弦波。覆盖输出缓冲区。 |
| [`portable_dsp_c_sine_voice_render_planar`](#portable_dsp_c_sine_voice_render_planar) | 播放单音旋律（分声道） | 根据音符事件写入正弦波。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_sine_voice_reset`](#portable_dsp_c_sine_voice_reset) | 跳转后重置单音正弦波音源 | 清除上一段的状态，复用同一句柄开始下一段。 |
| [`portable_dsp_c_sine_voice_destroy`](#portable_dsp_c_sine_voice_destroy) | 结束使用单音正弦波音源 | 释放资源，此句柄不再有效。 |
| [`portable_dsp_c_sine_voice_pool_create`](#portable_dsp_c_sine_voice_pool_create) | 演奏和弦（准备） | 创建可连续处理多个块的多音正弦波音源。 |
| [`portable_dsp_c_sine_voice_pool_render`](#portable_dsp_c_sine_voice_pool_render) | 演奏和弦（交错） | 在预设复音数内混合多个正弦波声部。覆盖输出缓冲区。 |
| [`portable_dsp_c_sine_voice_pool_render_planar`](#portable_dsp_c_sine_voice_pool_render_planar) | 演奏和弦（分声道） | 在预设复音数内混合多个正弦波声部。每个声道使用独立输出缓冲区。 |
| [`portable_dsp_c_sine_voice_pool_reset`](#portable_dsp_c_sine_voice_pool_reset) | 跳转后重置多音正弦波音源 | 清除上一段的状态，复用同一句柄开始下一段。 |
| [`portable_dsp_c_sine_voice_pool_destroy`](#portable_dsp_c_sine_voice_pool_destroy) | 结束使用多音正弦波音源 | 释放资源，此句柄不再有效。 |

## HPSS

[`ostf_hpss.h`](../source-separation/include/ostf_hpss.h) · [C 示例](../source-separation/examples/installed-c/main.c)

仅供离线处理。准备三个互不重叠的交错缓冲区，每个包含帧数乘以声道数个 float。输入须为 [−1, 1] 内的有限值。分块处理失败时，即使 written_frames 为正，也要丢弃部分输出。

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`ostf_hpss_v1`](#ostf_hpss_v1) | 在内存中分离短录音 | 取得与输入等长的谐波与打击成分。 |
| [`ostf_separation_method_v1`](#ostf_separation_method_v1) | 列出分离方法 | 按索引获取方法名，直到返回 NULL。 |
| [`ostf_separation_role_v1`](#ostf_separation_role_v1) | 为输出轨道命名 | 按方法和输出序号获取角色名，无匹配时返回 NULL。 |
| [`ostf_hpss_blocks_v1`](#ostf_hpss_blocks_v1) | 分块处理长录音 | 回调同时接收两种成分，计数器记录已接受帧数。 |

## Separation

[`ostf_separation.h`](../source-separation/include/ostf_separation.h) · [C 示例](../source-separation/examples/installed-c/pitch.c)

按功能从索引 0 查询到 NULL。元数据归库所有。谐波与打击成分不能直接对应到单件乐器。调用期间保持音高引导数据不变。指定区间外，目标声部静音，残差信号保留原始输入。

| C 函数 | 使用场景 | 得到的结果 |
|---|---|---|
| [`ostf_separation_query_v1`](#ostf_separation_query_v1) | 按所需输出选择方法 | 按功能查看方法版本、模型信息和输出角色。 |
| [`ostf_separation_run_v1`](#ostf_separation_run_v1) | 离线分离选段 | 按角色接收时间对齐的输出，仅在状态码为零时保留。 |
| [`ostf_separation_run_pitch_v1`](#ostf_separation_run_pitch_v1) | 按已知音符频率跟踪旋律 | 取得与输入对齐的目标音高信号及残差。 |

<a id="c-abi"></a>
## C 函数声明

按任务查看 C 函数签名。点击函数名可查看声明。请在对应头文件中核对类型、调用约定和状态码。本页列出开发分支的函数，请确认已安装版本提供的符号。本文使用机器辅助编写。

### `ostf_package_c_abi_version`

加载工程读取库 — 取得 ABI 版本号，与头文件核对。

```c
OSTF_PACKAGE_C_API uint32_t OSTF_PACKAGE_C_CALL ostf_package_c_abi_version(void);
```

[`package_c.h L58`](../cpp/include/ostf/package_c.h#L58) · [↑ OSTFP](#ostfp)

### `ostf_package_status_code_v1`

记录状态码 — 取得对应的诊断名称。

```c
OSTF_PACKAGE_C_API const char* OSTF_PACKAGE_C_CALL ostf_package_status_code_v1(int32_t status);
```

[`package_c.h L61`](../cpp/include/ostf/package_c.h#L61) · [↑ OSTFP](#ostfp)

### `ostf_package_check_archive_sha256_v1`

读取素材前核对已审核的文件 — 无需打开 ZIP，内容不符时返回 OSTF_PACKAGE_C_STALE_ARTIFACT。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_check_archive_sha256_v1(
    const uint8_t* archive, uint64_t archive_size, uint64_t max_archive_bytes,
    const char* expected_sha256, uint64_t expected_size);
```

[`package_c.h L69`](../cpp/include/ostf/package_c.h#L69) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_external_assets_v1`

查找缺失的录音 — 不访问 URI，JSON 报告列出问题和未解析的可选素材 ID。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_external_assets_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L85`](../cpp/include/ostf/package_c.h#L85) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_opening_v1`

决定打开工程时启用哪些操作 — 查看各操作是否可用，若可读取还会提供乐曲摘要。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L104`](../cpp/include/ostf/package_c.h#L104) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_reviewed_opening_v1`

重新打开已审核的工程 — 摘要不符时阻止打开，并在 JSON 中记录 SDK.STALE_ARTIFACT。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_reviewed_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, const char* expected_sha256, uint64_t expected_size,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size);
```

[`package_c.h L115`](../cpp/include/ostf/package_c.h#L115) · [↑ OSTFP](#ostfp)

### `portable_dsp_c_abi_version`

加载 DSP 库 — 处理音频前取得 DSP 的 ABI 版本号。

```c
PORTABLE_DSP_C_API uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void);
```

[`c_api.h L41`](../portable-dsp/include/portable_dsp/c_api.h#L41) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_capability_id`

只显示支持的效果 — 逐项获取功能 ID，遇到 NULL 时结束。

```c
PORTABLE_DSP_C_API const char* PORTABLE_DSP_C_CALL portable_dsp_c_capability_id(size_t index);
```

[`c_api.h L64`](../portable-dsp/include/portable_dsp/c_api.h#L64) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_pitch_render`

离线修正短单声部乐句的音高 — 按音高曲线输出相同帧数的单声道 PCM16。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_pitch_render(
    const portable_dsp_c_pitch_plan* plan, const int16_t* source, size_t frames,
    int16_t* destination, size_t capacity);
```

[`c_api.h L100`](../portable-dsp/include/portable_dsp/c_api.h#L100) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_inspect`

为混响分配输出空间 — 渲染前获取输出长度、尾音和延迟的帧数。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_inspect(
    const char* text, size_t bytes, portable_dsp_c_reverb_info* result);
```

[`c_api.h L122`](../portable-dsp/include/portable_dsp/c_api.h#L122) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_render`

为录音添加空间感 — 写入带所选混响的 48 kHz 交错立体声音频。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_render(
    const char* text, size_t bytes, const portable_dsp_c_reverb_input* source,
    const portable_dsp_c_reverb_input* key, float* stereo, size_t capacity);
```

[`c_api.h L128`](../portable-dsp/include/portable_dsp/c_api.h#L128) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_process_gain`

按固定倍率调整整段音量 — 原地修改采样值，倍率 0.5 使振幅减半。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(
    float* samples, size_t sample_count, float linear_gain);
```

[`c_api.h L136`](../portable-dsp/include/portable_dsp/c_api.h#L136) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_create`

制作淡入淡出（准备） — 创建可连续处理多个块的增益平滑器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_create(
    size_t max_block_frames, size_t channels, size_t max_events, float initial_gain,
    portable_dsp_c_gain_smoother** result);
```

[`c_api.h L154`](../portable-dsp/include/portable_dsp/c_api.h#L154) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process`

制作淡入淡出（交错） — 按事件位置平滑调整增益。原地更新输入缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process(
    portable_dsp_c_gain_smoother* smoother, float* interleaved, size_t frames, size_t sample_count,
    const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L166`](../portable-dsp/include/portable_dsp/c_api.h#L166) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process_planar`

制作淡入淡出（分声道） — 按事件位置平滑调整增益。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process_planar(
    portable_dsp_c_gain_smoother* smoother, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L176`](../portable-dsp/include/portable_dsp/c_api.h#L176) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_reset`

中止淡变 — 从下一帧起使用指定增益。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_reset(
    portable_dsp_c_gain_smoother* smoother, float linear_gain);
```

[`c_api.h L182`](../portable-dsp/include/portable_dsp/c_api.h#L182) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_destroy`

结束使用增益平滑器 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_destroy(
    portable_dsp_c_gain_smoother* smoother);
```

[`c_api.h L184`](../portable-dsp/include/portable_dsp/c_api.h#L184) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_hard_clip`

为鼓声添加硬失真 — 将放大后的信号硬削波，再与原声混合。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_hard_clip(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L191`](../portable-dsp/include/portable_dsp/c_api.h#L191) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_tanh_saturation`

用饱和效果柔化峰值 — 用 tanh 曲线平滑峰值，再与原声混合。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_tanh_saturation(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L197`](../portable-dsp/include/portable_dsp/c_api.h#L197) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_delay_create`

将音频延后固定时长（准备） — 创建可连续处理多个块的延迟器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t delay_frames, portable_dsp_c_delay** result);
```

[`c_api.h L207`](../portable-dsp/include/portable_dsp/c_api.h#L207) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process`

将音频延后固定时长（交错） — 将每个声道延后指定帧数。原地更新输入缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(
    portable_dsp_c_delay* delay, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L214`](../portable-dsp/include/portable_dsp/c_api.h#L214) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process_planar`

将音频延后固定时长（分声道） — 将每个声道延后指定帧数。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process_planar(
    portable_dsp_c_delay* delay, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L224`](../portable-dsp/include/portable_dsp/c_api.h#L224) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_reset`

跳转后重置延迟器 — 清除上一段的状态，复用同一句柄开始下一段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay);
```

[`c_api.h L229`](../portable-dsp/include/portable_dsp/c_api.h#L229) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_destroy`

结束使用延迟器 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay);
```

[`c_api.h L232`](../portable-dsp/include/portable_dsp/c_api.h#L232) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_low_pass_create`

减弱刺耳的高音（准备） — 创建可连续处理多个块的低通滤波器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    double cutoff_hz, portable_dsp_c_low_pass** result);
```

[`c_api.h L240`](../portable-dsp/include/portable_dsp/c_api.h#L240) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process`

减弱刺耳的高音（交错） — 衰减截止频率以上的成分。原地更新输入缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process(
    portable_dsp_c_low_pass* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L246`](../portable-dsp/include/portable_dsp/c_api.h#L246) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process_planar`

减弱刺耳的高音（分声道） — 衰减截止频率以上的成分。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process_planar(
    portable_dsp_c_low_pass* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L251`](../portable-dsp/include/portable_dsp/c_api.h#L251) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_set_cutoff`

播放时改变音色亮度 — 保留滤波历史，从下一帧起使用新的截止频率。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_set_cutoff(
    portable_dsp_c_low_pass* filter, double cutoff_hz);
```

[`c_api.h L258`](../portable-dsp/include/portable_dsp/c_api.h#L258) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_reset`

跳转后重置低通滤波器 — 清除上一段的状态，复用同一句柄开始下一段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter);
```

[`c_api.h L262`](../portable-dsp/include/portable_dsp/c_api.h#L262) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_destroy`

结束使用低通滤波器 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter);
```

[`c_api.h L263`](../portable-dsp/include/portable_dsp/c_api.h#L263) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_first_order_high_pass`

减弱低频隆隆声 — 计算供 biquad_create 使用的系数，音频保持不变。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L278`](../portable-dsp/include/portable_dsp/c_api.h#L278) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_peaking_eq`

增强或衰减指定频率附近的频段 — 计算供 biquad_create 使用的系数，音频保持不变。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db,
    portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L283`](../portable-dsp/include/portable_dsp/c_api.h#L283) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_notch`

抑制窄带共振 — 计算供 biquad_create 使用的系数，音频保持不变。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_notch(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L289`](../portable-dsp/include/portable_dsp/c_api.h#L289) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_band_pass`

让指定频带通过 — 计算供 biquad_create 使用的系数，音频保持不变。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L294`](../portable-dsp/include/portable_dsp/c_api.h#L294) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_low_shelf`

整体调整低频 — 计算供 biquad_create 使用的系数，音频保持不变。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L300`](../portable-dsp/include/portable_dsp/c_api.h#L300) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_high_shelf`

整体调整高频 — 计算供 biquad_create 使用的系数，音频保持不变。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L305`](../portable-dsp/include/portable_dsp/c_api.h#L305) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_create`

应用设计好的均衡系数（准备） — 创建可连续处理多个块的双二阶滤波器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_biquad_coefficients* coefficients, portable_dsp_c_biquad** result);
```

[`c_api.h L312`](../portable-dsp/include/portable_dsp/c_api.h#L312) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process`

应用设计好的均衡系数（交错） — 用复制的系数处理各声道。原地更新输入缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process(
    portable_dsp_c_biquad* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L319`](../portable-dsp/include/portable_dsp/c_api.h#L319) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process_planar`

应用设计好的均衡系数（分声道） — 用复制的系数处理各声道。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process_planar(
    portable_dsp_c_biquad* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L323`](../portable-dsp/include/portable_dsp/c_api.h#L323) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_reset`

跳转后重置双二阶滤波器 — 清除上一段的状态，复用同一句柄开始下一段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_reset(portable_dsp_c_biquad* filter);
```

[`c_api.h L326`](../portable-dsp/include/portable_dsp/c_api.h#L326) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_destroy`

结束使用双二阶滤波器 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_biquad_destroy(portable_dsp_c_biquad* filter);
```

[`c_api.h L327`](../portable-dsp/include/portable_dsp/c_api.h#L327) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_create`

应用有限冲激响应（准备） — 创建可连续处理多个块的FIR 滤波器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const double* coefficients, size_t tap_count, portable_dsp_c_fir** result);
```

[`c_api.h L335`](../portable-dsp/include/portable_dsp/c_api.h#L335) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process`

应用有限冲激响应（交错） — 将各声道与指定系数序列进行卷积。原地更新输入缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process(
    portable_dsp_c_fir* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L342`](../portable-dsp/include/portable_dsp/c_api.h#L342) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process_planar`

应用有限冲激响应（分声道） — 将各声道与指定系数序列进行卷积。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process_planar(
    portable_dsp_c_fir* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L346`](../portable-dsp/include/portable_dsp/c_api.h#L346) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_reset`

跳转后重置FIR 滤波器 — 清除上一段的状态，复用同一句柄开始下一段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter);
```

[`c_api.h L349`](../portable-dsp/include/portable_dsp/c_api.h#L349) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_destroy`

结束使用FIR 滤波器 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter);
```

[`c_api.h L350`](../portable-dsp/include/portable_dsp/c_api.h#L350) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_compressor_preflight`

估算压缩器所需内存 — 无需创建压缩器即可查看工作区字节数或无效字段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_preflight(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t detector_channels,
    size_t max_events, size_t max_scratch_bytes, const portable_dsp_c_compressor_settings* settings,
    portable_dsp_c_compressor_preflight_result* result);
```

[`c_api.h L398`](../portable-dsp/include/portable_dsp/c_api.h#L398) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create`

缩小人声音量差异（准备） — 创建可连续处理多个块的压缩器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L405`](../portable-dsp/include/portable_dsp/c_api.h#L405) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create_with_curve`

在块内自动调整压缩曲线 — 为每块最多 max_events 次曲线变化预留空间。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create_with_curve(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_events,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L412`](../portable-dsp/include/portable_dsp/c_api.h#L412) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process`

缩小人声音量差异（交错） — 用共用增益包络衰减较响的段落。原地更新输入缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L419`](../portable-dsp/include/portable_dsp/c_api.h#L419) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_planar`

缩小人声音量差异（分声道） — 用共用增益包络衰减较响的段落。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L429`](../portable-dsp/include/portable_dsp/c_api.h#L429) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain`

底鼓响起时降低贝斯音量 — 外部检测信号控制交错主音频的增益。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
```

[`c_api.h L440`](../portable-dsp/include/portable_dsp/c_api.h#L440) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_planar`

对分声道缓冲区进行侧链压缩 — 检测信号为各主声道提供共用的增益包络。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

[`c_api.h L449`](../portable-dsp/include/portable_dsp/c_api.h#L449) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_curve_planar`

按节拍改变侧链压缩曲线 — 处理各声道指定帧前应用相应曲线事件。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_curve_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels,
    const portable_dsp_c_compressor_curve_event* events, size_t event_count);
```

[`c_api.h L461`](../portable-dsp/include/portable_dsp/c_api.h#L461) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_reset`

开始新一遍录音 — 清除包络并保留压缩曲线。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_reset(portable_dsp_c_compressor* compressor);
```

[`c_api.h L466`](../portable-dsp/include/portable_dsp/c_api.h#L466) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_destroy`

结束使用压缩器 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_compressor_destroy(portable_dsp_c_compressor* compressor);
```

[`c_api.h L467`](../portable-dsp/include/portable_dsp/c_api.h#L467) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_sample_peak_limiter_create`

控制采样峰值（准备） — 创建可连续处理多个块的零前瞻采样峰值限制器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L474`](../portable-dsp/include/portable_dsp/c_api.h#L474) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process`

控制采样峰值（交错） — 联动各声道增益以抑制峰值。原地更新输入缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L481`](../portable-dsp/include/portable_dsp/c_api.h#L481) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process_planar`

控制采样峰值（分声道） — 联动各声道增益以抑制峰值。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process_planar(
    portable_dsp_c_sample_peak_limiter* limiter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L488`](../portable-dsp/include/portable_dsp/c_api.h#L488) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_reset`

跳转后重置采样峰值限制器 — 清除上一段的状态，复用同一句柄开始下一段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L491`](../portable-dsp/include/portable_dsp/c_api.h#L491) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_destroy`

结束使用采样峰值限制器 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L493`](../portable-dsp/include/portable_dsp/c_api.h#L493) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_max_lookahead_frames`

按内存预算选择前瞻长度 — 获取最大前瞻帧数，零表示无法前瞻。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_history_bytes, size_t* result);
```

[`c_api.h L500`](../portable-dsp/include/portable_dsp/c_api.h#L500) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_create_lookahead`

提前检测输出峰值 — 在历史缓冲预算内按指定前瞻长度创建限制器。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create_lookahead(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, size_t lookahead_frames, size_t max_history_bytes,
    portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L507`](../portable-dsp/include/portable_dsp/c_api.h#L507) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_latency_frames`

让限幅后的轨道与其他轨道对齐 — 获取补偿所需的实际延迟帧数。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_latency_frames(
    const portable_dsp_c_sample_peak_limiter* limiter, size_t* result);
```

[`c_api.h L511`](../portable-dsp/include/portable_dsp/c_api.h#L511) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain`

完成前瞻限幅导出 — 取出剩余交错音频及实际写入帧数。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t capacity_frames,
    size_t sample_count, size_t* written);
```

[`c_api.h L519`](../portable-dsp/include/portable_dsp/c_api.h#L519) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain_planar`

分声道取出末尾音频 — 将剩余音频写入各声道缓冲区并报告帧数。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain_planar(
    portable_dsp_c_sample_peak_limiter* limiter, float* const* outputs, size_t capacity_frames,
    size_t channel_count, size_t* written);
```

[`c_api.h L528`](../portable-dsp/include/portable_dsp/c_api.h#L528) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sine_voice_create`

播放单音旋律（准备） — 创建可连续处理多个块的单音正弦波音源。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t attack_frames, size_t release_frames, size_t max_events, portable_dsp_c_sine_voice** result);
```

[`c_api.h L550`](../portable-dsp/include/portable_dsp/c_api.h#L550) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render`

播放单音旋律（交错） — 根据音符事件写入正弦波。覆盖输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render(
    portable_dsp_c_sine_voice* voice, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L565`](../portable-dsp/include/portable_dsp/c_api.h#L565) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render_planar`

播放单音旋律（分声道） — 根据音符事件写入正弦波。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render_planar(
    portable_dsp_c_sine_voice* voice, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L574`](../portable-dsp/include/portable_dsp/c_api.h#L574) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_reset`

跳转后重置单音正弦波音源 — 清除上一段的状态，复用同一句柄开始下一段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_reset(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L577`](../portable-dsp/include/portable_dsp/c_api.h#L577) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_destroy`

结束使用单音正弦波音源 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_destroy(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L578`](../portable-dsp/include/portable_dsp/c_api.h#L578) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_create`

演奏和弦（准备） — 创建可连续处理多个块的多音正弦波音源。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_sine_voice_pool_settings* settings, portable_dsp_c_sine_voice_pool** result);
```

[`c_api.h L593`](../portable-dsp/include/portable_dsp/c_api.h#L593) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render`

演奏和弦（交错） — 在预设复音数内混合多个正弦波声部。覆盖输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render(
    portable_dsp_c_sine_voice_pool* pool, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L601`](../portable-dsp/include/portable_dsp/c_api.h#L601) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render_planar`

演奏和弦（分声道） — 在预设复音数内混合多个正弦波声部。每个声道使用独立输出缓冲区。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render_planar(
    portable_dsp_c_sine_voice_pool* pool, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L606`](../portable-dsp/include/portable_dsp/c_api.h#L606) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_reset`

跳转后重置多音正弦波音源 — 清除上一段的状态，复用同一句柄开始下一段。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_reset(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L609`](../portable-dsp/include/portable_dsp/c_api.h#L609) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_destroy`

结束使用多音正弦波音源 — 释放资源，此句柄不再有效。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_destroy(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L610`](../portable-dsp/include/portable_dsp/c_api.h#L610) · [↑ Portable DSP](#dsp-sine_voice_create)

### `ostf_hpss_v1`

在内存中分离短录音 — 取得与输入等长的谐波与打击成分。

```c
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

[`ostf_hpss.h L13`](../source-separation/include/ostf_hpss.h#L13) · [↑ HPSS](#hpss)

### `ostf_separation_method_v1`

列出分离方法 — 按索引获取方法名，直到返回 NULL。

```c
const char *ostf_separation_method_v1(size_t index);
```

[`ostf_hpss.h L18`](../source-separation/include/ostf_hpss.h#L18) · [↑ HPSS](#hpss)

### `ostf_separation_role_v1`

为输出轨道命名 — 按方法和输出序号获取角色名，无匹配时返回 NULL。

```c
const char *ostf_separation_role_v1(const char *method, size_t output);
```

[`ostf_hpss.h L19`](../source-separation/include/ostf_hpss.h#L19) · [↑ HPSS](#hpss)

### `ostf_hpss_blocks_v1`

分块处理长录音 — 回调同时接收两种成分，计数器记录已接受帧数。

```c
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
                        size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
                        ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
                        uint64_t *written_frames);
```

[`ostf_hpss.h L31`](../source-separation/include/ostf_hpss.h#L31) · [↑ HPSS](#hpss)

### `ostf_separation_query_v1`

按所需输出选择方法 — 按功能查看方法版本、模型信息和输出角色。

```c
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
```

[`ostf_separation.h L36`](../source-separation/include/ostf_separation.h#L36) · [↑ Separation](#separation)

### `ostf_separation_run_v1`

离线分离选段 — 按角色接收时间对齐的输出，仅在状态码为零时保留。

```c
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L57`](../source-separation/include/ostf_separation.h#L57) · [↑ Separation](#separation)

### `ostf_separation_run_pitch_v1`

按已知音符频率跟踪旋律 — 取得与输入对齐的目标音高信号及残差。

```c
int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L76`](../source-separation/include/ostf_separation.h#L76) · [↑ Separation](#separation)
