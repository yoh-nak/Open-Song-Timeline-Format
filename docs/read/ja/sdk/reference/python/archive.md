<a id="python--open-packages-and-resolve-resources"></a>
# Python · プロジェクトを開き、宣言・素材・参照をたどる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/archive.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/archive.md)



プロジェクトを開き、宣言・素材・参照をたどる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [add_candidate_production_host_extension](#add_candidate_production_host_extension) | 既存の制作セッションにホストの拡張設定を新規保存したい。 | 対応するProduction文書に拡張を追加したパッケージを得られる。 |
| [add_ostfp_score_subtitle](#add_ostfp_score_subtitle) | 副題が未設定の譜面に副題を付けたい。 | 副題を追加した譜面またはプロジェクトのバイト列を得られる。 |
| [append_candidate_history_snapshot_and_reissue_evidence](#append_candidate_history_snapshot_and_reissue_evidence) | 現在のプロジェクトに戻れるチェックポイントを残したい。 | 入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。 |
| [assess_ostfp_native_restore](#assess_ostfp_native_restore) | 別ホストでプラグインの保存状態を復元する前に条件を調べたい | 元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。 |
| [attach_draft_package_evidence](#attach_draft_package_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [bind_ostfp_production_wave](#bind_ostfp_production_wave) | パッケージに未束縛の元のWAVを再び利用できるようにしたい | 元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。 |
| [CandidateAudioCompRenderReference](#candidateaudiocomprenderreference) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [CandidateAudioCompSelectionInspection](#candidateaudiocompselectioninspection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [clear_ostfp_audio_visit_comp_selection](#clear_ostfp_audio_visit_comp_selection) | 指定したVisitをTake Groupの既定のCompに戻したい | Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。 |
| [CoreSourceFramePosition](#coresourceframeposition) | 音声のイベントが半フレームの前後どちらに置かれたか知りたい | Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。 |
| [CoreSourceTickPosition](#coresourcetickposition) | 音声イベントがスコアのどのTickの間にあるか確認したい | 音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。 |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftAudioModelValidation](#draftaudiomodelvalidation) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [extract_ostfp_interchange_original](#extract_ostfp_interchange_original) | 取り込み時に保存した外部形式の原本を取り出したい。 | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [insert_ostfp_device_automation_point](#insert_ostfp_device_automation_point) | 空いているSource Tickにデバイスのステップオートメーション点を追加したい。 | 元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。 |
| [inspect_candidate_audio_comp_selection](#inspect_candidate_audio_comp_selection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspect_draft_ostfp_track_freezes](#inspect_draft_ostfp_track_freezes) | 保存済みフリーズの音声と再生区間が一致するか確認したい | Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。 |
| [inspect_draft_track_freezes](#inspect_draft_track_freezes) | DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい | フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。 |
| [inspect_edition_ostfp](#inspect_edition_ostfp) | 正式版の6.0プロジェクトを、関連文書を含めて開きたい。 | Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。 |
| [inspect_native_ostfp_candidate](#inspect_native_ostfp_candidate) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspect_native_ostfp_draft](#inspect_native_ostfp_draft) | 特定の候補版・初期草案のプロジェクトを版指定で読みたい。 | 該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。 |
| [inspect_ostfp](#inspect_ostfp) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [inspect_ostfp_audio_comp_selection](#inspect_ostfp_audio_comp_selection) | 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。 | 保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。 |
| [inspect_ostfp_host_inventory](#inspect_ostfp_host_inventory) | 読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。 | 受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。 |
| [inspect_ostfp_migration_source](#inspect_ostfp_migration_source) | 旧版プロジェクトを移行してよいか事前に調べたい。 | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspect_ostfp_production_host_extension](#inspect_ostfp_production_host_extension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [inspect_ostfp_tools_edit_scope](#inspect_ostfp_tools_edit_scope) | ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい | OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。 |
| [inspect_ostfp_velocity_edit_scope](#inspect_ostfp_velocity_edit_scope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [inspect_supplied_ostfp_external_asset](#inspect_supplied_ostfp_external_asset) | 別途入手した音素材がプロジェクトの求めるファイルか確認したい。 | ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。 |
| [materialize_ostfp_harmony_candidate](#materialize_ostfp_harmony_candidate) | 既存プロジェクトにコード候補を反映した別のOSTFPを作りたい | OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。 |
| [materialize_ostfp_melody_candidate](#materialize_ostfp_melody_candidate) | メロディー候補を既存プロジェクトのクリップに反映したい | 元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [materialize_ostfp_phrase_candidate](#materialize_ostfp_phrase_candidate) | 3パートのフレーズを一度に既存プロジェクトへ反映したい | 元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。 |
| [open_project](#open_project) | 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。 |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。 | 候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。 |
| [OstfpAudioTakeGroupValidation](#ostfpaudiotakegroupvalidation) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [OstfpAudioVisitGroup](#ostfpaudiovisitgroup) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。 | Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。 |
| [OstfpAutomationValue](#ostfpautomationvalue) | 再生カーソルの位置でどのパラメーター値を使うか表示したい。 | レーン、制御先、値の出典と評価値を対応付けて扱える。 |
| [OstfpCoreResourceStructureDiagnostic](#ostfpcoreresourcestructurediagnostic) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpCoreResourceStructureInspection](#ostfpcoreresourcestructureinspection) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [OstfpDocumentBytes](#ostfpdocumentbytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい。 | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | fitリージョンの再生位置を波形のカーソルに対応付けたい | 元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。 |
| [OstfpFitPhase](#ostfpfitphase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitGate](#ostfpfixedvisitgate) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFixedVisitMidiEvent](#ostfpfixedvisitmidievent) | 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。 | Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。 |
| [OstfpFrameFraction](#ostfpframefraction) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpInspection](#ostfpinspection) | プロジェクト内の譜面と素材をたどりたい。 | 原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。 |
| [OstfpInterchangeOriginal](#ostfpinterchangeoriginal) | 取り込み時に保存した外部形式の原本を取り出したい。 | 指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。 |
| [OstfpLimits](#ostfplimits) | 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。 | アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。 |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | 演奏時に手動指定や起動順などの条件でテイクを選びたい。 | ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。 |
| [OstfpManifestAssetStructureInspection](#ostfpmanifestassetstructureinspection) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい。 | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [OstfpManifestStructureInspection](#ostfpmanifeststructureinspection) | Manifest自体の記述を検査したい。 | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryState](#ostfpmidientrystate) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。 | 進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。 |
| [OstfpMigrationSource](#ostfpmigrationsource) | 旧版プロジェクトを移行してよいか事前に調べたい。 | 譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。 |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | 保存したリージョンを元の素材と正確な時刻に配置したい | 参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。 |
| [OstfpNativePhase](#ostfpnativephase) | 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。 | 開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。 |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | 保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい | デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。 |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい。 | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | 反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい | Visitと区間を特定し、丸めていないSource Tickを得られる。 |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。 | その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。 |
| [OstfpPlaybackDeviceState](#ostfpplaybackdevicestate) | ミキサーのエフェクト列を保存時の順番と状態で表示したい。 | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackNativeState](#ostfpplaybacknativestate) | 保存済みのプラグイン状態を復元するのに必要な素材を探したい。 | デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。 |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。 | 保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。 |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。 | 出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | ミキサーのエフェクト列を保存時の順番と状態で表示したい。 | 各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。 |
| [OstfpProductionHostExtension](#ostfpproductionhostextension) | 制作セッションのホスト拡張を扱えるアダプターへ渡したい。 | 対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。 |
| [OstfpProductionRoute](#ostfpproductionroute) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionRoutingIssue](#ostfpproductionroutingissue) | チャンネルの音がどの経路を通ってマスターへ届くか調べたい。 | 入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。 |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | 保存済みのサイドチェーンの信号源とゲイン・パンを取得したい | 接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。 |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpResourceStructureInspection](#ostfpresourcestructureinspection) | 譜面やDSP文書の資源行をまとめて点検したい。 | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | グラフや付属文書から指した素材が使えない理由を調べたい。 | 参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。 |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpSoloInspection](#ostfpsoloinspection) | ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。 | 選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。 |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | プラグインを使えない環境で、保存された代替レンダーを探したい。 | どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。 |
| [OstfpValidationReport](#ostfpvalidationreport) | プロジェクトを開けない理由を段階別に利用者に示したい。 | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVelocityEditScope](#ostfpvelocityeditscope) | パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。 | 対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。 |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | 同じ小節を再演したときのトラックごとの発音条件を知りたい。 | Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。 |
| [package_score](#package_score) | 手元の単体譜面をプロジェクト形式で渡したい。 | 譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。 |
| [preflight_edition_ostfp](#preflight_edition_ostfp) | OSTFPを開く前に、利用できる操作と追加検証を知りたい | 原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。 |
| [preview_ostfp_score_subtitle_addition](#preview_ostfp_score_subtitle_addition) | 副題を持たない曲に副題を追加する前に変更案を確認したい。 | 追加操作のプレビューを得て、元の識別情報と照合できる。 |
| [preview_ostfp_score_subtitle_edit](#preview_ostfp_score_subtitle_edit) | 既存の副題の変更を確定前に見たい。 | 副題差し替えのプレビューで、原本と変更結果を比較できる。 |
| [preview_ostfp_score_subtitle_removal](#preview_ostfp_score_subtitle_removal) | 副題の有無を変える際に変更を事前確認したい。 | 副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。 |
| [preview_ostfp_score_title_edit](#preview_ostfp_score_title_edit) | 曲名変更を確定する前に、元データと変更後の影響を比較したい。 | 変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。 |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | WAV束縛の前に確認済みプロジェクトを履歴へ保存したい | 保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。 |
| [read_core_source_frame_positions](#read_core_source_frame_positions) | テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい | 元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。 |
| [read_core_source_tick_positions](#read_core_source_tick_positions) | WAVの開始位置からノート候補をスコア上の時刻に合わせたい | 音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。 |
| [read_ostfp_document_bytes](#read_ostfp_document_bytes) | パッケージから特定のScoreや付属文書を原本のまま取り出したい。 | 宣言パスとダイジェストを照合した対象文書のバイト列を使える。 |
| [remove_candidate_production_host_extension](#remove_candidate_production_host_extension) | プロジェクトから指定したホスト拡張だけを外したい。 | 一意に特定した拡張を取り除いたパッケージを得られる。 |
| [remove_ostfp_device_automation_point](#remove_ostfp_device_automation_point) | デバイスのステップオートメーション点を1点削除したい。 | 元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。 |
| [remove_ostfp_score_subtitle](#remove_ostfp_score_subtitle) | 保存済みの副題を取り除きたい。 | 副題のフィールドを削除した出力を得られる。 |
| [replace_candidate_package_title_and_reissue_evidence](#replace_candidate_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_candidate_production_host_extension](#replace_candidate_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [replace_candidate_score_title](#replace_candidate_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_draft_package_title_and_reissue_evidence](#replace_draft_package_title_and_reissue_evidence) | プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。 | パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。 |
| [replace_draft_score_title_and_reissue_evidence](#replace_draft_score_title_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [replace_minimal_ostfp_score_title](#replace_minimal_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_ostfp_device_automation_point](#replace_ostfp_device_automation_point) | デバイスの保存済みステップオートメーションを1点編集したい。 | 元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。 |
| [replace_ostfp_plugin_state](#replace_ostfp_plugin_state) | 既存のプラグインスロットに編集後の状態を保存したい。 | 元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。 |
| [replace_ostfp_score_subtitle](#replace_ostfp_score_subtitle) | 保存済みの副題を新しい表記に直したい。 | 対象の副題を置き換えた出力を得られる。 |
| [replace_ostfp_score_title](#replace_ostfp_score_title) | 譜面の曲名を書き換えて保存したい。 | 対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。 |
| [replace_ostfp_sidechain_gain](#replace_ostfp_sidechain_gain) | コンプレッサーなどの検出入力に送る静的なゲインを保存したい | 元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。 |
| [set_candidate_score_subtitle](#set_candidate_score_subtitle) | 6.0の単体Scoreまたは対応するパッケージで副題を設定したい。 | 対応する副題編集の結果を、元の入力と別の出力として取得できる。 |
| [set_draft_score_subtitle_and_reissue_evidence](#set_draft_score_subtitle_and_reissue_evidence) | 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。 | 対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。 |
| [stage_draft_track_freeze](#stage_draft_track_freeze) | 検証済みのレンダーをフリーズ音声として保存したい | 元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。 |
| [stage_draft_track_rerender](#stage_draft_track_rerender) | フリーズ中のトラックを新しいレンダー音声に切り替えたい | 古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze](#stage_draft_track_unfreeze) | 現在のミキサー設定を保ってトラックのフリーズを解除したい | 対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。 |
| [stage_draft_track_unfreeze_all](#stage_draft_track_unfreeze_all) | プロジェクト内の全フリーズを一度で解除したい | 全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。 |
| [stage_ostfp_audio_visit_comp_selection](#stage_ostfp_audio_visit_comp_selection) | 繰り返す区間の一回だけ別のテイクを使うか、無音にしたい | 指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。 |
| [stage_ostfp_native_audio_region_crop](#stage_ostfp_native_audio_region_crop) | 束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい | 編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。 |
| [stage_ostfp_native_audio_region_move](#stage_ostfp_native_audio_region_move) | 束縛済みの音声リージョンを曲の別の位置に移したい | 指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。 |
| [transfer_reviewed_production_host_extension](#transfer_reviewed_production_host_extension) | レビューしたホスト拡張の設定をプロジェクトに反映したい。 | 対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。 |
| [UnboundOstfpResource](#unboundostfpresource) | 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。 | 所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。 |
| [validate_candidate_audio_model](#validate_candidate_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_candidate_audio_take_groups](#validate_candidate_audio_take_groups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validate_draft_audio_model](#validate_draft_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_edition_ostfp](#validate_edition_ostfp) | 6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい | 検査結果から同梱文書のパスとJSON Pointerをたどれる。 |
| [validate_ostfp](#validate_ostfp) | プロジェクトを開けない理由を段階別に利用者に示したい。 | ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。 |
| [validate_ostfp_audio_model](#validate_ostfp_audio_model) | 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。 | 検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。 |
| [validate_ostfp_audio_take_groups](#validate_ostfp_audio_take_groups) | テイクグループやCompの参照ミスを再生前に検出したい。 | 対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。 |
| [validate_ostfp_core_resource_structure](#validate_ostfp_core_resource_structure) | 内包Scoreの資源宣言で不正な行を見つけたい。 | 対象のメンバーと診断の位置から、直すべき宣言をたどれる。 |
| [validate_ostfp_manifest_asset_structure](#validate_ostfp_manifest_asset_structure) | 素材一覧と資源束縛を読み込む前に記述ミスを確認したい。 | Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。 |
| [validate_ostfp_manifest_structure](#validate_ostfp_manifest_structure) | Manifest自体の記述を検査したい。 | Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。 |
| [validate_ostfp_resource_structure](#validate_ostfp_resource_structure) | 譜面やDSP文書の資源行をまとめて点検したい。 | 対応する文書の資源構造について、文書ごとの問題箇所を取得できる。 |
| [write_candidate_audio_comp_selection](#write_candidate_audio_comp_selection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [write_ostfp_audio_comp_selection](#write_ostfp_audio_comp_selection) | 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。 | 保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。 |
| [write_ostfp_comp_output_velocities](#write_ostfp_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_ostfp_note_splits](#write_ostfp_note_splits) | 素材を含む.ostfpプロジェクトのノートを分割して保存したい。 | 対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。 |
| [write_ostfp_note_velocities](#write_ostfp_note_velocities) | .ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。 | 選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。 |
| [write_ostfp_scale_additions](#write_ostfp_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_ostfp_velocity_batch](#write_ostfp_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## add_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#add_candidate_production_host_extension)

**使う場面**　既存の制作セッションにホストの拡張設定を新規保存したい。

**得られるもの**　対応するProduction文書に拡張を追加したパッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

新しいホスト拡張子を既存のプロダクションメンバーに追加します。

~~~python
add_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**呼び出し方** `add_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7147) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1720)

## add_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#add_ostfp_score_subtitle)

**使う場面**　副題が未設定の譜面に副題を付けたい。

**得られるもの**　副題を追加した譜面またはプロジェクトのバイト列を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

欠けているスコアサブタイトルを追加し、サポートされている OSTFP パートナーをリバンドします。

~~~python
add_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方** `add_ostfp_score_subtitle(source, expected, subtitle, limits)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6615) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## append_candidate_history_snapshot_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence)

**使う場面**　現在のプロジェクトに戻れるチェックポイントを残したい。

**得られるもの**　入力ZIPを名前付き履歴として保存できる。根拠再発行を伴う操作では対応する資料も更新する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

候補者チェックポイントを追加し、影響を受けた証拠を明示的に再確認する。

~~~python
append_candidate_history_snapshot_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**呼び出し方** `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3898) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assess_ostfp_native_restore

[EN](../../../../en/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [ES](../../../../es/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [ZH](../../../../zh/sdk/reference/python/archive.md#assess_ostfp_native_restore)

**使う場面**　別ホストでプラグインの保存状態を復元する前に条件を調べたい。

**得られるもの**　元のOSTFP・デバイス・レンダラー・保存状態を照合し、拒否理由や次に必要な確認を返す。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

ホストが観測したレンダラーを、有効な保存済みデバイスと照合済みのアーカイブに結び付けます。

~~~python
assess_ostfp_native_restore(project: OstfpInspection, request: Mapping[str, object]) -> dict[str, object]
~~~

**呼び出し方** `assess_ostfp_native_restore(project, request)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_ostfp_native_restore.py#L10) · [操作の契約](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [実際の呼び出し](../../../../../../examples/sdk/check-native-restore-preflight.py#L79)

## attach_draft_package_evidence

[EN](../../../../en/sdk/reference/python/archive.md#attach_draft_package_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#attach_draft_package_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#attach_draft_package_evidence)

**使う場面**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトされたマニフェストに結びついたアクティブな証拠文書を追加します。

~~~python
attach_draft_package_evidence(source: bytes | bytearray, limits: OstfpLimits, role: Literal['generation', 'reproducibility'], identifier: str, path: str, max_document_bytes: int) -> ByteSequence
~~~

**呼び出し方** `attach_draft_package_evidence(source, limits, role, identifier, path, max_document_bytes)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3865) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/python/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/python/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/python/archive.md#audiomodelplaybackerror)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
AudioModelPlaybackError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, reason: Literal['selection-conflict', 'unresolved-plan', 'participant-mute-automation'], render_id: str, edit_plan_id: str, source_tick: int, interval: tuple[str, str, int, int] \| None=None)` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6413) · [操作の契約](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bind_ostfp_production_wave

[EN](../../../../en/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [ES](../../../../es/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [ZH](../../../../zh/sdk/reference/python/archive.md#bind_ostfp_production_wave)

**使う場面**　パッケージに未束縛の元のWAVを再び利用できるようにしたい。

**得られるもの**　元のZIPとWAVを照合し、Productionの参照を保持したままManifestに素材の束縛を追加したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

未束縛のProduction音声素材に対し、元のPCM WAVEを照合して保存候補を作ります。

~~~python
bind_ostfp_production_wave(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, resource_id: str, asset_id: str, member_path: str, wav: bytes | bytearray, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**呼び出し方** `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav, review=review)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L65) · [操作の契約](../../API_REFERENCE.md#bind-the-original-production-wav) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py#L895)

## CandidateAudioCompRenderReference

[EN](../../../../en/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [ES](../../../../es/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [ZH](../../../../zh/sdk/reference/python/archive.md#candidateaudiocomprenderreference)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
CandidateAudioCompRenderReference
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `render_id: str` | — |
| `region_id: str` | — |
| `pointer: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7048)

## CandidateAudioCompSelectionInspection

[EN](../../../../en/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [ES](../../../../es/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#candidateaudiocompselectioninspection)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
CandidateAudioCompSelectionInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `document_path: str` | — |
| `existing_comp_id: str \| None` | — |
| `requires_review: bool` | — |
| `render_references: tuple[CandidateAudioCompRenderReference, ...]` | — |

**この型を使う操作** [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) · [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7055)

## clear_ostfp_audio_visit_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection)

**使う場面**　指定したVisitをTake Groupの既定のCompに戻したい。

**得られるもの**　Visit別の上書き指定を取り除いた保存候補を作る。ほかのVisitの指定は保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

有限Visitの指定を解除し、Take Groupに保存された選択で再生する。

~~~python
clear_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**呼び出し方** `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, review=review)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L158) · [操作の契約](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## CoreSourceFramePosition

[EN](../../../../en/sdk/reference/python/archive.md#coresourceframeposition) · [ES](../../../../es/sdk/reference/python/archive.md#coresourceframeposition) · [ZH](../../../../zh/sdk/reference/python/archive.md#coresourceframeposition)

**使う場面**　音声のイベントが半フレームの前後どちらに置かれたか知りたい。

**得られるもの**　Source Tickと既約分数を保持し、ちょうど半フレームなら偶数側の整数位置を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

1つのSource Tick、正確なフレームの既約分数、半フレームを偶数側に丸めたサンプル位置です。

~~~python
CoreSourceFramePosition
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `source_tick: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |
| `sample_frame: int` | — |

**この型を使う操作** [read_core_source_frame_positions](archive.md#read_core_source_frame_positions)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1794)

## CoreSourceTickPosition

[EN](../../../../en/sdk/reference/python/archive.md#coresourcetickposition) · [ES](../../../../es/sdk/reference/python/archive.md#coresourcetickposition) · [ZH](../../../../zh/sdk/reference/python/archive.md#coresourcetickposition)

**使う場面**　音声イベントがスコアのどのTickの間にあるか確認したい。

**得られるもの**　音声フレーム番号とSource Tickを分子と分母の文字列で受け取る。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

音声フレームのオフセットと、対応するSource Tickの正確な既約分数です。

~~~python
CoreSourceTickPosition
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `audio_frame: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |

**この型を使う操作** [read_core_source_tick_positions](archive.md#read_core_source_tick_positions)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1872)

## DraftAudioModelDeferredRender

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodeldeferredrender)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftAudioModelDeferredRender
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `blocked_by: DraftAudioModelDiagnostic` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3803)

## DraftAudioModelDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodeldiagnostic)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftAudioModelDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3795)

## DraftAudioModelValidation

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodelvalidation)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftAudioModelValidation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `diagnostics: tuple[DraftAudioModelDiagnostic, ...]` | — |
| `deferred_renders: tuple[DraftAudioModelDeferredRender, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) · [validate_draft_audio_model](archive.md#validate_draft_audio_model) · [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3811)

## DraftBoundTrackFreeze

[EN](../../../../en/sdk/reference/python/archive.md#draftboundtrackfreeze) · [ES](../../../../es/sdk/reference/python/archive.md#draftboundtrackfreeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftboundtrackfreeze)

**使う場面**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftBoundTrackFreeze
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: tuple[str, ...]` | — |
| `observed_frame_count: int \| None` | — |
| `expected_frame_count: int \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L40)

## DraftOstfpTrackFreezeInspection

[EN](../../../../en/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftostfptrackfreezeinspection)

**使う場面**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftOstfpTrackFreezeInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `production_path: str` | — |
| `records: tuple[DraftBoundTrackFreeze, ...]` | — |

**この型を使う操作** [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L48)

## DraftTrackFreezeInspection

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezeinspection)

**使う場面**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftTrackFreezeInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `records: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**この型を使う操作** [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L34)

## DraftTrackFreezeRecordInspection

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezerecordinspection)

**使う場面**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftTrackFreezeRecordInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `channel_id: str` | — |
| `render_asset_id: str` | — |
| `end_tick: int` | — |
| `score_sha256: str` | — |
| `input_project_sha256: str` | — |
| `issues: tuple[str, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L24)

## DraftTrackFreezeStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezestaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezestaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezestaging)

**使う場面**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftTrackFreezeStaging
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**この型を使う操作** [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) · [stage_draft_track_rerender](archive.md#stage_draft_track_rerender)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L55)

## DraftTrackUnfreezeAllStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackunfreezeallstaging)

**使う場面**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftTrackUnfreezeAllStaging
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**この型を使う操作** [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L69)

## DraftTrackUnfreezeStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackunfreezestaging)

**使う場面**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
DraftTrackUnfreezeStaging
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| None` | — |

**この型を使う操作** [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L62)

## EditionOstfpValidationReport

[EN](../../../../en/sdk/reference/python/archive.md#editionostfpvalidationreport) · [ES](../../../../es/sdk/reference/python/archive.md#editionostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/python/archive.md#editionostfpvalidationreport)

**使う場面**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

6.0パッケージを対象とした範囲付き検査の結果と、特定できた位置。

~~~python
EditionOstfpValidationReport
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `error_member_path: str \| None` | — |
| `error_pointer: str \| None` | — |
| `error_target_id: str \| None` | — |

**この型を使う操作** [validate_edition_ostfp](archive.md#validate_edition_ostfp)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L22)

## extract_ostfp_interchange_original

[EN](../../../../en/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [ES](../../../../es/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [ZH](../../../../zh/sdk/reference/python/archive.md#extract_ostfp_interchange_original)

**使う場面**　取り込み時に保存した外部形式の原本を取り出したい。

**得られるもの**　指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

バイトを変換せずに、明確に保存されたオリジナルを抽出します。

~~~python
extract_ostfp_interchange_original(source: bytes | bytearray, limits: OstfpLimits, source_id: str) -> OstfpInterchangeOriginal
~~~

**呼び出し方** `extract_ostfp_interchange_original(source, limits, source_id)`

**戻り値** `OstfpInterchangeOriginal`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3560) · [操作の契約](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1055)

## insert_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#insert_ostfp_device_automation_point)

**使う場面**　空いているSource Tickにデバイスのステップオートメーション点を追加したい。

**得られるもの**　元のZIPを照合し、既存の点を保持したまま指定位置に正規化値を追加したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みのデバイス用ステップレーンの空いているSource Tickに、正規化値の点を一つ追加する準備を行う。

~~~python
insert_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**呼び出し方** `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7441) · [操作の契約](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L64)

## inspect_candidate_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

デフォルトオーディオコンピュータの選択を変更する前に保存されたレンダー参照をチェックします。

~~~python
inspect_candidate_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**呼び出し方** `inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)`

**戻り値** `CandidateAudioCompSelectionInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7063) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1190)

## inspect_draft_ostfp_track_freezes

[EN](../../../../en/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes)

**使う場面**　保存済みフリーズの音声と再生区間が一致するか確認したい。

**得られるもの**　Manifestの参照、埋め込みPCMの実フレーム数とテンポから求めたフレーム数を照合し、不一致を取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

プロジェクトを再生・書き換えせず、フリーズ草案内のレンダーと期待フレーム数を照合します。

~~~python
inspect_draft_ostfp_track_freezes(source: bytes, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftOstfpTrackFreezeInspection
~~~

**呼び出し方** `inspect_draft_ostfp_track_freezes(source, limits, external_assets=external_assets)`

**戻り値** `DraftOstfpTrackFreezeInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L164) · [操作の契約](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L113)

## inspect_draft_track_freezes

[EN](../../../../en/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_draft_track_freezes)

**使う場面**　DAWで保存済みのフリーズ状態を表示し、参照切れを調べたい。

**得られるもの**　フリーズ対象、素材ID、終了tickと、古いスコアや素材宣言の問題を取得する。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

宣言と呼び出し側のアクティブなスコアのダイジェストを使って、保存済みの草案フリーズ記録を確認します。

~~~python
inspect_draft_track_freezes(source: bytes, max_byte_length: int, active_score_sha256: str) -> DraftTrackFreezeInspection
~~~

**呼び出し方** `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)`

**戻り値** `DraftTrackFreezeInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L98) · [操作の契約](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/check.py#L48)

## inspect_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#inspect_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_edition_ostfp)

**使う場面**　正式版の6.0プロジェクトを、関連文書を含めて開きたい。

**得られるもの**　Manifest 2.0.0と対応する各文書の結び付きを検査したプロジェクトを参照できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ホストが許可し、ハッシュで固定された外部データを必要に応じて使い、OSTFP 2.0.0を検査します。

~~~python
inspect_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpInspection
~~~

**呼び出し方** `inspect_edition_ostfp(source, limits, external_assets=external_assets)`

**戻り値** `OstfpInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4136) · [操作の契約](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [実際の呼び出し](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L34)

## inspect_native_ostfp_candidate

[EN](../../../../en/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_native_ostfp_candidate)

**使う場面**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

M5候補パッケージを開設し、同伴契約の範囲内で開設します。

~~~python
inspect_native_ostfp_candidate(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**呼び出し方** `inspect_native_ostfp_candidate(source, limits)`

**戻り値** `OstfpInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4130) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/compare-high-pass-biquad.py#L121)

## inspect_native_ostfp_draft

[EN](../../../../en/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_native_ostfp_draft)

**使う場面**　特定の候補版・初期草案のプロジェクトを版指定で読みたい。

**得られるもの**　該当する草案の対応範囲で保存内容を検査し、パッケージ原本と内包文書にアクセスできる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクト1パッケージを開いて、正確な外部および歴史のメンバーバイトを保存します。

~~~python
inspect_native_ostfp_draft(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**呼び出し方** `inspect_native_ostfp_draft(source, limits)`

**戻り値** `OstfpInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3788) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1709)

## inspect_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp)

**使う場面**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ファイルシステムへのアクセスなしで限定されたマニフェスト 1.4.0 / スコア 5.4.0 パッケージをチェックします。

~~~python
inspect_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**呼び出し方** `inspect_ostfp(source, limits)`

**戻り値** `OstfpInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3494) · [操作の契約](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.py#L62)

## inspect_ostfp_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection)

**使う場面**　別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい。

**得られるもの**　保存済みCompのIDと、変更に際してレビューが必要なレンダー参照を追える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存する前に固定 OSTFP 1.4.0 Audio Comp 選択をチェックします。

~~~python
inspect_ostfp_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**呼び出し方** `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)`

**戻り値** `CandidateAudioCompSelectionInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7072) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1012)

## inspect_ostfp_host_inventory

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_host_inventory)

**使う場面**　読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい。

**得られるもの**　受け取ったプロジェクトの収録内容を列挙できる。外部素材の取得はホストが行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

プロジェクトのコンテンツをダウンロードまたは再編することなくホストインベンチャーを返す。

~~~python
inspect_ostfp_host_inventory(project: OstfpInspection) -> dict[str, object]
~~~

**呼び出し方** `inspect_ostfp_host_inventory(project)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L8) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map.py#L80)

## inspect_ostfp_migration_source

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_migration_source)

**使う場面**　旧版プロジェクトを移行してよいか事前に調べたい。

**得られるもの**　譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

オリジナルのパッケージバイトやバージョンを変更せずに移行入力をチェックします。

~~~python
inspect_ostfp_migration_source(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationSource
~~~

**呼び出し方** `inspect_ostfp_migration_source(source, limits)`

**戻り値** `OstfpMigrationSource`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5328) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L902)

## inspect_ostfp_prefix

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_prefix)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

最初の2つの地元レコードを認識し、供給されたバイトを保存します。

~~~python
inspect_ostfp_prefix(source: bytes | bytearray, max_byte_length: int) -> OstfpPrefixInspection
~~~

**呼び出し方** `inspect_ostfp_prefix(source, max_byte_length)`

**戻り値** `OstfpPrefixInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L18) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension)

**使う場面**　制作セッションのホスト拡張を扱えるアダプターへ渡したい。

**得られるもの**　対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

1 つのオープンな生産ホスト拡張子を読み、ソースバイトを保存します。

~~~python
inspect_ostfp_production_host_extension(source: bytes | bytearray, limits: OstfpLimits, namespace: str, version: str, *, candidate: bool=False) -> OstfpProductionHostExtension | None
~~~

**呼び出し方** `inspect_ostfp_production_host_extension(source, limits, namespace, version, candidate=candidate)`

**戻り値** `OstfpProductionHostExtension | None`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6885) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1658)

## inspect_ostfp_tools_edit_scope

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope)

**使う場面**　ベロシティ・音階・ノート分割の提案を送る前に付随文書を確認したい。

**得られるもの**　OSTFPの識別情報と、確認が必要な文書のパス、役割、理由を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

編集の依存関係を検査します。規格版パッケージでは、許可された外部素材のバイト列を指定できます。

~~~python
inspect_ostfp_tools_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**呼び出し方** `inspect_ostfp_tools_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**戻り値** `OstfpVelocityEditScope`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6849) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.py#L540)

## inspect_ostfp_velocity_edit_scope

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

スピード編集を提案する前に、パッケージと同僚のレビュー要件をチェックします。

~~~python
inspect_ostfp_velocity_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**呼び出し方** `inspect_ostfp_velocity_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**戻り値** `OstfpVelocityEditScope`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6868) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.py#L542)

## inspect_supplied_ostfp_external_asset

[EN](../../../../en/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset)

**使う場面**　別途入手した音素材がプロジェクトの求めるファイルか確認したい。

**得られるもの**　ホストが取得済みのバイト列を宣言と照合できる。取得元へのアクセスは呼び出し側で制御する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

承認後、ホストが提供するチェックバイトは、URIを押し付けることなく。

~~~python
inspect_supplied_ostfp_external_asset(project: OstfpInspection, asset_id: str, source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**呼び出し方** `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L46) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map.py#L85)

## materialize_ostfp_harmony_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate)

**使う場面**　既存プロジェクトにコード候補を反映した別のOSTFPを作りたい。

**得られるもの**　OSTFPとCore両方の同一性を照合し、対応する制作文書の参照とManifestのハッシュを更新したバイト列を受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

和声候補と元のZIPの同一性を照合し、新しいOSTFP 2.0を返します。

~~~python
materialize_ostfp_harmony_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate) -> ByteSequence
~~~

**呼び出し方** `materialize_ostfp_harmony_candidate(source, expected, limits, request, candidate)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6729) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.py#L81)

## materialize_ostfp_melody_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate)

**使う場面**　メロディー候補を既存プロジェクトのクリップに反映したい。

**得られるもの**　元のOSTFPとCoreを照合し、対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

1つのクリップにメロディーを追加し、ミキサー経路だけのProductionの参照を結び直した別のOSTFP 2.0を返します。

~~~python
materialize_ostfp_melody_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate) -> ByteSequence
~~~

**呼び出し方** `materialize_ostfp_melody_candidate(source, expected, limits, request, candidate)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6743) · [操作の契約](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [実際の呼び出し](../../../../../../examples/sdk/offline-melody.py#L25)

## materialize_ostfp_phrase_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate)

**使う場面**　3パートのフレーズを一度に既存プロジェクトへ反映したい。

**得られるもの**　元のOSTFPとCoreを照合し、3つの候補をまとめて採用する。対応するミキサー経路と添付素材を保持した別のOSTFPを受け取る。

**関連する仕様分野**　[生成](../../../../../OVERVIEW.ja.md#generation) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

検証済みの3パートを含むOSTFP 2.0を返し、ルーティングのみのProductionの参照を更新します。

~~~python
materialize_ostfp_phrase_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate) -> ByteSequence
~~~

**呼び出し方** `materialize_ostfp_phrase_candidate(source, expected, limits, request, candidate)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6757) · [操作の契約](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.py#L110)

## open_project

[EN](../../../../en/sdk/reference/python/archive.md#open_project) · [ES](../../../../es/sdk/reference/python/archive.md#open_project) · [ZH](../../../../zh/sdk/reference/python/archive.md#open_project)

**使う場面**　利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい。

**得られるもの**　バイト列から版と形式を判別して、単体ならScore、パッケージなら内包Scoreと素材を参照できるハンドルを返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

バイトと宣言されたエディションで独自のスコアまたはSTFPを開きます。

~~~python
open_project(source: bytes | bytearray, limits: OstfpLimits) -> CoreInspection | OstfpInspection
~~~

**呼び出し方** `open_project(source, limits)`

**戻り値** `CoreInspection | OstfpInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3525) · [操作の契約](../../API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し](../../../../../../examples/sdk/compose-offline.py#L75)

## OstfpAudioCropCheck

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiocropcheck)

**使う場面**　採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。

**得られるもの**　候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAudioCropCheck
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `group_id: str` | — |
| `comp_id: str` | — |
| `output_region_id: str` | — |
| `candidate_region_id: str \| None` | — |
| `status: Literal['exact', 'differs', 'unresolved']` | — |
| `gain_status: Literal['exact', 'differs', 'unresolved']` | — |
| `ideal_frame_range: tuple[OstfpFrameFraction, OstfpFrameFraction] \| None` | — |
| `fade_status: Literal['exact', 'differs', 'unrepresentable', 'unresolved']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L367)

## OstfpAudioSelectionDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic)

**使う場面**　採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい。

**得られるもの**　候補リージョンと出力リージョンの比較状態、対象IDや理想のフレーム範囲を手掛かりに原因を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAudioSelectionDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: Literal['missing-region', 'conflicting-region', 'invalid-take-group-channel', 'missing-active-comp', 'managed-region-automation', 'duplicate-visit-override', 'unresolved-finite-visit', 'invalid-visit-source', 'visit-override-outside-group', 'unresolved-visit-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| _AudioTransitionCode \| _AudioMemberCode \| _AudioCropDiagnosticCode` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `subject_id: str` | — |
| `crop_check: 'OstfpAudioCropCheck \| None'` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L237)

## OstfpAudioTakeGroupValidation

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation)

**使う場面**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAudioTakeGroupValidation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `production_present: bool` | — |
| `diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |
| `scope: Literal['ostfp-audio-take-group-selection']` | — |

**この型を使う操作** [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) · [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5229)

## OstfpAudioVisitGroup

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitgroup)

**使う場面**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAudioVisitGroup
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: Literal['saved', 'visit']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L289)

## OstfpAudioVisitInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitinspection)

**使う場面**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAudioVisitInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `groups: tuple[OstfpAudioVisitGroup, ...]` | — |
| `segments: tuple[OstfpAudioVisitSegment, ...]` | — |
| `slices: tuple[OstfpAudioVisitSlice, ...]` | — |
| `crop_checks: tuple[OstfpAudioCropCheck, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L379)

## OstfpAudioVisitSegment

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitsegment)

**使う場面**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAudioVisitSegment
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `source_start_tick: int` | — |
| `source_end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `entry: Literal['visit-entry', 'continuous', 'hard-cut']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L296)

## OstfpAudioVisitSlice

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitslice)

**使う場面**　繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい。

**得られるもの**　Visitの区間と元の譜面位置を対応付け、選択されたCompや素材の使用範囲をたどれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAudioVisitSlice
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `region_id: str` | — |
| `asset_id: str` | — |
| `segment_index: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `region_start_offset_ticks: int` | — |
| `region_end_offset_ticks: int` | — |
| `region_duration_ticks: int` | — |
| `phase: OstfpNativePhase \| OstfpFitPhase` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L352)

## OstfpAutomationValue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpautomationvalue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpautomationvalue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpautomationvalue)

**使う場面**　再生カーソルの位置でどのパラメーター値を使うか表示したい。

**得られるもの**　レーン、制御先、値の出典と評価値を対応付けて扱える。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpAutomationValue
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `lane_id: str` | — |
| `target_kind: str` | — |
| `target_id: str` | — |
| `parameter: str` | — |
| `source: _AutomationSource` | — |
| `value: float \| bool \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L403)

## OstfpCoreResourceStructureDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic)

**使う場面**　内包Scoreの資源宣言で不正な行を見つけたい。

**得られるもの**　対象のメンバーと診断の位置から、直すべき宣言をたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpCoreResourceStructureDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `member_path: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3581)

## OstfpCoreResourceStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection)

**使う場面**　内包Scoreの資源宣言で不正な行を見つけたい。

**得られるもの**　対象のメンバーと診断の位置から、直すべき宣言をたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpCoreResourceStructureInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3636)

## OstfpDocumentBytes

[EN](../../../../en/sdk/reference/python/archive.md#ostfpdocumentbytes) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpdocumentbytes)

**使う場面**　パッケージから特定のScoreや付属文書を原本のまま取り出したい。

**得られるもの**　宣言パスとダイジェストを照合した対象文書のバイト列を使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpDocumentBytes
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `declaration: MigrationProfileDeclaration` | — |
| `member: ByteSequence` | — |
| `scope: str` | — |

**この型を使う操作** [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5293)

## OstfpFitAudioRegionFrame

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfitaudioregionframe)

**使う場面**　fitリージョンの再生位置を波形のカーソルに対応付けたい。

**得られるもの**　元素材の正確なフレーム位置を分数として取得し、保存された音程方針も確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

保存されたSource Tickにおける、素材が結び付いたfit Audio Regionの正確な素材フレーム位置。

~~~python
OstfpFitAudioRegionFrame
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `source_tick: int` | — |
| `source_frame: OstfpFrameFraction` | — |
| `pitch_policy: Literal['followRate', 'preserve']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1814) · [操作の契約](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFitPhase

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfitphase) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfitphase) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfitphase)

**使う場面**　音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。

**得られるもの**　開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpFitPhase
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `denominator: str` | — |
| `start_numerator: str` | — |
| `end_numerator: str` | — |
| `mode: Literal['fit']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L344)

## OstfpFixedVisitEvents

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitevents)

**使う場面**　有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。

**得られるもの**　Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpFixedVisitEvents
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `gates: tuple[OstfpFixedVisitGate, ...]` | — |
| `midi_events: tuple[OstfpFixedVisitMidiEvent, ...]` | — |
| `unsupported_track_ids: tuple[str, ...]` | — |
| `midi_entry_warnings: tuple[OstfpMidiEntryWarning, ...]` | — |
| `midi_entry_order: tuple[OstfpMidiEntryOrder, ...]` | — |
| `midi_entry_state: tuple[OstfpMidiEntryState, ...]` | — |
| `midi_entry_programs: tuple[OstfpMidiEntryProgram, ...]` | — |
| `clip_choice_dependency_diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L558)

## OstfpFixedVisitGate

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitgate)

**使う場面**　有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。

**得られるもの**　Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpFixedVisitGate
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `note_id: str` | — |
| `source_attack_tick: int` | — |
| `source_release_tick: int` | — |
| `onset: bool` | — |
| `cut: bool` | — |
| `conditional: bool` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L495)

## OstfpFixedVisitMidiEvent

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitmidievent)

**使う場面**　有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい。

**得られるもの**　Visit内の発音・消音や離散イベントを元のトラック・クリップ・ノートに対応付けて扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpFixedVisitMidiEvent
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `target_note_id: str \| None` | — |
| `status: Literal['untargeted', 'target-not-active', 'conditional-target', 'target-active']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L507)

## OstfpFrameFraction

[EN](../../../../en/sdk/reference/python/archive.md#ostfpframefraction) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpframefraction) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpframefraction)

**使う場面**　音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。

**得られるもの**　開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpFrameFraction
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `numerator: str` | — |
| `denominator: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L305)

## OstfpInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpinspection)

**使う場面**　プロジェクト内の譜面と素材をたどりたい。

**得られるもの**　原本を保持したまま、内包Score、メンバー、資源参照を調べられる。版に応じた入口でハンドルを取得する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `stored_renderers: OstfpStoredRenderersInspection \| None` | — |
| `playback: OstfpPlaybackInspection \| None` | — |
| `production_routing: OstfpProductionRoutingInspection \| None` | — |
| `portable_device_dependencies: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection` | — |
| `score_path: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `opaque_document_paths: tuple[str, ...]` | — |
| `required_opaque_document_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `unbound_resources: tuple[UnboundOstfpResource, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |
| `dsp_graph_ids: tuple[str, ...]` | — |
| `scope: str` | — |
| `history: NativeHistoryValidation \| None` | — |
| `resolve_external_asset(self, asset_id: str) -> ByteSequence` | ホストが渡したManifest外部素材の照合済みスナップショットを返します。 |
| `inspect_prepared_session_route(self) -> dict[str, object] \| None` | 準備済みセッションに保存された開始条件や演奏経路を確認する。 確認されたスナップショットアンカーを返し、スコアルートを終了します。 |
| `inspect_performance_plan_route(self, plan_id: str) -> dict[str, object]` | 有限の演奏プランをたどり、譜面のどの区間がどの順番で演奏されるか調べる。 検証されたスコアメンバーの最終ルートをチェックします。 |
| `inspect_production_device_chain(self, channel_id: str) -> tuple[OstfpProductionDeviceSlot, ...]` | チャンネルの機器スロットと保存された状態を配置順に取得する。 保存されたスロットとチャンネルの順序で地元の状態を無視して読む。 |
| `inspect_production_sidechain(self, connection_id: str) -> OstfpProductionSidechain` | サイドチェーン接続の送信元、送信先、保存済み設定を読み取ります。 |
| `inspect_fit_audio_region_frame(self, region_id: str, source_tick: int, max_checks: int) -> 'OstfpFitAudioRegionFrame'` | fitリージョンの指定Source Tickから、元素材の正確なフレーム位置と音程方針を取得する。 素材が結び付いたfitリージョンについて、範囲内のSource Tickから正確な素材フレーム位置を読む。 |
| `inspect_plan_source_ticks(self, plan_id: str, output_frames: Sequence[int], sample_rate_hz: int, max_checks: int) -> tuple['OstfpPlanSourceTick', ...]` | 有限Planの出力フレームを、Visitと元のSource Tickに対応付ける。 順序付き有限Planの開始から数えた出力フレームを、元の正確なSource Tickへ対応付ける。 |
| `inspect_fit_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction, ...]` | 整数または分数のSource Tickをまとめて指定し、fitリージョンの素材フレーム位置を入力順に取得する。 素材が結び付いたリージョンを一度だけ探索し、整数または分数のSource Tickを入力順に変換する。 |
| `inspect_native_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction \| None, ...]` | Source Tickをネイティブ素材のクロップ範囲に対応付ける。素材フレームがない位置にはNoneを返す。 |
| `inspect_native_audio_region_placement(self, region_id: str, max_checks: int) -> 'OstfpNativeAudioRegionPlacement'` | ソースTick上の正確な配置と、束縛されたネイティブ音声の切り出しを取得します。 |
| `inspect_native_audio_region_placements(self, region_ids: Sequence[str], max_checks: int) -> tuple['OstfpNativeAudioRegionPlacement', ...]` | 複数の保存済みネイティブ配置を共通の検査上限で取得します。 |
| `inspect_production_sidechains(self, device_id: str) -> tuple[OstfpProductionSidechain, ...]` | デバイス宛ての保存済みサイドチェーン接続をProductionの記録順で取得します。 |
| `inspect_native_sidechain_binding(self, connection_id: str, port: OstfpNativeSidechainPort) -> OstfpNativeSidechainBindingStatus` | 保存済みの接続を、アダプターが観測したサイドチェーン入力と照合します。 |
| `inspect_audio_visit_override_diagnostics(self, max_checks: int, include_saved_selection: bool=False) -> tuple[OstfpAudioSelectionDiagnostic, ...]` | Visit別のテイク指定で生じる音声選択の問題を、対象と一緒に表示する。 |
| `validate_visit_audio_model(self, plan_id: str, visit_id: str, max_checks: int, max_intervals: int) -> tuple[int, int]` | Visit内で音声モデルを点検し、確認した区間数とVisitの終端を得る。 チェックインされた間隔数と独占的な Visit end Tick を返します。 |
| `inspect_visit_playback(self, plan_id: str, visit_id: str, visit_tick: int, max_checks: int) -> OstfpVisitPlaybackInspection` | Visit内のカーソル位置における選択とProductionの状態を合わせて調べる。 最終的な訪問決定と生産状態を1つの訪問関連のタックで組み合わせる。 |
| `inspect_playback_at(self, source_tick: int) -> OstfpPlaybackAtInspection` | 譜面上の指定tickで再生に必要な資料と準備状態を調べる。 レポートは、オリジナルソースのTickでプレイバックの前提条件を制限しています。 |
| `inspect_production_automation(self, source_tick: int) -> tuple[OstfpAutomationValue, ...]` | 譜面上の指定tickで、保存されたオートメーションレーンの値を評価する。 オリジナルソースのTickで作られた自動化ラインを評価します。 |
| `inspect_live_audio_comp(self, group_id: str, *, manual_comp_id: object=_ABSENT, launch_index: object=_ABSENT, unit_draw: object=_ABSENT) -> OstfpLiveAudioInspection` | ライブ起動条件で選ばれるCompを調べ、保存済みの選択を保持する。 送料の更新や保存された選択なしで無料のリリースをチェックします。 |
| `inspect_audio_visit(self, plan_id: str, visit_id: str, max_checks: int) -> OstfpAudioVisitInspection` | 反復演奏の今回のVisitで、どのCompのどの音声区間を使うか調べる。 Finite-Visit ソース スライドをチェックし、保存された選択を変換せずに。 |
| `read_member(self, path: str) -> ByteSequence` | パッケージ内のファイルを指定パスで読み出す。 |
| `resolve_resource(self, document_path: str, resource_kind: str, resource_id: str) -> ByteSequence` | 文書が参照する素材を特定して利用する。 |

**この型を使う操作** [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) · [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) · [inspect_draft_history_project](migrate.md#inspect_draft_history_project) · [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) · [inspect_edition_generation_context](generation.md#inspect_edition_generation_context)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L629) · [操作の契約](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpinterchangeoriginal)

**使う場面**　取り込み時に保存した外部形式の原本を取り出したい。

**得られるもの**　指定した元資料のバイト列と識別情報を取得できる。元資料の媒体形式を維持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpInterchangeOriginal
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `source_id: str` | — |
| `resource_id: str` | — |
| `media_type: str` | — |
| `output: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

**この型を使う操作** [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3552)

## OstfpLimits

[EN](../../../../en/sdk/reference/python/archive.md#ostfplimits) · [ES](../../../../es/sdk/reference/python/archive.md#ostfplimits) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfplimits)

**使う場面**　大きすぎるプロジェクトを開く際のメモリ使用を制限したい。

**得られるもの**　アーカイブのサイズ、メンバー数、展開量などに、呼び出し側で扱える上限を指定する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpLimits
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `max_archive_bytes: int` | — |
| `max_members: int` | — |
| `max_expanded_bytes: int` | — |

**この型を使う操作** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_zip.py#L12) · [操作の契約](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpliveaudioinspection)

**使う場面**　演奏時に手動指定や起動順などの条件でテイクを選びたい。

**得られるもの**　ライブ選択の条件を与え、使われるCompやリージョン、代替選択の理由を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpLiveAudioInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: _LiveAudioSource` | — |
| `fallback_reason: _LiveAudioFallback \| None` | — |
| `region_ids: tuple[str, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L391)

## OstfpManifestAssetStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection)

**使う場面**　素材一覧と資源束縛を読み込む前に記述ミスを確認したい。

**得られるもの**　Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpManifestAssetStructureInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3586)

## OstfpManifestStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmanifeststructureinspection)

**使う場面**　Manifest自体の記述を検査したい。

**得られるもの**　Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpManifestStructureInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3604)

## OstfpMidiEntryOrder

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientryorder) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientryorder) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientryorder)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpMidiEntryOrder
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: int \| None` | — |
| `order: int` | — |
| `order_status: Literal['unique-key', 'tied-key', 'unresolved-route']` | — |
| `value: int \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L530)

## OstfpMidiEntryProgram

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientryprogram) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientryprogram) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientryprogram)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpMidiEntryProgram
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bank_msb: int \| None` | — |
| `bank_lsb: int \| None` | — |
| `status: Literal['explicit', 'missing-bank', 'ambiguous-order']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L550)

## OstfpMidiEntryState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientrystate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientrystate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientrystate)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpMidiEntryState
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `bus_id: str` | — |
| `channel: int` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `controller: int \| None` | — |
| `source_entry_tick: int` | — |
| `value: int \| None` | — |
| `status: Literal['explicit', 'tied-key']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L539)

## OstfpMidiEntryWarning

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientrywarning) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientrywarning) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientrywarning)

**使う場面**　曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい。

**得られるもの**　進入点でのイベント順、バンク・プログラム、引き継ぐ値や不確定な点を調べられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpMidiEntryWarning
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `channel: int \| None` | — |
| `source_event_tick: int` | — |
| `source_entry_tick: int` | — |
| `bus_id: str \| None` | — |
| `bus_status: Literal['resolved', 'undeclared', 'missing', 'ambiguous']` | — |
| `effective_channel: int \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L516)

## OstfpMigrationSource

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmigrationsource) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmigrationsource)

**使う場面**　旧版プロジェクトを移行してよいか事前に調べたい。

**得られるもの**　譜面とパッケージの版、文書・素材の一覧、移行を妨げる項目と原本を確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpMigrationSource
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `profiles: tuple[MigrationProfileDeclaration, ...]` | — |
| `assets: tuple[MigrationAssetDeclaration, ...]` | — |
| `inventory_status: str` | — |
| `package_diagnostic: Diagnostic \| None` | — |
| `inspection: OstfpInspection \| None` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**この型を使う操作** [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) · [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5261)

## OstfpNativeAudioRegionPlacement

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement)

**使う場面**　保存したリージョンを元の素材と正確な時刻に配置したい。

**得られるもの**　参照する素材と切り出し範囲、サンプルレート、開始と終端の正確な位置を取得できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

保存したネイティブAudio Regionの正確な位置と、束縛された素材の切り出し範囲。

~~~python
OstfpNativeAudioRegionPlacement
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `sample_rate_hz: int` | — |
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1827) · [操作の契約](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativephase) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativephase) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativephase)

**使う場面**　音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい。

**得られるもの**　開始・終了の位相やフレーム端数を保持し、境界の丸めや素材の終端処理を決められる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpNativePhase
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `status: Literal['integrated', 'missing-sample-rate', 'invalid-tempo-map', 'missing-tempo', 'precision-limit']` | — |
| `start: OstfpFrameFraction \| None` | — |
| `end: OstfpFrameFraction \| None` | — |
| `exhaustion: Literal['exhausted-at-entry', 'reaches-window-end', 'within-window'] \| None` | — |
| `mode: Literal['native']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L333)

## OstfpNativeSidechainBindingStatus

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus)

**使う場面**　保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい。

**得られるもの**　デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpNativeSidechainBindingStatus = Literal['device-mismatch', 'port-mismatch', 'width-mismatch', 'disabled', 'matched']
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L590)

## OstfpNativeSidechainPort

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativesidechainport) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativesidechainport) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativesidechainport)

**使う場面**　保存済みのサイドチェーンを、ホストが見つけた入力ポートに接続できるか調べたい。

**得られるもの**　デバイスとプラグインの識別情報、ポートID、チャンネル数を照合し、不一致の理由を区別できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

ホストアダプターがロード済みデバイスで観測したサイドチェーン入力です。

~~~python
OstfpNativeSidechainPort
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `device_id: str` | — |
| `format: Literal['clap', 'vst3', 'au']` | — |
| `plugin_id: str` | — |
| `port_id: str` | — |
| `channels: int` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L580) · [操作の契約](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativestateinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativestateinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativestateinspection)

**使う場面**　保存済みのプラグイン状態を復元するのに必要な素材を探したい。

**得られるもの**　デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpNativeStateInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `required_by_saved_selection: bool` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L261)

## OstfpPlanSourceTick

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplansourcetick) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplansourcetick) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplansourcetick)

**使う場面**　反復やジャンプのある再生で、出力フレームが元の曲のどこか知りたい。

**得られるもの**　Visitと区間を特定し、丸めていないSource Tickを得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

順序付き有限Planの出力フレームに対応する元のSource Tick。

~~~python
OstfpPlanSourceTick
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `output_frame: int` | — |
| `visit_id: str` | — |
| `segment_index: int` | — |
| `source_tick: OstfpFrameFraction` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1804) · [操作の契約](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackatinspection)

**使う場面**　特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。

**得られるもの**　その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackAtInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `source_tick: int` | — |
| `regions: tuple[OstfpPlaybackAtRegion, ...]` | — |
| `device_states: tuple[OstfpPlaybackDeviceState, ...]` | — |
| `portable_devices: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `native_state_requirements: tuple[OstfpPlaybackNativeState, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L467)

## OstfpPlaybackAtRegion

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackatregion) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackatregion) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackatregion)

**使う場面**　特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい。

**得られるもの**　その時点の選択とルーティングを追い、リージョンやチャンネルが再生対象になるか判断できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackAtRegion
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `region_muted: bool` | — |
| `channel_muted: bool \| None` | — |
| `status: _AudioRegionStatus` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L413)

## OstfpPlaybackDeviceState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackdevicestate)

**使う場面**　ミキサーのエフェクト列を保存時の順番と状態で表示したい。

**得られるもの**　各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackDeviceState
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L424)

## OstfpPlaybackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackinspection)

**使う場面**　開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。

**得られるもの**　保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `regions: tuple[OstfpPlaybackRegionInspection, ...]` | — |
| `selection_issues: tuple[str, ...]` | — |
| `selection_diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L251)

## OstfpPlaybackNativeState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybacknativestate)

**使う場面**　保存済みのプラグイン状態を復元するのに必要な素材を探したい。

**得られるもの**　デバイスと状態素材との対応・利用状況を確認し、適切なホストに引き渡せる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackNativeState
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L431)

## OstfpPlaybackRegionInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackregioninspection)

**使う場面**　開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい。

**得られるもの**　保存された素材の選択と問題箇所から、再生に使えるリージョンを絞れる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackRegionInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `source_asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `status: _AudioRegionStatus` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L210)

## OstfpPlaybackRouteAt

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackrouteat)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackRouteAt
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |
| `gate: _PlaybackRouteGate` | — |
| `tap_point: Literal['preFader', 'postFader'] \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L441)

## OstfpPlaybackRoutingAt

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackroutingat)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpPlaybackRoutingAt
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `edges: tuple[OstfpPlaybackRouteAt, ...]` | — |
| `master_path_channel_ids: tuple[str, ...] \| None` | — |
| `solo: OstfpSoloInspection \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L460)

## OstfpPortableDeviceInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpportabledeviceinspection)

**使う場面**　デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。

**得られるもの**　出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~python
OstfpPortableDeviceInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `routing: OstfpPortableRoutingInspection \| None` | — |
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `graph_id: str \| None` | — |
| `status: Literal['disabled', 'missing-graph', 'role-mismatch', 'missing-production-pin', 'invalid-connections', 'instantaneous-cycle', 'mapped']` | — |
| `output_node_ids: tuple[str, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L169)

## OstfpPortableRoutingInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpportableroutinginspection)

**使う場面**　デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい。

**得られるもの**　出力ノードや資源参照、必要なサイドチェーンなど、実行を準備するための情報を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~python
OstfpPortableRoutingInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `channel_id: str \| None` | — |
| `slot_status: Literal['missing-slot', 'ambiguous-slot', 'slot-width-mismatch', 'mapped']` | — |
| `sidechains: tuple[OstfpSidechainInspection, ...]` | — |
| `missing_required_sidechain_port_ids: tuple[str, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L161)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpprefixinspection)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpPrefixInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `scope: str` | — |

**この型を使う操作** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L13)

## OstfpProductionDeviceSlot

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductiondeviceslot)

**使う場面**　ミキサーのエフェクト列を保存時の順番と状態で表示したい。

**得られるもの**　各デバイスの有効・バイパス状態をたどれる。スロット情報には指定されたプラグインや保存状態も含まれる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpProductionDeviceSlot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `device_id: str` | — |
| `role: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `on_unavailable: Literal['reportAndPreserve', 'preserveAndBypass', 'preserveAndSilence'] \| None` | — |
| `plugin: Mapping[str, object] \| None` | — |
| `state: OstfpNativeStateInspection \| None` | — |
| `state_bytes: ByteSequence \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L613)

## OstfpProductionHostExtension

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionhostextension) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionhostextension)

**使う場面**　制作セッションのホスト拡張を扱えるアダプターへ渡したい。

**得られるもの**　対象拡張のデータと所属文書を特定し、汎用SDKで内部形式を解釈せずに引き渡せる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpProductionHostExtension
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `production: ByteSequence` | — |
| `original: ByteSequence` | — |
| `data: object` | — |
| `inspection_scope: str` | — |

**この型を使う操作** [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6877)

## OstfpProductionRoute

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroute) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroute) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroute)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpProductionRoute
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L181)

## OstfpProductionRoutingInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroutinginspection)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpProductionRoutingInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `edges: tuple[OstfpProductionRoute, ...]` | — |
| `issues: tuple[OstfpProductionRoutingIssue, ...]` | — |
| `cycle_status: Literal['detected', 'indeterminate', 'not-detected']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L196)

## OstfpProductionRoutingIssue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroutingissue)

**使う場面**　チャンネルの音がどの経路を通ってマスターへ届くか調べたい。

**得られるもの**　入出力チャンネルと接続状態をたどり、経路の欠落や検査対象の問題を確認できる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpProductionRoutingIssue
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `path: str` | — |
| `code: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L190)

## OstfpProductionSidechain

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionsidechain) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionsidechain) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionsidechain)

**使う場面**　保存済みのサイドチェーンの信号源とゲイン・パンを取得したい。

**得られるもの**　接続IDから、送信元チャンネルとパン、送信先のデバイスとポート、ゲイン、タップ位置とミュート設定を読み取れる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

解決済みの Production 経路における保存済み接続、送信先、送信元の設定です。

~~~python
OstfpProductionSidechain
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `source_channels: int` | — |
| `source_gain_db: float` | — |
| `source_muted: bool` | — |
| `target_channel_id: str` | — |
| `target_device_id: str` | — |
| `target_port_id: str` | — |
| `tap_point: Literal['preFader', 'postFader']` | — |
| `follow_mute: bool` | — |
| `gain_db: float` | — |
| `enabled: bool` | — |
| `source_pan: float \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L594) · [操作の契約](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfprenderalternativeinspection)

**使う場面**　プラグインを使えない環境で、保存された代替レンダーを探したい。

**得られるもの**　どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpRenderAlternativeInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `device_id: str` | — |
| `graph_id: str` | — |
| `asset_id: str` | — |
| `asset_status: _StoredAssetStatus` | — |
| `region_ids: tuple[str, ...]` | — |
| `saved_region_ids: tuple[str, ...]` | — |
| `issues: tuple[str, ...]` | — |
| `relationship: Literal['unassessed', 'approximation'] \| None` | — |
| `basis: Literal['author-declaration', 'authored-fixture'] \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L269)

## OstfpResourceMetadataIssue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourcemetadataissue)

**使う場面**　グラフや付属文書から指した素材が使えない理由を調べたい。

**得られるもの**　参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpResourceMetadataIssue = Literal['coefficient-byte-length', 'sample-rate', 'audio-channels', 'source-frame-range', 'sample-loop-range']
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L130)

## OstfpResourceStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourcestructureinspection)

**使う場面**　譜面やDSP文書の資源行をまとめて点検したい。

**得られるもの**　対応する文書の資源構造について、文書ごとの問題箇所を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpResourceStructureInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**この型を使う操作** [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3654)

## OstfpResourceUseInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourceuseinspection)

**使う場面**　グラフや付属文書から指した素材が使えない理由を調べたい。

**得られるもの**　参照元と対象資源、その解決状態やメタデータ上の問題箇所をたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpResourceUseInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `dsp_graph_id: str \| None` | — |
| `metadata_issues: tuple[OstfpResourceMetadataIssue, ...]` | — |
| `document_path: str` | — |
| `source_pointer: str` | — |
| `target_document_path: str \| None` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `status: Literal['bound', 'unbound', 'undeclared', 'wrong-kind', 'missing-production', 'missing-production-pin']` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L134)

## OstfpScoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview)

**使う場面**　既存の副題の変更を確定前に見たい。

**得られるもの**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアサブタイトルを置き換えるためのプレビュー。

~~~python
OstfpScoreSubtitleEditPreview
~~~

**この型を使う操作** [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5427)

## OstfpScoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview)

**使う場面**　副題の有無を変える際に変更を事前確認したい。

**得られるもの**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアサブタイトルを追加または削除するためのプレビュー。

~~~python
OstfpScoreSubtitlePresenceEditPreview
~~~

**この型を使う操作** [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) · [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5432)

## OstfpScoreTitleEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoretitleeditpreview)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアタイトルの代わりについて。

~~~python
OstfpScoreTitleEditPreview
~~~

**この型を使う操作** [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5422)

## OstfpScoreTitleImpact

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoretitleimpact)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpScoreTitleImpact
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `pointer: str` | — |
| `target_path: str` | — |
| `kind: Literal['score-digest', 'companion-digest', 'production-digest']` | — |
| `current_sha256: str` | — |
| `resulting_sha256: str \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5398)

## OstfpSidechainInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpsidechaininspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpsidechaininspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpsidechaininspection)

**使う場面**　ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。

**得られるもの**　選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpSidechainInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `target_port_id: str` | — |
| `enabled: bool` | — |
| `status: _SidechainStatus` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L152)

## OstfpSoloInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpsoloinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpsoloinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpsoloinspection)

**使う場面**　ソロ再生やサイドチェーンで実際に残る信号経路を確認したい。

**得られるもの**　選択された音源チャンネルやサイドチェーンの接続・有効状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpSoloInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `active: bool` | — |
| `selected_source_channel_ids: tuple[str, ...]` | — |
| `source_channel_ids_with_master_path: tuple[str, ...]` | — |
| `eligible_sidechain_ids: tuple[str, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L452)

## OstfpStoredRenderersInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpstoredrenderersinspection)

**使う場面**　プラグインを使えない環境で、保存された代替レンダーを探したい。

**得られるもの**　どのデバイス・リージョンに使う素材か、宣言された関係と利用状態を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

~~~python
OstfpStoredRenderersInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `native_states: tuple[OstfpNativeStateInspection, ...]` | — |
| `alternatives: tuple[OstfpRenderAlternativeInspection, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L283)

## OstfpValidationReport

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvalidationreport) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvalidationreport)

**使う場面**　プロジェクトを開けない理由を段階別に利用者に示したい。

**得られるもの**　ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpValidationReport
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `stage: Literal['zip', 'manifest', 'members', 'resources', 'reproducibility-graph', 'take-groups', 'special-tracks', 'core-vocal-references', 'interchange', 'generation-context']` | — |
| `original: ByteSequence` | — |
| `manifest: ByteSequence \| None` | — |
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `unbound_evidence: tuple[UnboundOstfpResource, ...]` | — |
| `unbound_evidence_truncated: bool` | — |

**この型を使う操作** [validate_ostfp](archive.md#validate_ostfp)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3683)

## OstfpVelocityEditReview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditreview)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
OstfpVelocityEditReview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `role: str` | — |
| `reasons: tuple[str, ...]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6830)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
OstfpVelocityEditReviewError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, reviews: tuple[OstfpVelocityEditReview, ...])` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6836) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVelocityEditScope

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditscope)

**使う場面**　パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい。

**得られるもの**　対象のパッケージ識別情報と、どの文書をなぜ確認する必要があるかを調べられる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~python
OstfpVelocityEditScope
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `package_review_required: bool` | — |
| `reviews: tuple[OstfpVelocityEditReview, ...]` | — |

**この型を使う操作** [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) · [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6843)

## OstfpVisitPlaybackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvisitplaybackinspection)

**使う場面**　同じ小節を再演したときのトラックごとの発音条件を知りたい。

**得られるもの**　Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpVisitPlaybackInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `fixed_events: OstfpFixedVisitEvents` | — |
| `score_tracks: tuple[OstfpVisitScoreTrackInspection, ...]` | — |
| `visit_tick: int` | — |
| `segment_index: int` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L570)

## OstfpVisitScoreTrackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection)

**使う場面**　同じ小節を再演したときのトラックごとの発音条件を知りたい。

**得られるもの**　Visitでの実現方法、ソロ、マスターへの経路などを照合し、その通過での扱いを判断できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
OstfpVisitScoreTrackInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `track_id: str` | — |
| `channel_id: str \| None` | — |
| `enabled: bool` | — |
| `realization: _VisitRealization` | — |
| `realization_source: Literal['part', 'plan-default']` | — |
| `status: _VisitTrackStatus` | — |
| `solo_selected: bool \| None` | — |
| `master_path: bool \| None` | — |
| `playing_role: str \| None` | — |
| `playing_role_source: Literal['visit-part', 'direction', 'track'] \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L481)

## package_score

[EN](../../../../en/sdk/reference/python/archive.md#package_score) · [ES](../../../../es/sdk/reference/python/archive.md#package_score) · [ZH](../../../../zh/sdk/reference/python/archive.md#package_score)

**使う場面**　手元の単体譜面をプロジェクト形式で渡したい。

**得られるもの**　譜面の原本をそのまま収め、Manifestを作って読み直したOSTFPが得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアを再現することなく、単なる OSTFP のスコアを作成し、再開します。

~~~python
package_score(source: bytes | bytearray, limits: OstfpLimits, project_id: str, title: str) -> OstfpInspection
~~~

**呼び出し方** `package_score(source, limits, project_id, title)`

**戻り値** `OstfpInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3501) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [実際の呼び出し](../../../../../../examples/sdk/check-addressed-note-ump-route.py#L264)

## preflight_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#preflight_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#preflight_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#preflight_edition_ostfp)

**使う場面**　OSTFPを開く前に、利用できる操作と追加検証を知りたい。

**得られるもの**　原本保持、読み取り、試聴、編集、レンダー、リアルタイム処理を個別に確認できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

開封と原本保持を判定し、指定されていれば確認済み原本のSHA-256を先に照合します。

~~~python
preflight_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None, include_score_overview: bool=False, expected_archive_sha256: str | None=None) -> dict[str, object]
~~~

**呼び出し方** `preflight_edition_ostfp(source, limits, external_assets=external_assets, include_score_overview=include_score_overview, expected_archive_sha256=expected_archive_sha256)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L111) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L36)

## preview_ostfp_score_subtitle_addition

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition)

**使う場面**　副題を持たない曲に副題を追加する前に変更案を確認したい。

**得られるもの**　追加操作のプレビューを得て、元の識別情報と照合できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

欠けているスコアサブタイトルを入力するパッケージの影響を予測します。

~~~python
preview_ostfp_score_subtitle_addition(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**呼び出し方** `preview_ostfp_score_subtitle_addition(source, subtitle, limits)`

**戻り値** `OstfpScoreSubtitlePresenceEditPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6521) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_edit

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit)

**使う場面**　既存の副題の変更を確定前に見たい。

**得られるもの**　副題差し替えのプレビューで、原本と変更結果を比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

インベントリーは既存のスコアサブタイトルの置き換えによって影響される結合を消化します。

~~~python
preview_ostfp_score_subtitle_edit(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitleEditPreview
~~~

**呼び出し方** `preview_ostfp_score_subtitle_edit(source, subtitle, limits)`

**戻り値** `OstfpScoreSubtitleEditPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6510) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_removal

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal)

**使う場面**　副題の有無を変える際に変更を事前確認したい。

**得られるもの**　副題フィールドの追加・削除の確認に使う変更前後の情報を扱える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを削除するパッケージの影響を予測します。

~~~python
preview_ostfp_score_subtitle_removal(source: bytes | bytearray, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**呼び出し方** `preview_ostfp_score_subtitle_removal(source, limits)`

**戻り値** `OstfpScoreSubtitlePresenceEditPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6532) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_title_edit

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_title_edit)

**使う場面**　曲名変更を確定する前に、元データと変更後の影響を比較したい。

**得られるもの**　変更前後の識別情報を照合できる。パッケージでは関連文書への影響も確認する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

スコアタイトル編集によって影響された検証された先住民の消化結合を記録します。

~~~python
preview_ostfp_score_title_edit(source: bytes | bytearray, title: str, limits: OstfpLimits) -> OstfpScoreTitleEditPreview
~~~

**呼び出し方** `preview_ostfp_score_title_edit(source, title, limits)`

**戻り値** `OstfpScoreTitleEditPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6499) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1189)

## ProductionWaveEvidenceReview

[EN](../../../../en/sdk/reference/python/archive.md#productionwaveevidencereview) · [ES](../../../../es/sdk/reference/python/archive.md#productionwaveevidencereview) · [ZH](../../../../zh/sdk/reference/python/archive.md#productionwaveevidencereview)

**使う場面**　WAV束縛の前に確認済みプロジェクトを履歴へ保存したい。

**得られるもの**　保存先と新しい証拠IDを明示し、編集前の証拠を履歴から復元できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

~~~python
ProductionWaveEvidenceReview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `history_id: str` | — |
| `history_path: str` | — |
| `new_ids: Mapping[str, str]` | — |
| `max_document_bytes: int` | — |

**この型を使う操作** [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) · [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) · [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) · [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) · [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L20) · [操作の契約](../../API_REFERENCE.md#bind-the-original-production-wav)

## read_core_source_frame_positions

[EN](../../../../en/sdk/reference/python/archive.md#read_core_source_frame_positions) · [ES](../../../../es/sdk/reference/python/archive.md#read_core_source_frame_positions) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_core_source_frame_positions)

**使う場面**　テンポ変更を含むスコア上の打点を音声のサンプル位置に変換したい。

**得られるもの**　元のBPM値から音声フレームを正確に積分し、分数と丸め後の位置を返す。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

昇順のSource Tickを正確なフレーム分数とサンプル位置に変換します。ちょうど半フレームなら偶数側を選びます。

~~~python
read_core_source_frame_positions(source: bytes | bytearray, source_ticks: Sequence[int], sample_rate_hz: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceFramePosition, ...]
~~~

**呼び出し方** `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

**戻り値** `tuple[CoreSourceFramePosition, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1841) · [操作の契約](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [実際の呼び出し](../../../../../../examples/sdk/check-addressed-note-mpe-route.py#L40)

## read_core_source_tick_positions

[EN](../../../../en/sdk/reference/python/archive.md#read_core_source_tick_positions) · [ES](../../../../es/sdk/reference/python/archive.md#read_core_source_tick_positions) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_core_source_tick_positions)

**使う場面**　WAVの開始位置からノート候補をスコア上の時刻に合わせたい。

**得られるもの**　音声フレームの位置をテンポ変更に沿ってSource Tickの既約分数に変換する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

指定したSource Tickを起点に、昇順の音声フレーム位置を記述されたテンポマップに沿って変換します。

~~~python
read_core_source_tick_positions(source: bytes | bytearray, audio_frames: Sequence[int], sample_rate_hz: int, origin_source_tick: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceTickPosition, ...]
~~~

**呼び出し方** `read_core_source_tick_positions(source, audio_frames, sample_rate_hz, origin_source_tick, max_input_bytes, max_checks)`

**戻り値** `tuple[CoreSourceTickPosition, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1880) · [操作の契約](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [実際の呼び出し](../../../../../../examples/sdk/audio-analysis/analysis.py#L83)

## read_ostfp_document_bytes

[EN](../../../../en/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [ES](../../../../es/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_ostfp_document_bytes)

**使う場面**　パッケージから特定のScoreや付属文書を原本のまま取り出したい。

**得られるもの**　宣言パスとダイジェストを照合した対象文書のバイト列を使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

独特に宣言されたスコアまたは同伴を読み、その正確に保存された道と消化によって読む。

~~~python
read_ostfp_document_bytes(source: bytes | bytearray, limits: OstfpLimits, path: str) -> OstfpDocumentBytes
~~~

**呼び出し方** `read_ostfp_document_bytes(source, limits, path)`

**戻り値** `OstfpDocumentBytes`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5302) · [操作の契約](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L201)

## remove_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_candidate_production_host_extension)

**使う場面**　プロジェクトから指定したホスト拡張だけを外したい。

**得られるもの**　一意に特定した拡張を取り除いたパッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

候補生産からユニークに特定されたホスト拡張子を削除します。

~~~python
remove_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str) -> ByteSequence
~~~

**呼び出し方** `remove_candidate_production_host_extension(source, expected, limits, namespace, version)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7173) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1729)

## remove_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_ostfp_device_automation_point)

**使う場面**　デバイスのステップオートメーション点を1点削除したい。

**得られるもの**　元のZIPを照合し、他の点を保持したまま指定のSource Tickから点を除いたOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

点が二つ以上ある保存済みデバイス用ステップレーンから、一点を削除する準備を行う。

~~~python
remove_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int) -> ByteSequence
~~~

**呼び出し方** `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7449) · [操作の契約](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L65)

## remove_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_ostfp_score_subtitle)

**使う場面**　保存済みの副題を取り除きたい。

**得られるもの**　副題のフィールドを削除した出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを削除し、サポートされた OSTFP パートナーをリバンドします。

~~~python
remove_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方** `remove_ostfp_score_subtitle(source, expected, limits)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6623) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_package_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence)

**使う場面**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

候補者マニフェストのタイトルを編集し、明示的に内蔵証拠を再編します。

~~~python
replace_candidate_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**呼び出し方** `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3910) · [操作の契約](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [実際の呼び出し](../../../../../../examples/sdk/musicxml-playback/check_ostfp_tempo_save.py#L23)

## replace_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_production_host_extension)

**使う場面**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

OSTFP 候補者の既存の無形の支払い負荷を、スコアを再結びつけることなく置き換える。

~~~python
replace_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**呼び出し方** `replace_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7139) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1734)

## replace_candidate_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_score_title)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スコアのタイトルを、スコアされたメタデータの再書き契約の範囲内で候補者 OSTFP に編集します。

~~~python
replace_candidate_score_title(source: bytes | bytearray, limits: OstfpLimits, title: str)
~~~

**呼び出し方** `replace_candidate_score_title(source, limits, title)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3981) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し](../../../../../../examples/sdk/daw-extensions/reopen_shared_ostfp.py#L47)

## replace_draft_package_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence)

**使う場面**　プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい。

**得られるもの**　パッケージの題名と影響を受ける証拠の結合を更新した出力を得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

マニフェストのタイトルを編集し、あらゆる内蔵証拠を明確に再編します。

~~~python
replace_draft_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `replace_draft_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3891) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_draft_score_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence)

**使う場面**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

スコアのタイトルを編集し、許可された同伴を返し、証拠を再確認します。

~~~python
replace_draft_score_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**呼び出し方** `replace_draft_score_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3920) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_minimal_ostfp_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

新しい最低OSTFPを生成し、スコアタイトルが変更され、マニフェストの消化に合致します。

~~~python
replace_minimal_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方** `replace_minimal_ostfp_score_title(source, expected, title, limits)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6593) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_device_automation_point)

**使う場面**　デバイスの保存済みステップオートメーションを1点編集したい。

**得られるもの**　元のZIPを照合し、指定したSource Tickの正規化値とProduction文書のハッシュを更新したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みのデバイス用ステップレーンで、既存のSource Tickにある正規化値の変更を準備する。

~~~python
replace_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**呼び出し方** `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7433) · [操作の契約](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L140)

## replace_ostfp_plugin_state

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_plugin_state)

**使う場面**　既存のプラグインスロットに編集後の状態を保存したい。

**得られるもの**　元のZIPと装置の識別情報を照合し、そのスロット専用の状態素材だけを差し替えたOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

OSTFP 2.0で一つのスロットに専用で結び付いたネイティブプラグイン状態を差し替える準備を行う。

~~~python
replace_ostfp_plugin_state(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, channel_id: str, device_id: str, plugin_format: Literal['vst3', 'clap', 'au'], plugin_id: str, state: bytes | bytearray) -> ByteSequence
~~~

**呼び出し方** `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7180) · [操作の契約](../../API_REFERENCE.md#replace-saved-plug-in-state) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L613)

## replace_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_score_subtitle)

**使う場面**　保存済みの副題を新しい表記に直したい。

**得られるもの**　対象の副題を置き換えた出力を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

既存のスコアサブタイトルを置き換え、サポートされている OSTFP パートナーをリバンクします。

~~~python
replace_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方** `replace_ostfp_score_subtitle(source, expected, subtitle, limits)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6607) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_score_title)

**使う場面**　譜面の曲名を書き換えて保存したい。

**得られるもの**　対応する形式・構成のScoreの曲名を変更した出力を得られる。パッケージの題名は別項目。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

OSTFPでスコアタイトルを置き換え、すべての宣言された地元の資産と関連を保有します。

~~~python
replace_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方** `replace_ostfp_score_title(source, expected, title, limits)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6600) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1201)

## replace_ostfp_sidechain_gain

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain)

**使う場面**　コンプレッサーなどの検出入力に送る静的なゲインを保存したい。

**得られるもの**　元のZIP、接続ID、送信先デバイスIDを照合し、接続ゲインとProduction文書のハッシュを更新したOSTFPを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みの Production のサイドチェーン接続の静的ゲインを変更する候補を作ります。

~~~python
replace_ostfp_sidechain_gain(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, connection_id: str, target_device_id: str, gain_db: float) -> ByteSequence
~~~

**呼び出し方** `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7383) · [操作の契約](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [実際の呼び出し](../../../../../../examples/sdk/replay-direct-sidechain-auditions.py#L202)

## set_candidate_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#set_candidate_score_subtitle)

**使う場面**　6.0の単体Scoreまたは対応するパッケージで副題を設定したい。

**得られるもの**　対応する副題編集の結果を、元の入力と別の出力として取得できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

候補者 スコア サブタイトルを設定するか、None を提供することによって削除します。

~~~python
set_candidate_score_subtitle(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None)
~~~

**呼び出し方** `set_candidate_score_subtitle(source, limits, subtitle)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3987) · [操作の契約](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## set_draft_score_subtitle_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence)

**使う場面**　草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい。

**得られるもの**　対応するメタデータ編集と証拠の再発行を行える。付随するレンダーの扱いは編集オプションで指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project) · [能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

プロジェクト スコア サブタイトルを設定するか、None を提供することによって削除します。

~~~python
set_draft_score_subtitle_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**呼び出し方** `set_draft_score_subtitle_and_reissue_evidence(source, limits, subtitle, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3929) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## stage_draft_track_freeze

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_freeze) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_freeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_freeze)

**使う場面**　検証済みのレンダーをフリーズ音声として保存したい。

**得られるもの**　元の素材を保持し、音声・Manifest参照・Productionレコードを含む保存候補のOSTFPを得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

外部でレンダーしたPCM WAVEをフリーズ草案として準備します。条件付き保存はホストが管理します。

~~~python
stage_draft_track_freeze(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**呼び出し方** `stage_draft_track_freeze(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**戻り値** `DraftTrackFreezeStaging`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L221) · [操作の契約](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L74)

## stage_draft_track_rerender

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_rerender) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_rerender) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_rerender)

**使う場面**　フリーズ中のトラックを新しいレンダー音声に切り替えたい。

**得られるもの**　古いWAVと他トラックを保持し、選択トラックのフリーズ音声を差し替えたOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みフリーズをホストの新しいレンダーに差し替え、以前のWAVEを保持します。

~~~python
stage_draft_track_rerender(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**呼び出し方** `stage_draft_track_rerender(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**戻り値** `DraftTrackFreezeStaging`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L230) · [操作の契約](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [実際の呼び出し](../../../../../../examples/sdk/track-freeze/check-host.py#L161)

## stage_draft_track_unfreeze

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_unfreeze)

**使う場面**　現在のミキサー設定を保ってトラックのフリーズを解除したい。

**得られるもの**　対象の記録だけを外し、レンダー素材と他のフリーズを保持したOSTFPの保存候補を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

レンダーとミキサー設定すべてを保持して、フリーズ記録1件の解除を準備します。

~~~python
stage_draft_track_unfreeze(source: bytes, limits: OstfpLimits, *, channel_id: str, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeStaging
~~~

**呼び出し方** `stage_draft_track_unfreeze(source, limits, channel_id=channel_id, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**戻り値** `DraftTrackUnfreezeStaging`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L326) · [操作の契約](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L139)

## stage_draft_track_unfreeze_all

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all)

**使う場面**　プロジェクト内の全フリーズを一度で解除したい。

**得られるもの**　全対象の元の入力を検査し、レンダー素材とミキサー設定を保持した解除候補と解除対象一覧を得る。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

保存済みの全フリーズトラックを検証し、レンダー素材をすべて保持した一つの解除候補を作ります。

~~~python
stage_draft_track_unfreeze_all(source: bytes, limits: OstfpLimits, *, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeAllStaging
~~~

**呼び出し方** `stage_draft_track_unfreeze_all(source, limits, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**戻り値** `DraftTrackUnfreezeAllStaging`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L337) · [操作の契約](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [実際の呼び出し](../../../../../../examples/sdk/check-frozen-mixed-live.py#L28)

## stage_ostfp_audio_visit_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection)

**使う場面**　繰り返す区間の一回だけ別のテイクを使うか、無音にしたい。

**得られるもの**　指定したVisitのComp選択を保存する候補を作る。Take Groupの既定の選択と他のVisitの設定を保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

対応するProductionルーティングと付随文書を含むOSTFPで、有限Visitの選択候補を作る。

~~~python
stage_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, comp_id: str | None, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**呼び出し方** `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, review=review)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L148) · [操作の契約](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## stage_ostfp_native_audio_region_crop

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop)

**使う場面**　束縛済みの音声リージョンで、元のWAVのどこから何フレームを鳴らすか変更したい。

**得られるもの**　編集元の識別子とフレーム範囲を照合し、保存候補のOSTFPを取得できる。ホストが確定とUndoを管理する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

確認済みOSTFPで、束縛済みネイティブAudio Regionの素材フレーム範囲の変更を準備します。

~~~python
stage_ostfp_native_audio_region_crop(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, source_start_frame: int, source_frame_count: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**呼び出し方** `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, review=review)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L125) · [操作の契約](../../API_REFERENCE.md#stage-a-native-audio-region-crop)

## stage_ostfp_native_audio_region_move

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move)

**使う場面**　束縛済みの音声リージョンを曲の別の位置に移したい。

**得られるもの**　指定したSource Tickから始まる保存候補のOSTFPを取得できる。リージョンの長さとWAVの切り出し範囲は保持する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

確認済みOSTFPで、束縛済みネイティブAudio Regionをタイムライン上で移動する候補を作ります。

~~~python
stage_ostfp_native_audio_region_move(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, start_tick: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**呼び出し方** `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, review=review)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L138) · [操作の契約](../../API_REFERENCE.md#stage-a-native-audio-region-move)

## transfer_reviewed_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension)

**使う場面**　レビューしたホスト拡張の設定をプロジェクトに反映したい。

**得られるもの**　対象の拡張ペイロードを更新したパッケージを得られる。意味の解釈や互換性の判断はホスト側で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [制作](../../../../../OVERVIEW.ja.md#production)

固定 OSTFP 1.4 ソースからホストレビューされた支払い負担を候補者に適用します。

~~~python
transfer_reviewed_production_host_extension(source: bytes | bytearray, expected_source: ArtifactIdentity, target: bytes | bytearray, expected_target: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, reviewed_payload: bytes) -> ByteSequence
~~~

**呼び出し方** `transfer_reviewed_production_host_extension(source, expected_source, target, expected_target, limits, namespace, version, reviewed_payload)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7155) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1708)

## UnboundOstfpResource

[EN](../../../../en/sdk/reference/python/archive.md#unboundostfpresource) · [ES](../../../../es/sdk/reference/python/archive.md#unboundostfpresource) · [ZH](../../../../zh/sdk/reference/python/archive.md#unboundostfpresource)

**使う場面**　文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。

**得られるもの**　所属文書と資源の種類・IDを手掛かりに束縛をたどり、未解決の資源を特定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
UnboundOstfpResource
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L122)

## validate_candidate_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_candidate_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_candidate_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_candidate_audio_model)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

候補者 OSTFP パッケージでオーディオ モデルの発見を報告します。

~~~python
validate_candidate_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**呼び出し方** `validate_candidate_audio_model(source, limits)`

**戻り値** `DraftAudioModelValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3834) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_candidate_audio_take_groups

[EN](../../../../en/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [ES](../../../../es/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_candidate_audio_take_groups)

**使う場面**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

報告書は、プロデュースオーディオ・テイク・グループの候補者OSTFPパッケージの選択診断を保存しました。

~~~python
validate_candidate_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**呼び出し方** `validate_candidate_audio_take_groups(source, limits, max_checks)`

**戻り値** `OstfpAudioTakeGroupValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5383) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1063)

## validate_draft_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_draft_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_draft_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_draft_audio_model)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

オーディオモデルの発見を、先住民のパッケージリーダーから報告します。

~~~python
validate_draft_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**呼び出し方** `validate_draft_audio_model(source, limits)`

**戻り値** `DraftAudioModelValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3829) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#validate_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#validate_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_edition_ostfp)

**使う場面**　6.0のプロジェクトを開き、テイクや付随文書の問題を調べたい。

**得られるもの**　検査結果から同梱文書のパスとJSON Pointerをたどれる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

同梱メンバー、Take Group、Generation Context、Reproducibilityの参照関係を検査します。

~~~python
validate_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> EditionOstfpValidationReport
~~~

**呼び出し方** `validate_edition_ostfp(source, limits, external_assets=external_assets)`

**戻り値** `EditionOstfpValidationReport`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L33) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../examples/sdk/check-ostfp-handoff.py#L385)

## validate_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp)

**使う場面**　プロジェクトを開けない理由を段階別に利用者に示したい。

**得られるもの**　ZIP、Manifest、参照などのどこまで読めたか、診断とともに判断できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

限られたベースラインパッケージチェックを実行し、ステージが失敗したときに捕獲されたバイトを保持します。

~~~python
validate_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpValidationReport
~~~

**呼び出し方** `validate_ostfp(source, limits)`

**戻り値** `OstfpValidationReport`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3694) · [操作の契約](../../API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L997)

## validate_ostfp_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_audio_model)

**使う場面**　非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい。

**得られるもの**　検査できた範囲、診断位置、確認を保留したレンダーなどを識別できる。検査だけで新しい波形は生成されない。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

レポートは、OSTFP 5.4 のオーディオモデルの発見をサポートしています。

~~~python
validate_ostfp_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**呼び出し方** `validate_ostfp_audio_model(source, limits)`

**戻り値** `DraftAudioModelValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3839) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1011)

## validate_ostfp_audio_take_groups

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups)

**使う場面**　テイクグループやCompの参照ミスを再生前に検出したい。

**得られるもの**　対応するProductionのテイク構成について、所属や選択の問題箇所を調べられる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

報告書は、OSTFPパッケージのためのプロダクションオーディオ・テイク・グループ選択診断を保存しました。

~~~python
validate_ostfp_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**呼び出し方** `validate_ostfp_audio_take_groups(source, limits, max_checks)`

**戻り値** `OstfpAudioTakeGroupValidation`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5376) · [操作の契約](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L952)

## validate_ostfp_core_resource_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure)

**使う場面**　内包Scoreの資源宣言で不正な行を見つけたい。

**得られるもの**　対象のメンバーと診断の位置から、直すべき宣言をたどれる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

現実のマニフェストスコアメンバーコースにおけるリソース構造の発見を報告します。

~~~python
validate_ostfp_core_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpCoreResourceStructureInspection
~~~

**呼び出し方** `validate_ostfp_core_resource_structure(source, limits)`

**戻り値** `OstfpCoreResourceStructureInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3642) · [操作の契約](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L955)

## validate_ostfp_manifest_asset_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure)

**使う場面**　素材一覧と資源束縛を読み込む前に記述ミスを確認したい。

**得られるもの**　Manifestの素材行・束縛行を構造診断し、修正対象を絞れる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

報告は、宣言を解決せずに、資産と結びつき構造を明らかにします。

~~~python
validate_ostfp_manifest_asset_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestAssetStructureInspection
~~~

**呼び出し方** `validate_ostfp_manifest_asset_structure(source, limits)`

**戻り値** `OstfpManifestAssetStructureInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3593) · [操作の契約](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L960)

## validate_ostfp_manifest_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_manifest_structure)

**使う場面**　Manifest自体の記述を検査したい。

**得られるもの**　Manifestの構造上の問題を、パッケージ全体の検査と分けて特定できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

メンバーまたはリソース解像度の前にマニフェスト 1.4.0 構造を制限したレポート。

~~~python
validate_ostfp_manifest_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestStructureInspection
~~~

**呼び出し方** `validate_ostfp_manifest_structure(source, limits)`

**戻り値** `OstfpManifestStructureInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3611) · [操作の契約](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L961)

## validate_ostfp_resource_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_resource_structure)

**使う場面**　譜面やDSP文書の資源行をまとめて点検したい。

**得られるもの**　対応する文書の資源構造について、文書ごとの問題箇所を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ベースラインスコアとサポートされた同伴資源構造の発見を報告します。

~~~python
validate_ostfp_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpResourceStructureInspection
~~~

**呼び出し方** `validate_ostfp_resource_structure(source, limits)`

**戻り値** `OstfpResourceStructureInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3660) · [操作の契約](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1231)

## write_candidate_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_candidate_audio_comp_selection)

**使う場面**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

既存の Audio Comps の間で保存された選択を候補 OSTFP で変更します。

~~~python
write_candidate_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None, *, retire_render_ids: tuple[str, ...]=(), retirement_history_id: str | None=None) -> ByteSequence
~~~

**呼び出し方** `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id, retire_render_ids=retire_render_ids, retirement_history_id=retirement_history_id)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6931) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1103)

## write_ostfp_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection)

**使う場面**　編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい。

**得られるもの**　保存時の選択を更新したパッケージを得られる。切替後の音声の合成は再生側で行う。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production)

保存された選択を変更し、OSTFP 1.4.0 と Core 5.4.0 を保持します。

~~~python
write_ostfp_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None) -> ByteSequence
~~~

**呼び出し方** `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6940) · [操作の契約](../../API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L960)

## write_ostfp_comp_output_velocities

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities)

**使う場面**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

OSTFPの速度編集を、いわゆる Comp の出力ノートに制限するように準備します。

~~~python
write_ostfp_comp_output_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange], *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方** `write_ostfp_comp_output_velocities(source, expected, limits, max_checks, group_id, comp_id, selected_note_ids, changes, candidate=candidate)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6680) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L285)

## write_ostfp_note_splits

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_note_splits) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_note_splits) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_note_splits)

**使う場面**　素材を含む.ostfpプロジェクトのノートを分割して保存したい。

**得られるもの**　対象クリップのノート分割と関連する束縛を反映したZIPを得られる。入力ZIPの識別情報と対応する構成を確認して使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../../../../../images/api/ja/note-split.svg)

単体Coreで800～1040 tickの音を、同じ高さの800～900 tickと920～1040 tickの2音に分けます。間の20 tickは休符です。

OSTFP 1.4 パッケージに分割されたノートをオプションルーティングのみで準備します。

~~~python
write_ostfp_note_splits(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str], *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方** `write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, candidate=candidate)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6713) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.py#L151)

## write_ostfp_note_velocities

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_note_velocities)

**使う場面**　.ostfpプロジェクトに含まれるノートの強弱を調整して保存したい。

**得られるもの**　選択したノートのベロシティと関連する束縛を更新したZIPを得る。対応するパッケージ構成で使う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../../../../../images/api/ja/velocity.svg)

単体Coreで1音目のベロシティを60から70に変え、未指定だった2音目には50を設定します。選択外の音は55のままです。

直接スコアノート速度の変更を書き、オプションルーティングのみで作成します。

~~~python
write_ostfp_note_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, *, track_id: str, clip_id: str, selected_note_ids: list[str], changes: list[DraftVelocityChange], candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None, reviewed_score: ArtifactIdentity | None=None) -> ByteSequence
~~~

**呼び出し方** `write_ostfp_note_velocities(source, expected, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes, candidate=candidate, external_assets=external_assets, reviewed_score=reviewed_score)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6636) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.py#L138)

## write_ostfp_scale_additions

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_scale_additions)

**使う場面**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

OSTFP 1.4 スコアにスケールを追加するオプションルーティングのみの生産。

~~~python
write_ostfp_scale_additions(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, start_tick: int, end_tick: int, proposal: bytes, *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方** `write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, candidate=candidate)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6698) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.py#L126)

## write_ostfp_velocity_batch

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_velocity_batch)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project) · [Core](../../../../../OVERVIEW.ja.md#core)

1 つのベースラインまたは候補 OSTFP 出力を複数の直接クリップ編集に準備します。

~~~python
write_ostfp_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, edits: Sequence[DraftClipVelocityEdit], *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方** `write_ostfp_velocity_batch(source, expected, limits, edits, candidate=candidate)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6665) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L368)
