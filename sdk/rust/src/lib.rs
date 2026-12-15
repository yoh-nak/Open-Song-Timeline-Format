#![forbid(unsafe_code)]

//! Bounded original-byte storage and inspection for Open Song Timeline Format.
//!
//! The preview provides functional entry points for [`core`] and [`validation`].
//! Existing crate-root imports remain available.

mod ostfp;
pub use ostfp::{inspect_ostfp_prefix, OstfpPrefixInspection};
mod manifest;
pub use manifest::{inspect_ostfp_manifest_bindings, verify_ostfp_manifest_members, OstfpManifestProjection,
    OstfpMemberDeclaration, OstfpPreparedRoute, OstfpPreparedRouteDetails, OstfpPreparedSegment,
    OstfpPreparedVisit, OstfpVerifiedBindings, preflight_ostfp_external_assets,
    OstfpExternalAssetAssessment, OstfpExternalAssetFinding};
mod manifest_json;
pub use manifest_json::decode_ostfp_manifest_json;
mod score;
pub use score::{elapsed_score_seconds, inspect_score_overview, inspect_score_performance_plan_route, ScoreClipOverview, ScoreKeyChangeOverview, ScoreKeyOverview, ScoreKeyState,
    ScoreMeterOverview, ScoreNoteOverview, ScoreNoteTarget, ScoreOverview, ScorePerformancePlanRoute,
    ScoreSectionOverview, ScoreSpecialTrackOverview, ScoreSpecialTrackTarget, ScoreTempoOverview, ScoreTrackOverview,
    ScoreVisitPart};
mod score_frames;
pub use score_frames::{elapsed_sample_frames, SampleFrameFraction};
mod score_resource;
pub use score_resource::{inspect_supplied_core_resource, SuppliedCoreResource};
mod sha256;
pub use sha256::sha256;
mod stored_zip;
pub use stored_zip::{inspect_ostfp_stored_zip, inspect_ostfp_zip32, inspect_ostfp_zip, OstfpStoredMember, OstfpStoredZipInspection};

/// Capture original bytes, inspect scores and packages, and resolve source time.
pub mod core {
    pub use crate::{
        decode_ostfp_manifest_json, elapsed_sample_frames, elapsed_score_seconds,
        inspect_ostfp_prefix, inspect_ostfp_stored_zip, inspect_ostfp_zip, inspect_ostfp_zip32,
        inspect_score_overview, inspect_score_performance_plan_route, ByteError, ByteSequence,
        OstfpPrefixInspection, OstfpStoredMember, OstfpStoredZipInspection, SampleFrameFraction,
        ScoreClipOverview, ScoreKeyChangeOverview, ScoreKeyOverview, ScoreKeyState,
        ScoreMeterOverview, ScoreNoteOverview, ScoreNoteTarget, ScoreOverview,
        ScorePerformancePlanRoute, ScoreSectionOverview, ScoreSpecialTrackOverview,
        ScoreSpecialTrackTarget, ScoreTempoOverview, ScoreTrackOverview, ScoreVisitPart,
    };
}

/// Check supported Manifest bindings, archive members and explicitly supplied resources.
pub mod validation {
    pub use crate::{
        inspect_ostfp_manifest_bindings, inspect_supplied_core_resource, preflight_ostfp_external_assets,
        OstfpExternalAssetAssessment, OstfpExternalAssetFinding,
        verify_ostfp_manifest_members, ByteError, OstfpManifestProjection, OstfpMemberDeclaration,
        OstfpPreparedRoute, OstfpPreparedRouteDetails, OstfpPreparedSegment, OstfpPreparedVisit,
        OstfpVerifiedBindings, SuppliedCoreResource,
    };
}

const MAX_SAFE_COUNT: u64 = 9_007_199_254_740_991;

/// Stable diagnostic categories shared with the other SDKs.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum ByteError {
    InvalidArgument,
    ResourceLimit,
    OutOfBounds,
    InvalidPackageHeader,
    UnsupportedFormat,
    InvalidManifest,
    InvalidStructure,
    UnresolvedResource,
    StaleArtifact,
    CryptoUnavailable,
}

impl ByteError {
    pub fn code(self) -> &'static str {
        match self {
            Self::InvalidArgument => "SDK.INVALID_ARGUMENT",
            Self::ResourceLimit => "SDK.RESOURCE_LIMIT",
            Self::OutOfBounds => "SDK.OUT_OF_BOUNDS",
            Self::InvalidPackageHeader => "SDK.INVALID_PACKAGE_HEADER",
            Self::UnsupportedFormat => "SDK.UNSUPPORTED_FORMAT",
            Self::InvalidManifest => "SDK.INVALID_MANIFEST",
            Self::InvalidStructure => "SDK.INVALID_STRUCTURE",
            Self::UnresolvedResource => "SDK.UNRESOLVED_RESOURCE",
            Self::StaleArtifact => "SDK.STALE_ARTIFACT",
            Self::CryptoUnavailable => "SDK.CRYPTO_UNAVAILABLE",
        }
    }
}

impl std::fmt::Display for ByteError {
    fn fmt(&self, formatter: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        formatter.write_str(self.code())
    }
}

impl std::error::Error for ByteError {}

/// An owned snapshot of bytes captured before parsing or editing.
#[derive(Debug, Eq, PartialEq)]
pub struct ByteSequence(Vec<u8>);

impl ByteSequence {
    /// Capture an independent copy after checking the explicit byte limit.
    pub fn capture(source: &[u8], max_byte_length: u64) -> Result<Self, ByteError> {
        require_count(max_byte_length)?;
        if source.len() as u64 > max_byte_length {
            return Err(ByteError::ResourceLimit);
        }
        copy(source).map(Self)
    }

    pub fn byte_length(&self) -> u64 {
        self.0.len() as u64
    }

    /// Borrow the exact original bytes without granting mutable access.
    pub fn as_bytes(&self) -> &[u8] {
        &self.0
    }

    /// Copy a half-open interval without clamping or truncation.
    pub fn copy_range(
        &self,
        offset: u64,
        length: u64,
        max_result_bytes: u64,
    ) -> Result<Vec<u8>, ByteError> {
        require_count(offset)?;
        require_count(length)?;
        require_count(max_result_bytes)?;
        if length > max_result_bytes {
            return Err(ByteError::ResourceLimit);
        }
        let total = self.byte_length();
        if offset > total || length > total - offset {
            return Err(ByteError::OutOfBounds);
        }
        copy(&self.0[offset as usize..(offset + length) as usize])
    }
}

fn require_count(count: u64) -> Result<(), ByteError> {
    if count > MAX_SAFE_COUNT {
        return Err(ByteError::InvalidArgument);
    }
    Ok(())
}

fn copy(source: &[u8]) -> Result<Vec<u8>, ByteError> {
    let mut output = Vec::new();
    output.try_reserve_exact(source.len()).map_err(|_| ByteError::ResourceLimit)?;
    output.extend_from_slice(source);
    Ok(output)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn retains_an_independent_snapshot() {
        let mut source = [0, 255, 43];
        let snapshot = ByteSequence::capture(&source, 3).unwrap();
        source[1] = 0;
        assert_eq!(snapshot.as_bytes(), &[0, 255, 43]);
        let mut bytes = snapshot.copy_range(1, 2, 2).unwrap();
        bytes[0] = 0;
        assert_eq!(snapshot.as_bytes(), &[0, 255, 43]);
    }

    #[test]
    fn validates_counts_before_limits_and_bounds() {
        assert_eq!(ByteSequence::capture(&[0], 0), Err(ByteError::ResourceLimit));
        assert_eq!(ByteSequence::capture(&[], MAX_SAFE_COUNT + 1), Err(ByteError::InvalidArgument));
        let snapshot = ByteSequence::capture(&[1, 2], 2).unwrap();
        assert_eq!(snapshot.copy_range(2, 0, 0).unwrap(), Vec::<u8>::new());
        assert_eq!(snapshot.copy_range(3, 0, 0), Err(ByteError::OutOfBounds));
        assert_eq!(snapshot.copy_range(3, 1, 0), Err(ByteError::ResourceLimit));
        assert_eq!(snapshot.copy_range(u64::MAX, 1, 0), Err(ByteError::InvalidArgument));
    }
}
