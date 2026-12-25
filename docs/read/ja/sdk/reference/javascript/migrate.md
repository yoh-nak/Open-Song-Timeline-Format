<a id="javascript--read-lite-and-convert-formats"></a>
# JavaScript · Liteファイルを読み、版や形式を変換する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/migrate.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/javascript/migrate.md)



Liteファイルを読み、版や形式を変換する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [appendCandidateHistorySnapshot](#appendcandidatehistorysnapshot) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [authorBaselineProjectionProvenance](#authorbaselineprojectionprovenance) | 5.4へ投影した資料の由来を第三者に示したい。 | 投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。 |
| [authorMigratedGenerationContext](#authormigratedgenerationcontext) | 移行した曲を新しい生成依頼の入力にしたい。 | 過去のスナップショットと照合された新しいContextを作成できる。 |
| [authorMigratedGenerationRequest](#authormigratedgenerationrequest) | 移行後のContextに対応する生成依頼を発行したい。 | 新しいRequestと以前の依頼への系譜を区別して保持できる。 |
| [authorMigratedReproducibilitySubject](#authormigratedreproducibilitysubject) | ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。 | 古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。 |
| [collapseToLite](#collapsetolite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convertCoreToLite](#convertcoretolite) | 通常の譜面をLiteファイルに変換して共有したい。 | 再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。 |
| [convertCoreToLiteResult](#convertcoretoliteresult) | CoreからLiteへの変換結果をアプリの画面に表示したい | 完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。 |
| [convertLiteToCore](#convertlitetocore) | Liteの曲をCoreファイルとして他のDAWへ渡したい。 | 変換元と変換結果を識別し、Coreの出力バイトを保存できる。 |
| [convertOstfpToLite](#convertostfptolite) | パッケージの譜面をLiteで渡せるか調べたい。 | ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。 |
| [convertOstfpToLiteResult](#convertostfptoliteresult) | OSTFPからLiteへの変換で残せない要素を確認したい | 変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。 |
| [expandLite](#expandlite) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [expandLiteBytes](#expandlitebytes) | 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | 小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。 |
| [extractDraftOstfpBaselineBlockedCompanions](#extractdraftostfpbaselineblockedcompanions) | 5.4に戻せない付随文書も元の状態で保管したい。 | 投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。 |
| [extractOstfpMigrationEvidence](#extractostfpmigrationevidence) | 移行に伴い再発行すべき既存の根拠資料を特定したい。 | 元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。 |
| [extractOstfpMigrationReviewCompanions](#extractostfpmigrationreviewcompanions) | 移行後に人のレビューが必要な付随資料を保管したい。 | 参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。 |
| [inspectDraftAudioRenderProvenance](#inspectdraftaudiorenderprovenance) | 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。 | 指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。 |
| [inspectDraftHistoryProject](#inspectdrafthistoryproject) | プロジェクト履歴に入っている5.4資料を開きたい。 | 履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。 |
| [inspectDraftHistorySnapshot](#inspectdrafthistorysnapshot) | 編集直前の草案プロジェクトを履歴から開きたい。 | 対象のスナップショットを指定して、内容を検査できる。 |
| [inspectDraftOstfpBaselineCompanions](#inspectdraftostfpbaselinecompanions) | 5.4に戻す前に、一緒に移せる付随文書を確認したい。 | 互換性を点検し、投影を妨げる文書とその理由を確認できる。 |
| [inspectMigratedGenerationLineage](#inspectmigratedgenerationlineage) | 過去のどの依頼・候補から今の生成Contextが派生したか知りたい。 | 選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。 |
| [LiteCollapseError](#litecollapseerror) | Liteに変換できなかった譜面の箇所を作者に知らせたい。 | 表現できない要素と理由をたどり、Coreのまま渡すか判断できる。 |
| [matchesMigrationHistoryMember](#matchesmigrationhistorymember) | 取り出した履歴ファイルが記録どおりの原本か確かめたい。 | 宣言された識別情報と実際のバイト列との一致を判定できる。 |
| [migrateCoreToNativeDraft](#migratecoretonativedraft) | 5.4の単体譜面を6.0草案の対応形式へ移したい。 | 移行後のCoreと元の5.4資料を識別して保管できる。 |
| [migrateCoreWithSuppliedResources](#migratecorewithsuppliedresources) | 旧版のスコアと手元の録音を一緒に移行したい | すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。 |
| [migrateDraftCoreToCandidate](#migratedraftcoretocandidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrateDraftOstfpToCandidate](#migratedraftostfptocandidate) | 草案形式の譜面やパッケージを後続の候補形式へ移したい。 | 対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。 |
| [migrateOstfpToNativeDraft](#migrateostfptonativedraft) | 5.4プロジェクトから草案形式のパッケージを作りたい。 | 対応する版へ移行したZIPを得て、後から移行元をたどれる。 |
| [MusicXmlTempoError](#musicxmltempoerror) | MusicXMLのテンポ取り込みが失敗した理由を特定したい | コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。 |
| [planNativeOstfpMigration](#plannativeostfpmigration) | 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。 | 元のZIPを変更せずに適格性や対応範囲を確認できる。 |
| [planOstfpGenerationReissue](#planostfpgenerationreissue) | 古い生成依頼やContextを移行先に結び直す準備をしたい。 | 依頼履歴と対応する資料を確認し、再発行の対象を選べる。 |
| [previewMusicXmlInitialTempo](#previewmusicxmlinitialtempo) | MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい | 再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。 |
| [previewMusicXmlOstfpRepeat](#previewmusicxmlostfprepeat) | MusicXMLの反復をOSTFPに取り込む前に確認したい | 小節の対応、訪問順、変更するメンバーを確認できる。 |
| [previewMusicXmlRepeat](#previewmusicxmlrepeat) | MusicXMLの反復を既存のCoreに取り込む前に確認したい | 小節の対応、訪問順、3つの入力のSHA-256を確認できる。 |
| [projectCandidateCoreToBaseline](#projectcandidatecoretobaseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [projectCandidateOstfpToBaseline](#projectcandidateostfptobaseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [projectCoreToLite](#projectcoretolite) | 曲情報の一部を省略してLiteで交換したい。 | 明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。 |
| [projectDraftCoreToBaseline](#projectdraftcoretobaseline) | 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。 | 再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。 |
| [projectDraftOstfpToBaseline](#projectdraftostfptobaseline) | 対応する制作プロジェクトを5.4アプリで開ける形にしたい。 | 有効なメンバーの参照を結び直した5.4パッケージを作成できる。 |
| [projectOstfpToLite](#projectostfptolite) | スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい | 曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。 |
| [projectOstfpToScore](#projectostfptoscore) | 素材を含むプロジェクトから譜面だけを別アプリへ渡したい。 | 現在のScoreを取り出し、元のOSTFPを別に保持できる。 |
| [readLiteNoteWindow](#readlitenotewindow) | Liteファイルで、表示中の小節に重なる旋律だけを読みたい | 960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。 |
| [restoreCandidateHistorySnapshot](#restorecandidatehistorysnapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restoreCandidateMigrationSource](#restorecandidatemigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [restoreDraftHistorySnapshot](#restoredrafthistorysnapshot) | 過去の編集時点のプロジェクトを取り出したい。 | 指定した履歴メンバーの元のZIPバイトを取得できる。 |
| [restoreDraftMigrationSource](#restoredraftmigrationsource) | 変換結果から移行前の5.4プロジェクトを回収したい。 | 移行時に保存した原本を取り出し、移行前のファイルを復元できる。 |
| [stageMusicXmlInitialTempo](#stagemusicxmlinitialtempo) | 確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい | 2つの入力を照合し、省略の許可に従って候補と変換報告を返す。 |
| [stageMusicXmlOstfpRepeat](#stagemusicxmlostfprepeat) | 確認済みのMusicXMLの反復をOSTFPに反映したい | 承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。 |
| [stageMusicXmlRepeat](#stagemusicxmlrepeat) | 確認済みのMusicXMLの反復をCoreの再生順に反映したい | 3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。 |
| [validateBaselineAudioRenderProjections](#validatebaselineaudiorenderprojections) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [validateDraftAudioRenderMigrations](#validatedraftaudiorendermigrations) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [validateDraftAudioRenderScoreEdits](#validatedraftaudiorenderscoreedits) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |
| [verifyBaselineAudioRenderProjection](#verifybaselineaudiorenderprojection) | 5.4に投影したレンダーを再現して照合したい。 | 投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。 |
| [verifyBaselinePreparedSessionProjection](#verifybaselinepreparedsessionprojection) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [verifyCandidateAudioRenderMigration](#verifycandidateaudiorendermigration) | 候補形式に移行したレンダーの根拠を確認したい。 | 履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。 |
| [verifyDraftAudioRenderMigration](#verifydraftaudiorendermigration) | 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。 | 全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。 |
| [verifyDraftAudioRenderScoreEdit](#verifydraftaudiorenderscoreedit) | 譜面メタデータ編集後に再発行したレンダー記録を確認したい。 | 編集前スナップショットとの結び付きを全件または対象ごとに検査できる。 |

## appendCandidateHistorySnapshot

[EN](../../../../en/sdk/reference/javascript/migrate.md#appendcandidatehistorysnapshot) · [ES](../../../../es/sdk/reference/javascript/migrate.md#appendcandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#appendcandidatehistorysnapshot)

**使う場面**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

入力候補者ZIP自体を名称チェックポイントとして追加します。

~~~js
await appendCandidateHistorySnapshot(source, limits, historyId, path)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L369) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## authorBaselineProjectionProvenance

[EN](../../../../en/sdk/reference/javascript/migrate.md#authorbaselineprojectionprovenance) · [ES](../../../../es/sdk/reference/javascript/migrate.md#authorbaselineprojectionprovenance) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authorbaselineprojectionprovenance)

**使う場面**　5.4へ投影した資料の由来を第三者に示したい。

**得られるもの**　投影を再現した上で、元のバイトとの対応を記録した外部レポートを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

プロジェクションを再生した後、 5.4 ビットの正確な外部出身レポートを書く。

~~~js
await authorBaselineProjectionProvenance(baselineSource, baselineLimits, draftSource, draftLimits, input)
~~~

**戻り値** `Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1191) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4616)

## authorMigratedGenerationContext

[EN](../../../../en/sdk/reference/javascript/migrate.md#authormigratedgenerationcontext) · [ES](../../../../es/sdk/reference/javascript/migrate.md#authormigratedgenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authormigratedgenerationcontext)

**使う場面**　移行した曲を新しい生成依頼の入力にしたい。

**得られるもの**　過去のスナップショットと照合された新しいContextを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

確認された歴史的な音楽のスナップショットを移住し、新しい外部プロジェクトコンテキストを書く。

~~~js
await authorMigratedGenerationContext(source, limits, snapshotLimits, input)
~~~

**戻り値** `Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L151) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../examples/sdk/generation_from_history.mjs#L26)

## authorMigratedGenerationRequest

[EN](../../../../en/sdk/reference/javascript/migrate.md#authormigratedgenerationrequest) · [ES](../../../../es/sdk/reference/javascript/migrate.md#authormigratedgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authormigratedgenerationrequest)

**使う場面**　移行後のContextに対応する生成依頼を発行したい。

**得られるもの**　新しいRequestと以前の依頼への系譜を区別して保持できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

検証された移住コンテキストから新しいリクエストを書き、別々に返信ラインを書きます。

~~~js
await authorMigratedGenerationRequest(source, limits, draft, draftLimits, context, maxDocumentBytes, selection, input)
~~~

**戻り値** `Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L236) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../examples/sdk/generation_from_history.mjs#L34)

## authorMigratedReproducibilitySubject

[EN](../../../../en/sdk/reference/javascript/migrate.md#authormigratedreproducibilitysubject) · [ES](../../../../es/sdk/reference/javascript/migrate.md#authormigratedreproducibilitysubject) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authormigratedreproducibilitysubject)

**使う場面**　ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい。

**得られるもの**　古い観測を履歴に保持し、新しい対象の主張を未確認の状態で発行できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

歴史における基本的な観察を保存し、移民の主題に対する未知の主張を著者にします。

~~~js
await authorMigratedReproducibilitySubject(source, limits, input)
~~~

**戻り値** `Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L767) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L919)

## collapseToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#collapsetolite) · [ES](../../../../es/sdk/reference/javascript/migrate.md#collapsetolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#collapsetolite)

**使う場面**　通常の譜面をLiteファイルに変換して共有したい。

**得られるもの**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

単一のコア JSON 値が崩壊すると、再拡張が完全に再生する場合にのみ。

~~~js
collapseToLite(value, maxEvents)
~~~

**戻り値** `Record<string, unknown>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L548) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage)

## convertCoreToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertcoretolite) · [ES](../../../../es/sdk/reference/javascript/migrate.md#convertcoretolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertcoretolite)

**使う場面**　通常の譜面をLiteファイルに変換して共有したい。

**得られるもの**　再展開で元の論理内容に戻せる譜面からLiteを得る。Coreの値とファイルのバイト列にはそれぞれの入口を使う。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

単独のコアバイトをLiteに変換するのは、正確な論理的なラウンドトリップ認証の後にのみです。

~~~js
await convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, locations)
~~~

**戻り値** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L38) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5597)

## convertCoreToLiteResult

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertcoretoliteresult) · [ES](../../../../es/sdk/reference/javascript/migrate.md#convertcoretoliteresult) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertcoretoliteresult)

**使う場面**　CoreからLiteへの変換結果をアプリの画面に表示したい。

**得られるもの**　完全変換・許可した省略を含む部分変換・拒否を区別し、既存の報告から損失や拒否の位置を調べられる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

CoreスコアのLite候補または構造上の拒否報告を返します。

~~~js
await convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields)
~~~

**戻り値** `Promise<ConversionResult>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L732) · [操作の契約](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/result.mjs#L26)

## convertLiteToCore

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertlitetocore) · [ES](../../../../es/sdk/reference/javascript/migrate.md#convertlitetocore) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertlitetocore)

**使う場面**　Liteの曲をCoreファイルとして他のDAWへ渡したい。

**得られるもの**　変換元と変換結果を識別し、Coreの出力バイトを保存できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

リットの拡張をシリアル化し、両方の正確なアーティファクトを特定します。

~~~js
await convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents, locations)
~~~

**戻り値** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L27) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5563)

## convertOstfpToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertostfptolite) · [ES](../../../../es/sdk/reference/javascript/migrate.md#convertostfptolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertostfptolite)

**使う場面**　パッケージの譜面をLiteで渡せるか調べたい。

**得られるもの**　ラッパーの扱いを明示して変換を試し、元プロジェクトの識別情報を保持できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトのアイデンティティを維持するためにゼロを通過するか、または明示的に配布可能なウラッパーを特定する。

~~~js
await convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations)
~~~

**戻り値** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L125) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5698)

## convertOstfpToLiteResult

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertostfptoliteresult) · [ES](../../../../es/sdk/reference/javascript/migrate.md#convertostfptoliteresult) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertostfptoliteresult)

**使う場面**　OSTFPからLiteへの変換で残せない要素を確認したい。

**得られるもの**　変換結果と元アーカイブの識別を受け取り、拒否時はManifestと内部スコアの指摘を区別できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトアーカイブのLite候補または構造上の拒否報告を返します。

~~~js
await convertOstfpToLiteResult(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations, omitSongFields)
~~~

**戻り値** `Promise<ConversionResult>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L742) · [操作の契約](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/result.mjs#L40)

## expandLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#expandlite) · [ES](../../../../es/sdk/reference/javascript/migrate.md#expandlite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#expandlite)

**使う場面**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

![4小節のコード進行を譜面上のtickに配置したコード譜](../../../../../images/api/ja/chord-chart.svg)

Liteの4小節をCoreに展開すると、Am・F・C・Gが1小節ずつ、各3840 tick続きます。開始位置と長さを使ってコード名を表示できます。

JSON の論理値を新鮮な Core 5.4.0 に拡張し、呼び出しによって選択された出力イベントの制限の下で。

~~~js
expandLite(value, maxEvents)
~~~

**戻り値** `{ format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L415) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage)

## expandLiteBytes

[EN](../../../../en/sdk/reference/javascript/migrate.md#expandlitebytes) · [ES](../../../../es/sdk/reference/javascript/migrate.md#expandlitebytes) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#expandlitebytes)

**使う場面**　小節数やコード名で書いたLite曲を通常の譜面として扱いたい。

**得られるもの**　小節とコードがtick上の区間に展開されたCoreを得られる。バイト入力用の操作は元のLiteも保持する。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

限られたLite UTF-8バイトを拡張し、正確なオリジナルのアーティファクトを保存します。

~~~js
expandLiteBytes(source, maxByteLength, maxEvents)
~~~

**戻り値** `{ original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L8) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../examples/sdk/first-chart/chart.mjs#L7)

## extractDraftOstfpBaselineBlockedCompanions

[EN](../../../../en/sdk/reference/javascript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [ES](../../../../es/sdk/reference/javascript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#extractdraftostfpbaselineblockedcompanions)

**使う場面**　5.4に戻せない付随文書も元の状態で保管したい。

**得られるもの**　投影できなかったメンバーを元ZIPの識別情報と一緒に取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ブロックされたパートナーバイトを正確なソースZIPアイデンティティとともに保存します。

~~~js
await extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes)
~~~

**戻り値** `Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L820) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4674)

## extractOstfpMigrationEvidence

[EN](../../../../en/sdk/reference/javascript/migrate.md#extractostfpmigrationevidence) · [ES](../../../../es/sdk/reference/javascript/migrate.md#extractostfpmigrationevidence) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#extractostfpmigrationevidence)

**使う場面**　移行に伴い再発行すべき既存の根拠資料を特定したい。

**得られるもの**　元の資料・参照・素材の対応を調べ、5.4で記録された根拠を取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

移住計画のための明確なリハビリを必要とする正確なベースライン証拠メンバーを読む。

~~~js
await extractOstfpMigrationEvidence(source, limits)
~~~

**戻り値** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L47) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L900)

## extractOstfpMigrationReviewCompanions

[EN](../../../../en/sdk/reference/javascript/migrate.md#extractostfpmigrationreviewcompanions) · [ES](../../../../es/sdk/reference/javascript/migrate.md#extractostfpmigrationreviewcompanions) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#extractostfpmigrationreviewcompanions)

**使う場面**　移行後に人のレビューが必要な付随資料を保管したい。

**得られるもの**　参照を結び直す前に、該当する5.4メンバーを元のバイトで取り出せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトの再結合前に検討する必要がある正確なベースラインメンバーを抽出します。

~~~js
await extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L833) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2583)

## inspectDraftAudioRenderProvenance

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdraftaudiorenderprovenance) · [ES](../../../../es/sdk/reference/javascript/migrate.md#inspectdraftaudiorenderprovenance) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdraftaudiorenderprovenance)

**使う場面**　移行を重ねた音声レンダーがどの過去資料に由来するか追いたい。

**得られるもの**　指定した履歴探索の上限内で由来をたどり、確認できた段階や診断を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

独立と累積的な歴史の限界の下で一人のレンダーの宣言されたチェーンをフォローします。

~~~js
await inspectDraftAudioRenderProvenance(draft, renderId, limits)
~~~

**戻り値** `Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1473) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4276)

## inspectDraftHistoryProject

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdrafthistoryproject) · [ES](../../../../es/sdk/reference/javascript/migrate.md#inspectdrafthistoryproject) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdrafthistoryproject)

**使う場面**　プロジェクト履歴に入っている5.4資料を開きたい。

**得られるもの**　履歴のZIPについて独立したサイズ上限を指定し、内容を調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

明確に独立したZIP制限の下で1つの歴史的なベースラインプロジェクトを開設。

~~~js
await inspectDraftHistoryProject(draft, historyId, limits)
~~~

**戻り値** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L316) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3924)

## inspectDraftHistorySnapshot

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdrafthistorysnapshot) · [ES](../../../../es/sdk/reference/javascript/migrate.md#inspectdrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdrafthistorysnapshot)

**使う場面**　編集直前の草案プロジェクトを履歴から開きたい。

**得られるもの**　対象のスナップショットを指定して、内容を検査できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

独立したZIP制限の下で記録された1つの事前編集プロジェクトを明確に開く。

~~~js
await inspectDraftHistorySnapshot(draft, historyId, limits)
~~~

**戻り値** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L353) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4091)

## inspectDraftOstfpBaselineCompanions

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdraftostfpbaselinecompanions) · [ES](../../../../es/sdk/reference/javascript/migrate.md#inspectdraftostfpbaselinecompanions) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdraftostfpbaselinecompanions)

**使う場面**　5.4に戻す前に、一緒に移せる付随文書を確認したい。

**得られるもの**　互換性を点検し、投影を妨げる文書とその理由を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ベースラインパッケージを構築せずに同伴の互換性をチェックします。

~~~js
await inspectDraftOstfpBaselineCompanions(source, limits)
~~~

**戻り値** ``Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/ドキュメント/${ナンバー}`; }>[]; }>>``

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L815) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4638)

## inspectMigratedGenerationLineage

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectmigratedgenerationlineage) · [ES](../../../../es/sdk/reference/javascript/migrate.md#inspectmigratedgenerationlineage) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectmigratedgenerationlineage)

**使う場面**　過去のどの依頼・候補から今の生成Contextが派生したか知りたい。

**得られるもの**　選択した過去の候補と新しいContextの根拠を関連付けて追跡できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

新しいプロジェクトのコンテキスト証拠を1つの明示的に選択された歴史的な候補者と結びつける。

~~~js
await inspectMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection)
~~~

**戻り値** `Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L174) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L992)

## LiteCollapseError

[EN](../../../../en/sdk/reference/javascript/migrate.md#litecollapseerror) · [ES](../../../../es/sdk/reference/javascript/migrate.md#litecollapseerror) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#litecollapseerror)

**使う場面**　Liteに変換できなかった譜面の箇所を作者に知らせたい。

**得られるもの**　表現できない要素と理由をたどり、Coreのまま渡すか判断できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite)

~~~js
LiteCollapseError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `instance.issues` | — |
| `instance.report` | — |
| `new LiteCollapseError(pointer, reason, documentPath, issues, truncated)` | — |

[宣言](../../../../../../sdk/typescript/src/lite.ts#L522) · [操作の契約](../../API_REFERENCE.md#lite-expansion)

## matchesMigrationHistoryMember

[EN](../../../../en/sdk/reference/javascript/migrate.md#matchesmigrationhistorymember) · [ES](../../../../es/sdk/reference/javascript/migrate.md#matchesmigrationhistorymember) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#matchesmigrationhistorymember)

**使う場面**　取り出した履歴ファイルが記録どおりの原本か確かめたい。

**得られるもの**　宣言された識別情報と実際のバイト列との一致を判定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

既に結びついた歴史のメンバーとその宣言された正確なアイデンティティを比較する。

~~~js
await matchesMigrationHistoryMember(member, expected)
~~~

**戻り値** `Promise<boolean>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L417) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5232)

## migrateCoreToNativeDraft

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratecoretonativedraft) · [ES](../../../../es/sdk/reference/javascript/migrate.md#migratecoretonativedraft) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratecoretonativedraft)

**使う場面**　5.4の単体譜面を6.0草案の対応形式へ移したい。

**得られるもの**　移行後のCoreと元の5.4資料を識別して保管できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

5.4 コアを独立して移行し、両方の正確なアーティファクトを返します。

~~~js
await migrateCoreToNativeDraft(source, maxByteLength)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L478) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L822)

## migrateCoreWithSuppliedResources

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratecorewithsuppliedresources) · [ES](../../../../es/sdk/reference/javascript/migrate.md#migratecorewithsuppliedresources) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratecorewithsuppliedresources)

**使う場面**　旧版のスコアと手元の録音を一緒に移行したい。

**得られるもの**　すべての素材をIDで照合し、相対URIを保ったスコアと照合した素材を受け取れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![同じ長さの2つのWAVを照合する](../../../../../images/workshop/ja/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

宣言された全素材をホストから受け取り、単体の5.4スコアを6.0へ移行します。

~~~js
await migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)
~~~

**戻り値** `Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L423) · [操作の契約](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [実際の呼び出し](../../../../../../examples/sdk/workshop/upgrade-with-media.mjs#L7)

## migrateDraftCoreToCandidate

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratedraftcoretocandidate) · [ES](../../../../es/sdk/reference/javascript/migrate.md#migratedraftcoretocandidate) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratedraftcoretocandidate)

**使う場面**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

独自のデザインコアをベースラインと互換性のあるサブセットに変換します。

~~~js
await migrateDraftCoreToCandidate(source, maxByteLength)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L508) · [操作の契約](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L823)

## migrateDraftOstfpToCandidate

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratedraftostfptocandidate) · [ES](../../../../es/sdk/reference/javascript/migrate.md#migratedraftostfptocandidate) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratedraftostfptocandidate)

**使う場面**　草案形式の譜面やパッケージを後続の候補形式へ移したい。

**得られるもの**　対応する範囲で候補形式の出力を得られる。パッケージでは変更対象外のメンバーのバイトを保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

オリジナルのZIPと変わらないメンバービートを保管して、OSTFPのスコットされたプロジェクトを変換します。

~~~js
await migrateDraftOstfpToCandidate(source, limits, options)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L636) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L18)

## migrateOstfpToNativeDraft

[EN](../../../../en/sdk/reference/javascript/migrate.md#migrateostfptonativedraft) · [ES](../../../../es/sdk/reference/javascript/migrate.md#migrateostfptonativedraft) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migrateostfptonativedraft)

**使う場面**　5.4プロジェクトから草案形式のパッケージを作りたい。

**得られるもの**　対応する版へ移行したZIPを得て、後から移行元をたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

適切なベースラインパッケージのプロジェクト1移行を書き、再開します。

~~~js
await migrateOstfpToNativeDraft(source, limits, options)
~~~

**戻り値** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L559) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L17)

## MusicXmlTempoError

[EN](../../../../en/sdk/reference/javascript/migrate.md#musicxmltempoerror) · [ES](../../../../es/sdk/reference/javascript/migrate.md#musicxmltempoerror) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#musicxmltempoerror)

**使う場面**　MusicXMLのテンポ取り込みが失敗した理由を特定したい。

**得られるもの**　コードを使って、入力不正、プレビュー後の変更やテンポの競合などを判別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

MusicXMLの冒頭テンポを取り込むときの診断。

~~~js
MusicXmlTempoError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new MusicXmlTempoError(code, message)` | — |

[宣言](../../../../../../sdk/typescript/src/musicxml-tempo.ts#L13) · [操作の契約](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## planNativeOstfpMigration

[EN](../../../../en/sdk/reference/javascript/migrate.md#plannativeostfpmigration) · [ES](../../../../es/sdk/reference/javascript/migrate.md#plannativeostfpmigration) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#plannativeostfpmigration)

**使う場面**　移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい。

**得られるもの**　元のZIPを変更せずに適格性や対応範囲を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

パッケージのプロトタイプに適合性を決定し、書き込みや再結びつけることなく。

~~~js
planNativeOstfpMigration(source, options)
~~~

**戻り値** `Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L28) · [操作の契約](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## planOstfpGenerationReissue

[EN](../../../../en/sdk/reference/javascript/migrate.md#planostfpgenerationreissue) · [ES](../../../../es/sdk/reference/javascript/migrate.md#planostfpgenerationreissue) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#planostfpgenerationreissue)

**使う場面**　古い生成依頼やContextを移行先に結び直す準備をしたい。

**得られるもの**　依頼履歴と対応する資料を確認し、再発行の対象を選べる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [生成](../../../../../OVERVIEW.ja.md#generation)

プロジェクトの証拠が再発行される前に、歴史的な世代の文脈をチェックする。

~~~js
await planOstfpGenerationReissue(source, limits, snapshotLimits)
~~~

**戻り値** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L86) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../examples/sdk/generation_from_history.mjs#L22)

## previewMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/javascript/migrate.md#previewmusicxmlinitialtempo) · [ES](../../../../es/sdk/reference/javascript/migrate.md#previewmusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#previewmusicxmlinitialtempo)

**使う場面**　MusicXMLの冒頭テンポを既存のCoreに取り込む前に確認したい。

**得られるもの**　再生テンポと表示用の速度記号、元XMLとCoreの識別情報、省略される項目の位置を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

MusicXML 4.0の冒頭テンポをOSTF Core 6.0.0へ取り込むプレビュー。

~~~js
await previewMusicXmlInitialTempo(xml, score, options)
~~~

**戻り値** `Promise<MusicXmlInitialTempoPreview>`

[宣言](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L184) · [操作の契約](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L83)

## previewMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#previewmusicxmlostfprepeat) · [ES](../../../../es/sdk/reference/javascript/migrate.md#previewmusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#previewmusicxmlostfprepeat)

**使う場面**　MusicXMLの反復をOSTFPに取り込む前に確認したい。

**得られるもの**　小節の対応、訪問順、変更するメンバーを確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

OSTFP 2.0でMusicXMLの有限反復をプレビューし、必要に応じてネイティブ録音の区間を確認します。

~~~js
await previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, reviewRecordings = false })
~~~

**戻り値** `Promise<MusicXmlOstfpRepeatPreview>`

[宣言](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L186) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L252)

## previewMusicXmlRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#previewmusicxmlrepeat) · [ES](../../../../es/sdk/reference/javascript/migrate.md#previewmusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#previewmusicxmlrepeat)

**使う場面**　MusicXMLの反復を既存のCoreに取り込む前に確認したい。

**得られるもの**　小節の対応、訪問順、3つの入力のSHA-256を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

Core 6.0.0スコアで明示的に対応付けた小節に対し、MusicXMLの有限反復を確認します。

~~~js
await previewMusicXmlRepeat(xml, score, mapping, { planId })
~~~

**戻り値** `Promise<MusicXmlRepeatPreview>`

[宣言](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L161) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L35)

## projectCandidateCoreToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectcandidatecoretobaseline) · [ES](../../../../es/sdk/reference/javascript/migrate.md#projectcandidatecoretobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectcandidatecoretobaseline)

**使う場面**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補者コアを 5.4 にプロジェクトすると、バージョンだけの再生が正確な候補者バイトを再生します。

~~~js
await projectCandidateCoreToBaseline(source, maxByteLength)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L541) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L821)

## projectCandidateOstfpToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectcandidateostfptobaseline) · [ES](../../../../es/sdk/reference/javascript/migrate.md#projectcandidateostfptobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectcandidateostfptobaseline)

**使う場面**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

応募者パッケージをサポートされたアクティブなパートナーと固定 5.4 に設計します。

~~~js
await projectCandidateOstfpToBaseline(source, limits, options)
~~~

**戻り値** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L890) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L21)

## projectCoreToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectcoretolite) · [ES](../../../../es/sdk/reference/javascript/migrate.md#projectcoretolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectcoretolite)

**使う場面**　曲情報の一部を省略してLiteで交換したい。

**得られるもの**　明示的に許可したSong項目の省略を伴う投影を扱える。省略を許可しない往復には厳密な変換を選ぶ。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core)

プロジェクトは、明示的に許可された曲メタデータの欠陥を含む独立したCore to Liteです。

~~~js
await projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)
~~~

**戻り値** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L60) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/inspect.mjs#L6)

## projectDraftCoreToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectdraftcoretobaseline) · [ES](../../../../es/sdk/reference/javascript/migrate.md#projectdraftcoretobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectdraftcoretobaseline)

**使う場面**　古いDAWに渡すために対応する6.0譜面を5.4へ戻したい。

**得られるもの**　再移行で元の譜面を再現できる範囲で、5.4 Coreの投影結果を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

プロジェクトの独立したデザインは、ベースライン移行が正確な入力を再生するときにコアです。

~~~js
await projectDraftCoreToBaseline(source, maxByteLength)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L522) · [操作の契約](../../API_REFERENCE.md#standalone-draft-core-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L896)

## projectDraftOstfpToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectdraftostfptobaseline) · [ES](../../../../es/sdk/reference/javascript/migrate.md#projectdraftostfptobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectdraftostfptobaseline)

**使う場面**　対応する制作プロジェクトを5.4アプリで開ける形にしたい。

**得られるもの**　有効なメンバーの参照を結び直した5.4パッケージを作成できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

現在のアクティブなプロジェクトメンバーを、新しく結びついた同僚と共に 5.4 パッケージに構築します。

~~~js
await projectDraftOstfpToBaseline(source, limits, options)
~~~

**戻り値** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L884) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1101)

## projectOstfpToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectostfptolite) · [ES](../../../../es/sdk/reference/javascript/migrate.md#projectostfptolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectostfptolite)

**使う場面**　スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい。

**得られるもの**　曲の副題・説明・言語一覧のうち許可した項目を省き、その場所と元のプロジェクトを記録する。素材や制作文書があれば変換を止める。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアだけを包むプロジェクトをLiteに書き出し、許可した省略項目の場所をアーカイブ内のスコアに記録します。

~~~js
await projectOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, omitSongFields, locations)
~~~

**戻り値** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[宣言](../../../../../../sdk/typescript/src/lite.ts#L135) · [操作の契約](../../API_REFERENCE.md#lite-expansion) · [実際の呼び出し](../../../../../../examples/sdk/lite-projection/project.mjs#L6)

## projectOstfpToScore

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectostfptoscore) · [ES](../../../../es/sdk/reference/javascript/migrate.md#projectostfptoscore) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectostfptoscore)

**使う場面**　素材を含むプロジェクトから譜面だけを別アプリへ渡したい。

**得られるもの**　現在のScoreを取り出し、元のOSTFPを別に保持できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

パッケージを既存のスコアに明確に設計し、パッケージを別々に保管する。

~~~js
projectOstfpToScore(packageView)
~~~

**戻り値** `Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1542) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp.mjs#L19)

## readLiteNoteWindow

[EN](../../../../en/sdk/reference/javascript/migrate.md#readlitenotewindow) · [ES](../../../../es/sdk/reference/javascript/migrate.md#readlitenotewindow) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#readlitenotewindow)

**使う場面**　Liteファイルで、表示中の小節に重なる旋律だけを読みたい。

**得られるもの**　960 PPQで展開したノートの元の開始・終了、音高、指定されたベロシティを取得できる。

**関連する仕様分野**　[Lite](../../../../../OVERVIEW.ja.md#lite)

![Liteファイルで選択した範囲と、境界をまたぐメロディーのノート](../../../../../images/api/ja/lite-note-window.svg)

横棒は各ノートが鳴る区間です。小節線をまたぐ選択範囲と重なる音を探し、元の開始位置と長さを読み取れます。

960-PPQ 曲のコーディネートで [startTick, endTick] を交差する完全なノートゲートを読む。

~~~js
readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)
~~~

**戻り値** `LiteWindowNote[]`

[宣言](../../../../../../sdk/typescript/src/lite-note-window.ts#L14) · [操作の契約](../../API_REFERENCE.md#read-a-lite-note-window) · [実際の呼び出し](../../../../../../examples/sdk/note-window/read.mjs#L4)

## restoreCandidateHistorySnapshot

[EN](../../../../en/sdk/reference/javascript/migrate.md#restorecandidatehistorysnapshot) · [ES](../../../../es/sdk/reference/javascript/migrate.md#restorecandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restorecandidatehistorysnapshot)

**使う場面**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの**　指定した履歴メンバーの元のZIPバイトを取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクト歴史の候補者の正確なバイトを復元します。

~~~js
await restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L393) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-history-snapshot) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L15)

## restoreCandidateMigrationSource

[EN](../../../../en/sdk/reference/javascript/migrate.md#restorecandidatemigrationsource) · [ES](../../../../es/sdk/reference/javascript/migrate.md#restorecandidatemigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restorecandidatemigrationsource)

**使う場面**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

候補者パッケージから正確なベースライン移住源を取り戻す。

~~~js
await restoreCandidateMigrationSource(source, limits, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L337) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L22)

## restoreDraftHistorySnapshot

[EN](../../../../en/sdk/reference/javascript/migrate.md#restoredrafthistorysnapshot) · [ES](../../../../es/sdk/reference/javascript/migrate.md#restoredrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restoredrafthistorysnapshot)

**使う場面**　過去の編集時点のプロジェクトを取り出したい。

**得られるもの**　指定した履歴メンバーの元のZIPバイトを取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクト史のメンバーを選択したプロジェクトプロジェクトを再生または応用せずに返す。

~~~js
await restoreDraftHistorySnapshot(source, limits, historyId, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L359) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restoreDraftMigrationSource

[EN](../../../../en/sdk/reference/javascript/migrate.md#restoredraftmigrationsource) · [ES](../../../../es/sdk/reference/javascript/migrate.md#restoredraftmigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restoredraftmigrationsource)

**使う場面**　変換結果から移行前の5.4プロジェクトを回収したい。

**得られるもの**　移行時に保存した原本を取り出し、移行前のファイルを復元できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

正確なベースライン移住源を返し、独立して結びついて再検証する。

~~~js
await restoreDraftMigrationSource(source, limits, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L331) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../examples/sdk/generation_from_history.mjs#L18)

## stageMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/javascript/migrate.md#stagemusicxmlinitialtempo) · [ES](../../../../es/sdk/reference/javascript/migrate.md#stagemusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#stagemusicxmlinitialtempo)

**使う場面**　確認済みのMusicXMLから冒頭テンポを反映したCore候補を作りたい。

**得られるもの**　2つの入力を照合し、省略の許可に従って候補と変換報告を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

確認済みの冒頭テンポの候補を作成する。既定では省略が報告されると拒否する。

~~~js
await stageMusicXmlInitialTempo(xml, score, options)
~~~

**戻り値** `Promise<MusicXmlTempoResult>`

[宣言](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L194) · [操作の契約](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L86)

## stageMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#stagemusicxmlostfprepeat) · [ES](../../../../es/sdk/reference/javascript/migrate.md#stagemusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#stagemusicxmlostfprepeat)

**使う場面**　確認済みのMusicXMLの反復をOSTFPに反映したい。

**得られるもの**　承認した入力と保存候補のSHA-256を記録し、素材を保持した候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

確認済みのOSTFP反復を候補に反映し、素材を保持して変更後のCoreと付随文書を結び直します。

~~~js
await stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions = false, reviewRecordings = false })
~~~

**戻り値** `Promise<MusicXmlOstfpRepeatResult>`

[宣言](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L195) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L254)

## stageMusicXmlRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#stagemusicxmlrepeat) · [ES](../../../../es/sdk/reference/javascript/migrate.md#stagemusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#stagemusicxmlrepeat)

**使う場面**　確認済みのMusicXMLの反復をCoreの再生順に反映したい。

**得られるもの**　3つの入力を照合し、反復プランと元のスコアを保持した保存候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

３入力と書式の省略候補を照合し、確認済みの反復プランを含む候補を作ります。

~~~js
await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted, allowOmissions = false })
~~~

**戻り値** `Promise<MusicXmlRepeatResult>`

[宣言](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L186) · [操作の契約](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L39)

## validateBaselineAudioRenderProjections

[EN](../../../../en/sdk/reference/javascript/migrate.md#validatebaselineaudiorenderprojections) · [ES](../../../../es/sdk/reference/javascript/migrate.md#validatebaselineaudiorenderprojections) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#validatebaselineaudiorenderprojections)

**使う場面**　5.4に投影したレンダーを再現して照合したい。

**得られるもの**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

監査はベースラインのレンダープロジェクションを発表し、提供されたプロジェクトの1回の再編を発表しました。

~~~js
await validateBaselineAudioRenderProjections(baselineSource, baselineLimits, draftSource, draftLimits, options)
~~~

**戻り値** `Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1110) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3894)

## validateDraftAudioRenderMigrations

[EN](../../../../en/sdk/reference/javascript/migrate.md#validatedraftaudiorendermigrations) · [ES](../../../../es/sdk/reference/javascript/migrate.md#validatedraftaudiorendermigrations) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#validatedraftaudiorendermigrations)

**使う場面**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

すべての申告を監査し、出身史の単一の限定的な読み込みで移住主張を行います。

~~~js
await validateDraftAudioRenderMigrations(source, limits, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1407) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4222)

## validateDraftAudioRenderScoreEdits

[EN](../../../../en/sdk/reference/javascript/migrate.md#validatedraftaudiorenderscoreedits) · [ES](../../../../es/sdk/reference/javascript/migrate.md#validatedraftaudiorenderscoreedits) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#validatedraftaudiorenderscoreedits)

**使う場面**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

監査は、スコアのメタデータが、事前に編集された歴史の1つの限定的な読み込みでリリースを表示します。

~~~js
await validateDraftAudioRenderScoreEdits(source, limits, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1412) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4207)

## verifyBaselineAudioRenderProjection

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifybaselineaudiorenderprojection) · [ES](../../../../es/sdk/reference/javascript/migrate.md#verifybaselineaudiorenderprojection) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifybaselineaudiorenderprojection)

**使う場面**　5.4に投影したレンダーを再現して照合したい。

**得られるもの**　投影の再実行で資料と参照を照合し、選択したレンダーまたは検査全体の結果を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

選択したベースラインレンダーとプロジェクションによって再生されたすべてのメンバーを確認します。

~~~js
await verifyBaselineAudioRenderProjection(baselineSource, baselineLimits, renderId, draftSource, draftLimits, options)
~~~

**戻り値** `Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1100) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1116)

## verifyBaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifybaselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/javascript/migrate.md#verifybaselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifybaselinepreparedsessionprojection)

**使う場面**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

独立して供給された参加者ロスターを使用してベースライン準備セッションを再生します。

~~~js
await verifyBaselinePreparedSessionProjection(baselineSource, baselineLimits, draftSource, draftLimits, preparedSession, options)
~~~

**戻り値** `Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1176) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4183)

## verifyCandidateAudioRenderMigration

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifycandidateaudiorendermigration) · [ES](../../../../es/sdk/reference/javascript/migrate.md#verifycandidateaudiorendermigration) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifycandidateaudiorendermigration)

**使う場面**　候補形式に移行したレンダーの根拠を確認したい。

**得られるもの**　履歴の草案資料から移行を再現し、対象ZIPとのバイト一致を検査できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

正確な候補 ZIP バイトを確認して、選択したアーカイブ プロジェクトの Render 移行を再生します。

~~~js
await verifyCandidateAudioRenderMigration(source, limits, historyId, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L745) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3852)

## verifyDraftAudioRenderMigration

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifydraftaudiorendermigration) · [ES](../../../../es/sdk/reference/javascript/migrate.md#verifydraftaudiorendermigration) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifydraftaudiorendermigration)

**使う場面**　5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい。

**得られるもの**　全件検査または指定レンダーの再照合により、元プロジェクトとの対応と問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

両方のアーカイブのチェックされた結合と正確な移行変換を使用して1回のリリースを確認します。

~~~js
await verifyDraftAudioRenderMigration(draft, renderId, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1375) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3935)

## verifyDraftAudioRenderScoreEdit

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifydraftaudiorenderscoreedit) · [ES](../../../../es/sdk/reference/javascript/migrate.md#verifydraftaudiorenderscoreedit) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifydraftaudiorenderscoreedit)

**使う場面**　譜面メタデータ編集後に再発行したレンダー記録を確認したい。

**得られるもの**　編集前スナップショットとの結び付きを全件または対象ごとに検査できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアのメタデータがその制限された事前に編集されたスナップショットに対してリリースを表示することを確認します。

~~~js
await verifyDraftAudioRenderScoreEdit(draft, renderId, historyLimits)
~~~

**戻り値** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/conversion.ts#L1380) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4105)
