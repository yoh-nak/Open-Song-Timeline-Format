<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-028.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-028.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-028.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-028.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2701–2704

<a id="tool参照の文書宣言を60のmanifestスキーマに照合"></a>
## 使用 6.0 Manifest 架构检查工具引用声明

同一测试文档分别采用现有 metadata 和新增角色声明，再通过候选版与公开布局架构检查。比较记录了可选 metadata 方案所需的文档验证和标题编辑时保留原始字节的条件。

<a id="ostfpのtool参照を格納する文書種別の互換性を比較"></a>
## 比较 OSTFP 工具引用的文档描述符

两个现有 SDK 均能打开在未知 metadata family 中保存工具引用的测试包，但会拒绝使用新角色的测试包。草案将带专用 family 的可选 metadata 记录为兼容性方案。

<a id="ostfpのtool参照をプロジェクトidと文書ハッシュで照合"></a>
## 按项目 ID 和文档摘要核对 OSTFP 工具引用

OSTFP 测试元数据包含项目 ID。曲名经过编辑的测试包仍可在项目 ID 相同时读取引用。测试发现了错放到其他项目的引用及文档摘要不匹配。专用文档角色和写入契约仍属草案。

<a id="新規フォルダへのcoreとtool参照の書き出しを再開"></a>
## 继续将 Core 与工具引用导出到新目录

从同一检查点导出两个文件，并且仅当两份文件都匹配预期字节时标记完成。示例可在一份文件已写入后继续，并在出现意外文件时保留该文件并报告冲突。
