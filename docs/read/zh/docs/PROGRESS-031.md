<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-031.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 3001–3100

<a id="clapサイドチェインのコールバックを3つのレートで計測"></a>
## 在三种采样率下测量 CLAP 侧链回调

WASAPI 参考宿主分别连接立体声主输入和单声道检测输入。44.1、48、96 kHz 的 Release 构建和 48 kHz 的 Debug 构建共处理 3,900 个音频块，全部与 C ABI 参考 PCM 一致，检测输入保持原样。在 48 kHz 连续 3,000 块的测试中，最大处理时间为 2.389 ms。未测到回调超过块时长或进程 I/O。Debug CRT 在处理时未观察到分配或释放，并在对照中分别检测到六次。Windows 分发流程加入了无需音频设备的检查。

<a id="独立dawでサイドチェインの保存再生undoを検証"></a>
## 在独立 DAW 中验证侧链保存、播放与撤销

独立的 Windows x64 DAW 加载了现有立体声主信号与单声道检测信号。检测信号送入 CLAP 压缩器，并断开主输出。48 kHz 的全部 3,000 帧在保存前、重新打开后和撤销断开路由后均与参考波形完全一致。断开路由时，导出与干声一致。保存的插件状态哈希也与参考一致。新增的 WASAPI 进程播放检查在两个声道上同样完全一致。Windows Performance Recorder 拒绝启动系统跟踪，因此尚未测量线程等待。

<a id="clapコールバックの時間メモリー確保ioを実測"></a>
## 测量 CLAP 回调耗时、内存分配与 I/O

Windows 48 kHz 输出端点运行了固定 CLAP 图。44.1、48 与 96 kHz 三次各 300 个块的测试，以及 48 kHz 连续 3,000 个块的测试，均匹配参考 PCM。回调耗时没有超过对应块的时长。3,000 块试验中最长回调为 3.7654 ms，宿主输出队列另有一次超出估算预算。共享 Debug CRT 在 48 kHz 的 300 次回调内未观察到分配或释放，并在激活与停用对照中分别观察到 15 次。Windows 进程 I/O 计数器未观察到回调区间内的活动。尚未测量单独的线程等待和其他分配器。

<a id="独立dawでゲイン平均化フィルターディレイを照合"></a>
## 在独立 DAW 中验证增益、平均滤波器与延迟

固定 Portable DSP 图已加入 CLAP 参考示例。44.1 和 48 kHz 下的分块处理与重置均通过。独立 CLAP 验证器通过 18 项并跳过 26 项。在独立 Windows x64 DAW 中，48 kHz 立体声脉冲导出的全部 96,000 帧与预期波形一致。保存为原生工程并重新打开后，输出完全一致。将 WASAPI 进程捕获的起点对齐后，波形也一致。尚未测量回调耗时、内存分配和阻塞 I/O。

<a id="独立dawでportable-dspのclapゲインを保存再読込"></a>
## 在独立 DAW 中保存并重开 Portable DSP CLAP 增益

Transit 在隔离配置中发现 CLAP 增益并保存了 0.5 的设置。播放位置在静音后端持续前进。保存前和重新打开后的 48 kHz 双声道 Float32 导出在全部 96,000 帧中均等于对照振幅的一半。通过 WASAPI 打开实体设备后，进程录音对齐的 96,000 帧也在两个声道上完全一致。尚未测量模拟输出以及音频回调的耗时、内存和 I/O。

<a id="同一のdawprojectを2つの独立dawで保存再読込書き出し"></a>
## 在两个独立 DAW 中保存、重新打开并导出同一个 DAWproject

两个独立的 Windows x64 DAW 将同一 DAWproject 片段放在第 12,000 至 42,000 帧，并验证移动、撤销、原生保存和重新打开。会话和导出均采用 48 kHz 时，Float32 输出匹配 −3 dB 的预期波形，最大绝对误差为 1.12×10⁻⁸，片段外静音。从 44.1 kHz 导出至 48 kHz 超出容差。分发流程现在验证音轨引用与 WAV 保留。本地 15 项测试全部通过。

<a id="同じdawprojectを別のdawで取り込めるトラック構造に変更"></a>
## 导出其他 DAW 可读取的音轨布局

Transit v0.7.6 打开旧布局时报告省略了一个音频片段。将音轨引用移到父 Lanes 节点后，同一 WAV 被导入到第 12,000 至 42,000 帧。验证了保存、移到起点、撤销和重新打开原生工程。原生保存的 Float32 素材与原始 PCM 转换后的值完全一致。立体声左右声道均与 −3 dB 的参考波形一致，最大绝对误差 1.12×10⁻⁸，片段外为零。新旧两种布局都通过了上游架构和浏览器检查。

<a id="独立dawのfloat32書き出しを配線ゲイン込みで照合"></a>
## 按路由增益检查独立 DAW 的 Float32 导出

工程和导出均为 48 kHz 时，主输出和单轨的 PCM16 导出与源 WAV 仍有差异。Float32 主输出在预先指定的 −3 dB 下与参考波形对齐，最大绝对误差为 1.12×10⁻⁸，片段前后完全静音。检查器接受 −3 dB，使用 0 dB 时在第 12,005 帧报告不匹配。原有 PCM16 精确比较和八项单元测试均通过。

<a id="dawprojectの直接取込で配置とundoを照合する試験を追加"></a>
## 增加直接导入 DAWproject 后的位置和撤销检查

在 Windows x64 上，Fender Studio Pro 8.0.0.110141 直接打开 DAWproject，提取的 WAV 与源素材哈希一致。已保存的事件确认了初始位置、移到起点和撤销后的恢复，并重新打开了已保存的会话。48 kHz 单声道 PCM16 混音导出与源波形不同，从开头静音区的第 1 帧就出现差异。检查器接受了位置记录并报告 PCM 不一致。六项单元测试及现有的单独 WAV 导入测试通过。

<a id="保持済みwavを独立dawのネイティブバンドルに保存"></a>
## 将保留的 WAV 保存到独立 DAW 的原生工程包

将经过校验的保留 WAV 放入 LMMS 的采样轨道。宿主生成的工程包包含该 WAV，并通过相对路径引用它。在新进程中打开或移动工程包文件夹后，导出的 48 kHz 双声道 PCM 完全一致。目标帧 12,000 至 42,000 之外为静音。在目标位置与原始 WAV 比较时，最大差值为 355 个 PCM16 单位。将内部比较区间平移一帧后，最大差值降至一个单位。采样级精确定位、直接导入 DAWproject 和宿主撤销仍待验证。

<a id="独立dawのプロジェクトで保存した音色を再現"></a>
## 在独立 DAW 工程中恢复已保存的预设

在 Windows x64 上，LMMS 1.3.0-alpha.2 使用从 Visit 解析得到的 Bank 3、预设 42 和一条手动添加的 A4 测试音符保存了原生工程。在新进程中重新打开后，48 kHz 双声道 PCM16 的全部 192,000 帧完全一致。使用原始 Bank 5、Program 17 的对照为静音。显式链接到复制后的素材可重现相同的 PCM。原生保存保留了绝对路径，宿主拒绝了相对引用测试。直接导入 OSTFP、宿主撤销及实时处理仍待验证。 [验收步骤](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存した音色の対応表を別プロセスで再読込"></a>
## 在独立进程中重开已保存的音色映射

独立参考进程重开映射、OSTFP 和外部 SoundFont，从 Visit 选中同一预设并精确复现 Float32 PCM。试验拒绝了映射、素材及归档被替换、素材缺失和 Bank 编号无效的情形。拒绝时未创建指定输出目录。 [复现步骤](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存されたbankprogramを外部音源の別の音色に対応付ける"></a>
## 将已保存的 Bank 和 Program 映射到接收乐器的其他预设

两种接收端使用同一 Visit 的 Bank 0:5 和 Program 17。一个恢复 CLAP 状态，另一个选择已授权外部 SoundFont 的 Bank 3 和预设 42。校验素材标识和哈希后，FluidSynth 播放并释放音符，并拒绝直接传入的源编号。保存映射、素材、乐曲和 PCM 标识后，由 JavaScript 再次核对。 [试验步骤](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="project-syncの読み直し中に不正な応答を診断"></a>
## 诊断 Project Sync 刷新期间的错误响应

JavaScript 和 Python 的 Project Sync 客户端现在可在读取期间诊断格式错误的响应并保留待处理请求。其他订阅、旧修订、读取完成后或断开后的响应仍会被忽略。旧 npm 包和 wheel 复现了运行时异常。修复后的同一参考示例验证了修订 2 的刷新和修订 3 的撤销。 [火焰参考](../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

<a id="受け側のプロジェクト試験用に照合済みのwavと配置を用意"></a>
## 为接收端工程测试准备已校验的 WAV 和位置

核对 DAWproject 的内嵌 WAV 后，准备命令输出原始 48 kHz WAV、用于确定导出范围的独立静音 WAV 和位置信息。现有试验素材复现了 30,000 帧片段及目标区间，浏览器对照也通过。便携版 Audacity 显示文件关联和插件扫描提示。重启后，命令管道未在时限内可用。尚未观察到 Audacity 保存或重开。 [复现步骤](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="独立プレーヤーのwasapi出力を別プロセスで照合"></a>
## 从独立进程核对播放器的 WASAPI 输出

在 Windows 上按进程采集了 FluidSynth 2.6.3 的 48 kHz Float32 PCM WASAPI 输出。核对外部 SoundFont 哈希和演奏数据，并验证起音间隔和释放。加入压力后，左峰值约为对照的 50.4%，右峰值一致。两次采集均无数据包中断和时间戳错误。 [复现步骤](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="独立プレーヤーで外部soundfontとmpeを再生"></a>
## 在独立播放器中播放外部 SoundFont 和 MPE

OSTFP 演奏以标准 MIDI 文件交给独立的 FluidSynth 进程。首先校验必需的外部 SoundFont，并通过 PCM 确认发音、释放和单通道压力。试验覆盖快速渲染以及 128、512 帧周期的文件驱动。设备输出和 DAW 回调仍未验证。 [复现步骤](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="配布sdkから外部プリセットの引き継ぎを確認"></a>
## 使用已安装的 SDK 验证外部预设交接

参考宿主在读取已授权预设前重新核对所选 OSTFP 的标识。通过独立进程测试选择匹配和归档被替换的情况。跨系统比较纳入必需预设缺失、校验不符和校验通过的报告。 [操作步骤与验收条件](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

在 Windows 上，FluidSynth 2.6.3 渲染了校验后的外部 SoundFont。48 kHz 的 10,240 帧与直接加载对照的 Float32 PCM 哈希一致。缺失及不匹配的素材被拒绝，乐曲和归档字节均保持不变。

<a id="必須外部素材をホストから渡してostfpを開く"></a>
## 由宿主传入必需的外部素材以打开 OSTFP

开发版 TypeScript 和 Python SDK 校验清单 SHA-256 后，可使用宿主提供的必需素材打开 OSTFP。两套试验覆盖缺失、匹配、哈希不符、未提供哈希、未声明 ID 与超限，并确认归档标识和原始条目保持不变。实际产品的素材访问和音频处理尚未验证。下一步记录第三方应用导入 OSTFP 的核验结果。 [API 和使用例子](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="受け側の配置undo再読込をwav照合に追加"></a>
## 在 WAV 比较中添加接收端放置、撤销与重开检查

接收记录将放置、撤销、重做及重开的范围与原始 DAWproject、保存项目及导出 WAV 的哈希关联。浏览器对照与编写的宿主记录通过检查，未复原放置位置的撤销记录被拒绝。独立应用的保存和导出尚未验证。 [复现步骤](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="wasapiの遅延対照で波形と音声イベントを同時確認"></a>
## 同时核对 WASAPI 延迟对照的波形与音频事件

人为延迟第 80 块提交后队列变空，标记相对第 33,123 帧的两个通道均为静音。同一次 ETW 跟踪将两个对象关联到测试进程，没有所选故障或丢弃事件。更早出现波形差异的运行被拒绝作为对照。 [复现步骤](SDK_ADOPTION.md#compare-an-intentional-buffer-stall-with-captured-samples)

<a id="wasapiのプロセスループバックで波形を照合"></a>
## 核对 WASAPI 进程回环波形

Windows x64 的专用进程回环验证了经增益、滤波与延迟处理的 96,000 帧 48 kHz 立体声音频，以及前后各 64 帧静音。对照试验拒绝了一帧缺失、通道变更与静音不足。物理输出尚未验证。 [复现步骤](SDK_ADOPTION.md#compare-the-process-loopback-waveform)

<a id="wasapiのキュー警告を音声エンジンのイベントと照合"></a>
## 将 WASAPI 队列警告与音频引擎事件关联

Windows 实际输出处理了 1,800 个静音块，并核对了同一客户端的 1,805 条通知。第 851 块的队列警告期间有一条通知，没有记录所选故障或丢弃事件。可听连续性尚未验证。 [复现步骤](SDK_ADOPTION.md#match-render-warnings-to-windows-audio-engine-events)

<a id="wasapiのdsp処理時間とバッファー提出時間を分けて確認"></a>
## 分别验证 WASAPI 的 DSP 和缓冲区提交耗时

在 Windows x64 实际输出上，以 48 kHz 处理了 6,000 个增益、滤波与延迟块，并以 44.1 kHz 处理了 3,000 个侧链块。提交前的 PCM 全部一致。首次运行出现一次超过非空队列预计时长和三次空队列读数，第二次均未观察到。该测量无法判定设备欠载。 [复现步骤](SDK_ADOPTION.md#measure-render-submission-separately-from-dsp)

<a id="winmmのmpe送受信時刻を照合する試験を追加"></a>
## 新增 WinMM MPE 收发时间检查

在 Windows x64 上构建探测器，确认了端口枚举、拒绝无效端口和不完整音符序列，以及八项接收记录判定。本机无法使用 MIDI Services，也没有专用回环，因此没有实际发送消息。 [复现步骤](SDK_ADOPTION.md#capture-mpe-timing-on-a-dedicated-winmm-loopback)

<a id="独立音源でmpeのプレッシャーとチャンネル再利用を検証"></a>
## 在独立合成器上验证 MPE 压力和成员通道复用

在 Windows x64 上，FluidSynth 2.6.3 接收核验过的 OSTFP MIDI 字节。添加压力后，另一通道保持逐样本一致。初始化后复用的通道与新发声音符一致；省略初始化则产生残留衰减。All Sound Off 使两个正在发声的声部自第 5,120 帧起静音。MIDI-CI 和实时设备传输尚未验证。 [复现步骤](SDK_ADOPTION.md#compare-mpe-playback-in-an-independent-synthesizer)

<a id="mpeのメンバーチャンネルを参照音源で検証"></a>
## 使用参考乐器验证 MPE 成员通道

Windows x64 上的 C++ 参考乐器接收帧位置与 MIDI 字节。48 kHz PCM 验证了重叠 A4 音符的独立压力与消音、通道复用及重置后静音。缺少初始化、错误的键号和多余字节均被拒绝。MIDI-CI 协商和实时设备传输尚未验证。 [复现步骤](SDK_ADOPTION.md#render-mpe-member-messages-with-a-standalone-receiver)

<a id="受け側dawのwav書き出しを絶対フレームで照合"></a>
## 按时间线绝对帧核对 DAW 导出的 WAV

检查器按申报的起点对齐导出，并核对保留的 PCM 及其前后静音。Chrome 离线对照在导出起点为 0 和 250 帧时均通过。延后一帧和缺少尾部静音均遭拒绝。REAPER 使用独立设置和已有插件索引时仍停在 VST 扫描，保存和重新打开尚未验证。

<a id="dawprojectの保存位置でweb-audioの出力を照合"></a>
## 在 DAWproject 保存的位置核对 Web Audio 输出

离线 Chromium 放置了保存的 DAWproject 保留片段，确认两侧静音，量化为 PCM16 后 30,000 帧全部一致。报告记录最大的 Float32 差异，片段移位后由于边界不同而遭到拒绝。

<a id="代替音声をdawprojectに配置して再読込を検証"></a>
## 将保留音频放入 DAWproject 并验证重新打开

ZIP 嵌入 30,000 帧的保留 WAV，并按乐谱定位在第 12,000 到 42,000 帧。使用官方 Project 与 MetaData 模式重新打开并验证了秒级位置、主总线路由和嵌入 WAV。位置、路由目标及比对 WAV 被替换时均遭拒绝。

<a id="曲の途中に置いた代替音声をwavの部分範囲から書き出す"></a>
## 导出放在乐谱中段的保留 WAV 区间

对于 Source Tick 240 的备选音频，分别核对乐谱帧 12,000 到 42,000、原始输入帧 11 到 30,011、保留素材帧 19 到 30,019，以及补偿后的 DSP 帧 3 到 30,003。Python、JavaScript 和 Windows 媒体读取器得到一致的 30,000 帧结果，区间外的标记样本未被包含。

<a id="windowsのメディア読み取り結果をostfpの代替音声と照合"></a>
## 核对 Windows 媒体读取结果与 OSTFP 备选音频

Media Foundation 读取导出的 WAV。变速用例的 36,000 帧和固定速度用例的 48,000 帧均与绑定的备选音频逐字节一致。报告记录乐谱 Tick、保留 WAV 的区间，以及补偿 3 帧延迟后的处理图区间。已发布的 Python SDK 也得到了相同的 PCM。

<a id="代替wavの書き出し結果をjavascriptの受け側で照合"></a>
## 使用 JavaScript 接收端校验保留 WAV 的导出结果

JavaScript 将 Python 导出及其报告与源 OSTFP、交接报告、WAV 和 PCM 以及提供的预设进行核对，分别拒绝了五种标识替换。已发布的 npm SDK 也验证了同一次交接。

<a id="外部素材のハッシュ不一致と引き継ぎレポートの変更を検出"></a>
## 检测外部素材哈希不一致及交接报告变更

如果宿主提供的字节与声明的 SHA-256 不符，检查器会报告清单字段的准确位置。导出保留 WAV 时，可用另行提供的哈希校验交接报告的精确字节。即使只改变空白字符也会拒绝导出，并保留已有的 WAV。

<a id="不足している外部素材をostfpの事前診断で特定"></a>
## 在 OSTFP 预检中定位缺失的外部素材

Python 和 TypeScript 现会报告外部素材 ID、清单成员路径，以及指向数组条目的 JSON Pointer。必需素材缺失会阻止读取，并保留捕获源的哈希和字节数。缺失的可选素材会显示为警告。

<a id="反復境界を照合するostfpとwav受入素材を生成"></a>
## 生成校验重复边界的 OSTFP 与 WAV 验收素材

素材包包含经 Python 和 JavaScript 对比的 OSTFP、检测输入、主输入，以及连续处理和重置的参考 WAV。它记录将检测信号转换为 Float32 后的输出差异，并在误把连续处理结果当作重置结果时于第 55 帧发现差异。接收宿主的实际导出仍待验证。

<a id="反復境界でコンプレッサーの状態維持とリセットを比較"></a>
## 对比重复边界处压缩器状态的延续与重置

在重复区段将检测输入静音，验证保存的 8 帧释放设置。Python、JavaScript 和 C ABI 1 均确认，延续状态时重复首帧仍有衰减，显式重置后从首帧起增益即为 1。清除覆盖和 Undo 均保留相同的设置。

<a id="反復するvisitのモノ検出をネイティブabiで照合"></a>
## 通过原生 ABI 校验重复 Visit 的单声道检测信号

在 48 kHz 下比对 110 帧立体声输出，覆盖已保存的 Comp 选择、明确静音的重复区段以及清除覆盖三种情况。单声道检测与明确复制后的立体声检测通过 C ABI 1 得到了完全相同的 Float32 字节。在重复边界分块和跨边界分块时结果也一致，与 SDK Float64 输出的最大绝对差约为 1.59×10⁻⁸。

<a id="独立ホスト向けのサイドチェインwav受入素材を追加"></a>
## 新增独立宿主侧链验收 WAV 素材

检查器绑定已保存的处理图，为主信号和单声道检测信号生成 WAV，并分别比较检测启用、重开工程和检测静音三种结果。在 Windows x64 上接受了 44.1 和 48 kHz 的基准 WAV，拒绝了错误的静音检测录音和改动后的输入素材。独立 DAW 的保存、重开和导出仍待验证。

检查器为不兼容的导出和 PCM 不一致返回机器可读的诊断。检测信号静音时的采集如果采样率错误，其他比较结果仍可查看。

<a id="visitのモノ検出配線を明示マトリクスで保持"></a>
## 用显式矩阵保留 Visit 的单声道检测路由

保存的 DSP 图通过显式矩阵将单声道检测信号复制到立体声压缩器的左右通道。Python 和 JavaScript 在选择、清除及重新打开 Visit 时保留路由，并比对反复后的检测信号和 PCM。将立体声源直接连到单声道输入时会拒绝。

<a id="モノ検出のfloat64レンダーとネイティブfloat32出力を比較"></a>
## 比较单声道检测器的 Float64 渲染与原生 Float32

Portable DSP 串行渲染支持主输入为立体声、检测器为单声道的配置。以 44.1 kHz 为每条路径比对 257 帧，增益、滤波和延迟链的最大绝对误差为零，侧链压缩约为 1.49×10⁻⁸。两条路径的原生 PCM 一次处理和重置后不等长分块处理的字节完全一致。

<a id="選択dspグラフと実測したネイティブ経路を照合"></a>
## 将选定的 DSP 图与已观测的原生路径匹配

在核对 WASAPI 记录前，验证了 44.1 kHz 的增益、滤波与延迟链及单声道检测侧链配置。两条路径各自拒绝了图不同、采样率不符及 ID 不存在的情况。使用 SDK 1.0.0 的公开读取接口进行图比对也得到相同结果。

<a id="ostfpの事前診断に実行時abiの照会を接続"></a>
## 在 OSTFP 预检中加入运行时 ABI 查询

Python 预检现在可报告文档版本、运行库 ABI、能力 ID 和必需的导出入口。两份 44.1 kHz 的 WASAPI 记录通过，采样率或处理路径不同的四份记录被拒绝。找不到库时仍能保留原始数据，并报告预备原生路径不可用。

<a id="テンポが変わるostfpの代替wavを照合"></a>
## 验证乐曲速度变化时保留 WAV 的覆盖范围

SDK 将跨越 120 到 240 BPM 变化的 960 Tick 换算为 36,000 帧。开发版与已发布的 SDK 1.0.0 中，Python 和 JavaScript 对保存区间及三帧补偿后的 PCM16 得出了相同结果。修改速度并更新摘要、但保留原 WAV 区间的项目包因帧覆盖不符而被拒绝。

<a id="代替wavの再レンダーで遅延補償とテールを検証"></a>
## 重渲染替代 WAV 时验证延迟补偿和尾音

使用七帧延迟和尾音以及三帧补偿后，处理图重渲染了 48,007 帧。去掉开头三帧后，保存的 Tick 范围内的 48,000 帧与预期 WAV 一致。JavaScript 也比对了同一 PCM 区间。将尾音缩短为两帧时验证器拒绝导出，并保留现有 WAV。

<a id="ostfpの代替wavをportable-dspの再レンダーと照合"></a>
## 比对 OSTFP 保留 WAV 与 Portable DSP 重渲染结果

保存的 Portable DSP 图在固定速度的 960 个源 Tick 范围内渲染了 48 kHz 的 48000 个单声道帧。Python 的 PCM16 与独立制作的 WAV 完全一致。JavaScript 重新执行处理图，核对了 Float64 输出的摘要及导出 WAV 的字节。渲染比对拒绝了先前无关的波形。

<a id="ostfpの代替音声を書き出すときに外部プリセットを照合"></a>
## 导出 OSTFP 保留音频时验证外部预设

预览会按声明的摘要检查宿主提供的预设，并保留原始 OSTFP 和替代 WAV。内容不匹配、文件超限、缺少摘要或必需外部素材未解析时均拒绝导出。JavaScript 将 Python 导出的 WAV 与项目包中的原文件逐字节比对。

<a id="別環境のサイドチェイン検証で保存プロジェクトと配線記録を照合"></a>
## 将保存的宿主工程和路由记录关联到侧链验证

WAV 比对现可记录工程和路由的摘要，并可重新计算先前报告。44.1 和 48 kHz 的参考宿主新旧报告均通过复核，替换路由记录也被拒绝。使用隔离配置启动独立 DAW 两次均停在插件扫描阶段，因此未取得导出文件。

<a id="wasapiのクライアントレートと実際のブロック長を比較"></a>
## 比较 WASAPI 客户端采样率与实测块大小

在 Windows x64 的 48 kHz 共享混音下，增益、滤波和延迟链及单声道检测侧链分别以 44.1、48 和 96 kHz 处理了各 150 块。提交前的 PCM 一致，实测调用均未超出块的音频时长。44.1 kHz 下两条路径各块分别为 441–889 和 441–448 帧，48 kHz 下均为 480 帧，96 kHz 下均为 960–972 帧。

<a id="wasapiトレース照合の適合試験を配布工程に追加"></a>
## 将 WASAPI 跟踪验收试验纳入分发检查

五项独立试验使用模拟素材检查外部跟踪比对。Windows 分发流程从解压后的 Portable DSP 源码 ZIP 运行这些试验。结果记录低于 QPC 分辨率的处理区间数。检查器会拒绝没有可测区间的观测。

<a id="wasapiの処理窓を外部トレースと照合できるようにした"></a>
## 为 WASAPI 处理区间与外部跟踪记录的比对做好准备

在 Windows x64 上，为两条 48 kHz 立体声路径各记录了 150 个处理块的线程 ID 和 QPC 区间。3 项 CTest、4 项记录复核和每条路径 8 项模拟跟踪检查均通过。Windows Performance Recorder 无法启用系统分析，因此尚未通过 ETW 观测等待和同步 I/O。

<a id="dsp処理区間のwindowsプロセスioを測定"></a>
## 测量 DSP 处理区间的 Windows 进程 I/O

Windows x64 Release 构建在 48 kHz 下对两条路径各观测了 300 块。每次均检测到一次同步对照读取，处理区间内未观测到读取、写入或其他 I/O 操作。两项自检和记录核验均通过。

<a id="wasapiのdsp処理中にデバッグcrtのヒープ操作を測定"></a>
## 测量 WASAPI DSP 处理期间的调试 CRT 堆操作

在 Windows x64 上，Debug 构建在 DLL 准备和销毁时检测到四次分配操作和四次释放。48 kHz 下，每种测试处理 300 块，增益、滤波、延迟和侧链在此 CRT 路径中均没有分配操作或释放。三项无需设备的测试和保留测量的核验均通过。

<a id="wasapi観測を実際にロードしたdllに紐付け"></a>
## 将 WASAPI 观测关联到实际加载的 DLL

Windows x64 共享输出分别测量了 48 kHz 的 300 个立体声块，涵盖增益、滤波、延迟及单声道检测侧链。PCM 符合预期，未观察到处理超出块时长。侧链有一次队列填充为零的观测。检查拒绝了其他 DLL 路径及篡改的观测或合规判定。

<a id="オフラインdspの拒否理由を要求内の位置に紐付け"></a>
## 将离线 DSP 拒绝定位到请求字段

Python 和 TypeScript 的公开渲染 API 在请求中定位采样率、通道数、图 ID、缺少检测输入和检测端口等拒绝。验收示例记录 SDK 返回的位置和原因。

<a id="midi-20レシーバーをsdk配布時の適合試験に追加"></a>
## 将 MIDI 2.0 接收器加入 SDK 分发验收

Windows x64 验收使用已发布的 SDK 1.0.0 并纳入原生接收器，共核验 53 个证据文件。五项比较测试通过，包括拒绝二进制不匹配、误差超限和重置失败。托管的三个环境尚待执行。

<a id="midi-20のumpをcレシーバーで鳴らす"></a>
## 用 C++ 接收器渲染 MIDI 2.0 UMP

Windows x64 C++ 接收器在 48 kHz 下分别以单块和分块渲染 2112 帧。PCM 一致，与独立计算的最大误差约为 5.34×10⁻⁸。发声过程中重置后输出静音。错误通道和缺少初始化的情况均被拒绝。

<a id="midi-20で重なる同音を別々に消音する参照例を追加"></a>
## 添加独立结束重叠同音的 MIDI 2.0 示例

后触发的 A4 先结束，复用其音符索引时，第一个音符的压力仍持续。开发版和已发布 SDK 1.0.0 均通过 10 个数据包和 4 次拒绝的验证。硬件输出尚未验证。

<a id="両サンプルレートで検出ルートだけを無効にしたostfpを照合"></a>
## 验证两种采样率的 OSTFP 仅变更检测路由

Windows x64 的 CLAP 分发测试在 44.1 kHz 和 48 kHz 下分别使用独立进程重新打开仅改变检测路由标志后的 OSTFP。开启、重开和关闭三种情况各 3000 帧，均精确匹配。未改变路由或改变主输入 WAV 的对照均被拒绝。独立 DAW 的启动画面显示，扫描已安装的 VST3 时停止响应。

<a id="サイドチェインの配布試験に441-khzと無効ルートの対照を追加"></a>
## 为侧链分发测试添加 44.1 kHz 和检测关闭对照

Windows x64 上的 CLAP 分发检查分别比较了 48 kHz 初始、重开、检测关闭输出和 44.1 kHz 重开输出的 3000 帧。所有最大绝对误差均为零。使用独立 REAPER 配置重试仍停留在 VST 扫描阶段，独立 DAW 的导出尚未验证。

<a id="サイドチェインの再読込と検出ルート無効時のwavを個別に照合"></a>
## 分别比较重开与关闭检测路由后的 WAV

Windows x64 上比较了 48 kHz 下 CLAP 参考输出的 3000 帧。检测路由开启、重开和检测输入为零的结果均精确符合预期，使用已处理 WAV 代替对照时被拒绝。四项 WAV 测试通过。独立 DAW 启动时停留在 VST 扫描阶段，导出仍待验证。

<a id="同じostfpのサイドチェインをvst3とclapで照合"></a>
## 使用 VST3 和 CLAP 检查同一个 OSTFP 的侧链

在 Windows x64 上，独立的 VST3 与 CLAP 进程读取同一 OSTFP 内的单声道检测素材。48 kHz 下的 512 帧分别符合各自预期。增益编辑仅影响 VST3，两个原始 PCM 均精确恢复。Python 和 JavaScript 在开发版和已发布的 SDK 1.0.0 上均通过，原有的 VST3 路由检查也通过。

[复现 VST3 和 CLAP 共享检测输入试验](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

<a id="他社daw向けのサイドチェインwav素材と照合を追加"></a>
## 新增其他 DAW 的侧链 WAV 素材和导出比对

从已验证的 OSTFP 生成了立体声主输入和单声道检测输入 WAV，并加入导出比对。参考宿主在独立进程重新打开 3000 帧，44.1 和 48 kHz 均完全匹配。测试发现了一帧偏移，转换为 PCM24 后也在容差内。第三方 DAW 导出尚未验证。

[复现侧链 WAV 检查](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

分发复现重现了独立 CLAP 验证器的非正规数处理缓慢警告。x86-64 侧链仅在 DSP 处理期间将非正规数视为零，宿主测试确认成功和拒绝输入均会恢复宿主的浮点模式。

<a id="同じclapバイナリーの独立検証とostfp再現を照合"></a>
## 将独立验证与 OSTFP 复现绑定到同一 CLAP 二进制文件

在 Windows 上，clap-validator 0.4.1 采集了侧链模块的生命周期验证，32 项通过，并留存 12 项跳过的原因。同一模块保存并重新打开 OSTFP，参考宿主在独立进程中核对了 4500 帧 PCM 和检测器路由。

[复现独立 CLAP 验证与 OSTFP 重放](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

<a id="独立ホストの編集ログを成果物と照合"></a>
## 核对独立宿主编辑日志与保留产物

Tools 启动检查器加入可选模式，将 DAW 事务日志与 Core 和 OSTFP 的预览、保存、重新打开和撤销产物核对。Windows 参考宿主的实时采集及离线回放均验证了四个案例和十六个事件。即便重新计算了日志摘要，修改重新打开记录仍会被拒绝。第三方 DAW 采集尚未验证。

[验证独立宿主事务日志](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

<a id="windowsの音声出力でモノのサイドチェインを照合"></a>
## 在 Windows 音频端点上验证单声道侧链

Windows 共享端点验证了 48 kHz 下的 3000 个立体声区块。独立单声道检测信号对左右声道施加相同衰减，输出和检测信号的所有样本均符合预期。一次处理超出区块音频时长，两次观察到队列填充量为零。无需设备的基本处理和侧链检查也均通过。

[复现 WASAPI 侧链检查](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

<a id="windowsの共有音声出力で連続処理を観測"></a>
## 在 Windows 共享音频端点上观测连续处理

默认 WASAPI 输出以 48 kHz 处理了 3000 个立体声区块。增益、滤波和延迟的所有采样一致，音频时钟推进约 30 秒。端点接收静音。处理时间没有超过对应区块的音频时长，也未观测到队列为空。最长事件间隔约 29.05 毫秒。

[复现 WASAPI 观测](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

<a id="3つのosで受入試験を比較するci経路を追加"></a>
## 新增比较三个操作系统验收结果的 CI 路径

分发 CI 已配置为在每个操作系统使用已安装的 SDK 和 C ABI，保存并比较六组结果。Windows 上用已发布的 SDK 1.0.0 通过六组检查，并验证了 44 个文件。单元测试确认拒绝操作系统或源码不一致、未执行的检查、PCM 变化和库错配。Linux 和 macOS CI 尚未运行。

[跨操作系统比较验收结果](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

<a id="参照受入試験の結果と成果物をまとめて保存"></a>
## 统一保存参考验收结果和产物

通过一个入口运行现有的能力、Portable DSP、Tools、MIDI 和 OSTFP 检查。分别记录通过、失败和未执行，并保留环境、日志及产物摘要。验证可检测修改、缺失和额外的文件。

[参考验收矩阵](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

<a id="bankprogramを受信側の音色に割り当て"></a>
## 将 Bank 和 Program 映射到接收方的音色

保持同一 OSTFP，只变更接收方映射。仅当总线、通道、Bank 和 Program 全部匹配时，在独立进程恢复乐器状态。九个拒绝案例报告了映射缺失或重复、乐器或状态缺失、状态变化或乐谱选择未解析，并保留了两个归档。开发版和已发布 SDK 1.0.0 的 Python 与 JavaScript 均通过。

[复现 MIDI 音色映射](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

<a id="ostfpから音源の保存状態を復元"></a>
## 从 OSTFP 恢复已保存的乐器状态

Windows x64 的 CLAP 参考宿主保存了乐器状态，并在独立进程中从 OSTFP 恢复。48 kHz 下每个声道的 64 个采样均一致，重新保存的状态字节也一致。乐器缺失、ID 不匹配和状态版本不兼容均保留原 OSTFP。被修改的成员在读取时被拒绝。开发版和已发布的 SDK 1.0.0 Python、JavaScript 均通过验证。

[复现乐器状态传递](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="反復とテンポ変更をまたぐdspシークを照合"></a>
## 验证跨重复段和速度变化的 DSP 定位

在 Windows x64 的 48 和 96 kHz 下，连续输出与重放前缀后的输出逐字节一致。在同一位置重置会清空延迟和增益状态。测试还验证了延迟对齐的旁路和尾音。已发布的 SDK 1.0.0 和先前的 ABI 1 库分别复现了结果。实际宿主回调性能尚未验证。

[复现 DSP 定位测试](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

组合增益和固定延迟的 C++ 堆测试通过。在旁路切换、尾音处理及回调外重置后的首次处理中，均未观察到 C++ 内存分配或释放。

另行在 48 kHz 下对 CLAP 侧链参考宿主进行了测量。64 帧时，20,000 次 CLAP 调用中有 4 次超过区块周期。1024 帧时没有超时。两种区块大小的 PCM 都与直接 DSP 一致。

<a id="clap参照音源で同音ノートの途中停止を検証"></a>
## 验证 CLAP 参考乐器中重叠音符的取消

OSTF 音符被分配 CLAP 音符 ID。取消一个音符时，同音高的另一个音符继续发声。Windows x64 参考宿主对比独立渲染的 PCM，并确认调整分块后输出一致。

[复现 CLAP 音符试验](SDK_ADOPTION.md#clap-note-identity-and-scoped-cancellation)

<a id="mpeの独立した発音とチャンネル再利用を照合"></a>
## 验证 MPE 音符隔离与通道复用

试验叠加两个 A4，验证特定音符的压力、独立止音和通道复用前的初始化。通道不足和旧 Upper Zone 等六种条件被拒绝。开发版和发布的 SDK 1.0.0 均能用 Python 和 JavaScript 复现。

[复现 MPE 试验](SDK_ADOPTION.md#mpe-note-identity-and-channel-reuse)

<a id="visit入口の音色選択をmidi-10とmidi-20で照合"></a>
## 比较 MIDI 1.0 和 MIDI 2.0 的 Visit 入口音色选择

六个案例检查了 Visit 入口的 Bank Select 和 Program Change。开发版和发布的 SDK 1.0.0 在 Python 和 JavaScript 中结果一致。已配置宿主路由时生成 MIDI 1.0 消息或 MIDI 2.0 UMP。数据不足、顺序相同或路由未解析时暂缓输出。

[复现 Visit 入口试验](SDK_ADOPTION.md#bank-and-program-at-a-visit-entry)

<a id="ostfp事前判定から代替wavの書き出しまで検証"></a>
## 验证从 OSTFP 预检到备用 WAV 导出

参考宿主根据可信交接报告及请求范围，导出原始保留 WAV 字节。试验拒绝已变更的依赖、摘要不匹配以及不完整的报告。对同一输出目标并发请求时仅生成一个完整文件，并保留 OSTFP 和已有输出。

[保留 WAV 导出步骤](SDK_ADOPTION.md#export-the-checked-retained-wav)

<a id="ostfpの読み取りと原本保持を個別に判定"></a>
## 分别评估 OSTFP 的读取和原始数据保留

Python 和 TypeScript 开发版新增预检 API。两端对正常 OSTFP 和 WAV 摘要不匹配的 OSTFP 得出相同结果。试听、离线渲染和实时执行需要各自的额外验证。

[预检约定和示例](SDK_ADOPTION.md#ostfp-opening-preflight)

<a id="ostfp引き継ぎで保存済み設定と代替音声を照合"></a>
## 验证 OSTFP 交接中的保存设置和保留音频

Windows x64 上开发代码与发布的 SDK 1.0.0 的 Python 和 JavaScript 结果一致。检查包括插件不可用时保持设置、外部预设未解析及摘要验证，以及 48,000 帧保留音频。输入、图、设置和请求范围变化时在解码前拒绝。

成员的 SHA-256 不匹配时，对应版本的验证器返回错误代码和成员路径。字节完整性错误没有 JSON Pointer。

[复现 OSTFP 交接](SDK_ADOPTION.md#ostfp-handoff-with-retained-audio)

<a id="同じ音高のノートを個別に制御する受入試験を追加"></a>
## 添加同音高音符独立控制的验收试验

公开的 SDK 1.0.0 与当前开发代码在 Python 和 JavaScript 重新打开 OSTFP 后，得到相同的音符 ID、压力目标和音频帧。Windows x64 的 C ABI 1 验证了独立控制、止音、重置和分块。固定 MIDI 1.0 通道的信息损失报告包含 ID 和 Tick。

[复现同音高叠加试验](SDK_ADOPTION.md#stacked-note-instrument-acceptance)

<a id="portable-dspの受入試験をc-abiに拡張"></a>
## 将 Portable DSP 验收扩展至 C ABI

Windows x64 新构建的 DLL 和已有 C ABI 1 DLL 在 44.1 和 48 kHz 下的增益、延迟、双二阶滤波和侧链输出一致。试验覆盖了分块、重置和无效输入拒绝。预分配处理器的堆内存测试单独通过。独立宿主的连续播放、回调耗时和 I/O 尚待验证。

CLAP 参考宿主在另一进程中重新打开项目，并验证了 4,500 帧音频、保存的设置和路由。回调计时发现了超出块周期的调用。

[复现 C ABI 试验](SDK_ADOPTION.md#native-processor-acceptance)

<a id="第三者向けのsdk受入試験を整備"></a>
## 准备第三方 SDK 验收测试

JavaScript 和 Python 的能力所见与 DSP 输出一致。验证了有界能力、不匹配拒绝以及增益、延迟和滤波输出。在 Windows 上记录并离线复验了 62 组 Tools 用例及 18 个发现与启动用例。

[第三方接入与验收](SDK_ADOPTION.md)

<a id="空のクリップにノートを保存する公開core-apiを追加"></a>
## 新增将音符暂存到空片段的公共 Core API

TypeScript、JavaScript 和 Python 开发版 SDK 可在已确认的乐曲中暂存音符。API 校验片段与原始 SHA-256，仅编辑音符数组，WAV 示例已改用该 API。Windows 上十八项测试通过。

[从 WAV 创建 Core 保存候选](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="音声フレームをsource-tickに変換するcore-apiを追加"></a>
## 新增将音频帧转换为源 Tick 的 Core API

TypeScript、JavaScript 与 Python 可从明确的起始 Tick 和采样率将音频帧转换为约分后的精确源 Tick。WAV 音符示例调用此公开 API。

[将音频帧与乐曲对齐](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="wavからcoreへの保存候補をjavascriptとpythonで照合"></a>
## 比对 JavaScript 和 Python 的 WAV 转 Core 候选

在 Windows 上使用隔离安装的 SDK 1.0.0 发行包执行了十四项对齐和暂存测试。包含小数速度的分数边界一致，两种实现读取对方的预览后生成了逐字节相同的 Core。

[使用 JavaScript 保存候选](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

<a id="単音wavからcoreスコアの保存候補を作成"></a>
## 从单音 WAV 生成 Core 保存候选

示例将已确认的网格位置写入一个空的旋律片段，只修改音符数组。使用已发布的 Python SDK 1.0.0 通过了十一项对齐和暂存测试。用随附 WAV 生成的 Core 通过验证，且无诊断。

[生成 Core 保存候选](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="wavのノート候補をテンポマップに合わせる"></a>
## 将 WAV 音符候选与速度图对齐

使用已发布的 Python SDK 1.0.0，可从选定的 WAV 起点将候选边界映射为分数源 Tick。Windows 上七项测试通过，覆盖速度变化、网格对齐后长度为零的候选及输入文件保留。

[将音符候选对齐到 Tick 的示例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="単音wavのピッチ推定を追加"></a>
## 新增单音 WAV 音高估算

Python 示例可在所选 PCM WAV 声道的一个或多个窗口中估算音高。JSON 保留未能估算音高的窗口在源文件中的帧位置。Windows 上六项测试通过，包括相邻窗口分组以及在静音处分隔候选。随附持续音 WAV 的八个窗口返回约 440.02 至 440.48 Hz。

[WAV 音高分析示例](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

<a id="sdk-100を正式公開"></a>
## SDK 1.0.0 已发布

同一提交在 Windows、Ubuntu 和 macOS 上通过分发和最低运行时九项操作验证。核验了 Portable DSP C ABI。重新下载的五个公开文件与 npm 包、Python wheel、源码 ZIP、验证报告及 SHA-256 清单一致。OSTF 规范仍为 6.0.0。

[公开照记录](../../../releases/receipts/SDK-1.0.0.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

<a id="sdk-100の正式公開候補を作成"></a>
## 准备 SDK 1.0.0 发布候选版

npm 和 wheel 在 Windows 隔离环境中通过分发测试。与已发布的 SDK 0.15.0 相比，已有稳定 API 无变化，新增两个 TypeScript OSTFP 反复 API。正式发布需要在三个平台上验证候选提交。

[发布验证和分发流程](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="ostfpの反復apiをsdk-10の安定化候補に追加"></a>
## 将 OSTFP 反复 API 纳入 SDK 1.0 的稳定性候选

以已发布的 SDK 0.15.0 为基准，核验了两项新增的 TypeScript OSTFP 反复 API。在 Windows 最低运行时重跑了九项操作。静态路由及录音审阅的候选 ZIP 均与 Python 一致。

[稳定性候选操作](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="sdk-0150を互換性検証の基準に採用"></a>
## 采用 SDK 0.15.0 作为兼容性基线

公开的 npm 包和 wheel 与发布记录的哈希一致。独立 Core 的反复导入纳入稳定性候选范围。九项操作中的 16 个 TypeScript 条目与 18 个 Python 条目的声明和调用形式均保持一致。在 Windows 上，以最低运行时重新执行了 MusicXML 转换，并用候选 DLL 验证了 Portable DSP 的 C 客户端。

[SDK 0.15.0 发布核验记录](../../../releases/receipts/SDK-0.15.0.json)

<a id="ostfpの反復プレビューで録音のフレームを確認"></a>
## 在 OSTFP 反复预览中审阅录音帧

TypeScript 和 JavaScript 可审阅原生 PCM WAVE 区间。共享用例中的各 Visit 源帧、素材 SHA-256 和候选 ZIP 均与 Python 一致。测试也确认会拒绝篡改的审阅，并在复用现有计划时返回原始 ZIP。

[包含录音审阅的导入示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="typescriptとjavascriptでostfpにmusicxmlの反復を取り込む"></a>
## 通过 TypeScript 和 JavaScript 将 MusicXML 反复导入 OSTFP

隔离安装的 npm 包和 Python wheel 对静态 Production 路由 OSTFP 的反复预览及候选字节完全一致。用例验证了素材保留，以及拒绝过期归档、过期小节映射和被修改的预览。录音审阅仍由 Python 提供。本次未运行托管 CI。

[OSTFP 反复导入示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="sdk-0150を正式公開"></a>
## SDK 0.15.0 正式发布

同一提交通过了 Windows、Ubuntu 和 macOS 的分发检查。发布内容包括 npm 包、Python wheel、源代码 ZIP、验证报告和 SHA-256 清单。重新下载的五个文件与发布前的验证产物逐字节一致。规范版本为 OSTF 6.0.0。

[公开照记录](../../../releases/receipts/SDK-0.15.0.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

<a id="sdk-0150の公開判定"></a>
## SDK 0.15.0 发布评估

SDK 0.15.0 包含独立 Core 的 MusicXML 有限反复导入和 Portable DSP 的 WAV 处理示例，采用 OSTF 6.0.0。将在 Windows、Ubuntu 和 macOS 上以 SDK 0.14.0 为基准核验候选提交及分发包。

<a id="typescriptとjavascriptで単体coreにmusicxmlの反復を取り込む"></a>
## 通过 TypeScript 和 JavaScript 将 MusicXML 反复导入独立 Core

有限反复操作通过小节映射将 MusicXML 中书写的小节对应到已有 Core 6.0.0 Score 的播放顺序。TypeScript 和 JavaScript 的 Conversion 新增预览与暂存 API。预览和候选字节与现有 Python 示例一致。九项稳定性候选范围保持不变。

[小节映射与操作示例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="sdk-10に向けて配布物と最低ランタイムを照合"></a>
## SDK 1.0 分发包与最低运行时准备

本地构建的 SDK 0.14.0 npm 包和 wheel 在 Windows 上使用 Node.js 22.0.0 和 Python 3.11.0 通过九项检查。源代码 ZIP 验证增加了 SDK 范围表、npm 锁文件和包版本核对。正式候选版仍需在三个平台核对其自身提交。

[SDK 1.0 候选版发布判定](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="sdk-10の安定化候補を言語別の対応表に掲載"></a>
## 按语言列出 SDK 1.0 稳定性候选操作

支持范围表列出 TypeScript/JavaScript 和 Python 的九项稳定候选操作、输入条件与公开 API。检查程序核对四种语言版本的操作和 32 个 API 链接与机器可读范围是否一致。表中记录 SDK 0.14.0 的发布验证结果及 1.0 候选包需要重新验证的条件。

[SDK 1.0 稳定性候选操作列表](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="安定api候補の差分を配布検証で確認"></a>
## 分发检查核验稳定 API 候选变更

TypeScript 声明或 Python 调用形式发生变化时，核对操作、导出名称、前后哈希和兼容性依据。0.14.0 发布验证记录和本地比较均无差异并通过。测试拒绝了未审查、重复和过期记录。

<a id="sdk-0140を互換性検証の基準に採用"></a>
## 采用 SDK 0.14.0 作为兼容性基线

SDK 0.14.0 发布的 npm 包和 wheel 与发布记录一致，并与在 Windows 上重新构建的包比较。九项稳定性候选操作的 TypeScript 声明和 Python 调用形式均一致。使用发布源码构建的 C 客户端在替换为开发中的 ABI 1 库后输出相同。

[SDK 0.14.0 发布验证报告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
