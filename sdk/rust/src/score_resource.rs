use std::collections::{HashMap, HashSet};

use crate::manifest_json::{digest, object, parse, score_integer, string, valid_identifier, Json};
use crate::{sha256, ByteError, ByteSequence};

/// Identity of a recording or other file explicitly supplied for one standalone score.
#[derive(Debug, Eq, PartialEq)]
pub struct SuppliedCoreResource {
    pub resource_id: String,
    pub kind: String,
    pub uri: String,
    /// Authored SHA-256, if any. When present it matches the measured resource digest.
    pub declared_sha256: Option<[u8; 32]>,
    pub score_sha256: [u8; 32],
    pub score_byte_length: u64,
    pub resource_sha256: [u8; 32],
    pub resource_byte_length: u64,
}

/// Check host-selected bytes against a Core 5.4.0 or 6.0.0 resource ID.
/// Both snapshots retain their original bytes. The declared URI is returned verbatim.
/// The caller chooses whether and how to obtain a file. No media decoding is performed.
pub fn inspect_supplied_core_resource(
    score: &ByteSequence, resource_id: &str, supplied: &ByteSequence,
) -> Result<SuppliedCoreResource, ByteError> {
    let (kind, uri, declared_sha256) = declaration(score.as_bytes(), resource_id).map_err(|error| {
        if error == ByteError::InvalidManifest { ByteError::InvalidStructure } else { error }
    })?;
    let resource_sha256 = sha256(supplied.as_bytes())?;
    if declared_sha256.is_some_and(|pin| pin != resource_sha256) {
        return Err(ByteError::StaleArtifact);
    }
    Ok(SuppliedCoreResource {
        resource_id: resource_id.into(), kind, uri, declared_sha256,
        score_sha256: sha256(score.as_bytes())?, score_byte_length: score.byte_length(),
        resource_sha256, resource_byte_length: supplied.byte_length(),
    })
}

fn array<'a, 'b>(fields: &'b HashMap<String, Json<'a>>, key: &str) -> Result<&'b [Json<'a>], ByteError> {
    match fields.get(key) {
        Some(Json::Array(rows)) => Ok(rows),
        _ => Err(ByteError::InvalidStructure),
    }
}

fn declaration(bytes: &[u8], requested: &str) -> Result<(String, String, Option<[u8; 32]>), ByteError> {
    let value = parse(bytes)?;
    let root = object(&value)?;
    if !matches!(root.get("version"), Some(Json::String(v)) if v == "5.4.0" || v == "6.0.0") {
        return Err(ByteError::UnsupportedFormat);
    }
    if string(root, "format")? != "OSTF" { return Err(ByteError::UnsupportedFormat); }
    let invalid = ByteError::InvalidStructure;
    const ROOT_FIELDS: &[&str] = &[
        "format", "version", "ppq", "song", "timeline", "harmony", "tracks", "soundSlots", "lyrics",
        "resources", "extensions", "drumKits", "contributors", "document", "relativePhrases", "generation",
        "presentation", "phraseLibrary", "clipChoices", "localization", "provenance", "midi",
        "ensembleInteractions", "performancePlans", "takeGroups", "musicalModel", "notation",
        "interchange", "specialTracks",
    ];
    if root.keys().any(|key| !ROOT_FIELDS.contains(&key.as_str())) ||
        !(1..=960000).contains(&score_integer(root.get("ppq"))?) {
        return Err(invalid);
    }
    let song = object(root.get("song").ok_or(invalid)?)?;
    if !matches!(song.get("title"), Some(Json::String(_))) { return Err(invalid); }
    array(root, "tracks")?;
    array(root, "soundSlots")?;
    for (key, required) in [
        ("timeline", &["sections", "tempoChanges", "meterChanges"][..]),
        ("harmony", &["chords", "scales"][..]),
        ("lyrics", &["documents", "phrases", "units", "alignments"][..]),
    ] {
        let fields = object(root.get(key).ok_or(invalid)?)?;
        for name in required { array(fields, name)?; }
    }

    let mut ids = HashSet::new();
    let mut selected = None;
    for row in array(root, "resources")? {
        let row = object(row)?;
        let id = string(row, "id")?;
        let kind = string(row, "kind")?;
        let uri = string(row, "uri")?;
        if row.keys().any(|key| !matches!(key.as_str(), "id" | "kind" | "uri" | "name" | "sha256")) ||
            !matches!(row.get("name"), None | Some(Json::String(_))) || !valid_identifier(&id) ||
            !matches!(kind.as_str(), "audio" | "midi" | "text" | "other") || uri.is_empty() {
            return Err(invalid);
        }
        let pin = row.get("sha256").map(|value| match value {
            Json::String(hex) => digest(hex),
            _ => Err(invalid),
        }).transpose()?;
        if id == requested { selected = Some((kind, uri, pin)); }
        if !ids.insert(id) { return Err(invalid); }
    }
    selected.ok_or(ByteError::UnresolvedResource)
}
