# Rust · preview API

[全言語 / All languages](../README.md)

プレビューで公開している宣言とメンバーを掲載します。各機能の対応範囲はネイティブSDKのマニュアルで確認できます。

[Rust · preview manual](../../rust/README.md)

## 原本の範囲をコピーする / Copy a bounded range

~~~rust
use ostf_sdk_development::{ByteError, ByteSequence};

fn main() -> Result<(), ByteError> {
    let source = ByteSequence::capture(&[60, 64, 67], 3)?;
    assert_eq!(source.copy_range(1, 2, 2)?, vec![64, 67]);
    Ok(())
}
~~~

ソース版の `sdk/rust` をCargoのpath依存に指定します。`?` は上限や範囲のエラーを呼び出し元に返します。[ByteSequence](bytes.md#bytesequence)

## 目的から探す / By task

- [プロジェクトを開き、宣言・素材・参照をたどる / Open packages and resolve resources](archive.md) (17)
- [譜面・ノート・時間軸・編集履歴を調べる / Read scores, notes, timing and history](score.md) (17)
- [原本のバイト・版・診断を扱う / Retain bytes and inspect diagnostics](bytes.md) (3)

## 公開名一覧 / A–Z

- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)
- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json)
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip)
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip)
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32)
- [inspect_score_overview](score.md#inspect_score_overview)
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpPreparedRoute](archive.md#ostfppreparedroute)
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails)
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment)
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings)
- [ScoreClipOverview](score.md#scoreclipoverview)
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview)
- [ScoreKeyOverview](score.md#scorekeyoverview)
- [ScoreKeyState](score.md#scorekeystate)
- [ScoreMeterOverview](score.md#scoremeteroverview)
- [ScoreNoteOverview](score.md#scorenoteoverview)
- [ScoreNoteTarget](score.md#scorenotetarget)
- [ScoreOverview](score.md#scoreoverview)
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute)
- [ScoreSectionOverview](score.md#scoresectionoverview)
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview)
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget)
- [ScoreTempoOverview](score.md#scoretempooverview)
- [ScoreTrackOverview](score.md#scoretrackoverview)
- [ScoreVisitPart](score.md#scorevisitpart)
- [sha256](bytes.md#sha256)
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)
