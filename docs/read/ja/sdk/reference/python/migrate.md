<a id="python--read-lite-and-convert-formats"></a>
# Python · Liteファイルを読み、版や形式を変換する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/migrate.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/migrate.md)



Liteファイルを読み、版や形式を変換する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [append_candidate_history_snapshot](#append_candidate_history_snapshot) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [author_baseline_projection_provenance](#author_baseline_projection_provenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [author_migrated_generation_context](#author_migrated_generation_context) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [author_migrated_generation_request](#author_migrated_generation_request) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [author_migrated_reproducibility_subject](#author_migrated_reproducibility_subject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。 | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [BaselineAudioRenderProjectionValidation](#baselineaudiorenderprojectionvalidation) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselineAudioRenderProjectionVerification](#baselineaudiorenderprojectionverification) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [BaselinePreparedSessionProjectionVerification](#baselinepreparedsessionprojectionverification) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [BaselineProjectionProvenance](#baselineprojectionprovenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [CandidateAudioRenderMigrationVerification](#candidateaudiorendermigrationverification) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [CandidateOstfpMigration](#candidateostfpmigration) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [collapse_to_lite](#collapse_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [ConversionResult](#conversionresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_core_to_lite](#convert_core_to_lite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convert_core_to_lite_result](#convert_core_to_lite_result) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_lite_to_core](#convert_lite_to_core) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [convert_ostfp_to_lite](#convert_ostfp_to_lite) | パッケージの譜面をLiteで渡せるか調べたい。 | ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。 |
| [convert_ostfp_to_lite_result](#convert_ostfp_to_lite_result) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationValidation](#draftaudiorendermigrationvalidation) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationVerification](#draftaudiorendermigrationverification) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceInspection](#draftaudiorenderprovenanceinspection) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftCoreBaselineProjection](#draftcorebaselineprojection) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [DraftHistoryProjectInspection](#drafthistoryprojectinspection) | プロジェクト履歴に入っている5.4資料を開きたい。 | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [DraftHistorySnapshotInspection](#drafthistorysnapshotinspection) | 編集直前の草案プロジェクトを履歴から開きたい。 | 対象のスナップショットを指定して、内容を検査できる。 |
| [DraftOstfpBaselineCompanionBlocker](#draftostfpbaselinecompanionblocker) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineCompanionInspection](#draftostfpbaselinecompanioninspection) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineProjection](#draftostfpbaselineprojection) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [DraftOstfpBlockedCompanion](#draftostfpblockedcompanion) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [DraftOstfpBlockedCompanionExtraction](#draftostfpblockedcompanionextraction) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [expand_lite](#expand_lite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [expand_lite_bytes](#expand_lite_bytes) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [extract_draft_ostfp_baseline_blocked_companions](#extract_draft_ostfp_baseline_blocked_companions) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [extract_ostfp_migration_evidence](#extract_ostfp_migration_evidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [extract_ostfp_migration_review_companions](#extract_ostfp_migration_review_companions) | 移行後に人のレビューが必要な付随資料を保管したい。 | 参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。 |
| [HistoricalGenerationCandidate](#historicalgenerationcandidate) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationContext](#historicalgenerationcontext) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationRequest](#historicalgenerationrequest) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [inspect_draft_audio_render_provenance](#inspect_draft_audio_render_provenance) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [inspect_draft_history_project](#inspect_draft_history_project) | プロジェクト履歴に入っている5.4資料を開きたい。 | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [inspect_draft_history_snapshot](#inspect_draft_history_snapshot) | 編集直前の草案プロジェクトを履歴から開きたい。 | 対象のスナップショットを指定して、内容を検査できる。 |
| [inspect_draft_ostfp_baseline_companions](#inspect_draft_ostfp_baseline_companions) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [inspect_migrated_generation_lineage](#inspect_migrated_generation_lineage) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [LiteCollapseError](#litecollapseerror) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseIssue](#litecollapseissue) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseReason](#litecollapsereason) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteConversionLocations](#liteconversionlocations) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteCoreConversion](#litecoreconversion) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteExpansion](#liteexpansion) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [LiteOmittedSongField](#liteomittedsongfield) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [LiteWindowNote](#litewindownote) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [matches_migration_history_member](#matches_migration_history_member) | 取り出した履歴ファイルが記録どおりの原本か確かめたい。 | 宣言された識別情報と実際のバイト列との一致を判定できる。 |
| [migrate_core_to_native_draft](#migrate_core_to_native_draft) | 5.4の単体譜面を6.0草案の対応形式へ移したい。 | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [migrate_core_with_supplied_resources](#migrate_core_with_supplied_resources) | 旧版のスコアと手元の録音を一緒に移行したい | すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。 |
| [migrate_draft_core_to_candidate](#migrate_draft_core_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrate_draft_ostfp_to_candidate](#migrate_draft_ostfp_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrate_ostfp_to_native_draft](#migrate_ostfp_to_native_draft) | 5.4プロジェクトから草案形式のパッケージを作りたい。 | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [MigratedGenerationContext](#migratedgenerationcontext) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [MigratedGenerationRequest](#migratedgenerationrequest) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [MigratedReproducibilitySubject](#migratedreproducibilitysubject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。 | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [MusicXmlTempoError](#musicxmltempoerror) | MusicXMLのテンポ取り込みが失敗した理由を特定したい | コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。 |
| [NativeCoreMigration](#nativecoremigration) | 5.4の単体譜面を6.0草案の対応形式へ移したい。 | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [NativeOstfpMigration](#nativeostfpmigration) | 5.4プロジェクトから草案形式のパッケージを作りたい。 | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [NativeOstfpMigrationPlan](#nativeostfpmigrationplan) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。 | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [OstfpGenerationReissuePlan](#ostfpgenerationreissueplan) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [OstfpMigrationEvidence](#ostfpmigrationevidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceBinding](#ostfpmigrationevidencebinding) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceExtraction](#ostfpmigrationevidenceextraction) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceResource](#ostfpmigrationevidenceresource) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [plan_native_ostfp_migration](#plan_native_ostfp_migration) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。 | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [plan_ostfp_generation_reissue](#plan_ostfp_generation_reissue) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [preview_musicxml_initial_tempo](#preview_musicxml_initial_tempo) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [preview_musicxml_ostfp_repeat](#preview_musicxml_ostfp_repeat) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [preview_musicxml_repeat](#preview_musicxml_repeat) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [project_candidate_core_to_baseline](#project_candidate_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_candidate_ostfp_to_baseline](#project_candidate_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_core_to_lite](#project_core_to_lite) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [project_draft_core_to_baseline](#project_draft_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_draft_ostfp_to_baseline](#project_draft_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_ostfp_to_lite](#project_ostfp_to_lite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [project_ostfp_to_score](#project_ostfp_to_score) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [read_lite_note_window](#read_lite_note_window) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [restore_candidate_history_snapshot](#restore_candidate_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_candidate_migration_source](#restore_candidate_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [restore_draft_history_snapshot](#restore_draft_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_draft_migration_source](#restore_draft_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [RestoredDraftMigrationSource](#restoreddraftmigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [ScoreProjection](#scoreprojection) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [stage_musicxml_initial_tempo](#stage_musicxml_initial_tempo) | 確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい | 2つの入力を照合し、省略の許可に従って候補と変換報告を返す。 |
| [stage_musicxml_ostfp_repeat](#stage_musicxml_ostfp_repeat) | 確認済みのMusicXMLの反復をOSTFPに反映したい | 承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。 |
| [stage_musicxml_repeat](#stage_musicxml_repeat) | 確認済みのMusicXMLの反復をCoreの再生順に反映したい | 3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。 |
| [validate_baseline_audio_render_projections](#validate_baseline_audio_render_projections) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [validate_draft_audio_render_migrations](#validate_draft_audio_render_migrations) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [validate_draft_audio_render_score_edits](#validate_draft_audio_render_score_edits) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [verify_baseline_audio_render_projection](#verify_baseline_audio_render_projection) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [verify_baseline_prepared_session_projection](#verify_baseline_prepared_session_projection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [verify_candidate_audio_render_migration](#verify_candidate_audio_render_migration) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [verify_draft_audio_render_migration](#verify_draft_audio_render_migration) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [verify_draft_audio_render_score_edit](#verify_draft_audio_render_score_edit) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |

## append_candidate_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#append_candidate_history_snapshot)

**使う場面**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

入力候補者ZIP自体を名称チェックポイントとして追加します。

~~~python
append_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str) -> RestoredDraftMigrationSource
~~~

**呼び出し方** `append_candidate_history_snapshot(source, limits, history_id, path)`

**戻り値** `RestoredDraftMigrationSource`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L484) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## author_baseline_projection_provenance

[EN](../../../../en/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [ES](../../../../es/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_baseline_projection_provenance)

**使う場面**　5.4へ投影した資料の由来を第三者に示したい。

**得られるもの**　投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

プロジェクションを再生した後、 5.4 ビットの正確な外部出身レポートを書く。

~~~python
author_baseline_projection_provenance(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, identifier: str, draft_uri: str, baseline_uri: str, max_document_bytes: int, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> BaselineProjectionProvenance
~~~

**呼び出し方** `author_baseline_projection_provenance(baseline_source, baseline_limits, draft_source, draft_limits, identifier=identifier, draft_uri=draft_uri, baseline_uri=baseline_uri, max_document_bytes=max_document_bytes, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値** `BaselineProjectionProvenance`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1764) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_migrated_generation_context

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_generation_context) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_generation_context) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_generation_context)

**使う場面**　移行した曲を新しい生成依頼の入力にしたい。

**得られるもの**　過去のスナップショットと照合された新しいContextを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

確認された歴史的な音楽のスナップショットを移住し、新しい外部プロジェクトコンテキストを書く。

~~~python
author_migrated_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits, *, source_context_id: str, context_id: str, max_document_bytes: int) -> MigratedGenerationContext
~~~

**呼び出し方** `author_migrated_generation_context(source, limits, snapshot_limits, source_context_id=source_context_id, context_id=context_id, max_document_bytes=max_document_bytes)`

**戻り値** `MigratedGenerationContext`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L263) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1533)

## author_migrated_generation_request

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_generation_request) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_generation_request) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_generation_request)

**使う場面**　移行後のContextに対応する生成依頼を発行したい。

**得られるもの**　新しいRequestと以前の依頼への系譜を区別して保持できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

検証された移住コンテキストから新しいリクエストを書き、別々に返信ラインを書きます。

~~~python
author_migrated_generation_request(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> MigratedGenerationRequest
~~~

**呼び出し方** `author_migrated_generation_request(source, limits, draft, draft_limits, context, max_document_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**戻り値** `MigratedGenerationRequest`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L352) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1567)

## author_migrated_reproducibility_subject

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject)

**使う場面**　ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。

**得られるもの**　古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

歴史における基本的な観察を保存し、移民の主題に対する未知の主張を著者にします。

~~~python
author_migrated_reproducibility_subject(source: bytes | bytearray, limits: OstfpLimits, *, document_path: str, claim_id: str, max_document_bytes: int) -> MigratedReproducibilitySubject
~~~

**呼び出し方** `author_migrated_reproducibility_subject(source, limits, document_path=document_path, claim_id=claim_id, max_document_bytes=max_document_bytes)`

**戻り値** `MigratedReproducibilitySubject`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1327) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1419)

## BaselineAudioRenderProjectionValidation

[EN](../../../../en/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation)

**使う場面**　5.4に投影したレンダーを再現して照合したい。

**得られるもの**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
BaselineAudioRenderProjectionValidation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `verified: tuple[BaselineAudioRenderProjectionVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1642)

## BaselineAudioRenderProjectionVerification

[EN](../../../../en/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification)

**使う場面**　5.4に投影したレンダーを再現して照合したい。

**得られるもの**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
BaselineAudioRenderProjectionVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `render_id: str` | — |
| `source_render_id: str` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `production_path: str` | — |

**この型を使う操作** [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1633)

## BaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselinepreparedsessionprojection)

**使う場面**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
BaselinePreparedSessionProjection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `participants: Sequence[dict[str, object]]` | — |
| `max_document_bytes: int` | — |

**この型を使う操作** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) · [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) · [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) · [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1492) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## BaselinePreparedSessionProjectionVerification

[EN](../../../../en/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [ES](../../../../es/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification)

**使う場面**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
BaselinePreparedSessionProjectionVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `baseline_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `session_identity: ArtifactIdentity` | — |
| `source_session_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**この型を使う操作** [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1731)

## BaselineProjectionProvenance

[EN](../../../../en/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineprojectionprovenance)

**使う場面**　5.4へ投影した資料の由来を第三者に示したい。

**得られるもの**　投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
BaselineProjectionProvenance
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `report: ByteSequence` | — |
| `report_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**この型を使う操作** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1756)

## CandidateAudioRenderMigrationVerification

[EN](../../../../en/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [ES](../../../../es/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification)

**使う場面**　候補形式に移行したレンダーの根拠を確認したい。

**得られるもの**　履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
CandidateAudioRenderMigrationVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `source_history_id: str` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**この型を使う操作** [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1294)

## CandidateOstfpMigration

[EN](../../../../en/sdk/reference/python/migrate.md#candidateostfpmigration) · [ES](../../../../es/sdk/reference/python/migrate.md#candidateostfpmigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#candidateostfpmigration)

**使う場面**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
CandidateOstfpMigration
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**この型を使う操作** [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1172)

## collapse_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#collapse_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#collapse_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#collapse_to_lite)

**使う場面**　通常の譜面をLiteファイルに変換して共有したい。

**得られるもの**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

単一のコア JSON 値が崩壊すると、再拡張が完全に再生する場合にのみ。

~~~python
collapse_to_lite(value: object, max_events: int) -> dict[str, object]
~~~

**呼び出し方** `collapse_to_lite(value, max_events)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L493) · [操作の契約](../../API_REFERENCE.md#lite-expansion)

## ConversionResult

[EN](../../../../en/sdk/reference/python/migrate.md#conversionresult) · [ES](../../../../es/sdk/reference/python/migrate.md#conversionresult) · [ZH](../../../../zh/sdk/reference/python/migrate.md#conversionresult)

**使う場面**　CoreからLiteへの変換結果をアプリの画面に表示したい。

**得られるもの**　完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

対象範囲を定めた変換の結果と、その操作に対応するレポート。

~~~python
ConversionResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `status: Literal['complete', 'partial', 'rejected']` | — |
| `candidate: ByteSequence \| None` | — |
| `report: dict[str, object]` | — |

**この型を使う操作** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L682) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convert_core_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#convert_core_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_core_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_core_to_lite)

**使う場面**　通常の譜面をLiteファイルに変換して共有したい。

**得られるもの**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

正確な論理回路認証の後、単一のコアバイトをLiteに変換します。

~~~python
convert_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**呼び出し方** `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**戻り値** `LiteCoreConversion`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L53) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4188)

## convert_core_to_lite_result

[EN](../../../../en/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_core_to_lite_result)

**使う場面**　CoreからLiteへの変換結果をアプリの画面に表示したい。

**得られるもの**　完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

CoreスコアのLite候補または構造上の拒否報告を返します。

~~~python
convert_core_to_lite_result(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**呼び出し方** `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**戻り値** `ConversionResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L690) · [操作の契約](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/result.py#L25)

## convert_lite_to_core

[EN](../../../../en/sdk/reference/python/migrate.md#convert_lite_to_core) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_lite_to_core) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_lite_to_core)

**使う場面**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

リットの拡張をシリアル化し、両方の正確なアーティファクトを特定します。

~~~python
convert_lite_to_core(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**呼び出し方** `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**戻り値** `LiteCoreConversion`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L42) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../examples/sdk/workshop/arrange.py#L27)

## convert_ostfp_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_ostfp_to_lite)

**使う場面**　パッケージの譜面をLiteで渡せるか調べたい。

**得られるもの**　ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトのアイデンティティを保存するために、または明示的に配布可能なウラッパーを特定するために、誰も行わない。

~~~python
convert_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**呼び出し方** `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, locations=locations)`

**戻り値** `LiteCoreConversion`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L123) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4343)

## convert_ostfp_to_lite_result

[EN](../../../../en/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result)

**使う場面**　OSTFPからLiteへの変換で残せない要素を確認したい。

**得られるもの**　変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトアーカイブのLite候補または構造上の拒否報告を返します。

~~~python
convert_ostfp_to_lite_result(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**呼び出し方** `convert_ostfp_to_lite_result(source, limits, wrapper_project_id, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**戻り値** `ConversionResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L704) · [操作の契約](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/result.py#L39)

## DraftAudioRenderMigrationDiagnostic

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic)

**使う場面**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftAudioRenderMigrationDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L565)

## DraftAudioRenderMigrationValidation

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation)

**使う場面**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftAudioRenderMigrationValidation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `verified: tuple[DraftAudioRenderMigrationVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) · [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L573)

## DraftAudioRenderMigrationVerification

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationverification)

**使う場面**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftAudioRenderMigrationVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `render_id: str` | — |
| `original_render_id: str` | — |
| `source_history_id: str` | — |
| `production_path: str` | — |
| `history_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**この型を使う操作** [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) · [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L533)

## DraftAudioRenderProvenanceDiagnostic

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic)

**使う場面**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftAudioRenderProvenanceDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `hop_index: int` | — |
| `render_id: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L813)

## DraftAudioRenderProvenanceHop

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop)

**使う場面**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftAudioRenderProvenanceHop
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `kind: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L808)

## DraftAudioRenderProvenanceInspection

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection)

**使う場面**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftAudioRenderProvenanceInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `status: str` | — |
| `hops: tuple[DraftAudioRenderProvenanceHop, ...]` | — |
| `render_id: str` | — |
| `history_archive_bytes: int` | — |
| `history_expanded_bytes: int` | — |
| `diagnostic: DraftAudioRenderProvenanceDiagnostic \| None` | — |

**この型を使う操作** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L819)

## DraftAudioRenderProvenanceLimits

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits)

**使う場面**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftAudioRenderProvenanceLimits
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `history_limits: OstfpLimits` | — |
| `max_hops: int` | — |
| `max_total_archive_bytes: int` | — |
| `max_total_expanded_bytes: int` | — |

**この型を使う操作** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L800)

## DraftCoreBaselineProjection

[EN](../../../../en/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftcorebaselineprojection)

**使う場面**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~python
DraftCoreBaselineProjection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作** [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) · [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1006)

## DraftHistoryProjectInspection

[EN](../../../../en/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#drafthistoryprojectinspection)

**使う場面**　プロジェクト履歴に入っている5.4資料を開きたい。

**得られるもの**　履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftHistoryProjectInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpMigrationSource` | — |
| `evidence_profiles: tuple[MigrationProfileDeclaration, ...]` | — |

**この型を使う操作** [inspect_draft_history_project](migrate.md#inspect_draft_history_project)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L410)

## DraftHistorySnapshotInspection

[EN](../../../../en/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#drafthistorysnapshotinspection)

**使う場面**　編集直前の草案プロジェクトを履歴から開きたい。

**得られるもの**　対象のスナップショットを指定して、内容を検査できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftHistorySnapshotInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpInspection` | — |

**この型を使う操作** [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L461)

## DraftOstfpBaselineCompanionBlocker

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker)

**使う場面**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftOstfpBaselineCompanionBlocker
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `path: str` | — |
| `role: str` | — |
| `version: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

**この型を使う操作** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1380)

## DraftOstfpBaselineCompanionInspection

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection)

**使う場面**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftOstfpBaselineCompanionInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `blockers: tuple[DraftOstfpBaselineCompanionBlocker, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1390)

## DraftOstfpBaselineProjection

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselineprojection)

**使う場面**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftOstfpBaselineProjection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |
| `omitted_history_ids: tuple[str, ...]` | — |
| `prepared_session: BaselinePreparedSession \| None` | — |
| `archived_evidence: tuple['DraftOstfpBlockedCompanion', ...]` | — |

**この型を使う操作** [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1368)

## DraftOstfpBlockedCompanion

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpblockedcompanion)

**使う場面**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftOstfpBlockedCompanion
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `blocker: _CompanionBlocker` | — |
| `bytes: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1432)

## DraftOstfpBlockedCompanionExtraction

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction)

**使う場面**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftOstfpBlockedCompanionExtraction
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `entries: tuple[DraftOstfpBlockedCompanion[_CompanionBlocker], ...]` | — |
| `extracted_bytes: int` | — |
| `scope: str` | — |

**この型を使う操作** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1439)

## expand_lite

[EN](../../../../en/sdk/reference/python/migrate.md#expand_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#expand_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#expand_lite)

**使う場面**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

![4小節のコード進行を譜面上のtickに配置したコード譜](../../../../../images/api/ja/chord-chart.svg)

Liteの4小節をCoreに展開すると、Am・F・C・Gが1小節ずつ、各3840 tick続きます。開始位置と長さを使ってコード名を表示できます。

JSON の論理値を呼び出しによって選択された出力イベント制限の下で拡張します。

~~~python
expand_lite(value: object, max_events: int) -> dict[str, object]
~~~

**呼び出し方** `expand_lite(value, max_events)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L355) · [操作の契約](../../API_REFERENCE.md#lite-expansion)

## expand_lite_bytes

[EN](../../../../en/sdk/reference/python/migrate.md#expand_lite_bytes) · [ES](../../../../es/sdk/reference/python/migrate.md#expand_lite_bytes) · [ZH](../../../../zh/sdk/reference/python/migrate.md#expand_lite_bytes)

**使う場面**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

限られたLite UTF-8バイトを拡張し、正確なオリジナルのアーティファクトを保存します。

~~~python
expand_lite_bytes(source: bytes | bytearray, max_byte_length: int, max_events: int) -> LiteExpansion
~~~

**呼び出し方** `expand_lite_bytes(source, max_byte_length, max_events)`

**戻り値** `LiteExpansion`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L21) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../examples/sdk/first-chart/chart.py#L11)

## extract_draft_ostfp_baseline_blocked_companions

[EN](../../../../en/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions)

**使う場面**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ブロックされたパートナーバイトを正確なソースZIPアイデンティティとともに保存します。

~~~python
extract_draft_ostfp_baseline_blocked_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]
~~~

**呼び出し方** `extract_draft_ostfp_baseline_blocked_companions(source, limits, max_extracted_bytes)`

**戻り値** `DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1447) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## extract_ostfp_migration_evidence

[EN](../../../../en/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence)

**使う場面**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

移住計画のための明確なリハビリを必要とする正確なベースライン証拠メンバーを読む。

~~~python
extract_ostfp_migration_evidence(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationEvidenceExtraction
~~~

**呼び出し方** `extract_ostfp_migration_evidence(source, limits)`

**戻り値** `OstfpMigrationEvidenceExtraction`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L107) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1397)

## extract_ostfp_migration_review_companions

[EN](../../../../en/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions)

**使う場面**　移行後に人のレビューが必要な付随資料を保管したい。

**得られるもの**　参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトの再結合前に検討する必要がある正確なベースラインメンバーを抽出します。

~~~python
extract_ostfp_migration_review_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[MigrationBlocker]
~~~

**呼び出し方** `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)`

**戻り値** `DraftOstfpBlockedCompanionExtraction[MigrationBlocker]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1457) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L3428)

## HistoricalGenerationCandidate

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationcandidate)

**使う場面**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
HistoricalGenerationCandidate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `candidate_id: str` | — |
| `request_id: str \| None` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `output: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L156)

## HistoricalGenerationContext

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationcontext) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationcontext)

**使う場面**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
HistoricalGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `context_id: str` | — |
| `was_active: bool` | — |
| `project_resource_id: str` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L138)

## HistoricalGenerationRequest

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationrequest) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationrequest)

**使う場面**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
HistoricalGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `request_id: str` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L148)

## inspect_draft_audio_render_provenance

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance)

**使う場面**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

独立と累積的な歴史の限界の下で一人のレンダーの宣言されたチェーンをフォローします。

~~~python
inspect_draft_audio_render_provenance(draft: OstfpInspection, render_id: str, limits: DraftAudioRenderProvenanceLimits) -> DraftAudioRenderProvenanceInspection
~~~

**呼び出し方** `inspect_draft_audio_render_provenance(draft, render_id, limits)`

**戻り値** `DraftAudioRenderProvenanceInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L828) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_project

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_history_project) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_history_project) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_history_project)

**使う場面**　プロジェクト履歴に入っている5.4資料を開きたい。

**得られるもの**　履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

明確に独立したZIP制限の下で1つの歴史的なベースラインプロジェクトを開設。

~~~python
inspect_draft_history_project(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistoryProjectInspection
~~~

**呼び出し方** `inspect_draft_history_project(draft, history_id, limits)`

**戻り値** `DraftHistoryProjectInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L416) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_history_snapshot)

**使う場面**　編集直前の草案プロジェクトを履歴から開きたい。

**得られるもの**　対象のスナップショットを指定して、内容を検査できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

独立したZIP制限の下で記録された1つの事前編集プロジェクトを明確に開く。

~~~python
inspect_draft_history_snapshot(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistorySnapshotInspection
~~~

**呼び出し方** `inspect_draft_history_snapshot(draft, history_id, limits)`

**戻り値** `DraftHistorySnapshotInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L466) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_ostfp_baseline_companions

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions)

**使う場面**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ベースラインパッケージを構築せずに同伴の互換性をチェックします。

~~~python
inspect_draft_ostfp_baseline_companions(source: bytes | bytearray, limits: OstfpLimits) -> DraftOstfpBaselineCompanionInspection
~~~

**呼び出し方** `inspect_draft_ostfp_baseline_companions(source, limits)`

**戻り値** `DraftOstfpBaselineCompanionInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1421) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_migrated_generation_lineage

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage)

**使う場面**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

新しいプロジェクトのコンテキスト証拠を1つの明示的に選択された歴史的な候補者と結びつける。

~~~python
inspect_migrated_generation_lineage(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_context_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits) -> dict[str, object]
~~~

**呼び出し方** `inspect_migrated_generation_lineage(source, limits, draft, draft_limits, context, max_context_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L289) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1545)

## LiteCollapseError

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapseerror) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapseerror) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapseerror)

**使う場面**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite)

~~~python
LiteCollapseError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, pointer: str, reason: LiteCollapseReason, document_path: str \| None=None, issues: tuple[LiteCollapseIssue, ...] \| None=None, truncated: bool=False) -> None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L472) · [操作の契約](../../API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapseissue) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapseissue) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapseissue)

**使う場面**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite)

~~~python
LiteCollapseIssue
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `pointer: str` | — |
| `reason: LiteCollapseReason` | — |
| `document_path: str \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L463)

## LiteCollapseReason

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapsereason) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapsereason) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapsereason)

**使う場面**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite)

~~~python
LiteCollapseReason = Literal['outside-subset', 'source-member', 'missing-member', 'array-length', 'different-value']
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L459)

## LiteConversionLocations

[EN](../../../../en/sdk/reference/python/migrate.md#liteconversionlocations) · [ES](../../../../es/sdk/reference/python/migrate.md#liteconversionlocations) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteconversionlocations)

**使う場面**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
LiteConversionLocations
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `source_uri: str` | — |
| `output_uri: str` | — |

**この型を使う操作** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L28) · [操作の契約](../../API_REFERENCE.md#lite-expansion)

## LiteCoreConversion

[EN](../../../../en/sdk/reference/python/migrate.md#litecoreconversion) · [ES](../../../../es/sdk/reference/python/migrate.md#litecoreconversion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecoreconversion)

**使う場面**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
LiteCoreConversion
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |
| `report: dict[str, object] \| None` | — |

**この型を使う操作** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L34)

## LiteExpansion

[EN](../../../../en/sdk/reference/python/migrate.md#liteexpansion) · [ES](../../../../es/sdk/reference/python/migrate.md#liteexpansion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteexpansion)

**使う場面**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
LiteExpansion
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `core: dict[str, object]` | — |

**この型を使う操作** [expand_lite_bytes](migrate.md#expand_lite_bytes)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L16)

## LiteOmittedSongField

[EN](../../../../en/sdk/reference/python/migrate.md#liteomittedsongfield) · [ES](../../../../es/sdk/reference/python/migrate.md#liteomittedsongfield) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteomittedsongfield)

**使う場面**　曲情報の一部を省略してLiteで交換したい。

**得られるもの**　明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
LiteOmittedSongField = Literal['subtitle', 'description', 'languages']
~~~

**この型を使う操作** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L65)

## LiteWindowNote

[EN](../../../../en/sdk/reference/python/migrate.md#litewindownote) · [ES](../../../../es/sdk/reference/python/migrate.md#litewindownote) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litewindownote)

**使う場面**　Liteファイルで、表示中の小節に重なる旋律だけを読みたい。

**得られるもの**　960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite)

~~~python
LiteWindowNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |

**この型を使う操作** [read_lite_note_window](migrate.md#read_lite_note_window)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L8)

## matches_migration_history_member

[EN](../../../../en/sdk/reference/python/migrate.md#matches_migration_history_member) · [ES](../../../../es/sdk/reference/python/migrate.md#matches_migration_history_member) · [ZH](../../../../zh/sdk/reference/python/migrate.md#matches_migration_history_member)

**使う場面**　取り出した履歴ファイルが記録どおりの原本か確かめたい。

**得られるもの**　宣言された識別情報と実際のバイト列との一致を判定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

既に結びついた歴史のメンバーとその宣言された正確なアイデンティティを比較する。

~~~python
matches_migration_history_member(member: ByteSequence, expected: ArtifactIdentity) -> bool
~~~

**呼び出し方** `matches_migration_history_member(member, expected)`

**戻り値** `bool`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L403) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## migrate_core_to_native_draft

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_core_to_native_draft)

**使う場面**　5.4の単体譜面を6.0草案の対応形式へ移したい。

**得られるもの**　移行後のCoreと元の5.4資料を識別して保管できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

5.4 コアを独立して移行し、両方の正確なアーティファクトを返します。

~~~python
migrate_core_to_native_draft(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**呼び出し方** `migrate_core_to_native_draft(source, max_byte_length)`

**戻り値** `NativeCoreMigration`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L962) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/workshop/arrange.py#L28)

## migrate_core_with_supplied_resources

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources)

**使う場面**　旧版のスコアと手元の録音を一緒に移行したい。

**得られるもの**　すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![同じ長さの2つのWAVを照合する](../../../../../images/workshop/ja/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

宣言された全素材をホストから受け取り、単体の5.4スコアを6.0へ移行します。

~~~python
migrate_core_with_supplied_resources(source: bytes | bytearray, supplied_resources: dict[str, bytes | bytearray], max_score_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L916) · [操作の契約](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [実際の呼び出し](../../../../../../examples/sdk/workshop/upgrade-with-media.py#L9)

## migrate_draft_core_to_candidate

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate)

**使う場面**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

独自のデザインコアをベースラインと互換性のあるサブセットに変換します。

~~~python
migrate_draft_core_to_candidate(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**呼び出し方** `migrate_draft_core_to_candidate(source, max_byte_length)`

**戻り値** `NativeCoreMigration`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L990) · [操作の契約](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し](../../../../../../examples/sdk/workshop/arrange.py#L29)

## migrate_draft_ostfp_to_candidate

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate)

**使う場面**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

オリジナルのZIPと変わらないメンバービートを保管して、OSTFPのスコットされたプロジェクトを変換します。

~~~python
migrate_draft_ostfp_to_candidate(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False) -> CandidateOstfpMigration
~~~

**呼び出し方** `migrate_draft_ostfp_to_candidate(source, limits, reissue_audio_renders=reissue_audio_renders)`

**戻り値** `CandidateOstfpMigration`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1180) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.py#L487)

## migrate_ostfp_to_native_draft

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft)

**使う場面**　5.4プロジェクトから草案形式のパッケージを作りたい。

**得られるもの**　対応する版へ移行したZIPを得て、後から移行元をたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

適切なベースラインパッケージのプロジェクト1移行を書き、再開します。

~~~python
migrate_ostfp_to_native_draft(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigration
~~~

**呼び出し方** `migrate_ostfp_to_native_draft(source, limits, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**戻り値** `NativeOstfpMigration`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1088) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.py#L486)

## MigratedGenerationContext

[EN](../../../../en/sdk/reference/python/migrate.md#migratedgenerationcontext) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedgenerationcontext)

**使う場面**　移行した曲を新しい生成依頼の入力にしたい。

**得られるもの**　過去のスナップショットと照合された新しいContextを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
MigratedGenerationContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `historical: HistoricalGenerationContext` | — |
| `migration: 'NativeOstfpMigration'` | — |
| `context: ByteSequence` | — |
| `context_identity: ArtifactIdentity` | — |

**この型を使う操作** [author_migrated_generation_context](migrate.md#author_migrated_generation_context)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L256)

## MigratedGenerationRequest

[EN](../../../../en/sdk/reference/python/migrate.md#migratedgenerationrequest) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedgenerationrequest)

**使う場面**　移行後のContextに対応する生成依頼を発行したい。

**得られるもの**　新しいRequestと以前の依頼への系譜を区別して保持できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
MigratedGenerationRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `lineage: dict[str, object]` | — |
| `binding: dict[str, object]` | — |
| `request: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |

**この型を使う操作** [author_migrated_generation_request](migrate.md#author_migrated_generation_request)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L345)

## MigratedReproducibilitySubject

[EN](../../../../en/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedreproducibilitysubject)

**使う場面**　ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。

**得られるもの**　古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
MigratedReproducibilitySubject
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `migration: NativeOstfpMigration` | — |
| `evidence: ByteSequence` | — |
| `evidence_identity: ArtifactIdentity` | — |
| `historical_document_identity: ArtifactIdentity` | — |

**この型を使う操作** [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1320)

## MusicXmlInitialTempoPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlinitialtempopreview)

**使う場面**　MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい。

**得られるもの**　再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

冒頭テンポ取り込みの確認情報と2つの入力の識別情報。

~~~python
MusicXmlInitialTempoPreview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `baseSha256: str` | — |
| `sourceSha256: str` | — |
| `source: dict[str, object]` | — |
| `diagnostics: list[dict[str, object]]` | — |
| `playback: dict[str, object]` | — |
| `notation: dict[str, object]` | — |

**この型を使う操作** [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L20)

## MusicXmlOstfpRepeatPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview)

**使う場面**　MusicXMLの反復をOSTFPに取り込む前に確認したい。

**得られるもの**　小節の対応、訪問順、変更するメンバーを確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

有限の再生順プラン、対象アーカイブ、参照する録音を確認する。

~~~python
MusicXmlOstfpRepeatPreview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `kind: Literal['MusicXMLRepeatPackagePreview']` | — |
| `packageSha256: str` | — |
| `changedMembers: list[str]` | — |
| `recordingReview: NotRequired[dict[str, list[dict[str, object]]]]` | — |

**この型を使う操作** [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L21)

## MusicXmlRepeatPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlrepeatpreview)

**使う場面**　MusicXMLの反復を既存のCoreに取り込む前に確認したい。

**得られるもの**　小節の対応、訪問順、3つの入力のSHA-256を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

有限の再生順の候補と、対応するXML、Core、小節対応の入力を確認します。

~~~python
MusicXmlRepeatPreview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `kind: Literal['MusicXMLRepeatImportPreview']` | — |

**この型を使う操作** [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L31) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlTempoError

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmltempoerror) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmltempoerror) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmltempoerror)

**使う場面**　MusicXMLのテンポ取り込みが失敗した理由を特定したい。

**得られるもの**　コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

MusicXMLの冒頭テンポを取り込むときの診断。

~~~python
MusicXmlTempoError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `__init__(self, code: str, message: str) -> None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml.py#L18) · [操作の契約](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## NativeCoreMigration

[EN](../../../../en/sdk/reference/python/migrate.md#nativecoremigration) · [ES](../../../../es/sdk/reference/python/migrate.md#nativecoremigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativecoremigration)

**使う場面**　5.4の単体譜面を6.0草案の対応形式へ移したい。

**得られるもの**　移行後のCoreと元の5.4資料を識別して保管できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~python
NativeCoreMigration
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作** [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) · [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L908)

## NativeOstfpMigration

[EN](../../../../en/sdk/reference/python/migrate.md#nativeostfpmigration) · [ES](../../../../es/sdk/reference/python/migrate.md#nativeostfpmigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativeostfpmigration)

**使う場面**　5.4プロジェクトから草案形式のパッケージを作りたい。

**得られるもの**　対応する版へ移行したZIPを得て、後から移行元をたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
NativeOstfpMigration
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**この型を使う操作** [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1048)

## NativeOstfpMigrationPlan

[EN](../../../../en/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [ES](../../../../es/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativeostfpmigrationplan)

**使う場面**　移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。

**得られるもの**　元のZIPを変更せずに適格性や対応範囲を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
NativeOstfpMigrationPlan
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `history_identity: ArtifactIdentity` | — |
| `eligible: bool` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `reissue_audio_renders: bool` | — |
| `archive_reproducibility_path: str \| None` | — |
| `archive_generation_path: str \| None` | — |
| `archive_optional_supplement_path: str \| None` | — |
| `target_score_version: str` | — |
| `target_package_version: str` | — |

**この型を使う操作** [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L39)

## OstfpGenerationReissuePlan

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpgenerationreissueplan)

**使う場面**　古い生成依頼やContextを移行先に結び直す準備をしたい。

**得られるもの**　依頼履歴と対応する資料を確認し、再発行の対象を選べる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

~~~python
OstfpGenerationReissuePlan
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `contexts: tuple[HistoricalGenerationContext, ...]` | — |
| `requests: tuple[HistoricalGenerationRequest, ...]` | — |
| `candidates: tuple[HistoricalGenerationCandidate, ...]` | — |

**この型を使う操作** [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L166)

## OstfpMigrationEvidence

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidence)

**使う場面**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
OstfpMigrationEvidence
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `path: str` | — |
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `resources: tuple[OstfpMigrationEvidenceResource, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L94)

## OstfpMigrationEvidenceBinding

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding)

**使う場面**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
OstfpMigrationEvidenceBinding
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `asset_id: str` | — |
| `asset_path: str` | — |
| `original: ByteSequence` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L75)

## OstfpMigrationEvidenceExtraction

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction)

**使う場面**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
OstfpMigrationEvidenceExtraction
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `evidence: tuple[OstfpMigrationEvidence, ...]` | — |

**この型を使う操作** [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L102)

## OstfpMigrationEvidenceResource

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource)

**使う場面**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
OstfpMigrationEvidenceResource
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `resource_id: str` | — |
| `resource_kind: str` | — |
| `kind: str` | — |
| `uri: str` | — |
| `identity: ArtifactIdentity` | — |
| `media_type: str` | — |
| `dependencies: tuple[str, ...]` | — |
| `binding: OstfpMigrationEvidenceBinding \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L82)

## plan_native_ostfp_migration

[EN](../../../../en/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#plan_native_ostfp_migration)

**使う場面**　移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。

**得られるもの**　元のZIPを変更せずに適格性や対応範囲を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

パッケージのプロトタイプに適合性を決定し、書き込みや再結びつけることなく。

~~~python
plan_native_ostfp_migration(source: OstfpMigrationSource, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigrationPlan
~~~

**呼び出し方** `plan_native_ostfp_migration(source, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**戻り値** `NativeOstfpMigrationPlan`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L52) · [操作の契約](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L834)

## plan_ostfp_generation_reissue

[EN](../../../../en/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [ES](../../../../es/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [ZH](../../../../zh/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue)

**使う場面**　古い生成依頼やContextを移行先に結び直す準備をしたい。

**得られるもの**　依頼履歴と対応する資料を確認し、再発行の対象を選べる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

プロジェクトの証拠が再発行される前に、歴史的な世代の文脈をチェックする。

~~~python
plan_ostfp_generation_reissue(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> OstfpGenerationReissuePlan
~~~

**呼び出し方** `plan_ostfp_generation_reissue(source, limits, snapshot_limits)`

**戻り値** `OstfpGenerationReissuePlan`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L191) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1417)

## preview_musicxml_initial_tempo

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo)

**使う場面**　MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい。

**得られるもの**　再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

MusicXML 4.0の冒頭テンポをOSTF Core 6.0.0へ取り込むプレビュー。

~~~python
preview_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, measure_id: str | None=None, mark_id: str | None=None) -> MusicXmlInitialTempoPreview
~~~

**呼び出し方** `preview_musicxml_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)`

**戻り値** `MusicXmlInitialTempoPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L41) · [操作の契約](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L39)

## preview_musicxml_ostfp_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat)

**使う場面**　MusicXMLの反復をOSTFPに取り込む前に確認したい。

**得られるもの**　小節の対応、訪問順、変更するメンバーを確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

承認前に反復と変更されるOSTFPメンバーを確認する。

~~~python
preview_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, review_recordings: bool=False) -> MusicXmlOstfpRepeatPreview
~~~

**呼び出し方** `preview_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, review_recordings=review_recordings)`

**戻り値** `MusicXmlOstfpRepeatPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L116) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## preview_musicxml_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_repeat)

**使う場面**　MusicXMLの反復を既存のCoreに取り込む前に確認したい。

**得られるもの**　小節の対応、訪問順、3つの入力のSHA-256を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

MusicXML、Notation、Coreの正確な小節範囲を照合し、1つの有限の反復をプレビューします。

~~~python
preview_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str) -> MusicXmlRepeatPreview
~~~

**呼び出し方** `preview_musicxml_repeat(xml, score, mapping, plan_id=plan_id)`

**戻り値** `MusicXmlRepeatPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L188) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/test_stage_repeat_plan.py#L77)

## project_candidate_core_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_candidate_core_to_baseline)

**使う場面**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補者コアを 5.4 にプロジェクトすると、バージョンだけの再生が正確な候補者バイトを再生します。

~~~python
project_candidate_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**呼び出し方** `project_candidate_core_to_baseline(source, max_byte_length)`

**戻り値** `DraftCoreBaselineProjection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1030) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L814)

## project_candidate_ostfp_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline)

**使う場面**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

応募者パッケージをサポートされたアクティブなパートナーと固定 5.4 に設計します。

~~~python
project_candidate_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**呼び出し方** `project_candidate_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値** `DraftOstfpBaselineProjection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1504) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1684)

## project_core_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#project_core_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#project_core_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_core_to_lite)

**使う場面**　曲情報の一部を省略してLiteで交換したい。

**得られるもの**　明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

プロジェクトは、明示的に許可された曲メタデータの欠陥を含む独立したCore to Liteです。

~~~python
project_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**呼び出し方** `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)`

**戻り値** `LiteCoreConversion`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L68) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/inspect.py#L9)

## project_draft_core_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_draft_core_to_baseline)

**使う場面**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

プロジェクトの独立したデザインは、ベースライン移行が正確な入力を再生するときにコアです。

~~~python
project_draft_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**呼び出し方** `project_draft_core_to_baseline(source, max_byte_length)`

**戻り値** `DraftCoreBaselineProjection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1014) · [操作の契約](../../API_REFERENCE.md#standalone-draft-core-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1392)

## project_draft_ostfp_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline)

**使う場面**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトのアクティブメンバーは、新しく結びついた5.4 OSTFPに。

~~~python
project_draft_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**呼び出し方** `project_draft_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値** `DraftOstfpBaselineProjection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1497) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1691)

## project_ostfp_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_ostfp_to_lite)

**使う場面**　スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい。

**得られるもの**　曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアだけを包むプロジェクトをLiteに書き出し、許可した省略項目の場所をアーカイブ内のスコアに記録します。

~~~python
project_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**呼び出し方** `project_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, omit_song_fields, locations)`

**戻り値** `LiteCoreConversion`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L131) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/project.py#L8)

## project_ostfp_to_score

[EN](../../../../en/sdk/reference/python/migrate.md#project_ostfp_to_score) · [ES](../../../../es/sdk/reference/python/migrate.md#project_ostfp_to_score) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_ostfp_to_score)

**使う場面**　素材を含むプロジェクトから譜面だけを別アプリへ渡したい。

**得られるもの**　現在のScoreを取り出し、元のOSTFPを別に保持できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアを設計し、オリジナルのパッケージを別々に保存します。

~~~python
project_ostfp_to_score(package_view: OstfpInspection) -> ScoreProjection
~~~

**呼び出し方** `project_ostfp_to_score(package_view)`

**戻り値** `ScoreProjection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1354) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp.py#L26)

## read_lite_note_window

[EN](../../../../en/sdk/reference/python/migrate.md#read_lite_note_window) · [ES](../../../../es/sdk/reference/python/migrate.md#read_lite_note_window) · [ZH](../../../../zh/sdk/reference/python/migrate.md#read_lite_note_window)

**使う場面**　Liteファイルで、表示中の小節に重なる旋律だけを読みたい。

**得られるもの**　960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite)

![Liteファイルで選択した範囲と、境界をまたぐメロディーのノート](../../../../../images/api/ja/lite-note-window.svg)

横棒は各ノートが鳴る区間です。小節線をまたぐ選択範囲と重なる音を探し、元の開始位置と長さを読み取れます。

960-PPQ 曲のコーディネートで [start_tick, end_tick) を交差する完全なノートゲートを読む。

~~~python
read_lite_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_events: int) -> list[LiteWindowNote]
~~~

**呼び出し方** `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)`

**戻り値** `list[LiteWindowNote]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L17) · [操作の契約](../../API_REFERENCE.md#read-a-lite-note-window) · [実際の呼び出し](../../../../../../examples/sdk/note-window/draw.py#L9)

## restore_candidate_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_candidate_history_snapshot)

**使う場面**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの**　指定した履歴メンバーの元のZIPバイトを取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクト歴史の候補者の正確なバイトを復元します。

~~~python
restore_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方** `restore_candidate_history_snapshot(source, limits, history_id, history_limits)`

**戻り値** `RestoredDraftMigrationSource`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L507) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## restore_candidate_migration_source

[EN](../../../../en/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_candidate_migration_source)

**使う場面**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

候補者パッケージから正確なベースライン移住源を取り戻す。

~~~python
restore_candidate_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方** `restore_candidate_migration_source(source, limits, history_limits)`

**戻り値** `RestoredDraftMigrationSource`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L443) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L3457)

## restore_draft_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_draft_history_snapshot)

**使う場面**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの**　指定した履歴メンバーの元のZIPバイトを取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクト史のメンバーを選択したプロジェクトプロジェクトを再生または応用せずに返す。

~~~python
restore_draft_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方** `restore_draft_history_snapshot(source, limits, history_id, history_limits)`

**戻り値** `RestoredDraftMigrationSource`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L474) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restore_draft_migration_source

[EN](../../../../en/sdk/reference/python/migrate.md#restore_draft_migration_source) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_draft_migration_source) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_draft_migration_source)

**使う場面**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

正確なベースライン移住源を返し、独立して結びついて再検証する。

~~~python
restore_draft_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方** `restore_draft_migration_source(source, limits, history_limits)`

**戻り値** `RestoredDraftMigrationSource`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L436) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1432)

## RestoredDraftMigrationSource

[EN](../../../../en/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [ES](../../../../es/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restoreddraftmigrationsource)

**使う場面**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
RestoredDraftMigrationSource
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `history_id: str` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |

**この型を使う操作** [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) · [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) · [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) · [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) · [restore_draft_migration_source](migrate.md#restore_draft_migration_source)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L429)

## ScoreProjection

[EN](../../../../en/sdk/reference/python/migrate.md#scoreprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#scoreprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#scoreprojection)

**使う場面**　素材を含むプロジェクトから譜面だけを別アプリへ渡したい。

**得られるもの**　現在のScoreを取り出し、元のOSTFPを別に保持できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
ScoreProjection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original_package: ByteSequence` | — |
| `output: ByteSequence` | — |
| `omitted_member_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `direction: str` | — |

**この型を使う操作** [project_ostfp_to_score](migrate.md#project_ostfp_to_score)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1346)

## stage_musicxml_initial_tempo

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo)

**使う場面**　確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい。

**得られるもの**　2つの入力を照合し、省略の許可に従って候補と変換報告を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

確認済みの冒頭テンポの候補を作成する。既定では省略が報告されると拒否する。

~~~python
stage_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, expected_source_sha256: str, expected_base_sha256: str, measure_id: str | None=None, mark_id: str | None=None, allow_omissions: bool=False) -> ConversionResult
~~~

**呼び出し方** `stage_musicxml_initial_tempo(xml, score, expected_source_sha256=expected_source_sha256, expected_base_sha256=expected_base_sha256, measure_id=measure_id, mark_id=mark_id, allow_omissions=allow_omissions)`

**戻り値** `ConversionResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L249) · [操作の契約](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L40)

## stage_musicxml_ostfp_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat)

**使う場面**　確認済みのMusicXMLの反復をOSTFPに反映したい。

**得られるもの**　承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

元のOSTFPを変更せず、承認済みの反復を含む保存候補を作る。

~~~python
stage_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlOstfpRepeatPreview, review_recordings: bool=False, allow_omissions: bool=False) -> ConversionResult
~~~

**呼び出し方** `stage_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, accepted=accepted, review_recordings=review_recordings, allow_omissions=allow_omissions)`

**戻り値** `ConversionResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L126) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L44)

## stage_musicxml_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_repeat)

**使う場面**　確認済みのMusicXMLの反復をCoreの再生順に反映したい。

**得られるもの**　3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

承認済みの反復プランを候補に反映し、入力と候補の識別情報を返します。

~~~python
stage_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlRepeatPreview, allow_omissions: bool=False) -> ConversionResult
~~~

**呼び出し方** `stage_musicxml_repeat(xml, score, mapping, plan_id=plan_id, accepted=accepted, allow_omissions=allow_omissions)`

**戻り値** `ConversionResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L196) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L26)

## validate_baseline_audio_render_projections

[EN](../../../../en/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections)

**使う場面**　5.4に投影したレンダーを再現して照合したい。

**得られるもの**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

監査は、提供されたプロジェクトの1回の再編でレンダープロジェクトを宣言した。

~~~python
validate_baseline_audio_render_projections(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionValidation
~~~

**呼び出し方** `validate_baseline_audio_render_projections(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**戻り値** `BaselineAudioRenderProjectionValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1662) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## validate_draft_audio_render_migrations

[EN](../../../../en/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations)

**使う場面**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

すべての申告を監査し、移民の主張を一つの結びついた読書で実行します。

~~~python
validate_draft_audio_render_migrations(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**呼び出し方** `validate_draft_audio_render_migrations(source, limits, history_limits)`

**戻り値** `DraftAudioRenderMigrationValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L754) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_draft_audio_render_score_edits

[EN](../../../../en/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits)

**使う場面**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

監査は、スコアのメタデータが、事前に編集された歴史の1つの限定的な読み込みでリリースを表示します。

~~~python
validate_draft_audio_render_score_edits(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**呼び出し方** `validate_draft_audio_render_score_edits(source, limits, history_limits)`

**戻り値** `DraftAudioRenderMigrationValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L762) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_baseline_audio_render_projection

[EN](../../../../en/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection)

**使う場面**　5.4に投影したレンダーを再現して照合したい。

**得られるもの**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

選択したベースラインレンダーとプロジェクションによって再生されたすべてのメンバーを確認します。

~~~python
verify_baseline_audio_render_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, render_id: str, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionVerification
~~~

**呼び出し方** `verify_baseline_audio_render_projection(baseline_source, baseline_limits, render_id, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**戻り値** `BaselineAudioRenderProjectionVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1648) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1708)

## verify_baseline_prepared_session_projection

[EN](../../../../en/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection)

**使う場面**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

独立して供給された参加者ロスターを使用してベースライン準備セッションを再生します。

~~~python
verify_baseline_prepared_session_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, prepared_session: BaselinePreparedSessionProjection, *, max_archived_evidence_bytes: int | None=None) -> BaselinePreparedSessionProjectionVerification
~~~

**呼び出し方** `verify_baseline_prepared_session_projection(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値** `BaselinePreparedSessionProjectionVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1740) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_candidate_audio_render_migration

[EN](../../../../en/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration)

**使う場面**　候補形式に移行したレンダーの根拠を確認したい。

**得られるもの**　履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

正確な候補 ZIP バイトを確認して、選択したアーカイブ プロジェクトの Render 移行を再生します。

~~~python
verify_candidate_audio_render_migration(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> CandidateAudioRenderMigrationVerification
~~~

**呼び出し方** `verify_candidate_audio_render_migration(source, limits, history_id, history_limits)`

**戻り値** `CandidateAudioRenderMigrationVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1300) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## verify_draft_audio_render_migration

[EN](../../../../en/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_draft_audio_render_migration)

**使う場面**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

正確な歴史的なプロジェクトとチェックされたアクティブな結合に対して1回のリリースを確認します。

~~~python
verify_draft_audio_render_migration(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**呼び出し方** `verify_draft_audio_render_migration(draft, render_id, history_limits)`

**戻り値** `DraftAudioRenderMigrationVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L724) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_audio_render_score_edit

[EN](../../../../en/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit)

**使う場面**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアのメタデータがその制限された事前に編集されたスナップショットに対してリリースを表示することを確認します。

~~~python
verify_draft_audio_render_score_edit(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**呼び出し方** `verify_draft_audio_render_score_edit(draft, render_id, history_limits)`

**戻り値** `DraftAudioRenderMigrationVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L732) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
