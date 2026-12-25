# JavaScript · Read scores, notes, timing and history

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/javascript/score.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/javascript/score.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/javascript/score.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/javascript/score.md)

譜面・ノート・時間軸・編集履歴を調べる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [addCoreSubtitle](#addcoresubtitle) | 副題が未設定の譜面に副題を付けたい | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [evaluateDraftCoreTimeMap](#evaluatedraftcoretimemap) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [evaluateDraftOstfpTimeMap](#evaluatedraftostfptimemap) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [exportNotationMultiMeasureRests](#exportnotationmultimeasurerests) | 長休符の表示を保てるか確認して書き出したい | 移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。 |
| [inspectCore](#inspectcore) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [inspectCoreMigrationSource](#inspectcoremigrationsource) | 旧版Scoreを移行する前に何が引っかかるか知りたい | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [inspectNativeCoreCandidate](#inspectnativecorecandidate) | 6.0.0の単体Scoreを版指定で読みたい | 6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。 |
| [inspectNativeCoreDraft](#inspectnativecoredraft) | 初期の実験版Coreを開きたい | 草案の識別子に対応する読取経路で、原本と譜面概要を得られる。 |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [previewCoreSubtitleAddition](#previewcoresubtitleaddition) | 副題を持たない曲に副題を追加する前に変更案を確認したい | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [previewCoreSubtitleEdit](#previewcoresubtitleedit) | 既存の副題の変更を確定前に見たい | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [previewCoreSubtitleRemoval](#previewcoresubtitleremoval) | 副題の有無を変える際に変更を事前確認したい | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [previewCoreTitleEdit](#previewcoretitleedit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [readCoreLyricWindow](#readcorelyricwindow) | 歌唱エディターで選択したトラックの歌詞をノートに重ねたい | 区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。 |
| [readCoreMidiEventWindow](#readcoremidieventwindow) | コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい | 指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。 |
| [readCoreNoteWindow](#readcorenotewindow) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [readCorePhonemeWindow](#readcorephonemewindow) | 歌唱エディターでノートに先行する子音の位置を表示したい | 音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。 |
| [readCoreVisitNoteWindow](#readcorevisitnotewindow) | 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい | 演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。 |
| [readNotationMultiMeasureRests](#readnotationmultimeasurerests) | 楽譜に表示する長休符の範囲を取得したい | 長休符の開始小節と終了小節の次の位置を記譜順に返す。 |
| [removeCoreSubtitle](#removecoresubtitle) | 保存済みの副題を取り除きたい | 副題のフィールドを削除した出力を得られる。 |
| [replaceCandidateCoreTitle](#replacecandidatecoretitle) | 譜面の曲名を書き換えて保存したい | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceCoreSubtitle](#replacecoresubtitle) | 保存済みの副題を新しい表記に直したい | 対象の副題を置き換えた出力を得られる。 |
| [replaceCoreTitle](#replacecoretitle) | 譜面の曲名を書き換えて保存したい | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [setCandidateCoreSubtitle](#setcandidatecoresubtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [stageCoreNotePlacements](#stagecorenoteplacements) | 確認した音高と時刻を空のメロディークリップに保存したい | 対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。 |
| [stageNotationBeams](#stagenotationbeams) | 拍に合わせて連桁をまとめ、指定した音符の前で分けたい | 声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。 |
| [stageNotationCourtesyAccidentals](#stagenotationcourtesyaccidentals) | 主音や装飾音に注意喚起の臨時記号を付けたい | 音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。 |
| [stageNotationEnding](#stagenotationending) | 弱起に合わせて最後の小節を短くし、終止線を引きたい | 演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。 |
| [stageNotationGraceNotes](#stagenotationgracenotes) | 主音の前後に装飾音を並べ、斜線と表示音価を指定したい | 主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。 |
| [stageNotationJump](#stagenotationjump) | 曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい | D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。 |
| [stageNotationMarks](#stagenotationmarks) | 強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい | 演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。 |
| [stageNotationMelody](#stagenotationmelody) | 小節をまたぐ旋律を入力して演奏と楽譜を保存したい | 声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。 |
| [stageNotationMultiMeasureRests](#stagenotationmultimeasurerests) | 連続する休止小節を長休符にまとめたい | 各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。 |
| [stageNotationPhrasing](#stagenotationphrasing) | スラーでフレーズを示し、トリルやフェルマータを付けたい | 音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。 |
| [stageNotationRepeats](#stagenotationrepeats) | 反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい | 元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。 |
| [stageNotationRests](#stagenotationrests) | 声部ごとに休符を分割したり、まとめたりしたい | 再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。 |
| [stageNotationSpelling](#stagenotationspelling) | 演奏を変えずに小節ごとの調号と音名を編集したい | 調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。 |
| [stageNotationSplits](#stagenotationsplits) | 再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい | 指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。 |
| [stageNotationTransposition](#stagenotationtransposition) | 実音の演奏を維持して移調楽器用のパートを作りたい | 記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。 |
| [stagePianoScore](#stagepianoscore) | ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい | ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。 |
| [validateCandidateCoreTakeGroups](#validatecandidatecoretakegroups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validateCoreInterchange](#validatecoreinterchange) | 譜面に記録された外部形式の元資料と対象を確認したい | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [validateCoreResourceStructure](#validatecoreresourcestructure) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [validateCoreSongReferences](#validatecoresongreferences) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい | 検査対象のSong参照が解決するかを確認できる。 |
| [validateCoreSpecialTrackReferences](#validatecorespecialtrackreferences) | 専用トラックを開く前に、その参照先を確かめたい | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [validateCoreTakeGroups](#validatecoretakegroups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validateCoreVocalReferences](#validatecorevocalreferences) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [validateNativeOstfpHistory](#validatenativeostfphistory) | パッケージに残された変更履歴を検査したい | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |

## addCoreSubtitle

**使う場面 / When to use**　副題が未設定の譜面に副題を付けたい。

**得られるもの / Outcome**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Insert an original-language subtitle when the field is absent.

~~~js
await addCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L270) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## evaluateDraftCoreTimeMap

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Evaluate a verified standalone draft Score's non-audio map.

~~~js
evaluateDraftCoreTimeMap(source, maxByteLength, mapId, input)
~~~

**戻り値 / Returns** `Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>`

[宣言 / Source](../../../sdk/typescript/src/native-time-map.ts#L52) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4410)

## evaluateDraftOstfpTimeMap

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Evaluate a map with the package's verified Production ownership context.

~~~js
await evaluateDraftOstfpTimeMap(source, limits, mapId, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-time-map.ts#L57) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4450)

## exportNotationMultiMeasureRests

**使う場面 / When to use**　長休符の表示を保てるか確認して書き出したい。

**得られるもの / Outcome**　移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Export multi-measure rests for a selected edition and report display loss.

~~~js
exportNotationMultiMeasureRests(source, target, allowDisplayLoss)
~~~

**戻り値 / Returns** `readonly [ByteSequence | null, readonly string[]]`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1271) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/multi-rests.mjs#L18)

## inspectCore

**使う場面 / When to use**　単体譜面の基本情報を表示し、読み込んだ原本も保持したい。

**得られるもの / Outcome**　対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect Core metadata and retain exact bytes. Throws on failure of the bounded checks.

~~~js
inspectCore(source, maxByteLength)
~~~

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L25) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../examples/sdk/preserve_core.mjs#L10)

## inspectCoreMigrationSource

**使う場面 / When to use**　旧版Scoreを移行する前に何が引っかかるか知りたい。

**得られるもの / Outcome**　原本、版、素材宣言、移行を妨げる項目を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preserve standalone Core bytes and inspect version, resources and supported references.

~~~js
await inspectCoreMigrationSource(source, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L618) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L833)

## inspectNativeCoreCandidate

**使う場面 / When to use**　6.0.0の単体Scoreを版指定で読みたい。

**得られるもの / Outcome**　6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect candidate Core metadata and Song references, retaining exact input bytes.

~~~js
inspectNativeCoreCandidate(source, maxByteLength)
~~~

**戻り値 / Returns** `CoreInspection<"6.0.0">`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L163) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../examples/sdk/check_candidate_score_roundtrip.mjs#L57)

## inspectNativeCoreDraft

**使う場面 / When to use**　初期の実験版Coreを開きたい。

**得られるもの / Outcome**　草案の識別子に対応する読取経路で、原本と譜面概要を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect draft Core metadata and Song references, retaining the exact input bytes.

~~~js
inspectNativeCoreDraft(source, maxByteLength)
~~~

**戻り値 / Returns** `CoreInspection<"6.0.0-draft.1">`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L159) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4367)

## inspectSuppliedCoreResource

**使う場面 / When to use**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの / Outcome**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ長さの2つのWAVを照合する](../../../docs/images/workshop/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

Match host-supplied bytes to one standalone Core resource without opening its URI.

~~~js
await inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L208) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し / Example](../../../examples/sdk/workshop/inspect-resource.mjs#L6)

## previewCoreSubtitleAddition

**使う場面 / When to use**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの / Outcome**　追加操作のプレビューを得て、元の識別情報と照合できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview insertion of a missing subtitle.

~~~js
await previewCoreSubtitleAddition(source, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L229) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleEdit

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview replacement of an existing standalone Core subtitle.

~~~js
await previewCoreSubtitleEdit(source, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreSubtitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L222) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleRemoval

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview deletion of an existing subtitle.

~~~js
await previewCoreSubtitleRemoval(source, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L237) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreTitleEdit

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview the exact standalone Core bytes that a title edit would produce.

~~~js
await previewCoreTitleEdit(source, title, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreTitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L158) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## readCoreLyricWindow

**使う場面 / When to use**　歌唱エディターで選択したトラックの歌詞をノートに重ねたい。

**得られるもの / Outcome**　区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2音にまたがる1音節](../music/lyric-window.svg)

D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例

Read saved note gates and lyric groups for one track and a half-open interval on the source clock.

~~~js
readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**戻り値 / Returns** `CoreLyricWindow`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1811) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/read-sync.mjs#L17)

## readCoreMidiEventWindow

**使う場面 / When to use**　コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい。

**得られるもの / Outcome**　指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![D4を伸ばしている間のMIDI操作](../music/midi-messages.svg)

ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。

Read saved MIDI control messages in one clip at source positions in [startTick, endTick).

~~~js
readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**戻り値 / Returns** `CoreWindowMidiEvent[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1941) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L23)

## readCoreNoteWindow

**使う場面 / When to use**　ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい。

**得られるもの / Outcome**　選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ピアノロールの選択範囲に重なるメロディーと打楽器](../../../docs/images/workshop/core-note-window.svg)

色の付いた360〜600 tickが選択範囲。左端より前から鳴っている音も、元の開始位置と長さで読み取れます。 Notes crossing the selection keep their original gates.

Read eligible saved Score notes on the source clock, in track/clip/note order.

~~~js
readCoreNoteWindow(source, startTick, endTick, maxInputBytes, maxChecks, trackId, clipId)
~~~

**戻り値 / Returns** `CoreWindowNote[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1621) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-core-note-window) · [実際の呼び出し / Example](../../../examples/sdk/core-note-window/read.mjs#L4)

## readCorePhonemeWindow

**使う場面 / When to use**　歌唱エディターでノートに先行する子音の位置を表示したい。

**得られるもの / Outcome**　音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ノートより先に始まる子音を読む](../music/phoneme-window.svg)

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

Read explicitly timed phonemes in one voice and clip over a half-open Source Tick window.

~~~js
readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**戻り値 / Returns** `CoreWindowPhoneme[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1867) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-consonant-before-a-note) · [実際の呼び出し / Example](../../../examples/sdk/phoneme-window/read.mjs#L5)

## readCoreVisitNoteWindow

**使う場面 / When to use**　同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい。

**得られるもの / Outcome**　演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2回の演奏で採用されるテイクと発音区間](../music/visit-notes.svg)

同じ元位置のメロディーが、1回目はMIDI 67、2回目は60。横軸は演奏順で、2回目はVisit末尾で音を切ります。 The repeat selects a different take and ends its gate early.

Find gates overlapping a half-open performance window for fixed tracks in a resolved finite plan.

~~~js
readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**戻り値 / Returns** `CoreVisitNote[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1715) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L22)

## readNotationMultiMeasureRests

**使う場面 / When to use**　楽譜に表示する長休符の範囲を取得したい。

**得られるもの / Outcome**　長休符の開始小節と終了小節の次の位置を記譜順に返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the validated multi-measure rest ranges for display in written order.

~~~js
readNotationMultiMeasureRests(source, includeSuggestions)
~~~

**戻り値 / Returns** `readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1250) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L21)

## removeCoreSubtitle

**使う場面 / When to use**　保存済みの副題を取り除きたい。

**得られるもの / Outcome**　副題のフィールドを削除した出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Delete an existing original-language subtitle.

~~~js
await removeCoreSubtitle(source, expected, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L277) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidateCoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Produce a candidate Core revision with only the /song/title token changed.

~~~js
await replaceCandidateCoreTitle(source, expected, title, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L194) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/shared-session-processes.mjs#L38)

## replaceCoreSubtitle

**使う場面 / When to use**　保存済みの副題を新しい表記に直したい。

**得られるもの / Outcome**　対象の副題を置き換えた出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace an existing original-language subtitle in standalone Core.

~~~js
await replaceCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L263) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Produce a standalone Core revision with only the /song/title token changed.

~~~js
await replaceCoreTitle(source, expected, title, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L187) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## setCandidateCoreSubtitle

**使う場面 / When to use**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの / Outcome**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the subtitle of a standalone candidate Core, or remove it with null.

~~~js
await setCandidateCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L201) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stageCoreNotePlacements

**使う場面 / When to use**　確認した音高と時刻を空のメロディークリップに保存したい。

**得られるもの / Outcome**　対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage up to 64 nonoverlapping pitched Notes in one empty enabled melodic Clip.

~~~js
await stageCoreNotePlacements(source, notes, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/note-staging.ts#L32) · [実際の呼び出し / Example](../../../examples/sdk/preview-audio-note-alignment.mjs#L134)

## stageNotationBeams

**使う場面 / When to use**　拍に合わせて連桁をまとめ、指定した音符の前で分けたい。

**得られるもの / Outcome**　声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Regroup by quarter or dotted-quarter beat, optionally breaking before the specified notation events.

~~~js
stageNotationBeams(source, breakBefore)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1148) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#beams-by-beat) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/beams.mjs#L11)

## stageNotationCourtesyAccidentals

**使う場面 / When to use**　主音や装飾音に注意喚起の臨時記号を付けたい。

**得られるもの / Outcome**　音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace courtesy accidentals on principal and grace notes without changing pitch.

~~~js
stageNotationCourtesyAccidentals(source, courtesy)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1214) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#courtesy-accidentals) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/courtesy.mjs#L9)

## stageNotationEnding

**使う場面 / When to use**　弱起に合わせて最後の小節を短くし、終止線を引きたい。

**得られるもの / Outcome**　演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the final measure length and right barline. Zero restores the active meter length.

~~~js
stageNotationEnding(source, finalBarTicks, rightBarline)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1158) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#closing-measures-and-barlines) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/ending.mjs#L13)

## stageNotationGraceNotes

**使う場面 / When to use**　主音の前後に装飾音を並べ、斜線と表示音価を指定したい。

**得られるもの / Outcome**　主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace ordered grace notes without moving or shortening the principal notes.

~~~js
stageNotationGraceNotes(source, graces)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1205) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#grace-notes-before-and-after-a-note) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/grace.mjs#L10)

## stageNotationJump

**使う場面 / When to use**　曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい。

**得られるもの / Outcome**　D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set one D.C. or D.S. return with optional Fine or Coda. Zero clears the jump.

~~~js
stageNotationJump(source, jumpAfter, returnStop, segno, coda)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1177) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#dc-ds-fine-and-coda) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/jump.mjs#L12)

## stageNotationMarks

**使う場面 / When to use**　強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい。

**得られるもの / Outcome**　演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace dynamics, articulations and hairpins by note ID without changing playback notes.

~~~js
stageNotationMarks(source, marks, hairpins)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1187) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#dynamics-articulations-and-hairpins) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L22)

## stageNotationMelody

**使う場面 / When to use**　小節をまたぐ旋律を入力して演奏と楽譜を保存したい。

**得られるもの / Outcome**　声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Create a melody with optional measure-indexed meters or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets.

~~~js
stageNotationMelody(measureCount, notes, source, allowChords, lowerVoice, dotted, tuplets, meters, pickupTicks)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1101) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#native-melody-editing) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/beams.mjs#L10)

## stageNotationMultiMeasureRests

**使う場面 / When to use**　連続する休止小節を長休符にまとめたい。

**得られるもの / Outcome**　各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace multi-measure rest display ranges without removing measures or changing playback.

~~~js
stageNotationMultiMeasureRests(source, ranges)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1242) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L12)

## stageNotationPhrasing

**使う場面 / When to use**　スラーでフレーズを示し、トリルやフェルマータを付けたい。

**得られるもの / Outcome**　音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace slurs, ornaments, fermatas, breaths and caesuras while retaining dynamics and playback notes.

~~~js
stageNotationPhrasing(source, symbols, slurs)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1196) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#slurs-ornaments-and-pauses) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/phrasing.mjs#L10)

## stageNotationRepeats

**使う場面 / When to use**　反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい。

**得られるもの / Outcome**　元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace written repeats and their finite playback plan. An empty list removes repeats and retains any jump.

~~~js
stageNotationRepeats(source, repeats)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1167) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#repeats-and-alternate-endings) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L11)

## stageNotationRests

**使う場面 / When to use**　声部ごとに休符を分割したり、まとめたりしたい。

**得られるもの / Outcome**　再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace written rest groups without changing playback notes.

~~~js
stageNotationRests(source, rests)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1234) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#split-and-combine-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/rests.mjs#L10)

## stageNotationSpelling

**使う場面 / When to use**　演奏を変えずに小節ごとの調号と音名を編集したい。

**得られるもの / Outcome**　調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace printed key signatures and pitch spellings without changing any playback note.

~~~js
stageNotationSpelling(source, keys, names)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1123) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#key-signatures-and-spelling) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/spelling.mjs#L13)

## stageNotationSplits

**使う場面 / When to use**　再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい。

**得られるもの / Outcome**　指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace manual notation splits while keeping each playback note intact.

~~~js
stageNotationSplits(source, splits)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1225) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#split-a-written-note-without-another-attack) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/splits.mjs#L9)

## stageNotationTransposition

**使う場面 / When to use**　実音の演奏を維持して移調楽器用のパートを作りたい。

**得られるもの / Outcome**　記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged.

~~~js
stageNotationTransposition(source, diatonic, chromatic, octaveChange)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1132) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#transposing-instruments) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/transpose.mjs#L13)

## stagePianoScore

**使う場面 / When to use**　ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい。

**得られるもの / Outcome**　ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets.

~~~js
stagePianoScore(measureCount, right, left, crossStaffNoteIds, source, dotted, tuplets, meters, pickupTicks)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#piano-grand-staff) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/piano.mjs#L18)

## validateCandidateCoreTakeGroups

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate inherited Take Group and Clip Choice semantics in a candidate Core Score.

~~~js
validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1402) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L164)

## validateCoreInterchange

**使う場面 / When to use**　譜面に記録された外部形式の元資料と対象を確認したい。

**得られるもの / Outcome**　元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Interchange references and declared digests without opening source URIs.

~~~js
validateCoreInterchange(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interchange元資料の参照) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1284)

## validateCoreResourceStructure

**使う場面 / When to use**　単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。

**得られるもの / Outcome**　対象の資源行を検査し、構造の問題を診断位置からたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Report structural findings for the pinned Core 5.4 resource rows.

~~~js
validateCoreResourceStructure(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L230) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-54-資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1183)

## validateCoreSongReferences

**使う場面 / When to use**　曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。

**得られるもの / Outcome**　検査対象のSong参照が解決するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core song-to-melody and song-to-lyric-document references.

~~~js
validateCoreSongReferences(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L47) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.mjs#L17)

## validateCoreSpecialTrackReferences

**使う場面 / When to use**　専用トラックを開く前に、その参照先を確かめたい。

**得られるもの / Outcome**　専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate the local targets of Special Tracks declarations in a baseline Core.

~~~js
validateCoreSpecialTrackReferences(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L69) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2557)

## validateCoreTakeGroups

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score.

~~~js
validateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1396) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validateCoreVocalReferences

**使う場面 / When to use**　歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。

**得られるもの / Outcome**　検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core lyric and voice references independently of Special Tracks.

~~~js
validateCoreVocalReferences(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L55) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2535)

## validateNativeOstfpHistory

**使う場面 / When to use**　パッケージに残された変更履歴を検査したい。

**得られるもの / Outcome**　履歴項目と保存された対象との対応を追い、不整合を見つけられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate native history fields against bounded ZIP members and previously resolved active paths.

~~~js
await validateNativeOstfpHistory(manifest, members, activePaths)
~~~

**戻り値 / Returns** `Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-history.ts#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4501)
