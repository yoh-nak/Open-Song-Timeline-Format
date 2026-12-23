# JavaScript · Open packages and resolve resources

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/javascript/archive.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/javascript/archive.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/javascript/archive.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/javascript/archive.md)

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [addCandidateProductionHostExtension](#addcandidateproductionhostextension) | 既存の制作セッションにホストの拡張設定を新規保存したい | 対応するProduction文書に拡張を追加したパッケージを得られる。 |
| [addOstfpScoreSubtitle](#addostfpscoresubtitle) | 副題が未設定の譜面に副題を付けたい | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [appendCandidateHistorySnapshotAndReissueEvidence](#appendcandidatehistorysnapshotandreissueevidence) | 現在のプロジェクトに戻れるチェックポイントを残したい | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [assessOstfpNativeRestore](#assessostfpnativerestore) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [attachDraftPackageEvidence](#attachdraftpackageevidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [bindOstfpProductionWave](#bindostfpproductionwave) | パッケージに未束縛の元のWAVを再び利用できるようにしたい | 元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。 |
| [clearOstfpAudioVisitCompSelection](#clearostfpaudiovisitcompselection) | 指定したVisitをTake Groupの既定のCompに戻したい | Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。 |
| [extractOstfpInterchangeOriginal](#extractostfpinterchangeoriginal) | 取り込み時に保存した外部形式の原本を取り出したい | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [insertOstfpDeviceAutomationPoint](#insertostfpdeviceautomationpoint) | 空いているSource Tickにデバイスのステップオートメーション点を追加したい | 元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。 |
| [inspectCandidateAudioCompSelection](#inspectcandidateaudiocompselection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspectDraftOstfpTrackFreezes](#inspectdraftostfptrackfreezes) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [inspectDraftTrackFreezes](#inspectdrafttrackfreezes) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [inspectEditionOstfp](#inspecteditionostfp) | 正式版の6.0プロジェクトを、関連文書を含めて開きたい | Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。 |
| [inspectNativeOstfpCandidate](#inspectnativeostfpcandidate) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspectNativeOstfpDraft](#inspectnativeostfpdraft) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspectOstfp](#inspectostfp) | プロジェクト内の譜面と素材をたどりたい | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [inspectOstfpAudioCompSelection](#inspectostfpaudiocompselection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspectOstfpHostInventory](#inspectostfphostinventory) | 読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい | 受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。 |
| [inspectOstfpMigrationSource](#inspectostfpmigrationsource) | 旧版プロジェクトを移行してよいか事前に調べたい | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [inspectOstfpPrefix](#inspectostfpprefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspectOstfpProductionHostExtension](#inspectostfpproductionhostextension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [inspectOstfpToolsEditScope](#inspectostfptoolseditscope) | ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい | OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。 |
| [inspectOstfpVelocityEditScope](#inspectostfpvelocityeditscope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [inspectSuppliedOstfpExternalAsset](#inspectsuppliedostfpexternalasset) | 別途入手した音素材がプロジェクトの求めるファイルか確認したい | ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。 |
| [materializeOstfpHarmonyCandidate](#materializeostfpharmonycandidate) | 既存プロジェクトにコード候補を反映した別のOSTFPを作りたい | OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。 |
| [materializeOstfpMelodyCandidate](#materializeostfpmelodycandidate) | メロディー候補を既存プロジェクトのクリップに反映したい | 元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materializeOstfpPhraseCandidate](#materializeostfpphrasecandidate) | 3パートのフレーズを一度に既存プロジェクトへ反映したい | 元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [openProject](#openproject) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [packageScore](#packagescore) | 手元の単体譜面をプロジェクト形式で渡したい | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [preflightEditionOstfp](#preflighteditionostfp) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | 副題を持たない曲に副題を追加する前に変更案を確認したい | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | 既存の副題の変更を確定前に見たい | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | 副題の有無を変える際に変更を事前確認したい | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [readCoreSourceFramePositions](#readcoresourceframepositions) | テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい | 元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。 |
| [readCoreSourceTickPositions](#readcoresourcetickpositions) | WAVの開始位置からノート候補をスコア上の時刻に合わせたい | 音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。 |
| [readOstfpDocumentBytes](#readostfpdocumentbytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [removeCandidateProductionHostExtension](#removecandidateproductionhostextension) | プロジェクトから指定したホスト拡張だけを外したい | 一意に特定した拡張を取り除いたパッケージを得られる。 |
| [removeOstfpDeviceAutomationPoint](#removeostfpdeviceautomationpoint) | デバイスのステップオートメーション点を1点削除したい | 元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。 |
| [removeOstfpScoreSubtitle](#removeostfpscoresubtitle) | 保存済みの副題を取り除きたい | 副題のフィールドを削除した出力を得られる。 |
| [replaceCandidatePackageTitleAndReissueEvidence](#replacecandidatepackagetitleandreissueevidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replaceCandidateProductionHostExtension](#replacecandidateproductionhostextension) | レビューしたホスト拡張の設定をプロジェクトに反映したい | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [replaceCandidateScoreTitle](#replacecandidatescoretitle) | 譜面の曲名を書き換えて保存したい | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceDraftPackageTitleAndReissueEvidence](#replacedraftpackagetitleandreissueevidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replaceDraftScoreTitleAndReissueEvidence](#replacedraftscoretitleandreissueevidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [replaceMinimalOstfpScoreTitle](#replaceminimalostfpscoretitle) | 譜面の曲名を書き換えて保存したい | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceOstfpDeviceAutomationPoint](#replaceostfpdeviceautomationpoint) | デバイスの保存済みステップオートメーションを1点編集したい | 元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。 |
| [replaceOstfpPluginState](#replaceostfppluginstate) | 既存のプラグインスロットに編集後の状態を保存したい | 元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。 |
| [replaceOstfpScoreSubtitle](#replaceostfpscoresubtitle) | 保存済みの副題を新しい表記に直したい | 対象の副題を置き換えた出力を得られる。 |
| [replaceOstfpScoreTitle](#replaceostfpscoretitle) | 譜面の曲名を書き換えて保存したい | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceOstfpSidechainGain](#replaceostfpsidechaingain) | コンプレッサーなどの検出入力に送る静的なゲインを保存したい | 元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。 |
| [setCandidateScoreSubtitle](#setcandidatescoresubtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [setDraftScoreSubtitleAndReissueEvidence](#setdraftscoresubtitleandreissueevidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [stageDraftTrackFreeze](#stagedrafttrackfreeze) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [stageDraftTrackRerender](#stagedrafttrackrerender) | フリーズ中のトラックを新しいレンダー音声に切り替えたい | 古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。 |
| [stageDraftTrackUnfreeze](#stagedrafttrackunfreeze) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [stageDraftTrackUnfreezeAll](#stagedrafttrackunfreezeall) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [stageOstfpAudioVisitCompSelection](#stageostfpaudiovisitcompselection) | 繰り返す区間の一回だけ別のテイクを使うか、無音にしたい | 指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。 |
| [stageOstfpNativeAudioRegionCrop](#stageostfpnativeaudioregioncrop) | 束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい | 編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。 |
| [stageOstfpNativeAudioRegionMove](#stageostfpnativeaudioregionmove) | 束縛済みの音声リージョンを曲の別の位置に移したい | 指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。 |
| [transferReviewedProductionHostExtension](#transferreviewedproductionhostextension) | レビューしたホスト拡張の設定をプロジェクトに反映したい | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [validateCandidateAudioModel](#validatecandidateaudiomodel) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validateCandidateAudioTakeGroups](#validatecandidateaudiotakegroups) | テイクグループやCompの参照ミスを再生前に検出したい | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validateDraftAudioModel](#validatedraftaudiomodel) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validateEditionOstfp](#validateeditionostfp) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [validateOstfp](#validateostfp) | プロジェクトを開けない理由を段階別に利用者に示したい | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [validateOstfpAudioModel](#validateostfpaudiomodel) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validateOstfpAudioTakeGroups](#validateostfpaudiotakegroups) | テイクグループやCompの参照ミスを再生前に検出したい | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validateOstfpCoreResourceStructure](#validateostfpcoreresourcestructure) | 内包Scoreの資源宣言で不正な行を見つけたい | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [validateOstfpManifestAssetStructure](#validateostfpmanifestassetstructure) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [validateOstfpManifestStructure](#validateostfpmanifeststructure) | Manifest自体の記述を検査したい | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [validateOstfpResourceStructure](#validateostfpresourcestructure) | 譜面やDSP文書の資源行をまとめて点検したい | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [writeCandidateAudioCompSelection](#writecandidateaudiocompselection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [writeOstfpAudioCompSelection](#writeostfpaudiocompselection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [writeOstfpCompOutputVelocities](#writeostfpcompoutputvelocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [writeOstfpNoteSplits](#writeostfpnotesplits) | 素材を含む.ostfpプロジェクトのノートを分割して保存したい | 対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。 |
| [writeOstfpNoteVelocities](#writeostfpnotevelocities) | .ostfpプロジェクトに含まれるノートの強弱を調整して保存したい | 選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。 |
| [writeOstfpScaleAdditions](#writeostfpscaleadditions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [writeOstfpVelocityBatch](#writeostfpvelocitybatch) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## addCandidateProductionHostExtension

**使う場面 / When to use**　既存の制作セッションにホストの拡張設定を新規保存したい。

**得られるもの / Outcome**　対応するProduction文書に拡張を追加したパッケージを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Append a new host extension to an existing candidate Production member.

~~~js
await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6850) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

**使う場面 / When to use**　副題が未設定の譜面に副題を付けたい。

**得られるもの / Outcome**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~js
await addOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6055) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

**使う場面 / When to use**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの / Outcome**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~js
await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3564) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

**使う場面 / When to use**　別ホストでプラグインの保存状態を復元する前に条件を調べたい。

**得られるもの / Outcome**　元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Bind a host's renderer observation to an active saved device and an exact archive.

~~~js
await assessOstfpNativeRestore(project, request)
~~~

**戻り値 / Returns** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[宣言 / Source](../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#assess-native-restoration-before-applying-state) · [実際の呼び出し / Example](../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

**使う場面 / When to use**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Author and attach an active draft evidence document without binding its own ZIP identity.

~~~js
await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3519) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~js
AudioModelPlaybackError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `new AudioModelPlaybackError(reason, renderId, editPlanId, sourceTick, interval)` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5750) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

**使う場面 / When to use**　パッケージに未束縛の元のWAVを再び利用できるようにしたい。

**得られるもの / Outcome**　元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a verified original PCM WAVE for an unbound Production audio source.

~~~js
await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L66) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#bind-the-original-production-wav) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

**使う場面 / When to use**　指定したVisitをTake Groupの既定のCompに戻したい。

**得られるもの / Outcome**　Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Remove a finite Visit override so playback uses the saved Take Group selection.

~~~js
await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L160) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## extractOstfpInterchangeOriginal

**使う場面 / When to use**　取り込み時に保存した外部形式の原本を取り出したい。

**得られるもの / Outcome**　指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~js
await extractOstfpInterchangeOriginal(source, limits, sourceId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3208) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

**使う場面 / When to use**　空いているSource Tickにデバイスのステップオートメーション点を追加したい。

**得られるもの / Outcome**　元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage one new normalized point at an unoccupied Source Tick in a saved device step lane.

~~~js
await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6744) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

**使う場面 / When to use**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの / Outcome**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect saved Render references before changing the default Audio Comp selection.

~~~js
await inspectCandidateAudioCompSelection(source, limits, groupId, compId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6514) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

**使う場面 / When to use**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの / Outcome**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Check a freeze draft's embedded render and expected frame count without playing or rewriting the project.

~~~js
await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)
~~~

**戻り値 / Returns** `Promise<DraftOstfpTrackFreezeInspection>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L149) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

**使う場面 / When to use**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの / Outcome**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect saved draft freeze records against declared Production inputs and an independently known Score digest.

~~~js
inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)
~~~

**戻り値 / Returns** `DraftTrackFreezeInspection`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L93) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [実際の呼び出し / Example](../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

**使う場面 / When to use**　正式版の6.0プロジェクトを、関連文書を含めて開きたい。

**得られるもの / Outcome**　Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Open an edition package for read-only inspection, including all supported companion forms.

~~~js
await inspectEditionOstfp(source, limits, externalAssets)
~~~

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3404) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

**使う場面 / When to use**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの / Outcome**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Open the M5 candidate package within the scoped companion contract.

~~~js
await inspectNativeOstfpCandidate(source, limits)
~~~

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3398) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

**使う場面 / When to use**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの / Outcome**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Open a draft-1 package and retain the exact outer and history member bytes.

~~~js
await inspectNativeOstfpDraft(source, limits)
~~~

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

**使う場面 / When to use**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの / Outcome**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without writing to disk.

~~~js
await inspectOstfp(source, limits)
~~~

**戻り値 / Returns** `Promise<OpenedOstfp>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3146) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し / Example](../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

**使う場面 / When to use**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの / Outcome**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

~~~js
await inspectOstfpAudioCompSelection(source, limits, groupId, compId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6521) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

**使う場面 / When to use**　読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。

**得られるもの / Outcome**　受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return the saved version combination and local binding targets of an inspected OSTFP.

~~~js
await inspectOstfpHostInventory(project)
~~~

**戻り値 / Returns** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

**使う場面 / When to use**　旧版プロジェクトを移行してよいか事前に調べたい。

**得られるもの / Outcome**　譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect migration input without changing any original package bytes or version.

~~~js
await inspectOstfpMigrationSource(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4871) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

**使う場面 / When to use**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの / Outcome**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Recognize the first two local records. Retain the input without extracting any members.

~~~js
inspectOstfpPrefix(source, maxByteLength)
~~~

**戻り値 / Returns** `OstfpPrefixInspection`

[宣言 / Source](../../../sdk/typescript/src/ostfp.ts#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

**使う場面 / When to use**　制作セッションのホスト拡張を扱えるアダプターへ渡したい。

**得られるもの / Outcome**　対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Read one opaque Production host extension without changing the package or its source bytes.

~~~js
await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6341) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

**使う場面 / When to use**　ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい。

**得られるもの / Outcome**　OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Inspect edit dependencies, optionally using authorized external bytes in an edition package.

~~~js
await inspectOstfpToolsEditScope(source, limits, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6309) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

**使う場面 / When to use**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの / Outcome**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Inspect package and companion review requirements before proposing a velocity edit.

~~~js
await inspectOstfpVelocityEditScope(source, limits, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6331) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

**使う場面 / When to use**　別途入手した音素材がプロジェクトの求めるファイルか確認したい。

**得られるもの / Outcome**　ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Check bytes supplied by a host after authorization, without fetching the URI.

~~~js
await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

**使う場面 / When to use**　既存プロジェクトにコード候補を反映した別のOSTFPを作りたい。

**得られるもの / Outcome**　OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return a new OSTFP 2.0 archive after checking a Harmony candidate and its original archive identity.

~~~js
await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6161) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

**使う場面 / When to use**　メロディー候補を既存プロジェクトのクリップに反映したい。

**得られるもの / Outcome**　元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return a new OSTFP 2.0 with Melody notes in one Clip and rebind routing-only Production.

~~~js
await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6174) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

**使う場面 / When to use**　3パートのフレーズを一度に既存プロジェクトへ反映したい。

**得られるもの / Outcome**　元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return one OSTFP 2.0 with three verified Phrase parts and rebind routing-only Production.

~~~js
await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6187) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L160)

## openProject

**使う場面 / When to use**　利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい。

**得られるもの / Outcome**　バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Open a standalone Score or an OSTFP by its bytes and declared edition.

~~~js
await openProject(source, limits)
~~~

**戻り値 / Returns** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3174) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L105)

## OstfpVelocityEditReviewError

**使う場面 / When to use**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの / Outcome**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

~~~js
OstfpVelocityEditReviewError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `new OstfpVelocityEditReviewError(reviews)` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6301) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## packageScore

**使う場面 / When to use**　手元の単体譜面をプロジェクト形式で渡したい。

**得られるもの / Outcome**　譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Create a three-member OSTFP from a standalone Score, preserving its original bytes.

~~~js
await packageScore(source, limits, projectId, title)
~~~

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3153) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

**使う場面 / When to use**　OSTFPを開く前に、利用できる操作と追加検証を知りたい。

**得られるもの / Outcome**　原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Assess opening and exact input retention. Opt in to a separately verified Score overview.

~~~js
await preflightEditionOstfp(source, limits, externalAssets, options)
~~~

**戻り値 / Returns** `Promise<EditionOstfpPreflight>`

[宣言 / Source](../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

**使う場面 / When to use**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの / Outcome**　追加操作のプレビューを得て、元の識別情報と照合できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview the package impact of inserting a missing Score subtitle.

~~~js
await previewOstfpScoreSubtitleAddition(source, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5966) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~js
await previewOstfpScoreSubtitleEdit(source, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5957) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview the package impact of deleting an existing Score subtitle.

~~~js
await previewOstfpScoreSubtitleRemoval(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5975) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Inventory the verified native digest bindings affected by a Score title edit.

~~~js
await previewOstfpScoreTitleEdit(source, title, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5948) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## readCoreSourceFramePositions

**使う場面 / When to use**　テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい。

**得られるもの / Outcome**　元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Map ordered Source Ticks to exact frames and nearest-even sample indices at a chosen sample rate.

~~~js
readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)
~~~

**戻り値 / Returns** `readonly CoreSourceFramePosition[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1569) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

**使う場面 / When to use**　WAVの開始位置からノート候補をスコア上の時刻に合わせたい。

**得られるもの / Outcome**　音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Map nondecreasing audio frame offsets from an explicit Source Tick through the written tempo map.

~~~js
readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)
~~~

**戻り値 / Returns** `readonly CoreSourceTickPosition[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1602) · [実際の呼び出し / Example](../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

**使う場面 / When to use**　パッケージから特定のScoreや付属文書を原本のまま取り出したい。

**得られるもの / Outcome**　宣言パスとダイジェストを照合した対象文書のバイト列を使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Read one uniquely declared Score or companion by its exact stored path and digest.

~~~js
await readOstfpDocumentBytes(source, limits, path)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4847) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-declared-ostfp-document) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

**使う場面 / When to use**　プロジェクトから指定したホスト拡張だけを外したい。

**得られるもの / Outcome**　一意に特定した拡張を取り除いたパッケージを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Remove a uniquely identified host extension from candidate Production.

~~~js
await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6880) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

**使う場面 / When to use**　デバイスのステップオートメーション点を1点削除したい。

**得られるもの / Outcome**　元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage removal of one point from a saved device step lane with at least two points.

~~~js
await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6752) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

**使う場面 / When to use**　保存済みの副題を取り除きたい。

**得られるもの / Outcome**　副題のフィールドを削除した出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~js
await removeOstfpScoreSubtitle(source, expected, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6062) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

**使う場面 / When to use**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの / Outcome**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Edit the candidate Manifest title and explicitly reissue its embedded evidence.

~~~js
await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3555) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

**使う場面 / When to use**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの / Outcome**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Replace one existing opaque payload in a candidate OSTFP without rebinding Score.

~~~js
await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6842) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~js
await replaceCandidateScoreTitle(source, limits, title)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3574) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

**使う場面 / When to use**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの / Outcome**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~js
await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3539) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

**使う場面 / When to use**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの / Outcome**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~js
await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3546) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~js
await replaceMinimalOstfpScoreTitle(source, expected, title, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6034) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

**使う場面 / When to use**　デバイスの保存済みステップオートメーションを1点編集したい。

**得られるもの / Outcome**　元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a normalized value change at an existing Source Tick in one saved device step lane.

~~~js
await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6736) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

**使う場面 / When to use**　既存のプラグインスロットに編集後の状態を保存したい。

**得られるもの / Outcome**　元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage replacement of one exclusively bound native plug-in state in OSTFP 2.0.

~~~js
await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6606) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

**使う場面 / When to use**　保存済みの副題を新しい表記に直したい。

**得られるもの / Outcome**　対象の副題を置き換えた出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~js
await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6048) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~js
await replaceOstfpScoreTitle(source, expected, title, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6041) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

**使う場面 / When to use**　コンプレッサーなどの検出入力に送る静的なゲインを保存したい。

**得られるもの / Outcome**　元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a static gain change on one saved Production sidechain connection.

~~~js
await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6679) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

**使う場面 / When to use**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの / Outcome**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set a candidate Score subtitle, or remove it by supplying null.

~~~js
await setCandidateScoreSubtitle(source, limits, subtitle)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3580) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

**使う場面 / When to use**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの / Outcome**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Set a draft Score subtitle, or remove it by supplying null.

~~~js
await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3586) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

**使う場面 / When to use**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの / Outcome**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage an externally rendered PCM WAVE as an explicit draft freeze. The host owns conditional persistence.

~~~js
await stageDraftTrackFreeze(source, limits, request, render, externalAssets)
~~~

**戻り値 / Returns** `Promise<DraftTrackFreezeStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L205) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

**使う場面 / When to use**　フリーズ中のトラックを新しいレンダー音声に切り替えたい。

**得られるもの / Outcome**　古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Replace one saved freeze with a new host render and retain the previous WAVE for existing references.

~~~js
await stageDraftTrackRerender(source, limits, request, render, externalAssets)
~~~

**戻り値 / Returns** `Promise<DraftTrackFreezeStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L213) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-an-existing-freeze-render) · [実際の呼び出し / Example](../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

**使う場面 / When to use**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの / Outcome**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage removal of one freeze record while retaining the render and all existing mixer settings.

~~~js
await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)
~~~

**戻り値 / Returns** `Promise<DraftTrackUnfreezeStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L311) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [実際の呼び出し / Example](../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

**使う場面 / When to use**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの / Outcome**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Validate all saved frozen tracks and clear their records in one candidate while retaining all render assets.

~~~js
await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)
~~~

**戻り値 / Returns** `Promise<DraftTrackUnfreezeAllStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L323) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [実際の呼び出し / Example](../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

**使う場面 / When to use**　繰り返す区間の一回だけ別のテイクを使うか、無音にしたい。

**得られるもの / Outcome**　指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a finite Visit override for an OSTFP with supported Production routing and companions.

~~~js
await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L149) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

**使う場面 / When to use**　束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい。

**得られるもの / Outcome**　編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a source-frame crop of a bound native Audio Region in a reviewed OSTFP.

~~~js
await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L126) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-a-native-audio-region-crop) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

**使う場面 / When to use**　束縛済みの音声リージョンを曲の別の位置に移したい。

**得られるもの / Outcome**　指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a timeline move of a bound native Audio Region in a reviewed OSTFP.

~~~js
await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L138) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-a-native-audio-region-move) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

**使う場面 / When to use**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの / Outcome**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~js
await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6858) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## validateCandidateAudioModel

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report Audio Model findings in a candidate OSTFP package.

~~~js
await validateCandidateAudioModel(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3490) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

**使う場面 / When to use**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの / Outcome**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

~~~js
await validateCandidateAudioTakeGroups(source, limits, maxChecks)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4931) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report Audio Model findings from the native package reader.

~~~js
await validateDraftAudioModel(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3485) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

**使う場面 / When to use**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの / Outcome**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Check a 6.0 OSTFP's bound members, Take Groups, Generation Context and Reproducibility graph.

~~~js
await validateEditionOstfp(source, limits, externalAssets)
~~~

**戻り値 / Returns** `Promise<EditionOstfpValidationReport>`

[宣言 / Source](../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

**使う場面 / When to use**　プロジェクトを開けない理由を段階別に利用者に示したい。

**得られるもの / Outcome**　ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

~~~js
await validateOstfp(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3292) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect the supported Audio Model semantics of a baseline OSTFP project.

~~~js
await validateOstfpAudioModel(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3495) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

**使う場面 / When to use**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの / Outcome**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

~~~js
await validateOstfpAudioTakeGroups(source, limits, maxChecks)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4926) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

**使う場面 / When to use**　内包Scoreの資源宣言で不正な行を見つけたい。

**得られるもの / Outcome**　対象のメンバーと診断の位置から、直すべき宣言をたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Report resource structure findings at the actual Manifest Score member path.

~~~js
await validateOstfpCoreResourceStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3257) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

**使う場面 / When to use**　素材一覧と資源束縛を読み込む前に記述ミスを確認したい。

**得られるもの / Outcome**　Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Report Manifest asset and binding structure without resolving the declarations.

~~~js
await validateOstfpManifestAssetStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3227) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

**使う場面 / When to use**　Manifest自体の記述を検査したい。

**得られるもの / Outcome**　Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

~~~js
await validateOstfpManifestStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3234) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

**使う場面 / When to use**　譜面やDSP文書の資源行をまとめて点検したい。

**得られるもの / Outcome**　対応する文書の資源構造について、文書ごとの問題箇所を取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Report baseline Score and supported companion resource structure findings.

~~~js
await validateOstfpResourceStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3265) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

**使う場面 / When to use**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの / Outcome**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

~~~js
await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6384) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

**使う場面 / When to use**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの / Outcome**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

~~~js
await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6395) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

**使う場面 / When to use**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの / Outcome**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

~~~js
await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6128) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

**使う場面 / When to use**　素材を含む.ostfpプロジェクトのノートを分割して保存したい。

**得られるもの / Outcome**　対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../music/note-split.svg)

800〜1040 tickの1音が、800〜900と920〜1040の2音になります。間の20 tickは休符です。図は単体Coreへの書き込み例です。 One held note becomes two notes at the same pitch with a 20-tick rest.

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

~~~js
await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6200) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

**使う場面 / When to use**　.ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。

**得られるもの / Outcome**　選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../music/velocity.svg)

1音目は60から70へ、強さが未指定の2音目には50を設定。選択外の音は55のままです。図は単体Coreへの書き込み例です。 Only the selected velocities change, including one previously unset value.

Write direct Score Note velocity changes with optional routing-only Production.

~~~js
await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6076) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

**使う場面 / When to use**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの / Outcome**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

~~~js
await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6146) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

~~~js
await writeOstfpVelocityBatch(source, expected, limits, edits, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6113) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
