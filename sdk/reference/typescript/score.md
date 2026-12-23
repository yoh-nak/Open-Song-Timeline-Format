# TypeScript · Read scores, notes, timing and history

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/score.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/score.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/score.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/score.md)

譜面・ノート・時間軸・編集履歴を調べる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [addCoreSubtitle](#addcoresubtitle) | 副題が未設定の譜面に副題を付けたい | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [CoreInspection](#coreinspection) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [CoreLyricWindow](#corelyricwindow) | 選んだ歌唱区間を歌詞付きで別のエディターに渡したい | 歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。 |
| [CoreNotePlacement](#corenoteplacement) | 音高と曲全体での開始・終了位置を指定したい | MIDI音高と整数Source Tickの範囲とノートIDを指定する。 |
| [CoreNotePlacementOptions](#corenoteplacementoptions) | 保存するクリップと確認済みの原本を指定したい | 対象IDと原本のSHA-256と処理上限を指定する。 |
| [CoreSubtitleEditPreview](#coresubtitleeditpreview) | 既存の副題の変更を確定前に見たい | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [CoreSubtitlePresenceEditPreview](#coresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [CoreTakeGroupDiagnostic](#coretakegroupdiagnostic) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTitleEditPreview](#coretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [CoreVisitNote](#corevisitnote) | 同じ元ノートの複数の演奏をピアノロール上で区別したい | Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。 |
| [CoreWindowAlignment](#corewindowalignment) | ひとつの音節を複数音で歌う場所を表示したい | 区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。 |
| [CoreWindowMidiEvent](#corewindowmidievent) | 同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい | スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。 |
| [CoreWindowNote](#corewindownote) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [CoreWindowPhoneme](#corewindowphoneme) | 作者が記録した音素を、別のエディターへ時刻付きで渡したい | 記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。 |
| [DraftTimeCoordinate](#drafttimecoordinate) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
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

~~~typescript
addCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await addCoreSubtitle(source, expected, subtitle, maxByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L270) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

**使う場面 / When to use**　単体譜面の基本情報を表示し、読み込んだ原本も保持したい。

**得られるもの / Outcome**　対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
CoreInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `format: "OSTF"` | — |
| `version: Version` | — |
| `title: string` | — |
| `ppq: number` | — |

**この型を使う操作 / Used by** [inspectCore](score.md#inspectcore) · [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) · [inspectNativeCoreDraft](score.md#inspectnativecoredraft) · [materializeBassCandidate](generation.md#materializebasscandidate) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate)

[宣言 / Source](../../../sdk/typescript/src/core.ts#L16) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project)

## CoreLyricWindow

**使う場面 / When to use**　選んだ歌唱区間を歌詞付きで別のエディターに渡したい。

**得られるもの / Outcome**　歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Selected gates, the full lyric groups touching them and the text of their authored units.

~~~typescript
CoreLyricWindow
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `notes: readonly CoreWindowNote[]` | — |
| `alignments: readonly CoreWindowAlignment[]` | — |
| `unitText: Readonly<Record<string, string>>` | — |

**この型を使う操作 / Used by** [readCoreLyricWindow](score.md#readcorelyricwindow)

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1804)

## CoreNotePlacement

**使う場面 / When to use**　音高と曲全体での開始・終了位置を指定したい。

**得られるもの / Outcome**　MIDI音高と整数Source Tickの範囲とノートIDを指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

A pitched Note with caller-assigned ID and integer Source Tick boundaries.

~~~typescript
CoreNotePlacement
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `endTickExclusive: number` | — |
| `pitch: number` | — |

**この型を使う操作 / Used by** [stageCoreNotePlacements](score.md#stagecorenoteplacements) · [stageNotationMelody](score.md#stagenotationmelody) · [stagePianoScore](score.md#stagepianoscore)

[宣言 / Source](../../../sdk/typescript/src/note-staging.ts#L7) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#native-melody-editing)

## CoreNotePlacementOptions

**使う場面 / When to use**　保存するクリップと確認済みの原本を指定したい。

**得られるもの / Outcome**　対象IDと原本のSHA-256と処理上限を指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Select an existing Clip and bind the edit to the exact reviewed Core bytes.

~~~typescript
CoreNotePlacementOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `expectedSha256: string` | — |
| `maxInputBytes: number` | — |
| `maxChecks: number` | — |

**この型を使う操作 / Used by** [stageCoreNotePlacements](score.md#stagecorenoteplacements)

[宣言 / Source](../../../sdk/typescript/src/note-staging.ts#L15)

## CoreSubtitleEditPreview

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
CoreSubtitleEditPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `originalIdentity: Readonly<ArtifactIdentity>` | — |
| `resultIdentity: Readonly<ArtifactIdentity>` | — |
| `previousSubtitle: string` | — |
| `nextSubtitle: string` | — |
| `changedPointers: readonly "/song/subtitle"[]` | — |

**この型を使う操作 / Used by** [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit)

[宣言 / Source](../../../sdk/typescript/src/core.ts#L208)

## CoreSubtitlePresenceEditPreview

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
CoreSubtitlePresenceEditPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `previousSubtitle: string \| null` | — |
| `nextSubtitle: string \| null` | — |

**この型を使う操作 / Used by** [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) · [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval)

[宣言 / Source](../../../sdk/typescript/src/core.ts#L216)

## CoreTakeGroupDiagnostic

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
CoreTakeGroupDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: "invalid-id" \| "duplicate-id" \| "unresolved-track" \| "unresolved-active-comp" \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| VisitOverrideCode \| ClipChoiceDiagnosticCode` | — |
| `pointer: string` | — |

**この型を使う操作 / Used by** [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) · [validateCoreTakeGroups](score.md#validatecoretakegroups)

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1325)

## CoreTitleEditPreview

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
CoreTitleEditPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `originalIdentity: Readonly<ArtifactIdentity>` | — |
| `resultIdentity: Readonly<ArtifactIdentity>` | — |
| `previousTitle: string` | — |
| `nextTitle: string` | — |
| `changedPointers: readonly "/song/title"[]` | — |

**この型を使う操作 / Used by** [previewCoreTitleEdit](score.md#previewcoretitleedit)

[宣言 / Source](../../../sdk/typescript/src/core.ts#L149)

## CoreVisitNote

**使う場面 / When to use**　同じ元ノートの複数の演奏をピアノロール上で区別したい。

**得られるもの / Outcome**　Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2回目だけ伴奏が休む2トラックの演奏区間](../music/visit-parts.svg)

1回目のリズム2音は候補に入り、2回目のsilent Partではメロディーだけが残ります。 The second pass keeps the melody and rests the rhythm track.

An authored note occurrence in one finite Visit. The source note keeps its full gate.

~~~typescript
CoreVisitNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `visitId: string` | — |
| `note: CoreWindowNote` | — |
| `performanceStartTick: number` | — |
| `performanceEndTick: number` | — |

**この型を使う操作 / Used by** [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow)

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1707) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowAlignment

**使う場面 / When to use**　ひとつの音節を複数音で歌う場所を表示したい。

**得られるもの / Outcome**　区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2音にまたがる1音節](../music/lyric-window.svg)

D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例

An authored many-to-many lyric link. IDs retain their full stored order even at a window boundary.

~~~typescript
CoreWindowAlignment
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `unitIds: readonly string[]` | — |
| `noteIds: readonly string[]` | — |
| `voiceId?: string` | — |

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1796)

## CoreWindowMidiEvent

**使う場面 / When to use**　同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい。

**得られるもの / Outcome**　スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![D4を伸ばしている間のMIDI操作](../music/midi-messages.svg)

ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。

A point on the score and the MIDI data an editor can display at that point.

~~~typescript
type CoreWindowMidiEvent = { readonly id: string; readonly clipOffsetTick: number; readonly startTick: number; readonly order?: number; readonly channel?: number; } & ( | { readonly type: "controlChange"; readonly controller: number; readonly value: number; readonly targetNoteId?: string } | { readonly type: "channelMode"; readonly controller: number; readonly value: number } | { readonly type: "programChange"; readonly program: number } | { readonly type: "pitchBend"; readonly value14: number; readonly targetNoteId?: string } | { readonly type: "channelPressure"; readonly value: number; readonly targetNoteId?: string } | { readonly type: "polyPressure"; readonly pitch: number; readonly value: number; readonly targetNoteId?: string } )
~~~

**この型を使う操作 / Used by** [readCoreMidiEventWindow](score.md#readcoremidieventwindow)

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1925)

## CoreWindowNote

**使う場面 / When to use**　ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい。

**得られるもの / Outcome**　選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
CoreWindowNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `id: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `pitch?: number` | — |
| `soundSlotId?: string` | — |
| `velocity?: number` | — |
| `probability: number` | — |

**この型を使う操作 / Used by** [readCoreNoteWindow](score.md#readcorenotewindow)

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1608) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowPhoneme

**使う場面 / When to use**　作者が記録した音素を、別のエディターへ時刻付きで渡したい。

**得られるもの / Outcome**　記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ノートより先に始まる子音を読む](../music/phoneme-window.svg)

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

A written phoneme gate with its original clip offset and complete interval on the score.

~~~typescript
CoreWindowPhoneme
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `unitId: string` | — |
| `noteId?: string` | — |
| `alphabet: "ipa" \| "xsampa" \| "arpabet" \| "other"` | — |
| `namespace?: string` | — |
| `symbol: string` | — |
| `clipOffsetTick: number` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `order?: number` | — |

**この型を使う操作 / Used by** [readCorePhonemeWindow](score.md#readcorephonemewindow)

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1853)

## DraftTimeCoordinate

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
DraftTimeCoordinate
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `numerator: number` | — |
| `denominator: number` | — |

**この型を使う操作 / Used by** [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) · [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap)

[宣言 / Source](../../../sdk/typescript/src/native-time-map.ts#L9)

## evaluateDraftCoreTimeMap

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Evaluate a verified standalone draft Score's non-audio map.

~~~typescript
evaluateDraftCoreTimeMap(source: Uint8Array, maxByteLength: number, mapId: string, input: DraftTimeCoordinate): Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>
~~~

**呼び出し方 / Call** `evaluateDraftCoreTimeMap(source, maxByteLength, mapId, input)`

**戻り値 / Returns** `Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>`

[宣言 / Source](../../../sdk/typescript/src/native-time-map.ts#L52) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4374)

## evaluateDraftOstfpTimeMap

**使う場面 / When to use**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの / Outcome**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Evaluate a map with the package's verified Production ownership context.

~~~typescript
evaluateDraftOstfpTimeMap(source: Uint8Array, limits: OstfpLimits, mapId: string, input: DraftTimeCoordinate): Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>
~~~

**呼び出し方 / Call** `await evaluateDraftOstfpTimeMap(source, limits, mapId, input)`

**戻り値 / Returns** `Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-time-map.ts#L57) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4414)

## exportNotationMultiMeasureRests

**使う場面 / When to use**　長休符の表示を保てるか確認して書き出したい。

**得られるもの / Outcome**　移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Export multi-measure rests for a selected edition and report display loss.

~~~typescript
exportNotationMultiMeasureRests(source: Uint8Array, target: "d6-113" | "ostf-6.0.0", allowDisplayLoss = false): readonly [ByteSequence | null, readonly string[]]
~~~

**呼び出し方 / Call** `exportNotationMultiMeasureRests(source, target, allowDisplayLoss)`

**戻り値 / Returns** `readonly [ByteSequence | null, readonly string[]]`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1202) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/multi-rests.mjs#L18)

## inspectCore

**使う場面 / When to use**　単体譜面の基本情報を表示し、読み込んだ原本も保持したい。

**得られるもの / Outcome**　対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect Core metadata and retain exact bytes. Throws on failure of the bounded checks.

~~~typescript
inspectCore(source: Uint8Array, maxByteLength: number): CoreInspection
~~~

**呼び出し方 / Call** `inspectCore(source, maxByteLength)`

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L25) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../examples/sdk/preserve_core.mjs#L10)

## inspectCoreMigrationSource

**使う場面 / When to use**　旧版Scoreを移行する前に何が引っかかるか知りたい。

**得られるもの / Outcome**　原本、版、素材宣言、移行を妨げる項目を確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preserve standalone Core bytes and inspect version, resources and supported references.

~~~typescript
inspectCoreMigrationSource(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectCoreMigrationSource(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L618) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L833)

## inspectNativeCoreCandidate

**使う場面 / When to use**　6.0.0の単体Scoreを版指定で読みたい。

**得られるもの / Outcome**　6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect candidate Core metadata and Song references, retaining exact input bytes.

~~~typescript
inspectNativeCoreCandidate(source: Uint8Array, maxByteLength: number): CoreInspection<"6.0.0">
~~~

**呼び出し方 / Call** `inspectNativeCoreCandidate(source, maxByteLength)`

**戻り値 / Returns** `CoreInspection<"6.0.0">`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L163) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../examples/sdk/check_candidate_score_roundtrip.mjs#L57)

## inspectNativeCoreDraft

**使う場面 / When to use**　初期の実験版Coreを開きたい。

**得られるもの / Outcome**　草案の識別子に対応する読取経路で、原本と譜面概要を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect draft Core metadata and Song references, retaining the exact input bytes.

~~~typescript
inspectNativeCoreDraft(source: Uint8Array, maxByteLength: number): CoreInspection<"6.0.0-draft.1">
~~~

**呼び出し方 / Call** `inspectNativeCoreDraft(source, maxByteLength)`

**戻り値 / Returns** `CoreInspection<"6.0.0-draft.1">`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L159) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4331)

## inspectSuppliedCoreResource

**使う場面 / When to use**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの / Outcome**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ長さの2つのWAVを照合する](../../../docs/images/workshop/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

Match host-supplied bytes to one standalone Core resource without opening its URI.

~~~typescript
inspectSuppliedCoreResource(source: Uint8Array, resourceId: string, supplied: Uint8Array, maxScoreBytes: number, maxResourceBytes: number): Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)`

**戻り値 / Returns** `Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L208) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し / Example](../../../examples/sdk/workshop/inspect-resource.mjs#L6)

## previewCoreSubtitleAddition

**使う場面 / When to use**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの / Outcome**　追加操作のプレビューを得て、元の識別情報と照合できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview insertion of a missing subtitle.

~~~typescript
previewCoreSubtitleAddition(source: Uint8Array, subtitle: string, maxByteLength: number): Promise<Readonly<CoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方 / Call** `await previewCoreSubtitleAddition(source, subtitle, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L229) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleEdit

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview replacement of an existing standalone Core subtitle.

~~~typescript
previewCoreSubtitleEdit(source: Uint8Array, subtitle: string, maxByteLength: number): Promise<Readonly<CoreSubtitleEditPreview>>
~~~

**呼び出し方 / Call** `await previewCoreSubtitleEdit(source, subtitle, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<CoreSubtitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L222) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleRemoval

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview deletion of an existing subtitle.

~~~typescript
previewCoreSubtitleRemoval(source: Uint8Array, maxByteLength: number): Promise<Readonly<CoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方 / Call** `await previewCoreSubtitleRemoval(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L237) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreTitleEdit

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Preview the exact standalone Core bytes that a title edit would produce.

~~~typescript
previewCoreTitleEdit(source: Uint8Array, title: string, maxByteLength: number): Promise<Readonly<CoreTitleEditPreview>>
~~~

**呼び出し方 / Call** `await previewCoreTitleEdit(source, title, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<CoreTitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L158) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## readCoreLyricWindow

**使う場面 / When to use**　歌唱エディターで選択したトラックの歌詞をノートに重ねたい。

**得られるもの / Outcome**　区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2音にまたがる1音節](../music/lyric-window.svg)

D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例

Read saved note gates and lyric groups for one track and a half-open interval on the source clock.

~~~typescript
readCoreLyricWindow(source: Uint8Array, trackId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreLyricWindow
~~~

**呼び出し方 / Call** `readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値 / Returns** `CoreLyricWindow`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1811) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/read-sync.mjs#L17)

## readCoreMidiEventWindow

**使う場面 / When to use**　コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい。

**得られるもの / Outcome**　指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![D4を伸ばしている間のMIDI操作](../music/midi-messages.svg)

ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。

Read saved MIDI control messages in one clip at source positions in [startTick, endTick).

~~~typescript
readCoreMidiEventWindow(source: Uint8Array, trackId: string, clipId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowMidiEvent[]
~~~

**呼び出し方 / Call** `readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値 / Returns** `CoreWindowMidiEvent[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1941) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L23)

## readCoreNoteWindow

**使う場面 / When to use**　ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい。

**得られるもの / Outcome**　選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ピアノロールの選択範囲に重なるメロディーと打楽器](../../../docs/images/workshop/core-note-window.svg)

色の付いた360〜600 tickが選択範囲。左端より前から鳴っている音も、元の開始位置と長さで読み取れます。 Notes crossing the selection keep their original gates.

Read eligible saved Score notes on the source clock, in track/clip/note order.

~~~typescript
readCoreNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number, trackId: string | null = null, clipId: string | null = null): CoreWindowNote[]
~~~

**呼び出し方 / Call** `readCoreNoteWindow(source, startTick, endTick, maxInputBytes, maxChecks, trackId, clipId)`

**戻り値 / Returns** `CoreWindowNote[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1621) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-core-note-window) · [実際の呼び出し / Example](../../../examples/sdk/core-note-window/read.mjs#L4)

## readCorePhonemeWindow

**使う場面 / When to use**　歌唱エディターでノートに先行する子音の位置を表示したい。

**得られるもの / Outcome**　音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![ノートより先に始まる子音を読む](../music/phoneme-window.svg)

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

Read explicitly timed phonemes in one voice and clip over a half-open Source Tick window.

~~~typescript
readCorePhonemeWindow(source: Uint8Array, voiceId: string, clipId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowPhoneme[]
~~~

**呼び出し方 / Call** `readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値 / Returns** `CoreWindowPhoneme[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1867) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-consonant-before-a-note) · [実際の呼び出し / Example](../../../examples/sdk/phoneme-window/read.mjs#L5)

## readCoreVisitNoteWindow

**使う場面 / When to use**　同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい。

**得られるもの / Outcome**　演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![2回の演奏で採用されるテイクと発音区間](../music/visit-notes.svg)

同じ元位置のメロディーが、1回目はMIDI 67、2回目は60。横軸は演奏順で、2回目はVisit末尾で音を切ります。 The repeat selects a different take and ends its gate early.

Find gates overlapping a half-open performance window for fixed tracks in a resolved finite plan.

~~~typescript
readCoreVisitNoteWindow(source: Uint8Array, planId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreVisitNote[]
~~~

**呼び出し方 / Call** `readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値 / Returns** `CoreVisitNote[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1715) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L22)

## readNotationMultiMeasureRests

**使う場面 / When to use**　楽譜に表示する長休符の範囲を取得したい。

**得られるもの / Outcome**　長休符の開始小節と終了小節の次の位置を記譜順に返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the validated multi-measure rest ranges for display in written order.

~~~typescript
readNotationMultiMeasureRests(source: Uint8Array, includeSuggestions = false): readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]
~~~

**呼び出し方 / Call** `readNotationMultiMeasureRests(source, includeSuggestions)`

**戻り値 / Returns** `readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1181) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L21)

## removeCoreSubtitle

**使う場面 / When to use**　保存済みの副題を取り除きたい。

**得られるもの / Outcome**　副題のフィールドを削除した出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Delete an existing original-language subtitle.

~~~typescript
removeCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await removeCoreSubtitle(source, expected, maxByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L277) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidateCoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Produce a candidate Core revision with only the /song/title token changed.

~~~typescript
replaceCandidateCoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceCandidateCoreTitle(source, expected, title, maxByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L194) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/daw-extensions/shared-session-processes.mjs#L38)

## replaceCoreSubtitle

**使う場面 / When to use**　保存済みの副題を新しい表記に直したい。

**得られるもの / Outcome**　対象の副題を置き換えた出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace an existing original-language subtitle in standalone Core.

~~~typescript
replaceCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceCoreSubtitle(source, expected, subtitle, maxByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L263) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Produce a standalone Core revision with only the /song/title token changed.

~~~typescript
replaceCoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceCoreTitle(source, expected, title, maxByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L187) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## setCandidateCoreSubtitle

**使う場面 / When to use**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの / Outcome**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the subtitle of a standalone candidate Core, or remove it with null.

~~~typescript
setCandidateCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string | null, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await setCandidateCoreSubtitle(source, expected, subtitle, maxByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L201) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stageCoreNotePlacements

**使う場面 / When to use**　確認した音高と時刻を空のメロディークリップに保存したい。

**得られるもの / Outcome**　対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Stage up to 64 nonoverlapping pitched Notes in one empty enabled melodic Clip.

~~~typescript
stageCoreNotePlacements(source: Uint8Array, notes: readonly CoreNotePlacement[], options: CoreNotePlacementOptions): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await stageCoreNotePlacements(source, notes, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/note-staging.ts#L32) · [実際の呼び出し / Example](../../../examples/sdk/preview-audio-note-alignment.mjs#L134)

## stageNotationBeams

**使う場面 / When to use**　拍に合わせて連桁をまとめ、指定した音符の前で分けたい。

**得られるもの / Outcome**　声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Regroup by quarter or dotted-quarter beat, optionally breaking before the specified notation events.

~~~typescript
stageNotationBeams(source: Uint8Array, breakBefore: readonly string[] = []): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationBeams(source, breakBefore)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1080) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#beams-by-beat) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/beams.mjs#L11)

## stageNotationCourtesyAccidentals

**使う場面 / When to use**　主音や装飾音に注意喚起の臨時記号を付けたい。

**得られるもの / Outcome**　音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace courtesy accidentals on principal and grace notes without changing pitch.

~~~typescript
stageNotationCourtesyAccidentals(source: Uint8Array, courtesy: readonly ( readonly [target: "note" | "grace", id: string, enclosure: "plain" | "parentheses" | "bracket"] | readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number] | readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number, offsetTicks: number])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationCourtesyAccidentals(source, courtesy)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1146) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#courtesy-accidentals) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/courtesy.mjs#L9)

## stageNotationEnding

**使う場面 / When to use**　弱起に合わせて最後の小節を短くし、終止線を引きたい。

**得られるもの / Outcome**　演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the final measure length and right barline. Zero restores the active meter length.

~~~typescript
stageNotationEnding(source: Uint8Array, finalBarTicks: number, rightBarline: "regular" | "light-light" | "light-heavy" = "light-heavy"): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationEnding(source, finalBarTicks, rightBarline)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1090) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#closing-measures-and-barlines) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/ending.mjs#L13)

## stageNotationGraceNotes

**使う場面 / When to use**　主音の前後に装飾音を並べ、斜線と表示音価を指定したい。

**得られるもの / Outcome**　主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace ordered grace notes without moving or shortening the principal notes.

~~~typescript
stageNotationGraceNotes(source: Uint8Array, graces: readonly (readonly [id: string, principal: string, placement: "before" | "after", pitch: number, value: "quarter" | "eighth" | "16th" | "32nd", slash: boolean])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationGraceNotes(source, graces)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1137) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#grace-notes-before-and-after-a-note) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/grace.mjs#L10)

## stageNotationJump

**使う場面 / When to use**　曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい。

**得られるもの / Outcome**　D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set one D.C. or D.S. return with optional Fine or Coda. Zero clears the jump.

~~~typescript
stageNotationJump(source: Uint8Array, jumpAfter: number, returnStop = 0, segno: number | null = null, coda: number | null = null): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationJump(source, jumpAfter, returnStop, segno, coda)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1109) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#dc-ds-fine-and-coda) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/jump.mjs#L12)

## stageNotationMarks

**使う場面 / When to use**　強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい。

**得られるもの / Outcome**　演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace dynamics, articulations and hairpins by note ID without changing playback notes.

~~~typescript
stageNotationMarks(source: Uint8Array, marks: readonly (readonly [noteId: string, code: string])[], hairpins: readonly (readonly [from: string, to: string, direction: "crescendo" | "diminuendo"])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationMarks(source, marks, hairpins)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1119) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#dynamics-articulations-and-hairpins) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L22)

## stageNotationMelody

**使う場面 / When to use**　小節をまたぐ旋律を入力して演奏と楽譜を保存したい。

**得られるもの / Outcome**　声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Create a melody with optional measure-indexed meters or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets.

~~~typescript
stageNotationMelody(measureCount: number, notes: readonly CoreNotePlacement[], source?: Uint8Array, allowChords = false, lowerVoice?: readonly CoreNotePlacement[], dotted?: boolean, tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[], meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[], pickupTicks?: number): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationMelody(measureCount, notes, source, allowChords, lowerVoice, dotted, tuplets, meters, pickupTicks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1033) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#native-melody-editing) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/beams.mjs#L10)

## stageNotationMultiMeasureRests

**使う場面 / When to use**　連続する休止小節を長休符にまとめたい。

**得られるもの / Outcome**　各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace multi-measure rest display ranges without removing measures or changing playback.

~~~typescript
stageNotationMultiMeasureRests(source: Uint8Array, ranges: readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationMultiMeasureRests(source, ranges)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1173) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L12)

## stageNotationPhrasing

**使う場面 / When to use**　スラーでフレーズを示し、トリルやフェルマータを付けたい。

**得られるもの / Outcome**　音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace slurs, ornaments, fermatas, breaths and caesuras while retaining dynamics and playback notes.

~~~typescript
stageNotationPhrasing(source: Uint8Array, symbols: readonly (readonly [noteId: string, code: string])[], slurs: readonly (readonly [id: string, from: string, to: string, placement: "auto" | "above" | "below"])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationPhrasing(source, symbols, slurs)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1128) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#slurs-ornaments-and-pauses) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/phrasing.mjs#L10)

## stageNotationRepeats

**使う場面 / When to use**　反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい。

**得られるもの / Outcome**　元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace written repeats and their finite playback plan. An empty list removes repeats and retains any jump.

~~~typescript
stageNotationRepeats(source: Uint8Array, repeats: readonly (readonly [start: number, stop: number, passes: number] | readonly [start: number, stop: number, passes: 2, first: number, after: number])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationRepeats(source, repeats)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1099) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#repeats-and-alternate-endings) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/compatibility.mjs#L11)

## stageNotationRests

**使う場面 / When to use**　声部ごとに休符を分割したり、まとめたりしたい。

**得られるもの / Outcome**　再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace written rest groups without changing playback notes.

~~~typescript
stageNotationRests(source: Uint8Array, rests: readonly (readonly [track: "melody" | "lower", measure: number, offsetTicks: number, durationTicks: number])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationRests(source, rests)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1165) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#split-and-combine-rests) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/rests.mjs#L10)

## stageNotationSpelling

**使う場面 / When to use**　演奏を変えずに小節ごとの調号と音名を編集したい。

**得られるもの / Outcome**　調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace printed key signatures and pitch spellings without changing any playback note.

~~~typescript
stageNotationSpelling(source: Uint8Array, keys: readonly (readonly [measure: number, fifths: number])[], names: readonly (readonly [noteId: string, step: string])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationSpelling(source, keys, names)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1055) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#key-signatures-and-spelling) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/spelling.mjs#L13)

## stageNotationSplits

**使う場面 / When to use**　再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい。

**得られるもの / Outcome**　指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Replace manual notation splits while keeping each playback note intact.

~~~typescript
stageNotationSplits(source: Uint8Array, splits: readonly (readonly [noteId: string, offsetTicks: number])[]): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationSplits(source, splits)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1157) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#split-a-written-note-without-another-attack) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/splits.mjs#L9)

## stageNotationTransposition

**使う場面 / When to use**　実音の演奏を維持して移調楽器用のパートを作りたい。

**得られるもの / Outcome**　記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged.

~~~typescript
stageNotationTransposition(source: Uint8Array, diatonic: number, chromatic: number, octaveChange = 0): ByteSequence
~~~

**呼び出し方 / Call** `stageNotationTransposition(source, diatonic, chromatic, octaveChange)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1064) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#transposing-instruments) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/transpose.mjs#L13)

## stagePianoScore

**使う場面 / When to use**　ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい。

**得られるもの / Outcome**　ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets.

~~~typescript
stagePianoScore(measureCount: number, right: readonly CoreNotePlacement[], left: readonly CoreNotePlacement[], crossStaffNoteIds: readonly string[], source?: Uint8Array, dotted?: boolean, tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[], meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[], pickupTicks?: number): ByteSequence
~~~

**呼び出し方 / Call** `stagePianoScore(measureCount, right, left, crossStaffNoteIds, source, dotted, tuplets, meters, pickupTicks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/notation-melody.ts#L1042) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#piano-grand-staff) · [実際の呼び出し / Example](../../../examples/sdk/notation-melody/piano.mjs#L18)

## validateCandidateCoreTakeGroups

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate inherited Take Group and Clip Choice semantics in a candidate Core Score.

~~~typescript
validateCandidateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number): Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>
~~~

**呼び出し方 / Call** `validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)`

**戻り値 / Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1402) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L164)

## validateCoreInterchange

**使う場面 / When to use**　譜面に記録された外部形式の元資料と対象を確認したい。

**得られるもの / Outcome**　元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Interchange references and declared digests without opening source URIs.

~~~typescript
validateCoreInterchange(source: Uint8Array, maxByteLength: number): Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>
~~~

**呼び出し方 / Call** `validateCoreInterchange(source, maxByteLength)`

**戻り値 / Returns** `Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interchange元資料の参照) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1284)

## validateCoreResourceStructure

**使う場面 / When to use**　単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。

**得られるもの / Outcome**　対象の資源行を検査し、構造の問題を診断位置からたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Report structural findings for the pinned Core 5.4 resource rows.

~~~typescript
validateCoreResourceStructure(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>
~~~

**呼び出し方 / Call** `validateCoreResourceStructure(source, maxByteLength)`

**戻り値 / Returns** `Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L230) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-54-資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1183)

## validateCoreSongReferences

**使う場面 / When to use**　曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。

**得られるもの / Outcome**　検査対象のSong参照が解決するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core song-to-melody and song-to-lyric-document references.

~~~typescript
validateCoreSongReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>
~~~

**呼び出し方 / Call** `validateCoreSongReferences(source, maxByteLength)`

**戻り値 / Returns** `Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L47) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.mjs#L17)

## validateCoreSpecialTrackReferences

**使う場面 / When to use**　専用トラックを開く前に、その参照先を確かめたい。

**得られるもの / Outcome**　専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate the local targets of Special Tracks declarations in a baseline Core.

~~~typescript
validateCoreSpecialTrackReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>
~~~

**呼び出し方 / Call** `validateCoreSpecialTrackReferences(source, maxByteLength)`

**戻り値 / Returns** `Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L69) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2557)

## validateCoreTakeGroups

**使う場面 / When to use**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの / Outcome**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score.

~~~typescript
validateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number): Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>
~~~

**呼び出し方 / Call** `validateCoreTakeGroups(source, maxByteLength, maxChecks)`

**戻り値 / Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1396) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validateCoreVocalReferences

**使う場面 / When to use**　歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。

**得られるもの / Outcome**　検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core lyric and voice references independently of Special Tracks.

~~~typescript
validateCoreVocalReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>
~~~

**呼び出し方 / Call** `validateCoreVocalReferences(source, maxByteLength)`

**戻り値 / Returns** `Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L55) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2535)

## validateNativeOstfpHistory

**使う場面 / When to use**　パッケージに残された変更履歴を検査したい。

**得られるもの / Outcome**　履歴項目と保存された対象との対応を追い、不整合を見つけられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate native history fields against bounded ZIP members and previously resolved active paths.

~~~typescript
validateNativeOstfpHistory(manifest: unknown, members: ReadonlyMap<string, ByteSequence>, activePaths: readonly string[]): Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await validateNativeOstfpHistory(manifest, members, activePaths)`

**戻り値 / Returns** `Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-history.ts#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4465)
