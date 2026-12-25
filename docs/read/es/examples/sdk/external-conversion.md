# External conversion requests / 外部からの変換依頼 / Solicitudes de conversión / 外部转换请求

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/external-conversion.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/external-conversion.md) [![Español](../../../../images/nav/lang-es.svg)](external-conversion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/external-conversion.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/external-conversion.md)


[English](#plan) · [日本語](#plan.ja) · [Español](#plan.es) · [简体中文](#plan.zh)

Design only · 設計案、未実装 · Solo diseño · 仅设计
Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译

```text
Device / LLM tool → host → negotiated conversion → candidate → validation
                      ↑                                             │
                      └──── result reference + losses + status ─────┘
```

<a id="plan"></a>
## English

[Conversion maturity](../../../../../sdk/features/maturity.es.md#area-conversion) · ◇ Planned. No remote endpoint, device driver or LLM tool is provided.

1. A host authorizes a device or LLM tool and advertises versioned OSTF Tools operations by source, target, direction, supported subset, limits and validation. Offer OSTF-mediated routes for MusicXML, DAWproject, SVP, VSQX, VPR and USTX only where a converter is available. Partial import remains partial. Never infer reverse or direct conversion.
2. A request identifies the negotiated version, request ID, host-issued input reference and digest, target profile, options and permitted losses. The host resolves references, checks permissions, freshness and budgets, and refuses unsupported directions. File contents are data. Callers cannot supply shell commands or arbitrary paths.
3. For example, a device requests a MusicXML score from an approved Core snapshot. The host creates a separate candidate, reopens it and reports note and lyric differences. Return the request ID, status, output reference and digest, validation scope and losses. The host controls access to bytes and adoption. Unexpected loss needs approval. A stale input, error or cancellation leaves the original intact. Retrying an identical ID and request returns the existing status. Reject ID reuse with different content.

<a id="plan.ja"></a>
## 日本語

[ファイル変換の成熟度](../../../../../sdk/features/maturity.es.md#area-conversion) · ◇ 計画中です。外部受付、機器ドライバー、LLMツールは未実装です。

1. ホストが外部機器やLLMツールの権限を確認し、OSTF Toolsの操作バージョン、入力・出力形式、方向、対応範囲、上限、検証方法を提示します。MusicXML、DAWproject、SVP、VSQX、VPR、USTXとOSTFの間で、利用できる方向だけを提示します。部分取込と全体変換を区別し、逆方向や外部形式同士の直接変換は個別に確認します。
2. 依頼には合意したバージョン、依頼ID、ホストが発行した入力参照とダイジェスト、出力プロファイル、オプション、許容する欠落を含めます。ホストが参照先、権限、入力の変更、処理上限を確認します。ファイル内容はデータとして扱い、任意のパスやコマンドの指定は受け付けません。
3. 例えば外部機器が、承認済みのCoreスコアをMusicXMLに変換するよう依頼します。ホストは別の候補を作り、再読込して音符や歌詞の差を確認します。依頼ID、状態、出力参照とダイジェスト、検証範囲、欠落を返します。実データの提供と採用はホストが管理し、許容外の欠落には承認を求めます。入力変更、失敗、中止時も原本を保持します。同じIDと内容の再送には既存の状態を返し、同じIDで内容が異なる依頼は拒否します。

<a id="plan.es"></a>
## Español

[Madurez](../../../../../sdk/features/maturity.es.md#area-conversion) · ◇ Previsto. No hay servicio remoto, controlador ni herramienta de LLM.

1. El anfitrión autoriza al dispositivo o a la herramienta de LLM y anuncia operaciones de OSTF Tools por versión, origen, destino, dirección, alcance, límites y validación. Solo ofrece rutas disponibles entre OSTF y MusicXML, DAWproject, SVP, VSQX, VPR o USTX. Distingue la importación parcial y comprueba por separado las rutas inversas y directas.
2. La solicitud incluye versión, identificador, referencia de entrada emitida por el anfitrión, resumen criptográfico, perfil de salida, opciones y pérdidas permitidas. El anfitrión comprueba permisos, vigencia y límites. Trata el archivo como datos y rechaza rutas arbitrarias y comandos.
3. Por ejemplo, un dispositivo solicita MusicXML a partir de una copia autorizada de Core. El anfitrión crea un candidato separado, lo vuelve a abrir y compara notas y letras. Devuelve identificador, estado, referencia y resumen de salida, alcance de validación y pérdidas. Controla el acceso y la adopción y pide aprobación ante pérdidas imprevistas. Conserva el original ante cambios, errores o cancelación. Una solicitud idéntica devuelve el estado existente. Se rechaza reutilizar el identificador con otros datos.

<a id="plan.zh"></a>
## 简体中文

[转换成熟度](../../../../../sdk/features/maturity.es.md#area-conversion) · ◇ 规划中。尚未提供远程接口、设备驱动或 LLM 工具。

1. 宿主授权外部设备或 LLM 工具，按版本、源格式、目标格式、方向、范围、限制和验证方式公布 OSTF Tools 操作。仅公布 OSTF 与 MusicXML、DAWproject、SVP、VSQX、VPR、USTX 之间可用的方向。区分部分导入和完整转换，单独确认反向或直接转换。
2. 请求包含协商版本、请求 ID、宿主签发的输入引用及摘要、目标配置、选项和可接受的损失。宿主检查权限、输入时效和资源限制。文件内容作为数据处理，拒绝任意路径或命令。
3. 例如设备请求将已授权的 Core 快照转成 MusicXML。宿主生成独立候选文件，重新读取并比对音符和歌词，返回请求 ID、状态、输出引用及摘要、验证范围和损失。宿主管理文件访问与采纳，超出约定的损失需确认。输入变化、失败或取消时保留原件。相同 ID 和内容重试时返回已有状态，拒绝用相同 ID 提交不同内容。
