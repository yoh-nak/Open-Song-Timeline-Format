<a id="typescript--read-scores-notes-timing-and-history"></a>
# TypeScript · 譜面・ノート・時間軸・編集履歴を調べる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/score.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/score.md)



譜面・ノート・時間軸・編集履歴を調べる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [addCoreSubtitle](#addcoresubtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [CoreInspection](#coreinspection) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい。 | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [CoreLyricWindow](#corelyricwindow) | 選んだ歌唱区間を歌詞付きで別のエディターに渡したい | 歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。 |
| [CoreNotePlacement](#corenoteplacement) | 音高と曲全体での開始・終了位置を指定したい | MIDI音高と整数Source Tickの範囲とノートIDを指定する。 |
| [CoreNotePlacementOptions](#corenoteplacementoptions) | 保存するクリップと確認済みの原本を指定したい | 対象IDと原本のSHA-256と処理上限を指定する。 |
| [CoreSubtitleEditPreview](#coresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [CoreSubtitlePresenceEditPreview](#coresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [CoreTakeGroupDiagnostic](#coretakegroupdiagnostic) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [CoreTitleEditPreview](#coretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [CoreVisitNote](#corevisitnote) | 同じ元ノートの複数の演奏をピアノロール上で区別したい | Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。 |
| [CoreWindowAlignment](#corewindowalignment) | ひとつの音節を複数音で歌う場所を表示したい | 区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。 |
| [CoreWindowMidiEvent](#corewindowmidievent) | 同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい。 | スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。 |
| [CoreWindowNote](#corewindownote) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [CoreWindowPhoneme](#corewindowphoneme) | 作者が記録した音素を、別のエディターへ時刻付きで渡したい。 | 記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。 |
| [DraftTimeCoordinate](#drafttimecoordinate) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [evaluateDraftCoreTimeMap](#evaluatedraftcoretimemap) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [evaluateDraftOstfpTimeMap](#evaluatedraftostfptimemap) | 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。 | 保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。 |
| [exportNotationMultiMeasureRests](#exportnotationmultimeasurerests) | 長休符の表示を保てるか確認して書き出したい | 移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。 |
| [inspectCore](#inspectcore) | 単体譜面の基本情報を表示し、読み込んだ原本も保持したい。 | 対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。 |
| [inspectCoreMigrationSource](#inspectcoremigrationsource) | 旧版Scoreを移行する前に何が引っかかるか知りたい。 | 原本、版、素材宣言、移行を妨げる項目を確認できる。 |
| [inspectNativeCoreCandidate](#inspectnativecorecandidate) | 6.0.0の単体Scoreを版指定で読みたい。 | 6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。 |
| [inspectNativeCoreDraft](#inspectnativecoredraft) | 初期の実験版Coreを開きたい。 | 草案の識別子に対応する読取経路で、原本と譜面概要を得られる。 |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [previewCoreSubtitleAddition](#previewcoresubtitleaddition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [previewCoreSubtitleEdit](#previewcoresubtitleedit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [previewCoreSubtitleRemoval](#previewcoresubtitleremoval) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [previewCoreTitleEdit](#previewcoretitleedit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [readCoreLyricWindow](#readcorelyricwindow) | 歌唱エディターで選択したトラックの歌詞をノートに重ねたい | 区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。 |
| [readCoreMidiEventWindow](#readcoremidieventwindow) | コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい。 | 指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。 |
| [readCoreNoteWindow](#readcorenotewindow) | ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | 選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。 |
| [readCorePhonemeWindow](#readcorephonemewindow) | 歌唱エディターでノートに先行する子音の位置を表示したい。 | 音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。 |
| [readCoreVisitNoteWindow](#readcorevisitnotewindow) | 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい | 演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。 |
| [readNotationMultiMeasureRests](#readnotationmultimeasurerests) | 楽譜に表示する長休符の範囲を取得したい | 長休符の開始小節と終了小節の次の位置を記譜順に返す。 |
| [removeCoreSubtitle](#removecoresubtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [replaceCandidateCoreTitle](#replacecandidatecoretitle) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceCoreSubtitle](#replacecoresubtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replaceCoreTitle](#replacecoretitle) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [setCandidateCoreSubtitle](#setcandidatecoresubtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい。 | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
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
| [validateCandidateCoreTakeGroups](#validatecandidatecoretakegroups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validateCoreInterchange](#validatecoreinterchange) | 譜面に記録された外部形式の元資料と対象を確認したい。 | 元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。 |
| [validateCoreResourceStructure](#validatecoreresourcestructure) | 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。 | 対象の資源行を検査し、構造の問題を診断位置からたどれる。 |
| [validateCoreSongReferences](#validatecoresongreferences) | 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。 | 検査対象のSong参照が解決するかを確認できる。 |
| [validateCoreSpecialTrackReferences](#validatecorespecialtrackreferences) | 専用トラックを開く前に、その参照先を確かめたい。 | 専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。 |
| [validateCoreTakeGroups](#validatecoretakegroups) | テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。 | テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。 |
| [validateCoreVocalReferences](#validatecorevocalreferences) | 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。 | 検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。 |
| [validateNativeOstfpHistory](#validatenativeostfphistory) | パッケージに残された変更履歴を検査したい。 | 履歴項目と保存された対象との対応を追い、不整合を見つけられる。 |

## addCoreSubtitle

[EN](../../../../en/sdk/reference/typescript/score.md#addcoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#addcoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#addcoresubtitle)

**使う場面**　副題が未設定の譜面に副題を付けたい。

**得られるもの**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

楽曲の副題が未設定のとき、原語の副題を追加します。

~~~typescript
addCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方** `await addCoreSubtitle(source, expected, subtitle, maxByteLength)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L270) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

[EN](../../../../en/sdk/reference/typescript/score.md#coreinspection) · [ES](../../../../es/sdk/reference/typescript/score.md#coreinspection) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coreinspection)

**使う場面**　単体譜面の基本情報を表示し、読み込んだ原本も保持したい。

**得られるもの**　対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
CoreInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `format: "OSTF"` | — |
| `version: Version` | — |
| `title: string` | — |
| `ppq: number` | — |

**この型を使う操作** [inspectCore](score.md#inspectcore) · [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) · [inspectNativeCoreDraft](score.md#inspectnativecoredraft) · [materializeBassCandidate](generation.md#materializebasscandidate) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate)

[宣言](../../../../../../sdk/typescript/src/core.ts#L16) · [操作の契約](../../API_REFERENCE.md#open-a-score-or-project)

## CoreLyricWindow

[EN](../../../../en/sdk/reference/typescript/score.md#corelyricwindow) · [ES](../../../../es/sdk/reference/typescript/score.md#corelyricwindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corelyricwindow)

**使う場面**　選んだ歌唱区間を歌詞付きで別のエディターに渡したい。

**得られるもの**　歌詞のないノートも含む音列、対応グループ、ユニットIDから文字列を引く辞書を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

選んだ区間に重なるノート、それらを含む歌詞対応グループ全体、歌詞ユニットの原文です。

~~~typescript
CoreLyricWindow
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `notes: readonly CoreWindowNote[]` | — |
| `alignments: readonly CoreWindowAlignment[]` | — |
| `unitText: Readonly<Record<string, string>>` | — |

**この型を使う操作** [readCoreLyricWindow](score.md#readcorelyricwindow)

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1804)

## CoreNotePlacement

[EN](../../../../en/sdk/reference/typescript/score.md#corenoteplacement) · [ES](../../../../es/sdk/reference/typescript/score.md#corenoteplacement) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corenoteplacement)

**使う場面**　音高と曲全体での開始・終了位置を指定したい。

**得られるもの**　MIDI音高と整数Source Tickの範囲とノートIDを指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

呼び出し側がIDと整数のSource Tick境界を指定する、有音高のノートです。

~~~typescript
CoreNotePlacement
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `endTickExclusive: number` | — |
| `pitch: number` | — |

**この型を使う操作** [stageCoreNotePlacements](score.md#stagecorenoteplacements) · [stageNotationMelody](score.md#stagenotationmelody) · [stagePianoScore](score.md#stagepianoscore)

[宣言](../../../../../../sdk/typescript/src/note-staging.ts#L7) · [操作の契約](../../API_REFERENCE.md#native-melody-editing)

## CoreNotePlacementOptions

[EN](../../../../en/sdk/reference/typescript/score.md#corenoteplacementoptions) · [ES](../../../../es/sdk/reference/typescript/score.md#corenoteplacementoptions) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corenoteplacementoptions)

**使う場面**　保存するクリップと確認済みの原本を指定したい。

**得られるもの**　対象IDと原本のSHA-256と処理上限を指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

既存クリップを選択し、編集を確認済みのCore原本に結び付けます。

~~~typescript
CoreNotePlacementOptions
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `expectedSha256: string` | — |
| `maxInputBytes: number` | — |
| `maxChecks: number` | — |

**この型を使う操作** [stageCoreNotePlacements](score.md#stagecorenoteplacements)

[宣言](../../../../../../sdk/typescript/src/note-staging.ts#L15)

## CoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/typescript/score.md#coresubtitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/score.md#coresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coresubtitleeditpreview)

**使う場面**　既存の副題の変更を確定前に見たい。

**得られるもの**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
CoreSubtitleEditPreview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `originalIdentity: Readonly<ArtifactIdentity>` | — |
| `resultIdentity: Readonly<ArtifactIdentity>` | — |
| `previousSubtitle: string` | — |
| `nextSubtitle: string` | — |
| `changedPointers: readonly "/song/subtitle"[]` | — |

**この型を使う操作** [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit)

[宣言](../../../../../../sdk/typescript/src/core.ts#L208)

## CoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/typescript/score.md#coresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/typescript/score.md#coresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coresubtitlepresenceeditpreview)

**使う場面**　副題の有無を変える際に変更を事前確認したい。

**得られるもの**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
CoreSubtitlePresenceEditPreview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `previousSubtitle: string \| null` | — |
| `nextSubtitle: string \| null` | — |

**この型を使う操作** [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) · [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval)

[宣言](../../../../../../sdk/typescript/src/core.ts#L216)

## CoreTakeGroupDiagnostic

[EN](../../../../en/sdk/reference/typescript/score.md#coretakegroupdiagnostic) · [ES](../../../../es/sdk/reference/typescript/score.md#coretakegroupdiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coretakegroupdiagnostic)

**使う場面**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
CoreTakeGroupDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: "invalid-id" \| "duplicate-id" \| "unresolved-track" \| "unresolved-active-comp" \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| VisitOverrideCode \| ClipChoiceDiagnosticCode` | — |
| `pointer: string` | — |

**この型を使う操作** [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) · [validateCoreTakeGroups](score.md#validatecoretakegroups)

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1325)

## CoreTitleEditPreview

[EN](../../../../en/sdk/reference/typescript/score.md#coretitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/score.md#coretitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coretitleeditpreview)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
CoreTitleEditPreview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `originalIdentity: Readonly<ArtifactIdentity>` | — |
| `resultIdentity: Readonly<ArtifactIdentity>` | — |
| `previousTitle: string` | — |
| `nextTitle: string` | — |
| `changedPointers: readonly "/song/title"[]` | — |

**この型を使う操作** [previewCoreTitleEdit](score.md#previewcoretitleedit)

[宣言](../../../../../../sdk/typescript/src/core.ts#L149)

## CoreVisitNote

[EN](../../../../en/sdk/reference/typescript/score.md#corevisitnote) · [ES](../../../../es/sdk/reference/typescript/score.md#corevisitnote) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corevisitnote)

**使う場面**　同じ元ノートの複数の演奏をピアノロール上で区別したい。

**得られるもの**　Visit IDと演奏位置で各出現を区別し、noteから元クリップ・元ノートIDと編集前の区間をたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![2回目だけ伴奏が休む2トラックの演奏区間](../../../../../images/api/ja/visit-parts.svg)

1回目はリズムの2音が候補に入ります。2回目はリズムのパートが休み、メロディーだけが残ります。

著作記録が1つの最終訪問で発生する。ソースノートは完全なゲートを保持しています。

~~~typescript
CoreVisitNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `visitId: string` | — |
| `note: CoreWindowNote` | — |
| `performanceStartTick: number` | — |
| `performanceEndTick: number` | — |

**この型を使う操作** [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow)

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1707) · [操作の契約](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowAlignment

[EN](../../../../en/sdk/reference/typescript/score.md#corewindowalignment) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindowalignment) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindowalignment)

**使う場面**　ひとつの音節を複数音で歌う場所を表示したい。

**得られるもの**　区間外の音も含む元のノートID列と歌詞ユニットID列、指定があれば声部IDを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![2音にまたがる1音節](../../../../../images/api/ja/lyric-window.svg)

D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例

元の歌詞対応グループです。境界をまたいでもノートとユニットの全IDを記録順に保持します。

~~~typescript
CoreWindowAlignment
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `unitIds: readonly string[]` | — |
| `noteIds: readonly string[]` | — |
| `voiceId?: string` | — |

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1796)

## CoreWindowMidiEvent

[EN](../../../../en/sdk/reference/typescript/score.md#corewindowmidievent) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindowmidievent) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindowmidievent)

**使う場面**　同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい。

**得られるもの**　スコア上の位置、クリップからの位置、その種類の生値、記録があればチャンネル・順序・対象ノートIDを読める。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![D4を伸ばしている間のMIDI操作](../../../../../images/api/ja/midi-messages.svg)

ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。

スコア上の位置と、エディターがその位置に表示できるMIDI操作。

~~~typescript
type CoreWindowMidiEvent = { readonly id: string; readonly clipOffsetTick: number; readonly startTick: number; readonly order?: number; readonly channel?: number; } & ( | { readonly type: "controlChange"; readonly controller: number; readonly value: number; readonly targetNoteId?: string } | { readonly type: "channelMode"; readonly controller: number; readonly value: number } | { readonly type: "programChange"; readonly program: number } | { readonly type: "pitchBend"; readonly value14: number; readonly targetNoteId?: string } | { readonly type: "channelPressure"; readonly value: number; readonly targetNoteId?: string } | { readonly type: "polyPressure"; readonly pitch: number; readonly value: number; readonly targetNoteId?: string } )
~~~

**この型を使う操作** [readCoreMidiEventWindow](score.md#readcoremidieventwindow)

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1925)

## CoreWindowNote

[EN](../../../../en/sdk/reference/typescript/score.md#corewindownote) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindownote) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindownote)

**使う場面**　ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい。

**得られるもの**　選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
CoreWindowNote
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [readCoreNoteWindow](score.md#readcorenotewindow)

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1608) · [操作の契約](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowPhoneme

[EN](../../../../en/sdk/reference/typescript/score.md#corewindowphoneme) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindowphoneme) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindowphoneme)

**使う場面**　作者が記録した音素を、別のエディターへ時刻付きで渡したい。

**得られるもの**　記号と表記体系、ユニットID、任意のノートID、時刻、同時刻に指定された順序を読める。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![ノートより先に始まる子音を読む](../../../../../images/api/ja/phoneme-window.svg)

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

記録済み音素のクリップ内オフセットとスコア上の完全な発音区間です。

~~~typescript
CoreWindowPhoneme
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [readCorePhonemeWindow](score.md#readcorephonemewindow)

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1853)

## DraftTimeCoordinate

[EN](../../../../en/sdk/reference/typescript/score.md#drafttimecoordinate) · [ES](../../../../es/sdk/reference/typescript/score.md#drafttimecoordinate) · [ZH](../../../../zh/sdk/reference/typescript/score.md#drafttimecoordinate)

**使う場面**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
DraftTimeCoordinate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `numerator: number` | — |
| `denominator: number` | — |

**この型を使う操作** [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) · [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap)

[宣言](../../../../../../sdk/typescript/src/native-time-map.ts#L9)

## evaluateDraftCoreTimeMap

[EN](../../../../en/sdk/reference/typescript/score.md#evaluatedraftcoretimemap) · [ES](../../../../es/sdk/reference/typescript/score.md#evaluatedraftcoretimemap) · [ZH](../../../../zh/sdk/reference/typescript/score.md#evaluatedraftcoretimemap)

**使う場面**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

Scoreの非オーディオマップを確認した独自のデザインを評価します。

~~~typescript
evaluateDraftCoreTimeMap(source: Uint8Array, maxByteLength: number, mapId: string, input: DraftTimeCoordinate): Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>
~~~

**呼び出し方** `evaluateDraftCoreTimeMap(source, maxByteLength, mapId, input)`

**戻り値** `Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>`

[宣言](../../../../../../sdk/typescript/src/native-time-map.ts#L52) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4410)

## evaluateDraftOstfpTimeMap

[EN](../../../../en/sdk/reference/typescript/score.md#evaluatedraftostfptimemap) · [ES](../../../../es/sdk/reference/typescript/score.md#evaluatedraftostfptimemap) · [ZH](../../../../zh/sdk/reference/typescript/score.md#evaluatedraftostfptimemap)

**使う場面**　草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい。

**得られるもの**　保存された時間マップを評価して、対応する座標を得られる。入力が単体かパッケージかで入口を選ぶ。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

パッケージの認証された生産所有権文脈を含む地図を評価します。

~~~typescript
evaluateDraftOstfpTimeMap(source: Uint8Array, limits: OstfpLimits, mapId: string, input: DraftTimeCoordinate): Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>
~~~

**呼び出し方** `await evaluateDraftOstfpTimeMap(source, limits, mapId, input)`

**戻り値** `Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-time-map.ts#L57) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4450)

## exportNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/typescript/score.md#exportnotationmultimeasurerests) · [ES](../../../../es/sdk/reference/typescript/score.md#exportnotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#exportnotationmultimeasurerests)

**使う場面**　長休符の表示を保てるか確認して書き出したい。

**得られるもの**　移行したスコア候補を返し、長休符の表示を失う場合は許可があるまで出力を保留する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

対象版を指定して長休符を書き出し、表示の損失を報告します。

~~~typescript
exportNotationMultiMeasureRests(source: Uint8Array, target: "d6-113" | "ostf-6.0.0", allowDisplayLoss = false): readonly [ByteSequence | null, readonly string[]]
~~~

**呼び出し方** `exportNotationMultiMeasureRests(source, target, allowDisplayLoss)`

**戻り値** `readonly [ByteSequence | null, readonly string[]]`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1271) · [操作の契約](../../API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/multi-rests.mjs#L18)

## inspectCore

[EN](../../../../en/sdk/reference/typescript/score.md#inspectcore) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectcore) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectcore)

**使う場面**　単体譜面の基本情報を表示し、読み込んだ原本も保持したい。

**得られるもの**　対応するCoreの曲名・版・PPQと、変更前のバイト列を参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

コアメタデータをチェックし、正確なバイトを保存します。制限されたチェックの失敗について

~~~typescript
inspectCore(source: Uint8Array, maxByteLength: number): CoreInspection
~~~

**呼び出し方** `inspectCore(source, maxByteLength)`

**戻り値** `CoreInspection`

[宣言](../../../../../../sdk/typescript/src/core.ts#L25) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../examples/sdk/preserve_core.mjs#L10)

## inspectCoreMigrationSource

[EN](../../../../en/sdk/reference/typescript/score.md#inspectcoremigrationsource) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectcoremigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectcoremigrationsource)

**使う場面**　旧版Scoreを移行する前に何が引っかかるか知りたい。

**得られるもの**　原本、版、素材宣言、移行を妨げる項目を確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

独立したコアバイトを保存し、バージョン、リソース、およびサポートされた参照を検証します。

~~~typescript
inspectCoreMigrationSource(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**呼び出し方** `await inspectCoreMigrationSource(source, maxByteLength)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L618) · [操作の契約](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L833)

## inspectNativeCoreCandidate

[EN](../../../../en/sdk/reference/typescript/score.md#inspectnativecorecandidate) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectnativecorecandidate) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectnativecorecandidate)

**使う場面**　6.0.0の単体Scoreを版指定で読みたい。

**得られるもの**　6.0.0のヘッダーと対応範囲を検査し、原本と基本情報を取り出せる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補者のコアメタデータと歌の参照を検証し、正確な入力バイトを保持します。

~~~typescript
inspectNativeCoreCandidate(source: Uint8Array, maxByteLength: number): CoreInspection<"6.0.0">
~~~

**呼び出し方** `inspectNativeCoreCandidate(source, maxByteLength)`

**戻り値** `CoreInspection<"6.0.0">`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L163) · [操作の契約](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L57)

## inspectNativeCoreDraft

[EN](../../../../en/sdk/reference/typescript/score.md#inspectnativecoredraft) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectnativecoredraft) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectnativecoredraft)

**使う場面**　初期の実験版Coreを開きたい。

**得られるもの**　草案の識別子に対応する読取経路で、原本と譜面概要を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

プロジェクトのコアメタデータと歌の参照をチェックし、正確な入力バイトを保持します。

~~~typescript
inspectNativeCoreDraft(source: Uint8Array, maxByteLength: number): CoreInspection<"6.0.0-draft.1">
~~~

**呼び出し方** `inspectNativeCoreDraft(source, maxByteLength)`

**戻り値** `CoreInspection<"6.0.0-draft.1">`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L159) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4367)

## inspectSuppliedCoreResource

[EN](../../../../en/sdk/reference/typescript/score.md#inspectsuppliedcoreresource) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectsuppliedcoreresource) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectsuppliedcoreresource)

**使う場面**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![同じ長さの2つのWAVを照合する](../../../../../images/workshop/ja/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

ホストが選んだバイト列を単体Coreの素材に照合し、URIはそのまま保持します。

~~~typescript
inspectSuppliedCoreResource(source: Uint8Array, resourceId: string, supplied: Uint8Array, maxScoreBytes: number, maxResourceBytes: number): Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>
~~~

**呼び出し方** `await inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)`

**戻り値** `Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L208) · [操作の契約](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し](../../../../../../examples/sdk/workshop/inspect-resource.mjs#L6)

## previewCoreSubtitleAddition

[EN](../../../../en/sdk/reference/typescript/score.md#previewcoresubtitleaddition) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoresubtitleaddition)

**使う場面**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの**　追加操作のプレビューを得て、元の識別情報と照合できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

欠けているサブタイトルの入力を予測する。

~~~typescript
previewCoreSubtitleAddition(source: Uint8Array, subtitle: string, maxByteLength: number): Promise<Readonly<CoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方** `await previewCoreSubtitleAddition(source, subtitle, maxByteLength)`

**戻り値** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L229) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleEdit

[EN](../../../../en/sdk/reference/typescript/score.md#previewcoresubtitleedit) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoresubtitleedit) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoresubtitleedit)

**使う場面**　既存の副題の変更を確定前に見たい。

**得られるもの**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

既存の独自のコアサブタイトルの置き換えを予測します。

~~~typescript
previewCoreSubtitleEdit(source: Uint8Array, subtitle: string, maxByteLength: number): Promise<Readonly<CoreSubtitleEditPreview>>
~~~

**呼び出し方** `await previewCoreSubtitleEdit(source, subtitle, maxByteLength)`

**戻り値** `Promise<Readonly<CoreSubtitleEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L222) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleRemoval

[EN](../../../../en/sdk/reference/typescript/score.md#previewcoresubtitleremoval) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoresubtitleremoval)

**使う場面**　副題の有無を変える際に変更を事前確認したい。

**得られるもの**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

既存のサブタイトルの削除を予測します。

~~~typescript
previewCoreSubtitleRemoval(source: Uint8Array, maxByteLength: number): Promise<Readonly<CoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方** `await previewCoreSubtitleRemoval(source, maxByteLength)`

**戻り値** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L237) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreTitleEdit

[EN](../../../../en/sdk/reference/typescript/score.md#previewcoretitleedit) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoretitleedit) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoretitleedit)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

タイトル編集が生成する正確な独立したコアバイトを予測します。

~~~typescript
previewCoreTitleEdit(source: Uint8Array, title: string, maxByteLength: number): Promise<Readonly<CoreTitleEditPreview>>
~~~

**呼び出し方** `await previewCoreTitleEdit(source, title, maxByteLength)`

**戻り値** `Promise<Readonly<CoreTitleEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L158) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## readCoreLyricWindow

[EN](../../../../en/sdk/reference/typescript/score.md#readcorelyricwindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorelyricwindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorelyricwindow)

**使う場面**　歌唱エディターで選択したトラックの歌詞をノートに重ねたい。

**得られるもの**　区間に重なる音と、各音節がどの音にまたがるかを元のIDでたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![2音にまたがる1音節](../../../../../images/api/ja/lyric-window.svg)

D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例

指定トラックの元の時間軸で、半開区間に重なる保存済みノートと歌詞グループを読みます。

~~~typescript
readCoreLyricWindow(source: Uint8Array, trackId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreLyricWindow
~~~

**呼び出し方** `readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値** `CoreLyricWindow`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1811) · [操作の契約](../../API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/read-sync.mjs#L17)

## readCoreMidiEventWindow

[EN](../../../../en/sdk/reference/typescript/score.md#readcoremidieventwindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcoremidieventwindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcoremidieventwindow)

**使う場面**　コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい。

**得られるもの**　指定した元スコア区間に記録された操作を、MIDI保存値と元の位置で得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![D4を伸ばしている間のMIDI操作](../../../../../images/api/ja/midi-messages.svg)

ノートのベロシティは80。発音中にCC11を48から96へ上げ、チャンネルとD4に圧力を加え、ベンドを10240から中央の8192へ戻します。

指定クリップで元のスコアの [startTick, endTick) に入るMIDI操作を読む。

~~~typescript
readCoreMidiEventWindow(source: Uint8Array, trackId: string, clipId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowMidiEvent[]
~~~

**呼び出し方** `readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値** `CoreWindowMidiEvent[]`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1941) · [操作の契約](../../API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L23)

## readCoreNoteWindow

[EN](../../../../en/sdk/reference/typescript/score.md#readcorenotewindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorenotewindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorenotewindow)

**使う場面**　ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい。

**得られるもの**　選択区間に重なる有効なノートの所属トラック・クリップ、音高または打楽器スロット、元の開始・終了tickを読める。選択前から伸びている音も含む。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![ピアノロールの選択範囲に重なるメロディーと打楽器](../../../../../images/api/ja/core-note-window.svg)

色付きの360～600 tickが選択範囲です。360 tickより前に始まり、選択範囲にかかる音も、元の開始位置と長さで読み取れます。

資格のある保存されたスコアノートをソース時計で、トラック/クリップ/ノートの順序で読む。

~~~typescript
readCoreNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number, trackId: string | null = null, clipId: string | null = null): CoreWindowNote[]
~~~

**呼び出し方** `readCoreNoteWindow(source, startTick, endTick, maxInputBytes, maxChecks, trackId, clipId)`

**戻り値** `CoreWindowNote[]`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1621) · [操作の契約](../../API_REFERENCE.md#read-a-core-note-window) · [実際の呼び出し](../../../../../../examples/sdk/core-note-window/read.mjs#L4)

## readCorePhonemeWindow

[EN](../../../../en/sdk/reference/typescript/score.md#readcorephonemewindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorephonemewindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorephonemewindow)

**使う場面**　歌唱エディターでノートに先行する子音の位置を表示したい。

**得られるもの**　音素ごとにスコア上の完全な区間、クリップからの位置、歌詞ユニットを取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![ノートより先に始まる子音を読む](../../../../../images/api/ja/phoneme-window.svg)

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

指定した声部とクリップで、元のタイムラインの半開区間に重なる記録済み音素を読みます。

~~~typescript
readCorePhonemeWindow(source: Uint8Array, voiceId: string, clipId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowPhoneme[]
~~~

**呼び出し方** `readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値** `CoreWindowPhoneme[]`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1867) · [操作の契約](../../API_REFERENCE.md#read-the-consonant-before-a-note) · [実際の呼び出し](../../../../../../examples/sdk/phoneme-window/read.mjs#L5)

## readCoreVisitNoteWindow

[EN](../../../../en/sdk/reference/typescript/score.md#readcorevisitnotewindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorevisitnotewindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorevisitnotewindow)

**使う場面**　同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい。

**得られるもの**　演奏区間に重なるノートについて、Visit ID、元の譜面位置・音高または打楽器スロットと、トラック別の固定演奏・無音とカットを反映した演奏上の開始・終了tickを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![2回の演奏で採用されるテイクと発音区間](../../../../../images/api/ja/visit-notes.svg)

譜面上の同じ位置で1回目はMIDI 67、2回目は別テイクの60が鳴ります。横軸は演奏順です。2回目の音はVisitの末尾で切れます。

解決された最終計画で固定トラックのための半開いたパフォーマンスウィンドウを覆うゲートを見つける。

~~~typescript
readCoreVisitNoteWindow(source: Uint8Array, planId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreVisitNote[]
~~~

**呼び出し方** `readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)`

**戻り値** `CoreVisitNote[]`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1715) · [操作の契約](../../API_REFERENCE.md#read-a-finite-visit-note-window) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L22)

## readNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/typescript/score.md#readnotationmultimeasurerests) · [ES](../../../../es/sdk/reference/typescript/score.md#readnotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readnotationmultimeasurerests)

**使う場面**　楽譜に表示する長休符の範囲を取得したい。

**得られるもの**　長休符の開始小節と終了小節の次の位置を記譜順に返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

検証した長休符の表示範囲を記譜順に読み取ります。

~~~typescript
readNotationMultiMeasureRests(source: Uint8Array, includeSuggestions = false): readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]
~~~

**呼び出し方** `readNotationMultiMeasureRests(source, includeSuggestions)`

**戻り値** `readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1250) · [操作の契約](../../API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L21)

## removeCoreSubtitle

[EN](../../../../en/sdk/reference/typescript/score.md#removecoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#removecoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#removecoresubtitle)

**使う場面**　保存済みの副題を取り除きたい。

**得られるもの**　副題のフィールドを削除した出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

既存のオリジナル言語サブタイトルを削除します。

~~~typescript
removeCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方** `await removeCoreSubtitle(source, expected, maxByteLength)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L277) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidateCoreTitle

[EN](../../../../en/sdk/reference/typescript/score.md#replacecandidatecoretitle) · [ES](../../../../es/sdk/reference/typescript/score.md#replacecandidatecoretitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#replacecandidatecoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補のコアレビューを生成し、/曲/タイトルのトークンだけが変更されました。

~~~typescript
replaceCandidateCoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceCandidateCoreTitle(source, expected, title, maxByteLength)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L194) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/shared-session-processes.mjs#L38)

## replaceCoreSubtitle

[EN](../../../../en/sdk/reference/typescript/score.md#replacecoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#replacecoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#replacecoresubtitle)

**使う場面**　保存済みの副題を新しい表記に直したい。

**得られるもの**　対象の副題を置き換えた出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

既存のオリジナル言語のサブタイトルをスタンダードコアに置き換える。

~~~typescript
replaceCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceCoreSubtitle(source, expected, subtitle, maxByteLength)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L263) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCoreTitle

[EN](../../../../en/sdk/reference/typescript/score.md#replacecoretitle) · [ES](../../../../es/sdk/reference/typescript/score.md#replacecoretitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#replacecoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

単独のコア修正を生成し、 /song/title トークンだけが変更されました。

~~~typescript
replaceCoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceCoreTitle(source, expected, title, maxByteLength)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L187) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## setCandidateCoreSubtitle

[EN](../../../../en/sdk/reference/typescript/score.md#setcandidatecoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#setcandidatecoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#setcandidatecoresubtitle)

**使う場面**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

独自の候補者コアのサブタイトルを設定するか、ゼロで削除します。

~~~typescript
setCandidateCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string | null, maxByteLength: number): Promise<ByteSequence>
~~~

**呼び出し方** `await setCandidateCoreSubtitle(source, expected, subtitle, maxByteLength)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/core.ts#L201) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stageCoreNotePlacements

[EN](../../../../en/sdk/reference/typescript/score.md#stagecorenoteplacements) · [ES](../../../../es/sdk/reference/typescript/score.md#stagecorenoteplacements) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagecorenoteplacements)

**使う場面**　確認した音高と時刻を空のメロディークリップに保存したい。

**得られるもの**　対象と原本を照合して重複を拒否しノート配列だけを変更した候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

有効で空のメロディークリップ1つに、重ならない有音高ノートを最大64音追加した候補を作成します。

~~~typescript
stageCoreNotePlacements(source: Uint8Array, notes: readonly CoreNotePlacement[], options: CoreNotePlacementOptions): Promise<ByteSequence>
~~~

**呼び出し方** `await stageCoreNotePlacements(source, notes, options)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/note-staging.ts#L32) · [実際の呼び出し](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L134)

## stageNotationBeams

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationbeams) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationbeams) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationbeams)

**使う場面**　拍に合わせて連桁をまとめ、指定した音符の前で分けたい。

**得られるもの**　声部ごとに連桁と片側の連桁を記録し、演奏を保ったスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

四分音符または付点四分音符の拍ごとに連桁をまとめ、指定した記譜イベントの直前で分ける。

~~~typescript
stageNotationBeams(source: Uint8Array, breakBefore: readonly string[] = []): ByteSequence
~~~

**呼び出し方** `stageNotationBeams(source, breakBefore)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1148) · [操作の契約](../../API_REFERENCE.md#beams-by-beat) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/beams.mjs#L11)

## stageNotationCourtesyAccidentals

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationcourtesyaccidentals) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationcourtesyaccidentals) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationcourtesyaccidentals)

**使う場面**　主音や装飾音に注意喚起の臨時記号を付けたい。

**得られるもの**　音高を保ち、括弧の種類を指定した注意喚起の臨時記号を記録したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

主音と装飾音の音高を変えずに注意喚起の臨時記号を置き換えます。

~~~typescript
stageNotationCourtesyAccidentals(source: Uint8Array, courtesy: readonly ( readonly [target: "note" | "grace", id: string, enclosure: "plain" | "parentheses" | "bracket"] | readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number] | readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number, offsetTicks: number])[]): ByteSequence
~~~

**呼び出し方** `stageNotationCourtesyAccidentals(source, courtesy)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1214) · [操作の契約](../../API_REFERENCE.md#courtesy-accidentals) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/courtesy.mjs#L9)

## stageNotationEnding

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationending) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationending) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationending)

**使う場面**　弱起に合わせて最後の小節を短くし、終止線を引きたい。

**得られるもの**　演奏ノートを保ち、最後の小節の長さと右側の小節線、クリップと曲の終端を更新したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

終止小節の長さと右側の小節線を指定します。0で現在の拍子の長さに戻します。

~~~typescript
stageNotationEnding(source: Uint8Array, finalBarTicks: number, rightBarline: "regular" | "light-light" | "light-heavy" = "light-heavy"): ByteSequence
~~~

**呼び出し方** `stageNotationEnding(source, finalBarTicks, rightBarline)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1158) · [操作の契約](../../API_REFERENCE.md#closing-measures-and-barlines) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/ending.mjs#L13)

## stageNotationGraceNotes

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationgracenotes) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationgracenotes) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationgracenotes)

**使う場面**　主音の前後に装飾音を並べ、斜線と表示音価を指定したい。

**得られるもの**　主音の演奏位置や長さを保ち、順序付きの装飾音を記録したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

主音を移動したり短くしたりせず、装飾音を指定順に置き換えます。

~~~typescript
stageNotationGraceNotes(source: Uint8Array, graces: readonly (readonly [id: string, principal: string, placement: "before" | "after", pitch: number, value: "quarter" | "eighth" | "16th" | "32nd", slash: boolean])[]): ByteSequence
~~~

**呼び出し方** `stageNotationGraceNotes(source, graces)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1205) · [操作の契約](../../API_REFERENCE.md#grace-notes-before-and-after-a-note) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/grace.mjs#L10)

## stageNotationJump

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationjump) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationjump) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationjump)

**使う場面**　曲頭やセーニョに戻り、フィーネで終えるかコーダへ進みたい。

**得られるもの**　D.C.またはD.S.の記号と戻り先を記録し、反復を含む有限の演奏順序を更新したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

D.C.またはD.S.を1か所に設定し、フィーネやコーダを指定できます。0で解除します。

~~~typescript
stageNotationJump(source: Uint8Array, jumpAfter: number, returnStop = 0, segno: number | null = null, coda: number | null = null): ByteSequence
~~~

**呼び出し方** `stageNotationJump(source, jumpAfter, returnStop, segno, coda)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1177) · [操作の契約](../../API_REFERENCE.md#dc-ds-fine-and-coda) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/jump.mjs#L12)

## stageNotationMarks

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationmarks) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationmarks) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationmarks)

**使う場面**　強弱記号やアーティキュレーションを音符に付け、強弱の変化を示したい。

**得られるもの**　演奏ノートを保ち、音符に結び付けた記号とヘアピンを更新したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

音符IDで強弱記号、アーティキュレーション、ヘアピンを置き換えます。演奏ノートは変えません。

~~~typescript
stageNotationMarks(source: Uint8Array, marks: readonly (readonly [noteId: string, code: string])[], hairpins: readonly (readonly [from: string, to: string, direction: "crescendo" | "diminuendo"])[]): ByteSequence
~~~

**呼び出し方** `stageNotationMarks(source, marks, hairpins)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1187) · [操作の契約](../../API_REFERENCE.md#dynamics-articulations-and-hairpins) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L22)

## stageNotationMelody

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationmelody) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationmelody) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationmelody)

**使う場面**　小節をまたぐ旋律を入力して演奏と楽譜を保存したい。

**得られるもの**　声部別に休符とタイを補い、同じ五線の上下声を別トラックに記録する。各声部で最大8音の和音、付点・複付点、拍ごとの三連符・五連符を指定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

小節ごとに拍子を指定できるメロディーを作るか、以前の出力と完全に一致するスコアのノート一覧を置き換える。PPQは480で、8分音符または付点16分音符のグリッドを使用する。和音、下声、拍内の三連符と五連符を指定できる。

~~~typescript
stageNotationMelody(measureCount: number, notes: readonly CoreNotePlacement[], source?: Uint8Array, allowChords = false, lowerVoice?: readonly CoreNotePlacement[], dotted?: boolean, tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[], meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[], pickupTicks?: number): ByteSequence
~~~

**呼び出し方** `stageNotationMelody(measureCount, notes, source, allowChords, lowerVoice, dotted, tuplets, meters, pickupTicks)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1101) · [操作の契約](../../API_REFERENCE.md#native-melody-editing) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/beams.mjs#L10)

## stageNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationmultimeasurerests) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationmultimeasurerests)

**使う場面**　連続する休止小節を長休符にまとめたい。

**得られるもの**　各小節と再生位置を保ち、長休符の表示範囲を記録したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

小節と再生内容を保ち、長休符の表示範囲を置き換えます。

~~~typescript
stageNotationMultiMeasureRests(source: Uint8Array, ranges: readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]): ByteSequence
~~~

**呼び出し方** `stageNotationMultiMeasureRests(source, ranges)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1242) · [操作の契約](../../API_REFERENCE.md#multi-measure-rests) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L12)

## stageNotationPhrasing

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationphrasing) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationphrasing) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationphrasing)

**使う場面**　スラーでフレーズを示し、トリルやフェルマータを付けたい。

**得られるもの**　音符のまとまりと装飾・休止記号を更新し、強弱記号や演奏ノートを保ったスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スラー、装飾記号、フェルマータ、ブレス、カエスーラを置き換え、強弱記号と演奏ノートを維持します。

~~~typescript
stageNotationPhrasing(source: Uint8Array, symbols: readonly (readonly [noteId: string, code: string])[], slurs: readonly (readonly [id: string, from: string, to: string, placement: "auto" | "above" | "below"])[]): ByteSequence
~~~

**呼び出し方** `stageNotationPhrasing(source, symbols, slurs)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1196) · [操作の契約](../../API_REFERENCE.md#slurs-ornaments-and-pauses) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/phrasing.mjs#L10)

## stageNotationRepeats

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationrepeats) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationrepeats) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationrepeats)

**使う場面**　反復記号と1番・2番括弧を楽譜に書き、指定した順で演奏したい。

**得られるもの**　元の音符を複製せず、反復記号と有限の演奏順序を同時に更新したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

反復記号と演奏プランを置き換えます。空のリストは跳躍を残し、反復だけを解除します。

~~~typescript
stageNotationRepeats(source: Uint8Array, repeats: readonly (readonly [start: number, stop: number, passes: number] | readonly [start: number, stop: number, passes: 2, first: number, after: number])[]): ByteSequence
~~~

**呼び出し方** `stageNotationRepeats(source, repeats)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1167) · [操作の契約](../../API_REFERENCE.md#repeats-and-alternate-endings) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L11)

## stageNotationRests

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationrests) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationrests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationrests)

**使う場面**　声部ごとに休符を分割したり、まとめたりしたい。

**得られるもの**　再生音符を保ち、指定した位置と音価で休符を配置したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

再生音符を変えずに、楽譜上の休符のまとまりを置き換えます。

~~~typescript
stageNotationRests(source: Uint8Array, rests: readonly (readonly [track: "melody" | "lower", measure: number, offsetTicks: number, durationTicks: number])[]): ByteSequence
~~~

**呼び出し方** `stageNotationRests(source, rests)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1234) · [操作の契約](../../API_REFERENCE.md#split-and-combine-rests) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/rests.mjs#L10)

## stageNotationSpelling

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationspelling) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationspelling) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationspelling)

**使う場面**　演奏を変えずに小節ごとの調号と音名を編集したい。

**得られるもの**　調号と指定した音名に合わせて五線ごとの臨時記号を計算し、再編集できるスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

再生されるノートを保ったまま、譜面に表示する調号と音名表記を置き換える。

~~~typescript
stageNotationSpelling(source: Uint8Array, keys: readonly (readonly [measure: number, fifths: number])[], names: readonly (readonly [noteId: string, step: string])[]): ByteSequence
~~~

**呼び出し方** `stageNotationSpelling(source, keys, names)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1123) · [操作の契約](../../API_REFERENCE.md#key-signatures-and-spelling) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/spelling.mjs#L13)

## stageNotationSplits

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationsplits) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationsplits) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationsplits)

**使う場面**　再生音を保ちながら楽譜上の音符を分割してタイでつなぎたい。

**得られるもの**　指定位置で音符や和音を分割し、タイでつないだスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

再生音符を保ったまま、楽譜上の手動分割を置き換えます。

~~~typescript
stageNotationSplits(source: Uint8Array, splits: readonly (readonly [noteId: string, offsetTicks: number])[]): ByteSequence
~~~

**呼び出し方** `stageNotationSplits(source, splits)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1225) · [操作の契約](../../API_REFERENCE.md#split-a-written-note-without-another-attack) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/splits.mjs#L9)

## stageNotationTransposition

[EN](../../../../en/sdk/reference/typescript/score.md#stagenotationtransposition) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationtransposition) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationtransposition)

**使う場面**　実音の演奏を維持して移調楽器用のパートを作りたい。

**得られるもの**　記譜音から実音への音程を設定し、調号とタイ付き音符を含む表記を更新したスコア候補を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

記譜音から実音への絶対的な音程を設定する。Coreの音高とノート位置は維持する。

~~~typescript
stageNotationTransposition(source: Uint8Array, diatonic: number, chromatic: number, octaveChange = 0): ByteSequence
~~~

**呼び出し方** `stageNotationTransposition(source, diatonic, chromatic, octaveChange)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1132) · [操作の契約](../../API_REFERENCE.md#transposing-instruments) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/transpose.mjs#L13)

## stagePianoScore

[EN](../../../../en/sdk/reference/typescript/score.md#stagepianoscore) · [ES](../../../../es/sdk/reference/typescript/score.md#stagepianoscore) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagepianoscore)

**使う場面**　ピアノの両手を大譜表に入力し、手を変えずに音符を別の五線に移したい。

**得られるもの**　ト音記号とヘ音記号の五線を1パートにまとめ、指定音の表示先だけを変えたスコア候補を返す。両手で付点・複付点と異なる連符を使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ト音記号とヘ音記号の五線でピアノパートを作る。指定したノートIDについては譜面上の五線だけを変える。付点音価と拍内の三連符・五連符を扱える。

~~~typescript
stagePianoScore(measureCount: number, right: readonly CoreNotePlacement[], left: readonly CoreNotePlacement[], crossStaffNoteIds: readonly string[], source?: Uint8Array, dotted?: boolean, tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[], meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[], pickupTicks?: number): ByteSequence
~~~

**呼び出し方** `stagePianoScore(measureCount, right, left, crossStaffNoteIds, source, dotted, tuplets, meters, pickupTicks)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/notation-melody.ts#L1110) · [操作の契約](../../API_REFERENCE.md#piano-grand-staff) · [実際の呼び出し](../../../../../../examples/sdk/notation-melody/piano.mjs#L18)

## validateCandidateCoreTakeGroups

[EN](../../../../en/sdk/reference/typescript/score.md#validatecandidatecoretakegroups) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecandidatecoretakegroups) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecandidatecoretakegroups)

**使う場面**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補のコアスコアで相続したTake GroupとClip Choiceセマンティックを有効にします。

~~~typescript
validateCandidateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number): Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>
~~~

**呼び出し方** `validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)`

**戻り値** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1402) · [操作の契約](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L164)

## validateCoreInterchange

[EN](../../../../en/sdk/reference/typescript/score.md#validatecoreinterchange) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoreinterchange) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoreinterchange)

**使う場面**　譜面に記録された外部形式の元資料と対象を確認したい。

**得られるもの**　元資料の参照・ダイジェストと対象を検査し、必要な資源や保留対象を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

オープンソース URI なしで Interchange リファレンスと宣言された消化を有効にします。

~~~typescript
validateCoreInterchange(source: Uint8Array, maxByteLength: number): Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>
~~~

**呼び出し方** `validateCoreInterchange(source, maxByteLength)`

**戻り値** `Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L10) · [操作の契約](../../API_REFERENCE.md#interchange元資料の参照) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1284)

## validateCoreResourceStructure

[EN](../../../../en/sdk/reference/typescript/score.md#validatecoreresourcestructure) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoreresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoreresourcestructure)

**使う場面**　単体Scoreの資源宣言に問題がある箇所を利用者へ示したい。

**得られるもの**　対象の資源行を検査し、構造の問題を診断位置からたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

コア 5.4 リソースラインの構造的な発見を報告します。

~~~typescript
validateCoreResourceStructure(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>
~~~

**呼び出し方** `validateCoreResourceStructure(source, maxByteLength)`

**戻り値** `Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L230) · [操作の契約](../../API_REFERENCE.md#core-54-資源行の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1183)

## validateCoreSongReferences

[EN](../../../../en/sdk/reference/typescript/score.md#validatecoresongreferences) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoresongreferences) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoresongreferences)

**使う場面**　曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい。

**得られるもの**　検査対象のSong参照が解決するかを確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

Core song-to-melody and song-to-lyric-document references を有効にします。

~~~typescript
validateCoreSongReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>
~~~

**呼び出し方** `validateCoreSongReferences(source, maxByteLength)`

**戻り値** `Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L47) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../examples/sdk/inspect_ostfp.mjs#L17)

## validateCoreSpecialTrackReferences

[EN](../../../../en/sdk/reference/typescript/score.md#validatecorespecialtrackreferences) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecorespecialtrackreferences) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecorespecialtrackreferences)

**使う場面**　専用トラックを開く前に、その参照先を確かめたい。

**得られるもの**　専用トラックの参照を検査し、対応する声部や文書等を結び付けられるかを判断できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

基礎コアで特別トラック宣言の地元のターゲットを確認します。

~~~typescript
validateCoreSpecialTrackReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>
~~~

**呼び出し方** `validateCoreSpecialTrackReferences(source, maxByteLength)`

**戻り値** `Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L69) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2557)

## validateCoreTakeGroups

[EN](../../../../en/sdk/reference/typescript/score.md#validatecoretakegroups) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoretakegroups) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoretakegroups)

**使う場面**　テイク切替前に、保存された候補と採用Compが整合しているか確かめたい。

**得られるもの**　テイクの参照・区間・選択を検査し、問題がある箇所を診断から特定できる。入力の版に合う関数を選ぶ。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

グループID、オーナー参照、ローカルコンパID、および OSTF 5.4 スコアで保存された選択を確認します。

~~~typescript
validateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number): Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>
~~~

**呼び出し方** `validateCoreTakeGroups(source, maxByteLength, maxChecks)`

**戻り値** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L1396) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validateCoreVocalReferences

[EN](../../../../en/sdk/reference/typescript/score.md#validatecorevocalreferences) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecorevocalreferences) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecorevocalreferences)

**使う場面**　歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい。

**得られるもの**　検査対象の歌唱参照が譜面内の対象と一致するかを確認できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

コア・リリックと音声の参照を特別トラックから独立して確認する。

~~~typescript
validateCoreVocalReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>
~~~

**呼び出し方** `validateCoreVocalReferences(source, maxByteLength)`

**戻り値** `Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>`

[宣言](../../../../../../sdk/typescript/src/validation.ts#L55) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2535)

## validateNativeOstfpHistory

[EN](../../../../en/sdk/reference/typescript/score.md#validatenativeostfphistory) · [ES](../../../../es/sdk/reference/typescript/score.md#validatenativeostfphistory) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatenativeostfphistory)

**使う場面**　パッケージに残された変更履歴を検査したい。

**得られるもの**　履歴項目と保存された対象との対応を追い、不整合を見つけられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

国内の歴史フィールドを ZIP の制限されたメンバーと以前解決されたアクティブなパスに対して認証します。

~~~typescript
validateNativeOstfpHistory(manifest: unknown, members: ReadonlyMap<string, ByteSequence>, activePaths: readonly string[]): Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>
~~~

**呼び出し方** `await validateNativeOstfpHistory(manifest, members, activePaths)`

**戻り値** `Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/native-history.ts#L20) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4501)
