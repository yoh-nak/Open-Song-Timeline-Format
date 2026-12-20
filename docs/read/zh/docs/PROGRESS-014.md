<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-014.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 1301–1400

<a id="和声の読み取り元が遅れても曲名側を更新"></a>
## 和声读取来源滞后时仍更新曲名

从 develop 3397509d 开始，VST3 回放中仅和声读取来源停在重载修订 10。修订 11 通知后曲名一方先读取一次。和声不返回旧视图，迟到的修订 10 通知也不降低对 11 的请求。来源追上后无需额外通知便读取一次。回放 JavaScript 与 Python 两份记录，Windows VST3 探针重建及独立 Core、含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 尚未验证。下一步在等待中撤销和声订阅。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込と直後の編集の通知を逆順で再生"></a>
## 逆序回放重载与紧接的编辑通知

从 develop f8cb5abb 开始，`sdk/cpp/tests/tools_project_sync_vst3.cpp` 对 JavaScript 和 Python 记录进行乱序回放。先发音阶提交修订 11，再发重载修订 10 和重复修订 11。曲名与和声 Tool 各读取修订 11 一次；读取后迟到的修订 10 不触发额外读取。Windows 探针重建及含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 尚未验证。下一步让一个读取来源停在修订 10。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="javascriptとpythonの通知を同じwindows-vst3で照合"></a>
## 在同一 Windows VST3 核对 JavaScript 与 Python 通知

从 develop c5d2c852 开始，Python 参考宿主用独立 SQLite 记录十阶段通知及曲名与和声视图。各阶段修订号、是否通知及 JSON 解析值与 JavaScript 一致。两份记录分别在两个 Windows VST3 实例回放，保存冲突或成功保存不增加读取，重做、重载、应用音阶、撤销各增加一次。纯 JavaScript 与 Python 组合含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步回放迟到的重载与应用通知。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の競合と復旧をwindows-vst3の取得回数で照合"></a>
## 测量重做后冲突与恢复期间的 Windows VST3 读取次数

从 develop 34604bd0 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 记录 JavaScript 宿主通知及订阅视图。在两个 Windows VST3 实例回放时，连接、重做、确认重载、应用和撤销时各读取一次。失败保存、重试、被拒重载和成功保存均无额外读取。C++ 探针重建及含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 与 Python 通知的原生回放尚未验证。下一步在同一探针回放独立 Python 记录。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の保存競合から外部の保存版を読み込み直す"></a>
## 重做后发生保存冲突时重载外部保存

从 develop ff4bf29e 开始，两套 SDK 拒绝普通重载和针对过期修订的丢弃确认。显式确认丢弃修订 9 后，将先保存 OSTFP 读为修订 10，保留订阅并结束旧撤销与重做历史。新 VST3 提案以修订 11 保存，保留另一进程设定的曲名及 WAV。JavaScript 与 Python 所有成员一致，撤销后保存逐字节恢复外部 ZIP。Windows VST3 独立 Core 与含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 尚未验证。下一步核对实际原生读取次数。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo直後の保存競合を独立プロセスで検証"></a>
## 用独立进程验证重做后的保存冲突

从 develop 62bbecfa 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `project_sync_reload.py` 允许另一进程先保存 OSTFP。两套 SDK 拒绝保存和重试，保留已保存修订 8、工作中重做修订 9 及曲名和和声视图。失败后无额外通知，先保存 OSTFP 的所有成员含 WAV 一致。Windows VST3 含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步显式丢弃并重载后保存新提案。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案が失効したままであることを確認"></a>
## 即使撤销恢复相同字节，旧提案仍保持失效

从 develop 9934a88f 开始，Windows VST3 含音频 OSTFP 示例保存两次撤销，精确恢复原 ZIP。两套 SDK 仍拒绝旧修订上从未采纳的提案，不写入也不通知。两次重做先恢复曲名，再恢复曲名和音阶。修订 6、7 的视图及保存 ZIP 与对应检查点一致。两套 SQLite 组合测试通过。第三方 DAW 尚未验证。下一步检查重做后立即发生外部保存冲突。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="提案の取得後に入ったホスト編集を保護する"></a>
## 保护提案获取后发生的宿主编辑

从 develop d9dbaf5a 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 和 `project_sync_reload.py` 覆盖审批等待时宿主编辑曲名并保存。即使和声视图与订阅 ID 相同，两套 SDK 仍拒绝旧修订提案，不改变存储或通知。按新修订再请求返回相同提案字节，保存音阶时保留曲名。包括 WAV 在内的 ZIP 成员一致。依次保存两次撤销，准确恢复仅改曲名的 ZIP 和原 ZIP。使用 Windows 参考 VST3 与独立 SQLite。第三方 DAW 尚未验证。下一步检查撤销至相同内容后旧的未采纳提案失效及重做。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="読み取り専用で再接続したvst3-toolの提案を拒否する"></a>
## 拒绝以只读权限重连的 VST3 Tool 的提案

从 develop 51c11187 开始，同一 Windows VST3 Tool 在旧连接、只读连接与可编辑连接给出相同音阶提案。两宿主拒绝只读或被替换订阅。仅可编辑订阅应用并保存，两个 SDK 保存成员及撤销后的 ZIP 一致。重建探针后 C++ 单测、独立 Core 和 Windows VST3 含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步检查提案获取后、审批前插入宿主编辑的情况。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後のvst3提案をjavascriptとpythonで照合"></a>
## 在 JavaScript 与 Python 中核对重连后的 VST3 提案

从 develop aecd3eec 开始，`examples/sdk/tools-editing/project_sync_reload.py` 让 Python 处理同一 VST3 提案。独立 SQLite 中拒绝旧订阅和已采纳提案，无额外写入或通知。所有 OSTFP 成员含 WAV 与 JavaScript 一致，撤销并保存后两套 SDK 的 ZIP 均与输入一致。Windows VST3 含音频 OSTFP 与 Python 组合测试通过。第三方 DAW 尚未验证。下一步拒绝只读提案并在恢复编辑权限后测试首个提案。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後に採用したvst3提案の再送とundoを検証"></a>
## 验证重连后已采纳的 VST3 提案的重试与撤销

从 develop f3ad3206 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 以当前修订重发已采纳的原生提案 ID。撤销前后 SDK 均拒绝重复应用，无额外写入或通知。撤销发布新修订，条件保存逐字节恢复编辑前的 OSTFP，独立检查点不变。C++ 单测、Windows VST3 及结合 Python 的 Core 与含音频 OSTFP 测试通过。重连提案在 JavaScript 验证，Python 和第三方 DAW 尚未验证。下一步用 Python 参考宿主核对。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="同じ改訂番号の旧接続と新しい接続の提案を区別する"></a>
## 区分相同修订号的旧连接与新连接提案

从 develop be285dd1 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 和 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 让 VST3 Tool 重连并提出音阶编辑。旧、新连接均为修订 1 且提案字节相同。撤权订阅的提案被拒绝，无写入或通知。新提案成功应用与保存，核对已保存 OSTFP 的音阶和 WAV，并保持原检查点。C++ 单测、Windows VST3 和组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证重复应用被拒绝和撤销恢复原始字节。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後の最初の編集をvst3-toolで読む"></a>
## 用 VST3 Tool 读取重连后的首次编辑

从 develop 6b356443 开始，Windows VST3 探针收到新编辑的曲名。即使旧连接的修订 4 通知到达，新连接 Tool 仍只读取一次修订 2。重复通知未增加读取，原会话和另一项目的 Tool 也未更新。LLVM-MinGW 重建后，C++ 单测及组合 Python 的独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步将重连 Tool 的提案交给宿主并与旧连接提案区分。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り待機中に接続を失効させる"></a>
## VST3 等待读取期间撤销连接

从 develop f3b86388 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 和 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 将等待修订 4 的 Tool 断开并连接到已保存 OSTFP 的新会话。重连前后均丢弃旧通知，读取来源追上修订 4 后旧连接仍被拒绝。新订阅从修订 1 获取曲名，JavaScript 拒绝迟到的旧视图。其他 Tool 获取次数不变。LLVM-MinGW 重建后 C++ 单测及组合 Python 的独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证新会话编辑后的实机修订 2 读取。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り元が遅れても要求改訂を保持する"></a>
## VST3 读取来源落后时保留请求修订

从 develop e936e23b 开始，Windows VST3 段落读取来源停在修订 2 时，Tool 收到修订 3 的通知。首次读取不返回视图，另一项目仍正常获取。修订 2 的迟到通知未降低请求修订。来源追上后，无需额外修订 3 通知便只读取一次。LLVM-MinGW 重建后 C++ 单测及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步在等待时切换连接，确认旧请求不留在新连接。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="順不同のvst3通知でも各ostfpの最新改訂を取得する"></a>
## VST3 通知乱序时仍读取各 OSTFP 最新修订

从 develop a5f3bd5f 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 在两个独立 OSTFP 会话创建修订 2 和 3，混合逆序、重复、跨项目及撤权连接通知。每个 Tool 仅获取一次修订 3，修订 2 迟到时不重取。JavaScript 拒绝中间修订及另一项目的同号视图。重建探针后 C++ 单测与组合 Python 的独立 Core、含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证读取来源落后于请求修订时的重读。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="別プロジェクトのvst3-toolに通知が混ざらないことを確認"></a>
## 验证不同项目之间 VST3 通知隔离

从 develop 5f415dd0 开始，Windows 含音频 OSTFP 测试将第三个 VST3 Tool 接到另一项目。两个项目互投通知均被拒绝，JavaScript 也拒绝其他订阅的视图。第三个 Tool 仅因本项目编辑刷新，原两个 Tool 未增加读取。LLVM-MinGW 重建后，C++ 单测、Windows VST3 及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证乱序通知不会回退请求修订。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="c参照ホストでtoolごとの通知振り分けを共通化"></a>
## 在 C++ 参考宿主中共用按 Tool 路由通知的逻辑

从 develop 13d575e4 开始，`sdk/cpp/tests/tools_project_sync_reference_host.hpp` 将待发送通知绑定各 Tool 的连接。丢弃发往其他 Tool、旧连接或断开中的 Tool 的通知，连接切换失败则保留原连接。在 Windows VST3 中替换一方读取范围后，另一方仍收到有效通知。LLVM-MinGW 重建后，C++ 单测、Windows VST3 和组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步将第三个原生 Tool 接到另一项目验证通知隔离。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="保存済みostfpへの再接続で旧セッションの通知を破棄する"></a>
## 重连到已保存 OSTFP 时丢弃旧会话通知

从 develop 83f3453d 开始，保存后断开显示段落的 VST3 Tool，再连接从 SQLite 打开同一 OSTFP 的新会话。丢弃旧修订 9 的待发通知，新订阅读取修订 1 的段落。已撤权来源拒绝读取，原连接中读取曲名的 Tool 未额外获取。用 LLVM-MinGW 重建测试程序，C++ 单测、Windows VST3 和组合 Python 的独立 Core 及含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步将 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 的通知路由提取为可复用参考宿主逻辑并验证连接独立。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="ostfp再読込後にvst3-toolの閲覧範囲を差し替える"></a>
## 重载 OSTFP 后替换 VST3 Tool 的读取范围

从 develop fddcf961 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 在重载后立即将一个 Tool 从所选音符切换至段落数据。Windows 宿主丢弃同一修订中旧连接的待发送通知，已撤权读取来源拒绝再次读取，JavaScript 也拒绝旧订阅响应。段落订阅不能编辑曲名，读取曲名的 Tool 保持原订阅。下一次编辑分别刷新两者一次，保存不额外读取。LLVM-MinGW 重建后，C++ 单测、Windows VST3、组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步连接另一项目并检查旧项目待发送通知。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="再読込後の編集と保存でvst3-toolの取得回数を照合"></a>
## 核对重载后编辑与保存时的 VST3 Tool 读取次数

从 develop 671005b0 开始，Windows VST3 测试在重载含音频 OSTFP 后编辑曲名并条件保存。每个 Tool 对编辑修订各读取一次；保存不产生额外通知或读取。经另一 SQLite 连接重载的曲名和所选音符与编辑视图一致。重建原生测试程序，C++ 单测及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步在重载后替换一方读取范围并拒绝旧响应进入新订阅。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="破棄再読込後の音声付きostfpを2つのvst3-toolで確認"></a>
## 从两个 VST3 Tool 核对丢弃并重载后的含音频 OSTFP

从 develop c2b3444e 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 将 JavaScript 会话重载前后的视图按权限交给两个 Windows VST3 实例。曲名变化，所选音符保持，两个 Tool 均拒绝过期响应。重复读取同一修订不再查询来源。用 LLVM-MinGW 重建程序、加载器和模块。C++ 单测及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步区分重载后的编辑与保存通知。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpへの複数の保存操作の記録を分ける"></a>
## 将同一 OSTFP 的多次保存操作记录分开

从 develop f673bb48 开始，两项操作分别记录以同一 SQLite 修订保存相同 ZIP 字节的意图。任意重试顺序下，只有提交操作获得回执，另一项冲突。重试已提交操作不改变修订或 WAV。纯 Node.js 及 Python 组合跨进程测试通过，Python 验证先提交和遇到冲突两种情形。第三方 DAW 和普通文件恢复尚未验证。下一步核对显式丢弃与重载后多个 Windows VST3 Tool 的视图。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpの保存再試行を両sdkで照合する"></a>
## 在两套 SDK 中核对使用保留 OSTFP 的保存重试

从 develop 7c456b15 开始，Python 读取 JavaScript 的保存前记录与保留 ZIP，重试原操作。提交、查询回执、冲突、不同的有效 ZIP 和无候选 ZIP 五个用例在两套 SDK 中的保存结果及当前 ZIP、WAV 标识一致。无 ZIP 或标识不符不写入且保留事前记录。纯 Node.js 与 Python 组合流程通过。下一步验证同一 OSTFP 的多项未确认保存具有独立记录与回执。第三方 DAW 和普通文件恢复尚未验证。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpで停止した保存を再試行する"></a>
## 使用保留的 OSTFP 重试中断保存

从 develop de264403 开始，`examples/sdk/daw-extensions/shared-session-processes.mjs` 将候选 ZIP 与保存前记录分开保留以便显式重试。另一 JavaScript 进程验证候选标识，提交原操作 ID 和存储修订。存储未变化则提交一次，已提交则返回原回执，其他保存先完成则产生冲突。重复操作未推进修订，所有 WAV 与原始数据一致。两种流程通过。Python 重试、第三方 DAW 和普通文件恢复尚未验证。下一步用 Python 重试并验证候选标识不符时拒绝写入。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="pythonが停止した音声付きostfpの保存をjavascriptで判定する"></a>
## 用 JavaScript 判断中断的 Python OSTFP 保存是否提交

从 develop 904e84c6 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 允许 Python 写入保存前记录，在 SQLite 提交前后立即退出。八个用例覆盖不同原协调器及后续保存前后。两套 SDK 的恢复判定、原修订及当前 ZIP 和 WAV 一致。纯 Node.js 与 Python 组合跨进程测试通过。第三方 DAW 与普通文件恢复尚未验证。下一步验证保留候选后显式重试既不重复也不覆盖。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="停止後のostfp復旧結果をjavascriptとpythonで照合"></a>
## 在 JavaScript 和 Python 中核对停止后的 OSTFP 恢复

从 develop 2575951e 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 查询 JavaScript 写入的保存前记录。四个用例涵盖提交前后停止以及另一协调器保存前后。两套 SDK 的原提交状态和保存修订、当前曲名和 SQLite 修订、ZIP 和 WAV 的 SHA-256 与字节长度一致。查询未改变记录及当前保存。纯 Node.js 和 Python 组合跨进程测试通过。第三方 DAW 与普通文件恢复尚未验证。下一步反向验证 Python 写入并停止后由 JavaScript 恢复。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="管理プロセスが停止した後に音声付きostfpを復旧する"></a>
## 协调进程停止后恢复含音频 OSTFP

从 develop dd428a29 开始，`examples/sdk/daw-extensions/shared-session-processes.mjs` 分别在含音频 OSTFP 保存提交前后停止协调器。另一进程读取 SQLite 保存前记录，判断原操作是否提交。后来写入相同内容不会确认未提交操作，后来写入不同内容也不会删除原已提交回执。重载和查询未改变存储，WAV 与原始字节一致。运行 Core 与 OSTFP 跨进程测试，现有 Python 组合冲突恢复测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步在 Python 读取同一保存前记录。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="別言語の管理役が先に保存した場合の競合復旧"></a>
## 当另一语言的协调器先保存时恢复冲突

从 develop caf87a51 开始，Python 编辑含音频 OSTFP 时，另一 JavaScript 协调器先保存曲名。拒绝 Python 的旧修订保存，保留本地编辑与先保存的 OSTFP。显式丢弃并重载后，Python 使用新修订保存。另一 JavaScript 进程核对三份确认回执、被拒操作无回执、曲名与段落位置以及 ZIP 和 WAV 标识。两种跨进程流程均通过。第三方 DAW 和普通文件恢复尚未验证。下一步在保存响应前停止协调器，重启后核对回执和 WAV。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="pythonで編集保存したostfpをjavascriptに戻す"></a>
## 将 Python 编辑保存的 OSTFP 交还 JavaScript

从 develop 8286fe58 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 以继承的 SQLite 修订为条件修改并保存曲名。新的 JavaScript 协调进程核对 ZIP 标识、新曲名、原段落位置、WAV 的 SHA-256 和字节长度及两份回执。新会话拒绝旧订阅 ID。纯 Node.js 与 Python 组合跨进程测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步验证 Python 接管同一检查点后另一 JavaScript 协调器先保存的情况。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="javascriptからpythonへ保存済みostfpを引き継ぐ"></a>
## 将已保存的 OSTFP 从 JavaScript 交给 Python

从 develop b4498772 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 用独立 Python 协调进程打开 JavaScript 冲突恢复后的 SQLite，核对 ZIP 与 WAV 的 SHA-256 和字节长度、存储修订及操作 ID 对应回执。新订阅读取曲名和段落位置，旧 ID 被拒绝。SQLite 修订不变。纯 Node.js 与 Python 组合参考流程通过。下一步使用继承修订保存编辑，再从 JavaScript 重开。第三方 DAW 和普通文件恢复尚未验证。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="独立プロセスで音声付きostfpの競合復旧と再起動を検証"></a>
## 跨独立进程验证含音频 OSTFP 的冲突恢复与重启

从 develop 84cc65e3 开始，`examples/sdk/daw-extensions/shared-session-processes.mjs` 增加含音频 OSTFP 冲突恢复。编辑器和效果器运行于不同 Node.js 进程。协调器确认本地修订并丢弃和重载后，两个订阅仍有效，旧响应被拒绝。拒绝客户端发起的丢弃。下一次条件保存保留 WAV，新的协调器重新打开同一 ZIP 并发放新订阅。跨进程测试和 Windows VST3 跨 SDK 含音频 OSTFP 核对通过。第三方 DAW、普通文件冲突恢复及由 Python 协调进程接管同一数据库尚未测试。下一步从 Python 核对 ZIP、存储修订、视图和 WAV。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="競合後に手元の編集を明示的に破棄して再読込する"></a>
## 冲突后显式丢弃本地编辑并重载

TypeScript 构建、83 项 JavaScript 和 72 项 Python 测试及 API 索引重生成与核对通过。

从 develop f0bef2ea 开始，TypeScript/JavaScript 和 Python 外部会话增加显式丢弃及重载。确认过期或视图生成失败时保护本地编辑和历史。成功后通知现有订阅，下一次保存使用重读的 SQLite 修订。Windows VST3 独立 Core 与跨 SDK 含音频 OSTFP 测试通过，五个 OSTFP 的所有成员在两种语言间一致。第三方 DAW 与普通文件恢复尚未验证。下一步在 `examples/sdk/daw-extensions/shared-session-processes.mjs` 用独立客户端测试。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpを保存した別の操作と元の保存を区別する"></a>
## 区分原保存操作与另一次写入相同 OSTFP 的操作

从 develop 6f20122f 开始，JavaScript 和 Python 验证原保存未到达 SQLite、另一操作写入相同 ZIP 字节的情况。能查到另一操作回执，原操作即使用同一 ID 查询和重试也未确认。重试保留保存数据与本地编辑，未发同步通知。撤销恢复原始字节并发布新修订，因此仍拒绝显式重载。Windows VST3 独立 Core 与跨 SDK 含音频 OSTFP 测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步为两套外部会话 SDK 定义并实现显式丢弃和重载。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込に失敗した場合の再試行"></a>
## 重试含音频 OSTFP 的重载失败

从 develop 285ceb77 开始，两套 SDK 示例模拟视图生成失败。本地修订、现有视图和保存条件保持不变，外部文件未改动。重试成功后才继承新保存条件。Windows VST3 独立 Core 和跨 SDK 含音频 OSTFP 核对通过。第三方 DAW 和普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 验证另一操作保存相同字节时不会将未提交的保存视为成功。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="新しい保存のあとでも元の保存結果を確認する"></a>
## 在新保存发生后仍确认原保存结果

从 develop 5508eff6 开始，JavaScript 和 Python 示例丢弃保存响应，随即经另一连接保存不同曲名。查询返回原操作修订，SQLite 保留较新文件；显式重载后显示新曲名。两种语言四个 OSTFP 快照的全部成员逐字节一致。Windows VST3 独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 与普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 模拟重载时视图生成失败，确认保留 SQLite 修订后可重试。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="再読込後に失われた保存応答をsqliteで確認する"></a>
## 用 SQLite 确认重载后丢失响应的保存

从 develop 441674cd 开始，JavaScript 含音频 OSTFP 示例丢弃重载后首次保存响应。另一 SQLite 连接以操作 ID、保存前修订和已写入字节查询，不重写也不发送额外同步通知即可确认保存修订及内容。Windows VST3 的独立 Core 和含 Python 对照的 OSTFP 测试通过。Python 响应丢失、竞争方提交后续修订后的查询、第三方 DAW 与普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project_sync_reload.py` 增加响应丢失测试。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込と保存競合を両sdkで照合"></a>
## 在两套 SDK 中核对含音频 OSTFP 的重载与保存冲突

从 develop a55eefa2 开始新增 `examples/sdk/tools-editing/project_sync_reload.py`。JavaScript 和 Python 分别在 SQLite 中重载并保存外部曲名变更，继承字节相同的修订变化，并在后续冲突中保留本地编辑与先保存文件。已保存、未保存和竞争方保存的三个 OSTFP 中，含 WAV 的全部 ZIP 成员名称及内容一致。Windows VST3 的独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 丢弃重载后的保存响应并查询 SQLite 保存结果。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="ostfpの再読込でsqliteの改訂を保存条件に引き継ぐ"></a>
## 重载 OSTFP 时继承 SQLite 修订作为保存条件

从 develop ccdd9bc2 开始，含音频 OSTFP 示例重载另一连接保存的曲名，并用该 SQLite 修订执行下一次保存。若字节相同而存储修订推进，只更新保存条件，不通知同步。若另一连接再次先保存，则保留本地编辑和含音频素材的外部保存。独立 Core 与含 Python 对照的 OSTFP 参考测试通过。下一步用 Python 核对同样的重载和冲突。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="未保存編集を保護し外部の保存内容を明示的に再読込"></a>
## 显式重载外部保存时保护未保存编辑

从 develop b268f869 开始，JavaScript 和 Python 共享会话增加重载 API。拒绝未保存编辑和过期修订，相同字节不改变通知或历史。新保存内容会通知现有订阅新修订并结束旧撤销历史。SQLite 示例验证视图生成失败时保留状态，以及基于重载内容后续保存成功。TypeScript 构建、83 项 JavaScript、72 项 Python、独立进程示例、Windows 含音频 OSTFP 保存冲突测试与四种语言 API 核对通过。下一步在 OSTFP 重载时传递存储修订令牌。实际 DAW 和普通文件尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="ostfpの保存競合を検出し同期の余分な通知を防ぐ"></a>
## 检测 OSTFP 保存冲突并防止产生额外同步通知

从 develop 020b36eb 开始，含音频 OSTFP 示例中另一 SQLite 连接先保存。拒绝旧协调器保存、重试及撤销后保存，逐字节保留先保存的包。仅实际重做与撤销产生同步通知，失败保存不推进修订也不发通知。独立 Core 与含 Python 比较的 OSTFP 示例通过。下一步验证保护未保存编辑的显式外部重载。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpの保存とundoを両sdkで照合"></a>
## 在两套 SDK 中核对含音频素材的 OSTFP 保存与撤销

从 develop 8baa818d 开始，JavaScript 和 Python 参考宿主分别向同一 Windows VST3 请求音阶编辑并保存至不同 SQLite。请求、提案字节及保存 ZIP 的所有成员一致，两者撤销后均恢复原 ZIP。实机 VST3 同步使用 JavaScript 重载数据。独立 Core 与含音频 OSTFP 示例，以及原生 Editing Profile 30 个用例的 60 项结果通过。下一步确认含音频 OSTFP 的保存冲突与同步通知。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpでvst3の編集同期undoを検証"></a>
## 验证含音频素材的 OSTFP 中 VST3 编辑、同步与撤销

从 develop c2d79b19 开始，Windows 测试使用 `examples/sdk/mixer-sends/two-sends.ostfp`。保存提案音阶后经另一连接重载，核对 Manifest 和 Production Session 中的引用哈希。保留 WAV 字节、素材 ID 绑定、音频区间及混音设置。撤销后与原始 ZIP 完全一致。独立 Core 和 OSTFP 的原生同步测试均通过。下一步用 Python 参考宿主保存同一项目并比较两种语言的结果。实际 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="実vst3の提案をcore保存undo同期につなぐ"></a>
## 将实机 VST3 提案接入 Core 保存、撤销与同步

从 develop 2f631639 开始，经通用提案接口请求测试 VST3 添加音阶，并将返回提案用于保存、撤销和 Project Sync。拒绝使用过期修订再次应用。核对了保存的音阶，撤销后 Core 与原始数据一致。同步测试的两个实例独立于请求提案启动。重建的加载器和 VST3 在两个参考宿主中执行 Editing Profile 的 30 个用例，60 项结果通过。下一步扩展到含音频素材的 OSTFP，核对 Manifest 和未更改成员。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="保存したcoreの編集とundoを実vst3のビューで照合"></a>
## 在实机 VST3 视图中核对已保存的 Core 编辑与撤销

从 develop 3c7765aa 开始，向 Core 添加音阶，保存至 SQLite 后经另一连接重载。两个测试 VST3 实例获得已保存乐曲视图，范围受限一方仅收到所选音符，另一方收到和声变更。撤销、保存并重载后，Core 恢复原始字节。用 LLVM-MinGW 重建程序和测试 VST3，运行现有同步和已保存乐曲测试。下一步经同一 VST3 通用提案接口接受音阶编辑。实际 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="別プロセスの参加者を接続したまま購読を差し替え"></a>
## 在另一进程仍连接时替换订阅

从 develop 2388fb69 开始，JavaScript SQLite 参考示例保持参与者连接，将编辑权限改为只读段落。同一传输路径拒绝旧订阅读取、通知和编辑，其他参与者也无法使用新 ID。撤销后丢弃延迟曲名，仅重取获授权的段落。SQLite 保存修订未推进。JavaScript 独立进程测试通过。下一步将 Windows VST3 测试接入已保存乐曲的视图。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="sdkで読み取り範囲と編集権限を同時に切り替え"></a>
## 在 SDK 中同时替换读取范围和编辑权限

从 develop e56fcf78 开始，JavaScript 和 Python Project Sync 宿主与共享会话协调器增加订阅替换 API。从 SQLite 重载曲名后，测试将编辑权限改为只读段落。旧订阅无法读、收通知或编辑。撤销后丢弃延迟曲名，仅重取段落。无效范围保留原订阅。TypeScript 构建、83 项 JavaScript 和 72 项 Python 测试、两种语言示例和四种语言 API 核对通过。第三方 DAW 尚未验证。下一步在其他进程仍连接时替换权限。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="実vst3の購読を切り替えたときに旧通知を破棄"></a>
## 切换实机 VST3 订阅时丢弃旧通知

从 develop 3f421ebf 开始，Windows VST3 参考测试在旧项目修订 4 通知待发送时切换到新项目读取权限。宿主丢弃旧通知，已撤权来源拒绝读取。Tool 在修订 1 读取新段落，并在修订 2 通知后刷新。LLVM-MinGW 重建的实机 VST3 和 C++ 单元测试通过。第三方 DAW 尚未验证，实际宿主控制路径、保存与撤销的互操作仍待确认。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

<a id="管理役が停止しても保存前の記録から結果を照会"></a>
## 协调器停止后用保存前记录查询结果

从 develop 51072729 开始，JavaScript 与 Python 新增按 SHA-256 和字节长度查询保存记录。保存前在 SQLite 写入操作信息，在提交前或刚提交后停止 JavaScript 协调器，再从另一进程验证恢复。已提交操作返回原保存修订；无记录的操作即使另一协调器后来保存相同字节也仍未确认。运行 TypeScript 构建、两种语言专项测试和交叉查询示例及 JavaScript 跨进程示例。实际 DAW 和普通文件恢复尚未验证。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 原生测试中替换授权范围。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

<a id="javascriptとpythonで同じsqliteの保存記録を照合"></a>
## 用 JavaScript 和 Python 核对同一 SQLite 保存回执

从 develop cc5d0a7d 开始，独立 JavaScript 与 Python 进程依次打开同一个 SQLite 文件，用不同操作 ID 保存同一乐曲，并双向核对对方的保存修订。重复同一操作，存储修订保持为 2。实际 DAW 和普通文件的保存恢复尚未验证。下一步在 `examples/sdk/daw-extensions/shared-session-processes.mjs` 保存前持久化操作身份，并验证协调器在响应发出前停止时能否查询保存回执。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

<a id="保存応答を失ってもsqliteの操作記録から確定を確認"></a>
## 保存响应丢失后从 SQLite 操作记录确认提交

从 develop 1dc96a70 开始，JavaScript 和 Python SQLite 适配器同时提交检查点和保存回执。JavaScript 示例丢弃响应后通过一次查询确认原写入，无需重发。即使另一协调器后来保存，也可取得该操作的修订。两种语言验证操作 ID 不匹配及回执创建失败时的原子回滚。TypeScript 构建、83 项 JavaScript、72 项 Python 测试与四种语言参考核对通过。实际 DAW 和普通文件尚未验证。下一步用 JavaScript 和 Python 核对同一 SQLite 中的保存回执。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

<a id="管理役が同じ保存先を使うときの上書き競合を検証"></a>
## 验证协调器共用保存目标时的覆盖冲突

从 develop 5f856bc8 开始，测试验证另一协调器先写入 SQLite 后，旧协调器的覆盖会被拒绝。即使另一进程将乐曲恢复为原始字节，因存储修订已推进，仍能检测冲突。正在编辑的修订 3、存储中的新内容和修订均被保留。运行 JavaScript 独立进程示例和两种语言的共享会话示例。实际 DAW 和普通文件的条件保存尚未验证。下一步模拟保存提交后立即丢失响应，并在重试前查询是否保存。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

<a id="管理役の再起動後に保存済みスコアから復帰"></a>
## 协调器重启后恢复已保存的乐曲

从 develop 452f9f8e 开始，JavaScript 示例在不同协调器进程运行。逐字节恢复 SQLite 中修订 2 的乐曲，未保存的修订 3 编辑没有出现。拒绝旧订阅 ID，新订阅从修订 1 开始。恢复前后 SQLite 修订不变。JavaScript 跨进程示例及两种语言现有共享会话示例通过。实际 DAW 尚未验证。下一步检查另一协调器先保存到同一 SQLite 存储时的冲突。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

<a id="daw拡張機能の共有セッションを独立プロセスで検証"></a>
## 在独立进程中验证 DAW 扩展共享会话

从 develop 0a728950 开始，JavaScript 参考示例分离编辑与效果器进程。曲名编辑后，效果器仅按最新修订重读段落时间。拒绝另一进程的订阅 ID、未授权编辑及延迟的旧视图。重新打开内存会话须重新订阅。运行 JavaScript 跨进程测试及两种语言的现有共享会话示例。下一步在独立进程重启协调器并从 SQLite 已保存乐曲恢复。实际 DAW 和正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="取消応答を失っても状態照会で受付を復元"></a>
## 取消响应丢失后从状态查询恢复受理记录

从 develop eb613209 开始，TypeScript/JavaScript 和 Python SDK 可返回提供方记录的取消受理。JavaScript 经认证本地 HTTP 与 Python 本地适配器均重现 SQLite 保存后立即丢失响应。重连后查询得知已受理，没有重发生成或取消，也未改变存储修订。运行 TypeScript 构建、Generation Exchange 的 9 项 JavaScript 和 5 项 Python 测试，以及两种语言各三个连接示例。真实服务、DAW 和分布式存储尚未验证。下一步将 `examples/sdk/daw-extensions/shared-session.mjs` 的参与方拆为独立进程。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="復帰した生成ジョブの状態照会と取消を認証付きhttpで検証"></a>
## 通过经认证的 HTTP 验证恢复作业的状态和取消

从 develop 6a906c54 开始，JavaScript 参考提供方接入状态查询和取消。拒绝无取消权限、超范围或不同用户的调用，SQLite 写入之前撤权也保持修订不变。有效取消记录受理，处理方确认后查询才返回 `cancelled`。运行两种语言的重启示例和 Generation Exchange 测试。真实服务、DAW 和分布式存储尚未验证。下一步模拟 SQLite 保存后响应丢失，并检查重新授权后能否查询到受理记录。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

<a id="認証付きhttpで再起動後の生成ジョブに復帰"></a>
## 通过经认证的 HTTP 在重启后恢复生成作业

从 develop 31a2f7cf 开始，TypeScript/JavaScript 与 Python 提供方 SDK 新增检查恢复授权的回调。TypeScript 构建、Generation Exchange 的 9 项 JavaScript 和 5 项 Python 测试及两种语言的重启示例通过。JavaScript 本地 HTTP 用新授权恢复同一作业，并拒绝过期、查询中撤权、不同提供方、歌曲范围或用户，以及请求字节变化。恢复未重复发送或改变 SQLite 修订。真实认证及 DAW 尚未验证。下一步在 `examples/sdk/daw-extensions/generation-ai-restart.mjs` 接入经认证的状态查询和取消，验证撤权后不保存取消。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="クライアント再起動後も生成依頼を再送せずに復帰"></a>
## 客户端重启后不重发即可恢复生成请求

从 develop 55969c55 开始，SDK 在发送前保存请求身份，并使用新授权和原始字节查询既有作业。TypeScript/JavaScript 与 Python 示例启动独立客户端进程，受理响应遗失后恢复同一作业，不再发送或更新保存目标。拒绝认证主体或字节不同的恢复请求，以及重复发送已保存的请求。下一步在经认证的传输上核对撤权与重新授权。SDK 正式发布仍暂缓。 [图解与步骤](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

<a id="apiリファレンスの一覧を表に統一"></a>
## 统一 API 参考索引为表格

从 develop 32f69639 开始，TypeScript、JavaScript、Python、C++ 和 Rust 的分类、A–Z 及分领域 API 页面统一使用表格，列出 API 名称、使用场景和所得结果。公开成员及声明索引也表格化。重新生成四种语言阅读版，核对 GFM 分类与 A–Z 的说明一致，并以桌面和手机宽度渲染日语 Lite 分类。本阶段更新文档及生成程序。SDK 继续处理重启后的 AI 连接恢复。 [API 参考](../../../../sdk/reference/README.zh.md)

<a id="受理応答を失った生成依頼を再送せずに復帰"></a>
## 丢失受理响应后不重发即可恢复生成请求

从 develop 7dd51505 开始，TypeScript/JavaScript 和 Python 可以只读查询已保存的 Submission。SQLite 参考提供方受理请求后丢弃响应，客户端重连后恢复同一作业。拒绝不同 Submit 内容、其他请求者或其他消息的响应。恢复时未再次 Submit，也未更新保存目标。下一步在客户端重启后恢复授权与请求的关联。真实服务与 DAW 尚未验证。SDK 正式发布仍暂缓。 [恢复图解和步骤](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="sdkのai接続管理をgeneration-exchange-11へ接続"></a>
## 将 SDK AI 连接管理接入 Generation Exchange 1.1

从 develop c30c1448 开始，TypeScript/JavaScript 和 Python 新增固定 Submit 适配器。SQLite 参考提供方使用实际消息核对批准字节不匹配、拒绝不同响应 ID 或请求者、重连后防止重发，以及区分取消拒绝、受理和确认。实际服务认证、网络传输、实际 DAW 和协调器重启尚未验证。下一步验证受理响应丢失后恢复同一作业。SDK 正式发布仍暂缓。 [消息流与复现步骤](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="overviewのai接続図とsdkの共通接続管理"></a>
## 从全景链接 AI 接入图并共用 SDK 连接管理

从 develop 6788d9a5 开始，全景链接四种语言的连接图，TypeScript/JavaScript 和 Python 新增同进程连接管理器。模拟提供方验证超范围发送、其他调用方、断开后响应、重复发送、重连后查询同一作业及区分待确认与已确认的取消。下一步将参考适配器接入现有 Generation Exchange 消息。提供方认证、实际 DAW 连接及重启后恢复尚未验证。SDK 正式发布仍暂缓。 [图解](../../../OVERVIEW.zh.md#generation) · [参考示例](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="ai接続切断を共通仕様として草案化"></a>
## 起草通用 AI 连接与断开契约

从 develop 3d466939 开始，图解草案涵盖 DAW 和扩展的 AI 连接、发送权限、采纳候选、断开、取消和重连既有作业。核对了四种语言的图示与导航。本阶段不涉及 SDK 变更或真实服务连接。下一步使用模拟提供方重现撤权、丢弃延迟响应、确认取消和重连同一作业。 [AI 连接与断开草案](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

<a id="overviewの全体図にostf非対応dawでの利用経路を追加"></a>
## 在全景中加入不支持 OSTF 的 DAW 的使用路径

从 develop 95535fa3 开始，四种语言的全景与相关图说明外部 Core 或 OSTFP 经过兼容插件向 DAW 输出音频，并介绍多参与者的协调器及确认 OSTF Tools 编辑的兼容宿主。浏览器渲染了五张全景图，检查文字布局与导航。本阶段更新文档。继续进行产品间通信参考测试。 [OSTF 全景](../../../OVERVIEW.zh.md#daw-extensions)

<a id="ostf非対応dawで使うプラグインの動作を図解"></a>
## 图解插件如何在不支持 OSTF 的 DAW 中工作

从 develop 145ac026 开始，图解展示如何用外部 OSTF 生成歌声、在共享会话中通知修订和撤销，以及保存目标冲突。浏览器渲染了日语、英语、西班牙语和简体中文的 12 张图，并检查文字溢出与重叠。规范草案、全景和 Tools 指南均链接到图解。本阶段更新文档。产品间通信和普通文件的条件覆盖仍待验证。 [图解指南](../../../guides/zh/external-ostf.md)

<a id="ostf非対応daw向けの共有セッションをsdkに実装"></a>
## 在 SDK 中为不支持 OSTF 的 DAW 实现共享会话

从 develop b6f74bd2 开始，TypeScript/JavaScript 和 Python 新增共享会话协调器。两种语言使用 Core 乐曲验证按权限读取、拒绝过期与重复提案、提交、撤销和重做、跨 SQLite 连接保存冲突与独立 .ostf 另存。更新了时序图、公开 API 索引、参考和示例。实际 DAW、产品间通信和普通文件条件覆盖尚未验证。下一步拆分参考会话进程，将订阅绑定到连接以验证撤权与重连。SDK 正式发布仍暂缓。 [图示与复现步骤](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

TypeScript 构建、现有 14 项 Tools 测试、Python 的 12 项 Tools 测试、读取与同步参考示例、公开 API 索引重新生成和核对，以及规范与示例链接检查均通过。

<a id="ostf非対応dawでのファイル保存とプラグイン間共有を策定"></a>
## 定义不支持 OSTF 的 DAW 中文件保存与插件间共享

从 develop 7009b07f 开始，草案说明独立导入、文件交换与共享会话，明确加入协调器、编辑与撤销、保存冲突及引用素材保留。已核对四种语言导航与进度 JSON。SDK、传输及外部保存实现尚未验证。下一步按草案一致性测试，使用两个参考客户端与协调器重现保存冲突。 [共享会话草案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

<a id="daw拡張機能の読み取り同期プロファイルを具体化"></a>
## 明确 DAW 扩展读取与同步配置

从 `develop` 的 `02997877` 开始，定义了修订 1 的请求、授权、读取和结束操作、Source Tick 时间范围、部分视图与权限撤销。成功构建 TypeScript SDK 0.12.0-dev.0。运行 `node examples/sdk/daw-extensions/read-sync.mjs` 验证独立文件导入、分别获取歌词和段落、提交与撤销、丢弃旧响应、撤权、重连和有效空视图。现有 Tools 同步示例也通过。

实际歌声与音频处理、VST3 与 M4L 传输及回写宿主尚未验证。下一步检查 `sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp` 的读取契约，并在独立原生参考客户端重现范围、旧响应与撤权测试。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md)

<a id="daw拡張機能のostf相互運用を草案化"></a>
## 起草 DAW 扩展的 OSTF 互操作规范

从 `develop` 的 `a5d84237` 开始，草案定义了文件导入、宿主读取、同步与编辑提案，涵盖歌唱音源、效果器和 M4L 的读取权限、播放时切换状态以及宿主提交和撤销。核对了四种语言导航、草案与指南间的相对链接和 STATUS.json 语法。本阶段不涉及 SDK 变更及新连接的运行验证。下一步按一致性测试表在同一项目中验证音源和效果器的读取与同步。

[DAW 扩展互操作规范草案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## 用五张图说明 OSTF Tools

以四种语言图解发现与协商、编辑提交、同步、VST3 传输和保存位置。

[OSTF Tools 如何工作](../../../OVERVIEW.zh.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## 将 OSTF Tools 的同步客户端应用到 SDK

TypeScript 和 Python 工具方面添加了基于最新修正的重新获取、旧回复破坏、切断时视图禁用。在两种语言中,运行相同的和谐编辑和Undo,并确保旧回复或其他订阅回复没有进入显示视图。事实VST3也确认了旧回复拒绝、重复通知、阅读权限更改的重新连接。正式发布保留。

[工具侧的同步程序](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## 将 OSTF Tools 的同步主机应用到 SDK

添加了 TypeScript 和 Python 的订阅、修改通知和扫描图。即使编辑了 harmony,同时保持笔记侧的选择,内部的 harmony 也被更新,Undo 也确认在两种语言中将作为新的修改。正式发布保留。在Windows上打开相同的VST3两次,并确认编辑和Undo的视图都将更新。在独立的DAW中保持确认。

[项目同期规格](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## 打开OSTF Tools的项目同步

添加了通知所有订阅的工具,无论屏幕显示范围如何,同一项目的变更的规格。每个工具都会自动更新允许的背景数据,旧的建议无法确定。SDK 订阅处理和连接到 VST3 尚未实施。

[项目同期规格](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## 向第三方DAW公开接受程序

将外部主机连接到实际VST3的共同考试,使DAW的存储、重新录制、Undo能够合并。参考主机连接到外部入口,检查了测试器。第三方DAW的合适性结果在该DAW的适配器进行同样的考试。

[第三方DAW的考试程序](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## 真实的VST3的共同建议和SQLite的Undo验证

从匿名的Windows VST3接受了3操作的共同IID的建议,并在单一Core和OSTFP比较。Python 参考主持人重新连接 SQLite 并确认拒绝旧修正,Undo 后原始一致和其他项目的维护。在第三方DAW中,仍然有同样的测试输入的实际编辑和连接到Undo并验证的项目。

[VST3考试的重复程序](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## 共用OSTF Tool 连接两个参考主机

同样的测试工具连接到JavaScript和Python的参考主机,并将单个分数与OSTFP编辑、重新阅读、Undo比较。接下来,我们将检查共同建议的实际插件转移和独立DAW存储和连接到Undo。

[2 主持人重建程序](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## OSTF Tools 编辑文件

兩個DAW定義了同一工具的筆記操作和音層添加的共同合同,以確定、保存和重新閱讀。接下来,将共通路径连接到参考主机,并使用相同的工具与输入进行两位主机的结果比较。

[编辑档案](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## 冷冻和解除保存规格

定义了 Production Session 的冷冻状态、列车参考、保持原行的交换、解除和失败时处理。结构测试以 JSON 图表的碎片进行。SDK实施和实音之旅考试是下一个项目。

[弗里斯特](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## 制作四语言 JSON 结构图并核对格式清单

生成英语、日语、西班牙语和简体中文的完整字段图。索引收录规范的 19 个格式系列及 7 个固定 JSON 入口。在原有 57 个架构之外增加了 13 个开发草案及 OSTF Tools 运行时消息图。

已确认四种语言的行号和引用目标一致。本次文档改动未运行 SDK 测试。今后更新架构时，同时更新变更说明的翻译和字段全图。

[打开 JSON 字段全图](../../../OVERVIEW.zh.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## 将全部 JSON 参数生成为静态规范图

静态图包含完整层级、架构说明和引用编号。索引提供各格式与跨文件引用图。

[JSON 参数静态图](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## 从架构生成相互链接的 JSON 树

生成器为当前版本创建可浏览的参数树。可选离线包加入 5.4 基线固定的全部架构。

[JSON 参数树](../../../OVERVIEW.zh.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## 图解 MIDI、乐谱转换与插件状态

六张图说明 MIDI 2.0、表情、DAWproject、MusicXML、乐谱标记与插件状态。提案保留原标记并记录生成播放值的决策。

[转换与播放设计](../../../guides/zh/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## 图解歌唱数据与编辑器交换

三张图说明声部时序、演唱表情和传给 Synthesizer V 或 VOCALOID 的设计。原生项目转换及来回验证尚未完成。

[DAW](../../../guides/zh/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## 图解作品与项目的 JSON

图中用真实样例区分作品 tick、相对片段的音符位置、原音采样帧和 ZIP 素材绑定，也标出了运行时走带、反复演奏、录制选段及自动化。

[DAW](../../../OVERVIEW.zh.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## 追踪轨道数据与混音器的连接

四种语言的图说明轨道、MIDI、歌唱、音源、录音输入、混音控制与总线的关联。示例包含同一通道的直接输出和发送。

[DAW](../../../OVERVIEW.zh.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## 将两个通道发送到同一总线

旋律和录音都发送到同一并行总线。整个混音器的发送 ID 须唯一，停用的发送也遵守此规则。报告用 duplicate-send-id 标出后出现的重复项。

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## 说明人声轨道与原生服务器请求

总览将旋律、和声人声、显示歌词和发音对应到字段。C++ 打开 OSTFP，Rust 打开 Core，两种示例都向浏览器返回曲名和轨道名。

[DAW 轨道](../../../OVERVIEW.zh.md#daw-tracks) · [服务器请求路径](../../../OVERVIEW.zh.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## DAW 轨道与主通道的保存位置

总览图将五类 DAW 轨道对应到 Lite、Core 和 Production Session。含制作文档的示例将旋律与录音送至同一个主通道，仅含 Core 的示例没有制作文档。Windows 上无图形界面的 C++ 和 Rust 示例读出了相同的曲名和轨道名。Web 接口由应用提供。

两张图均已用四种语言渲染，文字均位于面板内。读取 Core 原始速度的实现通过了 Windows、Linux 和 macOS 上的全部五项 CI 作业。

[DAW](../../../OVERVIEW.zh.md#daw-tracks) · [SDK](../../../OVERVIEW.zh.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## 按保存的速度计算音频边界

在 Windows 上，C++ 和 Rust 示例分别通过 65 项检查，包括与原始十进制数独立算出的分数对比及拒绝无效输入。两个 C++ 示例共用文件读取代码后，录音素材识别示例的 54 项检查也全部通过。

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## 在音频选区边界保留帧的小数部分

Rust 读取原始十进制速度，在 44100 Hz 下测得首个源 tick 为 441/10 帧、两拍为 63504/1 帧。Windows 库测试通过 22 项，跳过 10 项需要外部样例的测试。示例程序的结果符合 112 个 C++ 参考向量和 72 个独立计算的分数时长。

Lite 扩展名修订的五个 CI 作业已在 Windows、Linux 和 macOS 上全部通过。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

C++ 概览以 double 保存 BPM，帧数分数精确对应此存储值。在 480 PPQ 和 44100 Hz 下，120.1 BPM 的一个 tick 在 C++ 概览中为 64651283713228800/1408547695956241，Rust 从源文件读取则为 55125/1201。120 BPM 时两者都是 735/16。

<a id="liteの曲を-ostfl-で保存する"></a>
## 将 Lite 歌曲保存为 .ostfl

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

两个 SDK 展开了五个重命名样例和一个 5.4 原版样例，得到相同的歌曲内容。六个样例用 Python CLI 往返转换后内容一致。五个重命名文件的 SHA-256 均保持原值。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## 在 Rust 预览版中计算选区时长

Rust 预览版测得跨越 62.5 和 125 BPM 的两拍共 1.44 秒。Windows 库测试通过 20 项，跳过 10 项需要外部测试样本的用例。

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## 试用两个 3/4 拍小节

两种安装后的 SDK 均展开了图示的两个 3/4 拍小节，并还原了相同的音乐数据。Python CLI 报告与实际输入输出字节一致。每种 SDK 还验证了九个用例，涉及重复键、数值舍入、修改 ID、超出段落的音符时值，以及歌曲语言与歌词语言的区别。

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## 切换歌曲后仍可识别转换来源

验证了五种公开 JavaScript 转换操作和一次项目导出拒绝。通过继承的 getter 提供 URI，并在调用后切换文件。每份报告仍记录初始选择和项目中的 Score 路径。

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## 根据打开的文件选择导出操作

两个 SDK 现在分别声明独立 Score 和仅含 Score 项目的有限转换能力。两种语言各通过两项能力声明与选择测试。先前超时的 CLI 测试使用相同的安装包重新运行后通过。另一项 JavaScript 检查发现，导出期间切换文件会把新 URI 与原 Score 指纹关联起来。下一步将保存调用时的输入和输出 URI。

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## 从仅含 Score 的项目导出四个和弦

JavaScript 和 Python 从 music/rehearsal.ostf 中导出四个和弦，逐项记录允许省略的字段。测试覆盖语言列表未经授权、项目 ID 不符和存在附属文档三种拒绝情形。输出指纹按各 SDK 实际生成的字节计算。TypeScript 严格类型检查下可以访问完成报告中的省略项。

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Lite 导出被拒绝时保留原曲

只允许省略副标题时，原先两种 SDK 仅返回语言列表的位置，没有拒绝报告。开发版现在记录完整输入的身份、请求的策略和剩余的拒绝原因。JavaScript 和 Python 各通过三项针对性回归测试。四种语言的指南复用相同和弦进行图。下一步将该投影扩展到仅含乐曲的可省略封装，同时验证原始项目身份和乐曲成员路径。

在 Windows 上，安装后的 npm 包和 wheel 返回了相同的拒绝报告。示例 Score 和报告均通过各自的模式验证。在仅含 Score 的项目中，两种严格转换均识别了归档文件，并在子目录中的 Score 内定位到副标题和语言列表。

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## 候选版测试统一使用已安装的验证器

在 d15fae7c，混合位深示例与双向审计交换通过全部五项 CI。9b6edad0 新增的隔离测试调用了源码树中的验证器，但 Linux 环境未编译源码。修正后，图和审计检查均使用待验证 npm 安装包中的验证器。

修正测试后，Windows 本地安装包验证已通过。根据维护者的选择，本次仅在 develop 分支开发，正式发布暂缓。

下一个 Lite 里程碑已复现一个问题：输入同时含副标题和语言列表，但调用方只允许省略副标题。SDK 返回了语言列表的位置，却没有提供能标识输入的拒绝报告。下一项检查将核对输入身份、请求策略、拒绝原因以及没有生成 Lite 输出。

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## 保留微弱差异并固定 SDK 候选版范围

在 d15fae7c 中，先计算 33 个最大差值，再计算 34 个单步差值，得到的均方根为 1.4036199695327995。在容差 1.4036199695328 下，调换样本对的顺序竟会改变判定。修正后两种 SDK 以两种顺序均得到 1.4036199695328022，与整数和 Decimal 独立计算一致。安装包验证现包含完整观测回归测试。

从干净提交验证 SDK 0.11.0 候选版。在三个 CI 环境核对安装包身份、能力声明、两个 PCM 示例和双向审计交换，检查源码 ZIP 及校验和。固定候选版内容后继续开发计划内的下一项通用操作。

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## 跨 SDK 交换声道数不匹配的审计记录

Windows 上安装的 JavaScript 和 Python SDK 分别为含 24 位立体声录音和 16 位单声道参考的测试项目生成了审计记录。两个验证器均核对了对方保存的记录、项目和两份录音的标识，并拒绝六种无效输入。未计算峰值差或均方根。四种语言的指南通过两个帧的样本解释了停止比较的原因。

dedc7a76 的分发 CI 发现三个生成的 API 页面仍指向旧测试，未指向新的可运行示例。已重新生成这些页面及各语言版本。下一步验证干净提交的分发任务，并按既定录音比较范围固定候选版。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/zh/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
