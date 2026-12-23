# TypeScript · Open packages and resolve resources

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/archive.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/archive.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/archive.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/archive.md)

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
| [CoreSourceFramePosition](#coresourceframeposition) | 音声のイベントが半フレームの前後どちらに置かれたか知りたい | Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。 |
| [CoreSourceTickPosition](#coresourcetickposition) | 音声イベントがスコアのどのTickの間にあるか確認したい | 音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。 |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftScoreMetadataEditOptions](#draftscoremetadataeditoptions) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeRequest](#drafttrackfreezerequest) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [EditionOstfpPreflight](#editionostfppreflight) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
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
| [OpenedOstfp](#openedostfp) | 読み込んだプロジェクトから音声フレームやサイドチェーンを調べたい | 原本と参照を保持し、読込結果から音声フレームの対応とサイドチェーン経路を調べられる。 |
| [openProject](#openproject) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAutomationValue](#ostfpautomationvalue) | 再生カーソルの位置でどのパラメーター値を使うか表示したい | レーン、制御先、値の出典と評価値を対応付けて扱える。 |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | fitリージョンの再生位置を波形のカーソルに対応付けたい | 元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。 |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpInspection](#ostfpinspection) | プロジェクト内の譜面と素材をたどりたい | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [OstfpLimits](#ostfplimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | 演奏時に手動指定や起動順などの条件でテイクを選びたい | ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。 |
| [OstfpLiveAudioOptions](#ostfpliveaudiooptions) | 演奏時に手動指定や起動順などの条件でテイクを選びたい | ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。 |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryState](#ostfpmidientrystate) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | 保存したリージョンを元の素材と正確な時刻に配置したい | 参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。 |
| [OstfpNativePhase](#ostfpnativephase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpNativeRestoreRequest](#ostfpnativerestorerequest) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | 反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい | Visitと区間を特定し、丸めていないSource Tickを得られる。 |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | ミキサーのエフェクト列を保存時の順番と状態で表示したい | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpProductionRoute](#ostfpproductionroute) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | 保存済みのサイドチェーンの信号源とゲイン・パンを取得したい | 接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。 |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | グラフや付属文書から指した素材が使えない理由を調べたい | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | グラフや付属文書から指した素材が使えない理由を調べたい | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | 既存の副題の変更を確定前に見たい | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpSoloInspection](#ostfpsoloinspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [packageScore](#packagescore) | 手元の単体譜面をプロジェクト形式で渡したい | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [preflightEditionOstfp](#preflighteditionostfp) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | 副題を持たない曲に副題を追加する前に変更案を確認したい | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | 既存の副題の変更を確定前に見たい | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | 副題の有無を変える際に変更を事前確認したい | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | WAV束縛の前に確認済みプロジェクトを履歴へ保存したい | 保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。 |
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
| [UnboundOstfpResource](#unboundostfpresource) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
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

~~~typescript
addCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6850) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

**使う場面 / When to use**　副題が未設定の譜面に副題を付けたい。

**得られるもの / Outcome**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~typescript
addOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await addOstfpScoreSubtitle(source, expected, subtitle, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6055) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

**使う場面 / When to use**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの / Outcome**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~typescript
appendCandidateHistorySnapshotAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3564) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

**使う場面 / When to use**　別ホストでプラグインの保存状態を復元する前に条件を調べたい。

**得られるもの / Outcome**　元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Bind a host's renderer observation to an active saved device and an exact archive.

~~~typescript
assessOstfpNativeRestore(project: OstfpInspection<CoreReadVersion>, request: OstfpNativeRestoreRequest): Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...
~~~

**呼び出し方 / Call** `await assessOstfpNativeRestore(project, request)`

**戻り値 / Returns** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[宣言 / Source](../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#assess-native-restoration-before-applying-state) · [実際の呼び出し / Example](../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

**使う場面 / When to use**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Author and attach an active draft evidence document without binding its own ZIP identity.

~~~typescript
attachDraftPackageEvidence(source: Uint8Array, limits: OstfpLimits, role: PackageEvidenceRole, id: string, path: string, maxDocumentBytes: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3519) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
AudioModelPlaybackError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(readonly reason: "selection-conflict" \| "unresolved-plan" \| "participant-mute-automation", readonly renderId: string, readonly editPlanId: string, readonly sourceTick: number, readonly interval?: Readonly<{ planId: string; visitId: string; startTick: number; endTick: number }>): AudioModelPlaybackError` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5750) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

**使う場面 / When to use**　パッケージに未束縛の元のWAVを再び利用できるようにしたい。

**得られるもの / Outcome**　元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a verified original PCM WAVE for an unbound Production audio source.

~~~typescript
bindOstfpProductionWave(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, resourceId: string, assetId: string, memberPath: string, wav: Uint8Array, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L66) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#bind-the-original-production-wav) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

**使う場面 / When to use**　指定したVisitをTake Groupの既定のCompに戻したい。

**得られるもの / Outcome**　Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Remove a finite Visit override so playback uses the saved Take Group selection.

~~~typescript
clearOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L160) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## CoreSourceFramePosition

**使う場面 / When to use**　音声のイベントが半フレームの前後どちらに置かれたか知りたい。

**得られるもの / Outcome**　Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

One Source Tick, reduced exact frame fraction and nearest-even index.

~~~typescript
CoreSourceFramePosition
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `sourceTick: number` | — |
| `numerator: string` | Reduced exact frame numerator and denominator, written as decimal strings. |
| `denominator: string` | — |
| `sampleFrame: number` | Nearest sample index, rounded to the even index at exact half frames. |

**この型を使う操作 / Used by** [readCoreSourceFramePositions](archive.md#readcoresourceframepositions)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1527)

## CoreSourceTickPosition

**使う場面 / When to use**　音声イベントがスコアのどのTickの間にあるか確認したい。

**得られるもの / Outcome**　音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Audio frame offset and its reduced exact Source Tick fraction.

~~~typescript
CoreSourceTickPosition
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `audioFrame: number` | — |
| `numerator: string` | — |
| `denominator: string` | — |

**この型を使う操作 / Used by** [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1595)

## DraftAudioModelDeferredRender

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftAudioModelDeferredRender
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `renderId: string` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `blockedBy: DraftAudioModelDiagnostic` | — |

**この型を使う操作 / Used by** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3457)

## DraftAudioModelDiagnostic

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftAudioModelDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

**この型を使う操作 / Used by** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3452)

## DraftBoundTrackFreeze

**使う場面 / When to use**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの / Outcome**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftBoundTrackFreeze
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: readonly ("unbound-render" \| "unsupported-pcm" \| "pcm-declaration-mismatch" \| "timing-unavailable" \| "render-length-mismatch")[]` | — |
| `observedFrameCount: number \| null` | — |
| `expectedFrameCount: number \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L36)

## DraftOstfpTrackFreezeInspection

**使う場面 / When to use**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの / Outcome**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftOstfpTrackFreezeInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `productionPath: string` | — |
| `records: readonly DraftBoundTrackFreeze[]` | — |

**この型を使う操作 / Used by** [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes)

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L44)

## DraftScoreMetadataEditOptions

**使う場面 / When to use**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの / Outcome**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~typescript
DraftScoreMetadataEditOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `reissueAudioRenders?: boolean` | — |

**この型を使う操作 / Used by** [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) · [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3594)

## DraftTrackFreezeInspection

**使う場面 / When to use**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの / Outcome**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `records: readonly DraftTrackFreezeRecordInspection[]` | — |

**この型を使う操作 / Used by** [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes)

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L31)

## DraftTrackFreezeRecordInspection

**使う場面 / When to use**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの / Outcome**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeRecordInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `scoreSha256: string` | — |
| `inputProjectSha256: string` | — |
| `issues: readonly ( "missing-channel" \| "ambiguous-channel" \| "ineligible-channel" \| "stale-score" \| "missing-render-asset" \| "ambiguous-render-asset" \| "invalid-render-declaration" \| "channel-count-mismatch" )[]` | — |

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L19)

## DraftTrackFreezeRequest

**使う場面 / When to use**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの / Outcome**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `inputProjectSha256: string` | — |

**この型を使う操作 / Used by** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L50)

## DraftTrackFreezeStaging

**使う場面 / When to use**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの / Outcome**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeStaging
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**この型を使う操作 / Used by** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L57)

## DraftTrackUnfreezeAllStaging

**使う場面 / When to use**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの / Outcome**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftTrackUnfreezeAllStaging
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: readonly DraftTrackFreezeRecordInspection[]` | — |

**この型を使う操作 / Used by** [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall)

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L69)

## DraftTrackUnfreezeStaging

**使う場面 / When to use**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの / Outcome**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
DraftTrackUnfreezeStaging
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| null` | — |

**この型を使う操作 / Used by** [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze)

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L63)

## EditionOstfpPreflight

**使う場面 / When to use**　OSTFPを開く前に、利用できる操作と追加検証を知りたい。

**得られるもの / Outcome**　原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Portable opening assessment. Preview concerns saved retained audio only.

~~~typescript
EditionOstfpPreflight
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `version: 1` | — |
| `originalIdentity: ArtifactIdentity \| null` | — |
| `declaredVersions: Readonly<{ package: string; score: string }> \| null` | Version pair claimed by the Manifest. This does not imply support or verification. |
| `documentVersions: Readonly<{ package: string; score: string; documents: readonly Readonly<{ path: string; family: string; version: string }>[]; }> \| null` | — |
| `scoreOverview?: Readonly<{ memberPath: string; version: "6.0.0"; title: string; ppq: number; identity: Readonly<ArtifactIdentity>; }> \| null` | Separately verified Score metadata, present only when explicitly requested. |
| `verifiedExternalAssets?: readonly Readonly<{ id: string; pointer: string; identity: Readonly<ArtifactIdentity>; }>[]` | Assets whose supplied bytes matched a Manifest declaration, in declaration order. |
| `operations: Readonly<Record<"read" \| "preserve" \| "edit" \| "preview" \| "offlineRender" \| "realTime", Operation> & { readScore?: Operation }>` | — |
| `retainedAudioCandidates: readonly Readonly<{ id: string; deviceId: string; graphId: string; assetId: string; assetStatus: string; savedRegionIds: readonly string[]; relationship: string \| null; issues: readonly string[]; }>[]` | — |
| `findings: readonly Finding[]` | — |

**この型を使う操作 / Used by** [preflightEditionOstfp](archive.md#preflighteditionostfp)

[宣言 / Source](../../../sdk/typescript/src/edition-ostfp-validation.ts#L109)

## EditionOstfpValidationReport

**使う場面 / When to use**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの / Outcome**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Result and available locations from the bounded 6.0 package checks.

~~~typescript
EditionOstfpValidationReport
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `project: OstfpInspection<"6.0.0"> \| null` | — |
| `diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string }>[]` | — |
| `error: Readonly<Diagnostic> \| null` | — |
| `errorMemberPath: string \| null` | — |
| `errorPointer: string \| null` | — |
| `errorTargetId?: string` | Identifies the resource, asset or document named by the primary error, when available. |

**この型を使う操作 / Used by** [validateEditionOstfp](archive.md#validateeditionostfp)

[宣言 / Source](../../../sdk/typescript/src/edition-ostfp-validation.ts#L16)

## extractOstfpInterchangeOriginal

**使う場面 / When to use**　取り込み時に保存した外部形式の原本を取り出したい。

**得られるもの / Outcome**　指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~typescript
extractOstfpInterchangeOriginal(source: Uint8Array, limits: OstfpLimits, sourceId: string): Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await extractOstfpInterchangeOriginal(source, limits, sourceId)`

**戻り値 / Returns** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3208) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

**使う場面 / When to use**　空いているSource Tickにデバイスのステップオートメーション点を追加したい。

**得られるもの / Outcome**　元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage one new normalized point at an unoccupied Source Tick in a saved device step lane.

~~~typescript
insertOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6744) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

**使う場面 / When to use**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの / Outcome**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect saved Render references before changing the default Audio Comp selection.

~~~typescript
inspectCandidateAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**呼び出し方 / Call** `await inspectCandidateAudioCompSelection(source, limits, groupId, compId)`

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6514) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

**使う場面 / When to use**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの / Outcome**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Check a freeze draft's embedded render and expected frame count without playing or rewriting the project.

~~~typescript
inspectDraftOstfpTrackFreezes(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftOstfpTrackFreezeInspection>
~~~

**呼び出し方 / Call** `await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)`

**戻り値 / Returns** `Promise<DraftOstfpTrackFreezeInspection>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L149) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

**使う場面 / When to use**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの / Outcome**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect saved draft freeze records against declared Production inputs and an independently known Score digest.

~~~typescript
inspectDraftTrackFreezes(source: Uint8Array, maxByteLength: number, activeScoreSha256: string): DraftTrackFreezeInspection
~~~

**呼び出し方 / Call** `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)`

**戻り値 / Returns** `DraftTrackFreezeInspection`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L93) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [実際の呼び出し / Example](../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

**使う場面 / When to use**　正式版の6.0プロジェクトを、関連文書を含めて開きたい。

**得られるもの / Outcome**　Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Open an edition package for read-only inspection, including all supported companion forms.

~~~typescript
inspectEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**呼び出し方 / Call** `await inspectEditionOstfp(source, limits, externalAssets)`

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3404) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

**使う場面 / When to use**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの / Outcome**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Open the M5 candidate package within the scoped companion contract.

~~~typescript
inspectNativeOstfpCandidate(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**呼び出し方 / Call** `await inspectNativeOstfpCandidate(source, limits)`

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3398) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

**使う場面 / When to use**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの / Outcome**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Open a draft-1 package and retain the exact outer and history member bytes.

~~~typescript
inspectNativeOstfpDraft(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>
~~~

**呼び出し方 / Call** `await inspectNativeOstfpDraft(source, limits)`

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

**使う場面 / When to use**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの / Outcome**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without writing to disk.

~~~typescript
inspectOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OpenedOstfp>
~~~

**呼び出し方 / Call** `await inspectOstfp(source, limits)`

**戻り値 / Returns** `Promise<OpenedOstfp>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3146) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し / Example](../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

**使う場面 / When to use**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの / Outcome**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

~~~typescript
inspectOstfpAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**呼び出し方 / Call** `await inspectOstfpAudioCompSelection(source, limits, groupId, compId)`

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6521) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

**使う場面 / When to use**　読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。

**得られるもの / Outcome**　受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Return the saved version combination and local binding targets of an inspected OSTFP.

~~~typescript
inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>): Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>
~~~

**呼び出し方 / Call** `await inspectOstfpHostInventory(project)`

**戻り値 / Returns** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

**使う場面 / When to use**　旧版プロジェクトを移行してよいか事前に調べたい。

**得られるもの / Outcome**　譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect migration input without changing any original package bytes or version.

~~~typescript
inspectOstfpMigrationSource(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectOstfpMigrationSource(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4871) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

**使う場面 / When to use**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの / Outcome**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Recognize the first two local records. Retain the input without extracting any members.

~~~typescript
inspectOstfpPrefix(source: Uint8Array, maxByteLength: number): OstfpPrefixInspection
~~~

**呼び出し方 / Call** `inspectOstfpPrefix(source, maxByteLength)`

**戻り値 / Returns** `OstfpPrefixInspection`

[宣言 / Source](../../../sdk/typescript/src/ostfp.ts#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

**使う場面 / When to use**　制作セッションのホスト拡張を扱えるアダプターへ渡したい。

**得られるもの / Outcome**　対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Read one opaque Production host extension without changing the package or its source bytes.

~~~typescript
inspectOstfpProductionHostExtension(source: Uint8Array, limits: OstfpLimits, namespace: string, version: string, options: { readonly candidate?: boolean } = {}): Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>
~~~

**呼び出し方 / Call** `await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)`

**戻り値 / Returns** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6341) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

**使う場面 / When to use**　ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい。

**得られるもの / Outcome**　OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Inspect edit dependencies, optionally using authorized external bytes in an edition package.

~~~typescript
inspectOstfpToolsEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**呼び出し方 / Call** `await inspectOstfpToolsEditScope(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6309) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

**使う場面 / When to use**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの / Outcome**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Inspect package and companion review requirements before proposing a velocity edit.

~~~typescript
inspectOstfpVelocityEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**呼び出し方 / Call** `await inspectOstfpVelocityEditScope(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6331) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

**使う場面 / When to use**　別途入手した音素材がプロジェクトの求めるファイルか確認したい。

**得られるもの / Outcome**　ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Check bytes supplied by a host after authorization, without fetching the URI.

~~~typescript
inspectSuppliedOstfpExternalAsset(project: OstfpInspection<CoreReadVersion>, assetId: string, source: Uint8Array, maxByteLength: number): Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

**使う場面 / When to use**　既存プロジェクトにコード候補を反映した別のOSTFPを作りたい。

**得られるもの / Outcome**　OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return a new OSTFP 2.0 archive after checking a Harmony candidate and its original archive identity.

~~~typescript
materializeOstfpHarmonyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6161) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

**使う場面 / When to use**　メロディー候補を既存プロジェクトのクリップに反映したい。

**得られるもの / Outcome**　元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return a new OSTFP 2.0 with Melody notes in one Clip and rebind routing-only Production.

~~~typescript
materializeOstfpMelodyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6174) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し / Example](../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

**使う場面 / When to use**　3パートのフレーズを一度に既存プロジェクトへ反映したい。

**得られるもの / Outcome**　元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**仕様分野 / Area**　[Generation](../../../docs/OVERVIEW.md#generation) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Return one OSTFP 2.0 with three verified Phrase parts and rebind routing-only Production.

~~~typescript
materializeOstfpPhraseCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6187) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L160)

## OpenedOstfp

**使う場面 / When to use**　読み込んだプロジェクトから音声フレームやサイドチェーンを調べたい。

**得られるもの / Outcome**　原本と参照を保持し、読込結果から音声フレームの対応とサイドチェーン経路を調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Package reader result with source-frame calculations and detector-route inspection.

~~~typescript
OpenedOstfp
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `inspectFitAudioRegionFrame(regionId: string, sourceTick: number, maxChecks: number): OstfpFitAudioRegionFrame` | fitリージョンの指定Source Tickから、元素材の正確なフレーム位置と音程方針を取得する。 Read a bound fit Region's exact source frame at an in-range Source Tick. |
| `inspectPlanSourceTicks(planId: string, outputFrames: readonly number[], sampleRateHz: number, maxChecks: number): readonly OstfpPlanSourceTick[]` | 有限Planの出力フレームを、Visitと元のSource Tickに対応付ける。 Map output frames from the start of an ordered finite Plan to exact original Source Ticks. |
| `inspectFitAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly OstfpFitAudioRegionFrame["sourceFrame"][]` | 整数または分数のSource Tickをまとめて指定し、fitリージョンの素材フレーム位置を入力順に取得する。 Map ordered integer or rational Source Ticks with one bound Region lookup. |
| `inspectNativeAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly (OstfpPlanSourceTick["sourceTick"] \| null)[]` | Map Source Ticks to the native crop, with null for positions without a source frame. |
| `inspectNativeAudioRegionPlacement(regionId: string, maxChecks: number): OstfpNativeAudioRegionPlacement` | — |
| `inspectNativeAudioRegionPlacements(regionIds: readonly string[], maxChecks: number): readonly OstfpNativeAudioRegionPlacement[]` | — |
| `inspectProductionSidechain(connectionId: string): OstfpProductionSidechain` | — |
| `inspectProductionSidechains(deviceId: string): readonly OstfpProductionSidechain[]` | — |
| `inspectNativeSidechainBinding(connectionId: string, port: OstfpNativeSidechainPort): OstfpNativeSidechainBindingStatus` | — |

**この型を使う操作 / Used by** [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [inspectOstfp](archive.md#inspectostfp) · [makeFullProjectInventory](exchange.md#makefullprojectinventory) · [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L429)

## openProject

**使う場面 / When to use**　利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい。

**得られるもの / Outcome**　バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Open a standalone Score or an OSTFP by its bytes and declared edition.

~~~typescript
openProject(source: Uint8Array, limits: OstfpLimits): Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**呼び出し方 / Call** `await openProject(source, limits)`

**戻り値 / Returns** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3174) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し / Example](../../../examples/sdk/compose-offline.mjs#L105)

## OstfpAudioCropCheck

**使う場面 / When to use**　採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。

**得られるもの / Outcome**　候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpAudioCropCheck
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `groupId: string` | — |
| `compId: string` | — |
| `outputRegionId: string` | — |
| `candidateRegionId: string \| null` | — |
| `status: "exact" \| "differs" \| "unresolved"` | — |
| `gainStatus: "exact" \| "differs" \| "unresolved"` | — |
| `fadeStatus: "exact" \| "differs" \| "unrepresentable" \| "unresolved"` | — |
| `idealFrameRange: Readonly<{ start: Readonly<{ numerator: string; denominator: string }>; end: Readonly<{ numerator: string; denominator: string }>; }> \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L239)

## OstfpAudioSelectionDiagnostic

**使う場面 / When to use**　採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。

**得られるもの / Outcome**　候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpAudioSelectionDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: "missing-region" \| "conflicting-region" \| "invalid-take-group-channel" \| "missing-active-comp" \| "managed-region-automation" \| "duplicate-visit-override" \| "unresolved-finite-visit" \| "invalid-visit-source" \| "visit-override-outside-group" \| "unresolved-visit-comp" \| AudioTransitionCode \| AudioMemberCode \| AudioCropDiagnosticCode \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `subjectId: string` | — |
| `cropCheck?: OstfpAudioCropCheck` | — |

**この型を使う操作 / Used by** [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) · [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L158)

## OstfpAudioVisitInspection

**使う場面 / When to use**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの / Outcome**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpAudioVisitInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `cropChecks: readonly OstfpAudioCropCheck[]` | — |
| `groups: readonly { readonly groupId: string; readonly compId: string \| null; readonly source: "saved" \| "visit" }[]` | — |
| `segments: readonly OstfpAudioVisitSegment[]` | — |
| `slices: readonly OstfpAudioVisitSlice[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L253)

## OstfpAudioVisitSegment

**使う場面 / When to use**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの / Outcome**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpAudioVisitSegment
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `sourceStartTick: number` | — |
| `sourceEndTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `entry: "visit-entry" \| "continuous" \| "hard-cut"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L205)

## OstfpAudioVisitSlice

**使う場面 / When to use**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの / Outcome**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpAudioVisitSlice
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `regionId: string` | — |
| `assetId: string` | — |
| `segmentIndex: number` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `regionStartOffsetTicks: number` | — |
| `regionEndOffsetTicks: number` | — |
| `regionDurationTicks: number` | — |
| `phase: Readonly< OstfpNativePhase \| { mode: "fit"; denominator: string; startNumerator: string; endNumerator: string } >` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L222)

## OstfpAutomationValue

**使う場面 / When to use**　再生カーソルの位置でどのパラメーター値を使うか表示したい。

**得られるもの / Outcome**　レーン、制御先、値の出典と評価値を対応付けて扱える。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpAutomationValue
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `laneId: string` | — |
| `targetKind: string` | — |
| `targetId: string` | — |
| `parameter: string` | — |
| `source: "static" \| "point" \| "linear" \| "held" \| "unresolved-baseline" \| "outside-region"` | — |
| `value: number \| boolean \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L274)

## OstfpFitAudioRegionFrame

**使う場面 / When to use**　fitリージョンの再生位置を波形のカーソルに対応付けたい。

**得られるもの / Outcome**　元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Exact source frame of a bound fit Audio Region at an authored Source Tick.

~~~typescript
OstfpFitAudioRegionFrame
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sourceTick: number` | — |
| `sourceFrame: Readonly<{ numerator: string; denominator: string }>` | — |
| `pitchPolicy: "followRate" \| "preserve"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1545) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFixedVisitEvents

**使う場面 / When to use**　有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。

**得られるもの / Outcome**　Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpFixedVisitEvents
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `midiEntryPrograms: readonly OstfpMidiEntryProgram[]` | — |
| `midiEntryState: readonly OstfpMidiEntryState[]` | — |
| `midiEntryOrder: readonly OstfpMidiEntryOrder[]` | — |
| `midiEntryWarnings: readonly OstfpMidiEntryWarning[]` | — |
| `gates: readonly { readonly trackId: string; readonly clipId: string; readonly noteId: string; readonly sourceAttackTick: number; readonly sourceReleaseTick: number; readonly onset: boolean; readonly cut: boolean; readonly conditional: boolean }[]` | — |
| `midiEvents: readonly { readonly trackId: string; readonly clipId: string; readonly eventId: string; readonly targetNoteId: string \| null; readonly status: "untargeted" \| "target-not-active" \| "conditional-target" \| "target-active" }[]` | — |
| `unsupportedTrackIds: readonly string[]` | — |
| `clipChoiceDependencyDiagnostics: readonly CoreTakeGroupDiagnostic[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L371)

## OstfpInspection

**使う場面 / When to use**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの / Outcome**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `inspectPreparedSessionRoute(): Readonly<{ planId: string; visitId: string; anchorIndex: number; route: ReturnType<typeof inspectBoundScorePerformancePlanRoute> }> \| null` | 準備済みセッションに保存された開始条件や演奏経路を確認する。 |
| `inspectPerformancePlanRoute(planId: string): ReturnType<typeof inspectBoundScorePerformancePlanRoute>` | 有限の演奏プランをたどり、譜面のどの区間がどの順番で演奏されるか調べる。 |
| `inspectProductionDeviceChain(channelId: string): readonly OstfpProductionDeviceSlot[]` | チャンネルの機器スロットと保存された状態を配置順に取得する。 |
| `inspectAudioVisitOverrideDiagnostics(maxChecks: number, includeSavedSelection?: boolean): readonly OstfpAudioSelectionDiagnostic[]` | Visit別のテイク指定で生じる音声選択の問題を、対象と一緒に表示する。 |
| `inspectVisitPlayback(planId: string, visitId: string, visitTick: number, maxChecks: number): OstfpVisitPlaybackInspection` | Visit内のカーソル位置における選択とProductionの状態を合わせて調べる。 |
| `inspectPlaybackAt(sourceTick: number): OstfpPlaybackAtInspection` | 譜面上の指定tickで再生に必要な資料と準備状態を調べる。 |
| `inspectProductionAutomation(sourceTick: number): readonly OstfpAutomationValue[]` | 譜面上の指定tickで、保存されたオートメーションレーンの値を評価する。 |
| `inspectLiveAudioComp(groupId: string, options?: OstfpLiveAudioOptions): OstfpLiveAudioInspection` | ライブ起動条件で選ばれるCompを調べ、保存済みの選択を保持する。 |
| `validateVisitAudioModel(planId: string, visitId: string, maxChecks: number, maxIntervals: number): { readonly checkedIntervals: number; readonly visitEndTick: number }` | Visit内で音声モデルを点検し、確認した区間数とVisitの終端を得る。 |
| `inspectAudioVisit(planId: string, visitId: string, maxChecks: number): OstfpAudioVisitInspection` | 反復演奏の今回のVisitで、どのCompのどの音声区間を使うか調べる。 |
| `storedRenderers: OstfpStoredRenderersInspection \| null` | — |
| `playback: OstfpPlaybackInspection \| null` | — |
| `productionRouting: OstfpProductionRoutingInspection \| null` | — |
| `portableDeviceDependencies: readonly OstfpPortableDeviceInspection[]` | — |
| `scope: "manifest-member-bindings"` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection<Version>` | — |
| `history?: Awaited<ReturnType<typeof validateNativeOstfpHistory>>` | — |
| `scorePath: string` | — |
| `memberPaths: readonly string[]` | — |
| `opaqueDocumentPaths: readonly string[]` | — |
| `requiredOpaqueDocumentPaths: readonly string[]` | — |
| `dspGraphIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |
| `unboundResources: readonly UnboundOstfpResource[]` | — |
| `unresolvedExternalAssetIds: readonly string[]` | — |
| `resolveExternalAsset(assetId: string): ByteSequence` | Return the verified host-supplied snapshot of a Manifest external asset. |
| `readMember(path: string): ByteSequence` | パッケージ内のファイルを指定パスで読み出す。 |
| `resolveResource(documentPath: string, resourceKind: string, resourceId: string): ByteSequence` | 文書が参照する素材を特定して利用する。 |

**この型を使う操作 / Used by** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) · [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) · [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) · [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) · [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L394) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project)

## OstfpLimits

**使う場面 / When to use**　大きすぎるプロジェクトを開く際のメモリ使用を制限したい。

**得られるもの / Outcome**　アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpLimits
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `maxArchiveBytes: number` | — |
| `maxMembers: number` | — |
| `maxExpandedBytes: number` | — |

**この型を使う操作 / Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)

[宣言 / Source](../../../sdk/typescript/src/zip.ts#L18) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

**使う場面 / When to use**　演奏時に手動指定や起動順などの条件でテイクを選びたい。

**得られるもの / Outcome**　ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpLiveAudioInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `groupId: string` | — |
| `compId: string \| null` | — |
| `source: "saved" \| "manual" \| "cycle" \| "random" \| "weighted" \| "fallback"` | — |
| `fallbackReason: "unknown-manual-comp" \| "missing-launch-index" \| "missing-unit-draw" \| null` | — |
| `regionIds: readonly string[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L266)

## OstfpLiveAudioOptions

**使う場面 / When to use**　演奏時に手動指定や起動順などの条件でテイクを選びたい。

**得られるもの / Outcome**　ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpLiveAudioOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `manualCompId?: string \| null` | — |
| `launchIndex?: number` | — |
| `unitDraw?: number` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L260)

## OstfpMidiEntryOrder

**使う場面 / When to use**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの / Outcome**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryOrder
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: number \| null` | — |
| `order: number` | — |
| `value: number` | — |
| `orderStatus: "unique-key" \| "tied-key" \| "unresolved-route"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L346)

## OstfpMidiEntryProgram

**使う場面 / When to use**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの / Outcome**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryProgram
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bankMsb: number \| null` | — |
| `bankLsb: number \| null` | — |
| `status: "explicit" \| "missing-bank" \| "ambiguous-order"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L364)

## OstfpMidiEntryState

**使う場面 / When to use**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの / Outcome**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryState
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `busId: string` | — |
| `channel: number` | — |
| `eventType: OstfpMidiEntryWarning["eventType"]` | — |
| `controller: number \| null` | — |
| `sourceEntryTick: number` | — |
| `value: number \| null` | — |
| `status: "explicit" \| "tied-key"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L354)

## OstfpMidiEntryWarning

**使う場面 / When to use**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの / Outcome**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryWarning
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `eventId: string` | — |
| `eventType: "controlChange" \| "programChange" \| "pitchBend"` | — |
| `channel: number \| null` | — |
| `sourceEventTick: number` | — |
| `sourceEntryTick: number` | — |
| `busId: string \| null` | — |
| `busStatus: "resolved" \| "undeclared" \| "missing" \| "ambiguous"` | — |
| `effectiveChannel: number \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L333)

## OstfpNativeAudioRegionPlacement

**使う場面 / When to use**　保存したリージョンを元の素材と正確な時刻に配置したい。

**得られるもの / Outcome**　参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [OSTFP](../../../docs/OVERVIEW.md#project)

Exact positions of a saved native Audio Region and its bound source crop.

~~~typescript
OstfpNativeAudioRegionPlacement
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sampleRateHz: number` | — |
| `sourceStartFrame: number` | — |
| `sourceFrameCount: number` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1556) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

**使う場面 / When to use**　音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。

**得られるもの / Outcome**　開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
type OstfpNativePhase = Readonly<{ mode: "native"; sourceStartFrame: number; sourceFrameCount: number; } & ( { status: "missing-sample-rate" | "invalid-tempo-map" | "missing-tempo" | "precision-limit" } | { status: "integrated"; start: { readonly numerator: string; readonly denominator: string }; end: { readonly numerator: string; readonly denominator: string }; exhaustion: "exhausted-at-entry" | "reaches-window-end" | "within-window" } )>
~~~

[宣言 / Source](../../../sdk/typescript/src/package.ts#L213)

## OstfpNativeRestoreRequest

**使う場面 / When to use**　別ホストでプラグインの保存状態を復元する前に条件を調べたい。

**得られるもの / Outcome**　元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpNativeRestoreRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `channelId: string` | — |
| `deviceId: string` | — |
| `expectedArchiveSha256: string` | — |
| `renderer: { readonly format: string; readonly pluginId: string; readonly version?: string; readonly namespace?: string; } \| null` | — |

**この型を使う操作 / Used by** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore)

[宣言 / Source](../../../sdk/typescript/src/ostfp-native-restore.ts#L5)

## OstfpNativeSidechainBindingStatus

**使う場面 / When to use**　保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい。

**得られるもの / Outcome**　デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
type OstfpNativeSidechainBindingStatus = "device-mismatch" | "port-mismatch" | "width-mismatch" | "disabled" | "matched"
~~~

[宣言 / Source](../../../sdk/typescript/src/package.ts#L459)

## OstfpNativeSidechainPort

**使う場面 / When to use**　保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい。

**得られるもの / Outcome**　デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

A sidechain input observed on one loaded device by a host adapter.

~~~typescript
OstfpNativeSidechainPort
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `deviceId: string` | — |
| `format: "clap" \| "vst3" \| "au"` | — |
| `pluginId: string` | — |
| `portId: string` | — |
| `channels: number` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L451) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

**使う場面 / When to use**　保存済みのプラグイン状態を復元するのに必要な素材を探したい。

**得られるもの / Outcome**　デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpNativeStateInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `deviceId: string` | — |
| `assetId: string` | — |
| `requiredBySavedSelection: boolean` | — |
| `status: OstfpStoredAssetStatus \| "missing-plugin"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L180)

## OstfpPlanSourceTick

**使う場面 / When to use**　反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい。

**得られるもの / Outcome**　Visitと区間を特定し、丸めていないSource Tickを得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Original Source Tick of an output frame in an ordered finite Plan.

~~~typescript
OstfpPlanSourceTick
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `outputFrame: number` | — |
| `visitId: string` | — |
| `segmentIndex: number` | — |
| `sourceTick: Readonly<{ numerator: string; denominator: string }>` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1537) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

**使う場面 / When to use**　特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。

**得られるもの / Outcome**　その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpPlaybackAtInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `sourceTick: number` | — |
| `regions: readonly OstfpPlaybackAtRegion[]` | — |
| `deviceStates: readonly { readonly deviceId: string; readonly enabled: boolean; readonly bypass: boolean }[]` | — |
| `portableDevices: readonly OstfpPortableDeviceInspection[]` | — |
| `nativeStateRequirements: readonly Pick<OstfpNativeStateInspection, "deviceId" \| "assetId" \| "status">[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L311)

## OstfpPlaybackAtRegion

**使う場面 / When to use**　特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。

**得られるもの / Outcome**　その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpPlaybackAtRegion
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `assetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `regionMuted: boolean` | — |
| `channelMuted: boolean \| null` | — |
| `status: OstfpPlaybackRegionInspection["status"]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L283)

## OstfpPlaybackInspection

**使う場面 / When to use**　開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。

**得られるもの / Outcome**　保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpPlaybackInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `selectionDiagnostics: readonly OstfpAudioSelectionDiagnostic[]` | — |
| `regions: readonly OstfpPlaybackRegionInspection[]` | — |
| `selectionIssues: readonly string[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L172)

## OstfpPlaybackRegionInspection

**使う場面 / When to use**　開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。

**得られるもの / Outcome**　保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpPlaybackRegionInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `sourceAssetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `status: "not-required" \| "selection-conflict" \| "invalid-channel" \| "undeclared" \| "wrong-kind" \| "source-frame-range" \| "bound" \| "unbound"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L150)

## OstfpPlaybackRouteAt

**使う場面 / When to use**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの / Outcome**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpPlaybackRouteAt
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `gate: "passes" \| "disabled" \| "muted" \| "unresolved"` | — |
| `tapPoint: "preFader" \| "postFader" \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L293)

## OstfpPlaybackRoutingAt

**使う場面 / When to use**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの / Outcome**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpPlaybackRoutingAt
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `solo: OstfpSoloInspection \| null` | — |
| `edges: readonly OstfpPlaybackRouteAt[]` | — |
| `masterPathChannelIds: readonly string[] \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L305)

## OstfpPortableDeviceInspection

**使う場面 / When to use**　デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。

**得られるもの / Outcome**　出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [Expression & DSP](../../../docs/OVERVIEW.md#sound)

~~~typescript
OstfpPortableDeviceInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `routing: OstfpPortableRoutingInspection \| null` | — |
| `deviceId: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `graphId: string \| null` | — |
| `status: "disabled" \| "missing-graph" \| "role-mismatch" \| "missing-production-pin" \| "invalid-connections" \| "instantaneous-cycle" \| "mapped"` | — |
| `outputNodeIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L123)

## OstfpPortableRoutingInspection

**使う場面 / When to use**　デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。

**得られるもの / Outcome**　出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [Expression & DSP](../../../docs/OVERVIEW.md#sound)

~~~typescript
OstfpPortableRoutingInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `channelId: string \| null` | — |
| `slotStatus: "missing-slot" \| "ambiguous-slot" \| "slot-width-mismatch" \| "mapped"` | — |
| `sidechains: readonly OstfpSidechainInspection[]` | — |
| `missingRequiredSidechainPortIds: readonly string[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L116)

## OstfpPrefixInspection

**使う場面 / When to use**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの / Outcome**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpPrefixInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `scope: "local-header-prefix"` | — |

**この型を使う操作 / Used by** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[宣言 / Source](../../../sdk/typescript/src/ostfp.ts#L3)

## OstfpProductionDeviceSlot

**使う場面 / When to use**　ミキサーのエフェクト列を保存時の順番と状態で表示したい。

**得られるもの / Outcome**　各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpProductionDeviceSlot
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `deviceId: string` | — |
| `role: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `onUnavailable: "reportAndPreserve" \| "preserveAndBypass" \| "preserveAndSilence" \| null` | — |
| `plugin: Readonly<RecordValue> \| null` | — |
| `state: OstfpNativeStateInspection \| null` | — |
| `stateBytes: ByteSequence \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L479)

## OstfpProductionRoute

**使う場面 / When to use**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの / Outcome**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpProductionRoute
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `kind: "output" \| "send" \| "sidechain"` | — |
| `sourceChannelId: string` | — |
| `targetChannelId: string` | — |
| `enabled: boolean` | — |
| `id?: string` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L134)

## OstfpProductionRoutingInspection

**使う場面 / When to use**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの / Outcome**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpProductionRoutingInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `edges: readonly OstfpProductionRoute[]` | — |
| `issues: readonly { readonly path: string; readonly code: string }[]` | — |
| `cycleStatus: "detected" \| "indeterminate" \| "not-detected"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L142)

## OstfpProductionSidechain

**使う場面 / When to use**　保存済みのサイドチェーンの信号源とゲイン・パンを取得したい。

**得られるもの / Outcome**　接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Saved connection, destination and source controls in a resolved Production routing graph.

~~~typescript
OstfpProductionSidechain
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `sourceChannels: 1 \| 2` | — |
| `sourceGainDb: number` | — |
| `sourcePan?: number` | The saved source pan, when present in the Production channel. |
| `sourceMuted: boolean` | — |
| `targetChannelId: string` | — |
| `targetDeviceId: string` | — |
| `targetPortId: string` | — |
| `tapPoint: "preFader" \| "postFader"` | — |
| `followMute: boolean` | — |
| `gainDb: number` | — |
| `enabled: boolean` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L462) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

**使う場面 / When to use**　プラグインを使えない環境で、保存された代替レンダーを探したい。

**得られるもの / Outcome**　どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpRenderAlternativeInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `relationship?: "unassessed" \| "approximation"` | — |
| `basis?: "author-declaration" \| "authored-fixture"` | — |
| `deviceId: string` | — |
| `graphId: string` | — |
| `assetId: string` | — |
| `assetStatus: OstfpStoredAssetStatus` | — |
| `regionIds: readonly string[]` | — |
| `savedRegionIds: readonly string[]` | — |
| `issues: readonly string[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L187)

## OstfpResourceMetadataIssue

**使う場面 / When to use**　グラフや付属文書から指した素材が使えない理由を調べたい。

**得られるもの / Outcome**　参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
type OstfpResourceMetadataIssue = | "coefficient-byte-length" | "sample-rate" | "audio-channels" | "source-frame-range" | "sample-loop-range"
~~~

[宣言 / Source](../../../sdk/typescript/src/package.ts#L90)

## OstfpResourceUseInspection

**使う場面 / When to use**　グラフや付属文書から指した素材が使えない理由を調べたい。

**得られるもの / Outcome**　参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpResourceUseInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `dspGraphId: string \| null` | — |
| `metadataIssues: readonly OstfpResourceMetadataIssue[]` | — |
| `documentPath: string` | — |
| `sourcePointer: string` | — |
| `targetDocumentPath: string \| null` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |
| `status: "bound" \| "unbound" \| "undeclared" \| "wrong-kind" \| "missing-production" \| "missing-production-pin"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L97)

## OstfpScoreSubtitleEditPreview

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview for a Score subtitle replacement.

~~~typescript
OstfpScoreSubtitleEditPreview
~~~

**この型を使う操作 / Used by** [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4965)

## OstfpScoreSubtitlePresenceEditPreview

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview for adding or removing the Score subtitle.

~~~typescript
OstfpScoreSubtitlePresenceEditPreview
~~~

**この型を使う操作 / Used by** [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) · [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4967)

## OstfpScoreTitleEditPreview

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview for a Score title replacement.

~~~typescript
OstfpScoreTitleEditPreview
~~~

**この型を使う操作 / Used by** [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4964)

## OstfpScoreTitleImpact

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpScoreTitleImpact
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |
| `targetPath: string` | — |
| `kind: "score-digest" \| "companion-digest" \| "production-digest"` | — |
| `currentSha256: string` | — |
| `resultingSha256?: string` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4945)

## OstfpSidechainInspection

**使う場面 / When to use**　ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。

**得られるもの / Outcome**　選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpSidechainInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `targetPortId: string` | — |
| `enabled: boolean` | — |
| `status: "unknown-port" \| "duplicate-target" \| "invalid-target" \| "missing-source" \| "invalid-source" \| "width-mismatch" \| "disabled" \| "mapped"` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L108)

## OstfpSoloInspection

**使う場面 / When to use**　ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。

**得られるもの / Outcome**　選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpSoloInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `active: boolean` | — |
| `selectedSourceChannelIds: readonly string[]` | — |
| `sourceChannelIdsWithMasterPath: readonly string[]` | — |
| `eligibleSidechainIds: readonly string[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L298)

## OstfpStoredRenderersInspection

**使う場面 / When to use**　プラグインを使えない環境で、保存された代替レンダーを探したい。

**得られるもの / Outcome**　どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

~~~typescript
OstfpStoredRenderersInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `nativeStates: readonly OstfpNativeStateInspection[]` | — |
| `alternatives: readonly OstfpRenderAlternativeInspection[]` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L200)

## OstfpVelocityEditReview

**使う場面 / When to use**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの / Outcome**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
OstfpVelocityEditReview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `documentPath: string` | — |
| `role: string` | — |
| `reasons: readonly string[]` | — |

**この型を使う操作 / Used by** [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) · [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6295)

## OstfpVelocityEditReviewError

**使う場面 / When to use**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの / Outcome**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
OstfpVelocityEditReviewError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(readonly reviews: readonly OstfpVelocityEditReview[]): OstfpVelocityEditReviewError` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6301) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVisitPlaybackInspection

**使う場面 / When to use**　同じ小節を再演したときのトラックごとの発音条件を知りたい。

**得られるもの / Outcome**　Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpVisitPlaybackInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `fixedEvents: OstfpFixedVisitEvents` | — |
| `scoreTracks: readonly OstfpVisitScoreTrackInspection[]` | — |
| `visitTick: number` | — |
| `segmentIndex: number` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L385)

## OstfpVisitScoreTrackInspection

**使う場面 / When to use**　同じ小節を再演したときのトラックごとの発音条件を知りたい。

**得られるもの / Outcome**　Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
OstfpVisitScoreTrackInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `trackId: string` | — |
| `channelId: string \| null` | — |
| `enabled: boolean` | — |
| `realization: "fixed" \| "open" \| "silent" \| "unspecified"` | — |
| `realizationSource: "part" \| "plan-default"` | — |
| `playingRole: string \| null` | — |
| `playingRoleSource: "visit-part" \| "direction" \| "track" \| null` | — |
| `status: "track-disabled" \| "fixed-input" \| "requires-realization" \| "silent" \| "unspecified"` | — |
| `soloSelected: boolean \| null` | — |
| `masterPath: boolean \| null` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L320)

## packageScore

**使う場面 / When to use**　手元の単体譜面をプロジェクト形式で渡したい。

**得られるもの / Outcome**　譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Create a three-member OSTFP from a standalone Score, preserving its original bytes.

~~~typescript
packageScore(source: Uint8Array, limits: OstfpLimits, projectId: string, title: string): Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**呼び出し方 / Call** `await packageScore(source, limits, projectId, title)`

**戻り値 / Returns** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3153) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

**使う場面 / When to use**　OSTFPを開く前に、利用できる操作と追加検証を知りたい。

**得られるもの / Outcome**　原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Assess opening and exact input retention. Opt in to a separately verified Score overview.

~~~typescript
preflightEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>, options: Readonly<{ includeScoreOverview?: boolean; expectedArchiveSha256?: string }> = {}): Promise<EditionOstfpPreflight>
~~~

**呼び出し方 / Call** `await preflightEditionOstfp(source, limits, externalAssets, options)`

**戻り値 / Returns** `Promise<EditionOstfpPreflight>`

[宣言 / Source](../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

**使う場面 / When to use**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの / Outcome**　追加操作のプレビューを得て、元の識別情報と照合できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview the package impact of inserting a missing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleAddition(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreSubtitleAddition(source, subtitle, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5966) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

**使う場面 / When to use**　既存の副題の変更を確定前に見たい。

**得られるもの / Outcome**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleEdit(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitleEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreSubtitleEdit(source, subtitle, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5957) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

**使う場面 / When to use**　副題の有無を変える際に変更を事前確認したい。

**得られるもの / Outcome**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Preview the package impact of deleting an existing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleRemoval(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreSubtitleRemoval(source, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5975) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

**使う場面 / When to use**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの / Outcome**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Inventory the verified native digest bindings affected by a Score title edit.

~~~typescript
previewOstfpScoreTitleEdit(source: Uint8Array, title: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreTitleEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreTitleEdit(source, title, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5948) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## ProductionWaveEvidenceReview

**使う場面 / When to use**　WAV束縛の前に確認済みプロジェクトを履歴へ保存したい。

**得られるもの / Outcome**　保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

~~~typescript
ProductionWaveEvidenceReview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `historyId: string` | — |
| `historyPath: string` | — |
| `newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>` | — |
| `maxDocumentBytes: number` | — |

**この型を使う操作 / Used by** [bindOstfpProductionWave](archive.md#bindostfpproductionwave) · [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) · [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) · [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) · [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove)

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#bind-the-original-production-wav)

## readCoreSourceFramePositions

**使う場面 / When to use**　テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい。

**得られるもの / Outcome**　元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Map ordered Source Ticks to exact frames and nearest-even sample indices at a chosen sample rate.

~~~typescript
readCoreSourceFramePositions(source: Uint8Array, sourceTicks: readonly number[], sampleRateHz: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceFramePosition[]
~~~

**呼び出し方 / Call** `readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)`

**戻り値 / Returns** `readonly CoreSourceFramePosition[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1569) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

**使う場面 / When to use**　WAVの開始位置からノート候補をスコア上の時刻に合わせたい。

**得られるもの / Outcome**　音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Map nondecreasing audio frame offsets from an explicit Source Tick through the written tempo map.

~~~typescript
readCoreSourceTickPositions(source: Uint8Array, audioFrames: readonly number[], sampleRateHz: number, originSourceTick: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceTickPosition[]
~~~

**呼び出し方 / Call** `readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)`

**戻り値 / Returns** `readonly CoreSourceTickPosition[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L1602) · [実際の呼び出し / Example](../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

**使う場面 / When to use**　パッケージから特定のScoreや付属文書を原本のまま取り出したい。

**得られるもの / Outcome**　宣言パスとダイジェストを照合した対象文書のバイト列を使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Read one uniquely declared Score or companion by its exact stored path and digest.

~~~typescript
readOstfpDocumentBytes(source: Uint8Array, limits: OstfpLimits, path: string): Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await readOstfpDocumentBytes(source, limits, path)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4847) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-declared-ostfp-document) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

**使う場面 / When to use**　プロジェクトから指定したホスト拡張だけを外したい。

**得られるもの / Outcome**　一意に特定した拡張を取り除いたパッケージを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Remove a uniquely identified host extension from candidate Production.

~~~typescript
removeCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6880) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

**使う場面 / When to use**　デバイスのステップオートメーション点を1点削除したい。

**得られるもの / Outcome**　元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage removal of one point from a saved device step lane with at least two points.

~~~typescript
removeOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6752) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

**使う場面 / When to use**　保存済みの副題を取り除きたい。

**得られるもの / Outcome**　副題のフィールドを削除した出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~typescript
removeOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await removeOstfpScoreSubtitle(source, expected, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6062) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

**使う場面 / When to use**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの / Outcome**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Edit the candidate Manifest title and explicitly reissue its embedded evidence.

~~~typescript
replaceCandidatePackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3555) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [実際の呼び出し / Example](../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

**使う場面 / When to use**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの / Outcome**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Replace one existing opaque payload in a candidate OSTFP without rebinding Score.

~~~typescript
replaceCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6842) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~typescript
replaceCandidateScoreTitle(source: Uint8Array, limits: OstfpLimits, title: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceCandidateScoreTitle(source, limits, title)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3574) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

**使う場面 / When to use**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの / Outcome**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~typescript
replaceDraftPackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3539) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

**使う場面 / When to use**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの / Outcome**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~typescript
replaceDraftScoreTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3546) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~typescript
replaceMinimalOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceMinimalOstfpScoreTitle(source, expected, title, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6034) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

**使う場面 / When to use**　デバイスの保存済みステップオートメーションを1点編集したい。

**得られるもの / Outcome**　元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a normalized value change at an existing Source Tick in one saved device step lane.

~~~typescript
replaceOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6736) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

**使う場面 / When to use**　既存のプラグインスロットに編集後の状態を保存したい。

**得られるもの / Outcome**　元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage replacement of one exclusively bound native plug-in state in OSTFP 2.0.

~~~typescript
replaceOstfpPluginState(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, channelId: string, deviceId: string, pluginFormat: "vst3" | "clap" | "au", pluginId: string, state: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6606) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

**使う場面 / When to use**　保存済みの副題を新しい表記に直したい。

**得られるもの / Outcome**　対象の副題を置き換えた出力を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~typescript
replaceOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6048) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

**使う場面 / When to use**　譜面の曲名を書き換えて保存したい。

**得られるもの / Outcome**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~typescript
replaceOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceOstfpScoreTitle(source, expected, title, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6041) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

**使う場面 / When to use**　コンプレッサーなどの検出入力に送る静的なゲインを保存したい。

**得られるもの / Outcome**　元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a static gain change on one saved Production sidechain connection.

~~~typescript
replaceOstfpSidechainGain(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, connectionId: string, targetDeviceId: string, gainDb: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6679) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

**使う場面 / When to use**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの / Outcome**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Set a candidate Score subtitle, or remove it by supplying null.

~~~typescript
setCandidateScoreSubtitle(source: Uint8Array, limits: OstfpLimits, subtitle: string | null): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await setCandidateScoreSubtitle(source, limits, subtitle)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3580) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

**使う場面 / When to use**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの / Outcome**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project) · [Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Set a draft Score subtitle, or remove it by supplying null.

~~~typescript
setDraftScoreSubtitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, subtitle: string | null, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3586) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

**使う場面 / When to use**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの / Outcome**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage an externally rendered PCM WAVE as an explicit draft freeze. The host owns conditional persistence.

~~~typescript
stageDraftTrackFreeze(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**呼び出し方 / Call** `await stageDraftTrackFreeze(source, limits, request, render, externalAssets)`

**戻り値 / Returns** `Promise<DraftTrackFreezeStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L205) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

**使う場面 / When to use**　フリーズ中のトラックを新しいレンダー音声に切り替えたい。

**得られるもの / Outcome**　古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Replace one saved freeze with a new host render and retain the previous WAVE for existing references.

~~~typescript
stageDraftTrackRerender(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**呼び出し方 / Call** `await stageDraftTrackRerender(source, limits, request, render, externalAssets)`

**戻り値 / Returns** `Promise<DraftTrackFreezeStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L213) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-an-existing-freeze-render) · [実際の呼び出し / Example](../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

**使う場面 / When to use**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの / Outcome**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage removal of one freeze record while retaining the render and all existing mixer settings.

~~~typescript
stageDraftTrackUnfreeze(source: Uint8Array, limits: OstfpLimits, channelId: string, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeStaging>
~~~

**呼び出し方 / Call** `await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)`

**戻り値 / Returns** `Promise<DraftTrackUnfreezeStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L311) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [実際の呼び出し / Example](../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

**使う場面 / When to use**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの / Outcome**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Validate all saved frozen tracks and clear their records in one candidate while retaining all render assets.

~~~typescript
stageDraftTrackUnfreezeAll(source: Uint8Array, limits: OstfpLimits, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeAllStaging>
~~~

**呼び出し方 / Call** `await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)`

**戻り値 / Returns** `Promise<DraftTrackUnfreezeAllStaging>`

[宣言 / Source](../../../sdk/typescript/src/track-freeze.ts#L323) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [実際の呼び出し / Example](../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

**使う場面 / When to use**　繰り返す区間の一回だけ別のテイクを使うか、無音にしたい。

**得られるもの / Outcome**　指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a finite Visit override for an OSTFP with supported Production routing and companions.

~~~typescript
stageOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, compId: string | null, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L149) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

**使う場面 / When to use**　束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい。

**得られるもの / Outcome**　編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a source-frame crop of a bound native Audio Region in a reviewed OSTFP.

~~~typescript
stageOstfpNativeAudioRegionCrop(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, sourceStartFrame: number, sourceFrameCount: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L126) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-a-native-audio-region-crop) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

**使う場面 / When to use**　束縛済みの音声リージョンを曲の別の位置に移したい。

**得られるもの / Outcome**　指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Stage a timeline move of a bound native Audio Region in a reviewed OSTFP.

~~~typescript
stageOstfpNativeAudioRegionMove(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, startTick: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/production-audio.ts#L138) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#stage-a-native-audio-region-move) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

**使う場面 / When to use**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの / Outcome**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Production](../../../docs/OVERVIEW.md#production)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~typescript
transferReviewedProductionHostExtension(source: Uint8Array, expectedSource: Readonly<ArtifactIdentity>, target: Uint8Array, expectedTarget: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, reviewedPayload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6858) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## UnboundOstfpResource

**使う場面 / When to use**　文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。

**得られるもの / Outcome**　所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
UnboundOstfpResource
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `documentPath: string` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |

[宣言 / Source](../../../sdk/typescript/src/package.ts#L84)

## validateCandidateAudioModel

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report Audio Model findings in a candidate OSTFP package.

~~~typescript
validateCandidateAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方 / Call** `await validateCandidateAudioModel(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3490) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

**使う場面 / When to use**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの / Outcome**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

~~~typescript
validateCandidateAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**呼び出し方 / Call** `await validateCandidateAudioTakeGroups(source, limits, maxChecks)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4931) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report Audio Model findings from the native package reader.

~~~typescript
validateDraftAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方 / Call** `await validateDraftAudioModel(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3485) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

**使う場面 / When to use**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの / Outcome**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Check a 6.0 OSTFP's bound members, Take Groups, Generation Context and Reproducibility graph.

~~~typescript
validateEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<EditionOstfpValidationReport>
~~~

**呼び出し方 / Call** `await validateEditionOstfp(source, limits, externalAssets)`

**戻り値 / Returns** `Promise<EditionOstfpValidationReport>`

[宣言 / Source](../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

**使う場面 / When to use**　プロジェクトを開けない理由を段階別に利用者に示したい。

**得られるもの / Outcome**　ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

~~~typescript
validateOstfp(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>
~~~

**呼び出し方 / Call** `await validateOstfp(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3292) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

**使う場面 / When to use**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの / Outcome**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Inspect the supported Audio Model semantics of a baseline OSTFP project.

~~~typescript
validateOstfpAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpAudioModel(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3495) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

**使う場面 / When to use**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの / Outcome**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

~~~typescript
validateOstfpAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpAudioTakeGroups(source, limits, maxChecks)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4926) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

**使う場面 / When to use**　内包Scoreの資源宣言で不正な行を見つけたい。

**得られるもの / Outcome**　対象のメンバーと診断の位置から、直すべき宣言をたどれる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

Report resource structure findings at the actual Manifest Score member path.

~~~typescript
validateOstfpCoreResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpCoreResourceStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3257) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

**使う場面 / When to use**　素材一覧と資源束縛を読み込む前に記述ミスを確認したい。

**得られるもの / Outcome**　Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Report Manifest asset and binding structure without resolving the declarations.

~~~typescript
validateOstfpManifestAssetStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpManifestAssetStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3227) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

**使う場面 / When to use**　Manifest自体の記述を検査したい。

**得られるもの / Outcome**　Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

~~~typescript
validateOstfpManifestStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpManifestStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3234) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

**使う場面 / When to use**　譜面やDSP文書の資源行をまとめて点検したい。

**得られるもの / Outcome**　対応する文書の資源構造について、文書ごとの問題箇所を取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Report baseline Score and supported companion resource structure findings.

~~~typescript
validateOstfpResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpResourceStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3265) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

**使う場面 / When to use**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの / Outcome**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

~~~typescript
writeCandidateAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null, retirement?: { readonly renderIds: readonly string[]; readonly historyId: string }): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6384) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

**使う場面 / When to use**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの / Outcome**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

~~~typescript
writeOstfpAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6395) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

**使う場面 / When to use**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの / Outcome**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

~~~typescript
writeOstfpCompOutputVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6128) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

**使う場面 / When to use**　素材を含む.ostfpプロジェクトのノートを分割して保存したい。

**得られるもの / Outcome**　対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../music/note-split.svg)

800〜1040 tickの1音が、800〜900と920〜1040の2音になります。間の20 tickは休符です。図は単体Coreへの書き込み例です。 One held note becomes two notes at the same pitch with a 20-tick rest.

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

~~~typescript
writeOstfpNoteSplits(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6200) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

**使う場面 / When to use**　.ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。

**得られるもの / Outcome**　選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../music/velocity.svg)

1音目は60から70へ、強さが未指定の2音目には50を設定。選択外の音は55のままです。図は単体Coreへの書き込み例です。 Only the selected velocities change, including one previously unset value.

Write direct Score Note velocity changes with optional routing-only Production.

~~~typescript
writeOstfpNoteVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; readonly reviewedScore?: Readonly<ArtifactIdentity>; } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6076) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

**使う場面 / When to use**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの / Outcome**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

~~~typescript
writeOstfpScaleAdditions(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, startTick: number, endTick: number, proposal: Uint8Array, options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6146) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project) · [Core](../../../docs/OVERVIEW.md#core)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

~~~typescript
writeOstfpVelocityBatch(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, edits: readonly DraftClipVelocityEdit[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpVelocityBatch(source, expected, limits, edits, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L6113) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
