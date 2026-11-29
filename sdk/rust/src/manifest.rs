use std::collections::{HashMap, HashSet};

use crate::{require_count, ByteError, OstfpStoredZipInspection};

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

/// Local Manifest bindings backed by byte-verified archive members.
pub struct OstfpVerifiedBindings<'a> {
    score: &'a [u8],
    assets: HashMap<String, &'a [u8]>,
    bindings: Vec<OstfpResourceBinding>,
}

impl<'a> OstfpVerifiedBindings<'a> {
    pub fn score(&self) -> &'a [u8] {
        self.score
    }

    pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]> {
        self.assets.get(id).copied()
    }

    /// Resolve an exact Manifest binding from a document resource identity.
    pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]> {
        let binding = self.bindings.iter().find(|binding| {
            binding.document_path == document_path && binding.resource_kind == resource_kind &&
                binding.resource_id == resource_id
        })?;
        self.embedded_asset(&binding.asset_id)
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
    let (manifest, asset_ids, bindings) = crate::manifest_json::decode_bindings(bytes)?;
    let scope: HashSet<_> = std::iter::once(manifest.score.path.as_str())
        .chain(manifest.documents.iter().map(|item| item.path.as_str())).collect();
    let mut keys = HashSet::new();
    let ids: HashSet<_> = asset_ids.iter().map(String::as_str).collect();
    if ids.len() != asset_ids.len() || ids.contains("") {
        return Err(INVALID);
    }
    for binding in &bindings {
        let key = (binding.document_path.as_str(), binding.resource_kind.as_str(), binding.resource_id.as_str());
        if !scope.contains(key.0) || key.1.is_empty() || key.2.is_empty() ||
            !ids.contains(binding.asset_id.as_str()) || !keys.insert(key)
        {
            return Err(INVALID);
        }
    }
    let score = verify_projection(archive, &manifest, crate::sha256, max_member_bytes)?;
    let mut assets = HashMap::new();
    for (id, declaration) in asset_ids.into_iter().zip(manifest.assets) {
        assets.insert(id, archive.read_member(&declaration.path, max_member_bytes)?.ok_or(INVALID)?);
    }
    Ok(OstfpVerifiedBindings { score, assets, bindings })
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
        assert_eq!(bindings.score(), score);
        assert_eq!(bindings.bound_resource("production.json", "productionAsset", "source-audio"),
            archive.read_member("assets/source.wav", LIMIT).unwrap());
        assert_eq!(bindings.bound_resource("dsp.json", "dspResource", "two-tap-coefficients"),
            bindings.embedded_asset("package-two-tap-coefficients"));
        assert!(bindings.embedded_asset("package-two-tap-coefficients").is_some());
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
}
