<a id="project-a-standalone-draft-score-to-54"></a>
# 単体の試作Scoreを5.4に投影する

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/draft-core-baseline-projection.md) [![日本語](../../../../images/nav/lang-ja.svg)](draft-core-baseline-projection.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/draft-core-baseline-projection.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-core-baseline-projection.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/draft-core-baseline-projection.md)



現在の独自のデザインのスコアバイトと入力と出力バイトの制限を提供します。5.4 アーティファクトとしての生産を保存します。

```js
import { projectDraftCoreToBaseline } from "../../sdk/typescript/dist/index.js";
const result = await projectDraftCoreToBaseline(draftBytes, 4 * 1024 * 1024);
const baselineBytes = result.output.copyBytes();
```

```python
from ostf_sdk import project_draft_core_to_baseline

result = project_draft_core_to_baseline(draft_bytes, 4 * 1024 * 1024)
baseline_bytes = result.output.copy_bytes()
```

5.4 バージョンのトークンは、通常の JSON ストリーム スピリングを使用します。現在のプロジェクトは、オリジナルのアーティファクトとして利用可能です。

<a id="project-a-package"></a>
## プロジェクトパッケージ

プロジェクトDraftOstfpToBaseline(draftBytes、制限)を TypeScript で使用するか、または project_draft_ostfp_to_baseline(draft_bytes、制限)を Python で通常のアーカイブ制限で使用します。出力を別々の OSTFP ファイルに書き込む。結果には、ベースラインファイルから無視された歴史入力のIDが含まれます。オリジナルのZIPプロジェクトは、これらのエントリーがオリジナルで利用可能である。

準備済みのレンダーがプロジェクトされるとき、その org.ostf.render-baseline-projection 拡張子を読んで、保存された ZIP プロジェクトにリダーのソースを表示します。ソースアーカイブアイデンティティを使用して、正確なアーカイブを選択します。アクティブベースラインのスコアピンは、新しいレンダーレコードに属しています。

プロジェクトされたレンダーを確認するには、ベースラインビット、ベースライン制限、プロジェクトされたレンダーID、正確なデザインビット、およびデザイン制限を参照して、BaselineAudioRenderProjectionまたは verify_baseline_audio_render_projection を確認します。これは、ZIPベースラインが同一のメンバーと再包装された場合でも、提供されたプロジェクトに対するプロジェクションをチェックします。

同じパッケージ内の複数のレンダー申告の場合、バルセロナのレンダープロジェクションを有効にするか、同じ2つのアーカイブと制限を持つ_baseline_audio_render_projectionsを有効にするか、選択したレンダーIDを無視します。検査と診断の両方を確認する。

パッケージをプロジェクトする前に、インスペクトDraftOstfpBaselineCompanions またはインスペクト_draft_ostfp_baseline_companions をプロジェクトビットと ZIP 制限で呼び出してください。各ブロッカーをそのメンバーのパス、役割、理由を使用して報告し、その後、互換性のあるツールのためのオリジナルのデザインを保存します。

ブロックされた文書をアーカイブするには、 extractDraftOstfpBaselineBlockedCompanions(draftBytes、限界、maxExtractedBytes)または extract_draft_ostfp_baseline_blocked_companions(draft_bytes、限界、max_extracted_bytes)を呼びます。返信されたすべてのエントリーとオリジナルの ZIP アイデンティティを保持し、呼び出し者が選択した目的地に entry.bytes を書きます。入力アイデンティティを保存後のバイトに対して確認します。

独自の配布 0.7 準備されたスナップショットを書くには、保存されたプロジェクト ZIP とスナップショット、正確にプロジェクトされた 5.4 スコアバイト、および { 参加者Id: "ホスト", タイプ: "ヒューマン", 割り当てられたTrackIds: ["Lead"] などの参加記録を提供します。プロジェクトの権限IDと、プロジェクトスコアに存在するトラックIDを使用します。返品された訪問アンカーを、将来の参照のためのソースアイデンティティと保管します。

添付されたプロジェクトの準備セッションを含むパッケージの場合、プロジェクトDraftOstfpToBaseline に { 準備セッション: { 参加者、 maxDocumentBytes: 4096 } を移動するか、準備_session=BaselinePreparedSessionProjection(参加者、 4096) に project_draft_ostfp_to_baseline に移動します。準備済みセッションまたは準備済みセッションは、ソース Visit anchor を保存するために結果に記載されています。

verifyBaselinePreparedSessionProjectionまたは verify_baseline_prepared_session_projection を使用して、両方の ZIP、その制限およびオリジナルのロスターオプションでパッケージを独立してチェックします。変更されたトラック任務は、セッションメンバーに不一致を生み出します。

プロジェクションの後、著者を呼び出しBaselineProjectionProvenance または author_baseline_projection_provenance と ZIP とその限界。draft.ostfp と baseline.ostfp などの別々のロケーションを設定し、適用される場合、同じ準備セッションオプションを使用します。結果レポートを ZIP と別々に保存します。

閉鎖された音楽のスナップショットのために、作家を呼びますBaselineGenerationContext with { id: "generation.new", contextId: "active", snapshotUri: "snapshot.ostfp", maxDocumentBytes: 4096 }。Python では, author_baseline_generation_context と identifier, context_id, snapshot_uri と max_document_bytes を使用します。返品されたスナップショットバイトを、独立したコンテキストドキュメントの隣に保管します。

5.4 親に新しいコンテキストを追加するには、BASelineGenerationContext を追加するか、ZIP の独立したスナップショットと一致するAdd_baseline_generation_context を追加します。Generation/context.json や Generation/snapshot.ostfp などの別々の未使用のルートを選択し、Generation-snapshot のような資産 ID を選択します。返品した親 ZIP を別々に保存します。

5.4 親を独立して確認するには、BaselineActiveGenerationContext を有効にするか、別々の親とスナップショットの制限で_baseline_active_generation_context を有効にするかを呼びます。メンバーの診断パスと指標を使用して、破損した文脈参照を報告します。

プロジェクトをプロジェクト生成および再生可能性の証拠にもかかわらず、 maxArchivedEvidenceBytes または max_archived_evidence_bytes を選択します。返品されたアーカイブのエントリーをオリジナルのZIPで保存します。同じアーカイブ制限を使用して、ベースラインプロジェクション出身レポートを発行します。

同じアーカイブ制限をレンダーまたは準備セッション確認者に渡す。新しく作成された世代証明書を親に付属する前に、プロジェクトされたZIPのスナップショットを確認して保存し、保存したスナップショットと親が別々に識別できるようにします。
<a id="distributed-session-lifecycle"></a>
## 配布セッションライフサイクル

スコアをプロジェクトした後、その正確なバイトを `projectDraftSessionLifecycleToBaseline`」スタートと停止のライフサイクルでは、ホストが両方の観察を持っている場合、証拠シリーズがこの形状を持つことができます。

```json
[
  {"eventId": "start", "uncertaintyMs": 2},
  {"eventId": "stop", "effectivePerformanceTick": 960}
]
```

返品された準備されたスナップショットとイベントは、新しいセッションIDを共有します。関連するオリジナルプロジェクトの記録は、監査のために利用可能である。

再発行された国家イベントを申請する前に検証するには、電話をかけます。 `inspectBaselineSessionStateEvent(scoreBytes, trustedSnapshotBytes, eventBytes, scoreLimit, documentLimit, authorityId, currentRevision)`」ホストの認証されたアイデンティティと現在のレビューを通過します。ホストの状態認証への入力として、結果の包装検査を使用します。

地元の持続可能なストレージのために、再発行された準備されたスナップショットと正確なスコアで名称スペースを開始します。同時に1件の事実を確認する。

```js
await initializeBaselineSessionHistory(storage, namespace, storageLimit, baselineScore,
  projected.output.copyBytes(), limits, documentLimit, authorityId);
const result = await commitBaselineSessionStateEvent(storage, namespace, storageLimit,
  projected.events[0].output.copyBytes(), limits, documentLimit, authorityId);
```

イベントを呼び出し者に告白する前に、ストレージ結果を使用します。返ってくるなら `conflict`現在の歴史を読んで、受賞した更新を評価します。
