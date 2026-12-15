use std::collections::{HashMap, HashSet};

use crate::{require_count, ByteError, OstfpStoredZipInspection};
use crate::manifest_json::{AssetMetadata, BindingProjection, CompanionMetadata};

/// A local member's identity declared by an OSTFP Manifest.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpMemberDeclaration {
    pub path: String,
    pub sha256: [u8; 32],
    pub byte_length: Option<u64>,
}

/// The portion of a strict host-decoded Manifest used for verifying member identities.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpManifestProjection {
    pub package_format: String,
    pub package_version: String,
    pub score_format: String,
    pub score_version: String,
    pub score: OstfpMemberDeclaration,
    pub documents: Vec<OstfpMemberDeclaration>,
    pub assets: Vec<OstfpMemberDeclaration>,
    pub history: Vec<OstfpMemberDeclaration>,
}

pub(crate) struct OstfpResourceBinding {
    pub document_path: String,
    pub resource_kind: String,
    pub resource_id: String,
    pub asset_id: String,
}

type ResourceBindings = HashMap<String, OstfpResourceBinding>;
type DocumentBindings = HashMap<String, ResourceBindings>;

/// One prepared Visit in performance order. Positions and duration are in Score ticks.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpPreparedVisit {
    pub visit_id: String,
    pub source_tick: u64,
    pub performance_tick: u64,
    pub duration_ticks: u64,
}

/// Verified finite route and the index of the snapshot's anchor Visit.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpPreparedRoute {
    pub anchor_index: usize,
    pub visits: Vec<OstfpPreparedVisit>,
}

/// One source interval projected into the finite performance clock.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpPreparedSegment {
    pub source_start_tick: u64,
    pub performance_start_tick: u64,
    pub duration_ticks: u64,
}

/// Verified route with one segment list per Visit, in playback order.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpPreparedRouteDetails {
    pub route: OstfpPreparedRoute,
    pub visit_segments: Vec<Vec<OstfpPreparedSegment>>,
}

/// Local Manifest bindings backed by byte-verified archive members.
pub struct OstfpVerifiedBindings<'a> {
    archive: &'a OstfpStoredZipInspection,
    max_manifest_bytes: u64,
    max_member_bytes: u64,
    score: &'a [u8],
    score_version: String,
    score_path: String,
    assets: HashMap<String, VerifiedAsset<'a>>,
    documents: Vec<CompanionMetadata>,
    bindings: HashMap<String, DocumentBindings>,
}

struct VerifiedAsset<'a> {
    bytes: &'a [u8],
    metadata: AssetMetadata,
    declaration: OstfpMemberDeclaration,
}

impl<'a> OstfpVerifiedBindings<'a> {
    pub fn score(&self) -> &'a [u8] {
        self.score
    }

    /// Read the overview from the caller's verified Score member.
    pub fn score_overview(&self) -> Result<crate::ScoreOverview, ByteError> {
        let overview = crate::score::inspect_score_bytes(self.score)?;
        if overview.version != self.score_version { return Err(ByteError::InvalidManifest); }
        Ok(overview)
    }

    /// Read one finite plan directly from the verified package Score member.
    pub fn score_performance_plan_route(&self, plan_id: &str) -> Result<crate::ScorePerformancePlanRoute, ByteError> {
        let (version, route) = crate::score::inspect_score_performance_plan_bytes(self.score, plan_id)?;
        if version != self.score_version { return Err(ByteError::InvalidManifest); }
        Ok(route)
    }

    pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]> {
        self.assets.get(id).map(|asset| asset.bytes)
    }

    fn find_binding(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&OstfpResourceBinding> {
        self.bindings.get(document_path)?.get(resource_kind)?.get(resource_id)
    }

    /// Resolve an exact Manifest binding from a document resource identity.
    pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]> {
        let binding = self.find_binding(document_path, resource_kind, resource_id)?;
        self.embedded_asset(&binding.asset_id)
    }

    /// Also verify the resource declaration and, for 5.4 Reproducibility, its dependency graph.
    pub fn declared_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str)
        -> Result<Option<&'a [u8]>, ByteError>
    {
        let Some(binding) = self.find_binding(document_path, resource_kind, resource_id) else {
            return Ok(None);
        };
        let asset = self.assets.get(&binding.asset_id).ok_or(ByteError::InvalidManifest)?;
        self.check_declarations(binding, vec![resource_id], false, |_| Ok((&asset.metadata, &asset.declaration)))?;
        Ok(Some(asset.bytes))
    }

    /// Look up the root and its transitive 5.4 Reproducibility dependencies.
    ///
    /// The root comes first, followed by dependencies in depth-first declaration order.
    /// A shared dependency appears once. An absent root binding returns `None`.
    /// A missing or mismatched dependency binding fails the entire lookup.
    pub fn reproducibility_resources(&self, document_path: &str, resource_id: &str)
        -> Result<Option<Vec<(String, &'a [u8])>>, ByteError>
    {
        let kind = "reproducibilityResource";
        let Some(binding) = self.find_binding(document_path, kind, resource_id) else {
            return Ok(None);
        };
        let mut resources = Vec::new();
        self.check_declarations(binding, vec![resource_id], true, |id| {
            let dependency = self.find_binding(document_path, kind, id).ok_or(ByteError::InvalidManifest)?;
            let asset = self.assets.get(&dependency.asset_id).ok_or(ByteError::InvalidManifest)?;
            resources.push((id.to_owned(), asset.bytes));
            Ok((&asset.metadata, &asset.declaration))
        })?;
        Ok(Some(resources))
    }

    /// Check every explicit binding against its owning document.
    ///
    /// Unsupported source profiles produce an error. Unbound declarations and
    /// whole-document semantics are outside this check.
    pub fn verify_all_resource_declarations(&self) -> Result<(), ByteError> {
        for document in self.bindings.values() {
            for resources in document.values() {
                if let Some(binding) = resources.values().next() {
                    self.check_declarations(binding, resources.keys().map(String::as_str).collect(), false, |id| {
                        let asset = self.assets.get(&resources[id].asset_id).ok_or(ByteError::InvalidManifest)?;
                        Ok((&asset.metadata, &asset.declaration))
                    })?;
                }
            }
        }
        Ok(())
    }

    /// Check Score pins and any Production Session pins in the candidate
    /// Production Session, Expression and DSP documents. For Prepared
    /// Distributed Session, check the Score identity and the plan/Visit reference.
    pub fn verify_candidate_companion_score_pins(&self) -> Result<(), ByteError> {
        self.candidate_prepared_route().map(|_| ())
    }

    /// Check candidate companion pins and return the prepared route, if present.
    pub fn candidate_prepared_route(&self) -> Result<Option<OstfpPreparedRoute>, ByteError> {
        self.candidate_prepared_route_details().map(|details| details.map(|details| details.route))
    }

    /// Check candidate companion pins and project all source intervals in playback order.
    pub fn candidate_prepared_route_details(&self) -> Result<Option<OstfpPreparedRouteDetails>, ByteError> {
        if self.score_version != "6.0.0" {
            return Err(ByteError::UnsupportedFormat);
        }
        let mut companions = Vec::new();
        for metadata in &self.documents {
            if matches!(metadata.role.as_str(), "productionSession" | "expression" | "dsp" | "distributedSession") {
                let bytes = self.archive.read_member(&metadata.path, self.max_member_bytes)?
                    .ok_or(ByteError::InvalidManifest)?;
                companions.push((metadata, bytes));
            }
        }
        crate::manifest_json::check_candidate_score_pins(self.score, &companions)
    }

    /// Check both candidate Package Evidence roles against the active Manifest projection.
    /// JSON object order is ignored and decimal values are compared without binary rounding.
    pub fn verify_candidate_package_evidence(&self) -> Result<(), ByteError> {
        let manifest = self.archive.read_member("manifest.json", self.max_manifest_bytes)?
            .ok_or(ByteError::InvalidManifest)?;
        crate::manifest_json::check_candidate_package_evidence(manifest, |path| {
            self.archive.read_member(path, self.max_member_bytes)?.ok_or(ByteError::InvalidManifest)
        })
    }

    fn check_declarations<'s>(
        &'s self,
        binding: &OstfpResourceBinding,
        resource_ids: Vec<&str>,
        include_dependencies: bool,
        resolve: impl FnMut(&str) -> Result<(&'s AssetMetadata, &'s OstfpMemberDeclaration), ByteError>,
    ) -> Result<(), ByteError> {
        let document_path = binding.document_path.as_str();
        let profile = if document_path == self.score_path {
            None
        } else {
            Some(self.documents.iter().find(|entry| entry.path == document_path).ok_or(ByteError::InvalidManifest)?)
        };
        let bytes = self.archive.read_member(document_path, self.max_member_bytes)?.ok_or(ByteError::InvalidManifest)?;
        crate::manifest_json::check_source_declaration(bytes, profile, &self.score_version, binding,
            resource_ids, include_dependencies, resolve)
    }
}

/// Check the supported version pair, local member coverage, lengths and SHA-256.
///
/// The JSON callback must reject malformed input and duplicate JSON keys. Lengths
/// are required for asset and history declarations. Return exact Score bytes only
/// after all declared members are verified.
pub fn verify_ostfp_manifest_members(
    archive: &OstfpStoredZipInspection,
    decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>,
    sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>,
    max_manifest_bytes: u64,
    max_member_bytes: u64,
) -> Result<&[u8], ByteError> {
    const INVALID: ByteError = ByteError::InvalidManifest;
    require_count(max_member_bytes)?;
    let manifest = decode(archive.read_member("manifest.json", max_manifest_bytes)?.ok_or(INVALID)?)?;
    verify_projection(archive, &manifest, sha256, max_member_bytes)
}

/// A failed external asset check with a stable code and Manifest location.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpExternalAssetFinding {
    pub error: ByteError,
    pub target_id: String,
    pub pointer: String,
    pub cause: &'static str,
}

/// Bounded asset check results tied to the exact original OSTFP bytes.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpExternalAssetAssessment {
    pub archive_sha256: [u8; 32],
    pub archive_byte_length: u64,
    pub findings: Vec<OstfpExternalAssetFinding>,
    pub unresolved_optional_asset_ids: Vec<String>,
}

/// Verify local Manifest members and compare host-authorized external bytes by ID.
///
/// Findings for declared assets follow Manifest order, then undeclared inputs
/// follow supplied order. Optional missing assets are reported separately.
/// Bad archives, malformed declarations, duplicate input IDs and limit failures
/// return a `ByteError`. The check performs no URI access or document binding.
pub fn preflight_ostfp_external_assets(
    archive: &OstfpStoredZipInspection,
    supplied: &[(&str, &[u8])],
    max_manifest_bytes: u64,
    max_member_bytes: u64,
    max_supplied_bytes: u64,
) -> Result<OstfpExternalAssetAssessment, ByteError> {
    require_count(max_member_bytes)?;
    require_count(max_supplied_bytes)?;
    let mut selected = HashMap::new();
    selected.try_reserve(supplied.len()).map_err(|_| ByteError::ResourceLimit)?;
    let mut remaining = max_supplied_bytes;
    for &(id, bytes) in supplied {
        if selected.insert(id, bytes).is_some() {
            return Err(ByteError::InvalidArgument);
        }
        remaining = remaining.checked_sub(bytes.len() as u64).ok_or(ByteError::ResourceLimit)?;
    }

    let bytes = archive.read_member("manifest.json", max_manifest_bytes)?.ok_or(ByteError::InvalidManifest)?;
    let (manifest, declarations) = crate::manifest_json::decode_external_assets(bytes)?;
    verify_projection(archive, &manifest, crate::sha256, max_member_bytes)?;

    let mut assessment = OstfpExternalAssetAssessment {
        archive_sha256: crate::sha256(archive.original().as_bytes())?,
        archive_byte_length: archive.original().byte_length(),
        findings: Vec::new(),
        unresolved_optional_asset_ids: Vec::new(),
    };
    for (index, declaration) in declarations.into_iter().enumerate() {
        let id = declaration.id;
        let pointer = format!("/externalAssets/{index}");
        let finding = match (selected.remove(id.as_str()), declaration.sha256) {
            (None, _) if declaration.required =>
                (ByteError::UnresolvedResource, pointer, "Required external asset was not supplied."),
            (None, _) => {
                assessment.unresolved_optional_asset_ids.push(id);
                continue;
            }
            (Some(_), None) => (ByteError::UnresolvedResource, format!("{pointer}/sha256"),
                "External asset lacks a declared SHA-256."),
            (Some(bytes), Some(pin)) if crate::sha256(bytes)? != pin =>
                (ByteError::StaleArtifact, format!("{pointer}/sha256"),
                    "Supplied external asset does not match its declared SHA-256."),
            (Some(_), Some(_)) => continue,
        };
        assessment.findings.push(OstfpExternalAssetFinding {
            error: finding.0, target_id: id, pointer: finding.1, cause: finding.2,
        });
    }
    for &(id, _) in supplied {
        if selected.contains_key(id) {
            assessment.findings.push(OstfpExternalAssetFinding {
                error: ByteError::UnresolvedResource, target_id: id.into(), pointer: "/externalAssets".into(),
                cause: "Expected a declared external asset ID.",
            });
        }
    }
    Ok(assessment)
}

fn verify_projection<'a>(
    archive: &'a OstfpStoredZipInspection,
    manifest: &OstfpManifestProjection,
    mut sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>,
    max_member_bytes: u64,
) -> Result<&'a [u8], ByteError> {
    const INVALID: ByteError = ByteError::InvalidManifest;
    if manifest.package_format != "OSTFP" || manifest.score_format != "OSTF"
        || !matches!((manifest.package_version.as_str(), manifest.score_version.as_str()),
            ("1.4.0", "5.4.0") | ("2.0.0", "6.0.0"))
    {
        return Err(ByteError::UnsupportedFormat);
    }
    let mut remaining = HashMap::new();
    remaining.try_reserve(archive.members().len()).map_err(|_| ByteError::ResourceLimit)?;
    for member in archive.members() {
        if !matches!(member.path(), "mimetype" | "manifest.json") {
            remaining.insert(member.path(), member);
        }
    }
    let mut verify = |declaration: &OstfpMemberDeclaration, length_required| {
        let member = remaining.remove(declaration.path.as_str()).ok_or(INVALID)?;
        if (length_required && declaration.byte_length.is_none())
            || declaration.byte_length.is_some_and(|length| length != member.byte_length())
        {
            return Err(INVALID);
        }
        if member.byte_length() > max_member_bytes {
            return Err(ByteError::ResourceLimit);
        }
        let bytes = archive.member_bytes(member);
        if sha256(bytes)? != declaration.sha256 {
            return Err(INVALID);
        }
        Ok(bytes)
    };
    let score = verify(&manifest.score, false)?;
    for document in &manifest.documents {
        verify(document, false)?;
    }
    for member in manifest.assets.iter().chain(&manifest.history) {
        verify(member, true)?;
    }
    if !remaining.is_empty() {
        return Err(INVALID);
    }
    Ok(score)
}

/// Verify Manifest members and index explicit local bindings using the bundled decoder and digest.
///
/// This API checks Manifest references. The caller is responsible for verifying
/// resource declarations in the source documents before using their bindings.
pub fn inspect_ostfp_manifest_bindings(
    archive: &OstfpStoredZipInspection,
    max_manifest_bytes: u64,
    max_member_bytes: u64,
) -> Result<OstfpVerifiedBindings<'_>, ByteError> {
    const INVALID: ByteError = ByteError::InvalidManifest;
    require_count(max_member_bytes)?;
    let bytes = archive.read_member("manifest.json", max_manifest_bytes)?.ok_or(INVALID)?;
    let BindingProjection { manifest, assets: metadata, documents, bindings } =
        crate::manifest_json::decode_bindings(bytes)?;
    let scope: HashSet<_> = std::iter::once(manifest.score.path.as_str())
        .chain(manifest.documents.iter().map(|item| item.path.as_str())).collect();
    let mut indexed = HashMap::<String, DocumentBindings>::new();
    let ids: HashSet<_> = metadata.iter().map(|asset| asset.id.as_str()).collect();
    if ids.len() != metadata.len() || ids.contains("") {
        return Err(INVALID);
    }
    for binding in bindings {
        if !scope.contains(binding.document_path.as_str()) || binding.resource_kind.is_empty() ||
            binding.resource_id.is_empty() || !ids.contains(binding.asset_id.as_str())
        {
            return Err(INVALID);
        }
        let resources = indexed.entry(binding.document_path.clone()).or_default()
            .entry(binding.resource_kind.clone()).or_default();
        if resources.insert(binding.resource_id.clone(), binding).is_some() {
            return Err(INVALID);
        }
    }
    let score = verify_projection(archive, &manifest, crate::sha256, max_member_bytes)?;
    let mut assets = HashMap::new();
    for (metadata, declaration) in metadata.into_iter().zip(manifest.assets) {
        let bytes = archive.read_member(&declaration.path, max_member_bytes)?.ok_or(INVALID)?;
        assets.insert(metadata.id.clone(), VerifiedAsset { bytes, metadata, declaration });
    }
    Ok(OstfpVerifiedBindings { archive, max_manifest_bytes, max_member_bytes, score, score_version: manifest.score_version,
        score_path: manifest.score.path, assets, documents, bindings: indexed })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::inspect_ostfp_stored_zip;
    #[test]
    #[ignore = "requires OSTF_TEST_STORED_ZIP pointing to the stored candidate OSTFP"]
    fn verifies_manifest_member_identities() {
        const LIMIT: u64 = 2_000_000;
        let bytes = std::fs::read(std::env::var_os("OSTF_TEST_STORED_ZIP").unwrap()).unwrap();
        let archive = inspect_ostfp_stored_zip(&bytes, LIMIT, 100, LIMIT).unwrap();
        let manifest_bytes = archive.read_member("manifest.json", 65536).unwrap().unwrap();
        let decode = |manifest: &[u8]| {
            assert_eq!(manifest, manifest_bytes);
            crate::decode_ostfp_manifest_json(manifest)
        };
        let score = verify_ostfp_manifest_members(&archive, decode, crate::sha256, 65536, LIMIT).unwrap();
        assert_eq!(score, archive.read_member(&crate::decode_ostfp_manifest_json(manifest_bytes).unwrap().score.path, LIMIT).unwrap().unwrap());
        let bindings = inspect_ostfp_manifest_bindings(&archive, 65536, LIMIT).unwrap();
        assert_eq!(bindings.verify_candidate_companion_score_pins(), Ok(()));
        assert_eq!(bindings.score(), score);
        assert_eq!(bindings.bound_resource("production.json", "productionAsset", "source-audio"),
            archive.read_member("assets/source.wav", LIMIT).unwrap());
        assert_eq!(bindings.bound_resource("dsp.json", "dspResource", "two-tap-coefficients"),
            bindings.embedded_asset("package-two-tap-coefficients"));
        assert!(bindings.embedded_asset("package-two-tap-coefficients").is_some());
        assert_eq!(bindings.declared_resource("dsp.json", "dspResource", "two-tap-coefficients").unwrap(),
            bindings.embedded_asset("package-two-tap-coefficients"));
        assert_eq!(bindings.declared_resource("production.json", "productionAsset", "source-audio").unwrap(),
            bindings.embedded_asset("package-source-audio"));
        assert_eq!(bindings.bound_resource("dsp.json", "productionAsset", "two-tap-coefficients"), None);
        assert_eq!(bindings.embedded_asset("missing"), None);
        for amend in [
            (|m: &mut OstfpManifestProjection| m.assets[0].sha256[0] ^= 1) as fn(&mut OstfpManifestProjection),
            |m| m.assets[0].byte_length = None,
            |m| { m.assets.pop(); },
        ] {
            let invalid = |bytes: &[u8]| {
                let mut manifest = decode(bytes)?;
                amend(&mut manifest);
                Ok(manifest)
            };
            assert_eq!(verify_ostfp_manifest_members(&archive, invalid, crate::sha256, 65536, LIMIT),
                Err(ByteError::InvalidManifest));
        }
    }

    #[test]
    #[ignore = "requires OSTF_TEST_DESCRIPTOR_DIR containing Score binding fixtures"]
    fn verifies_score_resource_declarations() {
        let directory = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_DESCRIPTOR_DIR").unwrap());
        for (name, valid) in [("valid", true), ("wrong-digest", false), ("missing", false), ("duplicate", false)] {
            let bytes = std::fs::read(directory.join(format!("ostfp-score-binding-{name}.ostfp"))).unwrap();
            let archive = inspect_ostfp_stored_zip(&bytes, 65536, 16, 65536).unwrap();
            let bindings = inspect_ostfp_manifest_bindings(&archive, 65536, 65536).unwrap();
            let result = bindings.declared_resource("score.ostf", "coreResource", "sample");
            if valid {
                assert_eq!(result.unwrap(), Some(&b"score resource"[..]));
            } else {
                assert_eq!(result, Err(ByteError::InvalidManifest));
            }
        }
    }

    #[test]
    #[ignore = "requires OSTF_TEST_DESCRIPTOR_DIR containing companion binding fixtures"]
    fn verifies_companion_resource_declarations() {
        let directory = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_DESCRIPTOR_DIR").unwrap());
        for (fixture, role, kind, valid) in [
            ("expression", "expression", "expressionResource", true),
            ("expression-wrong-pin", "expression", "expressionResource", true),
            ("expression-baseline", "expression", "expressionResource", true),
            ("generation", "generation", "generationResource", true),
            ("reproducibility", "reproducibility", "reproducibilityResource", true),
            ("reproducibility-chain", "reproducibility", "reproducibilityResource", true),
            ("reproducibility-missing", "reproducibility", "reproducibilityResource", false),
            ("reproducibility-duplicate", "reproducibility", "reproducibilityResource", false),
            ("reproducibility-cycle", "reproducibility", "reproducibilityResource", false),
        ] {
            let bytes = std::fs::read(directory.join(format!("ostfp-binding-{fixture}.ostfp"))).unwrap();
            let archive = inspect_ostfp_stored_zip(&bytes, 65536, 16, 65536).unwrap();
            let bindings = inspect_ostfp_manifest_bindings(&archive, 65536, 65536).unwrap();
            let result = bindings.declared_resource(&format!("{role}.json"), kind, "sample");
            let expected = if valid { Ok(Some(&b"score resource"[..])) } else { Err(ByteError::InvalidManifest) };
            assert_eq!(result, expected, "{fixture}");
            assert_eq!(bindings.verify_all_resource_declarations(), expected.map(|_| ()), "{fixture}");
            if fixture == "expression" {
                assert_eq!(bindings.verify_candidate_companion_score_pins(), Ok(()));
            } else if fixture == "expression-wrong-pin" {
                assert_eq!(bindings.verify_candidate_companion_score_pins(), Err(ByteError::InvalidManifest));
            }
        }
    }

    #[test]
    #[ignore = "requires OSTF_TEST_DESCRIPTOR_DIR containing companion binding fixtures"]
    fn resolves_reproducibility_dependencies() {
        let directory = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_DESCRIPTOR_DIR").unwrap());
        for (variant, expected) in [
            ("bound-chain", Some(&["sample", "origin"][..])),
            ("diamond", Some(&["sample", "left", "origin", "right"][..])),
            ("chain", None),
            ("cycle", None),
            ("wrong-dependency-digest", None),
        ] {
            let bytes = std::fs::read(directory.join(format!("ostfp-binding-reproducibility-{variant}.ostfp"))).unwrap();
            let archive = inspect_ostfp_stored_zip(&bytes, 65536, 16, 65536).unwrap();
            let bindings = inspect_ostfp_manifest_bindings(&archive, 65536, 65536).unwrap();
            let actual = bindings.reproducibility_resources("reproducibility.json", "sample");
            let bulk = if matches!(variant, "cycle" | "wrong-dependency-digest") {
                Err(ByteError::InvalidManifest)
            } else {
                Ok(())
            };
            assert_eq!(bindings.verify_all_resource_declarations(), bulk, "{variant}");
            if let Some(ids) = expected {
                let expected: Vec<_> = ids.iter().map(|id| (id.to_string(), &b"score resource"[..])).collect();
                assert_eq!(actual.unwrap().unwrap(), expected, "{variant}");
            } else {
                assert_eq!(actual, Err(ByteError::InvalidManifest), "{variant}");
            }
        }
    }

    #[test]
    #[ignore = "requires OSTF_TEST_DESCRIPTOR_DIR containing package evidence fixtures"]
    fn verifies_candidate_package_evidence_subjects() {
        let directory = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_DESCRIPTOR_DIR").unwrap());
        for (variant, expected) in [("valid", Ok(())), ("stale", Err(ByteError::StaleArtifact))] {
            let bytes = std::fs::read(directory.join(format!("ostfp-evidence-{variant}.ostfp"))).unwrap();
            let archive = inspect_ostfp_stored_zip(&bytes, 65536, 16, 65536).unwrap();
            let bindings = inspect_ostfp_manifest_bindings(&archive, 65536, 65536).unwrap();
            assert_eq!(bindings.verify_candidate_package_evidence(), expected, "{variant}");
        }
    }

    #[test]
    #[ignore = "requires OSTF_TEST_SDK_CANDIDATE generated by candidate_interop_fixture.mjs"]
    fn reads_typescript_prepared_session_and_evidence() {
        let path = std::env::var_os("OSTF_TEST_SDK_CANDIDATE").unwrap();
        let bytes = std::fs::read(path).unwrap();
        let archive = inspect_ostfp_stored_zip(&bytes, 65536, 16, 65536).unwrap();
        assert_eq!(archive.original().as_bytes(), bytes);
        let bindings = inspect_ostfp_manifest_bindings(&archive, 65536, 65536).unwrap();
        for (role, path) in [
            ("productionSession", "production.json"),
            ("expression", "expression.json"),
            ("dsp", "dsp.json"),
            ("distributedSession", "session.json"),
            ("generation", "generation.json"),
            ("reproducibility", "reproducibility.json"),
        ] {
            assert!(bindings.documents.iter().any(|document| document.role == role && document.path == path));
        }
        bindings.verify_candidate_companion_score_pins().unwrap();
        assert_eq!(bindings.declared_resource("dsp.json", "dspResource", "coefficients").unwrap(),
            Some(&[0_u8, 0, 128, 63, 0, 0, 0, 63][..]));
        for suffix in [".stale-expression.ostfp", ".stale-production-dependency.ostfp",
            ".stale-dsp-version.ostfp", ".stale-session-score-length.ostfp", ".missing-session-visit.ostfp",
            ".invalid-session-assignment.ostfp", ".extra-session-field.ostfp", ".extra-session-pin-field.ostfp",
            ".empty-session-roster.ostfp", ".missing-session-authority.ostfp"] {
            let mut stale_path = std::env::var_os("OSTF_TEST_SDK_CANDIDATE").unwrap();
            stale_path.push(suffix);
            let stale_bytes = std::fs::read(stale_path).unwrap();
            let stale_archive = inspect_ostfp_stored_zip(&stale_bytes, 65536, 16, 65536).unwrap();
            let stale_bindings = inspect_ostfp_manifest_bindings(&stale_archive, 65536, 65536).unwrap();
            assert_eq!(stale_bindings.verify_candidate_companion_score_pins(), Err(ByteError::InvalidManifest));
        }
        for suffix in [".stale-dsp-resource-length.ostfp", ".wrong-dsp-binding.ostfp"] {
            let mut resource_path = std::env::var_os("OSTF_TEST_SDK_CANDIDATE").unwrap();
            resource_path.push(suffix);
            let resource_bytes = std::fs::read(resource_path).unwrap();
            let resource_archive = inspect_ostfp_stored_zip(&resource_bytes, 65536, 16, 65536).unwrap();
            let resource_bindings = inspect_ostfp_manifest_bindings(&resource_archive, 65536, 65536).unwrap();
            resource_bindings.verify_candidate_companion_score_pins().unwrap();
            assert_eq!(resource_bindings.declared_resource("dsp.json", "dspResource", "coefficients"),
                Err(ByteError::InvalidManifest));
        }
        let mut missing_path = std::env::var_os("OSTF_TEST_SDK_CANDIDATE").unwrap();
        missing_path.push(".missing-dsp-binding.ostfp");
        let missing_bytes = std::fs::read(missing_path).unwrap();
        let missing_archive = inspect_ostfp_stored_zip(&missing_bytes, 65536, 16, 65536).unwrap();
        let missing_bindings = inspect_ostfp_manifest_bindings(&missing_archive, 65536, 65536).unwrap();
        assert!(missing_bindings.embedded_asset("dsp-coefficients").is_some());
        assert_eq!(missing_bindings.declared_resource("dsp.json", "dspResource", "coefficients"), Ok(None));
        let mut no_roster_path = std::env::var_os("OSTF_TEST_SDK_CANDIDATE").unwrap();
        no_roster_path.push(".session-without-roster.ostfp");
        let no_roster_bytes = std::fs::read(no_roster_path).unwrap();
        let no_roster_archive = inspect_ostfp_stored_zip(&no_roster_bytes, 65536, 16, 65536).unwrap();
        let no_roster = inspect_ostfp_manifest_bindings(&no_roster_archive, 65536, 65536).unwrap();
        let route = bindings.candidate_prepared_route().unwrap().unwrap();
        assert_eq!(no_roster.candidate_prepared_route().unwrap().unwrap(), route);
        let mut no_session_path = std::env::var_os("OSTF_TEST_SDK_CANDIDATE").unwrap();
        no_session_path.push(".without-session.ostfp");
        let no_session_bytes = std::fs::read(no_session_path).unwrap();
        let no_session_archive = inspect_ostfp_stored_zip(&no_session_bytes, 65536, 16, 65536).unwrap();
        let no_session = inspect_ostfp_manifest_bindings(&no_session_archive, 65536, 65536).unwrap();
        assert_eq!(no_session.score(), bindings.score());
        assert_eq!(no_session.candidate_prepared_route().unwrap(), None);
        let details = bindings.candidate_prepared_route_details().unwrap().unwrap();
        assert_eq!(details.route, route);
        assert_eq!(details.visit_segments, vec![
            vec![
                OstfpPreparedSegment { source_start_tick: 480, performance_start_tick: 0, duration_ticks: 240 },
                OstfpPreparedSegment { source_start_tick: 240, performance_start_tick: 240, duration_ticks: 240 },
            ],
            vec![OstfpPreparedSegment { source_start_tick: 0, performance_start_tick: 480, duration_ticks: 480 }],
        ]);
        let standalone = crate::ByteSequence::capture(bindings.score(), 65536).unwrap();
        let standalone_route = crate::inspect_score_performance_plan_route(&standalone, "plan").unwrap();
        assert_eq!(bindings.score_performance_plan_route("plan").unwrap(), standalone_route);
        assert_eq!(standalone_route.default_realization, "fixed");
        assert_eq!(standalone_route.visits, details.route.visits);
        assert_eq!(standalone_route.visit_segments, details.visit_segments);
        assert_eq!(standalone_route.visit_parts, vec![
            vec![crate::ScoreVisitPart { track_id: "lite.melody".into(), realization: "fixed".into(),
                role: Some("support".into()), replaces_direction_ids: Some(vec!["intro-role".into()]) }],
            vec![crate::ScoreVisitPart { track_id: "lite.melody".into(), realization: "open".into(),
                role: Some("support".into()), replaces_direction_ids: Some(vec![]) }],
        ]);
        assert!(crate::inspect_score_performance_plan_route(&standalone, "absent-plan").is_err());
        let score = bindings.score_overview().unwrap();
        assert_eq!(score.initial_key.unwrap().state, crate::ScoreKeyState::Tonal {
            step: 'F', alter: 1, mode: "dorian".into(),
        });
        assert_eq!(score.key_changes[0].at_tick, 480);
        assert_eq!(score.key_changes[0].key.state, crate::ScoreKeyState::Atonal);
        assert_eq!(score.primary_lyric_document_id.as_deref(), Some("lyric-doc"));
        assert_eq!(score.special_tracks[0].target, crate::ScoreSpecialTrackTarget::Chorus {
            member_track_ids: vec!["vocal-track".into()],
        });
        assert_eq!(score.ppq, 960);
        assert_eq!(score.meters[0].numerator, 4);
        assert_eq!(score.sections[0].id, "lite.section.1");
        assert_eq!(score.tracks[0].clips[0].note_count, 1);
        let note = &score.tracks[0].clips[0].notes[0];
        assert_eq!(note.start_tick, 320);
        assert_eq!(note.target, crate::ScoreNoteTarget::Pitch(60));
        assert_eq!(route.anchor_index, 1);
        assert_eq!(route.visits, [
            OstfpPreparedVisit { visit_id: "intro".into(), source_tick: 480, performance_tick: 0, duration_ticks: 480 },
            OstfpPreparedVisit { visit_id: "visit".into(), source_tick: 0, performance_tick: 480, duration_ticks: 480 },
        ]);
        bindings.verify_candidate_package_evidence().unwrap();
    }
}
