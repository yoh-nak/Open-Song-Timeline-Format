<a id="c--preview-api"></a>
# C++ API（プレビュー）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/cpp/README.md)



[SDK言語一覧](../../../../../../sdk/reference/README.ja.md)

プレビューで公開している宣言とメンバーを掲載します。各機能の対応範囲はネイティブSDKのマニュアルで確認できます。

[C++ · プレビューマニュアル](../../cpp/README.md)

[OSTFの全体図](../../../../../OVERVIEW.ja.md) · [仕様分野から探す](#by-area)

<a id="読み取り専用のスナップショットを作る--capture-original-bytes"></a>
## 読み取り専用のスナップショットを作る

~~~cpp
#include <ostf/byte_sequence.hpp>
#include <cassert>

int main() {
    const auto original = ostf::ByteSequence::capture({60, 64, 67}, 3);
    const auto notes = original.copyRange(1, 2, 2);
    assert((notes == ostf::ByteSequence::Bytes{64, 67}));
}
~~~

`sdk/cpp/include` をインクルードパスに加えてください。各関数のヘッダーは宣言リンクで確認できます。[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## 目的から探す

| したいこと | 最初に呼ぶAPI |
|---|---|
| 選択した小節が再生時間にして何秒か、タイムラインに表示したい | [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) |
| C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。 | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 分野別の全項目

- [ツールを発見し、編集を提案する](tools.md) (18)
- [プロジェクトを開き、宣言・素材・参照をたどる](archive.md) (71)
- [原本のバイト・版・診断を扱う](bytes.md) (9)

<a id="by-area"></a>
## 仕様分野から探す

APIが扱う文書や相互運用契約で探せます。変換など複数の対象に関わる項目はそれぞれに掲載します。

### Core

[全体図での位置](../../../../../OVERVIEW.ja.md#core)

- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion)
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview)
- [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)
- [OstfChordVoicing](archive.md#ostfchordvoicing)
- [OstfClipOverview](archive.md#ostfclipoverview)
- [OstfDirectionOverview](archive.md#ostfdirectionoverview)
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale)
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes)
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)
- [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)
- [OstfHarmonySpan](archive.md#ostfharmonyspan)
- [OstfHarmonyTarget](archive.md#ostfharmonytarget)
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview)
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview)
- [OstfKeyOverview](archive.md#ostfkeyoverview)
- [OstfMeterOverview](archive.md#ostfmeteroverview)
- [OstfNoteOverview](archive.md#ostfnoteoverview)
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview)
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview)
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview)
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore)
- [OstfSampleFrameFraction](archive.md#ostfsampleframefraction)
- [OstfScoreOverview](archive.md#ostfscoreoverview)
- [OstfSectionOverview](archive.md#ostfsectionoverview)
- [OstfSongScaleOverview](archive.md#ostfsongscaleoverview)
- [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview)
- [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass)
- [OstfTempoOverview](archive.md#ostftempooverview)
- [OstfTimelineOverview](archive.md#ostftimelineoverview)
- [OstfTrackOverview](archive.md#ostftrackoverview)
- [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview)
- [OstfVisitOverview](archive.md#ostfvisitoverview)
- [OstfVisitPartOverview](archive.md#ostfvisitpartoverview)
- [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview)
- [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview)
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)
- [SuppliedCoreResource](archive.md#suppliedcoreresource)
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins)

### OSTFP

[全体図での位置](../../../../../OVERVIEW.ja.md#project)

- [classifyOstfpVersions](archive.md#classifyostfpversions)
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest)
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)
- [InflateOstfpMember](archive.md#inflateostfpmember)
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib)
- [inspectOstfpPrefix](archive.md#inspectostfpprefix)
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly)
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)
- [inspectOstfpZip](archive.md#inspectostfpzip)
- [inspectOstfpZip](archive.md#inspectostfpzip-1)
- [inspectOstfpZip32](archive.md#inspectostfpzip32)
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection)
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits)
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore)
- [OstfpResourceBinding](archive.md#ostfpresourcebinding)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey)
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey)
- [OstfpVersionFamily](archive.md#ostfpversionfamily)
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)
- [readOstfpBoundResource](archive.md#readostfpboundresource)
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource)
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset)
- [ReadOstfpRange](archive.md#readostfprange)
- [readOstfpReadOnly](archive.md#readostfpreadonly)
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins)
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

<a id="distributed-session"></a>
### 配布セッション

[全体図での位置](../../../../../OVERVIEW.ja.md#session)

- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute)

<a id="ostf-tools"></a>
### OSTFツール

[全体図での位置](../../../../../OVERVIEW.ja.md#tools)

- [discovery_iid](tools.md#discovery_iid)
- [DiscoveryStage](tools.md#discoverystage)
- [INoteSplitProposal](tools.md#inotesplitproposal)
- [IProjectSyncSource](bytes.md#iprojectsyncsource)
- [IProjectSyncTool](bytes.md#iprojectsynctool)
- [IProjectSyncView](bytes.md#iprojectsyncview)
- [IScaleProposal](tools.md#iscaleproposal)
- [IToolDiscovery](tools.md#itooldiscovery)
- [IToolProposal](tools.md#itoolproposal)
- [IVelocityProposal](tools.md#ivelocityproposal)
- [max_description_bytes](tools.md#max_description_bytes)
- [note_split_proposal_iid](tools.md#note_split_proposal_iid)
- [project_sync_source_iid](bytes.md#project_sync_source_iid)
- [project_sync_tool_iid](bytes.md#project_sync_tool_iid)
- [project_sync_view_iid](bytes.md#project_sync_view_iid)
- [readNoteSplitProposal](tools.md#readnotesplitproposal)
- [readScaleProposal](tools.md#readscaleproposal)
- [readToolDescription](tools.md#readtooldescription)
- [readToolProposal](tools.md#readtoolproposal)
- [readVelocityProposal](tools.md#readvelocityproposal)
- [scale_proposal_iid](tools.md#scale_proposal_iid)
- [tool_proposal_iid](tools.md#tool_proposal_iid)
- [velocity_proposal_iid](tools.md#velocity_proposal_iid)
- [writeToolDescription](tools.md#writetooldescription)

<a id="sdk-utilities"></a>
### SDK共通機能

[全体図での位置](../../../../../OVERVIEW.ja.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)


<a id="公開名一覧--az"></a>
## 公開名一覧

- [ArtifactIdentity](bytes.md#artifactidentity) — 別の保存時点や転送先のデータが元のバイト列と同じか照合したい
- [ByteError](bytes.md#byteerror) — 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。
- [ByteSequence](bytes.md#bytesequence) — 編集で入力バッファーが変わっても、読込時の原本を再利用したい
- [classifyOstfpVersions](archive.md#classifyostfpversions) — 宣言された譜面とパッケージの版に対応する読取処理を選びたい
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest) — ZIP内のManifestからScoreや素材の所在を取り出したい。
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) — ZIP内のManifestからScoreや素材の所在を取り出したい。
- [discovery_iid](tools.md#discovery_iid) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。
- [DiscoveryStage](tools.md#discoverystage) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) — 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。
- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) — 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。
- [InflateOstfpMember](archive.md#inflateostfpmember) — Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) — Deflate圧縮された音素材や文書をZIPから読むため展開器を用意したい。
- [INoteSplitProposal](tools.md#inotesplitproposal) — VST3ツールに選択ノートの刻み方を提案してほしい。
- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) — セッション準備時に、どの演奏経路を使うか知りたい。
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) — ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [inspectOstfpZip](archive.md#inspectostfpzip) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [inspectOstfpZip](archive.md#inspectostfpzip-1) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [inspectOstfpZip32](archive.md#inspectostfpzip32) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) — C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。
- [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) — 単体スコアに記録した素材IDと受け取ったファイルを照合したい
- [IProjectSyncSource](bytes.md#iprojectsyncsource) — VST3のToolから最新の許可済みビューを取得したい
- [IProjectSyncTool](bytes.md#iprojectsynctool) — VST3のToolに購読を接続して改訂を知らせたい
- [IProjectSyncView](bytes.md#iprojectsyncview) — 大きな同期ビューを複数回に分けて読みたい
- [IScaleProposal](tools.md#iscaleproposal) — VST3ツールにコード進行に合うスケールを提案してほしい。
- [IToolDiscovery](tools.md#itooldiscovery) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。
- [IToolProposal](tools.md#itoolproposal) — 異なるツールへ同じ契約で編集案を依頼したい。
- [IVelocityProposal](tools.md#ivelocityproposal) — VST3ツールに選択ノートの強弱変更を提案してほしい。
- [max_description_bytes](tools.md#max_description_bytes) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。
- [note_split_proposal_iid](tools.md#note_split_proposal_iid) — VST3ツールに選択ノートの刻み方を提案してほしい。
- [OstfChordVoicing](archive.md#ostfchordvoicing) — 同じコード名でも、実際に指定された音の積み方を鍵盤に表示したい。
- [OstfClipOverview](archive.md#ostfclipoverview) — アレンジ画面にクリップを配置し、中のノートを一覧にしたい。
- [OstfDirectionOverview](archive.md#ostfdirectionoverview) — 特定のトラックに書かれた演奏指示を時系列で表示したい。
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) — 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) — 転調を含む曲で、カーソル位置の調に基づくガイド音を鍵盤に表示したい。
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) — 譜面の区間を音声バッファーの長さに換算したい
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) — 選択した小節が再生時間にして何秒か、タイムラインに表示したい
- [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) — 譜面の区間を音声バッファーの長さに換算したい
- [OstfHarmonySpan](archive.md#ostfharmonyspan) — コード譜にコード名やスケールを有効な長さで表示したい
- [OstfHarmonyTarget](archive.md#ostfharmonytarget) — 同じ時刻にあるコードやトラックのうち、どれにスケール指定がかかるか知りたい
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) — アドリブ候補を作る前に、そのパートで使ってよい音を知りたい
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) — 途中の転調をタイムラインに表示したい。
- [OstfKeyOverview](archive.md#ostfkeyoverview) — 曲の調の情報が確定しているかを確認したい。
- [OstfMeterOverview](archive.md#ostfmeteroverview) — 拍子変更に合わせて拍や小節のガイドを描きたい。
- [OstfNoteOverview](archive.md#ostfnoteoverview) — ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) — 検査に使う読取器を選ぶため、最初に宣言された版を知りたい。
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) — リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview) — メロディー候補を作る前にフレーズのまとまり方を読みたい。
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) — フレーズを作るときに、そのパートの指定音域に収めたい。
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — ZIP内のManifestからScoreや素材の所在を取り出したい。
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — ZIP内の1ファイルの所在や大きさを調べたい。
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) — セッション準備時に、どの演奏経路を使うか知りたい。
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) — ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) — 大きすぎるプロジェクトを開く際のメモリ使用を制限したい。
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) — 内包譜面を読み取り専用の表示器に渡したい。
- [OstfpResourceBinding](archive.md#ostfpresourcebinding) — 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい。
- [OstfpStoredMember](archive.md#ostfpstoredmember) — ZIP内の1ファイルの所在や大きさを調べたい。
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) — Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) — Unicode表記の違いで同じパスに見えるメンバーの衝突を検出したい。
- [OstfpVersionFamily](archive.md#ostfpversionfamily) — 宣言された譜面とパッケージの版に対応する読取処理を選びたい
- [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) — 譜面の区間を音声バッファーの長さに換算したい
- [OstfScoreOverview](archive.md#ostfscoreoverview) — C++ホストで譜面を開き、タイムラインとコード譜の初期画面を作りたい。
- [OstfSectionOverview](archive.md#ostfsectionoverview) — イントロやサビなどの区間をタイムラインに表示したい。
- [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) — 曲全体に指定されたスケールを確認したい。
- [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) — 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。
- [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) — 鍵盤上で同じ音高になる異名同音を、コード譜で正しく書き分けたい。
- [OstfTempoOverview](archive.md#ostftempooverview) — テンポトラックに速度の切替点を置きたい。
- [OstfTimelineOverview](archive.md#ostftimelineoverview) — 曲の時間軸を画面に組み立てたい。
- [OstfTrackOverview](archive.md#ostftrackoverview) — トラック一覧から特定パートのクリップをたどりたい。
- [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) — 製作者独自の演奏指示を、その形式を知る拡張に渡したい。
- [OstfVisitOverview](archive.md#ostfvisitoverview) — 同じ小節を2回通るときに、今回の通過を識別したい。
- [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) — 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。
- [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) — ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。
- [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) — 歌い回しを変えるとき、どの声部で歌詞や旋律を変えてよいか判断したい。
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) — 内包譜面を読み取り専用の表示器に渡したい。
- [project_sync_source_iid](bytes.md#project_sync_source_iid) — 購読元のインターフェースを照会したい
- [project_sync_tool_iid](bytes.md#project_sync_tool_iid) — VST3の実インスタンスで同期対応を発見したい
- [project_sync_view_iid](bytes.md#project_sync_view_iid) — 改訂に固定したビューのインターフェースを照会したい
- [readNoteSplitProposal](tools.md#readnotesplitproposal) — VST3ツールに選択ノートの刻み方を提案してほしい。
- [readOstfpBoundResource](archive.md#readostfpboundresource) — 文書中のローカル資源IDから実際の素材バイトを渡したい。
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) — 文書中のローカル資源IDから実際の素材バイトを渡したい。
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) — Manifestにある素材IDを使って、収録済みの音声などを取り出したい。
- [ReadOstfpRange](archive.md#readostfprange) — ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。
- [readOstfpReadOnly](archive.md#readostfpreadonly) — ネイティブホストが持つファイルやストリームから、安全な上限内でプロジェクトを表示したい。
- [readScaleProposal](tools.md#readscaleproposal) — VST3ツールにコード進行に合うスケールを提案してほしい。
- [readToolDescription](tools.md#readtooldescription) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。
- [readToolProposal](tools.md#readtoolproposal) — 異なるツールへ同じ契約で編集案を依頼したい。
- [readVelocityProposal](tools.md#readvelocityproposal) — VST3ツールに選択ノートの強弱変更を提案してほしい。
- [scale_proposal_iid](tools.md#scale_proposal_iid) — VST3ツールにコード進行に合うスケールを提案してほしい。
- [SuppliedCoreResource](archive.md#suppliedcoreresource) — 単体スコアに記録した素材IDと受け取ったファイルを照合したい
- [tool_proposal_iid](tools.md#tool_proposal_iid) — 異なるツールへ同じ契約で編集案を依頼したい。
- [velocity_proposal_iid](tools.md#velocity_proposal_iid) — VST3ツールに選択ノートの強弱変更を提案してほしい。
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) — 付属文書が別版の譜面に結び付いたままになっていないか確認したい。
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) — 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。
- [writeToolDescription](tools.md#writetooldescription) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。
