# TypeScript · Read Lite and convert formats

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/migrate.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/migrate.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/migrate.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/migrate.md)

Liteファイルを読み、版や形式を変換する。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [appendCandidateHistorySnapshot](#appendcandidatehistorysnapshot) | 現在のプロジェクトに戻れるチェックポイントを残したい | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [authorBaselineProjectionProvenance](#authorbaselineprojectionprovenance) | 5.4へ投影した資料の由来を第三者に示したい | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [authorMigratedGenerationContext](#authormigratedgenerationcontext) | 移行した曲を新しい生成依頼の入力にしたい | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [authorMigratedGenerationRequest](#authormigratedgenerationrequest) | 移行後のContextに対応する生成依頼を発行したい | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [authorMigratedReproducibilitySubject](#authormigratedreproducibilitysubject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [BaselineAudioRenderReplayOptions](#baselineaudiorenderreplayoptions) | 5.4に投影したレンダーを再現して照合したい | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [collapseToLite](#collapsetolite) | 通常の譜面を小さなLiteファイルにして共有したい | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [ConversionResult](#conversionresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convertCoreToLite](#convertcoretolite) | 通常の譜面を小さなLiteファイルにして共有したい | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convertCoreToLiteResult](#convertcoretoliteresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convertLiteToCore](#convertlitetocore) | Liteの曲をCoreファイルとして他のDAWへ渡したい | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [convertOstfpToLite](#convertostfptolite) | パッケージの譜面をLiteで渡せるか調べたい | ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。 |
| [convertOstfpToLiteResult](#convertostfptoliteresult) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [DraftOstfpBaselineProjectionOptions](#draftostfpbaselineprojectionoptions) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [expandLite](#expandlite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [expandLiteBytes](#expandlitebytes) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [extractDraftOstfpBaselineBlockedCompanions](#extractdraftostfpbaselineblockedcompanions) | 5.4に戻せない付随文書も元の状態で保管したい | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [extractOstfpMigrationEvidence](#extractostfpmigrationevidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [extractOstfpMigrationReviewCompanions](#extractostfpmigrationreviewcompanions) | 移行後に人のレビューが必要な付随資料を保管したい | 参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。 |
| [inspectDraftAudioRenderProvenance](#inspectdraftaudiorenderprovenance) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [inspectDraftHistoryProject](#inspectdrafthistoryproject) | プロジェクト履歴に入っている5.4資料を開きたい | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [inspectDraftHistorySnapshot](#inspectdrafthistorysnapshot) | 編集直前の草案プロジェクトを履歴から開きたい | 対象のスナップショットを指定して、内容を検査できる。 |
| [inspectDraftOstfpBaselineCompanions](#inspectdraftostfpbaselinecompanions) | 5.4に戻す前に、一緒に移せる付随文書を確認したい | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [inspectMigratedGenerationLineage](#inspectmigratedgenerationlineage) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [LiteCollapseError](#litecollapseerror) | Liteに変換できなかった譜面の箇所を作者に知らせたい | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseIssue](#litecollapseissue) | Liteに変換できなかった譜面の箇所を作者に知らせたい | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteCollapseReason](#litecollapsereason) | Liteに変換できなかった譜面の箇所を作者に知らせたい | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [LiteConversionLocations](#liteconversionlocations) | Liteの曲をCoreファイルとして他のDAWへ渡したい | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [LiteOmittedSongField](#liteomittedsongfield) | 曲情報の一部を省略してLiteで交換したい | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [LiteWindowNote](#litewindownote) | 小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [matchesMigrationHistoryMember](#matchesmigrationhistorymember) | 取り出した履歴ファイルが記録どおりの原本か確かめたい | 宣言された識別情報と実際のバイト列との一致を判定できる。 |
| [migrateCoreToNativeDraft](#migratecoretonativedraft) | 5.4の単体譜面を6.0草案の対応形式へ移したい | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [migrateCoreWithSuppliedResources](#migratecorewithsuppliedresources) | 旧版のスコアと手元の録音を一緒に移行したい | すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。 |
| [MigratedGenerationSelection](#migratedgenerationselection) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [migrateDraftCoreToCandidate](#migratedraftcoretocandidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrateDraftOstfpToCandidate](#migratedraftostfptocandidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrateOstfpToNativeDraft](#migrateostfptonativedraft) | 5.4プロジェクトから草案形式のパッケージを作りたい | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [MusicXmlOstfpRepeatOptions](#musicxmlostfprepeatoptions) | 反復の録音レビューを指定したい | 対象のPerformance Planと録音レビューの有無を指定できる。 |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [MusicXmlOstfpRepeatResult](#musicxmlostfprepeatresult) | OSTFP反復の保存候補と変更箇所を確認したい | 保存候補、変更メンバー、入力と出力の識別情報を受け取れる。 |
| [MusicXmlOstfpRepeatStageOptions](#musicxmlostfprepeatstageoptions) | 確認済みのOSTFP反復プレビューを適用したい | 対象プランと書式の省略方針を指定できる。 |
| [MusicXmlRepeatOptions](#musicxmlrepeatoptions) | Coreに追加するPerformance PlanのIDを指定したい | 反復候補のIDを明示して、既存の同一プランに対応付けられる。 |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [MusicXmlRepeatResult](#musicxmlrepeatresult) | 反復の取り込み結果と情報損失を確認したい | 完全変換、一部変換、拒否と、入力や出力の識別情報を確認できる。 |
| [MusicXmlRepeatStageOptions](#musicxmlrepeatstageoptions) | 確認済みの反復と書式の省略を指定したい | プレビューと省略方針に基づいて書き出し候補を検査できる。 |
| [MusicXmlTempoError](#musicxmltempoerror) | MusicXMLのテンポ取り込みが失敗した理由を特定したい | コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。 |
| [MusicXmlTempoOptions](#musicxmltempooptions) | 表示用の速度記号を対応する小節に結び付けたい | 対応する冒頭小節と新しい速度記号のIDを指定できる。 |
| [MusicXmlTempoResult](#musicxmltemporesult) | 冒頭テンポの取り込みが完了か部分変換かを表示したい | 完了・部分変換・拒否を判別し、候補と省略箇所を確認できる。 |
| [MusicXmlTempoStageOptions](#musicxmltempostageoptions) | 確認後に元XMLやCoreが変わっていないか確認したい | 2つのSHA-256と省略の許可を指定して候補を確定前に検査できる。 |
| [planNativeOstfpMigration](#plannativeostfpmigration) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [planOstfpGenerationReissue](#planostfpgenerationreissue) | 古い生成依頼やContextを移行先に結び直す準備をしたい | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [previewMusicXmlInitialTempo](#previewmusicxmlinitialtempo) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [previewMusicXmlOstfpRepeat](#previewmusicxmlostfprepeat) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [previewMusicXmlRepeat](#previewmusicxmlrepeat) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [projectCandidateCoreToBaseline](#projectcandidatecoretobaseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [projectCandidateOstfpToBaseline](#projectcandidateostfptobaseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [projectCoreToLite](#projectcoretolite) | 曲情報の一部を省略してLiteで交換したい | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [projectDraftCoreToBaseline](#projectdraftcoretobaseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [projectDraftOstfpToBaseline](#projectdraftostfptobaseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [projectOstfpToLite](#projectostfptolite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [projectOstfpToScore](#projectostfptoscore) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [readLiteNoteWindow](#readlitenotewindow) | 小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [restoreCandidateHistorySnapshot](#restorecandidatehistorysnapshot) | 過去の編集時点のプロジェクトを取り出したい | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restoreCandidateMigrationSource](#restorecandidatemigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [restoreDraftHistorySnapshot](#restoredrafthistorysnapshot) | 過去の編集時点のプロジェクトを取り出したい | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restoreDraftMigrationSource](#restoredraftmigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [stageMusicXmlInitialTempo](#stagemusicxmlinitialtempo) | 確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい | 2つの入力を照合し、省略の許可に従って候補と変換報告を返す。 |
| [stageMusicXmlOstfpRepeat](#stagemusicxmlostfprepeat) | 確認済みのMusicXMLの反復をOSTFPに反映したい | 承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。 |
| [stageMusicXmlRepeat](#stagemusicxmlrepeat) | 確認済みのMusicXMLの反復をCoreの再生順に反映したい | 3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。 |
| [validateBaselineAudioRenderProjections](#validatebaselineaudiorenderprojections) | 5.4に投影したレンダーを再現して照合したい | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [validateDraftAudioRenderMigrations](#validatedraftaudiorendermigrations) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [validateDraftAudioRenderScoreEdits](#validatedraftaudiorenderscoreedits) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [verifyBaselineAudioRenderProjection](#verifybaselineaudiorenderprojection) | 5.4に投影したレンダーを再現して照合したい | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [verifyBaselinePreparedSessionProjection](#verifybaselinepreparedsessionprojection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [verifyCandidateAudioRenderMigration](#verifycandidateaudiorendermigration) | 候補形式に移行したレンダーの根拠を確認したい | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [verifyDraftAudioRenderMigration](#verifydraftaudiorendermigration) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [verifyDraftAudioRenderScoreEdit](#verifydraftaudiorenderscoreedit) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |

## appendCandidateHistorySnapshot

**使う場面 / When to use**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの / Outcome**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Append the input candidate ZIP itself as a named checkpoint.

~~~typescript
appendCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await appendCandidateHistorySnapshot(source, limits, historyId, path)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L369) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## authorBaselineProjectionProvenance

**使う場面 / When to use**　5.4へ投影した資料の由来を第三者に示したい。

**得られるもの / Outcome**　投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Author an external 5.4 exact-byte provenance report after replaying the projection.

~~~typescript
authorBaselineProjectionProvenance(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, input: { id: string; draftUri: string; baselineUri: string; maxDocumentBytes: number; preparedSession?: BaselinePreparedSessionProjection; maxArchivedEvidenceBytes?: number }): Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorBaselineProjectionProvenance(baselineSource, baselineLimits, draftSource, draftLimits, input)`

**戻り値 / Returns** `Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1191) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4574)

## authorMigratedGenerationContext

**使う場面 / When to use**　移行した曲を新しい生成依頼の入力にしたい。

**得られるもの / Outcome**　過去のスナップショットと照合された新しいContextを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Migrate a verified historical musical snapshot and author a new external draft Context.

~~~typescript
authorMigratedGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits, input: { sourceContextId: string; contextId: string; maxDocumentBytes: number }): Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...
~~~

**呼び出し方 / Call** `await authorMigratedGenerationContext(source, limits, snapshotLimits, input)`

**戻り値 / Returns** `Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L151) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L26)

## authorMigratedGenerationRequest

**使う場面 / When to use**　移行後のContextに対応する生成依頼を発行したい。

**得られるもの / Outcome**　新しいRequestと以前の依頼への系譜を区別して保持できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Author a new request from the verified migrated Context and return lineage separately.

~~~typescript
authorMigratedGenerationRequest(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, selection: MigratedGenerationSelection, input: DraftGenerationInput): Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorMigratedGenerationRequest(source, limits, draft, draftLimits, context, maxDocumentBytes, selection, input)`

**戻り値 / Returns** `Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L34)

## authorMigratedReproducibilitySubject

**使う場面 / When to use**　ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。

**得られるもの / Outcome**　古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Preserve baseline observations in history and author an unknown assertion for the migrated subject.

~~~typescript
authorMigratedReproducibilitySubject(source: Uint8Array, limits: OstfpLimits, input: { documentPath: string; claimId: string; maxDocumentBytes: number }): Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...
~~~

**呼び出し方 / Call** `await authorMigratedReproducibilitySubject(source, limits, input)`

**戻り値 / Returns** `Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L767) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L919)

## BaselineAudioRenderReplayOptions

**使う場面 / When to use**　5.4に投影したレンダーを再現して照合したい。

**得られるもの / Outcome**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
BaselineAudioRenderReplayOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `candidateSource?: boolean` | — |

**この型を使う操作 / Used by** [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) · [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1095)

## BaselinePreparedSessionProjection

**使う場面 / When to use**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの / Outcome**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
BaselinePreparedSessionProjection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `participants: readonly BaselineSessionParticipant[]` | — |
| `maxDocumentBytes: number` | — |

**この型を使う操作 / Used by** [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L873) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## collapseToLite

**使う場面 / When to use**　通常の譜面を小さなLiteファイルにして共有したい。

**得られるもの / Outcome**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Collapse a standalone Core JSON value only if re-expansion reproduces it completely.

~~~typescript
collapseToLite(value: unknown, maxEvents: number): Record<string, unknown>
~~~

**呼び出し方 / Call** `collapseToLite(value, maxEvents)`

**戻り値 / Returns** `Record<string, unknown>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L548) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## ConversionResult

**使う場面 / When to use**　CoreからLiteへの変換結果をアプリの画面に表示したい。

**得られるもの / Outcome**　完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Outcome of a Lite conversion and its existing conversion report.

~~~typescript
type ConversionResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: ReturnType<typeof completedReport> } | { readonly status: "rejected"; readonly candidate?: never; readonly report: Readonly<Record<string, unknown>> }
~~~

**この型を使う操作 / Used by** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L726) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convertCoreToLite

**使う場面 / When to use**　通常の譜面を小さなLiteファイルにして共有したい。

**得られるもの / Outcome**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Convert standalone Core bytes to Lite only after exact logical round-trip validation.

~~~typescript
convertCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**呼び出し方 / Call** `await convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**戻り値 / Returns** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L38) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5555)

## convertCoreToLiteResult

**使う場面 / When to use**　CoreからLiteへの変換結果をアプリの画面に表示したい。

**得られるもの / Outcome**　完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Return the Lite candidate or the structural refusal report for a Core score.

~~~typescript
convertCoreToLiteResult(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**呼び出し方 / Call** `await convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields)`

**戻り値 / Returns** `Promise<ConversionResult>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L732) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#handle-a-core-to-lite-result) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/result.mjs#L26)

## convertLiteToCore

**使う場面 / When to use**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの / Outcome**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Serialize a Lite expansion and identify both exact artifacts.

~~~typescript
convertLiteToCore(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**呼び出し方 / Call** `await convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**戻り値 / Returns** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5521)

## convertOstfpToLite

**使う場面 / When to use**　パッケージの譜面をLiteで渡せるか調べたい。

**得られるもの / Outcome**　ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [OSTFP](../../../docs/OVERVIEW.md#project)

Pass null to retain the project identity, or explicitly identify a dispensable wrapper.

~~~typescript
convertOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**呼び出し方 / Call** `await convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations)`

**戻り値 / Returns** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L125) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5656)

## convertOstfpToLiteResult

**使う場面 / When to use**　OSTFPからLiteへの変換で残せない要素を確認したい。

**得られるもの / Outcome**　変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return a Lite candidate or the structural refusal report for a project archive.

~~~typescript
convertOstfpToLiteResult(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**呼び出し方 / Call** `await convertOstfpToLiteResult(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations, omitSongFields)`

**戻り値 / Returns** `Promise<ConversionResult>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L742) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/result.mjs#L40)

## DraftAudioRenderMigrationDiagnostic

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
DraftAudioRenderMigrationDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1084)

## DraftAudioRenderProvenanceDiagnostic

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
DraftAudioRenderProvenanceDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `hopIndex: number` | — |
| `renderId: string` | — |

**この型を使う操作 / Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1467)

## DraftAudioRenderProvenanceHop

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
DraftAudioRenderProvenanceHop
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `kind: "score-edit" \| "migration"` | — |

**この型を使う操作 / Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1463)

## DraftAudioRenderProvenanceLimits

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
DraftAudioRenderProvenanceLimits
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `historyLimits: OstfpLimits` | — |
| `maxHops: number` | — |
| `maxTotalArchiveBytes: number` | — |
| `maxTotalExpandedBytes: number` | — |

**この型を使う操作 / Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1456)

## DraftOstfpBaselineProjectionOptions

**使う場面 / When to use**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの / Outcome**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
DraftOstfpBaselineProjectionOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `preparedSession?: BaselinePreparedSessionProjection` | — |
| `maxArchivedEvidenceBytes?: number` | — |

**この型を使う操作 / Used by** [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) · [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L878)

## expandLite

**使う場面 / When to use**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの / Outcome**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

![4小節のコード進行を譜面上のtickに配置したコード譜](../music/chord-chart.svg)

Liteの4小節をCoreに展開した例です。Am・F・C・Gが各3840 tick続きます。区間の開始と長さを使ってコード名を表示できます。 Each chord in this Lite song occupies one bar of the expanded score.

Expand a JSON logical value to fresh Core 5.4.0 under a caller-selected output event limit.

~~~typescript
expandLite(value: unknown, maxEvents: number): { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }
~~~

**呼び出し方 / Call** `expandLite(value, maxEvents)`

**戻り値 / Returns** `{ format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L415) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## expandLiteBytes

**使う場面 / When to use**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの / Outcome**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Expand bounded Lite UTF-8 bytes while retaining the exact original artifact.

~~~typescript
expandLiteBytes(source: Uint8Array, maxByteLength: number, maxEvents: number): { original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...
~~~

**呼び出し方 / Call** `expandLiteBytes(source, maxByteLength, maxEvents)`

**戻り値 / Returns** `{ original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L8) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/first-chart/chart.mjs#L7)

## extractDraftOstfpBaselineBlockedCompanions

**使う場面 / When to use**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの / Outcome**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Preserve blocked companion bytes alongside their exact source ZIP identity.

~~~typescript
extractDraftOstfpBaselineBlockedCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**呼び出し方 / Call** `await extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L820) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4632)

## extractOstfpMigrationEvidence

**使う場面 / When to use**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの / Outcome**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Read exact baseline evidence members requiring explicit reissue for draft migration.

~~~typescript
extractOstfpMigrationEvidence(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...
~~~

**呼び出し方 / Call** `await extractOstfpMigrationEvidence(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L47) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L900)

## extractOstfpMigrationReviewCompanions

**使う場面 / When to use**　移行後に人のレビューが必要な付随資料を保管したい。

**得られるもの / Outcome**　参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Extract exact baseline members that need review before draft rebinding.

~~~typescript
extractOstfpMigrationReviewCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**呼び出し方 / Call** `await extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L833) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2577)

## inspectDraftAudioRenderProvenance

**使う場面 / When to use**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの / Outcome**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Follow one render's declared chain under independent and cumulative history limits.

~~~typescript
inspectDraftAudioRenderProvenance(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, limits: DraftAudioRenderProvenanceLimits): Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>
~~~

**呼び出し方 / Call** `await inspectDraftAudioRenderProvenance(draft, renderId, limits)`

**戻り値 / Returns** `Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1473) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4234)

## inspectDraftHistoryProject

**使う場面 / When to use**　プロジェクト履歴に入っている5.4資料を開きたい。

**得られるもの / Outcome**　履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Explicitly open one historical baseline project under independent ZIP limits.

~~~typescript
inspectDraftHistoryProject(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectDraftHistoryProject(draft, historyId, limits)`

**戻り値 / Returns** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L316) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3882)

## inspectDraftHistorySnapshot

**使う場面 / When to use**　編集直前の草案プロジェクトを履歴から開きたい。

**得られるもの / Outcome**　対象のスナップショットを指定して、内容を検査できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Explicitly open one recorded pre-edit draft project under independent ZIP limits.

~~~typescript
inspectDraftHistorySnapshot(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await inspectDraftHistorySnapshot(draft, historyId, limits)`

**戻り値 / Returns** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L353) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4049)

## inspectDraftOstfpBaselineCompanions

**使う場面 / When to use**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの / Outcome**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect companion compatibility without constructing a baseline package.

~~~typescript
inspectDraftOstfpBaselineCompanions(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>
~~~

**呼び出し方 / Call** `await inspectDraftOstfpBaselineCompanions(source, limits)`

**戻り値 / Returns** ``Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>``

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L815) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4596)

## inspectMigratedGenerationLineage

**使う場面 / When to use**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの / Outcome**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Associate fresh draft Context evidence with one explicitly selected historical candidate.

~~~typescript
inspectMigratedGenerationLineage(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxContextBytes: number, selection: MigratedGenerationSelection): Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await inspectMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection)`

**戻り値 / Returns** `Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L174) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L992)

## LiteCollapseError

**使う場面 / When to use**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの / Outcome**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~typescript
LiteCollapseError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `issues: readonly LiteCollapseIssue[]` | — |
| `report?: Readonly<Record<string, unknown>>` | — |
| `constructor(readonly pointer: string, readonly reason: LiteCollapseReason, readonly documentPath?: string, issues: readonly LiteCollapseIssue[] = [{ pointer, reason }], readonly truncated = false): LiteCollapseError` | — |

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L522) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

**使う場面 / When to use**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの / Outcome**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~typescript
LiteCollapseIssue
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `pointer: string` | — |
| `reason: LiteCollapseReason` | — |
| `documentPath?: string` | — |

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L514)

## LiteCollapseReason

**使う場面 / When to use**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの / Outcome**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~typescript
type LiteCollapseReason = "outside-subset" | "source-member" | "missing-member" | "array-length" | "different-value"
~~~

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L512)

## LiteConversionLocations

**使う場面 / When to use**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの / Outcome**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
LiteConversionLocations
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `sourceUri: string` | — |
| `outputUri: string` | — |

**この型を使う操作 / Used by** [convertCoreToLite](migrate.md#convertcoretolite) · [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertLiteToCore](migrate.md#convertlitetocore) · [convertOstfpToLite](migrate.md#convertostfptolite) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## LiteOmittedSongField

**使う場面 / When to use**　曲情報の一部を省略してLiteで交換したい。

**得られるもの / Outcome**　明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
type LiteOmittedSongField = "subtitle" | "description" | "languages"
~~~

**この型を使う操作 / Used by** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) · [projectCoreToLite](migrate.md#projectcoretolite) · [projectOstfpToLite](migrate.md#projectostfptolite)

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L49)

## LiteWindowNote

**使う場面 / When to use**　小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい。

**得られるもの / Outcome**　960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

~~~typescript
LiteWindowNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

**この型を使う操作 / Used by** [readLiteNoteWindow](migrate.md#readlitenotewindow)

[宣言 / Source](../../../sdk/typescript/src/lite-note-window.ts#L4)

## matchesMigrationHistoryMember

**使う場面 / When to use**　取り出した履歴ファイルが記録どおりの原本か確かめたい。

**得られるもの / Outcome**　宣言された識別情報と実際のバイト列との一致を判定できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Compare an already bounded history member to its declared exact identity.

~~~typescript
matchesMigrationHistoryMember(member: ByteSequence, expected: ArtifactIdentity): Promise<boolean>
~~~

**呼び出し方 / Call** `await matchesMigrationHistoryMember(member, expected)`

**戻り値 / Returns** `Promise<boolean>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L417) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5190)

## migrateCoreToNativeDraft

**使う場面 / When to use**　5.4の単体譜面を6.0草案の対応形式へ移したい。

**得られるもの / Outcome**　移行後のCoreと元の5.4資料を識別して保管できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Migrate standalone 5.4 Core and return both exact artifacts.

~~~typescript
migrateCoreToNativeDraft(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await migrateCoreToNativeDraft(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L478) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L822)

## migrateCoreWithSuppliedResources

**使う場面 / When to use**　旧版のスコアと手元の録音を一緒に移行したい。

**得られるもの / Outcome**　すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ長さの2つのWAVを照合する](../../../docs/images/workshop/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

Migrate a standalone 5.4 score to 6.0 with the host-selected bytes for every declared resource.

~~~typescript
migrateCoreWithSuppliedResources(source: Uint8Array, suppliedResources: ReadonlyMap<string, Uint8Array>, maxScoreBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number): Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)`

**戻り値 / Returns** `Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L423) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [実際の呼び出し / Example](../../../examples/sdk/workshop/upgrade-with-media.mjs#L7)

## MigratedGenerationSelection

**使う場面 / When to use**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの / Outcome**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

~~~typescript
MigratedGenerationSelection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `candidateId: string` | — |
| `contextRole: "base" \| "output"` | — |
| `snapshotLimits: OstfpLimits` | — |

**この型を使う操作 / Used by** [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) · [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L182)

## migrateDraftCoreToCandidate

**使う場面 / When to use**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの / Outcome**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Convert a standalone draft Core in the verified baseline-compatible subset.

~~~typescript
migrateDraftCoreToCandidate(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await migrateDraftCoreToCandidate(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L508) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L823)

## migrateDraftOstfpToCandidate

**使う場面 / When to use**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの / Outcome**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Convert a scoped draft OSTFP, retaining its original ZIP and unchanged member bytes.

~~~typescript
migrateDraftOstfpToCandidate(source: Uint8Array, limits: OstfpLimits, options: { readonly reissueAudioRenders?: boolean } = {}): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>
~~~

**呼び出し方 / Call** `await migrateDraftOstfpToCandidate(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L636) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L18)

## migrateOstfpToNativeDraft

**使う場面 / When to use**　5.4プロジェクトから草案形式のパッケージを作りたい。

**得られるもの / Outcome**　対応する版へ移行したZIPを得て、後から移行元をたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Write and re-open the draft-1 migration of an eligible baseline package.

~~~typescript
migrateOstfpToNativeDraft(source: Uint8Array, limits: OstfpLimits, options: OstfpMigrationOptions = {}): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...
~~~

**呼び出し方 / Call** `await migrateOstfpToNativeDraft(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L559) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L17)

## MusicXmlInitialTempoPreview

**使う場面 / When to use**　MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Review data and exact identities for the two opening tempo inputs.

~~~typescript
type MusicXmlInitialTempoPreview = ReturnType<typeof preview> & { readonly baseSha256: string; readonly sourceSha256: string; }
~~~

**この型を使う操作 / Used by** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[宣言 / Source](../../../sdk/typescript/src/musicxml-tempo-stage.ts#L33)

## MusicXmlOstfpRepeatOptions

**使う場面 / When to use**　反復の録音レビューを指定したい。

**得られるもの / Outcome**　対象のPerformance Planと録音レビューの有無を指定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Select the finite plan and optionally review the source frames of native recordings.

~~~typescript
MusicXmlOstfpRepeatOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `reviewRecordings?: boolean` | — |

**この型を使う操作 / Used by** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-package.ts#L34)

## MusicXmlOstfpRepeatPreview

**使う場面 / When to use**　MusicXMLの反復をOSTFPに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、変更するメンバーを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Review the finite repeat, exact archive identity and members that would change.

~~~typescript
type MusicXmlOstfpRepeatPreview = Omit<MusicXmlRepeatPreview, "kind"> & { readonly kind: "MusicXMLRepeatPackagePreview"; readonly packageSha256: string; readonly changedMembers: readonly string[]; readonly recordingReview?: Awaited<ReturnType<typeof reviewNativeRecordings>>; }
~~~

**この型を使う操作 / Used by** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-package.ts#L26)

## MusicXmlOstfpRepeatResult

**使う場面 / When to use**　OSTFP反復の保存候補と変更箇所を確認したい。

**得られるもの / Outcome**　保存候補、変更メンバー、入力と出力の識別情報を受け取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

A staged package or strict refusal with the proposed omissions.

~~~typescript
type MusicXmlOstfpRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: PackageReport & { readonly output: PackageIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: PackageReport }
~~~

**この型を使う操作 / Used by** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-package.ts#L52)

## MusicXmlOstfpRepeatStageOptions

**使う場面 / When to use**　確認済みのOSTFP反復プレビューを適用したい。

**得られるもの / Outcome**　対象プランと書式の省略方針を指定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Supply the reviewed package plan and decide whether to omit unsupported formatting.

~~~typescript
MusicXmlOstfpRepeatStageOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `accepted: MusicXmlOstfpRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**この型を使う操作 / Used by** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-package.ts#L39)

## MusicXmlRepeatOptions

**使う場面 / When to use**　Coreに追加するPerformance PlanのIDを指定したい。

**得られるもの / Outcome**　反復候補のIDを明示して、既存の同一プランに対応付けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Identify the finite Performance Plan in the existing Core score.

~~~typescript
MusicXmlRepeatOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `planId: string` | — |

**この型を使う操作 / Used by** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-stage.ts#L13)

## MusicXmlRepeatPreview

**使う場面 / When to use**　MusicXMLの反復を既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、3つの入力のSHA-256を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Review the finite Visits and the exact identities of the XML, Core and measure map.

~~~typescript
type MusicXmlRepeatPreview = ReturnType<typeof planRepeat> & { readonly sourceSha256: string; readonly baseSha256: string; readonly mappingSha256: string; }
~~~

**この型を使う操作 / Used by** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-stage.ts#L24) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlRepeatResult

**使う場面 / When to use**　反復の取り込み結果と情報損失を確認したい。

**得られるもの / Outcome**　完全変換、一部変換、拒否と、入力や出力の識別情報を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

A staged repeat candidate or a strict refusal with the formatting omissions.

~~~typescript
type MusicXmlRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: RepeatReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: RepeatReport }
~~~

**この型を使う操作 / Used by** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-stage.ts#L40)

## MusicXmlRepeatStageOptions

**使う場面 / When to use**　確認済みの反復と書式の省略を指定したい。

**得られるもの / Outcome**　プレビューと省略方針に基づいて書き出し候補を検査できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Supply the exact preview and explicitly decide whether to omit unsupported formatting.

~~~typescript
MusicXmlRepeatStageOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `accepted: MusicXmlRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**この型を使う操作 / Used by** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-stage.ts#L18)

## MusicXmlTempoError

**使う場面 / When to use**　MusicXMLのテンポ取り込みが失敗した理由を特定したい。

**得られるもの / Outcome**　コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

A diagnostic from the bounded MusicXML opening tempo operation.

~~~typescript
MusicXmlTempoError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(readonly code: string, message: string): MusicXmlTempoError` | — |

[宣言 / Source](../../../sdk/typescript/src/musicxml-tempo.ts#L13) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## MusicXmlTempoOptions

**使う場面 / When to use**　表示用の速度記号を対応する小節に結び付けたい。

**得られるもの / Outcome**　対応する冒頭小節と新しい速度記号のIDを指定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Notation IDs used to map or insert a printed opening tempo mark.

~~~typescript
MusicXmlTempoOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `measureId?: string` | — |
| `markId?: string` | — |

**この型を使う操作 / Used by** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[宣言 / Source](../../../sdk/typescript/src/musicxml-tempo-stage.ts#L20)

## MusicXmlTempoResult

**使う場面 / When to use**　冒頭テンポの取り込みが完了か部分変換かを表示したい。

**得られるもの / Outcome**　完了・部分変換・拒否を判別し、候補と省略箇所を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

A staged opening tempo candidate or a strict refusal with omission locations.

~~~typescript
type MusicXmlTempoResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: TempoReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: TempoReport }
~~~

**この型を使う操作 / Used by** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[宣言 / Source](../../../sdk/typescript/src/musicxml-tempo-stage.ts#L48)

## MusicXmlTempoStageOptions

**使う場面 / When to use**　確認後に元XMLやCoreが変わっていないか確認したい。

**得られるもの / Outcome**　2つのSHA-256と省略の許可を指定して候補を確定前に検査できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

The reviewed XML and Core identities and the caller's omission policy.

~~~typescript
MusicXmlTempoStageOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `expectedSourceSha256: string` | — |
| `expectedBaseSha256: string` | — |
| `allowOmissions?: boolean` | — |

**この型を使う操作 / Used by** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[宣言 / Source](../../../sdk/typescript/src/musicxml-tempo-stage.ts#L26)

## planNativeOstfpMigration

**使う場面 / When to use**　移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。

**得られるもの / Outcome**　元のZIPを変更せずに適格性や対応範囲を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Determine eligibility for the package prototype without writing or rebinding it.

~~~typescript
planNativeOstfpMigration(source: Awaited<ReturnType<typeof inspectOstfpMigrationSource>>, options: OstfpMigrationOptions = {}): Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>
~~~

**呼び出し方 / Call** `planNativeOstfpMigration(source, options)`

**戻り値 / Returns** `Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L840)

## planOstfpGenerationReissue

**使う場面 / When to use**　古い生成依頼やContextを移行先に結び直す準備をしたい。

**得られるもの / Outcome**　依頼履歴と対応する資料を確認し、再発行の対象を選べる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Generation](../../../docs/OVERVIEW.md#generation)

Inspect historical Generation contexts before any draft evidence is reissued.

~~~typescript
planOstfpGenerationReissue(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...
~~~

**呼び出し方 / Call** `await planOstfpGenerationReissue(source, limits, snapshotLimits)`

**戻り値 / Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L86) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L22)

## previewMusicXmlInitialTempo

**使う場面 / When to use**　MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview a MusicXML 4.0 opening tempo edit against OSTF Core 6.0.0.

~~~typescript
previewMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoOptions = {}): Promise<MusicXmlInitialTempoPreview>
~~~

**呼び出し方 / Call** `await previewMusicXmlInitialTempo(xml, score, options)`

**戻り値 / Returns** `Promise<MusicXmlInitialTempoPreview>`

[宣言 / Source](../../../sdk/typescript/src/musicxml-tempo-stage.ts#L181) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L83)

## previewMusicXmlOstfpRepeat

**使う場面 / When to use**　MusicXMLの反復をOSTFPに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、変更するメンバーを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview a finite MusicXML repeat in OSTFP 2.0 and optionally review native recording windows.

~~~typescript
previewMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, reviewRecordings = false }: MusicXmlOstfpRepeatOptions): Promise<MusicXmlOstfpRepeatPreview>
~~~

**呼び出し方 / Call** `await previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, reviewRecordings = false })`

**戻り値 / Returns** `Promise<MusicXmlOstfpRepeatPreview>`

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-package.ts#L186) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L252)

## previewMusicXmlRepeat

**使う場面 / When to use**　MusicXMLの反復を既存のCoreに取り込む前に確認したい。

**得られるもの / Outcome**　小節の対応、訪問順、3つの入力のSHA-256を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview a finite MusicXML repeat against explicitly mapped measures of a Core 6.0.0 score.

~~~typescript
previewMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId }: MusicXmlRepeatOptions): Promise<MusicXmlRepeatPreview>
~~~

**呼び出し方 / Call** `await previewMusicXmlRepeat(xml, score, mapping, { planId })`

**戻り値 / Returns** `Promise<MusicXmlRepeatPreview>`

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-stage.ts#L161) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L35)

## projectCandidateCoreToBaseline

**使う場面 / When to use**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの / Outcome**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Project a candidate Core to 5.4 when version-only replay reproduces the exact candidate bytes.

~~~typescript
projectCandidateCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await projectCandidateCoreToBaseline(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L541) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L821)

## projectCandidateOstfpToBaseline

**使う場面 / When to use**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの / Outcome**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Project a candidate package with supported active companions into fixed 5.4.

~~~typescript
projectCandidateOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**呼び出し方 / Call** `await projectCandidateOstfpToBaseline(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L890) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L21)

## projectCoreToLite

**使う場面 / When to use**　曲情報の一部を省略してLiteで交換したい。

**得られるもの / Outcome**　明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core)

Project standalone Core to Lite with explicitly authorized Song metadata omissions.

~~~typescript
projectCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**呼び出し方 / Call** `await projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)`

**戻り値 / Returns** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L60) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/inspect.mjs#L6)

## projectDraftCoreToBaseline

**使う場面 / When to use**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの / Outcome**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Project standalone draft Core when the baseline migration reproduces the exact input.

~~~typescript
projectDraftCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await projectDraftCoreToBaseline(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L522) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-draft-core-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L896)

## projectDraftOstfpToBaseline

**使う場面 / When to use**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの / Outcome**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Project current active draft members into a 5.4 package with newly bound companions.

~~~typescript
projectDraftOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**呼び出し方 / Call** `await projectDraftOstfpToBaseline(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L884) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1101)

## projectOstfpToLite

**使う場面 / When to use**　スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい。

**得られるもの / Outcome**　曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Export a dispensable score-only project as Lite, recording every authorized Song omission at its archive member.

~~~typescript
projectOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**呼び出し方 / Call** `await projectOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, omitSongFields, locations)`

**戻り値 / Returns** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L135) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/lite-projection/project.mjs#L6)

## projectOstfpToScore

**使う場面 / When to use**　素材を含むプロジェクトから譜面だけを別アプリへ渡したい。

**得られるもの / Outcome**　現在のScoreを取り出し、元のOSTFPを別に保持できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Explicitly project a package to its existing Score; retain the package separately.

~~~typescript
projectOstfpToScore(packageView: OstfpInspection): Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>
~~~

**呼び出し方 / Call** `projectOstfpToScore(packageView)`

**戻り値 / Returns** `Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1542) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.mjs#L19)

## readLiteNoteWindow

**使う場面 / When to use**　小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい。

**得られるもの / Outcome**　960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。

**仕様分野 / Area**　[Lite](../../../docs/OVERVIEW.md#lite)

![Liteファイルで選択した範囲と、境界をまたぐメロディーのノート](../../../docs/images/workshop/lite-note-window.svg)

横棒がノートの発音区間です。選択範囲と重なる音を探し、元の長さを読み取れます。 The window crosses a bar line and includes overlapping notes.

Read full note gates intersecting [startTick, endTick) in 960-PPQ song coordinates.

~~~typescript
readLiteNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxEvents: number): LiteWindowNote[]
~~~

**呼び出し方 / Call** `readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)`

**戻り値 / Returns** `LiteWindowNote[]`

[宣言 / Source](../../../sdk/typescript/src/lite-note-window.ts#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-lite-note-window) · [実際の呼び出し / Example](../../../examples/sdk/note-window/read.mjs#L4)

## restoreCandidateHistorySnapshot

**使う場面 / When to use**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの / Outcome**　指定した履歴メンバーの元のZIPバイトを取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Restore the exact bytes of a selected candidate project history member.

~~~typescript
restoreCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**呼び出し方 / Call** `await restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L393) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L15)

## restoreCandidateMigrationSource

**使う場面 / When to use**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの / Outcome**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return the exact baseline migration source from a candidate package.

~~~typescript
restoreCandidateMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await restoreCandidateMigrationSource(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L337) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L22)

## restoreDraftHistorySnapshot

**使う場面 / When to use**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの / Outcome**　指定した履歴メンバーの元のZIPバイトを取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return a selected draft project history member without replaying or applying it.

~~~typescript
restoreDraftHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**呼び出し方 / Call** `await restoreDraftHistorySnapshot(source, limits, historyId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L359) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## restoreDraftMigrationSource

**使う場面 / When to use**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの / Outcome**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return the exact baseline migration source, independently bounded and re-inspected.

~~~typescript
restoreDraftMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await restoreDraftMigrationSource(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L331) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L18)

## stageMusicXmlInitialTempo

**使う場面 / When to use**　確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい。

**得られるもの / Outcome**　2つの入力を照合し、省略の許可に従って候補と変換報告を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage the reviewed opening tempo edit, refusing reported omissions by default.

~~~typescript
stageMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoStageOptions): Promise<MusicXmlTempoResult>
~~~

**呼び出し方 / Call** `await stageMusicXmlInitialTempo(xml, score, options)`

**戻り値 / Returns** `Promise<MusicXmlTempoResult>`

[宣言 / Source](../../../sdk/typescript/src/musicxml-tempo-stage.ts#L191) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L86)

## stageMusicXmlOstfpRepeat

**使う場面 / When to use**　確認済みのMusicXMLの反復をOSTFPに反映したい。

**得られるもの / Outcome**　承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Stage a reviewed OSTFP repeat and rebind the changed Score and companion without changing the assets.

~~~typescript
stageMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false, reviewRecordings = false }: MusicXmlOstfpRepeatStageOptions): Promise<MusicXmlOstfpRepeatResult>
~~~

**呼び出し方 / Call** `await stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions = false, reviewRecordings = false })`

**戻り値 / Returns** `Promise<MusicXmlOstfpRepeatResult>`

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-package.ts#L195) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L254)

## stageMusicXmlRepeat

**使う場面 / When to use**　確認済みのMusicXMLの反復をCoreの再生順に反映したい。

**得られるもの / Outcome**　3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage the accepted repeat plan, checking all three inputs and any proposed formatting omissions.

~~~typescript
stageMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false }: MusicXmlRepeatStageOptions): Promise<MusicXmlRepeatResult>
~~~

**呼び出し方 / Call** `await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted, allowOmissions = false })`

**戻り値 / Returns** `Promise<MusicXmlRepeatResult>`

[宣言 / Source](../../../sdk/typescript/src/musicxml-repeat-stage.ts#L186) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L39)

## validateBaselineAudioRenderProjections

**使う場面 / When to use**　5.4に投影したレンダーを再現して照合したい。

**得られるもの / Outcome**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Audit declared baseline Render projections with one replay of the supplied draft.

~~~typescript
validateBaselineAudioRenderProjections(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await validateBaselineAudioRenderProjections(baselineSource, baselineLimits, draftSource, draftLimits, options)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3852)

## validateDraftAudioRenderMigrations

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Audit all declared render migration claims with a single bounded read of the source history.

~~~typescript
validateDraftAudioRenderMigrations(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...
~~~

**呼び出し方 / Call** `await validateDraftAudioRenderMigrations(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1407) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4180)

## validateDraftAudioRenderScoreEdits

**使う場面 / When to use**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの / Outcome**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Audit declared Score metadata render reissues with one bounded read of pre-edit history.

~~~typescript
validateDraftAudioRenderScoreEdits(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...
~~~

**呼び出し方 / Call** `await validateDraftAudioRenderScoreEdits(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1412) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4165)

## verifyBaselineAudioRenderProjection

**使う場面 / When to use**　5.4に投影したレンダーを再現して照合したい。

**得られるもの / Outcome**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify a selected baseline Render and all members reproduced by the projection.

~~~typescript
verifyBaselineAudioRenderProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, renderId: string, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>
~~~

**呼び出し方 / Call** `await verifyBaselineAudioRenderProjection(baselineSource, baselineLimits, renderId, draftSource, draftLimits, options)`

**戻り値 / Returns** `Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1100) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1116)

## verifyBaselinePreparedSessionProjection

**使う場面 / When to use**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの / Outcome**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Reproduce a baseline prepared session using an independently supplied participant roster.

~~~typescript
verifyBaselinePreparedSessionProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, preparedSession: BaselinePreparedSessionProjection, options: Pick<DraftOstfpBaselineProjectionOptions, "maxArchivedEvidenceBytes"> = {}): Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyBaselinePreparedSessionProjection(baselineSource, baselineLimits, draftSource, draftLimits, preparedSession, options)`

**戻り値 / Returns** `Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1176) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4141)

## verifyCandidateAudioRenderMigration

**使う場面 / When to use**　候補形式に移行したレンダーの根拠を確認したい。

**得られるもの / Outcome**　履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify exact candidate ZIP bytes by replaying a selected archived draft Render migration.

~~~typescript
verifyCandidateAudioRenderMigration(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await verifyCandidateAudioRenderMigration(source, limits, historyId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L745) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3810)

## verifyDraftAudioRenderMigration

**使う場面 / When to use**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの / Outcome**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify one reissue using the checked bindings of both archives and the exact migration transform.

~~~typescript
verifyDraftAudioRenderMigration(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftAudioRenderMigration(draft, renderId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1375) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3893)

## verifyDraftAudioRenderScoreEdit

**使う場面 / When to use**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの / Outcome**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify a Score metadata render reissue against its bounded pre-edit snapshot.

~~~typescript
verifyDraftAudioRenderScoreEdit(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftAudioRenderScoreEdit(draft, renderId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1380) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4063)
