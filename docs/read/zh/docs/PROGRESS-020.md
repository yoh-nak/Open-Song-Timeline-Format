<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-020.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-020.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-020.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-020.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 1901–2000

<a id="windowsとmacosの保存記録をlinuxで再検証する"></a>
## 在 Linux 复核 Windows 与 macOS 的记录

Windows 发布了 VST3/CLAP 捕获，该记录通过严格离线校验。Linux 同时下载两端捕获的任务仍待确认。 `5c466cd5`. **命令和标识符** `windows-tools-checkpoint`, `--expect-fixture`, `tools-checkpoint-evidence`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7884dc3a3d22f76e7d06d55ac753968a9bf56887/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7884dc3a3d22f76e7d06d55ac753968a9bf56887/docs/PROGRESS.md#windows%E3%81%A8macos%E3%81%AE%E4%BF%9D%E5%AD%98%E8%A8%98%E9%8C%B2%E3%82%92linux%E3%81%A7%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Windows CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/job/145883959592) · [Windows CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/artifacts/15960598863)

<a id="windows-ciでvst3clapの保存とundoを照合する"></a>
## 在 Windows CI 核对 VST3、CLAP 的保存和 Undo

Visual Studio 的原生验证在本地通过，并接入 Windows 分发检查。 `d56489a9`. **命令和标识符** `actionlint`, `windows-tools-checkpoint`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c466cd5563fe6b08077de58efbef3ec70d9f3f0/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c466cd5563fe6b08077de58efbef3ec70d9f3f0/docs/PROGRESS.md#windows-ci%E3%81%A7vst3clap%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

<a id="保存の証跡を必須にして実vst3clapを照合する"></a>
## 要求 VST3 与 CLAP 提供保存证据

Windows 的严格配置通过原生音频和已保存 OSTFP 的验证。 `f9a39675`. **命令和标识符** `--require-saved-ostfp`, `tools-au-reference`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d56489a9147174b1539da89d41eca50c706ab3e4/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d56489a9147174b1539da89d41eca50c706ab3e4/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E5%BF%85%E9%A0%88%E3%81%AB%E3%81%97%E3%81%A6%E5%AE%9Fvst3clap%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

<a id="外部ホストの一覧から再起動後のプラグインを照合する"></a>
## 从宿主列表识别重启后的插件

核对 JavaScript 宿主重启后各会话的实例和产品标识。 `dabc4bac`. **命令和标识符** `list-instances`, `tools-au-reference`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9a39675ca1f4f96e3920a88c572ffde56a8a04d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9a39675ca1f4f96e3920a88c572ffde56a8a04d/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AE%E4%B8%80%E8%A6%A7%E3%81%8B%E3%82%89%E5%86%8D%E8%B5%B7%E5%8B%95%E5%BE%8C%E3%81%AE%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585316510/job/145878877954) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="外部ホスト独自のインスタンスidで保存とundoを照合する"></a>
## 用宿主自定义实例 ID 验证保存和 Undo

默认 ID 和调用者提供的 ID 都通过，调换或重复的 ID 被拒绝。 `ba23b10a`. **命令和标识符** `--instance-ids`, `check_parameter_checkpoint.py --instance-ids`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dabc4bac592da146c565b2bc77ef31acbdba04d2/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dabc4bac592da146c565b2bc77ef31acbdba04d2/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E7%8B%AC%E8%87%AA%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%82%BF%E3%83%B3%E3%82%B9id%E3%81%A7%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="スコアの表示小節番号で試聴区間を選ぶ"></a>
## 按显示的小节编号选择试听范围

CLI 与 MCP 将显示编号为零和起点偏移的情况与源小节序号核对。 `f6551427`. **命令和标识符** `--display-bar`, `timeline.barOrigin`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ba23b10ae448a07eff7678a744be84b667f3d4fa/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ba23b10ae448a07eff7678a744be84b667f3d4fa/docs/PROGRESS.md#%E3%82%B9%E3%82%B3%E3%82%A2%E3%81%AE%E8%A1%A8%E7%A4%BA%E5%B0%8F%E7%AF%80%E7%95%AA%E5%8F%B7%E3%81%A7%E8%A9%A6%E8%81%B4%E5%8C%BA%E9%96%93%E3%82%92%E9%81%B8%E3%81%B6) · [参考](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Ubuntu CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47584219815/job/145875377731)

<a id="選んだ小節をローカルmcpでレンダーする"></a>
## 通过本地 MCP 渲染选定小节

MCP 客户端生成所选小节的 WAV，并与直接渲染结果核对。 `9b695f21`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f6551427727d4a609f8869d3430333059876bdbd/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f6551427727d4a609f8869d3430333059876bdbd/docs/PROGRESS.md#%E9%81%B8%E3%82%93%E3%81%A0%E5%B0%8F%E7%AF%80%E3%82%92%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%ABmcp%E3%81%A7%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [参考](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583775152/job/145873974365)

<a id="作曲済みcoreから選んだ小節だけを試聴する"></a>
## 试听已作曲 Core 的指定小节

示例把源小节映射为音频帧，保留音符边界，只播放选定区间。 `d506e582`. **命令和标识符** `--start-bar`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b695f21234f528366c586309effe6d2432b4b51/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b695f21234f528366c586309effe6d2432b4b51/docs/PROGRESS.md#%E4%BD%9C%E6%9B%B2%E6%B8%88%E3%81%BFcore%E3%81%8B%E3%82%89%E9%81%B8%E3%82%93%E3%81%A0%E5%B0%8F%E7%AF%80%E3%81%A0%E3%81%91%E3%82%92%E8%A9%A6%E8%81%B4%E3%81%99%E3%82%8B) · [参考](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583355349/job/145872644453)

<a id="保存再起動の証跡をホストなしで再検証する"></a>
## 无需启动宿主即可复验保存记录

离线校验器使用捕获记录复核音频、保存和重启。 `2fd23d7c`. **命令和标识符** `--verify-evidence`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d506e582280ed02187f448f467e47f7a0df1bd7d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d506e582280ed02187f448f467e47f7a0df1bd7d/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E5%86%8D%E8%B5%B7%E5%8B%95%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AA%E3%81%97%E3%81%A7%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

<a id="外部ホストのpcmと保存の証跡を出力する"></a>
## 输出外部宿主的 PCM 与保存证据

VST3/CLAP 参考宿主导出两路 PCM 及复验所需记录。 `60acb564`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fd23d7ca3e42f6351f9c8311ad678b2e839cb31/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fd23d7ca3e42f6351f9c8311ad678b2e839cb31/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AEpcm%E3%81%A8%E4%BF%9D%E5%AD%98%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E5%87%BA%E5%8A%9B%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582525454/job/145870043648)

<a id="vst3とclapの保存再起動後のpcmを照合する"></a>
## 核对 VST3 与 CLAP 保存和重启后的 PCM

Windows 外部原生验证核对了重启后的 PCM 和项目恢复。 `2467b16c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/60acb564b3cdb1bb2a994d95599d0b45135f4346/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/60acb564b3cdb1bb2a994d95599d0b45135f4346/docs/PROGRESS.md#vst3%E3%81%A8clap%E3%81%AE%E4%BF%9D%E5%AD%98%E5%86%8D%E8%B5%B7%E5%8B%95%E5%BE%8C%E3%81%AEpcm%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581993082/job/145868310582)

<a id="auv3のostfp保存を外部チェッカーに接続する"></a>
## 将 AUv3 的 OSTFP 保存接入外部校验器

Windows 适配器验证 SQLite、重试与精确 Undo。macOS 的原生 AUv3 验证待确认。 `b8b815de`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/70280710a0657051d0f1f16d79d6d46f8e79d98a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/70280710a0657051d0f1f16d79d6d46f8e79d98a/docs/PROGRESS.md#auv3%E3%81%AEostfp%E4%BF%9D%E5%AD%98%E3%82%92%E5%A4%96%E9%83%A8%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC%E3%81%AB%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

<a id="外部アダプターの保存と再起動を共通手順で照合する"></a>
## 用共同流程核对外部适配器的保存和重启

Windows 上的另一适配器执行了相同的保存校验协议。 `aa5e1ec8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b8b815de7d7e49d11e2a985698a2003c1568b5e6/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b8b815de7d7e49d11e2a985698a2003c1568b5e6/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8%E5%86%8D%E8%B5%B7%E5%8B%95%E3%82%92%E5%85%B1%E9%80%9A%E6%89%8B%E9%A0%86%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

<a id="javascript試験ホストを再起動して保存値と音声を照合する"></a>
## 重启 JavaScript 测试宿主并核对保存值与音频

JavaScript 实现保存、恢复参数，并核对重新打开后的 PCM。 `b083499c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/aa5e1ec8ee8f5e2fab830d0a66c93746775ecb9c/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/aa5e1ec8ee8f5e2fab830d0a66c93746775ecb9c/docs/PROGRESS.md#javascript%E8%A9%A6%E9%A8%93%E3%83%9B%E3%82%B9%E3%83%88%E3%82%92%E5%86%8D%E8%B5%B7%E5%8B%95%E3%81%97%E3%81%A6%E4%BF%9D%E5%AD%98%E5%80%A4%E3%81%A8%E9%9F%B3%E5%A3%B0%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

<a id="javascriptの別実装へ共通ゲイン要求を送る"></a>
## 向另一 JavaScript 宿主发送共同增益请求

独立的 JavaScript 参考实现在相同的增益约定下通过测试。 `2f40ceae`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b083499c8ca1ffae35adab572459a99703f9899e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b083499c8ca1ffae35adab572459a99703f9899e/docs/PROGRESS.md#javascript%E3%81%AE%E5%88%A5%E5%AE%9F%E8%A3%85%E3%81%B8%E5%85%B1%E9%80%9A%E3%82%B2%E3%82%A4%E3%83%B3%E8%A6%81%E6%B1%82%E3%82%92%E9%80%81%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580262620/job/145862861923)

<a id="外部ホストを指定して共通ゲイン操作を検証する"></a>
## 指定外部宿主验证共同增益操作

校验器能够启动指定宿主，并在 Windows 原生参考中验证增益变更。 `2e598308`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2f40ceae7a28cd3558dbafe0de47923713f9681a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2f40ceae7a28cd3558dbafe0de47923713f9681a/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%97%E3%81%A6%E5%85%B1%E9%80%9A%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="jsonパイプとmcpでundoの再送を照合する"></a>
## 核对 JSON 管道和 MCP 的 Undo 重试

两种传输均返回旧结果，无需再次确认或写入。 `45875da0`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2e5983080c8a77ce156f5394b09335185973bab5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2e5983080c8a77ce156f5394b09335185973bab5/docs/PROGRESS.md#json%E3%83%91%E3%82%A4%E3%83%97%E3%81%A8mcp%E3%81%A7undo%E3%81%AE%E5%86%8D%E9%80%81%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

<a id="別プロセスからauv3を操作し2台の音声を照合する"></a>
## 从另一进程控制 AUv3 并比较两路音频

本地管道客户端已接入 AUv3 测试装置。当时仍需在 CI 验证两路原生音频。 `a72b713d`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/45875da0c1f3c5dc9b96282693a912d8baf2fd55/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/45875da0c1f3c5dc9b96282693a912d8baf2fd55/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89auv3%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%972%E5%8F%B0%E3%81%AE%E9%9F%B3%E5%A3%B0%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

<a id="共通のゲイン操作を別プロセスから実行する"></a>
## 在另一进程执行共同增益操作

外部客户端和 Windows 原生会话通过本地管道使用同一约定。 `56681fec`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a72b713d0fcb371002332c7e41ba5b28ec60c348/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a72b713d0fcb371002332c7e41ba5b28ec60c348/docs/PROGRESS.md#%E5%85%B1%E9%80%9A%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

<a id="3形式の即時ゲイン操作を共通の手順で照合する"></a>
## 用同一流程核对三种格式的即时增益

Windows 的 VST3 与 CLAP 参考测试通过，同时记录了 macOS 的 AUv3 结果。 `023f09a6`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/56681fecedef238d25f78bd0b69de1e73ecea772/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/56681fecedef238d25f78bd0b69de1e73ecea772/docs/PROGRESS.md#3%E5%BD%A2%E5%BC%8F%E3%81%AE%E5%8D%B3%E6%99%82%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E5%85%B1%E9%80%9A%E3%81%AE%E6%89%8B%E9%A0%86%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578678462/job/145857856669)

<a id="ホストが用意したステレオ信号でランプを試聴する"></a>
## 用宿主提供的立体声试听增益斜坡

Windows 验证了宿主提供可变立体声输入时的渲染。 `a24be929`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/023f09a668af6565ea7d9f8cdb19f47024b8b613/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/023f09a668af6565ea7d9f8cdb19f47024b8b613/docs/PROGRESS.md#%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%94%A8%E6%84%8F%E3%81%97%E3%81%9F%E3%82%B9%E3%83%86%E3%83%AC%E3%82%AA%E4%BF%A1%E5%8F%B7%E3%81%A7%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E8%A9%A6%E8%81%B4%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578128849/job/145856131692)

<a id="pythonでチャンネル別のバッファーを借用する"></a>
## 在 Python 中借用分声道缓冲区

Windows 的 Python 平面缓冲区和 MCP 测试通过。 `d84983fb`. **命令和标识符** `supports_planar`, `process_planar`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a24be929f63d127d9343508b19bd68d1a57c85d5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a24be929f63d127d9343508b19bd68d1a57c85d5/docs/PROGRESS.md#python%E3%81%A7%E3%83%81%E3%83%A3%E3%83%B3%E3%83%8D%E3%83%AB%E5%88%A5%E3%81%AE%E3%83%90%E3%83%83%E3%83%95%E3%82%A1%E3%83%BC%E3%82%92%E5%80%9F%E7%94%A8%E3%81%99%E3%82%8B) · [参考](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577866860)

<a id="c-abiでチャンネル別の音声にランプを引き継ぐ"></a>
## 通过 C ABI 将斜坡延续到分声道音频

安装后的 C 客户端验证了跨块保留状态的平面缓冲区处理。 `5c27793a`. **命令和标识符** `portable_dsp_c_gain_smoother_process_planar`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d84983fb1327e7c27ec1d24e7df0e96f7b609365/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d84983fb1327e7c27ec1d24e7df0e96f7b609365/docs/PROGRESS.md#c-abi%E3%81%A7%E3%83%81%E3%83%A3%E3%83%B3%E3%83%8D%E3%83%AB%E5%88%A5%E3%81%AE%E9%9F%B3%E5%A3%B0%E3%81%AB%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90) · [参考](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577157751/job/145853017107)

<a id="pythonでportable-dspのランプを実行しmcpで回復する"></a>
## 在 Python 中处理斜坡并通过 MCP 恢复结果

Windows 验证了 Python 增益平滑器和原生 MCP 的结果恢复。 `3d610367`. **命令和标识符** `GainSmoother`, `GainEvent`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c27793a1f0e6845d20b2f4b7f9afd3533358f8e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c27793a1f0e6845d20b2f4b7f9afd3533358f8e/docs/PROGRESS.md#python%E3%81%A7portable-dsp%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%AE%9F%E8%A1%8C%E3%81%97mcp%E3%81%A7%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [参考](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576908058/job/145852210317)

<a id="portable-dspのc-abiでランプをブロック間に引き継ぐ"></a>
## 用 C ABI 跨块保持 Portable DSP 斜坡

ABI 1 预览在调用间保留斜坡状态，并通过 Windows 测试。 `10d798f4`. **命令和标识符** `portable_dsp_c_gain_smoother`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3d610367847dfb83f1dac90d9099b6b55ef5300b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3d610367847dfb83f1dac90d9099b6b55ef5300b/docs/PROGRESS.md#portable-dsp%E3%81%AEc-abi%E3%81%A7%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E9%96%93%E3%81%AB%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90) · [参考](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576440187/job/145850704100)

<a id="portable-dspの処理ブロック幅を変えてもランプのpcmが一致する"></a>
## 比较不同块长的斜坡 PCM

Windows 上同一 Portable DSP 渲染采用不同分块方式时结果一致。 `bffb582b`. **命令和标识符** `sdk/portable-dsp/include/portable_dsp/c_api.h`, `sdk/portable-dsp/src/c_api.cpp`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b044367028db5de17f005fdb8965c2b1b6217c20/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b044367028db5de17f005fdb8965c2b1b6217c20/docs/PROGRESS.md#portable-dsp%E3%81%AE%E5%87%A6%E7%90%86%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E5%B9%85%E3%82%92%E5%A4%89%E3%81%88%E3%81%A6%E3%82%82%E3%83%A9%E3%83%B3%E3%83%97%E3%81%AEpcm%E3%81%8C%E4%B8%80%E8%87%B4%E3%81%99%E3%82%8B) · [参考](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

<a id="portable-dspで線形ランプを処理しmcpで音声を回復する"></a>
## 处理线性斜坡并通过 MCP 恢复音频

Windows 通过独立 Portable DSP 的斜坡处理和 MCP 音频恢复测试。 `5a01c8e2`. **命令和标识符** `GainTimeline`, `GainSmoother`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bffb582b0426505769b7ce56885fa35459fecfeb/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bffb582b0426505769b7ce56885fa35459fecfeb/docs/PROGRESS.md#portable-dsp%E3%81%A7%E7%B7%9A%E5%BD%A2%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%87%A6%E7%90%86%E3%81%97mcp%E3%81%A7%E9%9F%B3%E5%A3%B0%E3%82%92%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [参考](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575336138/job/145847247582)

<a id="独立したportable-dspの試聴音声をmcpで回復する"></a>
## 通过 MCP 恢复独立 Portable DSP 的试听音频

Windows 通过使用 Portable DSP C ABI 的定时试听验证。 `6ebafd1c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5a01c8e211c46bbc69a81eaf19948d827426adad/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5a01c8e211c46bbc69a81eaf19948d827426adad/docs/PROGRESS.md#%E7%8B%AC%E7%AB%8B%E3%81%97%E3%81%9Fportable-dsp%E3%81%AE%E8%A9%A6%E8%81%B4%E9%9F%B3%E5%A3%B0%E3%82%92mcp%E3%81%A7%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

<a id="長い試聴結果をauv3の連続ブロックで生成する"></a>
## 用 AUv3 连续块生成较长试听

连续块验证已编写，macOS 原生运行待确认。 `d093e39d`. **命令和标识符** `examples/sdk/tools-editing/check_timed_audio_mcp.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3b5b4d0b2345bca85797bae8a07c767ef76ca170/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3b5b4d0b2345bca85797bae8a07c767ef76ca170/docs/PROGRESS.md#%E9%95%B7%E3%81%84%E8%A9%A6%E8%81%B4%E7%B5%90%E6%9E%9C%E3%82%92auv3%E3%81%AE%E9%80%A3%E7%B6%9A%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

<a id="レンダー完了後に失われた音声idを照会し直す"></a>
## 渲染后恢复丢失的音频 ID

Windows 客户端在取消 MCP 响应后恢复了已完成渲染的描述信息。 `d8ff842b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d093e39dc04945459b2b7c372e8982000e683810/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d093e39dc04945459b2b7c372e8982000e683810/docs/PROGRESS.md#%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E5%AE%8C%E4%BA%86%E5%BE%8C%E3%81%AB%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E9%9F%B3%E5%A3%B0id%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%97%E7%9B%B4%E3%81%99) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574012118/job/145843094818)

<a id="1件の応答に収まらない試聴pcmを分割取得する"></a>
## 分块读取超过单次响应上限的试听 PCM

Windows 验证了限定会话的分块读取；macOS 原生验证待确认。 `51bef891`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d8ff842bcf2fbdd45ff77234ac8db15be1f9044d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d8ff842bcf2fbdd45ff77234ac8db15be1f9044d/docs/PROGRESS.md#1%E4%BB%B6%E3%81%AE%E5%BF%9C%E7%AD%94%E3%81%AB%E5%8F%8E%E3%81%BE%E3%82%89%E3%81%AA%E3%81%84%E8%A9%A6%E8%81%B4pcm%E3%82%92%E5%88%86%E5%89%B2%E5%8F%96%E5%BE%97%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47573698804/job/145842095672)

<a id="外部クライアントが時間指定操作の応答を検証できるようにする"></a>
## 验证定时操作的响应模式

外部客户端对照公开模式验证了 Windows 原生适配器的响应。 `ee11b3df`. **命令和标识符** `describe`, `tools/list`, `examples/sdk/tools-editing/parameter_pipe.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d46102480f33168b3a626cf9dbc6e472d60f51a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d46102480f33168b3a626cf9dbc6e472d60f51a/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%99%82%E9%96%93%E6%8C%87%E5%AE%9A%E6%93%8D%E4%BD%9C%E3%81%AE%E5%BF%9C%E7%AD%94%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572949960/job/145839732615)

<a id="mcpのレンダー応答からpcmの並び順を読めるようにする"></a>
## 从 MCP 渲染响应读取 PCM 排列方式

Windows 验证了明确的音频元数据；当时 AUv3 原生用例待确认。 `f9b00639`. **命令和标识符** `audioFormat`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ee11b3dfd2994f4f62e72992b1daa1bd069665a2/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ee11b3dfd2994f4f62e72992b1daa1bd069665a2/docs/PROGRESS.md#mcp%E3%81%AE%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E5%BF%9C%E7%AD%94%E3%81%8B%E3%82%89pcm%E3%81%AE%E4%B8%A6%E3%81%B3%E9%A0%86%E3%82%92%E8%AA%AD%E3%82%81%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

<a id="vst3clapのステップを別プロセスのmcpからレンダーする"></a>
## 通过另一进程的 MCP 渲染 VST3、CLAP 阶跃

原生 VST3 和 CLAP 适配器通过 MCP 客户端的阶跃渲染测试。 `0f2adc94`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9b006394efbd273a61f726985226dec6a100cd1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9b006394efbd273a61f726985226dec6a100cd1/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AEmcp%E3%81%8B%E3%82%89%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E6%99%82%E5%88%BB%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B%E6%93%8D%E4%BD%9C%E3%81%AE%E5%85%AC%E9%96%8B)

<a id="vst3clapのステップを同じ時間指定契約で再生する"></a>
## 用同一定时约定播放 VST3、CLAP 阶跃

Windows 验证了共同定时约定及仅限当前连接的授权。 `29a28c8c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0f2adc945a59022900c44309f5be16a928d19165/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0f2adc945a59022900c44309f5be16a928d19165/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%82%92%E5%90%8C%E3%81%98%E6%99%82%E9%96%93%E6%8C%87%E5%AE%9A%E5%A5%91%E7%B4%84%E3%81%A7%E5%86%8D%E7%94%9F%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_native_automation.py)

<a id="照会したブロックを別プロセスから一度だけレンダーする"></a>
## 从另一进程将已查询块渲染一次

本地管道和 MCP 已实现单次渲染，macOS 验证待确认。 `a8738030`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/29a28c8cd7b197cfc83e26c94c1375d966d3d13a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/29a28c8cd7b197cfc83e26c94c1375d966d3d13a/docs/PROGRESS.md#%E7%85%A7%E4%BC%9A%E3%81%97%E3%81%9F%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E4%B8%80%E5%BA%A6%E3%81%A0%E3%81%91%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385)

<a id="外部のローカルクライアントが時刻指定の許可を照会する"></a>
## 从外部本地客户端查询定时权限

管道和 MCP 客户端验证了限定范围的发现；当时 macOS 原生定时验证待确认。 `09c11d4e`. **命令和标识符** `read-timed-offer`, `ostf_read_timed_offer`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a8738030535e2481fe13ceb6f0fb867f94924e77/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a8738030535e2481fe13ceb6f0fb867f94924e77/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%81%AE%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%81%AE%E8%A8%B1%E5%8F%AF%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263)

<a id="前のブロックから続くランプの途中に新しい操作を予約しない"></a>
## 在跨块斜坡结束前拒绝新预定

已编写跨块预定测试，待 macOS AUv3 运行。 `f5d00d3e`. **命令和标识符** `describe`, `examples/sdk/tools-editing/parameter_pipe.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/069c7cd724ffad69e7d4fce9fe84c8602a854c69/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/069c7cd724ffad69e7d4fce9fe84c8602a854c69/docs/PROGRESS.md#%E5%89%8D%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%8B%E3%82%89%E7%B6%9A%E3%81%8F%E3%83%A9%E3%83%B3%E3%83%97%E3%81%AE%E9%80%94%E4%B8%AD%E3%81%AB%E6%96%B0%E3%81%97%E3%81%84%E6%93%8D%E4%BD%9C%E3%82%92%E4%BA%88%E7%B4%84%E3%81%97%E3%81%AA%E3%81%84) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

<a id="確認中に取り消したランプ権限でレンダーを開始しない"></a>
## 确认时撤销斜坡权限便不开始渲染

模拟验证确认期间撤销权限会阻止向处理器发送操作。 `5ab84e84`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f5d00d3e5c6f3de474e392e05305618c25c13190/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f5d00d3e5c6f3de474e392e05305618c25c13190/docs/PROGRESS.md#%E7%A2%BA%E8%AA%8D%E4%B8%AD%E3%81%AB%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%9F%E3%83%A9%E3%83%B3%E3%83%97%E6%A8%A9%E9%99%90%E3%81%A7%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%82%92%E9%96%8B%E5%A7%8B%E3%81%97%E3%81%AA%E3%81%84) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465)

<a id="共通提案でオフラインの線形ランプを許可する"></a>
## 在共同提案中支持离线线性斜坡

共同草案操作已实现，macOS 原生验证待确认。 `767afabb`. **命令和标识符** `ramp-typed-plugin-parameter`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5ab84e8488670517127005d266cbb3c11c1d6a74/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5ab84e8488670517127005d266cbb3c11c1d6a74/docs/PROGRESS.md#%E5%85%B1%E9%80%9A%E6%8F%90%E6%A1%88%E3%81%A7%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E3%81%AE%E7%B7%9A%E5%BD%A2%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E8%A8%B1%E5%8F%AF%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450)

<a id="同じauv3ブロックにテンポ変更前後のランプを予約する"></a>
## 在一个 AUv3 块内安排变速前后的斜坡

本地测试验证了块内在速度变化点分割斜坡。 `e9e397a3`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/94bd43433c96904582c36d6ae288f8a3af90d9b7/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/94bd43433c96904582c36d6ae288f8a3af90d9b7/docs/PROGRESS.md#%E5%90%8C%E3%81%98auv3%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AB%E3%83%86%E3%83%B3%E3%83%9D%E5%A4%89%E6%9B%B4%E5%89%8D%E5%BE%8C%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E4%BA%88%E7%B4%84%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

<a id="テンポ変更をまたぐ線形ゲインをauv3で再生する"></a>
## 在 AUv3 播放跨速度变化的线性增益

本地验证按速度划分区段后原生斜坡的结果。 `3a06a1ed`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1948ee4065ae0af6dbb6989abfb90cb99f6e039/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1948ee4065ae0af6dbb6989abfb90cb99f6e039/docs/PROGRESS.md#%E3%83%86%E3%83%B3%E3%83%9D%E5%A4%89%E6%9B%B4%E3%82%92%E3%81%BE%E3%81%9F%E3%81%90%E7%B7%9A%E5%BD%A2%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92auv3%E3%81%A7%E5%86%8D%E7%94%9F%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873)

<a id="ostfpの線形ゲイン区間をauv3のランプへ渡す"></a>
## 将 OSTFP 的线性增益区段传给 AUv3

示例在本地将已保存线性自动化作为 AUv3 斜坡播放。 `615a9aa1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1e190696226003beef3aa263b4e6856a2a69904/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1e190696226003beef3aa263b4e6856a2a69904/docs/PROGRESS.md#ostfp%E3%81%AE%E7%B7%9A%E5%BD%A2%E3%82%B2%E3%82%A4%E3%83%B3%E5%8C%BA%E9%96%93%E3%82%92auv3%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%81%B8%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567939033/job/145823880694)

<a id="auv3のゲインランプを2つのブロックで試す"></a>
## 在两个 AUv3 块中测试增益斜坡

已实现跨两个块边界的原生斜坡测试。 `e9ea49fc`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fd7fb705974b069f33d6aa8b21675498bdc7434e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fd7fb705974b069f33d6aa8b21675498bdc7434e/docs/PROGRESS.md#auv3%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E3%83%A9%E3%83%B3%E3%83%97%E3%82%922%E3%81%A4%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E8%A9%A6%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727) · [参考](https://developer.apple.com/documentation/audiotoolbox/auscheduleparameterblock)

<a id="auv3のブロック境界と丸め後の衝突を検証する"></a>
## 验证 AUv3 的块边界和舍入碰撞

本地测试验证块边界，并拒绝舍入后落在同一位置的两个点。 `153c25a8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/50f037d71bc5a3f35d35fad7f0cb942c172436b0/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/50f037d71bc5a3f35d35fad7f0cb942c172436b0/docs/PROGRESS.md#auv3%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E5%A2%83%E7%95%8C%E3%81%A8%E4%B8%B8%E3%82%81%E5%BE%8C%E3%81%AE%E8%A1%9D%E7%AA%81%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

<a id="auv3の時刻指定を連続する2ブロックで検証する"></a>
## 在两个连续 AUv3 块中核对定时和读回

连续块和参数读回的本地测试通过。 `909ca56a`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/de969d413eacce20d7f045943f9a3f975c441fff/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/de969d413eacce20d7f045943f9a3f975c441fff/docs/PROGRESS.md#auv3%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E9%80%A3%E7%B6%9A%E3%81%99%E3%82%8B2%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317)

<a id="auv3の1ブロックに時刻指定の2点を渡す"></a>
## 向一个 AUv3 块提交两个定时点

同一块内两个定时变更的本地验证通过。 `aee09379`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d782465a6fbe8c69c0f01ff1f9ed90484e73de5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d782465a6fbe8c69c0f01ff1f9ed90484e73de5/docs/PROGRESS.md#auv3%E3%81%AE1%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AB%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%81%AE2%E7%82%B9%E3%82%92%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105)

<a id="typescript-sdkの時刻指定提案をauv3に渡す"></a>
## 将 TypeScript 定时提案传给 AUv3

本地用例验证了 TypeScript SDK 提案在 AUv3 流程中的处理。 `b850def1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/46f5e0878bf7a6fce0709a472f3527217529d780/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/46f5e0878bf7a6fce0709a472f3527217529d780/docs/PROGRESS.md#typescript-sdk%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E6%8F%90%E6%A1%88%E3%82%92auv3%E3%81%AB%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565253237/job/145815430212)

<a id="auv3の時刻指定をホストが発行したブロックへ限定する"></a>
## 将 AUv3 定时操作限制在宿主签发的块内

本地模拟验证离线阶跃只能在协商的块内使用。 `f212378e`. **命令和标识符** `automate-typed-plugin-parameter`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9dc791c73f760073afb8d791d8824e740a0d272/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9dc791c73f760073afb8d791d8824e740a0d272/docs/PROGRESS.md#auv3%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%99%BA%E8%A1%8C%E3%81%97%E3%81%9F%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%B8%E9%99%90%E5%AE%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564884233/job/145814269214)

<a id="auv3試験用ユニットでサンプル位置を指定する"></a>
## 在 AUv3 测试单元指定样本位置

已核对从项目包计算出的样本位置；原生播放待确认。 `1256bdd3`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f4173496d18600ce95295c1ea4306f11a8b98ecf/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f4173496d18600ce95295c1ea4306f11a8b98ecf/docs/PROGRESS.md#auv3%E8%A9%A6%E9%A8%93%E7%94%A8%E3%83%A6%E3%83%8B%E3%83%83%E3%83%88%E3%81%A7%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E4%BD%8D%E7%BD%AE%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564420518/job/145812821276) · [参考](https://developer.apple.com/documentation/audiotoolbox/aueventsampletime)

<a id="auv3のmcp確定結果を接続権限で制限する"></a>
## 按 MCP 连接权限限制 AUv3 提交结果

验证了撤销访问权和重新打开项目时的新连接范围。 `db4f38a1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/8efaecc0558fb4a14bc4c9bb4194eba956a964fd/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/8efaecc0558fb4a14bc4c9bb4194eba956a964fd/docs/PROGRESS.md#auv3%E3%81%AEmcp%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E6%8E%A5%E7%B6%9A%E6%A8%A9%E9%99%90%E3%81%A7%E5%88%B6%E9%99%90%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

<a id="外部mcpクライアントからauv3の確定結果を読み直す"></a>
## 通过外部 MCP 客户端重查 AUv3 提交结果

本地模拟在取消保存响应后，成功恢复已提交的结果。 `f5e05efd`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c490654c9e9c979a550299c5cc80443a3470c94f/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c490654c9e9c979a550299c5cc80443a3470c94f/docs/PROGRESS.md#%E5%A4%96%E9%83%A8mcp%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8B%E3%82%89auv3%E3%81%AE%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E8%AA%AD%E3%81%BF%E7%9B%B4%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563661073/job/145810443670)

<a id="auv3のsqlite確定後に応答が失われた場合を検証する"></a>
## SQLite 提交后丢失响应时恢复 AUv3 结果

本地测试在持久提交后恢复回执，没有再次产生编辑效果。 `b73f7702`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9207961e0146b677e2ccc8433607d499f7f6bdae/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9207961e0146b677e2ccc8433607d499f7f6bdae/docs/PROGRESS.md#auv3%E3%81%AEsqlite%E7%A2%BA%E5%AE%9A%E5%BE%8C%E3%81%AB%E5%BF%9C%E7%AD%94%E3%81%8C%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E5%A0%B4%E5%90%88%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

<a id="auv3のapplyとundoを確定前に中断する"></a>
## 提交前中断 AUv3 的 Apply 与 Undo

验证了保存前取消及随后的重试。 `74f65d06`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6e82dcd133a8a849391935512cb4b24271d34e63/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6e82dcd133a8a849391935512cb4b24271d34e63/docs/PROGRESS.md#auv3%E3%81%AEapply%E3%81%A8undo%E3%82%92%E7%A2%BA%E5%AE%9A%E5%89%8D%E3%81%AB%E4%B8%AD%E6%96%AD%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563000763/job/145808336589)

<a id="auv3の保存とundoをsqliteで照合する"></a>
## 用 SQLite 核对 AUv3 保存和 Undo

验证比较了 DELETE 和 WAL 模式下的保存、恢复和 Undo 后的项目字节。 `dc6a996c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/59d9d56bf2ed31082886e3cb3e7afaf62952d249/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/59d9d56bf2ed31082886e3cb3e7afaf62952d249/docs/PROGRESS.md#auv3%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92sqlite%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562598306/job/145807082618)

<a id="ostfpのau状態素材を両sdkで差し替える"></a>
## 用两个 SDK 替换 OSTFP 的 AU 状态素材

两个 SDK 替换单个 AU 设备的保存状态时产生了相同结果。 `0fe73d14`. **命令和标识符** `au`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3963e4380ec27f2c13602d2cab60cb0ba76b6cec/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3963e4380ec27f2c13602d2cab60cb0ba76b6cec/docs/PROGRESS.md#ostfp%E3%81%AEau%E7%8A%B6%E6%85%8B%E7%B4%A0%E6%9D%90%E3%82%92%E4%B8%A1sdk%E3%81%A7%E5%B7%AE%E3%81%97%E6%9B%BF%E3%81%88%E3%82%8B) · [参考](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

<a id="auv3固有のドキュメント状態を別プロセスで復元する"></a>
## 在另一进程恢复 AUv3 文档状态

已准备在 macOS 新进程中重放原生文档状态。 `c2cc4224`. **命令和标识符** `fullStateForDocument`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/050ad8708081db49bf14677988faf08cef564197/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/050ad8708081db49bf14677988faf08cef564197/docs/PROGRESS.md#auv3%E5%9B%BA%E6%9C%89%E3%81%AE%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%8A%B6%E6%85%8B%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%A7%E5%BE%A9%E5%85%83%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211) · [参考](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/fullstatefordocument)

<a id="auv3の開始ゲインをostfpに保存して読み戻す"></a>
## 在 OSTFP 保存并读回 AUv3 初始增益

存有起始增益的项目包已通过检查；当时原生重放待确认。 `737635fe`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a265bd62816cde1330f313f85c67d29143d1a51d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a265bd62816cde1330f313f85c67d29143d1a51d/docs/PROGRESS.md#auv3%E3%81%AE%E9%96%8B%E5%A7%8B%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E3%81%A6%E8%AA%AD%E3%81%BF%E6%88%BB%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

<a id="auv3の編集とundoをオフライン音声で照合する"></a>
## 用离线音频核对 AUv3 编辑和 Undo

已编写 macOS 离线音频重放，用于核对编辑及撤销后的恢复。 `d7f958c1`. **命令和标识符** `[0.375, -0.1875, 0.09375, -0.375]`, `[0.125, -0.0625, 0.03125, -0.125]`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7b513f0f66ee342f217b15b36ae64e21a1de10ff/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7b513f0f66ee342f217b15b36ae64e21a1de10ff/docs/PROGRESS.md#auv3%E3%81%AE%E7%B7%A8%E9%9B%86%E3%81%A8undo%E3%82%92%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E9%9F%B3%E5%A3%B0%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374) · [参考](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/renderblock)

<a id="同一のauv3を2個開いたときの編集先を検証する"></a>
## 核对两个相同 AUv3 实例中的编辑目标

本地测试确保编辑只作用于标识指定的实例。 `b69c36c5`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21b28f9088217a9255f0f488463f79231873d0b1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21b28f9088217a9255f0f488463f79231873d0b1/docs/PROGRESS.md#%E5%90%8C%E4%B8%80%E3%81%AEauv3%E3%82%922%E5%80%8B%E9%96%8B%E3%81%84%E3%81%9F%E3%81%A8%E3%81%8D%E3%81%AE%E7%B7%A8%E9%9B%86%E5%85%88%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560670324/job/145800942206)

<a id="typescript-sdkの編集提案をauv3へ渡す"></a>
## 将 TypeScript SDK 编辑提案传给 AUv3

先在本地验证 TypeScript 提案，再安排原生 AUv3 检查。 `2e946df1`. **命令和标识符** `9007199254740993`, `1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/82b2813ad1305159eb63df6e0e00f2414719177b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/82b2813ad1305159eb63df6e0e00f2414719177b/docs/PROGRESS.md#typescript-sdk%E3%81%AE%E7%B7%A8%E9%9B%86%E6%8F%90%E6%A1%88%E3%82%92auv3%E3%81%B8%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

<a id="auv3のパラメーターツリーを共通カタログに接続する"></a>
## 将 AUv3 参数树接入共同目录

已准备进程内参数树测试，macOS 验证待确认。 `8aa3f99e`. **命令和标识符** `9007199254740993`, `1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4dc4a61defc2f242f1310d968db94df337d58581/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4dc4a61defc2f242f1310d968db94df337d58581/docs/PROGRESS.md#auv3%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E3%83%84%E3%83%AA%E3%83%BC%E3%82%92%E5%85%B1%E9%80%9A%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0%E3%81%AB%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560092243/job/145799127402)

<a id="auゲインの即時変更と時刻指定を区別する"></a>
## 区分 AU 即时增益和定时操作

本地验证接受即时变更，并拒绝未声明支持的定时操作。 `41e16d4b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fa321eed6b0291dc4ce29c3dee0038a74ecb17be/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fa321eed6b0291dc4ce29c3dee0038a74ecb17be/docs/PROGRESS.md#au%E3%82%B2%E3%82%A4%E3%83%B3%E3%81%AE%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%81%A8%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E5%8C%BA%E5%88%A5%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559643775/job/145797702785)

<a id="audio-unitのゲインが落ち着く位置を測る"></a>
## 测量 Audio Unit 增益稳定的位置

扩展了增益稳定性测量，等待原生执行及结果。 `542bfb15`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/558a2b5194dfc53e504d23c8429d3689f1b4b5b6/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/558a2b5194dfc53e504d23c8429d3689f1b4b5b6/docs/PROGRESS.md#audio-unit%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E3%81%8C%E8%90%BD%E3%81%A1%E7%9D%80%E3%81%8F%E4%BD%8D%E7%BD%AE%E3%82%92%E6%B8%AC%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

<a id="ostfpの曲中ゲインをaudio-unitのサンプル位置へ渡す"></a>
## 将 OSTFP 曲中增益传给 Audio Unit 的样本位置

已核对保存位置到样本帧的转换；原生音频待确认。 `a4d4214e`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/15cd75bd3704a06df1953842ee99ac28544932d1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/15cd75bd3704a06df1953842ee99ac28544932d1/docs/PROGRESS.md#ostfp%E3%81%AE%E6%9B%B2%E4%B8%AD%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92audio-unit%E3%81%AE%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E4%BD%8D%E7%BD%AE%E3%81%B8%E6%B8%A1%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

<a id="auの開始ゲインをostfpで保持する"></a>
## 在 OSTFP 保留 AU 初始增益

项目包保存和重新打开已验证；原生播放测试待确认。 `f459f625`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dfef1c298db2efc201d229dedad0e922f04b97a6/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dfef1c298db2efc201d229dedad0e922f04b97a6/docs/PROGRESS.md#au%E3%81%AE%E9%96%8B%E5%A7%8B%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92ostfp%E3%81%A7%E4%BF%9D%E6%8C%81%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

<a id="macosのaudio-unitでオフライン出力を照合する"></a>
## 核对 macOS Audio Unit 离线输出

已为 macOS CI 编写离线音频的验证流程。 `e7ed6fe5`. **命令和标识符** `[0.5, -0.25, 0.125, -0.5]`, `[0.125, -0.0625, 0.03125, -0.125]`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3aedb1e6a816e7b1187f4b4547523c23d489be03/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3aedb1e6a816e7b1187f4b4547523c23d489be03/docs/PROGRESS.md#macos%E3%81%AEaudio-unit%E3%81%A7%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E5%87%BA%E5%8A%9B%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

<a id="macosのaudio-unitを共通操作で検証する"></a>
## 用共同操作验证 macOS Audio Unit

AudioToolbox 参考宿主已准备好在 CI 运行原生试验。 `4e6c63e2`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/55c5407e3550c676955c1ca426307004388775a9/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/55c5407e3550c676955c1ca426307004388775a9/docs/PROGRESS.md#macos%E3%81%AEaudio-unit%E3%82%92%E5%85%B1%E9%80%9A%E6%93%8D%E4%BD%9C%E3%81%A7%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557529637/job/145791075705)

<a id="返信を失ったundoの確定結果を照会する"></a>
## 查询响应丢失后已提交的 Undo 结果

查询恢复了 SQLite 提交后的 Undo；保存前取消的 Undo 不产生回执。 `bded839d`. **命令和标识符** `requestId`, `projectRevision`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4e6c63e2a5ae0c0f64625a778d227f83d2ffc768/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4e6c63e2a5ae0c0f64625a778d227f83d2ffc768/docs/PROGRESS.md#%E8%BF%94%E4%BF%A1%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%9Fundo%E3%81%AE%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpからostfpに保存し取り消しとundoを照合する"></a>
## 经 MCP 保存 OSTFP 并核对取消与 Undo

核对了在 SQLite 提交边界之前和之后取消的效果。 `a1f44a88`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bded839d8d04e7c106540db9801461f8a89ccad8/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bded839d8d04e7c106540db9801461f8a89ccad8/docs/PROGRESS.md#mcp%E3%81%8B%E3%82%89ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpの操作をホスト指定の制御スレッドで実行する"></a>
## 在宿主指定的控制线程执行 MCP 操作

生命周期测试验证宿主保有对执行线程的控制。 `c2948f47`. **命令和标识符** `run_on_host(operation, is_cancelled)`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a1f44a888843ec72a17481daff8355a146cfc0bf/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a1f44a888843ec72a17481daff8355a146cfc0bf/docs/PROGRESS.md#mcp%E3%81%AE%E6%93%8D%E4%BD%9C%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E6%8C%87%E5%AE%9A%E3%81%AE%E5%88%B6%E5%BE%A1%E3%82%B9%E3%83%AC%E3%83%83%E3%83%89%E3%81%A7%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpの取り消しと重複要求を照合する"></a>
## 核对 MCP 取消和重复请求

验证了 MCP 标准输入输出中的回执连续性及原生写入取消。 `0e8a8899`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c2948f47c4428375cf34a7aab8c835763ec646a3/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c2948f47c4428375cf34a7aab8c835763ec646a3/docs/PROGRESS.md#mcp%E3%81%AE%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%A8%E9%87%8D%E8%A4%87%E8%A6%81%E6%B1%82%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpからvst3clapの共通操作を試す"></a>
## 通过 MCP 测试 VST3、CLAP 的共同操作

Windows 使用原生 VST3 和 CLAP 测试了可选 MCP 标准输入输出服务。 `4a80eb5a`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0e8a88992b47638a9aae54937dc07ac12eff18da/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0e8a88992b47638a9aae54937dc07ac12eff18da/docs/PROGRESS.md#mcp%E3%81%8B%E3%82%89vst3clap%E3%81%AE%E5%85%B1%E9%80%9A%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="別プロセスのクライアントが操作と入力を発見する"></a>
## 从独立进程发现操作和输入

Python 和 Node.js 客户端在调用前发现了机器可读的方法。 `04671dc7`. **命令和标识符** `describe`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4a80eb5a4712b57b17a2c55e238cc2359d3f97b1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4a80eb5a4712b57b17a2c55e238cc2359d3f97b1/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AE%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%93%8D%E4%BD%9C%E3%81%A8%E5%85%A5%E5%8A%9B%E3%82%92%E7%99%BA%E8%A6%8B%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="nodejsから同じvst3clapセッションを操作する"></a>
## 从 Node.js 控制同一个 VST3、CLAP 会话

Node.js 和 Python 在同一 Windows 原生会话中完成验证。 `af5faf0b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/04671dc76ac7c812b6ee199ebc27c5adaceb0a73/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/04671dc76ac7c812b6ee199ebc27c5adaceb0a73/docs/PROGRESS.md#nodejs%E3%81%8B%E3%82%89%E5%90%8C%E3%81%98vst3clap%E3%82%BB%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="別プロセスから共通のプラグイン操作を試す"></a>
## 从独立进程测试通用插件操作

独立的本地 Python 进程控制了 Windows 原生宿主中的 VST3 和 CLAP。 `9b409bc2`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/af5faf0b296e77fdc5ee184ae0783dd0f9d682c4/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/af5faf0b296e77fdc5ee184ae0783dd0f9d682c4/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="応答が失われたパラメーター変更を照会する"></a>
## 查询响应丢失的参数变更

只读查询恢复 Apply 回执，没有再次写入。 `852643d8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b409bc2bc2c45858bfb8320acbe86e7846ecc10/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b409bc2bc2c45858bfb8320acbe86e7846ecc10/docs/PROGRESS.md#%E5%BF%9C%E7%AD%94%E3%81%8C%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E5%A4%89%E6%9B%B4%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="ホストが確認する共通のパラメーター操作を試す"></a>
## 测试由宿主确认的共同参数操作

本地客户端在 Windows 原生两种格式上通过宿主确认流程。 `e6f28d6f`. **命令和标识符** `ReferenceParameterClient`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/852643d82eba0bf016e9e0f19ec6560cdfe958ea/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/852643d82eba0bf016e9e0f19ec6560cdfe958ea/docs/PROGRESS.md#%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="vst3clapのオートメーションと保存レーンを照合する"></a>
## 核对 VST3、CLAP 自动化与保存轨道

验证了 Windows 原生操作与四种语言的指南内容。 `d360e7aa`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e6f28d6f1a3ed419851d0ed34652de6a38876024/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e6f28d6f1a3ed419851d0ed34652de6a38876024/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%AA%E3%83%BC%E3%83%88%E3%83%A1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A8%E4%BF%9D%E5%AD%98%E3%83%AC%E3%83%BC%E3%83%B3%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="vst3clapの真偽値と選択肢を照合する"></a>
## 核对 VST3、CLAP 的布尔值和选项

在 Windows 复核两种格式的布尔控制和选项，并核对指南。 `fda20353`. **命令和标识符** `examples/sdk/tools-editing/check_native_switch.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d360e7aa53833b1ca2488879307f8c5dc4978126/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d360e7aa53833b1ca2488879307f8c5dc4978126/docs/PROGRESS.md#vst3clap%E3%81%AE%E7%9C%9F%E5%81%BD%E5%80%A4%E3%81%A8%E9%81%B8%E6%8A%9E%E8%82%A2%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="ostfpに保存した実プラグイン状態の復元を照合する"></a>
## 核对从 OSTFP 恢复原生插件状态

验证了原生状态的重新打开、替换和竞争写入时的拒绝。 `69cc2739`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fda20353796fd69438276493ce2401cac53c96a5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fda20353796fd69438276493ce2401cac53c96a5/docs/PROGRESS.md#ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E3%81%9F%E5%AE%9F%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E7%8A%B6%E6%85%8B%E3%81%AE%E5%BE%A9%E5%85%83%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

<a id="clapとvst3の値メタデータ通知を照合する"></a>
## 核对 CLAP 与 VST3 的数值和元数据通知

原生通知和各设备独立目录查询都通过验证。 `66c7650e`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/69cc27390f9bc69addf650bf3ba34209502f48bb/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/69cc27390f9bc69addf650bf3ba34209502f48bb/docs/PROGRESS.md#clap%E3%81%A8vst3%E3%81%AE%E5%80%A4%E3%83%A1%E3%82%BF%E3%83%87%E3%83%BC%E3%82%BF%E9%80%9A%E7%9F%A5%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#clap-value-rescan)

<a id="最初のパラメーター編集とvst3clapの共通クライアントを照合する"></a>
## 核对首次参数编辑与 VST3、CLAP 共同客户端

首次编辑及两种格式的共同客户端流程通过。 `2fcf7e69`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/66c7650ec53f9ad4dd2956e8e9a2db2a443365a3/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/66c7650ec53f9ad4dd2956e8e9a2db2a443365a3/docs/PROGRESS.md#%E6%9C%80%E5%88%9D%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E7%B7%A8%E9%9B%86%E3%81%A8vst3clap%E3%81%AE%E5%85%B1%E9%80%9A%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="型付きカタログと提案の事前照合を再検証する"></a>
## 复核带类型目录和提案预检

再次验证目录以及应用原生变更前的预检。 `0c7e8a39`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fcf7e691dd661d3614fc4a0d36fef4da3244b8b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fcf7e691dd661d3614fc4a0d36fef4da3244b8b/docs/PROGRESS.md#%E5%9E%8B%E4%BB%98%E3%81%8D%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0%E3%81%A8%E6%8F%90%E6%A1%88%E3%81%AE%E4%BA%8B%E5%89%8D%E7%85%A7%E5%90%88%E3%82%92%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="第三者daw用の検証コマンドを参照ホストで試す"></a>
## 在参考宿主试验第三方 DAW 的验证命令

验证了参考适配器调用方式及其返回的证据。 `a52fbec8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0c7e8a398c114a4b871eb7a72e2c1d3d0800bfe7/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0c7e8a398c114a4b871eb7a72e2c1d3d0800bfe7/docs/PROGRESS.md#%E7%AC%AC%E4%B8%89%E8%80%85daw%E7%94%A8%E3%81%AE%E6%A4%9C%E8%A8%BC%E3%82%B3%E3%83%9E%E3%83%B3%E3%83%89%E3%82%92%E5%8F%82%E7%85%A7%E3%83%9B%E3%82%B9%E3%83%88%E3%81%A7%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

<a id="walの保存再試行と同じ操作idの競合を確認する"></a>
## 核对 WAL 保存重试和重复操作 ID 冲突

验证了原生重试、精确 Undo 以及相同 ID 下不兼容操作的拒绝。 `cd8d579a`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a52fbec80b46eed538646f9ff2540a1fd3d0ea1b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a52fbec80b46eed538646f9ff2540a1fd3d0ea1b/docs/PROGRESS.md#wal%E3%81%AE%E4%BF%9D%E5%AD%98%E5%86%8D%E8%A9%A6%E8%A1%8C%E3%81%A8%E5%90%8C%E3%81%98%E6%93%8D%E4%BD%9Cid%E3%81%AE%E7%AB%B6%E5%90%88%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#recover-a-wal-save-after-rollback-and-retry)

<a id="walの通知順序とproject-syncの権限切り替えを説明する"></a>
## 说明 WAL 通知顺序和 Project Sync 权限切换

各语言版补充了通知顺序和授权范围切换。 `b0302caa`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/cd8d579a8fa9ea775b657c9273175eaec0ed068e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/cd8d579a8fa9ea775b657c9273175eaec0ed068e/docs/PROGRESS.md#wal%E3%81%AE%E9%80%9A%E7%9F%A5%E9%A0%86%E5%BA%8F%E3%81%A8project-sync%E3%81%AE%E6%A8%A9%E9%99%90%E5%88%87%E3%82%8A%E6%9B%BF%E3%81%88%E3%82%92%E8%AA%AC%E6%98%8E%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [参考](../examples/sdk/tools-editing/README.md#apply-an-edit-after-changing-project-sync-grants)

<a id="保存応答の回収とsqliteの読み取りを照合する"></a>
## 核对保存回执恢复和 SQLite 读取

验证了保存回执恢复及另一 SQLite 连接中的修订可见性。 `1cebf608`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b0302caa60897640ab58bdbccf49f24d57fbb867/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b0302caa60897640ab58bdbccf49f24d57fbb867/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E5%BF%9C%E7%AD%94%E3%81%AE%E5%9B%9E%E5%8F%8E%E3%81%A8sqlite%E3%81%AE%E8%AA%AD%E3%81%BF%E5%8F%96%E3%82%8A%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [参考](../examples/sdk/tools-editing/README.md#verify-sqlite-save-and-read-isolation)

<a id="vst3のundo後の通知と別プロセスからの再読込を確認する"></a>
## 核对 VST3 撤销通知及另一进程的重新打开

验证了 Undo、Redo 后延迟通知和另一进程重新打开。 `758197d4`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1cebf6084f833bc025885f310e0f987caad9e683/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1cebf6084f833bc025885f310e0f987caad9e683/docs/PROGRESS.md#vst3%E3%81%AEundo%E5%BE%8C%E3%81%AE%E9%80%9A%E7%9F%A5%E3%81%A8%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E3%81%AE%E5%86%8D%E8%AA%AD%E8%BE%BC%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo) · [参考](../examples/sdk/tools-editing/README.md#open-the-saved-velocity-edit-in-a-new-process)

<a id="実vst3で保存再読込購読権限を照合する"></a>
## 用原生 VST3 核对保存、重新打开和订阅权限

验证了含 Score 和音频的已保存项目重放，并核对指南链接。 `e54a18f9`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/758197d46a3a9912130b8761f2511b7e1891607f/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/758197d46a3a9912130b8761f2511b7e1891607f/docs/PROGRESS.md#%E5%AE%9Fvst3%E3%81%A7%E4%BF%9D%E5%AD%98%E5%86%8D%E8%AA%AD%E8%BE%BC%E8%B3%BC%E8%AA%AD%E6%A8%A9%E9%99%90%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="スコア編集の両sdk比較と背景和声の同期を確認する"></a>
## 比较两个 SDK 的 Score 编辑和后台和声同步

验证了可移植与原生 Score 编辑，以及后台和声更新。 `f1e96e3b`. **命令和标识符** `lite.note.2.1`, `sync.scale`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e54a18f935ba7c8103808ff42bf10c778353f953/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e54a18f935ba7c8103808ff42bf10c778353f953/docs/PROGRESS.md#%E3%82%B9%E3%82%B3%E3%82%A2%E7%B7%A8%E9%9B%86%E3%81%AE%E4%B8%A1sdk%E6%AF%94%E8%BC%83%E3%81%A8%E8%83%8C%E6%99%AF%E5%92%8C%E5%A3%B0%E3%81%AE%E5%90%8C%E6%9C%9F%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="vst3の保存編集提案とproject-syncを一度に検証する"></a>
## 联合验证 VST3 保存提案和 Project Sync

联合测试同时核对原生保存编辑提案和 Project Sync。 `710ca34b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f1e96e3bee33228e870e24dd41cf23e07162a202/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f1e96e3bee33228e870e24dd41cf23e07162a202/docs/PROGRESS.md#vst3%E3%81%AE%E4%BF%9D%E5%AD%98%E7%B7%A8%E9%9B%86%E6%8F%90%E6%A1%88%E3%81%A8project-sync%E3%82%92%E4%B8%80%E5%BA%A6%E3%81%AB%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="保存済みオートメーション点の変更挿入削除を4言語で照合する"></a>
## 以四种语言核对保存自动化点的修改、插入和删除

更新四种语言的指南，并重放三种改动的原生测试。 `eb04c623`. **命令和标识符** `OSTF_VST3_AUTOMATION_FIXTURE`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/710ca34b68e73b36754b827d364f54844a9f7737/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/710ca34b68e73b36754b827d364f54844a9f7737/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%82%AA%E3%83%BC%E3%83%88%E3%83%A1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%82%B9%E3%81%AE%E5%A4%89%E6%9B%B4%E6%8C%BF%E5%85%A5%E5%89%8A%E9%99%A4%E3%82%924%E8%A8%80%E8%AA%9E%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="型付きパラメーターの保存undoと再読込の手順を再生成する"></a>
## 重新生成带类型参数的保存、Undo 和重新打开流程

重新生成带类型保存、共享 OSTFP 检查点和从外部重新打开的章节。 `99aa1b89`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/eb04c623ffc8093384b161434d3bb1169a7fbd9a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/eb04c623ffc8093384b161434d3bb1169a7fbd9a/docs/PROGRESS.md#%E5%9E%8B%E4%BB%98%E3%81%8D%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E3%81%AE%E4%BF%9D%E5%AD%98undo%E3%81%A8%E5%86%8D%E8%AA%AD%E8%BE%BC%E3%81%AE%E6%89%8B%E9%A0%86%E3%82%92%E5%86%8D%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="外部dawの同期記録の書き方を翻訳データに登録する"></a>
## 补齐外部 DAW 同步记录流程的译文

核对了面向外部 DAW 的同步捕获说明能以四种语言重新生成。 `b1999626`. **命令和标识符** `tools/reader_text.json`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/99aa1b8959eb554b3ce7c0566270de1bb7783be5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/99aa1b8959eb554b3ce7c0566270de1bb7783be5/docs/PROGRESS.md#%E5%A4%96%E9%83%A8daw%E3%81%AE%E5%90%8C%E6%9C%9F%E8%A8%98%E9%8C%B2%E3%81%AE%E6%9B%B8%E3%81%8D%E6%96%B9%E3%82%92%E7%BF%BB%E8%A8%B3%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AB%E7%99%BB%E9%8C%B2%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="ostf-toolsの保存と外部dawの同期手順を4言語でそろえる"></a>
## 同步 OSTF Tools 保存与外部 DAW 同步指南的四种语言版

四种语言的指南已对齐，原生保存编辑测试再次运行。 `1a774631`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b19996265d32008477d8b9356399ae4c1b6eb30c/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b19996265d32008477d8b9356399ae4c1b6eb30c/docs/PROGRESS.md#ostf-tools%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8%E5%A4%96%E9%83%A8daw%E3%81%AE%E5%90%8C%E6%9C%9F%E6%89%8B%E9%A0%86%E3%82%924%E8%A8%80%E8%AA%9E%E3%81%A7%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#saved-typed-parameter) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544920129)

<a id="配布sdkの68拍子試験とportable-dspガイドをそろえる"></a>
## 对齐分发 SDK 的 6/8 测试与 Portable DSP 指南

修复 6/8 测试文件准备流程，并核对 Portable DSP 指南中的代码。 `64b2d1b4`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1a77463156fbd6f612abd4615ce06f74f0c9893a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1a77463156fbd6f612abd4615ce06f74f0c9893a/docs/PROGRESS.md#%E9%85%8D%E5%B8%83sdk%E3%81%AE68%E6%8B%8D%E5%AD%90%E8%A9%A6%E9%A8%93%E3%81%A8portable-dsp%E3%82%AC%E3%82%A4%E3%83%89%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B) · [Ubuntu CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544105724/job/145748722760) · [参考](../sdk/portable-dsp/README.md#streaming-dc-block)

<a id="ubuntuで24ビットwavの取り込みを照合し配布検証の停止箇所を修正する"></a>
## 在 Ubuntu 核对 24 位 WAV 导入并处理分发失败

Ubuntu 的 WAV 验证通过，分发检查中出现的问题已在本地修正。 `3ea4320c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/64b2d1b45f10e271e2bc2672aa146bb295f0aa4b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/64b2d1b45f10e271e2bc2672aa146bb295f0aa4b/docs/PROGRESS.md#ubuntu%E3%81%A724%E3%83%93%E3%83%83%E3%83%88wav%E3%81%AE%E5%8F%96%E3%82%8A%E8%BE%BC%E3%81%BF%E3%82%92%E7%85%A7%E5%90%88%E3%81%97%E9%85%8D%E5%B8%83%E6%A4%9C%E8%A8%BC%E3%81%AE%E5%81%9C%E6%AD%A2%E7%AE%87%E6%89%80%E3%82%92%E4%BF%AE%E6%AD%A3%E3%81%99%E3%82%8B) · [Ubuntu CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

<a id="32ビット幅に格納された24ビットpcmを取り込む"></a>
## 导入 32 位容器中的 24 位 PCM

Windows 将检查和提取与 3 字节 PCM24 对照，并验证了有符号样本和填充。 `c9e6b453`. **命令和标识符** `sourceContainerBits`, `sampleBits`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3ea4320c2e84d4c47e7ab2f26243e6473773ec26/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3ea4320c2e84d4c47e7ab2f26243e6473773ec26/docs/PROGRESS.md#32%E3%83%93%E3%83%83%E3%83%88%E5%B9%85%E3%81%AB%E6%A0%BC%E7%B4%8D%E3%81%95%E3%82%8C%E3%81%9F24%E3%83%93%E3%83%83%E3%83%88pcm%E3%82%92%E5%8F%96%E3%82%8A%E8%BE%BC%E3%82%80) · [参考](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

<a id="wave_format_extensibleのpcmを読み取る"></a>
## 读取 WAVE_FORMAT_EXTENSIBLE PCM

Windows CLI 核对经典和可扩展格式，MCP 验证了可扩展格式的单声道 PCM24。 `cab41422`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c9e6b45376e52fecd9a7b5d5e3fc4473c9562223/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c9e6b45376e52fecd9a7b5d5e3fc4473c9562223/docs/PROGRESS.md#wave_format_extensible%E3%81%AEpcm%E3%82%92%E8%AA%AD%E3%81%BF%E5%8F%96%E3%82%8B) · [参考](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)
