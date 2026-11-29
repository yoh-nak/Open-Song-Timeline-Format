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
    use std::io::Write;
    use std::process::{Command, Stdio};

    fn run_node(script: &str, bytes: &[u8]) -> String {
        let mut child = Command::new("node").args(["-e", script])
            .stdin(Stdio::piped()).stdout(Stdio::piped()).spawn().unwrap();
        child.stdin.take().unwrap().write_all(bytes).unwrap();
        let result = child.wait_with_output().unwrap();
        assert!(result.status.success());
        String::from_utf8(result.stdout).unwrap()
    }

    fn digest(hex: &str) -> [u8; 32] {
        assert_eq!(hex.len(), 64);
        std::array::from_fn(|index| u8::from_str_radix(&hex[index * 2..index * 2 + 2], 16).unwrap())
    }

    fn sample_projection(bytes: &[u8]) -> OstfpManifestProjection {
        // This parser is only an adapter for the fixed, known fixture.
        let script = r#"
            const m = JSON.parse(require('node:fs').readFileSync(0));
            console.log([m.packageFormat,m.packageVersion,m.score.format,m.score.version].join('\t'));
            const row=(type, {path,sha256}, length='-') => console.log([type,path,sha256,length].join('\t'));
            row('score', m.score);
            for (const x of m.documents) row('document', x);
            for (const x of m.assets) row('asset', x, x.sizeBytes);
            for (const x of m.history ?? []) row('history', x, x.byteLength);
        "#;
        let projection = run_node(script, bytes);
        let mut lines = projection.lines();
        let mut header = lines.next().unwrap().split('\t').map(str::to_owned);
        let mut rows = lines.map(|line| {
            let mut fields = line.split('\t');
            let kind = fields.next().unwrap();
            let path = fields.next().unwrap().to_owned();
            let sha256 = digest(fields.next().unwrap());
            let byte_length = fields.next().unwrap().parse().ok();
            (kind, OstfpMemberDeclaration { path, sha256, byte_length })
        });
        let mut result = OstfpManifestProjection {
            package_format: header.next().unwrap(),
            package_version: header.next().unwrap(),
            score_format: header.next().unwrap(),
            score_version: header.next().unwrap(),
            score: rows.next().unwrap().1,
            documents: vec![],
            assets: vec![],
            history: vec![],
        };
        for (kind, member) in rows {
            match kind {
                "document" => result.documents.push(member),
                "asset" => result.assets.push(member),
                "history" => result.history.push(member),
                _ => panic!("Unexpected declaration"),
            }
        }
        result
    }

    fn sha256_from_node(bytes: &[u8]) -> Result<[u8; 32], ByteError> {
        let script = "process.stdout.write(require('node:crypto').createHash('sha256').update(require('node:fs').readFileSync(0)).digest('hex'));";
        Ok(digest(&run_node(script, bytes)))
    }

    #[test]
    #[ignore = "requires Node and OSTF_TEST_STORED_ZIP pointing to the stored candidate OSTFP"]
    fn verifies_manifest_member_identities() {
        const LIMIT: u64 = 2_000_000;
        let bytes = std::fs::read(std::env::var_os("OSTF_TEST_STORED_ZIP").unwrap()).unwrap();
        let archive = inspect_ostfp_stored_zip(&bytes, LIMIT, 100, LIMIT).unwrap();
        let manifest_bytes = archive.read_member("manifest.json", 65536).unwrap().unwrap();
        let decode = |manifest: &[u8]| {
            assert_eq!(manifest, manifest_bytes);
            Ok(sample_projection(manifest))
        };
        let score = verify_ostfp_manifest_members(&archive, decode, sha256_from_node, 65536, LIMIT).unwrap();
        assert_eq!(score, archive.read_member(&sample_projection(manifest_bytes).score.path, LIMIT).unwrap().unwrap());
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
            assert_eq!(verify_ostfp_manifest_members(&archive, invalid, sha256_from_node, 65536, LIMIT),
                Err(ByteError::InvalidManifest));
        }
    }
}
