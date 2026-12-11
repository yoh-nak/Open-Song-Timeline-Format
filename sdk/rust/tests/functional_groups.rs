use ostf_sdk_development::{self as sdk, core, validation};

const SCORE: &[u8] = include_bytes!("fixtures/functional-groups.ostf");

#[test]
fn grouped_imports_accept_existing_types_and_preserve_results() {
    let score: sdk::ByteSequence = core::ByteSequence::capture(SCORE, SCORE.len() as u64).unwrap();
    let overview: sdk::ScoreOverview = core::inspect_score_overview(&score).unwrap();
    assert_eq!(
        core::elapsed_score_seconds(&overview, 0, 1920),
        sdk::elapsed_score_seconds(&overview, 0, 1920)
    );
    let frames: sdk::SampleFrameFraction =
        core::elapsed_sample_frames(&score, 0, 1, 44100).unwrap();
    assert_eq!(frames, sdk::elapsed_sample_frames(&score, 0, 1, 44100).unwrap());
    assert_eq!((frames.numerator, frames.denominator), (441, 10));
    assert_eq!(core::ByteSequence::capture(SCORE, 0), Err(sdk::ByteError::ResourceLimit));
}

#[test]
fn validation_group_preserves_success_and_diagnostic_identity() {
    let score = core::ByteSequence::capture(SCORE, SCORE.len() as u64).unwrap();
    let resource = core::ByteSequence::capture(b"abc", 3).unwrap();
    let checked: sdk::SuppliedCoreResource =
        validation::inspect_supplied_core_resource(&score, "text", &resource).unwrap();
    let root = sdk::inspect_supplied_core_resource(&score, "text", &resource).unwrap();
    assert_eq!(checked, root);
    assert_eq!(checked.declared_sha256, Some(checked.resource_sha256));
    let changed = core::ByteSequence::capture(b"abd", 3).unwrap();
    assert_eq!(
        validation::inspect_supplied_core_resource(&score, "text", &changed),
        Err(sdk::ByteError::StaleArtifact)
    );
    let error: validation::ByteError =
        validation::inspect_supplied_core_resource(&score, "missing", &resource).unwrap_err();
    assert_eq!(error, sdk::ByteError::UnresolvedResource);
}
