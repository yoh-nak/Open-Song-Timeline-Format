<a id="typescript--open-packages-and-resolve-resources"></a>
# TypeScript · プロジェクトを開き、宣言・素材・参照をたどる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/archive.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/archive.md)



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
| [CoreSourceFramePosition](#coresourceframeposition) | 音声のイベントが半フレームの前後どちらに置かれたか知りたい | Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。 |
| [CoreSourceTickPosition](#coresourcetickposition) | 音声イベントがスコアのどのTickの間にあるか確認したい | 音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。 |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftScoreMetadataEditOptions](#draftscoremetadataeditoptions) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeRequest](#drafttrackfreezerequest) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [EditionOstfpPreflight](#editionostfppreflight) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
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
| [OpenedOstfp](#openedostfp) | 読み込んだプロジェクトから音声フレームやサイドチェーンを調べたい | 原本と参照を保持し、読込結果から音声フレームの対応とサイドチェーン経路を調べられる。 |
| [openProject](#openproject) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAutomationValue](#ostfpautomationvalue) | 再生カーソルの位置でどのパラメーター値を使うか表示したい。 | レーン、制御先、値の出典と評価値を対応付けて扱える。 |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | fitリージョンの再生位置を波形のカーソルに対応付けたい | 元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。 |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpInspection](#ostfpinspection) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [OstfpLimits](#ostfplimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。 | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | 演奏時に手動指定や起動順などの条件でテイクを選びたい。 | ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。 |
| [OstfpLiveAudioOptions](#ostfpliveaudiooptions) | 演奏時に手動指定や起動順などの条件でテイクを選びたい。 | ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。 |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryState](#ostfpmidientrystate) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | 保存したリージョンを元の素材と正確な時刻に配置したい | 参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。 |
| [OstfpNativePhase](#ostfpnativephase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpNativeRestoreRequest](#ostfpnativerestorerequest) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい。 | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | 反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい | Visitと区間を特定し、丸めていないSource Tickを得られる。 |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | ミキサーのエフェクト列を保存時の順番と状態で表示したい。 | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpProductionRoute](#ostfpproductionroute) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | 保存済みのサイドチェーンの信号源とゲイン・パンを取得したい | 接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。 |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpSoloInspection](#ostfpsoloinspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [packageScore](#packagescore) | 手元の単体譜面をプロジェクト形式で渡したい。 | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [preflightEditionOstfp](#preflighteditionostfp) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | WAV束縛の前に確認済みプロジェクトを履歴へ保存したい | 保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。 |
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
| [UnboundOstfpResource](#unboundostfpresource) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。 | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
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

[EN](../../../../en/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#addcandidateproductionhostextension)

**使う場面**　既存の制作セッションにホストの拡張設定を新規保存したい。

**得られるもの**　対応するProduction文書に拡張を追加したパッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

新しいホスト拡張子を既存のプロダクションメンバーに追加します。

~~~typescript
addCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方** `await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6850) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#addostfpscoresubtitle)

**使う場面**　副題が未設定の譜面に副題を付けたい。

**得られるもの**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

欠けているスコアサブタイトルを追加し、サポートされている OSTFP パートナーをリバンドします。

~~~typescript
addOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方** `await addOstfpScoreSubtitle(source, expected, subtitle, limits)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6055) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**使う場面**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

候補者チェックポイントを追加し、影響を受けた証拠を明示的に再確認する。

~~~typescript
appendCandidateHistorySnapshotAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方** `await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3564) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[EN](../../../../en/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [ES](../../../../es/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#assessostfpnativerestore)

**使う場面**　別ホストでプラグインの保存状態を復元する前に条件を調べたい。

**得られるもの**　元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

ホストが観測したレンダラーを、有効な保存済みデバイスと照合済みのアーカイブに結び付けます。

~~~typescript
assessOstfpNativeRestore(project: OstfpInspection<CoreReadVersion>, request: OstfpNativeRestoreRequest): Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...
~~~

**呼び出し方** `await assessOstfpNativeRestore(project, request)`

**戻り値** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[宣言](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [操作の契約](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [実際の呼び出し](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#attachdraftpackageevidence)

**使う場面**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

著作および ZIP アイデンティティを結びつけることなく、アクティブなプロジェクト証明書を追加します。

~~~typescript
attachDraftPackageEvidence(source: Uint8Array, limits: OstfpLimits, role: PackageEvidenceRole, id: string, path: string, maxDocumentBytes: number): Promise<ByteSequence>
~~~

**呼び出し方** `await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3519) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#audiomodelplaybackerror)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
AudioModelPlaybackError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(readonly reason: "selection-conflict" \| "unresolved-plan" \| "participant-mute-automation", readonly renderId: string, readonly editPlanId: string, readonly sourceTick: number, readonly interval?: Readonly<{ planId: string; visitId: string; startTick: number; endTick: number }>): AudioModelPlaybackError` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L5750) · [操作の契約](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[EN](../../../../en/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [ES](../../../../es/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#bindostfpproductionwave)

**使う場面**　パッケージに未束縛の元のWAVを再び利用できるようにしたい。

**得られるもの**　元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

未束縛のProduction音声素材に対し、元のPCM WAVEを照合して保存候補を作ります。

~~~typescript
bindOstfpProductionWave(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, resourceId: string, assetId: string, memberPath: string, wav: Uint8Array, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方** `await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [操作の契約](../../API_REFERENCE.md#bind-the-original-production-wav) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection)

**使う場面**　指定したVisitをTake Groupの既定のCompに戻したい。

**得られるもの**　Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

有限Visitの指定を解除し、Take Groupに保存された選択で再生する。

~~~typescript
clearOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方** `await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [操作の契約](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## CoreSourceFramePosition

[EN](../../../../en/sdk/reference/typescript/archive.md#coresourceframeposition) · [ES](../../../../es/sdk/reference/typescript/archive.md#coresourceframeposition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#coresourceframeposition)

**使う場面**　音声のイベントが半フレームの前後どちらに置かれたか知りたい。

**得られるもの**　Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

1つのSource Tick、正確なフレームの既約分数、半フレームを偶数側に丸めたサンプル位置です。

~~~typescript
CoreSourceFramePosition
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `sourceTick: number` | — |
| `numerator: string` | 正確なフレーム位置の既約分数を表す分子と分母です。10進文字列で返します。 |
| `denominator: string` | — |
| `sampleFrame: number` | 最も近いサンプル位置。ちょうど半フレームなら偶数側に丸めます。 |

**この型を使う操作** [readCoreSourceFramePositions](archive.md#readcoresourceframepositions)

[宣言](../../../../../../sdk/typescript/src/package.ts#L1527)

## CoreSourceTickPosition

[EN](../../../../en/sdk/reference/typescript/archive.md#coresourcetickposition) · [ES](../../../../es/sdk/reference/typescript/archive.md#coresourcetickposition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#coresourcetickposition)

**使う場面**　音声イベントがスコアのどのTickの間にあるか確認したい。

**得られるもの**　音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

音声フレームのオフセットと、対応するSource Tickの正確な既約分数です。

~~~typescript
CoreSourceTickPosition
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `audioFrame: number` | — |
| `numerator: string` | — |
| `denominator: string` | — |

**この型を使う操作** [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions)

[宣言](../../../../../../sdk/typescript/src/package.ts#L1595)

## DraftAudioModelDeferredRender

[EN](../../../../en/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftAudioModelDeferredRender
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `renderId: string` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `blockedBy: DraftAudioModelDiagnostic` | — |

**この型を使う操作** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[宣言](../../../../../../sdk/typescript/src/package.ts#L3457)

## DraftAudioModelDiagnostic

[EN](../../../../en/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftAudioModelDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

**この型を使う操作** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[宣言](../../../../../../sdk/typescript/src/package.ts#L3452)

## DraftBoundTrackFreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftboundtrackfreeze)

**使う場面**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftBoundTrackFreeze
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: readonly ("unbound-render" \| "unsupported-pcm" \| "pcm-declaration-mismatch" \| "timing-unavailable" \| "render-length-mismatch")[]` | — |
| `observedFrameCount: number \| null` | — |
| `expectedFrameCount: number \| null` | — |

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L36)

## DraftOstfpTrackFreezeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection)

**使う場面**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftOstfpTrackFreezeInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `productionPath: string` | — |
| `records: readonly DraftBoundTrackFreeze[]` | — |

**この型を使う操作** [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes)

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L44)

## DraftScoreMetadataEditOptions

[EN](../../../../en/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions)

**使う場面**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~typescript
DraftScoreMetadataEditOptions
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `reissueAudioRenders?: boolean` | — |

**この型を使う操作** [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) · [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)

[宣言](../../../../../../sdk/typescript/src/package.ts#L3594)

## DraftTrackFreezeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezeinspection)

**使う場面**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftTrackFreezeInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `records: readonly DraftTrackFreezeRecordInspection[]` | — |

**この型を使う操作** [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes)

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L31)

## DraftTrackFreezeRecordInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection)

**使う場面**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftTrackFreezeRecordInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `scoreSha256: string` | — |
| `inputProjectSha256: string` | — |
| `issues: readonly ( "missing-channel" \| "ambiguous-channel" \| "ineligible-channel" \| "stale-score" \| "missing-render-asset" \| "ambiguous-render-asset" \| "invalid-render-declaration" \| "channel-count-mismatch" )[]` | — |

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L19)

## DraftTrackFreezeRequest

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezerequest)

**使う場面**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftTrackFreezeRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `inputProjectSha256: string` | — |

**この型を使う操作** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L50)

## DraftTrackFreezeStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezestaging)

**使う場面**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftTrackFreezeStaging
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**この型を使う操作** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L57)

## DraftTrackUnfreezeAllStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging)

**使う場面**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftTrackUnfreezeAllStaging
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: readonly DraftTrackFreezeRecordInspection[]` | — |

**この型を使う操作** [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall)

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L69)

## DraftTrackUnfreezeStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackunfreezestaging)

**使う場面**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
DraftTrackUnfreezeStaging
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| null` | — |

**この型を使う操作** [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze)

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L63)

## EditionOstfpPreflight

[EN](../../../../en/sdk/reference/typescript/archive.md#editionostfppreflight) · [ES](../../../../es/sdk/reference/typescript/archive.md#editionostfppreflight) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#editionostfppreflight)

**使う場面**　OSTFPを開く前に、利用できる操作と追加検証を知りたい。

**得られるもの**　原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

製品非依存の事前判定です。試聴は保存済みの代替音声を対象とします。

~~~typescript
EditionOstfpPreflight
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `version: 1` | — |
| `originalIdentity: ArtifactIdentity \| null` | — |
| `declaredVersions: Readonly<{ package: string; score: string }> \| null` | Manifestが宣言する版の組です。対応状況と検証結果は操作別の判定を参照します。 |
| `documentVersions: Readonly<{ package: string; score: string; documents: readonly Readonly<{ path: string; family: string; version: string }>[]; }> \| null` | — |
| `scoreOverview?: Readonly<{ memberPath: string; version: "6.0.0"; title: string; ppq: number; identity: Readonly<ArtifactIdentity>; }> \| null` | 個別に照合したスコアの概要です。明示的に指定した場合にだけ含まれます。 |
| `verifiedExternalAssets?: readonly Readonly<{ id: string; pointer: string; identity: Readonly<ArtifactIdentity>; }>[]` | 提供されたバイト列がManifestの宣言に一致した素材。Manifestの記載順です。 |
| `operations: Readonly<Record<"read" \| "preserve" \| "edit" \| "preview" \| "offlineRender" \| "realTime", Operation> & { readScore?: Operation }>` | — |
| `retainedAudioCandidates: readonly Readonly<{ id: string; deviceId: string; graphId: string; assetId: string; assetStatus: string; savedRegionIds: readonly string[]; relationship: string \| null; issues: readonly string[]; }>[]` | — |
| `findings: readonly Finding[]` | — |

**この型を使う操作** [preflightEditionOstfp](archive.md#preflighteditionostfp)

[宣言](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L109)

## EditionOstfpValidationReport

[EN](../../../../en/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [ES](../../../../es/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#editionostfpvalidationreport)

**使う場面**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

6.0パッケージを対象とした範囲付き検査の結果と、特定できた位置。

~~~typescript
EditionOstfpValidationReport
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: OstfpInspection<"6.0.0"> \| null` | — |
| `diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string }>[]` | — |
| `error: Readonly<Diagnostic> \| null` | — |
| `errorMemberPath: string \| null` | — |
| `errorPointer: string \| null` | — |
| `errorTargetId?: string` | 利用可能な場合、プライマリエラーによって名前付けられたリソース、アセット、ドキュメントを識別します。 |

**この型を使う操作** [validateEditionOstfp](archive.md#validateeditionostfp)

[宣言](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L16)

## extractOstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal)

**使う場面**　取り込み時に保存した外部形式の原本を取り出したい。

**得られるもの**　指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

バイトを変換せずに、明確に保存されたオリジナルを抽出します。

~~~typescript
extractOstfpInterchangeOriginal(source: Uint8Array, limits: OstfpLimits, sourceId: string): Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方** `await extractOstfpInterchangeOriginal(source, limits, sourceId)`

**戻り値** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3208) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint)

**使う場面**　空いているSource Tickにデバイスのステップオートメーション点を追加したい。

**得られるもの**　元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みのデバイス用ステップレーンの空いているSource Tickに、正規化値の点を一つ追加する準備を行う。

~~~typescript
insertOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**呼び出し方** `await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6744) · [操作の契約](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

デフォルトオーディオコンピュータの選択を変更する前に保存されたレンダー参照をチェックします。

~~~typescript
inspectCandidateAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**呼び出し方** `await inspectCandidateAudioCompSelection(source, limits, groupId, compId)`

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6514) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes)

**使う場面**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

プロジェクトを再生・書き換えせず、フリーズ草案内のレンダーと期待フレーム数を照合します。

~~~typescript
inspectDraftOstfpTrackFreezes(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftOstfpTrackFreezeInspection>
~~~

**呼び出し方** `await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)`

**戻り値** `Promise<DraftOstfpTrackFreezeInspection>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [操作の契約](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes)

**使う場面**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存済みの草案フリーズ記録を、宣言されたProductionの入力と別途確認したスコアのダイジェストに照合します。

~~~typescript
inspectDraftTrackFreezes(source: Uint8Array, maxByteLength: number, activeScoreSha256: string): DraftTrackFreezeInspection
~~~

**呼び出し方** `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)`

**戻り値** `DraftTrackFreezeInspection`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [操作の契約](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#inspecteditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspecteditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspecteditionostfp)

**使う場面**　正式版の6.0プロジェクトを、関連文書を含めて開きたい。

**得られるもの**　Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

読書のみ検査のためのエディションパッケージを開く、サポートされているすべての同伴フォームを含む。

~~~typescript
inspectEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**呼び出し方** `await inspectEditionOstfp(source, limits, externalAssets)`

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3404) · [操作の契約](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate)

**使う場面**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

M5候補パッケージを開設し、同伴契約の範囲内で開設します。

~~~typescript
inspectNativeOstfpCandidate(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**呼び出し方** `await inspectNativeOstfpCandidate(source, limits)`

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3398) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectnativeostfpdraft)

**使う場面**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクト1パッケージを開いて、正確な外部および歴史のメンバーバイトを保存します。

~~~typescript
inspectNativeOstfpDraft(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>
~~~

**呼び出し方** `await inspectNativeOstfpDraft(source, limits)`

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3392) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfp)

**使う場面**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ディスクに書き込まない限りマニフェスト 1.4.0 / スコア 5.4.0 パッケージをチェックします。

~~~typescript
inspectOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OpenedOstfp>
~~~

**呼び出し方** `await inspectOstfp(source, limits)`

**戻り値** `Promise<OpenedOstfp>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3146) · [操作の契約](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存する前に固定 OSTFP 1.4.0 Audio Comp 選択をチェックします。

~~~typescript
inspectOstfpAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**呼び出し方** `await inspectOstfpAudioCompSelection(source, limits, groupId, compId)`

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6521) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfphostinventory)

**使う場面**　読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。

**得られるもの**　受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

保存されたバージョン組み合わせと検証された OSTFP のローカルバージョンターゲットを返します。

~~~typescript
inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>): Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>
~~~

**呼び出し方** `await inspectOstfpHostInventory(project)`

**戻り値** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[宣言](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpmigrationsource)

**使う場面**　旧版プロジェクトを移行してよいか事前に調べたい。

**得られるもの**　譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

オリジナルのパッケージバイトやバージョンを変更せずに移行入力をチェックします。

~~~typescript
inspectOstfpMigrationSource(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**呼び出し方** `await inspectOstfpMigrationSource(source, limits)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4871) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpprefix)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

最初の2つの地元記録を認識する。メンバーを引き出すことなく入力を維持します。

~~~typescript
inspectOstfpPrefix(source: Uint8Array, maxByteLength: number): OstfpPrefixInspection
~~~

**呼び出し方** `inspectOstfpPrefix(source, maxByteLength)`

**戻り値** `OstfpPrefixInspection`

[宣言](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension)

**使う場面**　制作セッションのホスト拡張を扱えるアダプターへ渡したい。

**得られるもの**　対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

パッケージまたはそのソースバイトを変更せずに1つのオープン生産ホスト拡張子を読む。

~~~typescript
inspectOstfpProductionHostExtension(source: Uint8Array, limits: OstfpLimits, namespace: string, version: string, options: { readonly candidate?: boolean } = {}): Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>
~~~

**呼び出し方** `await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)`

**戻り値** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6341) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfptoolseditscope)

**使う場面**　ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい。

**得られるもの**　OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

編集の依存関係を検査します。規格版パッケージでは、許可された外部素材のバイト列を指定できます。

~~~typescript
inspectOstfpToolsEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**呼び出し方** `await inspectOstfpToolsEditScope(source, limits, options)`

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6309) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

スピード編集を提案する前に、パッケージと同僚のレビュー要件をチェックします。

~~~typescript
inspectOstfpVelocityEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**呼び出し方** `await inspectOstfpVelocityEditScope(source, limits, options)`

**戻り値** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6331) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset)

**使う場面**　別途入手した音素材がプロジェクトの求めるファイルか確認したい。

**得られるもの**　ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

承認後、ホストが提供するチェックバイトは、URIを押し付けることなく。

~~~typescript
inspectSuppliedOstfpExternalAsset(project: OstfpInspection<CoreReadVersion>, assetId: string, source: Uint8Array, maxByteLength: number): Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>
~~~

**呼び出し方** `await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)`

**戻り値** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[宣言](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate)

**使う場面**　既存プロジェクトにコード候補を反映した別のOSTFPを作りたい。

**得られるもの**　OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

和声候補と元のZIPの同一性を照合し、新しいOSTFP 2.0を返します。

~~~typescript
materializeOstfpHarmonyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate): Promise<ByteSequence>
~~~

**呼び出し方** `await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6161) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate)

**使う場面**　メロディー候補を既存プロジェクトのクリップに反映したい。

**得られるもの**　元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

1つのクリップにメロディーを追加し、ミキサー経路だけのProductionの参照を結び直した別のOSTFP 2.0を返します。

~~~typescript
materializeOstfpMelodyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate): Promise<ByteSequence>
~~~

**呼び出し方** `await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6174) · [操作の契約](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate)

**使う場面**　3パートのフレーズを一度に既存プロジェクトへ反映したい。

**得られるもの**　元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

検証済みの3パートを含むOSTFP 2.0を返し、ルーティングのみのProductionの参照を更新します。

~~~typescript
materializeOstfpPhraseCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate): Promise<ByteSequence>
~~~

**呼び出し方** `await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6187) · [操作の契約](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L160)

## OpenedOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#openedostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#openedostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#openedostfp)

**使う場面**　読み込んだプロジェクトから音声フレームやサイドチェーンを調べたい。

**得られるもの**　原本と参照を保持し、読込結果から音声フレームの対応とサイドチェーン経路を調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ソースフレーム計算とサイドチェーンの経路検査を提供するパッケージの読込結果。

~~~typescript
OpenedOstfp
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `inspectFitAudioRegionFrame(regionId: string, sourceTick: number, maxChecks: number): OstfpFitAudioRegionFrame` | fitリージョンの指定Source Tickから、元素材の正確なフレーム位置と音程方針を取得する。 素材が結び付いたfitリージョンについて、範囲内のSource Tickから正確な素材フレーム位置を読む。 |
| `inspectPlanSourceTicks(planId: string, outputFrames: readonly number[], sampleRateHz: number, maxChecks: number): readonly OstfpPlanSourceTick[]` | 有限Planの出力フレームを、Visitと元のSource Tickに対応付ける。 順序付き有限Planの開始から数えた出力フレームを、元の正確なSource Tickへ対応付ける。 |
| `inspectFitAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly OstfpFitAudioRegionFrame["sourceFrame"][]` | 整数または分数のSource Tickをまとめて指定し、fitリージョンの素材フレーム位置を入力順に取得する。 素材が結び付いたリージョンを一度だけ探索し、整数または分数のSource Tickを入力順に変換する。 |
| `inspectNativeAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly (OstfpPlanSourceTick["sourceTick"] \| null)[]` | Source Tickをネイティブ素材のクロップ範囲に対応付ける。素材フレームがない位置にはnullを返す。 |
| `inspectNativeAudioRegionPlacement(regionId: string, maxChecks: number): OstfpNativeAudioRegionPlacement` | — |
| `inspectNativeAudioRegionPlacements(regionIds: readonly string[], maxChecks: number): readonly OstfpNativeAudioRegionPlacement[]` | — |
| `inspectProductionSidechain(connectionId: string): OstfpProductionSidechain` | — |
| `inspectProductionSidechains(deviceId: string): readonly OstfpProductionSidechain[]` | — |
| `inspectNativeSidechainBinding(connectionId: string, port: OstfpNativeSidechainPort): OstfpNativeSidechainBindingStatus` | — |

**この型を使う操作** [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [inspectOstfp](archive.md#inspectostfp) · [makeFullProjectInventory](exchange.md#makefullprojectinventory) · [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory)

[宣言](../../../../../../sdk/typescript/src/package.ts#L429)

## openProject

[EN](../../../../en/sdk/reference/typescript/archive.md#openproject) · [ES](../../../../es/sdk/reference/typescript/archive.md#openproject) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#openproject)

**使う場面**　利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい。

**得られるもの**　バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

バイトと宣言されたエディションで独自のスコアまたはSTFPを開きます。

~~~typescript
openProject(source: Uint8Array, limits: OstfpLimits): Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**呼び出し方** `await openProject(source, limits)`

**戻り値** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3174) · [操作の契約](../../API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpAudioCropCheck

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiocropcheck)

**使う場面**　採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。

**得られるもの**　候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpAudioCropCheck
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `groupId: string` | — |
| `compId: string` | — |
| `outputRegionId: string` | — |
| `candidateRegionId: string \| null` | — |
| `status: "exact" \| "differs" \| "unresolved"` | — |
| `gainStatus: "exact" \| "differs" \| "unresolved"` | — |
| `fadeStatus: "exact" \| "differs" \| "unrepresentable" \| "unresolved"` | — |
| `idealFrameRange: Readonly<{ start: Readonly<{ numerator: string; denominator: string }>; end: Readonly<{ numerator: string; denominator: string }>; }> \| null` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L239)

## OstfpAudioSelectionDiagnostic

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic)

**使う場面**　採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。

**得られるもの**　候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpAudioSelectionDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: "missing-region" \| "conflicting-region" \| "invalid-take-group-channel" \| "missing-active-comp" \| "managed-region-automation" \| "duplicate-visit-override" \| "unresolved-finite-visit" \| "invalid-visit-source" \| "visit-override-outside-group" \| "unresolved-visit-comp" \| AudioTransitionCode \| AudioMemberCode \| AudioCropDiagnosticCode \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `subjectId: string` | — |
| `cropCheck?: OstfpAudioCropCheck` | — |

**この型を使う操作** [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) · [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups)

[宣言](../../../../../../sdk/typescript/src/package.ts#L158)

## OstfpAudioVisitInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection)

**使う場面**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpAudioVisitInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `cropChecks: readonly OstfpAudioCropCheck[]` | — |
| `groups: readonly { readonly groupId: string; readonly compId: string \| null; readonly source: "saved" \| "visit" }[]` | — |
| `segments: readonly OstfpAudioVisitSegment[]` | — |
| `slices: readonly OstfpAudioVisitSlice[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L253)

## OstfpAudioVisitSegment

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment)

**使う場面**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpAudioVisitSegment
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `sourceStartTick: number` | — |
| `sourceEndTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `entry: "visit-entry" \| "continuous" \| "hard-cut"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L205)

## OstfpAudioVisitSlice

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitslice)

**使う場面**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpAudioVisitSlice
~~~

**公開メンバー**

| 宣言 | 説明 |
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

[宣言](../../../../../../sdk/typescript/src/package.ts#L222)

## OstfpAutomationValue

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpautomationvalue)

**使う場面**　再生カーソルの位置でどのパラメーター値を使うか表示したい。

**得られるもの**　レーン、制御先、値の出典と評価値を対応付けて扱える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpAutomationValue
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `laneId: string` | — |
| `targetKind: string` | — |
| `targetId: string` | — |
| `parameter: string` | — |
| `source: "static" \| "point" \| "linear" \| "held" \| "unresolved-baseline" \| "outside-region"` | — |
| `value: number \| boolean \| null` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L274)

## OstfpFitAudioRegionFrame

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe)

**使う場面**　fitリージョンの再生位置を波形のカーソルに対応付けたい。

**得られるもの**　元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

保存されたSource Tickにおける、素材が結び付いたfit Audio Regionの正確な素材フレーム位置。

~~~typescript
OstfpFitAudioRegionFrame
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sourceTick: number` | — |
| `sourceFrame: Readonly<{ numerator: string; denominator: string }>` | — |
| `pitchPolicy: "followRate" \| "preserve"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L1545) · [操作の契約](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFixedVisitEvents

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpfixedvisitevents)

**使う場面**　有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。

**得られるもの**　Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpFixedVisitEvents
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `midiEntryPrograms: readonly OstfpMidiEntryProgram[]` | — |
| `midiEntryState: readonly OstfpMidiEntryState[]` | — |
| `midiEntryOrder: readonly OstfpMidiEntryOrder[]` | — |
| `midiEntryWarnings: readonly OstfpMidiEntryWarning[]` | — |
| `gates: readonly { readonly trackId: string; readonly clipId: string; readonly noteId: string; readonly sourceAttackTick: number; readonly sourceReleaseTick: number; readonly onset: boolean; readonly cut: boolean; readonly conditional: boolean }[]` | — |
| `midiEvents: readonly { readonly trackId: string; readonly clipId: string; readonly eventId: string; readonly targetNoteId: string \| null; readonly status: "untargeted" \| "target-not-active" \| "conditional-target" \| "target-active" }[]` | — |
| `unsupportedTrackIds: readonly string[]` | — |
| `clipChoiceDependencyDiagnostics: readonly CoreTakeGroupDiagnostic[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L371)

## OstfpInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpinspection)

**使う場面**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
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
| `resolveExternalAsset(assetId: string): ByteSequence` | ホストが渡したManifest外部素材の照合済みスナップショットを返します。 |
| `readMember(path: string): ByteSequence` | パッケージ内のファイルを指定パスで読み出す。 |
| `resolveResource(documentPath: string, resourceKind: string, resourceId: string): ByteSequence` | 文書が参照する素材を特定して利用する。 |

**この型を使う操作** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) · [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) · [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) · [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) · [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext)

[宣言](../../../../../../sdk/typescript/src/package.ts#L394) · [操作の契約](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpLimits

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfplimits) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfplimits) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfplimits)

**使う場面**　大きすぎるプロジェクトを開く際のメモリ使用を制限したい。

**得られるもの**　アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpLimits
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `maxArchiveBytes: number` | — |
| `maxMembers: number` | — |
| `maxExpandedBytes: number` | — |

**この型を使う操作** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)

[宣言](../../../../../../sdk/typescript/src/zip.ts#L18) · [操作の契約](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpliveaudioinspection)

**使う場面**　演奏時に手動指定や起動順などの条件でテイクを選びたい。

**得られるもの**　ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpLiveAudioInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `groupId: string` | — |
| `compId: string \| null` | — |
| `source: "saved" \| "manual" \| "cycle" \| "random" \| "weighted" \| "fallback"` | — |
| `fallbackReason: "unknown-manual-comp" \| "missing-launch-index" \| "missing-unit-draw" \| null` | — |
| `regionIds: readonly string[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L266)

## OstfpLiveAudioOptions

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpliveaudiooptions)

**使う場面**　演奏時に手動指定や起動順などの条件でテイクを選びたい。

**得られるもの**　ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpLiveAudioOptions
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `manualCompId?: string \| null` | — |
| `launchIndex?: number` | — |
| `unitDraw?: number` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L260)

## OstfpMidiEntryOrder

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientryorder)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpMidiEntryOrder
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: number \| null` | — |
| `order: number` | — |
| `value: number` | — |
| `orderStatus: "unique-key" \| "tied-key" \| "unresolved-route"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L346)

## OstfpMidiEntryProgram

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientryprogram)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpMidiEntryProgram
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bankMsb: number \| null` | — |
| `bankLsb: number \| null` | — |
| `status: "explicit" \| "missing-bank" \| "ambiguous-order"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L364)

## OstfpMidiEntryState

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientrystate)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpMidiEntryState
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `busId: string` | — |
| `channel: number` | — |
| `eventType: OstfpMidiEntryWarning["eventType"]` | — |
| `controller: number \| null` | — |
| `sourceEntryTick: number` | — |
| `value: number \| null` | — |
| `status: "explicit" \| "tied-key"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L354)

## OstfpMidiEntryWarning

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientrywarning)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpMidiEntryWarning
~~~

**公開メンバー**

| 宣言 | 説明 |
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

[宣言](../../../../../../sdk/typescript/src/package.ts#L333)

## OstfpNativeAudioRegionPlacement

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement)

**使う場面**　保存したリージョンを元の素材と正確な時刻に配置したい。

**得られるもの**　参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

保存したネイティブAudio Regionの正確な位置と、束縛された素材の切り出し範囲。

~~~typescript
OstfpNativeAudioRegionPlacement
~~~

**公開メンバー**

| 宣言 | 説明 |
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

[宣言](../../../../../../sdk/typescript/src/package.ts#L1556) · [操作の契約](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativephase) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativephase) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativephase)

**使う場面**　音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。

**得られるもの**　開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
type OstfpNativePhase = Readonly<{ mode: "native"; sourceStartFrame: number; sourceFrameCount: number; } & ( { status: "missing-sample-rate" | "invalid-tempo-map" | "missing-tempo" | "precision-limit" } | { status: "integrated"; start: { readonly numerator: string; readonly denominator: string }; end: { readonly numerator: string; readonly denominator: string }; exhaustion: "exhausted-at-entry" | "reaches-window-end" | "within-window" } )>
~~~

[宣言](../../../../../../sdk/typescript/src/package.ts#L213)

## OstfpNativeRestoreRequest

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativerestorerequest)

**使う場面**　別ホストでプラグインの保存状態を復元する前に条件を調べたい。

**得られるもの**　元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpNativeRestoreRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `channelId: string` | — |
| `deviceId: string` | — |
| `expectedArchiveSha256: string` | — |
| `renderer: { readonly format: string; readonly pluginId: string; readonly version?: string; readonly namespace?: string; } \| null` | — |

**この型を使う操作** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore)

[宣言](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L5)

## OstfpNativeSidechainBindingStatus

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus)

**使う場面**　保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい。

**得られるもの**　デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
type OstfpNativeSidechainBindingStatus = "device-mismatch" | "port-mismatch" | "width-mismatch" | "disabled" | "matched"
~~~

[宣言](../../../../../../sdk/typescript/src/package.ts#L459)

## OstfpNativeSidechainPort

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativesidechainport)

**使う場面**　保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい。

**得られるもの**　デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

ホストアダプターがロード済みデバイスで観測したサイドチェーン入力です。

~~~typescript
OstfpNativeSidechainPort
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `deviceId: string` | — |
| `format: "clap" \| "vst3" \| "au"` | — |
| `pluginId: string` | — |
| `portId: string` | — |
| `channels: number` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L451) · [操作の契約](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativestateinspection)

**使う場面**　保存済みのプラグイン状態を復元するのに必要な素材を探したい。

**得られるもの**　デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpNativeStateInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `deviceId: string` | — |
| `assetId: string` | — |
| `requiredBySavedSelection: boolean` | — |
| `status: OstfpStoredAssetStatus \| "missing-plugin"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L180)

## OstfpPlanSourceTick

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplansourcetick)

**使う場面**　反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい。

**得られるもの**　Visitと区間を特定し、丸めていないSource Tickを得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

順序付き有限Planの出力フレームに対応する元のSource Tick。

~~~typescript
OstfpPlanSourceTick
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `outputFrame: number` | — |
| `visitId: string` | — |
| `segmentIndex: number` | — |
| `sourceTick: Readonly<{ numerator: string; denominator: string }>` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L1537) · [操作の契約](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackatinspection)

**使う場面**　特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。

**得られるもの**　その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpPlaybackAtInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `sourceTick: number` | — |
| `regions: readonly OstfpPlaybackAtRegion[]` | — |
| `deviceStates: readonly { readonly deviceId: string; readonly enabled: boolean; readonly bypass: boolean }[]` | — |
| `portableDevices: readonly OstfpPortableDeviceInspection[]` | — |
| `nativeStateRequirements: readonly Pick<OstfpNativeStateInspection, "deviceId" \| "assetId" \| "status">[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L311)

## OstfpPlaybackAtRegion

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackatregion)

**使う場面**　特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。

**得られるもの**　その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpPlaybackAtRegion
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `assetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `regionMuted: boolean` | — |
| `channelMuted: boolean \| null` | — |
| `status: OstfpPlaybackRegionInspection["status"]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L283)

## OstfpPlaybackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackinspection)

**使う場面**　開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。

**得られるもの**　保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpPlaybackInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `selectionDiagnostics: readonly OstfpAudioSelectionDiagnostic[]` | — |
| `regions: readonly OstfpPlaybackRegionInspection[]` | — |
| `selectionIssues: readonly string[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L172)

## OstfpPlaybackRegionInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection)

**使う場面**　開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。

**得られるもの**　保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpPlaybackRegionInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `sourceAssetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `status: "not-required" \| "selection-conflict" \| "invalid-channel" \| "undeclared" \| "wrong-kind" \| "source-frame-range" \| "bound" \| "unbound"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L150)

## OstfpPlaybackRouteAt

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackrouteat)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpPlaybackRouteAt
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `gate: "passes" \| "disabled" \| "muted" \| "unresolved"` | — |
| `tapPoint: "preFader" \| "postFader" \| null` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L293)

## OstfpPlaybackRoutingAt

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackroutingat)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpPlaybackRoutingAt
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `solo: OstfpSoloInspection \| null` | — |
| `edges: readonly OstfpPlaybackRouteAt[]` | — |
| `masterPathChannelIds: readonly string[] \| null` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L305)

## OstfpPortableDeviceInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection)

**使う場面**　デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。

**得られるもの**　出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~typescript
OstfpPortableDeviceInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `routing: OstfpPortableRoutingInspection \| null` | — |
| `deviceId: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `graphId: string \| null` | — |
| `status: "disabled" \| "missing-graph" \| "role-mismatch" \| "missing-production-pin" \| "invalid-connections" \| "instantaneous-cycle" \| "mapped"` | — |
| `outputNodeIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L123)

## OstfpPortableRoutingInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpportableroutinginspection)

**使う場面**　デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。

**得られるもの**　出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~typescript
OstfpPortableRoutingInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `channelId: string \| null` | — |
| `slotStatus: "missing-slot" \| "ambiguous-slot" \| "slot-width-mismatch" \| "mapped"` | — |
| `sidechains: readonly OstfpSidechainInspection[]` | — |
| `missingRequiredSidechainPortIds: readonly string[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L116)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpprefixinspection)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpPrefixInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `scope: "local-header-prefix"` | — |

**この型を使う操作** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[宣言](../../../../../../sdk/typescript/src/ostfp.ts#L3)

## OstfpProductionDeviceSlot

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot)

**使う場面**　ミキサーのエフェクト列を保存時の順番と状態で表示したい。

**得られるもの**　各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpProductionDeviceSlot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `deviceId: string` | — |
| `role: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `onUnavailable: "reportAndPreserve" \| "preserveAndBypass" \| "preserveAndSilence" \| null` | — |
| `plugin: Readonly<RecordValue> \| null` | — |
| `state: OstfpNativeStateInspection \| null` | — |
| `stateBytes: ByteSequence \| null` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L479)

## OstfpProductionRoute

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionroute) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionroute) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionroute)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpProductionRoute
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `kind: "output" \| "send" \| "sidechain"` | — |
| `sourceChannelId: string` | — |
| `targetChannelId: string` | — |
| `enabled: boolean` | — |
| `id?: string` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L134)

## OstfpProductionRoutingInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpProductionRoutingInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `edges: readonly OstfpProductionRoute[]` | — |
| `issues: readonly { readonly path: string; readonly code: string }[]` | — |
| `cycleStatus: "detected" \| "indeterminate" \| "not-detected"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L142)

## OstfpProductionSidechain

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionsidechain)

**使う場面**　保存済みのサイドチェーンの信号源とゲイン・パンを取得したい。

**得られるもの**　接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

解決済みの Production 経路における保存済み接続、送信先、送信元の設定です。

~~~typescript
OstfpProductionSidechain
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `sourceChannels: 1 \| 2` | — |
| `sourceGainDb: number` | — |
| `sourcePan?: number` | Productionチャンネルで宣言された送信元のパン。 |
| `sourceMuted: boolean` | — |
| `targetChannelId: string` | — |
| `targetDeviceId: string` | — |
| `targetPortId: string` | — |
| `tapPoint: "preFader" \| "postFader"` | — |
| `followMute: boolean` | — |
| `gainDb: number` | — |
| `enabled: boolean` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L462) · [操作の契約](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection)

**使う場面**　プラグインを使えない環境で、保存された代替レンダーを探したい。

**得られるもの**　どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpRenderAlternativeInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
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

[宣言](../../../../../../sdk/typescript/src/package.ts#L187)

## OstfpResourceMetadataIssue

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue)

**使う場面**　グラフや付属文書から指した素材が使えない理由を調べたい。

**得られるもの**　参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
type OstfpResourceMetadataIssue = | "coefficient-byte-length" | "sample-rate" | "audio-channels" | "source-frame-range" | "sample-loop-range"
~~~

[宣言](../../../../../../sdk/typescript/src/package.ts#L90)

## OstfpResourceUseInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpresourceuseinspection)

**使う場面**　グラフや付属文書から指した素材が使えない理由を調べたい。

**得られるもの**　参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpResourceUseInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `dspGraphId: string \| null` | — |
| `metadataIssues: readonly OstfpResourceMetadataIssue[]` | — |
| `documentPath: string` | — |
| `sourcePointer: string` | — |
| `targetDocumentPath: string \| null` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |
| `status: "bound" \| "unbound" \| "undeclared" \| "wrong-kind" \| "missing-production" \| "missing-production-pin"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L97)

## OstfpScoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview)

**使う場面**　既存の副題の変更を確定前に見たい。

**得られるもの**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアサブタイトルを置き換えるためのプレビュー。

~~~typescript
OstfpScoreSubtitleEditPreview
~~~

**この型を使う操作** [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)

[宣言](../../../../../../sdk/typescript/src/package.ts#L4965)

## OstfpScoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview)

**使う場面**　副題の有無を変える際に変更を事前確認したい。

**得られるもの**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアサブタイトルを追加または削除するためのプレビュー。

~~~typescript
OstfpScoreSubtitlePresenceEditPreview
~~~

**この型を使う操作** [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) · [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)

[宣言](../../../../../../sdk/typescript/src/package.ts#L4967)

## OstfpScoreTitleEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアタイトルの代わりについて。

~~~typescript
OstfpScoreTitleEditPreview
~~~

**この型を使う操作** [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)

[宣言](../../../../../../sdk/typescript/src/package.ts#L4964)

## OstfpScoreTitleImpact

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoretitleimpact)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpScoreTitleImpact
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |
| `targetPath: string` | — |
| `kind: "score-digest" \| "companion-digest" \| "production-digest"` | — |
| `currentSha256: string` | — |
| `resultingSha256?: string` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L4945)

## OstfpSidechainInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpsidechaininspection)

**使う場面**　ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。

**得られるもの**　選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpSidechainInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `targetPortId: string` | — |
| `enabled: boolean` | — |
| `status: "unknown-port" \| "duplicate-target" \| "invalid-target" \| "missing-source" \| "invalid-source" \| "width-mismatch" \| "disabled" \| "mapped"` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L108)

## OstfpSoloInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpsoloinspection)

**使う場面**　ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。

**得られるもの**　選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpSoloInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `active: boolean` | — |
| `selectedSourceChannelIds: readonly string[]` | — |
| `sourceChannelIdsWithMasterPath: readonly string[]` | — |
| `eligibleSidechainIds: readonly string[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L298)

## OstfpStoredRenderersInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection)

**使う場面**　プラグインを使えない環境で、保存された代替レンダーを探したい。

**得られるもの**　どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
OstfpStoredRenderersInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `nativeStates: readonly OstfpNativeStateInspection[]` | — |
| `alternatives: readonly OstfpRenderAlternativeInspection[]` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L200)

## OstfpVelocityEditReview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvelocityeditreview)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
OstfpVelocityEditReview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `documentPath: string` | — |
| `role: string` | — |
| `reasons: readonly string[]` | — |

**この型を使う操作** [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) · [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)

[宣言](../../../../../../sdk/typescript/src/package.ts#L6295)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
OstfpVelocityEditReviewError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(readonly reviews: readonly OstfpVelocityEditReview[]): OstfpVelocityEditReviewError` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L6301) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVisitPlaybackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection)

**使う場面**　同じ小節を再演したときのトラックごとの発音条件を知りたい。

**得られるもの**　Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpVisitPlaybackInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `fixedEvents: OstfpFixedVisitEvents` | — |
| `scoreTracks: readonly OstfpVisitScoreTrackInspection[]` | — |
| `visitTick: number` | — |
| `segmentIndex: number` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L385)

## OstfpVisitScoreTrackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection)

**使う場面**　同じ小節を再演したときのトラックごとの発音条件を知りたい。

**得られるもの**　Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
OstfpVisitScoreTrackInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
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

[宣言](../../../../../../sdk/typescript/src/package.ts#L320)

## packageScore

[EN](../../../../en/sdk/reference/typescript/archive.md#packagescore) · [ES](../../../../es/sdk/reference/typescript/archive.md#packagescore) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#packagescore)

**使う場面**　手元の単体譜面をプロジェクト形式で渡したい。

**得られるもの**　譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

独自のスコアから3メンバーのOSTFPを作成し、元のバイトを保存します。

~~~typescript
packageScore(source: Uint8Array, limits: OstfpLimits, projectId: string, title: string): Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**呼び出し方** `await packageScore(source, limits, projectId, title)`

**戻り値** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3153) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#preflighteditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#preflighteditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#preflighteditionostfp)

**使う場面**　OSTFPを開く前に、利用できる操作と追加検証を知りたい。

**得られるもの**　原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

開封可否と原本をバイト単位で保持できるかを確認します。オプションで照合済みスコアの概要も取得できます。

~~~typescript
preflightEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>, options: Readonly<{ includeScoreOverview?: boolean; expectedArchiveSha256?: string }> = {}): Promise<EditionOstfpPreflight>
~~~

**呼び出し方** `await preflightEditionOstfp(source, limits, externalAssets, options)`

**戻り値** `Promise<EditionOstfpPreflight>`

[宣言](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition)

**使う場面**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの**　追加操作のプレビューを得て、元の識別情報と照合できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

欠けているスコアサブタイトルを入力するパッケージの影響を予測します。

~~~typescript
previewOstfpScoreSubtitleAddition(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方** `await previewOstfpScoreSubtitleAddition(source, subtitle, limits)`

**戻り値** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5966) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit)

**使う場面**　既存の副題の変更を確定前に見たい。

**得られるもの**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

インベントリーは既存のスコアサブタイトルの置き換えによって影響される結合を消化します。

~~~typescript
previewOstfpScoreSubtitleEdit(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitleEditPreview>>
~~~

**呼び出し方** `await previewOstfpScoreSubtitleEdit(source, subtitle, limits)`

**戻り値** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5957) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval)

**使う場面**　副題の有無を変える際に変更を事前確認したい。

**得られるもの**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを削除するパッケージの影響を予測します。

~~~typescript
previewOstfpScoreSubtitleRemoval(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方** `await previewOstfpScoreSubtitleRemoval(source, limits)`

**戻り値** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5975) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoretitleedit)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアタイトル編集によって影響された検証された先住民の消化結合を記録します。

~~~typescript
previewOstfpScoreTitleEdit(source: Uint8Array, title: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreTitleEditPreview>>
~~~

**呼び出し方** `await previewOstfpScoreTitleEdit(source, title, limits)`

**戻り値** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L5948) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## ProductionWaveEvidenceReview

[EN](../../../../en/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [ES](../../../../es/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#productionwaveevidencereview)

**使う場面**　WAV束縛の前に確認済みプロジェクトを履歴へ保存したい。

**得られるもの**　保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~typescript
ProductionWaveEvidenceReview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `historyId: string` | — |
| `historyPath: string` | — |
| `newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>` | — |
| `maxDocumentBytes: number` | — |

**この型を使う操作** [bindOstfpProductionWave](archive.md#bindostfpproductionwave) · [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) · [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) · [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) · [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove)

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L11) · [操作の契約](../../API_REFERENCE.md#bind-the-original-production-wav)

## readCoreSourceFramePositions

[EN](../../../../en/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [ES](../../../../es/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readcoresourceframepositions)

**使う場面**　テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい。

**得られるもの**　元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

指定したサンプルレートで昇順のSource Tickを正確なフレーム分数と最も近いサンプル位置に変換します。ちょうど半フレームなら偶数側を選びます。

~~~typescript
readCoreSourceFramePositions(source: Uint8Array, sourceTicks: readonly number[], sampleRateHz: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceFramePosition[]
~~~

**呼び出し方** `readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)`

**戻り値** `readonly CoreSourceFramePosition[]`

[宣言](../../../../../../sdk/typescript/src/package.ts#L1569) · [操作の契約](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[EN](../../../../en/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [ES](../../../../es/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readcoresourcetickpositions)

**使う場面**　WAVの開始位置からノート候補をスコア上の時刻に合わせたい。

**得られるもの**　音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

指定したSource Tickを起点に、昇順の音声フレーム位置を記述されたテンポマップに沿って変換します。

~~~typescript
readCoreSourceTickPositions(source: Uint8Array, audioFrames: readonly number[], sampleRateHz: number, originSourceTick: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceTickPosition[]
~~~

**呼び出し方** `readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)`

**戻り値** `readonly CoreSourceTickPosition[]`

[宣言](../../../../../../sdk/typescript/src/package.ts#L1602) · [実際の呼び出し](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[EN](../../../../en/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [ES](../../../../es/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readostfpdocumentbytes)

**使う場面**　パッケージから特定のScoreや付属文書を原本のまま取り出したい。

**得られるもの**　宣言パスとダイジェストを照合した対象文書のバイト列を使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

独特に宣言されたスコアまたは同伴を読み、その正確に保存された道と消化によって読む。

~~~typescript
readOstfpDocumentBytes(source: Uint8Array, limits: OstfpLimits, path: string): Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>
~~~

**呼び出し方** `await readOstfpDocumentBytes(source, limits, path)`

**戻り値** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4847) · [操作の契約](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removecandidateproductionhostextension)

**使う場面**　プロジェクトから指定したホスト拡張だけを外したい。

**得られるもの**　一意に特定した拡張を取り除いたパッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

候補生産からユニークに特定されたホスト拡張子を削除します。

~~~typescript
removeCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string): Promise<ByteSequence>
~~~

**呼び出し方** `await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6880) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint)

**使う場面**　デバイスのステップオートメーション点を1点削除したい。

**得られるもの**　元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

点が二つ以上ある保存済みデバイス用ステップレーンから、一点を削除する準備を行う。

~~~typescript
removeOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number): Promise<ByteSequence>
~~~

**呼び出し方** `await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6752) · [操作の契約](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removeostfpscoresubtitle)

**使う場面**　保存済みの副題を取り除きたい。

**得られるもの**　副題のフィールドを削除した出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを削除し、サポートされた OSTFP パートナーをリバンドします。

~~~typescript
removeOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方** `await removeOstfpScoreSubtitle(source, expected, limits)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6062) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence)

**使う場面**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

候補者マニフェストのタイトルを編集し、明示的にその内蔵証拠を再現します。

~~~typescript
replaceCandidatePackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方** `await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3555) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension)

**使う場面**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

OSTFP 候補者の既存の無形の支払い負荷を、スコアを再結びつけることなく置き換える。

~~~typescript
replaceCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6842) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidatescoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スコアのタイトルを、スコアされたメタデータの再書き契約の範囲内で候補者 OSTFP に編集します。

~~~typescript
replaceCandidateScoreTitle(source: Uint8Array, limits: OstfpLimits, title: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方** `await replaceCandidateScoreTitle(source, limits, title)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3574) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence)

**使う場面**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

マニフェストのタイトルを編集し、あらゆる内蔵証拠を明確に再編します。

~~~typescript
replaceDraftPackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方** `await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3539) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence)

**使う場面**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

スコアのタイトルを編集し、許可された同伴を返し、証拠を再確認します。

~~~typescript
replaceDraftScoreTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方** `await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3546) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

新しい最低OSTFPを生成し、スコアタイトルが変更され、マニフェストの消化に合致します。

~~~typescript
replaceMinimalOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceMinimalOstfpScoreTitle(source, expected, title, limits)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6034) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint)

**使う場面**　デバイスの保存済みステップオートメーションを1点編集したい。

**得られるもの**　元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みのデバイス用ステップレーンで、既存のSource Tickにある正規化値の変更を準備する。

~~~typescript
replaceOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6736) · [操作の契約](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfppluginstate)

**使う場面**　既存のプラグインスロットに編集後の状態を保存したい。

**得られるもの**　元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

OSTFP 2.0で一つのスロットに専用で結び付いたネイティブプラグイン状態を差し替える準備を行う。

~~~typescript
replaceOstfpPluginState(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, channelId: string, deviceId: string, pluginFormat: "vst3" | "clap" | "au", pluginId: string, state: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6606) · [操作の契約](../../API_REFERENCE.md#replace-saved-plug-in-state) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle)

**使う場面**　保存済みの副題を新しい表記に直したい。

**得られるもの**　対象の副題を置き換えた出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを置き換え、サポートされている OSTFP パートナーをリバンクします。

~~~typescript
replaceOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6048) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpscoretitle)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

OSTFPでスコアタイトルを置き換え、すべての宣言された地元の資産と関連を保有します。

~~~typescript
replaceOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceOstfpScoreTitle(source, expected, title, limits)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6041) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpsidechaingain)

**使う場面**　コンプレッサーなどの検出入力に送る静的なゲインを保存したい。

**得られるもの**　元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みの Production のサイドチェーン接続の静的ゲインを変更する候補を作ります。

~~~typescript
replaceOstfpSidechainGain(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, connectionId: string, targetDeviceId: string, gainDb: number): Promise<ByteSequence>
~~~

**呼び出し方** `await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6679) · [操作の契約](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#setcandidatescoresubtitle)

**使う場面**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補者 スコア サブタイトルを設定するか、ゼロを提供することによって削除します。

~~~typescript
setCandidateScoreSubtitle(source: Uint8Array, limits: OstfpLimits, subtitle: string | null): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方** `await setCandidateScoreSubtitle(source, limits, subtitle)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3580) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence)

**使う場面**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

スコア サブタイトルを設定するか、ゼロを提供することによって削除します。

~~~typescript
setDraftScoreSubtitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, subtitle: string | null, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方** `await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3586) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackfreeze)

**使う場面**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

外部でレンダーしたPCM WAVEを明示的なフリーズ草案として準備します。条件付き保存はホストが管理します。

~~~typescript
stageDraftTrackFreeze(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**呼び出し方** `await stageDraftTrackFreeze(source, limits, request, render, externalAssets)`

**戻り値** `Promise<DraftTrackFreezeStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [操作の契約](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackrerender)

**使う場面**　フリーズ中のトラックを新しいレンダー音声に切り替えたい。

**得られるもの**　古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みフリーズをホストの新しいレンダーに差し替え、既存の参照向けに以前のWAVEを保持します。

~~~typescript
stageDraftTrackRerender(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**呼び出し方** `await stageDraftTrackRerender(source, limits, request, render, externalAssets)`

**戻り値** `Promise<DraftTrackFreezeStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [操作の契約](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze)

**使う場面**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

レンダーと既存のミキサー設定すべてを保持して、フリーズ記録1件の解除を準備します。

~~~typescript
stageDraftTrackUnfreeze(source: Uint8Array, limits: OstfpLimits, channelId: string, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeStaging>
~~~

**呼び出し方** `await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)`

**戻り値** `Promise<DraftTrackUnfreezeStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [操作の契約](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [実際の呼び出し](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall)

**使う場面**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みの全フリーズトラックを検証し、レンダー素材をすべて保持した一つの解除候補を作ります。

~~~typescript
stageDraftTrackUnfreezeAll(source: Uint8Array, limits: OstfpLimits, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeAllStaging>
~~~

**呼び出し方** `await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)`

**戻り値** `Promise<DraftTrackUnfreezeAllStaging>`

[宣言](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [操作の契約](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection)

**使う場面**　繰り返す区間の一回だけ別のテイクを使うか、無音にしたい。

**得られるもの**　指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

対応するProductionルーティングと付随文書を含むOSTFPで、有限Visitの選択候補を作る。

~~~typescript
stageOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, compId: string | null, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方** `await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [操作の契約](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop)

**使う場面**　束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい。

**得られるもの**　編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

確認済みOSTFPで、束縛済みネイティブAudio Regionの素材フレーム範囲の変更を準備します。

~~~typescript
stageOstfpNativeAudioRegionCrop(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, sourceStartFrame: number, sourceFrameCount: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方** `await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [操作の契約](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove)

**使う場面**　束縛済みの音声リージョンを曲の別の位置に移したい。

**得られるもの**　指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

確認済みOSTFPで、束縛済みネイティブAudio Regionをタイムライン上で移動する候補を作ります。

~~~typescript
stageOstfpNativeAudioRegionMove(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, startTick: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**呼び出し方** `await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [操作の契約](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension)

**使う場面**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

固定 OSTFP 1.4 ソースからホストレビューされた支払い負担を候補者に適用します。

~~~typescript
transferReviewedProductionHostExtension(source: Uint8Array, expectedSource: Readonly<ArtifactIdentity>, target: Uint8Array, expectedTarget: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, reviewedPayload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方** `await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6858) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## UnboundOstfpResource

[EN](../../../../en/sdk/reference/typescript/archive.md#unboundostfpresource) · [ES](../../../../es/sdk/reference/typescript/archive.md#unboundostfpresource) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#unboundostfpresource)

**使う場面**　文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。

**得られるもの**　所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~typescript
UnboundOstfpResource
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `documentPath: string` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |

[宣言](../../../../../../sdk/typescript/src/package.ts#L84)

## validateCandidateAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatecandidateaudiomodel)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

候補者 OSTFP パッケージでオーディオ モデルの発見を報告します。

~~~typescript
validateCandidateAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方** `await validateCandidateAudioModel(source, limits)`

**戻り値** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3490) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[EN](../../../../en/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups)

**使う場面**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

報告書は、プロデュースオーディオ・テイク・グループの候補者OSTFPパッケージの選択診断を保存しました。

~~~typescript
validateCandidateAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**呼び出し方** `await validateCandidateAudioTakeGroups(source, limits, maxChecks)`

**戻り値** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4931) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatedraftaudiomodel)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

オーディオモデルの発見を、先住民のパッケージリーダーから報告します。

~~~typescript
validateDraftAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方** `await validateDraftAudioModel(source, limits)`

**戻り値** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3485) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#validateeditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateeditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateeditionostfp)

**使う場面**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

6.0 OSTFPの同梱メンバー、Take Group、Generation Context、Reproducibilityの参照関係を検査します。

~~~typescript
validateEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<EditionOstfpValidationReport>
~~~

**呼び出し方** `await validateEditionOstfp(source, limits, externalAssets)`

**戻り値** `Promise<EditionOstfpValidationReport>`

[宣言](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfp)

**使う場面**　プロジェクトを開けない理由を段階別に利用者に示したい。

**得られるもの**　ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

限られたベースラインパッケージチェックを実行し、ステージが失敗したときに捕獲されたバイトを保持します。

~~~typescript
validateOstfp(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>
~~~

**呼び出し方** `await validateOstfp(source, limits)`

**戻り値** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3292) · [操作の契約](../../API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpaudiomodel)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

OSTFP プロジェクトの基礎線のサポートされたオーディオモデルセマンティックを検証します。

~~~typescript
validateOstfpAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方** `await validateOstfpAudioModel(source, limits)`

**戻り値** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3495) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups)

**使う場面**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

報告書は、OSTFPパッケージのためのプロダクションオーディオ・テイク・グループ選択診断を保存しました。

~~~typescript
validateOstfpAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**呼び出し方** `await validateOstfpAudioTakeGroups(source, limits, maxChecks)`

**戻り値** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L4926) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure)

**使う場面**　内包Scoreの資源宣言で不正な行を見つけたい。

**得られるもの**　対象のメンバーと診断の位置から、直すべき宣言をたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

現実のマニフェストスコアメンバーコースにおけるリソース構造の発見を報告します。

~~~typescript
validateOstfpCoreResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**呼び出し方** `await validateOstfpCoreResourceStructure(source, limits)`

**戻り値** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3257) · [操作の契約](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure)

**使う場面**　素材一覧と資源束縛を読み込む前に記述ミスを確認したい。

**得られるもの**　Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

報告は、宣言を解決せずに、資産と結びつき構造を明らかにします。

~~~typescript
validateOstfpManifestAssetStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**呼び出し方** `await validateOstfpManifestAssetStructure(source, limits)`

**戻り値** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3227) · [操作の契約](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpmanifeststructure)

**使う場面**　Manifest自体の記述を検査したい。

**得られるもの**　Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

メンバーまたはリソース解像度の前にマニフェスト 1.4.0 構造を制限したレポート。

~~~typescript
validateOstfpManifestStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**呼び出し方** `await validateOstfpManifestStructure(source, limits)`

**戻り値** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3234) · [操作の契約](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpresourcestructure)

**使う場面**　譜面やDSP文書の資源行をまとめて点検したい。

**得られるもの**　対応する文書の資源構造について、文書ごとの問題箇所を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ベースラインスコアとサポートされた同伴資源構造の発見を報告します。

~~~typescript
validateOstfpResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**呼び出し方** `await validateOstfpResourceStructure(source, limits)`

**戻り値** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L3265) · [操作の契約](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writecandidateaudiocompselection)

**使う場面**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

既存の Audio Comps の間で保存された選択を候補 OSTFP で変更します。

~~~typescript
writeCandidateAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null, retirement?: { readonly renderIds: readonly string[]; readonly historyId: string }): Promise<ByteSequence>
~~~

**呼び出し方** `await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6384) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpaudiocompselection)

**使う場面**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存された選択を変更し、OSTFP 1.4.0 と Core 5.4.0 を保持します。

~~~typescript
writeOstfpAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null): Promise<ByteSequence>
~~~

**呼び出し方** `await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6395) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities)

**使う場面**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

OSTFPの速度編集を、いわゆる Comp の出力ノートに制限するように準備します。

~~~typescript
writeOstfpCompOutputVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方** `await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6128) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpnotesplits)

**使う場面**　素材を含む.ostfpプロジェクトのノートを分割して保存したい。

**得られるもの**　対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../../../../../images/api/ja/note-split.svg)

単体Coreで800～1040 tickの音を、同じ高さの800～900 tickと920～1040 tickの2音に分けます。間の20 tickは休符です。

OSTFP 1.4 パッケージに分割されたノートをオプションルーティングのみで準備します。

~~~typescript
writeOstfpNoteSplits(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方** `await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6200) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpnotevelocities)

**使う場面**　.ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。

**得られるもの**　選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../../../../../images/api/ja/velocity.svg)

単体Coreで1音目のベロシティを60から70に変え、未指定だった2音目には50を設定します。選択外の音は55のままです。

直接スコアノート速度の変更を書き、オプションルーティングのみで作成します。

~~~typescript
writeOstfpNoteVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; readonly reviewedScore?: Readonly<ArtifactIdentity>; } = {}): Promise<ByteSequence>
~~~

**呼び出し方** `await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6076) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpscaleadditions)

**使う場面**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

OSTFP 1.4 スコアにスケールを追加するオプションルーティングのみの生産。

~~~typescript
writeOstfpScaleAdditions(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, startTick: number, endTick: number, proposal: Uint8Array, options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方** `await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6146) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpvelocitybatch)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

1 つのベースラインまたは候補 OSTFP 出力を複数の直接クリップ編集に準備します。

~~~typescript
writeOstfpVelocityBatch(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, edits: readonly DraftClipVelocityEdit[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方** `await writeOstfpVelocityBatch(source, expected, limits, edits, options)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/package.ts#L6113) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
