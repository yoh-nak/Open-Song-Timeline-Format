# Python · Read Lite and convert formats

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/migrate.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/migrate.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/migrate.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/migrate.md)

Liteファイルを読み、版や形式を変換する。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [append_candidate_history_snapshot](#append_candidate_history_snapshot) | 現在のプロジェクトに戻れるチェックポイントを残したい | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [author_baseline_projection_provenance](#author_baseline_projection_provenance) | 5.4へ投影した資料の由来を第三者に示したい | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [author_migrated_generation_context](#author_migrated_generation_context) | 移行した曲を新しい生成依頼の入力にしたい | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [author_migrated_generation_request](#author_migrated_generation_request) | 移行後のContextに対応する生成依頼を発行したい | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [author_migrated_reproducibility_subject](#author_migrated_reproducibility_subject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [BaselineAudioRenderProjectionValidation](#baselineaudiorenderprojectionvalidation) | 5.4に投影したレンダーを再現して照合したい | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselineAudioRenderProjectionVerification](#baselineaudiorenderprojectionverification) | 5.4に投影したレンダーを再現して照合したい | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [BaselinePreparedSessionProjectionVerification](#baselinepreparedsessionprojectionverification) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [BaselineProjectionProvenance](#baselineprojectionprovenance) | 5.4へ投影した資料の由来を第三者に示したい | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [CandidateAudioRenderMigrationVerification](#candidateaudiorendermigrationverification) | 候補形式に移行したレンダーの根拠を確認したい | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [CandidateOstfpMigration](#candidateostfpmigration) | 草案形式の譜面やパッケージを後続の候補形式へ移したい | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [collapse_to_lite](#collapse_to_lite) | 通常の譜面を小さなLiteファイルにして共有したい | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [ConversionResult](#conversionresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_core_to_lite](#convert_core_to_lite) | 通常の譜面を小さなLiteファイルにして共有したい | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convert_core_to_lite_result](#convert_core_to_lite_result) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convert_lite_to_core](#convert_lite_to_core) | Liteの曲をCoreファイルとして他のDAWへ渡したい | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [convert_ostfp_to_lite](#convert_ostfp_to_lite) | パッケージの譜面をLiteで渡せるか調べたい | ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。 |
| [convert_ostfp_to_lite_result](#convert_ostfp_to_lite_result) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationValidation](#draftaudiorendermigrationvalidation) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderMigrationVerification](#draftaudiorendermigrationverification) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceInspection](#draftaudiorenderprovenanceinspection) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftCoreBaselineProjection](#draftcorebaselineprojection) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [DraftHistoryProjectInspection](#drafthistoryprojectinspection) | プロジェクト履歴に入っている5.4資料を開きたい | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [DraftHistorySnapshotInspection](#drafthistorysnapshotinspection) | 編集直前の草案プロジェクトを履歴から開きたい | 対象のスナップショットを指定して、内容を検査できる。 |
| [DraftOstfpBaselineCompanionBlocker](#draftostfpbaselinecompanionblocker) | 5.4に戻す前に、一緒に移せる付随文書を確認したい | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineCompanionInspection](#draftostfpbaselinecompanioninspection) | 5.4に戻す前に、一緒に移せる付随文書を確認したい | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [DraftOstfpBaselineProjection](#draftostfpbaselineprojection) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [DraftOstfpBlockedCompanion](#draftostfpblockedcompanion) | 5.4に戻せない付随文書も元の状態で保管したい | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [DraftOstfpBlockedCompanionExtraction](#draftostfpblockedcompanionextraction) | 5.4に戻せない付随文書も元の状態で保管したい | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [expand_lite](#expand_lite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [expand_lite_bytes](#expand_lite_bytes) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [extract_draft_ostfp_baseline_blocked_companions](#extract_draft_ostfp_baseline_blocked_companions) | 5.4に戻せない付随文書も元の状態で保管したい | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [extract_ostfp_migration_evidence](#extract_ostfp_migration_evidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [extract_ostfp_migration_review_companions](#extract_ostfp_migration_review_companions) | 移行後に人のレビューが必要な付随資料を保管したい | 参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。 |
| [HistoricalGenerationCandidate](#historicalgenerationcandidate) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationContext](#historicalgenerationcontext) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [HistoricalGenerationRequest](#historicalgenerationrequest) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [inspect_draft_audio_render_provenance](#inspect_draft_audio_render_provenance) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [inspect_draft_history_project](#inspect_draft_history_project) | プロジェクト履歴に入っている5.4資料を開きたい | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [inspect_draft_history_snapshot](#inspect_draft_history_snapshot) | 編集直前の草案プロジェクトを履歴から開きたい | 対象のスナップショットを指定して、内容を検査できる。 |
| [inspect_draft_ostfp_baseline_companions](#inspect_draft_ostfp_baseline_companions) | 5.4に戻す前に、一緒に移せる付随文書を確認したい | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [inspect_migrated_generation_lineage](#inspect_migrated_generation_lineage) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [LiteCollapseError](#litecollapseerror) | Liteに変換できなかった譜面の箇所を作者に知らせたい | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseIssue](#litecollapseissue) | Liteに変換できなかった譜面の箇所を作者に知らせたい | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseReason](#litecollapsereason) | Liteに変換できなかった譜面の箇所を作者に知らせたい | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteConversionLocations](#liteconversionlocations) | Liteの曲をCoreファイルとして他のDAWへ渡したい | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteCoreConversion](#litecoreconversion) | Liteの曲をCoreファイルとして他のDAWへ渡したい | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteExpansion](#liteexpansion) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [LiteOmittedSongField](#liteomittedsongfield) | 曲情報の一部を省略してLiteで交換したい | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [LiteWindowNote](#litewindownote) | 小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [matches_migration_history_member](#matches_migration_history_member) | 取り出した履歴ファイルが記録どおりの原本か確かめたい | 宣言された識別情報と実際のバイト列との一致を判定できる。 |
| [migrate_core_to_native_draft](#migrate_core_to_native_draft) | 5.4の単体譜面を6.0草案の対応形式へ移したい | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [migrate_core_with_supplied_resources](#migrate_core_with_supplied_resources) | 旧版のスコアと手元の録音を一緒に移行したい | すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。 |
| [migrate_draft_core_to_candidate](#migrate_draft_core_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrate_draft_ostfp_to_candidate](#migrate_draft_ostfp_to_candidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrate_ostfp_to_native_draft](#migrate_ostfp_to_native_draft) | 5.4プロジェクトから草案形式のパッケージを作りたい | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [MigratedGenerationContext](#migratedgenerationcontext) | 移行した曲を新しい生成依頼の入力にしたい | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [MigratedGenerationRequest](#migratedgenerationrequest) | 移行後のContextに対応する生成依頼を発行したい | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [MigratedReproducibilitySubject](#migratedreproducibilitysubject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [MusicXmlTempoError](#musicxmltempoerror) | MusicXMLのテンポ取り込みが失敗した理由を特定したい | コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。 |
| [NativeCoreMigration](#nativecoremigration) | 5.4の単体譜面を6.0草案の対応形式へ移したい | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [NativeOstfpMigration](#nativeostfpmigration) | 5.4プロジェクトから草案形式のパッケージを作りたい | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [NativeOstfpMigrationPlan](#nativeostfpmigrationplan) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [OstfpGenerationReissuePlan](#ostfpgenerationreissueplan) | 古い生成依頼やContextを移行先に結び直す準備をしたい | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [OstfpMigrationEvidence](#ostfpmigrationevidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceBinding](#ostfpmigrationevidencebinding) | 移行に伴い再発行すべき既存の根拠資料を特定したい | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceExtraction](#ostfpmigrationevidenceextraction) | 移行に伴い再発行すべき既存の根拠資料を特定したい | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [OstfpMigrationEvidenceResource](#ostfpmigrationevidenceresource) | 移行に伴い再発行すべき既存の根拠資料を特定したい | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [plan_native_ostfp_migration](#plan_native_ostfp_migration) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [plan_ostfp_generation_reissue](#plan_ostfp_generation_reissue) | 古い生成依頼やContextを移行先に結び直す準備をしたい | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [preview_musicxml_initial_tempo](#preview_musicxml_initial_tempo) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [preview_musicxml_ostfp_repeat](#preview_musicxml_ostfp_repeat) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [preview_musicxml_repeat](#preview_musicxml_repeat) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [project_candidate_core_to_baseline](#project_candidate_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_candidate_ostfp_to_baseline](#project_candidate_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_core_to_lite](#project_core_to_lite) | 曲情報の一部を省略してLiteで交換したい | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [project_draft_core_to_baseline](#project_draft_core_to_baseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [project_draft_ostfp_to_baseline](#project_draft_ostfp_to_baseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [project_ostfp_to_lite](#project_ostfp_to_lite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [project_ostfp_to_score](#project_ostfp_to_score) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [read_lite_note_window](#read_lite_note_window) | 小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [restore_candidate_history_snapshot](#restore_candidate_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_candidate_migration_source](#restore_candidate_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [restore_draft_history_snapshot](#restore_draft_history_snapshot) | 過去の編集時点のプロジェクトを取り出したい | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restore_draft_migration_source](#restore_draft_migration_source) | 変換結果から移行前の5.4プロジェクトを回収したい | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [RestoredDraftMigrationSource](#restoreddraftmigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [ScoreProjection](#scoreprojection) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [stage_musicxml_initial_tempo](#stage_musicxml_initial_tempo) | 確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい | 2つの入力を照合し、省略の許可に従って候補と変換報告を返す。 |
| [stage_musicxml_ostfp_repeat](#stage_musicxml_ostfp_repeat) | 確認済みのMusicXMLの反復をOSTFPに反映したい | 承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。 |
| [stage_musicxml_repeat](#stage_musicxml_repeat) | 確認済みのMusicXMLの反復をCoreの再生順に反映したい | 3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。 |
| [validate_baseline_audio_render_projections](#validate_baseline_audio_render_projections) | 5.4に投影したレンダーを再現して照合したい | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [validate_draft_audio_render_migrations](#validate_draft_audio_render_migrations) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [validate_draft_audio_render_score_edits](#validate_draft_audio_render_score_edits) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [verify_baseline_audio_render_projection](#verify_baseline_audio_render_projection) | 5.4に投影したレンダーを再現して照合したい | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [verify_baseline_prepared_session_projection](#verify_baseline_prepared_session_projection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [verify_candidate_audio_render_migration](#verify_candidate_audio_render_migration) | 候補形式に移行したレンダーの根拠を確認したい | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [verify_draft_audio_render_migration](#verify_draft_audio_render_migration) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [verify_draft_audio_render_score_edit](#verify_draft_audio_render_score_edit) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |

## append_candidate_history_snapshot

**使う場面 / When to use**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの / Outcome**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Append the input candidate ZIP itself as a named checkpoint.

~~~python
append_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str) -> RestoredDraftMigrationSource
~~~

**呼び出し方 / Call** `append_candidate_history_snapshot(source, limits, history_id, path)`

**戻り値 / Returns** `RestoredDraftMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L484) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## author_baseline_projection_provenance

**使う場面 / When to use**　5.4へ投影した資料の由来を第三者に示したい。

**得られるもの / Outcome**　投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Author an external 5.4 exact-byte provenance report after replaying the projection.

~~~python
author_baseline_projection_provenance(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, identifier: str, draft_uri: str, baseline_uri: str, max_document_bytes: int, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> BaselineProjectionProvenance
~~~

**呼び出し方 / Call** `author_baseline_projection_provenance(baseline_source, baseline_limits, draft_source, draft_limits, identifier=identifier, draft_uri=draft_uri, baseline_uri=baseline_uri, max_document_bytes=max_document_bytes, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値 / Returns** `BaselineProjectionProvenance`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1764) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## author_migrated_generation_context

**使う場面 / When to use**　移行した曲を新しい生成依頼の入力にしたい。

**得られるもの / Outcome**　過去のスナップショットと照合された新しいContextを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Migrate a verified historical musical snapshot and author a new external draft Context.

~~~python
author_migrated_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits, *, source_context_id: str, context_id: str, max_document_bytes: int) -> MigratedGenerationContext
~~~

**呼び出し方 / Call** `author_migrated_generation_context(source, limits, snapshot_limits, source_context_id=source_context_id, context_id=context_id, max_document_bytes=max_document_bytes)`

**戻り値 / Returns** `MigratedGenerationContext`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L263) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1579)

## author_migrated_generation_request

**使う場面 / When to use**　移行後のContextに対応する生成依頼を発行したい。

**得られるもの / Outcome**　新しいRequestと以前の依頼への系譜を区別して保持できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Author a new request from the verified migrated Context and return lineage separately.

~~~python
author_migrated_generation_request(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> MigratedGenerationRequest
~~~

**呼び出し方 / Call** `author_migrated_generation_request(source, limits, draft, draft_limits, context, max_document_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**戻り値 / Returns** `MigratedGenerationRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L352) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1613)

## author_migrated_reproducibility_subject

**使う場面 / When to use**　ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。

**得られるもの / Outcome**　古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Preserve baseline observations in history and author an unknown assertion for the migrated subject.

~~~python
author_migrated_reproducibility_subject(source: bytes | bytearray, limits: OstfpLimits, *, document_path: str, claim_id: str, max_document_bytes: int) -> MigratedReproducibilitySubject
~~~

**呼び出し方 / Call** `author_migrated_reproducibility_subject(source, limits, document_path=document_path, claim_id=claim_id, max_document_bytes=max_document_bytes)`

**戻り値 / Returns** `MigratedReproducibilitySubject`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1327) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1465)

## BaselineAudioRenderProjectionValidation

**使う場面 / When to use**　5.4に投影したレンダーを再現して照合したい。

**得られるもの / Outcome**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
BaselineAudioRenderProjectionValidation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `verified: tuple[BaselineAudioRenderProjectionVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1642)

## BaselineAudioRenderProjectionVerification

**使う場面 / When to use**　5.4に投影したレンダーを再現して照合したい。

**得られるもの / Outcome**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
BaselineAudioRenderProjectionVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `render_id: str` | — |
| `source_render_id: str` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `production_path: str` | — |

**この型を使う操作 / Used by** [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1633)

## BaselinePreparedSessionProjection

**使う場面 / When to use**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの / Outcome**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
BaselinePreparedSessionProjection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `participants: Sequence[dict[str, object]]` | — |
| `max_document_bytes: int` | — |

**この型を使う操作 / Used by** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) · [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) · [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) · [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1492) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## BaselinePreparedSessionProjectionVerification

**使う場面 / When to use**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの / Outcome**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
BaselinePreparedSessionProjectionVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `baseline_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `session_identity: ArtifactIdentity` | — |
| `source_session_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**この型を使う操作 / Used by** [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1731)

## BaselineProjectionProvenance

**使う場面 / When to use**　5.4へ投影した資料の由来を第三者に示したい。

**得られるもの / Outcome**　投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
BaselineProjectionProvenance
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `report: ByteSequence` | — |
| `report_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1756)

## CandidateAudioRenderMigrationVerification

**使う場面 / When to use**　候補形式に移行したレンダーの根拠を確認したい。

**得られるもの / Outcome**　履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
CandidateAudioRenderMigrationVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `source_history_id: str` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1294)

## CandidateOstfpMigration

**使う場面 / When to use**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの / Outcome**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
CandidateOstfpMigration
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**この型を使う操作 / Used by** [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1172)

## collapse_to_lite

**使う場面 / When to use**　通常の譜面を小さなLiteファイルにして共有したい。

**得られるもの / Outcome**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Collapse a standalone Core JSON value only if re-expansion reproduces it completely.

~~~python
collapse_to_lite(value: object, max_events: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `collapse_to_lite(value, max_events)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L493) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## ConversionResult

**使う場面 / When to use**　CoreからLiteへの変換結果をアプリの画面に表示したい。

**得られるもの / Outcome**　完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Outcome of a scoped conversion and its operation-specific report.

~~~python
ConversionResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `status: Literal['complete', 'partial', 'rejected']` | — |
| `candidate: ByteSequence \| None` | — |
| `report: dict[str, object]` | — |

**この型を使う操作 / Used by** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L682) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convert_core_to_lite

**使う場面 / When to use**　通常の譜面を小さなLiteファイルにして共有したい。

**得られるもの / Outcome**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Convert standalone Core bytes to Lite after exact logical round-trip validation.

~~~python
convert_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**呼び出し方 / Call** `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**戻り値 / Returns** `LiteCoreConversion`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L53) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4234)

## convert_core_to_lite_result

**使う場面 / When to use**　CoreからLiteへの変換結果をアプリの画面に表示したい。

**得られるもの / Outcome**　完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Return the Lite candidate or the structural refusal report for a Core score.

~~~python
convert_core_to_lite_result(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**呼び出し方 / Call** `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**戻り値 / Returns** `ConversionResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L690) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#handle-a-core-to-lite-result) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/result.py#L25)

## convert_lite_to_core

**使う場面 / When to use**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの / Outcome**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Serialize a Lite expansion and identify both exact artifacts.

~~~python
convert_lite_to_core(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**呼び出し方 / Call** `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**戻り値 / Returns** `LiteCoreConversion`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L42) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/workshop/arrange.py#L27)

## convert_ostfp_to_lite

**使う場面 / When to use**　パッケージの譜面をLiteで渡せるか調べたい。

**得られるもの / Outcome**　ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [OSTFP](../../../docs/OVERVIEW.md#project)

Pass None to retain the project identity, or explicitly identify a dispensable wrapper.

~~~python
convert_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**呼び出し方 / Call** `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, locations=locations)`

**戻り値 / Returns** `LiteCoreConversion`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L123) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4389)

## convert_ostfp_to_lite_result

**使う場面 / When to use**　OSTFPからLiteへの変換で残せない要素を確認したい。

**得られるもの / Outcome**　変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return a Lite candidate or the structural refusal report for a project archive.

~~~python
convert_ostfp_to_lite_result(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**呼び出し方 / Call** `convert_ostfp_to_lite_result(source, limits, wrapper_project_id, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**戻り値 / Returns** `ConversionResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L704) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/result.py#L39)

## DraftAudioRenderMigrationDiagnostic

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftAudioRenderMigrationDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L565)

## DraftAudioRenderMigrationValidation

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftAudioRenderMigrationValidation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `verified: tuple[DraftAudioRenderMigrationVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) · [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L573)

## DraftAudioRenderMigrationVerification

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftAudioRenderMigrationVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `render_id: str` | — |
| `original_render_id: str` | — |
| `source_history_id: str` | — |
| `production_path: str` | — |
| `history_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) · [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L533)

## DraftAudioRenderProvenanceDiagnostic

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `hop_index: int` | — |
| `render_id: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L813)

## DraftAudioRenderProvenanceHop

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceHop
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `kind: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L808)

## DraftAudioRenderProvenanceInspection

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `status: str` | — |
| `hops: tuple[DraftAudioRenderProvenanceHop, ...]` | — |
| `render_id: str` | — |
| `history_archive_bytes: int` | — |
| `history_expanded_bytes: int` | — |
| `diagnostic: DraftAudioRenderProvenanceDiagnostic \| None` | — |

**この型を使う操作 / Used by** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L819)

## DraftAudioRenderProvenanceLimits

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceLimits
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `history_limits: OstfpLimits` | — |
| `max_hops: int` | — |
| `max_total_archive_bytes: int` | — |
| `max_total_expanded_bytes: int` | — |

**この型を使う操作 / Used by** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L800)

## DraftCoreBaselineProjection

**使う場面 / When to use**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの / Outcome**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
DraftCoreBaselineProjection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作 / Used by** [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) · [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1006)

## DraftHistoryProjectInspection

**使う場面 / When to use**　プロジェクト履歴に入っている5.4資料を開きたい。

**得られるもの / Outcome**　履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftHistoryProjectInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpMigrationSource` | — |
| `evidence_profiles: tuple[MigrationProfileDeclaration, ...]` | — |

**この型を使う操作 / Used by** [inspect_draft_history_project](migrate.md#inspect_draft_history_project)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L410)

## DraftHistorySnapshotInspection

**使う場面 / When to use**　編集直前の草案プロジェクトを履歴から開きたい。

**得られるもの / Outcome**　対象のスナップショットを指定して、内容を検査できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftHistorySnapshotInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpInspection` | — |

**この型を使う操作 / Used by** [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L461)

## DraftOstfpBaselineCompanionBlocker

**使う場面 / When to use**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの / Outcome**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftOstfpBaselineCompanionBlocker
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: str` | — |
| `path: str` | — |
| `role: str` | — |
| `version: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

**この型を使う操作 / Used by** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1380)

## DraftOstfpBaselineCompanionInspection

**使う場面 / When to use**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの / Outcome**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftOstfpBaselineCompanionInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `blockers: tuple[DraftOstfpBaselineCompanionBlocker, ...]` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1390)

## DraftOstfpBaselineProjection

**使う場面 / When to use**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの / Outcome**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftOstfpBaselineProjection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |
| `omitted_history_ids: tuple[str, ...]` | — |
| `prepared_session: BaselinePreparedSession \| None` | — |
| `archived_evidence: tuple['DraftOstfpBlockedCompanion', ...]` | — |

**この型を使う操作 / Used by** [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1368)

## DraftOstfpBlockedCompanion

**使う場面 / When to use**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの / Outcome**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftOstfpBlockedCompanion
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `blocker: _CompanionBlocker` | — |
| `bytes: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1432)

## DraftOstfpBlockedCompanionExtraction

**使う場面 / When to use**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの / Outcome**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftOstfpBlockedCompanionExtraction
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `entries: tuple[DraftOstfpBlockedCompanion[_CompanionBlocker], ...]` | — |
| `extracted_bytes: int` | — |
| `scope: str` | — |

**この型を使う操作 / Used by** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1439)

## expand_lite

**使う場面 / When to use**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの / Outcome**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

![4小節のコード進行を譜面上のtickに配置したコード譜](../music/chord-chart.svg)

Liteの4小節をCoreに展開した例です。Am・F・C・Gが各3840 tick続きます。区間の開始と長さを使ってコード名を表示できます。 Each chord in this Lite song occupies one bar of the expanded score.

Expand a JSON logical value under a caller-selected output event limit.

~~~python
expand_lite(value: object, max_events: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `expand_lite(value, max_events)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L355) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## expand_lite_bytes

**使う場面 / When to use**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの / Outcome**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Expand bounded Lite UTF-8 bytes while retaining the exact original artifact.

~~~python
expand_lite_bytes(source: bytes | bytearray, max_byte_length: int, max_events: int) -> LiteExpansion
~~~

**呼び出し方 / Call** `expand_lite_bytes(source, max_byte_length, max_events)`

**戻り値 / Returns** `LiteExpansion`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/first-chart/chart.py#L11)

## extract_draft_ostfp_baseline_blocked_companions

**使う場面 / When to use**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの / Outcome**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Preserve blocked companion bytes alongside their exact source ZIP identity.

~~~python
extract_draft_ostfp_baseline_blocked_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]
~~~

**呼び出し方 / Call** `extract_draft_ostfp_baseline_blocked_companions(source, limits, max_extracted_bytes)`

**戻り値 / Returns** `DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1447) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## extract_ostfp_migration_evidence

**使う場面 / When to use**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの / Outcome**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Read exact baseline evidence members requiring explicit reissue for draft migration.

~~~python
extract_ostfp_migration_evidence(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationEvidenceExtraction
~~~

**呼び出し方 / Call** `extract_ostfp_migration_evidence(source, limits)`

**戻り値 / Returns** `OstfpMigrationEvidenceExtraction`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L107) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1443)

## extract_ostfp_migration_review_companions

**使う場面 / When to use**　移行後に人のレビューが必要な付随資料を保管したい。

**得られるもの / Outcome**　参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Extract exact baseline members that need review before draft rebinding.

~~~python
extract_ostfp_migration_review_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[MigrationBlocker]
~~~

**呼び出し方 / Call** `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)`

**戻り値 / Returns** `DraftOstfpBlockedCompanionExtraction[MigrationBlocker]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1457) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3474)

## HistoricalGenerationCandidate

**使う場面 / When to use**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの / Outcome**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

~~~python
HistoricalGenerationCandidate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `document_path: str` | — |
| `candidate_id: str` | — |
| `request_id: str \| None` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `output: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L156)

## HistoricalGenerationContext

**使う場面 / When to use**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの / Outcome**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

~~~python
HistoricalGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `document_path: str` | — |
| `context_id: str` | — |
| `was_active: bool` | — |
| `project_resource_id: str` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L138)

## HistoricalGenerationRequest

**使う場面 / When to use**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの / Outcome**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

~~~python
HistoricalGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `document_path: str` | — |
| `request_id: str` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L148)

## inspect_draft_audio_render_provenance

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Follow one render's declared chain under independent and cumulative history limits.

~~~python
inspect_draft_audio_render_provenance(draft: OstfpInspection, render_id: str, limits: DraftAudioRenderProvenanceLimits) -> DraftAudioRenderProvenanceInspection
~~~

**呼び出し方 / Call** `inspect_draft_audio_render_provenance(draft, render_id, limits)`

**戻り値 / Returns** `DraftAudioRenderProvenanceInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L828) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_project

**使う場面 / When to use**　プロジェクト履歴に入っている5.4資料を開きたい。

**得られるもの / Outcome**　履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Explicitly open one historical baseline project under independent ZIP limits.

~~~python
inspect_draft_history_project(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistoryProjectInspection
~~~

**呼び出し方 / Call** `inspect_draft_history_project(draft, history_id, limits)`

**戻り値 / Returns** `DraftHistoryProjectInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L416) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_snapshot

**使う場面 / When to use**　編集直前の草案プロジェクトを履歴から開きたい。

**得られるもの / Outcome**　対象のスナップショットを指定して、内容を検査できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Explicitly open one recorded pre-edit draft project under independent ZIP limits.

~~~python
inspect_draft_history_snapshot(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistorySnapshotInspection
~~~

**呼び出し方 / Call** `inspect_draft_history_snapshot(draft, history_id, limits)`

**戻り値 / Returns** `DraftHistorySnapshotInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L466) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_ostfp_baseline_companions

**使う場面 / When to use**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの / Outcome**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect companion compatibility without constructing a baseline package.

~~~python
inspect_draft_ostfp_baseline_companions(source: bytes | bytearray, limits: OstfpLimits) -> DraftOstfpBaselineCompanionInspection
~~~

**呼び出し方 / Call** `inspect_draft_ostfp_baseline_companions(source, limits)`

**戻り値 / Returns** `DraftOstfpBaselineCompanionInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1421) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## inspect_migrated_generation_lineage

**使う場面 / When to use**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの / Outcome**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Associate fresh draft Context evidence with one explicitly selected historical candidate.

~~~python
inspect_migrated_generation_lineage(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_context_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_migrated_generation_lineage(source, limits, draft, draft_limits, context, max_context_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L289) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1591)

## LiteCollapseError

**使う場面 / When to use**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの / Outcome**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~python
LiteCollapseError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, pointer: str, reason: LiteCollapseReason, document_path: str \| None=None, issues: tuple[LiteCollapseIssue, ...] \| None=None, truncated: bool=False) -> None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L472) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

**使う場面 / When to use**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの / Outcome**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~python
LiteCollapseIssue
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `pointer: str` | — |
| `reason: LiteCollapseReason` | — |
| `document_path: str \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L463)

## LiteCollapseReason

**使う場面 / When to use**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの / Outcome**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~python
LiteCollapseReason = Literal['outside-subset', 'source-member', 'missing-member', 'array-length', 'different-value']
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L459)

## LiteConversionLocations

**使う場面 / When to use**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの / Outcome**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
LiteConversionLocations
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `source_uri: str` | — |
| `output_uri: str` | — |

**この型を使う操作 / Used by** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## LiteCoreConversion

**使う場面 / When to use**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの / Outcome**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
LiteCoreConversion
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |
| `report: dict[str, object] \| None` | — |

**この型を使う操作 / Used by** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L34)

## LiteExpansion

**使う場面 / When to use**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの / Outcome**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
LiteExpansion
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `core: dict[str, object]` | — |

**この型を使う操作 / Used by** [expand_lite_bytes](migrate.md#expand_lite_bytes)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L16)

## LiteOmittedSongField

**使う場面 / When to use**　曲情報の一部を省略してLiteで交換したい。

**得られるもの / Outcome**　明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

~~~python
LiteOmittedSongField = Literal['subtitle', 'description', 'languages']
~~~

**この型を使う操作 / Used by** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L65)

## LiteWindowNote

**使う場面 / When to use**　小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい。

**得られるもの / Outcome**　960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~python
LiteWindowNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |

**この型を使う操作 / Used by** [read_lite_note_window](migrate.md#read_lite_note_window)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L8)

## matches_migration_history_member

**使う場面 / When to use**　取り出した履歴ファイルが記録どおりの原本か確かめたい。

**得られるもの / Outcome**　宣言された識別情報と実際のバイト列との一致を判定できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Compare an already bounded history member to its declared exact identity.

~~~python
matches_migration_history_member(member: ByteSequence, expected: ArtifactIdentity) -> bool
~~~

**呼び出し方 / Call** `matches_migration_history_member(member, expected)`

**戻り値 / Returns** `bool`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L403) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## migrate_core_to_native_draft

**使う場面 / When to use**　5.4の単体譜面を6.0草案の対応形式へ移したい。

**得られるもの / Outcome**　移行後のCoreと元の5.4資料を識別して保管できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Migrate standalone 5.4 Core and return both exact artifacts.

~~~python
migrate_core_to_native_draft(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**呼び出し方 / Call** `migrate_core_to_native_draft(source, max_byte_length)`

**戻り値 / Returns** `NativeCoreMigration`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L962) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/workshop/arrange.py#L28)

## migrate_core_with_supplied_resources

**使う場面 / When to use**　旧版のスコアと手元の録音を一緒に移行したい。

**得られるもの / Outcome**　すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ長さの2つのWAVを照合する](../../../docs/images/workshop/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

Migrate a standalone 5.4 score to 6.0 with host-selected bytes for every declared resource.

~~~python
migrate_core_with_supplied_resources(source: bytes | bytearray, supplied_resources: dict[str, bytes | bytearray], max_score_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L916) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [実際の呼び出し / Example](../../../examples/sdk/workshop/upgrade-with-media.py#L9)

## migrate_draft_core_to_candidate

**使う場面 / When to use**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの / Outcome**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Convert a standalone draft Core in the verified baseline-compatible subset.

~~~python
migrate_draft_core_to_candidate(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**呼び出し方 / Call** `migrate_draft_core_to_candidate(source, max_byte_length)`

**戻り値 / Returns** `NativeCoreMigration`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L990) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../examples/sdk/workshop/arrange.py#L29)

## migrate_draft_ostfp_to_candidate

**使う場面 / When to use**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの / Outcome**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Convert a scoped draft OSTFP, retaining its original ZIP and unchanged member bytes.

~~~python
migrate_draft_ostfp_to_candidate(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False) -> CandidateOstfpMigration
~~~

**呼び出し方 / Call** `migrate_draft_ostfp_to_candidate(source, limits, reissue_audio_renders=reissue_audio_renders)`

**戻り値 / Returns** `CandidateOstfpMigration`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1180) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.py#L488)

## migrate_ostfp_to_native_draft

**使う場面 / When to use**　5.4プロジェクトから草案形式のパッケージを作りたい。

**得られるもの / Outcome**　対応する版へ移行したZIPを得て、後から移行元をたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Write and re-open the draft-1 migration of an eligible baseline package.

~~~python
migrate_ostfp_to_native_draft(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigration
~~~

**呼び出し方 / Call** `migrate_ostfp_to_native_draft(source, limits, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**戻り値 / Returns** `NativeOstfpMigration`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1088) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.py#L487)

## MigratedGenerationContext

**使う場面 / When to use**　移行した曲を新しい生成依頼の入力にしたい。

**得られるもの / Outcome**　過去のスナップショットと照合された新しいContextを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

~~~python
MigratedGenerationContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `historical: HistoricalGenerationContext` | — |
| `migration: 'NativeOstfpMigration'` | — |
| `context: ByteSequence` | — |
| `context_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [author_migrated_generation_context](migrate.md#author_migrated_generation_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L256)

## MigratedGenerationRequest

**使う場面 / When to use**　移行後のContextに対応する生成依頼を発行したい。

**得られるもの / Outcome**　新しいRequestと以前の依頼への系譜を区別して保持できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

~~~python
MigratedGenerationRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `lineage: dict[str, object]` | — |
| `binding: dict[str, object]` | — |
| `request: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [author_migrated_generation_request](migrate.md#author_migrated_generation_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L345)

## MigratedReproducibilitySubject

**使う場面 / When to use**　ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。

**得られるもの / Outcome**　古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
MigratedReproducibilitySubject
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `migration: NativeOstfpMigration` | — |
| `evidence: ByteSequence` | — |
| `evidence_identity: ArtifactIdentity` | — |
| `historical_document_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1320)

## MusicXmlInitialTempoPreview

**使う場面 / When to use**　MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Review data and exact identities for the two opening tempo inputs.

~~~python
MusicXmlInitialTempoPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `baseSha256: str` | — |
| `sourceSha256: str` | — |
| `source: dict[str, object]` | — |
| `diagnostics: list[dict[str, object]]` | — |
| `playback: dict[str, object]` | — |
| `notation: dict[str, object]` | — |

**この型を使う操作 / Used by** [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L20)

## MusicXmlOstfpRepeatPreview

**使う場面 / When to use**　MusicXMLの反復をOSTFPに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、変更するメンバーを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Review a finite plan, its archive and the recorded audio it will visit.

~~~python
MusicXmlOstfpRepeatPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `kind: Literal['MusicXMLRepeatPackagePreview']` | — |
| `packageSha256: str` | — |
| `changedMembers: list[str]` | — |
| `recordingReview: NotRequired[dict[str, list[dict[str, object]]]]` | — |

**この型を使う操作 / Used by** [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L21)

## MusicXmlRepeatPreview

**使う場面 / When to use**　MusicXMLの反復を既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、3つの入力のSHA-256を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Review a proposed finite plan and the exact XML, Core and mapping inputs.

~~~python
MusicXmlRepeatPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `kind: Literal['MusicXMLRepeatImportPreview']` | — |

**この型を使う操作 / Used by** [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L31) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlTempoError

**使う場面 / When to use**　MusicXMLのテンポ取り込みが失敗した理由を特定したい。

**得られるもの / Outcome**　コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

A diagnostic from the bounded MusicXML opening tempo operation.

~~~python
MusicXmlTempoError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: str` | — |
| `__init__(self, code: str, message: str) -> None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml.py#L18) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## NativeCoreMigration

**使う場面 / When to use**　5.4の単体譜面を6.0草案の対応形式へ移したい。

**得られるもの / Outcome**　移行後のCoreと元の5.4資料を識別して保管できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
NativeCoreMigration
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作 / Used by** [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) · [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L908)

## NativeOstfpMigration

**使う場面 / When to use**　5.4プロジェクトから草案形式のパッケージを作りたい。

**得られるもの / Outcome**　対応する版へ移行したZIPを得て、後から移行元をたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
NativeOstfpMigration
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**この型を使う操作 / Used by** [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1048)

## NativeOstfpMigrationPlan

**使う場面 / When to use**　移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。

**得られるもの / Outcome**　元のZIPを変更せずに適格性や対応範囲を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
NativeOstfpMigrationPlan
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L39)

## OstfpGenerationReissuePlan

**使う場面 / When to use**　古い生成依頼やContextを移行先に結び直す準備をしたい。

**得られるもの / Outcome**　依頼履歴と対応する資料を確認し、再発行の対象を選べる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

~~~python
OstfpGenerationReissuePlan
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `contexts: tuple[HistoricalGenerationContext, ...]` | — |
| `requests: tuple[HistoricalGenerationRequest, ...]` | — |
| `candidates: tuple[HistoricalGenerationCandidate, ...]` | — |

**この型を使う操作 / Used by** [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L166)

## OstfpMigrationEvidence

**使う場面 / When to use**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの / Outcome**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidence
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `path: str` | — |
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `resources: tuple[OstfpMigrationEvidenceResource, ...]` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L94)

## OstfpMigrationEvidenceBinding

**使う場面 / When to use**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの / Outcome**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidenceBinding
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `asset_id: str` | — |
| `asset_path: str` | — |
| `original: ByteSequence` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L75)

## OstfpMigrationEvidenceExtraction

**使う場面 / When to use**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの / Outcome**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidenceExtraction
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `evidence: tuple[OstfpMigrationEvidence, ...]` | — |

**この型を使う操作 / Used by** [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L102)

## OstfpMigrationEvidenceResource

**使う場面 / When to use**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの / Outcome**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidenceResource
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `resource_id: str` | — |
| `resource_kind: str` | — |
| `kind: str` | — |
| `uri: str` | — |
| `identity: ArtifactIdentity` | — |
| `media_type: str` | — |
| `dependencies: tuple[str, ...]` | — |
| `binding: OstfpMigrationEvidenceBinding \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L82)

## plan_native_ostfp_migration

**使う場面 / When to use**　移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。

**得られるもの / Outcome**　元のZIPを変更せずに適格性や対応範囲を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Determine eligibility for the package prototype without writing or rebinding it.

~~~python
plan_native_ostfp_migration(source: OstfpMigrationSource, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigrationPlan
~~~

**呼び出し方 / Call** `plan_native_ostfp_migration(source, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**戻り値 / Returns** `NativeOstfpMigrationPlan`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L52) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L880)

## plan_ostfp_generation_reissue

**使う場面 / When to use**　古い生成依頼やContextを移行先に結び直す準備をしたい。

**得られるもの / Outcome**　依頼履歴と対応する資料を確認し、再発行の対象を選べる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Inspect historical Generation contexts before any draft evidence is reissued.

~~~python
plan_ostfp_generation_reissue(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> OstfpGenerationReissuePlan
~~~

**呼び出し方 / Call** `plan_ostfp_generation_reissue(source, limits, snapshot_limits)`

**戻り値 / Returns** `OstfpGenerationReissuePlan`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L191) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1463)

## preview_musicxml_initial_tempo

**使う場面 / When to use**　MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview a MusicXML 4.0 opening tempo edit against OSTF Core 6.0.0.

~~~python
preview_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, measure_id: str | None=None, mark_id: str | None=None) -> MusicXmlInitialTempoPreview
~~~

**呼び出し方 / Call** `preview_musicxml_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)`

**戻り値 / Returns** `MusicXmlInitialTempoPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L39)

## preview_musicxml_ostfp_repeat

**使う場面 / When to use**　MusicXMLの反復をOSTFPに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、変更するメンバーを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview a repeat and the OSTFP member changes before approving it.

~~~python
preview_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, review_recordings: bool=False) -> MusicXmlOstfpRepeatPreview
~~~

**呼び出し方 / Call** `preview_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, review_recordings=review_recordings)`

**戻り値 / Returns** `MusicXmlOstfpRepeatPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L116) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## preview_musicxml_repeat

**使う場面 / When to use**　MusicXMLの反復を既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、3つの入力のSHA-256を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Review one finite repeat with exact MusicXML, Notation and Core measure ranges.

~~~python
preview_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str) -> MusicXmlRepeatPreview
~~~

**呼び出し方 / Call** `preview_musicxml_repeat(xml, score, mapping, plan_id=plan_id)`

**戻り値 / Returns** `MusicXmlRepeatPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L188) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/test_stage_repeat_plan.py#L77)

## project_candidate_core_to_baseline

**使う場面 / When to use**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの / Outcome**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Project a candidate Core to 5.4 when version-only replay reproduces the exact candidate bytes.

~~~python
project_candidate_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**呼び出し方 / Call** `project_candidate_core_to_baseline(source, max_byte_length)`

**戻り値 / Returns** `DraftCoreBaselineProjection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1030) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L860)

## project_candidate_ostfp_to_baseline

**使う場面 / When to use**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの / Outcome**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Project a candidate package with supported active companions into fixed 5.4.

~~~python
project_candidate_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**呼び出し方 / Call** `project_candidate_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値 / Returns** `DraftOstfpBaselineProjection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1504) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1684)

## project_core_to_lite

**使う場面 / When to use**　曲情報の一部を省略してLiteで交換したい。

**得られるもの / Outcome**　明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Project standalone Core to Lite with explicitly authorized Song metadata omissions.

~~~python
project_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**呼び出し方 / Call** `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)`

**戻り値 / Returns** `LiteCoreConversion`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L68) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/inspect.py#L9)

## project_draft_core_to_baseline

**使う場面 / When to use**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの / Outcome**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Project standalone draft Core when baseline migration reproduces the exact input.

~~~python
project_draft_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**呼び出し方 / Call** `project_draft_core_to_baseline(source, max_byte_length)`

**戻り値 / Returns** `DraftCoreBaselineProjection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1014) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-draft-core-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1438)

## project_draft_ostfp_to_baseline

**使う場面 / When to use**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの / Outcome**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Project active members into a newly bound 5.4 OSTFP.

~~~python
project_draft_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**呼び出し方 / Call** `project_draft_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値 / Returns** `DraftOstfpBaselineProjection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1497) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1737)

## project_ostfp_to_lite

**使う場面 / When to use**　スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい。

**得られるもの / Outcome**　曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Export a dispensable score-only project as Lite and locate authorized omissions inside its score member.

~~~python
project_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**呼び出し方 / Call** `project_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, omit_song_fields, locations)`

**戻り値 / Returns** `LiteCoreConversion`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite.py#L131) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/project.py#L8)

## project_ostfp_to_score

**使う場面 / When to use**　素材を含むプロジェクトから譜面だけを別アプリへ渡したい。

**得られるもの / Outcome**　現在のScoreを取り出し、元のOSTFPを別に保持できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Project the existing Score and retain the original package separately.

~~~python
project_ostfp_to_score(package_view: OstfpInspection) -> ScoreProjection
~~~

**呼び出し方 / Call** `project_ostfp_to_score(package_view)`

**戻り値 / Returns** `ScoreProjection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1354) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.py#L26)

## read_lite_note_window

**使う場面 / When to use**　小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい。

**得られるもの / Outcome**　960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

![Liteファイルで選択した範囲と、境界をまたぐメロディーのノート](../../../docs/images/workshop/lite-note-window.svg)

横棒がノートの発音区間です。選択範囲と重なる音を探し、元の長さを読み取れます。 The window crosses a bar line and includes overlapping notes.

Read full note gates intersecting [start_tick, end_tick) in 960-PPQ song coordinates.

~~~python
read_lite_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_events: int) -> list[LiteWindowNote]
~~~

**呼び出し方 / Call** `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)`

**戻り値 / Returns** `list[LiteWindowNote]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-lite-note-window) · [実際の呼び出し / Example](../../../examples/sdk/note-window/draw.py#L9)

## restore_candidate_history_snapshot

**使う場面 / When to use**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの / Outcome**　指定した履歴メンバーの元のZIPバイトを取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Restore the exact bytes of a selected candidate project history member.

~~~python
restore_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方 / Call** `restore_candidate_history_snapshot(source, limits, history_id, history_limits)`

**戻り値 / Returns** `RestoredDraftMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L507) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## restore_candidate_migration_source

**使う場面 / When to use**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの / Outcome**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return the exact baseline migration source from a candidate package.

~~~python
restore_candidate_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方 / Call** `restore_candidate_migration_source(source, limits, history_limits)`

**戻り値 / Returns** `RestoredDraftMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L443) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3503)

## restore_draft_history_snapshot

**使う場面 / When to use**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの / Outcome**　指定した履歴メンバーの元のZIPバイトを取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return a selected draft project history member without replaying or applying it.

~~~python
restore_draft_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方 / Call** `restore_draft_history_snapshot(source, limits, history_id, history_limits)`

**戻り値 / Returns** `RestoredDraftMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L474) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## restore_draft_migration_source

**使う場面 / When to use**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの / Outcome**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return the exact baseline migration source, independently bounded and re-inspected.

~~~python
restore_draft_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**呼び出し方 / Call** `restore_draft_migration_source(source, limits, history_limits)`

**戻り値 / Returns** `RestoredDraftMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L436) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1478)

## RestoredDraftMigrationSource

**使う場面 / When to use**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの / Outcome**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
RestoredDraftMigrationSource
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `history_id: str` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |

**この型を使う操作 / Used by** [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) · [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) · [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) · [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) · [restore_draft_migration_source](migrate.md#restore_draft_migration_source)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L429)

## ScoreProjection

**使う場面 / When to use**　素材を含むプロジェクトから譜面だけを別アプリへ渡したい。

**得られるもの / Outcome**　現在のScoreを取り出し、元のOSTFPを別に保持できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
ScoreProjection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original_package: ByteSequence` | — |
| `output: ByteSequence` | — |
| `omitted_member_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `direction: str` | — |

**この型を使う操作 / Used by** [project_ostfp_to_score](migrate.md#project_ostfp_to_score)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1346)

## stage_musicxml_initial_tempo

**使う場面 / When to use**　確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい。

**得られるもの / Outcome**　2つの入力を照合し、省略の許可に従って候補と変換報告を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage the reviewed opening tempo edit, refusing reported omissions by default.

~~~python
stage_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, expected_source_sha256: str, expected_base_sha256: str, measure_id: str | None=None, mark_id: str | None=None, allow_omissions: bool=False) -> ConversionResult
~~~

**呼び出し方 / Call** `stage_musicxml_initial_tempo(xml, score, expected_source_sha256=expected_source_sha256, expected_base_sha256=expected_base_sha256, measure_id=measure_id, mark_id=mark_id, allow_omissions=allow_omissions)`

**戻り値 / Returns** `ConversionResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L249) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L40)

## stage_musicxml_ostfp_repeat

**使う場面 / When to use**　確認済みのMusicXMLの反復をOSTFPに反映したい。

**得られるもの / Outcome**　承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Stage an approved repeat without modifying the input OSTFP archive.

~~~python
stage_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlOstfpRepeatPreview, review_recordings: bool=False, allow_omissions: bool=False) -> ConversionResult
~~~

**呼び出し方 / Call** `stage_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, accepted=accepted, review_recordings=review_recordings, allow_omissions=allow_omissions)`

**戻り値 / Returns** `ConversionResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L126) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L44)

## stage_musicxml_repeat

**使う場面 / When to use**　確認済みのMusicXMLの反復をCoreの再生順に反映したい。

**得られるもの / Outcome**　3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage the accepted repeat plan and report the input and candidate identities.

~~~python
stage_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlRepeatPreview, allow_omissions: bool=False) -> ConversionResult
~~~

**呼び出し方 / Call** `stage_musicxml_repeat(xml, score, mapping, plan_id=plan_id, accepted=accepted, allow_omissions=allow_omissions)`

**戻り値 / Returns** `ConversionResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L196) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L26)

## validate_baseline_audio_render_projections

**使う場面 / When to use**　5.4に投影したレンダーを再現して照合したい。

**得られるもの / Outcome**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Audit declared Render projections with one replay of the supplied draft.

~~~python
validate_baseline_audio_render_projections(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionValidation
~~~

**呼び出し方 / Call** `validate_baseline_audio_render_projections(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**戻り値 / Returns** `BaselineAudioRenderProjectionValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1662) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## validate_draft_audio_render_migrations

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Audit all declared render migration claims with one bounded read of source history.

~~~python
validate_draft_audio_render_migrations(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**呼び出し方 / Call** `validate_draft_audio_render_migrations(source, limits, history_limits)`

**戻り値 / Returns** `DraftAudioRenderMigrationValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L754) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_draft_audio_render_score_edits

**使う場面 / When to use**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの / Outcome**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Audit declared Score metadata render reissues with one bounded read of pre-edit history.

~~~python
validate_draft_audio_render_score_edits(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**呼び出し方 / Call** `validate_draft_audio_render_score_edits(source, limits, history_limits)`

**戻り値 / Returns** `DraftAudioRenderMigrationValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L762) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_baseline_audio_render_projection

**使う場面 / When to use**　5.4に投影したレンダーを再現して照合したい。

**得られるもの / Outcome**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify a selected baseline Render and all members reproduced by projection.

~~~python
verify_baseline_audio_render_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, render_id: str, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionVerification
~~~

**呼び出し方 / Call** `verify_baseline_audio_render_projection(baseline_source, baseline_limits, render_id, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**戻り値 / Returns** `BaselineAudioRenderProjectionVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1648) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1754)

## verify_baseline_prepared_session_projection

**使う場面 / When to use**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの / Outcome**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Reproduce a baseline prepared session using an independently supplied participant roster.

~~~python
verify_baseline_prepared_session_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, prepared_session: BaselinePreparedSessionProjection, *, max_archived_evidence_bytes: int | None=None) -> BaselinePreparedSessionProjectionVerification
~~~

**呼び出し方 / Call** `verify_baseline_prepared_session_projection(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**戻り値 / Returns** `BaselinePreparedSessionProjectionVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1740) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## verify_candidate_audio_render_migration

**使う場面 / When to use**　候補形式に移行したレンダーの根拠を確認したい。

**得られるもの / Outcome**　履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify exact candidate ZIP bytes by replaying a selected archived draft Render migration.

~~~python
verify_candidate_audio_render_migration(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> CandidateAudioRenderMigrationVerification
~~~

**呼び出し方 / Call** `verify_candidate_audio_render_migration(source, limits, history_id, history_limits)`

**戻り値 / Returns** `CandidateAudioRenderMigrationVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L1300) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## verify_draft_audio_render_migration

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify one reissue against the exact historical project and checked active bindings.

~~~python
verify_draft_audio_render_migration(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**呼び出し方 / Call** `verify_draft_audio_render_migration(draft, render_id, history_limits)`

**戻り値 / Returns** `DraftAudioRenderMigrationVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L724) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_audio_render_score_edit

**使う場面 / When to use**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの / Outcome**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify a Score metadata render reissue against its bounded pre-edit snapshot.

~~~python
verify_draft_audio_render_score_edit(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**呼び出し方 / Call** `verify_draft_audio_render_score_edit(draft, render_id, history_limits)`

**戻り値 / Returns** `DraftAudioRenderMigrationVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_conversion.py#L732) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
