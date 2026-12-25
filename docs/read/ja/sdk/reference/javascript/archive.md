<a id="javascript--open-packages-and-resolve-resources"></a>
# JavaScript · プロジェクトを開き、宣言・素材・参照をたどる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/archive.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/javascript/archive.md)



プロジェクトを開き、宣言・素材・参照をたどる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [addCandidateProductionHostExtension](#addcandidateproductionhostextension) | 既存の制作セッションにホストの拡張設定を新規保存したい。 | 対応するProduction文書に拡張を追加したパッケージを得られる。 |
| [addOstfpScoreSubtitle](#addostfpscoresubtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [appendCandidateHistorySnapshotAndReissueEvidence](#appendcandidatehistorysnapshotandreissueevidence) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [assessOstfpNativeRestore](#assessostfpnativerestore) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [attachDraftPackageEvidence](#attachdraftpackageevidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [bindOstfpProductionWave](#bindostfpproductionwave) | パッケージに未束縛の元のWAVを再び利用できるようにしたい | 元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。 |
| [clearOstfpAudioVisitCompSelection](#clearostfpaudiovisitcompselection) | 指定したVisitをTake Groupの既定のCompに戻したい | Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。 |
| [extractOstfpInterchangeOriginal](#extractostfpinterchangeoriginal) | 取り込み時に保存した外部形式の原本を取り出したい。 | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [insertOstfpDeviceAutomationPoint](#insertostfpdeviceautomationpoint) | 空いているSource Tickにデバイスのステップオートメーション点を追加したい。 | 元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。 |
| [inspectCandidateAudioCompSelection](#inspectcandidateaudiocompselection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspectDraftOstfpTrackFreezes](#inspectdraftostfptrackfreezes) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [inspectDraftTrackFreezes](#inspectdrafttrackfreezes) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [inspectEditionOstfp](#inspecteditionostfp) | 正式版の6.0プロジェクトを、関連文書を含めて開きたい。 | Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。 |
| [inspectNativeOstfpCandidate](#inspectnativeostfpcandidate) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspectNativeOstfpDraft](#inspectnativeostfpdraft) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspectOstfp](#inspectostfp) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [inspectOstfpAudioCompSelection](#inspectostfpaudiocompselection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspectOstfpHostInventory](#inspectostfphostinventory) | 読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。 | 受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。 |
| [inspectOstfpMigrationSource](#inspectostfpmigrationsource) | 旧版プロジェクトを移行してよいか事前に調べたい。 | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [inspectOstfpPrefix](#inspectostfpprefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspectOstfpProductionHostExtension](#inspectostfpproductionhostextension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [inspectOstfpToolsEditScope](#inspectostfptoolseditscope) | ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい | OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。 |
| [inspectOstfpVelocityEditScope](#inspectostfpvelocityeditscope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [inspectSuppliedOstfpExternalAsset](#inspectsuppliedostfpexternalasset) | 別途入手した音素材がプロジェクトの求めるファイルか確認したい。 | ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。 |
| [materializeOstfpHarmonyCandidate](#materializeostfpharmonycandidate) | 既存プロジェクトにコード候補を反映した別のOSTFPを作りたい | OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。 |
| [materializeOstfpMelodyCandidate](#materializeostfpmelodycandidate) | メロディー候補を既存プロジェクトのクリップに反映したい | 元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materializeOstfpPhraseCandidate](#materializeostfpphrasecandidate) | 3パートのフレーズを一度に既存プロジェクトへ反映したい | 元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [openProject](#openproject) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [packageScore](#packagescore) | 手元の単体譜面をプロジェクト形式で渡したい。 | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [preflightEditionOstfp](#preflighteditionostfp) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [readCoreSourceFramePositions](#readcoresourceframepositions) | テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい | 元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。 |
| [readCoreSourceTickPositions](#readcoresourcetickpositions) | WAVの開始位置からノート候補をスコア上の時刻に合わせたい | 音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。 |
| [readOstfpDocumentBytes](#readostfpdocumentbytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい。 | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [removeCandidateProductionHostExtension](#removecandidateproductionhostextension) | プロジェクトから指定したホスト拡張だけを外したい。 | 一意に特定した拡張を取り除いたパッケージを得られる。 |
| [removeOstfpDeviceAutomationPoint](#removeostfpdeviceautomationpoint) | デバイスのステップオートメーション点を1点削除したい。 | 元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。 |
| [removeOstfpScoreSubtitle](#removeostfpscoresubtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [replaceCandidatePackageTitleAndReissueEvidence](#replacecandidatepackagetitleandreissueevidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replaceCandidateProductionHostExtension](#replacecandidateproductionhostextension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [replaceCandidateScoreTitle](#replacecandidatescoretitle) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceDraftPackageTitleAndReissueEvidence](#replacedraftpackagetitleandreissueevidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replaceDraftScoreTitleAndReissueEvidence](#replacedraftscoretitleandreissueevidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [replaceMinimalOstfpScoreTitle](#replaceminimalostfpscoretitle) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceOstfpDeviceAutomationPoint](#replaceostfpdeviceautomationpoint) | デバイスの保存済みステップオートメーションを1点編集したい。 | 元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。 |
| [replaceOstfpPluginState](#replaceostfppluginstate) | 既存のプラグインスロットに編集後の状態を保存したい。 | 元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。 |
| [replaceOstfpScoreSubtitle](#replaceostfpscoresubtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replaceOstfpScoreTitle](#replaceostfpscoretitle) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replaceOstfpSidechainGain](#replaceostfpsidechaingain) | コンプレッサーなどの検出入力に送る静的なゲインを保存したい | 元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。 |
| [setCandidateScoreSubtitle](#setcandidatescoresubtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい。 | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [setDraftScoreSubtitleAndReissueEvidence](#setdraftscoresubtitleandreissueevidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [stageDraftTrackFreeze](#stagedrafttrackfreeze) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [stageDraftTrackRerender](#stagedrafttrackrerender) | フリーズ中のトラックを新しいレンダー音声に切り替えたい | 古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。 |
| [stageDraftTrackUnfreeze](#stagedrafttrackunfreeze) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [stageDraftTrackUnfreezeAll](#stagedrafttrackunfreezeall) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [stageOstfpAudioVisitCompSelection](#stageostfpaudiovisitcompselection) | 繰り返す区間の一回だけ別のテイクを使うか、無音にしたい | 指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。 |
| [stageOstfpNativeAudioRegionCrop](#stageostfpnativeaudioregioncrop) | 束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい | 編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。 |
| [stageOstfpNativeAudioRegionMove](#stageostfpnativeaudioregionmove) | 束縛済みの音声リージョンを曲の別の位置に移したい | 指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。 |
| [transferReviewedProductionHostExtension](#transferreviewedproductionhostextension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [validateCandidateAudioModel](#validatecandidateaudiomodel) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validateCandidateAudioTakeGroups](#validatecandidateaudiotakegroups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validateDraftAudioModel](#validatedraftaudiomodel) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validateEditionOstfp](#validateeditionostfp) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [validateOstfp](#validateostfp) | プロジェクトを開けない理由を段階別に利用者に示したい。 | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [validateOstfpAudioModel](#validateostfpaudiomodel) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validateOstfpAudioTakeGroups](#validateostfpaudiotakegroups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validateOstfpCoreResourceStructure](#validateostfpcoreresourcestructure) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [validateOstfpManifestAssetStructure](#validateostfpmanifestassetstructure) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい。 | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [validateOstfpManifestStructure](#validateostfpmanifeststructure) | Manifest自体の記述を検査したい。 | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [validateOstfpResourceStructure](#validateostfpresourcestructure) | 譜面やDSP文書の資源行をまとめて点検したい。 | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [writeCandidateAudioCompSelection](#writecandidateaudiocompselection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [writeOstfpAudioCompSelection](#writeostfpaudiocompselection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [writeOstfpCompOutputVelocities](#writeostfpcompoutputvelocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [writeOstfpNoteSplits](#writeostfpnotesplits) | 素材を含む.ostfpプロジェクトのノートを分割して保存したい。 | 対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。 |
| [writeOstfpNoteVelocities](#writeostfpnotevelocities) | .ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。 | 選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。 |
| [writeOstfpScaleAdditions](#writeostfpscaleadditions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [writeOstfpVelocityBatch](#writeostfpvelocitybatch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## addCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#addcandidateproductionhostextension)

**使う場面**　既存の制作セッションにホストの拡張設定を新規保存したい。

**得られるもの**　対応するProduction文書に拡張を追加したパッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

新しいホスト拡張子を既存のプロダクションメンバーに追加します。

~~~js
await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6850) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#addostfpscoresubtitle)

**使う場面**　副題が未設定の譜面に副題を付けたい。

**得られるもの**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

欠けているスコアサブタイトルを追加し、サポートされている OSTFP パートナーをリバンドします。

~~~js
await addOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6055) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**使う場面**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

候補者チェックポイントを追加し、影響を受けた証拠を明示的に再確認する。

~~~js
await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)
~~~

**戻り値** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3564) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[EN](../../../../en/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [ES](../../../../es/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#assessostfpnativerestore)

**使う場面**　別ホストでプラグインの保存状態を復元する前に条件を調べたい。

**得られるもの**　元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

ホストが観測したレンダラーを、有効な保存済みデバイスと照合済みのアーカイブに結び付けます。

~~~js
await assessOstfpNativeRestore(project, request)
~~~

**戻り値** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[宣言](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [操作の契約](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [実際の呼び出し](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#attachdraftpackageevidence)

**使う場面**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

著作および ZIP アイデンティティを結びつけることなく、アクティブなプロジェクト証明書を追加します。

~~~js
await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3519) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#audiomodelplaybackerror)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~js
AudioModelPlaybackError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new AudioModelPlaybackError(reason, renderId, editPlanId, sourceTick, interval)` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L5750) · [操作の契約](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[EN](../../../../en/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [ES](../../../../es/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#bindostfpproductionwave)

**使う場面**　パッケージに未束縛の元のWAVを再び利用できるようにしたい。

**得られるもの**　元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

未束縛のProduction音声素材に対し、元のPCM WAVEを照合して保存候補を作ります。

~~~js
await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [操作の契約](../../API_REFERENCE.md#bind-the-original-production-wav) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection)

**使う場面**　指定したVisitをTake Groupの既定のCompに戻したい。

**得られるもの**　Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

有限Visitの指定を解除し、Take Groupに保存された選択で再生する。

~~~js
await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [操作の契約](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## extractOstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal)

**使う場面**　取り込み時に保存した外部形式の原本を取り出したい。

**得られるもの**　指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

バイトを変換せずに、明確に保存されたオリジナルを抽出します。

~~~js
await extractOstfpInterchangeOriginal(source, limits, sourceId)
~~~

**戻り値** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3208) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint)

**使う場面**　空いているSource Tickにデバイスのステップオートメーション点を追加したい。

**得られるもの**　元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みのデバイス用ステップレーンの空いているSource Tickに、正規化値の点を一つ追加する準備を行う。

~~~js
await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6744) · [操作の契約](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

デフォルトオーディオコンピュータの選択を変更する前に保存されたレンダー参照をチェックします。

~~~js
await inspectCandidateAudioCompSelection(source, limits, groupId, compId)
~~~

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6514) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes)

**使う場面**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

プロジェクトを再生・書き換えせず、フリーズ草案内のレンダーと期待フレーム数を照合します。

~~~js
await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)
~~~

**戻り値** `Promise<DraftOstfpTrackFreezeInspection>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [操作の契約](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes)

**使う場面**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存済みの草案フリーズ記録を、宣言されたProductionの入力と別途確認したスコアのダイジェストに照合します。

~~~js
inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)
~~~

**戻り値** `DraftTrackFreezeInspection`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [操作の契約](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#inspecteditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspecteditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspecteditionostfp)

**使う場面**　正式版の6.0プロジェクトを、関連文書を含めて開きたい。

**得られるもの**　Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

読書のみ検査のためのエディションパッケージを開く、サポートされているすべての同伴フォームを含む。

~~~js
await inspectEditionOstfp(source, limits, externalAssets)
~~~

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3404) · [操作の契約](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate)

**使う場面**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

M5候補パッケージを開設し、同伴契約の範囲内で開設します。

~~~js
await inspectNativeOstfpCandidate(source, limits)
~~~

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3398) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectnativeostfpdraft)

**使う場面**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクト1パッケージを開いて、正確な外部および歴史のメンバーバイトを保存します。

~~~js
await inspectNativeOstfpDraft(source, limits)
~~~

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3392) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfp)

**使う場面**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ディスクに書き込まない限りマニフェスト 1.4.0 / スコア 5.4.0 パッケージをチェックします。

~~~js
await inspectOstfp(source, limits)
~~~

**戻り値** `Promise<OpenedOstfp>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3146) · [操作の契約](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存する前に固定 OSTFP 1.4.0 Audio Comp 選択をチェックします。

~~~js
await inspectOstfpAudioCompSelection(source, limits, groupId, compId)
~~~

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6521) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfphostinventory)

**使う場面**　読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。

**得られるもの**　受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

保存されたバージョン組み合わせと検証された OSTFP のローカルバージョンターゲットを返します。

~~~js
await inspectOstfpHostInventory(project)
~~~

**戻り値** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[宣言](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpmigrationsource)

**使う場面**　旧版プロジェクトを移行してよいか事前に調べたい。

**得られるもの**　譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

オリジナルのパッケージバイトやバージョンを変更せずに移行入力をチェックします。

~~~js
await inspectOstfpMigrationSource(source, limits)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4871) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpprefix)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

最初の2つの地元記録を認識する。メンバーを引き出すことなく入力を維持します。

~~~js
inspectOstfpPrefix(source, maxByteLength)
~~~

**戻り値** `OstfpPrefixInspection`

[宣言](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension)

**使う場面**　制作セッションのホスト拡張を扱えるアダプターへ渡したい。

**得られるもの**　対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

パッケージまたはそのソースバイトを変更せずに1つのオープン生産ホスト拡張子を読む。

~~~js
await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)
~~~

**戻り値** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6341) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfptoolseditscope)

**使う場面**　ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい。

**得られるもの**　OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

編集の依存関係を検査します。規格版パッケージでは、許可された外部素材のバイト列を指定できます。

~~~js
await inspectOstfpToolsEditScope(source, limits, options)
~~~

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6309) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

スピード編集を提案する前に、パッケージと同僚のレビュー要件をチェックします。

~~~js
await inspectOstfpVelocityEditScope(source, limits, options)
~~~

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6331) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset)

**使う場面**　別途入手した音素材がプロジェクトの求めるファイルか確認したい。

**得られるもの**　ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

承認後、ホストが提供するチェックバイトは、URIを押し付けることなく。

~~~js
await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)
~~~

**戻り値** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[宣言](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate)

**使う場面**　既存プロジェクトにコード候補を反映した別のOSTFPを作りたい。

**得られるもの**　OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

和声候補と元のZIPの同一性を照合し、新しいOSTFP 2.0を返します。

~~~js
await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6161) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate)

**使う場面**　メロディー候補を既存プロジェクトのクリップに反映したい。

**得られるもの**　元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

1つのクリップにメロディーを追加し、ミキサー経路だけのProductionの参照を結び直した別のOSTFP 2.0を返します。

~~~js
await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6174) · [操作の契約](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate)

**使う場面**　3パートのフレーズを一度に既存プロジェクトへ反映したい。

**得られるもの**　元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

検証済みの3パートを含むOSTFP 2.0を返し、ルーティングのみのProductionの参照を更新します。

~~~js
await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6187) · [操作の契約](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L160)

## openProject

[EN](../../../../en/sdk/reference/javascript/archive.md#openproject) · [ES](../../../../es/sdk/reference/javascript/archive.md#openproject) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#openproject)

**使う場面**　利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい。

**得られるもの**　バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

バイトと宣言されたエディションで独自のスコアまたはSTFPを開きます。

~~~js
await openProject(source, limits)
~~~

**戻り値** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3174) · [操作の契約](../../API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~js
OstfpVelocityEditReviewError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new OstfpVelocityEditReviewError(reviews)` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L6301) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## packageScore

[EN](../../../../en/sdk/reference/javascript/archive.md#packagescore) · [ES](../../../../es/sdk/reference/javascript/archive.md#packagescore) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#packagescore)

**使う場面**　手元の単体譜面をプロジェクト形式で渡したい。

**得られるもの**　譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

独自のスコアから3メンバーのOSTFPを作成し、元のバイトを保存します。

~~~js
await packageScore(source, limits, projectId, title)
~~~

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3153) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#preflighteditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#preflighteditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#preflighteditionostfp)

**使う場面**　OSTFPを開く前に、利用できる操作と追加検証を知りたい。

**得られるもの**　原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

開封可否と原本をバイト単位で保持できるかを確認します。オプションで照合済みスコアの概要も取得できます。

~~~js
await preflightEditionOstfp(source, limits, externalAssets, options)
~~~

**戻り値** `Promise<EditionOstfpPreflight>`

[宣言](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition)

**使う場面**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの**　追加操作のプレビューを得て、元の識別情報と照合できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

欠けているスコアサブタイトルを入力するパッケージの影響を予測します。

~~~js
await previewOstfpScoreSubtitleAddition(source, subtitle, limits)
~~~

**戻り値** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5966) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit)

**使う場面**　既存の副題の変更を確定前に見たい。

**得られるもの**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

インベントリーは既存のスコアサブタイトルの置き換えによって影響される結合を消化します。

~~~js
await previewOstfpScoreSubtitleEdit(source, subtitle, limits)
~~~

**戻り値** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5957) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval)

**使う場面**　副題の有無を変える際に変更を事前確認したい。

**得られるもの**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを削除するパッケージの影響を予測します。

~~~js
await previewOstfpScoreSubtitleRemoval(source, limits)
~~~

**戻り値** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5975) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoretitleedit)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアタイトル編集によって影響された検証された先住民の消化結合を記録します。

~~~js
await previewOstfpScoreTitleEdit(source, title, limits)
~~~

**戻り値** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5948) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## readCoreSourceFramePositions

[EN](../../../../en/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [ES](../../../../es/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readcoresourceframepositions)

**使う場面**　テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい。

**得られるもの**　元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

指定したサンプルレートで昇順のSource Tickを正確なフレーム分数と最も近いサンプル位置に変換します。ちょうど半フレームなら偶数側を選びます。

~~~js
readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)
~~~

**戻り値** `readonly CoreSourceFramePosition[]`

[宣言](../../../../../../sdk/typescript/src/package.ts#L1569) · [操作の契約](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[EN](../../../../en/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [ES](../../../../es/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readcoresourcetickpositions)

**使う場面**　WAVの開始位置からノート候補をスコア上の時刻に合わせたい。

**得られるもの**　音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

指定したSource Tickを起点に、昇順の音声フレーム位置を記述されたテンポマップに沿って変換します。

~~~js
readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)
~~~

**戻り値** `readonly CoreSourceTickPosition[]`

[宣言](../../../../../../sdk/typescript/src/package.ts#L1602) · [実際の呼び出し](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[EN](../../../../en/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [ES](../../../../es/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readostfpdocumentbytes)

**使う場面**　パッケージから特定のScoreや付属文書を原本のまま取り出したい。

**得られるもの**　宣言パスとダイジェストを照合した対象文書のバイト列を使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

独特に宣言されたスコアまたは同伴を読み、その正確に保存された道と消化によって読む。

~~~js
await readOstfpDocumentBytes(source, limits, path)
~~~

**戻り値** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4847) · [操作の契約](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removecandidateproductionhostextension)

**使う場面**　プロジェクトから指定したホスト拡張だけを外したい。

**得られるもの**　一意に特定した拡張を取り除いたパッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

候補生産からユニークに特定されたホスト拡張子を削除します。

~~~js
await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6880) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint)

**使う場面**　デバイスのステップオートメーション点を1点削除したい。

**得られるもの**　元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

点が二つ以上ある保存済みデバイス用ステップレーンから、一点を削除する準備を行う。

~~~js
await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6752) · [操作の契約](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removeostfpscoresubtitle)

**使う場面**　保存済みの副題を取り除きたい。

**得られるもの**　副題のフィールドを削除した出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを削除し、サポートされた OSTFP パートナーをリバンドします。

~~~js
await removeOstfpScoreSubtitle(source, expected, limits)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6062) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence)

**使う場面**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

候補者マニフェストのタイトルを編集し、明示的にその内蔵証拠を再現します。

~~~js
await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3555) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension)

**使う場面**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

OSTFP 候補者の既存の無形の支払い負荷を、スコアを再結びつけることなく置き換える。

~~~js
await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6842) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidatescoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スコアのタイトルを、スコアされたメタデータの再書き契約の範囲内で候補者 OSTFP に編集します。

~~~js
await replaceCandidateScoreTitle(source, limits, title)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3574) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence)

**使う場面**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

マニフェストのタイトルを編集し、あらゆる内蔵証拠を明確に再編します。

~~~js
await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3539) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence)

**使う場面**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

スコアのタイトルを編集し、許可された同伴を返し、証拠を再確認します。

~~~js
await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3546) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

新しい最低OSTFPを生成し、スコアタイトルが変更され、マニフェストの消化に合致します。

~~~js
await replaceMinimalOstfpScoreTitle(source, expected, title, limits)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6034) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint)

**使う場面**　デバイスの保存済みステップオートメーションを1点編集したい。

**得られるもの**　元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みのデバイス用ステップレーンで、既存のSource Tickにある正規化値の変更を準備する。

~~~js
await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6736) · [操作の契約](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfppluginstate)

**使う場面**　既存のプラグインスロットに編集後の状態を保存したい。

**得られるもの**　元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

OSTFP 2.0で一つのスロットに専用で結び付いたネイティブプラグイン状態を差し替える準備を行う。

~~~js
await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6606) · [操作の契約](../../API_REFERENCE.md#replace-saved-plug-in-state) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle)

**使う場面**　保存済みの副題を新しい表記に直したい。

**得られるもの**　対象の副題を置き換えた出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを置き換え、サポートされている OSTFP パートナーをリバンクします。

~~~js
await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6048) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpscoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

OSTFPでスコアタイトルを置き換え、すべての宣言された地元の資産と関連を保有します。

~~~js
await replaceOstfpScoreTitle(source, expected, title, limits)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6041) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpsidechaingain)

**使う場面**　コンプレッサーなどの検出入力に送る静的なゲインを保存したい。

**得られるもの**　元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みの Production のサイドチェーン接続の静的ゲインを変更する候補を作ります。

~~~js
await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6679) · [操作の契約](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#setcandidatescoresubtitle)

**使う場面**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補者 スコア サブタイトルを設定するか、ゼロを提供することによって削除します。

~~~js
await setCandidateScoreSubtitle(source, limits, subtitle)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3580) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence)

**使う場面**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

スコア サブタイトルを設定するか、ゼロを提供することによって削除します。

~~~js
await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3586) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackfreeze)

**使う場面**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

外部でレンダーしたPCM WAVEを明示的なフリーズ草案として準備します。条件付き保存はホストが管理します。

~~~js
await stageDraftTrackFreeze(source, limits, request, render, externalAssets)
~~~

**戻り値** `Promise<DraftTrackFreezeStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [操作の契約](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackrerender)

**使う場面**　フリーズ中のトラックを新しいレンダー音声に切り替えたい。

**得られるもの**　古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みフリーズをホストの新しいレンダーに差し替え、既存の参照向けに以前のWAVEを保持します。

~~~js
await stageDraftTrackRerender(source, limits, request, render, externalAssets)
~~~

**戻り値** `Promise<DraftTrackFreezeStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [操作の契約](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze)

**使う場面**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

レンダーと既存のミキサー設定すべてを保持して、フリーズ記録1件の解除を準備します。

~~~js
await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)
~~~

**戻り値** `Promise<DraftTrackUnfreezeStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [操作の契約](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [実際の呼び出し](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall)

**使う場面**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みの全フリーズトラックを検証し、レンダー素材をすべて保持した一つの解除候補を作ります。

~~~js
await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)
~~~

**戻り値** `Promise<DraftTrackUnfreezeAllStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [操作の契約](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection)

**使う場面**　繰り返す区間の一回だけ別のテイクを使うか、無音にしたい。

**得られるもの**　指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

対応するProductionルーティングと付随文書を含むOSTFPで、有限Visitの選択候補を作る。

~~~js
await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [操作の契約](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop)

**使う場面**　束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい。

**得られるもの**　編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

確認済みOSTFPで、束縛済みネイティブAudio Regionの素材フレーム範囲の変更を準備します。

~~~js
await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [操作の契約](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove)

**使う場面**　束縛済みの音声リージョンを曲の別の位置に移したい。

**得られるもの**　指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

確認済みOSTFPで、束縛済みネイティブAudio Regionをタイムライン上で移動する候補を作ります。

~~~js
await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [操作の契約](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension)

**使う場面**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

固定 OSTFP 1.4 ソースからホストレビューされた支払い負担を候補者に適用します。

~~~js
await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6858) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## validateCandidateAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatecandidateaudiomodel)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

候補者 OSTFP パッケージでオーディオ モデルの発見を報告します。

~~~js
await validateCandidateAudioModel(source, limits)
~~~

**戻り値** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3490) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[EN](../../../../en/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups)

**使う場面**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

報告書は、プロデュースオーディオ・テイク・グループの候補者OSTFPパッケージの選択診断を保存しました。

~~~js
await validateCandidateAudioTakeGroups(source, limits, maxChecks)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4931) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatedraftaudiomodel)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

オーディオモデルの発見を、先住民のパッケージリーダーから報告します。

~~~js
await validateDraftAudioModel(source, limits)
~~~

**戻り値** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3485) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#validateeditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateeditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateeditionostfp)

**使う場面**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

6.0 OSTFPの同梱メンバー、Take Group、Generation Context、Reproducibilityの参照関係を検査します。

~~~js
await validateEditionOstfp(source, limits, externalAssets)
~~~

**戻り値** `Promise<EditionOstfpValidationReport>`

[宣言](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfp)

**使う場面**　プロジェクトを開けない理由を段階別に利用者に示したい。

**得られるもの**　ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

限られたベースラインパッケージチェックを実行し、ステージが失敗したときに捕獲されたバイトを保持します。

~~~js
await validateOstfp(source, limits)
~~~

**戻り値** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3292) · [操作の契約](../../API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpaudiomodel)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

OSTFP プロジェクトの基礎線のサポートされたオーディオモデルセマンティックを検証します。

~~~js
await validateOstfpAudioModel(source, limits)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3495) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups)

**使う場面**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

報告書は、OSTFPパッケージのためのプロダクションオーディオ・テイク・グループ選択診断を保存しました。

~~~js
await validateOstfpAudioTakeGroups(source, limits, maxChecks)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4926) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure)

**使う場面**　内包Scoreの資源宣言で不正な行を見つけたい。

**得られるもの**　対象のメンバーと診断の位置から、直すべき宣言をたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

現実のマニフェストスコアメンバーコースにおけるリソース構造の発見を報告します。

~~~js
await validateOstfpCoreResourceStructure(source, limits)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3257) · [操作の契約](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure)

**使う場面**　素材一覧と資源束縛を読み込む前に記述ミスを確認したい。

**得られるもの**　Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

報告は、宣言を解決せずに、資産と結びつき構造を明らかにします。

~~~js
await validateOstfpManifestAssetStructure(source, limits)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3227) · [操作の契約](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpmanifeststructure)

**使う場面**　Manifest自体の記述を検査したい。

**得られるもの**　Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

メンバーまたはリソース解像度の前にマニフェスト 1.4.0 構造を制限したレポート。

~~~js
await validateOstfpManifestStructure(source, limits)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3234) · [操作の契約](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpresourcestructure)

**使う場面**　譜面やDSP文書の資源行をまとめて点検したい。

**得られるもの**　対応する文書の資源構造について、文書ごとの問題箇所を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ベースラインスコアとサポートされた同伴資源構造の発見を報告します。

~~~js
await validateOstfpResourceStructure(source, limits)
~~~

**戻り値** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3265) · [操作の契約](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writecandidateaudiocompselection)

**使う場面**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

既存の Audio Comps の間で保存された選択を候補 OSTFP で変更します。

~~~js
await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6384) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpaudiocompselection)

**使う場面**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存された選択を変更し、OSTFP 1.4.0 と Core 5.4.0 を保持します。

~~~js
await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6395) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities)

**使う場面**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

OSTFPの速度編集を、いわゆる Comp の出力ノートに制限するように準備します。

~~~js
await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6128) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpnotesplits)

**使う場面**　素材を含む.ostfpプロジェクトのノートを分割して保存したい。

**得られるもの**　対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../../../../../images/api/ja/note-split.svg)

単体Coreで800～1040 tickの音を、同じ高さの800～900 tickと920～1040 tickの2音に分けます。間の20 tickは休符です。

OSTFP 1.4 パッケージに分割されたノートをオプションルーティングのみで準備します。

~~~js
await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6200) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpnotevelocities)

**使う場面**　.ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。

**得られるもの**　選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../../../../../images/api/ja/velocity.svg)

単体Coreで1音目のベロシティを60から70に変え、未指定だった2音目には50を設定します。選択外の音は55のままです。

直接スコアノート速度の変更を書き、オプションルーティングのみで作成します。

~~~js
await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6076) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpscaleadditions)

**使う場面**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

OSTFP 1.4 スコアにスケールを追加するオプションルーティングのみの生産。

~~~js
await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6146) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpvelocitybatch)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

1 つのベースラインまたは候補 OSTFP 出力を複数の直接クリップ編集に準備します。

~~~js
await writeOstfpVelocityBatch(source, expected, limits, edits, options)
~~~

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6113) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
