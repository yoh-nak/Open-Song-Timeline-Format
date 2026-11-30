# C++ · preview API

[全言語 / All languages](../README.md)

プレビューで公開している宣言とメンバーを掲載します。各機能の対応範囲はネイティブSDKのマニュアルで確認できます。

[C++ · preview manual](../../cpp/README.md)

## 読み取り専用のスナップショットを作る / Capture original bytes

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

## 目的から探す / By task

- [ツールを発見し、編集を提案する / Discover tools and propose edits](tools.md) (18)
- [プロジェクトを開き、宣言・素材・参照をたどる / Open packages and resolve resources](archive.md) (68)
- [原本のバイト・版・診断を扱う / Retain bytes and inspect diagnostics](bytes.md) (3)

## 公開名一覧 / A–Z

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)
- [classifyOstfpVersions](archive.md#classifyostfpversions)
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest)
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)
- [discovery_iid](tools.md#discovery_iid)
- [DiscoveryStage](tools.md#discoverystage)
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)
- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion)
- [InflateOstfpMember](archive.md#inflateostfpmember)
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib)
- [INoteSplitProposal](tools.md#inotesplitproposal)
- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)
- [inspectOstfpPrefix](archive.md#inspectostfpprefix)
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly)
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)
- [inspectOstfpZip](archive.md#inspectostfpzip)
- [inspectOstfpZip](archive.md#inspectostfpzip-1)
- [inspectOstfpZip32](archive.md#inspectostfpzip32)
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview)
- [IScaleProposal](tools.md#iscaleproposal)
- [IToolDiscovery](tools.md#itooldiscovery)
- [IToolProposal](tools.md#itoolproposal)
- [IVelocityProposal](tools.md#ivelocityproposal)
- [max_description_bytes](tools.md#max_description_bytes)
- [note_split_proposal_iid](tools.md#note_split_proposal_iid)
- [OstfChordVoicing](archive.md#ostfchordvoicing)
- [OstfClipOverview](archive.md#ostfclipoverview)
- [OstfDirectionOverview](archive.md#ostfdirectionoverview)
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale)
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes)
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)
- [OstfHarmonySpan](archive.md#ostfharmonyspan)
- [OstfHarmonyTarget](archive.md#ostfharmonytarget)
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview)
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview)
- [OstfKeyOverview](archive.md#ostfkeyoverview)
- [OstfMeterOverview](archive.md#ostfmeteroverview)
- [OstfNoteOverview](archive.md#ostfnoteoverview)
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions)
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview)
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview)
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute)
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection)
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits)
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore)
- [OstfpResourceBinding](archive.md#ostfpresourcebinding)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey)
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey)
- [OstfpVersionFamily](archive.md#ostfpversionfamily)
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
- [readNoteSplitProposal](tools.md#readnotesplitproposal)
- [readOstfpBoundResource](archive.md#readostfpboundresource)
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource)
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset)
- [ReadOstfpRange](archive.md#readostfprange)
- [readOstfpReadOnly](archive.md#readostfpreadonly)
- [readScaleProposal](tools.md#readscaleproposal)
- [readToolDescription](tools.md#readtooldescription)
- [readToolProposal](tools.md#readtoolproposal)
- [readVelocityProposal](tools.md#readvelocityproposal)
- [scale_proposal_iid](tools.md#scale_proposal_iid)
- [tool_proposal_iid](tools.md#tool_proposal_iid)
- [velocity_proposal_iid](tools.md#velocity_proposal_iid)
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins)
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)
- [writeToolDescription](tools.md#writetooldescription)
