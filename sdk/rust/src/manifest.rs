use std::collections::HashMap;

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

/// Check the supported version pair, local member coverage, lengths and SHA-256.
///
/// The JSON callback must reject malformed input and duplicate JSON keys. Lengths
/// are required for asset and history declarations. Return exact Score bytes only
/// after all declared members are verified.
pub fn verify_ostfp_manifest_members(
    archive: &OstfpStoredZipInspection,
    decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>,
    mut sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>,
    max_manifest_bytes: u64,
    max_member_bytes: u64,
) -> Result<&[u8], ByteError> {
    const INVALID: ByteError = ByteError::InvalidManifest;
    require_count(max_member_bytes)?;
    let manifest = decode(archive.read_member("manifest.json", max_manifest_bytes)?.ok_or(INVALID)?)?;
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
