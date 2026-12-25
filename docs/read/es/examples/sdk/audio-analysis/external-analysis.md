# External analysis requests / 外部からの解析依頼 / Solicitudes externas de análisis / 外部分析请求

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/external-analysis.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/external-analysis.md) [![Español](../../../../../images/nav/lang-es.svg)](external-analysis.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/external-analysis.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/external-analysis.md)


[Audio analysis](README.md) · [Local contract](../../../../../../examples/sdk/audio-analysis/contract-v2.json) · [Maturity / 成熟度 / Madurez / 成熟度](../../../../../../sdk/features/maturity.es.md#scope-onsets)

Design only · 設計案、未実装 · Solo diseño · 仅设计 · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Device (EXT) ─┐                      approved source snapshot
              ├→ host → local DSP ←─────────┘
LLM tool ─────┘    ↑        │
                   └────────┘
       authorized summary or bounded result page
```

## 日本語

外部機器の操作で選択区間の発音マーカーを確認したり、LLMに「この区間で音高を推定できなかった場所は？」と尋ねたりする用途を想定する。成熟度表のEXTは外部デバイスを指す。LLMはホストが仲介する別のツール利用経路とする。いずれも計画段階。機器の録音、外部送信、モデル実行は未実装。

1. ホストが利用者の許可を確認し、版付きの操作、対応する解析種類、サンプルレート、チャンネル、上限、キャンセル可否を通知する。OSTF Toolsの共通経路を候補とする。既存の audio-analysis/2 はローカルの参照例で、採用済みの外部操作ではない。
2. 呼び出し側は依頼ID、有効期限付きの音源参照、元フレームの半開区間、チャンネル、条件、結果の粒度を指定する。ホストが音源の版と範囲を照合してローカルDSPに渡す。パスや任意のコードは受け取らない。機器入力は収録時の時計と元フレームの対応、欠落区間を保持する。
3. 解析ID、音源の版、実行条件、単位、処理済み区間と未解析理由、推定不能の根拠を返す。信頼度に裏付けがなければ null。Source Tickはスコア、PPQ、テンポと原点の対応が確認できる場合のみ。生音声は既定で外部に渡さず、許可された要約か件数制限付きの結果だけを返す。
4. 失効、音源変更、権限不足、未対応、処理中止を区別する。解析は読み取り専用。編集提案と承認後の適用を別操作にする。検証時は同一音源・条件のローカル結果と照合し、部分処理、拒否、取り消し、音声が送信されないことも確認する。

## English

A device could request onset markers for a selection. An LLM tool could ask where pitch was unavailable. EXT denotes devices. The LLM route is separate and host mediated. Both are planned. No capture, transfer or model execution is implemented here.

1. The host checks permission and negotiates operation version, analysis kinds, rates, channels, budgets and cancellation. Consider shared OSTF Tools transport. Local audio-analysis/2 is a reference example, not an adopted external operation.
2. Bind request ID, expiring source handle, half-open source frames, channel, conditions and detail level to a verified snapshot. Run local DSP. Reject paths and arbitrary code. For device input retain capture-clock mapping and gaps.
3. Return analysis ID, revision, conditions, units, processed ranges, gaps with reasons and evidence for unavailable estimates. Confidence stays null without support. Source Tick requires score, PPQ, tempo and origin mapping. Return only authorized summaries or bounded pages. Keep audio local by default.
4. Distinguish expiration, stale sources, denial, unsupported requests and cancellation. Keep analysis read-only, proposals separate and application subject to approval. Verify parity with local results, partial coverage, denial, cancellation and absence of audio transfer.

## Español

Un dispositivo podría pedir marcadores de ataque y una herramienta de un LLM consultar dónde faltó el tono. EXT indica dispositivos. El LLM usaría otra vía mediada por el anfitrión. Ambas están previstas. No hay captura, transmisión ni ejecución de modelos aquí.

1. Verificar permisos y negociar versión, análisis, frecuencias, canales, límites y cancelación. Considerar OSTF Tools. El ejemplo local audio-analysis/2 no es una operación externa adoptada.
2. Vincular ID de solicitud, referencia temporal a la fuente, intervalo semiabierto de fotogramas, canal, condiciones y detalle a una versión verificada. Ejecutar DSP local. Rechazar rutas y código arbitrario. Conservar reloj de captura y huecos del dispositivo.
3. Devolver ID de análisis, versión, condiciones, unidades, intervalos procesados, motivos de omisión y evidencia sobre estimaciones ausentes. Confianza nula sin respaldo. Source Tick requiere partitura, PPQ, tempo y origen. Entregar solo resúmenes autorizados o páginas limitadas. Por defecto el audio permanece local.
4. Distinguir caducidad, cambios de fuente, denegación, incompatibilidad y cancelación. Separar análisis de solo lectura, propuesta y aplicación aprobada. Verificar equivalencia local, resultados parciales, denegación, cancelación y ausencia de transmisión de audio.

## 简体中文

外部设备可请求选区起音标记，LLM工具可查询哪些区间无法估计音高。EXT仅指设备，LLM通过宿主中介的另一条路径调用。两者均在规划中，尚未实现采集、传输或模型运行。

1. 宿主检查权限，协商操作版本、分析类型、采样率、声道、预算及取消能力。考虑复用OSTF Tools。audio-analysis/2是本地参考示例，尚未成为正式外部操作。
2. 将请求ID、限时音源引用、原始帧半开区间、声道、条件和明细级别绑定到已核验的快照。由本地DSP分析，拒绝路径和任意代码。设备输入保留采集时钟映射和缺口。
3. 返回分析ID、音源版本、条件、单位、已处理区间、未分析原因及无法估计的依据。无依据时置信度为null。Source Tick需确认乐谱、PPQ、速度和原点映射。仅返回授权摘要或有界分页，默认不外传音频。
4. 区分过期、音源变更、拒绝、不支持和取消。只读分析、编辑建议与批准后的应用分开。核对本地结果一致性、部分覆盖、拒绝、取消及无音频外传。
