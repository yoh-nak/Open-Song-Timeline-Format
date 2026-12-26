<a id="keys-0260-rc1--ホスト間の設定引き継ぎ"></a>
# 键 0.26.0-rc.1 设置主机之间的传输

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](STATE_TRANSFER.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/instrument-dsp/STATE_TRANSFER.ja.md)


[日语API](../../../../../sdk/instrument-dsp/README.md) · [English](../../../../../sdk/instrument-dsp/START.en.md) · [Español](../../../../../sdk/instrument-dsp/START.es.md) · [简体中文](../../../../../sdk/instrument-dsp/START.zh.md)

<a id="契約の範囲"></a>
## 合同范围

[StateTransfer](../../../../../sdk/instrument-dsp/state_transfer.hpp) 是一个独立合同,用于在保存时的设置中播放来自头部的 C++17 源内置的双块键盘声音源. OSTF 得分规格, VST3, CLAP, AU▁二进制状态将不会被更改. 识别同名的不同格式和插件.

|鉴定|▁此版本接受的值|
|---|---|
|交换格式|键态 1|
|执行格式|cpp17 来源|
|命名空间|org.open-song-time-format 页面存档备份,存于互联网档案馆.|
|插件 ID 插件ID|工具. 键|
|版本|0.26.0-弧形1|
|保存设置|共享Key 1至4个正则输出和2个部分再利用旗|

▁此库的命名空间是一个逻辑名称. A字符串与大小写敏感匹配.▁不隐含迁移到补丁,官方版本和其他RC. Normal和高速版本使用相同的防腐表达式.▁没有保证匹配计算回合.

保存槽 17 [WriterAdapter](../../../../../sdk/instrument-dsp/save_host.cpp)届会/B [ConsumerAdapter](../../../../../sdk/instrument-dsp/restore_consumer.cpp) ▁只解决了。▁从已注册的操作中获取身份。▁不要按原样在文件中通过字符串, 或把它装入路径中。 接收者保留未知的正本, 并且不会自动选择替代的音源 。

<a id="バイト表現と互換条件"></a>
## 字节表达式和相容性条件

[实例](../../../../../sdk/instrument-dsp/handoff/keys.state) 最多接受2304个带 LF 且没有 BOM 的 ASCII 字节。 ▁第一行包含余下字节的CRC-32/ISO-HDLC为8个小写小数十六进制. 下五行沿用从交换格式到执行版本的表格. 下行每部分给出一个位数,以0,1为序. 值为 1 的值允许语音再用 。 其余数据为: [SharedSetup](../../../../../sdk/instrument-dsp/shared_setup.hpp) 输出本身包含端的LF. CRC检测出意外变化,无法用于认证发件人.

保存路由,ADSR,过滤器,弯曲范围,vibrato,接收通道,portamento和再利用设置与回放位置分开.

<a id="api-と失敗時の扱い"></a>
## API和故障处理

```cpp
static Result StateTransfer::save(const SharedKeys& source, std::string& out);
static Result StateTransfer::restore(SharedKeys& live, double rate, std::string_view bytes,
                                     const Identity* installed, Confirm confirm = nullptr);
using Confirm = bool (*)(const SharedKeys&) noexcept;
```

▁在独控线上使用已准备好的仪器,或者先停止该仪器. 保存并恢复分配字符串,并可能对分配失败投放 。 把它们留在录音回调器外面 ▁在不保留参考的情况下检查临时实例。

```mermaid
flowchart LR
  A[原本とローカル登録情報] --> B[CRC・識別情報・版を照合]
  B --> C[別インスタンスに適用]
  C --> D[再保存した全バイトとホスト条件を照合]
  D -->|成功| E[切り替え]
  B -->|失敗| F[原本と現行音源を維持]
  C -->|失敗| F
  D -->|失敗| F
```

|结果|判决和待遇|
|---|---|
|罢|▁确认后保存成功或更改|
|▁未准备好|▁未准备的存储请求 。 维护输出目标|
|pluginMissing|本地解析结果无效|
|identityMismatch|不同格式、命名空间和ID|
|versionMismatch|▁没有交换、执行和共享Keys版本|
|corruptState|未经授权的大小、 CRC、 结构、 旗帜和设置值|
|无效Rate / 无效Brock|比率 32000至192000 Hz 外部或主机例长 1至 512|
|applyFailed|有效的设置无法按目标率等进行应用.|
|verificationFailed|申请后重新保存与原件不同,或拒绝额外的主机确认|

▁首先检查原始大小和 CRC。▁如果有多个原因,▁它会返回第一个检测。▁即使可以转换为设置,▁如果字节表达式改变, 也不会切换 。 保存声音源和在失败时播放的声音 。

<a id="独立したオフライン試験"></a>
## 独立离线测试

[保存主机](../../../../../sdk/instrument-dsp/save_host.cpp) 512帧由一般的渲染器Stereo来播放.[进程](../../../../../sdk/instrument-dsp/restore_consumer.cpp) 返回状态,并 [MIDI 事件列](../../../../../sdk/instrument-dsp/handoff/keys.events) 仅读取并播放 127 帧的快取版本 Combined.▁这是一个独立消费者, 包含相同的 DSP 源码. Comparison of exduction [Python 脚本](../../../../../sdk/instrument-dsp/verify_handoff.py) 稍后将进行。

- KeysEvents 1从版本开始,48000赫兹和72000帧. 接下来的20行给出了绝对框架,零基轨,MIDI 1.0状态和小数点后的两个数据字节. ▁这种自定义固定与SMF不同. ▁按音轨排序等位位置,并保留每个音轨内的文件顺序。
- 48克Hz活取1.5秒,互出立体声小-endian活取32,无取首,576000字节. ▁无时间或获得更正。 ▁两个文件都必须有有限的样本,峰值为0.01至1,每道最大出错最多为1e-6,而相对于全比例为1e-7的RMS出错最多.
- Windows 11 x64 22621.4317, MSVC 2022/O2, 2026-12-20▁结果为两侧的最大出错和出错0. Peak 0.272948623. SHA-256 两种文件的出错. `9afeb79270d927d68b0524fab4fab2f539535a566d970174e3c38dde79a2f376`。用于听力的WAV在比较后被转换为PCM16.

▁在新工作副本的根部使用Visual Studio 2022 x64 开发者 Express和 Python 3.10 或更高. Output是覆盖的.

```bat
mkdir producer
mkdir consumer
cl /nologo /EHsc /std:c++17 /W4 /O2 /Fe:producer\save_host.exe save_host.cpp
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:consumer\restore_consumer.exe restore_consumer.cpp
cd producer
save_host.exe
cd ..
copy /b producer\keys.state consumer\keys.state
copy /b producer\keys.events consumer\keys.events
cd consumer
restore_consumer.exe
cd ..
python verify_handoff.py
python check_rejections.py consumer\restore_consumer.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 state_tests.cpp && state_tests.exe
```

将交接文件 2 复制给消费者,▁如果您想要玩而不运行保存器 。[被拒绝的测试](../../../../../sdk/instrument-dsp/check_rejections.py) 也检查重算的 CRCs 的无效示例 。[状态测试](../../../../../sdk/instrument-dsp/state_tests.cpp) 也比较了失败后后续的音频.

<a id="リアルタイム試験は別判定"></a>
## 实时测试另行确定

[KeysHost](../../../../../sdk/instrument-dsp/host_example.hpp) 呼叫传输: Result prepare State( int rate,▁std:: size_t block,▁std; string_view bytes, Const 传输: IDentity) 调用:* 已安装, 传输: 确定确认=nullptr) 和传输: 控制线条上的result capt (std::▁string▁& bytes) const. 开始恢复准备状态,立即停止沉默. 停止时丢弃事件 。 抓取返回已准备状态, 已停止 。 ▁在停止前只保存更改 。 ▁回放位置未恢复 。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
wasapi_host.exe --starve
```

- [控制测试](../../../../../sdk/instrument-dsp/host_controls.cpp) 12个条件的48/96/192 kHz × 64/127/480/512帧成功. 已检查的按键,踏板,再接键,静态,并在停止时重新启动.▁在状态测试中,我们确认未准备,未经授权的长度,区块中第63位被否决并静态,并重置设置恢复.
- [WASAPI](../../../../../sdk/instrument-dsp/wasapi_host.cpp) 开始是保存和恢复专用的四轨设置,与下行三轨材料相分离.

|声音数|考试|中位数 µs|p99 µs|最大 µs|超时|通知时为空队列|额外补充|
|---:|---|---:|---:|---:|---:|---:|---:|
|8|默认|837.90|6584.30|27609.70|1|0|1|
|32|默认|1307.20|5720.60|11274.80|1|0|0|
|8|预定供应站|531.25|1898.70|7221.90|0|1|2|
|32|预定供应站|1541.45|10469.10|16239.00|4|1|5|

--▁starve▁在100个块供应后等待通知之前, 需要从供应中取出大约90毫秒。▁此等时间不包含在处理时间中。 检测队列在两种情况下都是空的, 剩余量在重新瞄准后正返回 。 无法确认它与商业 DAW 和其他 OS 不符 。 Nortal 处理也会防止加班 。
