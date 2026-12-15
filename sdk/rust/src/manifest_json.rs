use std::collections::{HashMap, HashSet};
use std::str::Chars;

use crate::{ByteError, OstfpManifestProjection, OstfpMemberDeclaration, MAX_SAFE_COUNT};
use crate::manifest::{OstfpPreparedRoute, OstfpPreparedRouteDetails, OstfpPreparedSegment,
    OstfpPreparedVisit, OstfpResourceBinding};

const INVALID: ByteError = ByteError::InvalidManifest;

pub(crate) enum Json<'a> {
    Object(HashMap<String, Json<'a>>),
    Array(Vec<Json<'a>>),
    String(String),
    Number(&'a str),
    Bool(bool),
    Literal,
}

pub(crate) fn decimal_parts(token: &str) -> Option<(bool, String, i64)> {
    let (negative, unsigned) = token.strip_prefix('-').map_or((false, token), |value| (true, value));
    let (mantissa, exponent) = unsigned.split_once(['e', 'E']).unwrap_or((unsigned, "0"));
    let (integer, fraction) = mantissa.split_once('.').unwrap_or((mantissa, ""));
    let digits = [integer, fraction].concat();
    let significant = digits.trim_start_matches('0');
    if significant.is_empty() {
        return Some((false, String::new(), 0));
    }
    let coefficient = significant.trim_end_matches('0');
    let trailing = i64::try_from(significant.len() - coefficient.len()).ok()?;
    let fractional = i64::try_from(fraction.len()).ok()?;
    let scale = exponent.parse::<i64>().ok()?.checked_add(trailing.checked_sub(fractional)?)?;
    Some((negative, coefficient.to_owned(), scale))
}

fn equal_json(left: &Json<'_>, right: &Json<'_>) -> bool {
    match (left, right) {
        (Json::Number(left), Json::Number(right)) => {
            left == right || decimal_parts(left).is_some_and(|value| Some(value) == decimal_parts(right))
        }
        (Json::String(left), Json::String(right)) => left == right,
        (Json::Bool(left), Json::Bool(right)) => left == right,
        (Json::Literal, Json::Literal) => true,
        (Json::Array(left), Json::Array(right)) => {
            left.len() == right.len() && left.iter().zip(right).all(|(left, right)| equal_json(left, right))
        }
        (Json::Object(left), Json::Object(right)) => {
            left.len() == right.len() && left.iter().all(|(key, left)| {
                right.get(key).is_some_and(|right| equal_json(left, right))
            })
        }
        _ => false,
    }
}

struct Parser<'a>(Chars<'a>);

impl<'a> Parser<'a> {
    fn peek(&self) -> Option<char> {
        self.0.clone().next()
    }

    fn take(&mut self, char: char) -> bool {
        if self.peek() != Some(char) {
            return false;
        }
        self.0.next();
        true
    }

    fn prefix(&mut self, text: &str) -> bool {
        let Some(rest) = self.0.as_str().strip_prefix(text) else { return false };
        self.0 = rest.chars();
        true
    }

    fn whitespace(&mut self) {
        while matches!(self.peek(), Some(' ' | '\t' | '\r' | '\n')) {
            self.0.next();
        }
    }

    fn hex4(&mut self) -> Result<u32, ByteError> {
        let mut value = 0;
        for _ in 0..4 {
            value = 16 * value + self.0.next().and_then(|c| c.to_digit(16)).ok_or(INVALID)?;
        }
        Ok(value)
    }

    fn escape(&mut self) -> Result<char, ByteError> {
        Ok(match self.0.next().ok_or(INVALID)? {
            c @ ('"' | '\\' | '/') => c,
            'b' => '\u{0008}',
            'f' => '\u{000c}',
            'n' => '\n',
            'r' => '\r',
            't' => '\t',
            'u' => {
                let high = self.hex4()?;
                let value = if (0xd800..=0xdbff).contains(&high) {
                    if !self.prefix("\\u") {
                        return Err(INVALID);
                    }
                    let low = self.hex4()?;
                    if !(0xdc00..=0xdfff).contains(&low) {
                        return Err(INVALID);
                    }
                    0x10000 + ((high - 0xd800) << 10) + (low - 0xdc00)
                } else {
                    high
                };
                char::from_u32(value).ok_or(INVALID)?
            }
            _ => return Err(INVALID),
        })
    }

    fn string(&mut self) -> Result<String, ByteError> {
        if !self.take('"') {
            return Err(INVALID);
        }
        let mut value = String::new();
        loop {
            match self.0.next().ok_or(INVALID)? {
                '"' => return Ok(value),
                '\\' => value.push(self.escape()?),
                '\0'..='\u{001f}' => return Err(INVALID),
                char => value.push(char),
            }
        }
    }

    fn digits(&mut self) -> bool {
        let start = self.0.as_str().len();
        while matches!(self.peek(), Some('0'..='9')) {
            self.0.next();
        }
        self.0.as_str().len() != start
    }

    fn number(&mut self) -> Result<Json<'a>, ByteError> {
        let source = self.0.as_str();
        self.take('-');
        if !self.take('0') && !self.digits() {
            return Err(INVALID);
        }
        if self.take('.') && !self.digits() {
            return Err(INVALID);
        }
        if self.take('e') || self.take('E') {
            if !self.take('+') {
                self.take('-');
            }
            if !self.digits() {
                return Err(INVALID);
            }
        }
        Ok(Json::Number(&source[..source.len() - self.0.as_str().len()]))
    }

    fn object(&mut self, depth: usize) -> Result<Json<'a>, ByteError> {
        let mut fields = HashMap::new();
        self.whitespace();
        if self.take('}') {
            return Ok(Json::Object(fields));
        }
        loop {
            self.whitespace();
            let key = self.string()?;
            self.whitespace();
            if !self.take(':') || fields.contains_key(&key) {
                return Err(INVALID);
            }
            fields.insert(key, self.value(depth)?);
            self.whitespace();
            if self.take('}') {
                return Ok(Json::Object(fields));
            }
            if !self.take(',') {
                return Err(INVALID);
            }
        }
    }

    fn array(&mut self, depth: usize) -> Result<Json<'a>, ByteError> {
        let mut values = Vec::new();
        self.whitespace();
        if self.take(']') {
            return Ok(Json::Array(values));
        }
        loop {
            values.push(self.value(depth)?);
            self.whitespace();
            if self.take(']') {
                return Ok(Json::Array(values));
            }
            if !self.take(',') {
                return Err(INVALID);
            }
        }
    }

    fn value(&mut self, depth: usize) -> Result<Json<'a>, ByteError> {
        self.whitespace();
        match self.peek() {
            Some('{' | '[') if depth == 64 => Err(ByteError::ResourceLimit),
            Some('{') => {
                self.0.next();
                self.object(depth + 1)
            }
            Some('[') => {
                self.0.next();
                self.array(depth + 1)
            }
            Some('"') => self.string().map(Json::String),
            Some('-' | '0'..='9') => self.number(),
            _ if self.prefix("true") => Ok(Json::Bool(true)),
            _ if self.prefix("false") => Ok(Json::Bool(false)),
            _ if self.prefix("null") => Ok(Json::Literal),
            _ => Err(INVALID),
        }
    }
}

pub(crate) fn object<'a, 'b>(value: &'b Json<'a>) -> Result<&'b HashMap<String, Json<'a>>, ByteError> {
    match value {
        Json::Object(fields) => Ok(fields),
        _ => Err(INVALID),
    }
}

pub(crate) fn string(fields: &HashMap<String, Json<'_>>, key: &str) -> Result<String, ByteError> {
    match fields.get(key) {
        Some(Json::String(value)) => Ok(value.clone()),
        _ => Err(INVALID),
    }
}

pub(crate) fn valid_identifier(id: &str) -> bool {
    id.as_bytes().first().is_some_and(u8::is_ascii_alphanumeric) && id.len() <= 128 &&
        id.bytes().all(|byte| byte.is_ascii_alphanumeric() || b"._:-".contains(&byte))
}

pub(crate) fn digest(hex: &str) -> Result<[u8; 32], ByteError> {
    if hex.len() != 64 || !hex.bytes().all(|c| matches!(c, b'0'..=b'9' | b'a'..=b'f')) {
        return Err(INVALID);
    }
    let mut digest = [0; 32];
    for (index, byte) in digest.iter_mut().enumerate() {
        *byte = u8::from_str_radix(&hex[index * 2..index * 2 + 2], 16).map_err(|_| INVALID)?;
    }
    Ok(digest)
}

fn byte_length(fields: &HashMap<String, Json<'_>>, key: &str) -> Result<u64, ByteError> {
    match fields.get(key) {
        Some(Json::Number(raw)) => raw.parse::<u64>().ok().filter(|&n| n <= MAX_SAFE_COUNT).ok_or(INVALID),
        _ => Err(INVALID),
    }
}

fn member(fields: &HashMap<String, Json<'_>>, length: Option<&str>) -> Result<OstfpMemberDeclaration, ByteError> {
    let byte_length = match length {
        None => None,
        Some(key) => Some(byte_length(fields, key)?),
    };
    Ok(OstfpMemberDeclaration { path: string(fields, "path")?, sha256: digest(&string(fields, "sha256")?)?, byte_length })
}

fn members(root: &HashMap<String, Json<'_>>, field: &str, length: Option<&str>, optional: bool)
    -> Result<Vec<OstfpMemberDeclaration>, ByteError> {
    match root.get(field) {
        Some(Json::Array(rows)) => rows.iter().map(|row| member(object(row)?, length)).collect(),
        None if optional => Ok(Vec::new()),
        _ => Err(INVALID),
    }
}

pub(crate) fn parse(bytes: &[u8]) -> Result<Json<'_>, ByteError> {
    let mut parser = Parser(std::str::from_utf8(bytes).map_err(|_| INVALID)?.chars());
    let value = parser.value(0)?;
    parser.whitespace();
    if parser.peek().is_some() {
        return Err(INVALID);
    }
    Ok(value)
}

fn project(root: &HashMap<String, Json<'_>>) -> Result<OstfpManifestProjection, ByteError> {
    let score = object(root.get("score").ok_or(INVALID)?)?;
    Ok(OstfpManifestProjection {
        package_format: string(root, "packageFormat")?,
        package_version: string(root, "packageVersion")?,
        score_format: string(score, "format")?,
        score_version: string(score, "version")?,
        score: member(score, None)?,
        documents: members(root, "documents", None, false)?,
        assets: members(root, "assets", Some("sizeBytes"), false)?,
        history: members(root, "history", Some("byteLength"), true)?,
    })
}

/// Decode the local member projection, rejecting duplicate JSON keys at every depth.
pub fn decode_ostfp_manifest_json(bytes: &[u8]) -> Result<OstfpManifestProjection, ByteError> {
    project(object(&parse(bytes)?)?)
}

pub(crate) struct ExternalAssetDeclaration {
    pub id: String,
    pub sha256: Option<[u8; 32]>,
    pub required: bool,
}

pub(crate) fn decode_external_assets(bytes: &[u8])
    -> Result<(OstfpManifestProjection, Vec<ExternalAssetDeclaration>), ByteError>
{
    let document = parse(bytes)?;
    let root = object(&document)?;
    let manifest = project(root)?;
    let rows = match root.get("externalAssets") {
        None => return Ok((manifest, Vec::new())),
        Some(Json::Array(rows)) => rows,
        _ => return Err(INVALID),
    };
    let Some(Json::Array(local_assets)) = root.get("assets") else { return Err(INVALID) };
    let mut ids = HashSet::new();
    for row in local_assets {
        ids.insert(string(object(row)?, "id")?);
    }
    let mut declarations = Vec::new();
    declarations.try_reserve_exact(rows.len()).map_err(|_| ByteError::ResourceLimit)?;
    for row in rows {
        let fields = object(row)?;
        let id = string(fields, "id")?;
        let sha256 = if fields.contains_key("sha256") {
            Some(digest(&string(fields, "sha256")?)?)
        } else {
            None
        };
        let required = match string(fields, "onMissing")?.as_str() {
            "fail" => true,
            "warn" => false,
            _ => return Err(INVALID),
        };
        if fields.len() != 5 + usize::from(sha256.is_some()) ||
            !matches!(fields.get("authorizationRequired"), Some(Json::Bool(true))) ||
            !valid_identifier(&id) || !ids.insert(id.clone()) ||
            !string(fields, "uri")?.starts_with("https://") || string(fields, "purpose")?.is_empty()
        {
            return Err(INVALID);
        }
        declarations.push(ExternalAssetDeclaration { id, sha256, required });
    }
    Ok((manifest, declarations))
}

pub(crate) struct AssetMetadata {
    pub id: String,
    pub media_type: String,
    pub purpose: String,
}

pub(crate) struct CompanionMetadata {
    pub path: String,
    pub role: String,
    pub family: String,
    pub version: String,
}

pub(crate) struct BindingProjection {
    pub manifest: OstfpManifestProjection,
    pub assets: Vec<AssetMetadata>,
    pub documents: Vec<CompanionMetadata>,
    pub bindings: Vec<OstfpResourceBinding>,
}

pub(crate) fn decode_bindings(bytes: &[u8]) -> Result<BindingProjection, ByteError> {
    let value = parse(bytes)?;
    let root = object(&value)?;
    let manifest = project(root)?;
    let Some(Json::Array(assets)) = root.get("assets") else { return Err(INVALID) };
    let assets = assets.iter().map(|asset| {
        let asset = object(asset)?;
        Ok(AssetMetadata { id: string(asset, "id")?, media_type: string(asset, "mediaType")?,
            purpose: string(asset, "purpose")? })
    }).collect::<Result<_, ByteError>>()?;
    let Some(Json::Array(documents)) = root.get("documents") else { return Err(INVALID) };
    let mut active_roles = std::collections::HashSet::new();
    let mut document_ids = std::collections::HashSet::new();
    let documents: Vec<_> = documents.iter().map(|document| {
        let document = object(document)?;
        let metadata = CompanionMetadata { path: string(document, "path")?, role: string(document, "role")?,
            family: string(document, "family")?, version: string(document, "version")? };
        if manifest.package_version == "2.0.0" {
            let id = string(document, "id")?;
            if !valid_identifier(&id) || !document_ids.insert(id) ||
                !matches!(document.get("required"), None | Some(Json::Bool(_)))
            {
                return Err(INVALID);
            }
            let (family, version, _) = candidate_companion(&metadata.role)?;
            if metadata.family != family || metadata.version != version ||
                (metadata.role != "supplement" && !active_roles.insert(metadata.role.clone()))
            {
                return Err(INVALID);
            }
            if metadata.role == "supplement" && !matches!(document.get("required"), None | Some(Json::Bool(false))) {
                return Err(INVALID);
            }
        }
        Ok(metadata)
    }).collect::<Result<_, ByteError>>()?;
    let Some(Json::Array(rows)) = root.get("bindings") else { return Err(INVALID) };
    let owners: std::collections::HashMap<_, _> = documents.iter()
        .map(|document| (document.path.as_str(), document.role.as_str())).collect();
    let bindings = rows.iter().map(|row| {
        let row = object(row)?;
        let binding = OstfpResourceBinding {
            document_path: string(row, "documentPath")?,
            resource_kind: string(row, "resourceKind")?,
            resource_id: string(row, "resourceId")?,
            asset_id: string(row, "assetId")?,
        };
        if manifest.package_version == "2.0.0" {
            let kind = if binding.document_path == manifest.score.path {
                Some("coreResource")
            } else {
                let role = owners.get(binding.document_path.as_str()).ok_or(INVALID)?;
                candidate_companion(role)?.2
            };
            if kind != Some(binding.resource_kind.as_str()) {
                return Err(INVALID);
            }
        }
        Ok(binding)
    }).collect::<Result<_, ByteError>>()?;
    Ok(BindingProjection { manifest, assets, documents, bindings })
}

fn candidate_companion(role: &str) -> Result<(&'static str, &'static str, Option<&'static str>), ByteError> {
    Ok(match role {
        "productionSession" => ("OSTF-Production-Session", "0.8.0", Some("productionAsset")),
        "expression" => ("OSTF-Musical-Expression", "1.1.0", Some("expressionResource")),
        "dsp" => ("OSTF-Portable-DSP", "1.1.0", Some("dspResource")),
        "distributedSession" => ("OSTF-Prepared-Distributed-Session", "0.1.0", None),
        "generation" | "reproducibility" => ("OSTF-Package-Evidence", "0.1.0", None),
        "supplement" => ("OSTF-Authored-DSP-Example", "1.0.0", None),
        _ => return Err(ByteError::UnsupportedFormat),
    })
}

pub(crate) fn check_candidate_package_evidence<'a>(
    manifest_bytes: &[u8],
    mut read_member: impl FnMut(&str) -> Result<&'a [u8], ByteError>,
) -> Result<(), ByteError> {
    const FAMILY: &str = "OSTF-Package-Evidence";
    let mut manifest = parse(manifest_bytes)?;
    let Json::Object(root) = &mut manifest else { return Err(INVALID) };
    if string(root, "packageVersion")? != "2.0.0" {
        return Err(ByteError::UnsupportedFormat);
    }
    let Some(Json::Array(documents)) = root.get_mut("documents") else { return Err(INVALID) };
    let mut subject_documents = Vec::with_capacity(documents.len());
    let mut evidence = Vec::new();
    for document in std::mem::take(documents) {
        let fields = object(&document)?;
        if string(fields, "family")? == FAMILY {
            evidence.push((string(fields, "role")?, string(fields, "id")?, string(fields, "path")?));
        } else {
            subject_documents.push(document);
        }
    }
    *documents = subject_documents;
    for (role, id, path) in evidence {
        let (kind, assertion) = match role.as_str() {
            "generation" => ("generation-context", false),
            "reproducibility" => ("reproducibility-claim", true),
            _ => return Err(INVALID),
        };
        let bytes = read_member(&path)?;
        let value = parse(bytes)?;
        let fields = object(&value)?;
        if fields.len() != 5 + usize::from(assertion) ||
            string(fields, "profile")? != FAMILY ||
            string(fields, "profileVersion")? != "0.1.0" ||
            string(fields, "kind")? != kind || string(fields, "id")? != id ||
            (assertion && string(fields, "assertion")? != "unknown")
        {
            return Err(INVALID);
        }
        let subject = fields.get("subject").ok_or(INVALID)?;
        object(subject)?;
        if !equal_json(subject, &manifest) { return Err(ByteError::StaleArtifact); }
    }
    Ok(())
}

pub(crate) fn check_candidate_score_pins<'a>(
    score_bytes: &[u8],
    companions: &[(&'a CompanionMetadata, &'a [u8])],
) -> Result<Option<OstfpPreparedRouteDetails>, ByteError> {
    let score = parse(score_bytes)?;
    let score = object(&score)?;
    if string(score, "format")? != "OSTF" || string(score, "version")? != "6.0.0" {
        return Err(INVALID);
    }
    let identity = object(score.get("document").ok_or(INVALID)?)?;
    let sha256 = crate::sha256(score_bytes)?;
    let production_digest = companions.iter()
        .find(|(metadata, _)| metadata.role == "productionSession")
        .map(|(_, bytes)| crate::sha256(bytes)).transpose()?;
    let mut route = None;
    for &(metadata, bytes) in companions {
        let companion = parse(bytes)?;
        let companion = object(&companion)?;
        if string(companion, "profile")? != metadata.family ||
            string(companion, "profileVersion")? != metadata.version
        {
            return Err(INVALID);
        }
        let pin = object(companion.get("score").ok_or(INVALID)?)?;
        if digest(&string(pin, "sha256")?)? != sha256 {
            return Err(INVALID);
        }
        if metadata.role == "distributedSession" {
            let expected_fields = if companion.contains_key("participants") { 13 } else { 12 };
            if companion.len() != expected_fields || pin.len() != 2 ||
                !valid_identifier(&string(companion, "documentId")?) ||
                !valid_identifier(&string(companion, "revisionId")?) ||
                !valid_identifier(&string(companion, "performancePlanId")?) ||
                byte_length(pin, "byteLength")? != score_bytes.len() as u64 ||
                string(companion, "recordType")? != "snapshot" ||
                string(companion, "sessionStatus")? != "prepared" ||
                byte_length(companion, "stateRevision")? != 0 ||
                string(companion, "documentId")? != string(identity, "id")? ||
                string(companion, "revisionId")? != string(identity, "revisionId")?
            {
                return Err(INVALID);
            }
            let plan = unique_record(score.get("performancePlans"), &string(companion, "performancePlanId")?)?;
            if string(plan, "mode")? != "orderedFinite" {
                return Err(INVALID);
            }
            route = Some(check_prepared_visit_route(score, plan, &string(companion, "visitId")?)?);
            check_prepared_roster(score, companion)?;
            continue;
        }
        if string(pin, "formatVersion")? != "6.0.0" {
            return Err(INVALID);
        }
        for (pin_key, score_key) in [("documentId", "id"), ("revisionId", "revisionId")] {
            if pin.contains_key(pin_key) && string(pin, pin_key)? != string(identity, score_key)? {
                return Err(INVALID);
            }
        }
        if companion.contains_key("productionSha256") &&
            Some(digest(&string(companion, "productionSha256")?)?) != production_digest
        {
            return Err(INVALID);
        }
    }
    Ok(route)
}

pub(crate) fn visit_count(value: Option<&Json<'_>>) -> Result<u64, ByteError> {
    u64::try_from(score_integer(value)?).map_err(|_| INVALID)
}

pub(crate) fn score_integer(value: Option<&Json<'_>>) -> Result<i64, ByteError> {
    let Some(Json::Number(token)) = value else { return Err(INVALID) };
    let (negative, digits, scale) = decimal_parts(token).ok_or(INVALID)?;
    if digits.is_empty() { return Ok(0); }
    let exponent = u32::try_from(scale).map_err(|_| INVALID)?;
    let magnitude = digits.parse::<u64>().ok()
        .and_then(|value| value.checked_mul(10u64.checked_pow(exponent)?))
        .filter(|&value| value <= MAX_SAFE_COUNT).ok_or(INVALID)? as i64;
    Ok(if negative { -magnitude } else { magnitude })
}

pub(crate) fn visit_range(range: &HashMap<String, Json<'_>>) -> Result<(u64, u64), ByteError> {
    let start = visit_count(range.get("start"))?;
    let duration = visit_count(range.get("duration"))?;
    if duration == 0 || duration > MAX_SAFE_COUNT - start { return Err(INVALID); }
    Ok((start, start + duration))
}

fn check_prepared_visit_route(
    score: &HashMap<String, Json<'_>>, plan: &HashMap<String, Json<'_>>, anchor: &str,
) -> Result<OstfpPreparedRouteDetails, ByteError> {
    let ProjectedVisitRoute { visits, visit_segments } = project_finite_visit_route(score, plan)?;
    if !visits.iter().all(|visit| valid_identifier(&visit.visit_id)) { return Err(INVALID); }
    let anchor_index = visits.iter().position(|visit| visit.visit_id == anchor).ok_or(INVALID)?;
    Ok(OstfpPreparedRouteDetails { route: OstfpPreparedRoute { anchor_index, visits }, visit_segments })
}

pub(crate) struct ProjectedVisitRoute {
    pub visits: Vec<OstfpPreparedVisit>,
    pub visit_segments: Vec<Vec<OstfpPreparedSegment>>,
}

pub(crate) fn project_finite_visit_route(
    score: &HashMap<String, Json<'_>>, plan: &HashMap<String, Json<'_>>,
) -> Result<ProjectedVisitRoute, ByteError> {
    let Some(Json::Array(visits)) = plan.get("visits") else { return Err(INVALID) };
    let mut ids = std::collections::HashSet::new();
    let mut order = vec![None; visits.len()];
    let mut sections = None;
    for visit in visits {
        let visit = object(visit)?;
        let id = string(visit, "id")?;
        let ordinal = usize::try_from(visit_count(visit.get("ordinal"))?).map_err(|_| INVALID)?;
        if id.is_empty() || !ids.insert(id) || order.get_mut(ordinal).ok_or(INVALID)?.replace(visit).is_some() {
            return Err(INVALID);
        }
    }
    let timeline_end = score.get("timeline").map(object).transpose()?
        .and_then(|timeline| timeline.get("duration"))
        .map(|value| visit_count(Some(value))).transpose()?;
    let mut result = Vec::with_capacity(order.len());
    let mut visit_segments = Vec::with_capacity(order.len());
    let mut ticks = 0;
    for visit in order {
        let visit = visit.ok_or(INVALID)?;
        let visit_id = string(visit, "id")?;
        let ranges = match (visit.get("sourceRange"), visit.get("sourceSectionIds")) {
            (Some(range), None) => vec![visit_range(object(range)?)?],
            (None, Some(Json::Array(references))) if !references.is_empty() => {
                if sections.is_none() {
                    let timeline = object(score.get("timeline").ok_or(INVALID)?)?;
                    let Some(Json::Array(values)) = timeline.get("sections") else { return Err(INVALID) };
                    let mut index = HashMap::new();
                    for section in values {
                        let section = object(section)?;
                        let id = string(section, "id")?;
                        if id.is_empty() || index.insert(id, section).is_some() { return Err(INVALID); }
                    }
                    sections = Some(index);
                }
                let sections = sections.as_ref().ok_or(INVALID)?;
                references.iter().map(|value| {
                    let Json::String(id) = value else { return Err(INVALID) };
                    visit_range(sections.get(id).ok_or(INVALID)?)
                }).collect::<Result<Vec<_>, _>>()?
            }
            _ => return Err(INVALID),
        };
        let source_tick = ranges[0].0;
        let performance_tick = ticks;
        let mut sorted_ranges = ranges.clone();
        sorted_ranges.sort_unstable();
        if sorted_ranges.windows(2).any(|pair| pair[0].1 > pair[1].0) { return Err(INVALID); }
        let mut segments = Vec::with_capacity(ranges.len());
        for (start, end) in ranges {
            if timeline_end.is_some_and(|limit| end > limit) { return Err(INVALID); }
            let duration = end - start;
            if duration > MAX_SAFE_COUNT - ticks { return Err(INVALID); }
            segments.push(OstfpPreparedSegment {
                source_start_tick: start, performance_start_tick: ticks, duration_ticks: duration,
            });
            ticks += duration;
        }
        visit_segments.push(segments);
        result.push(OstfpPreparedVisit { visit_id, source_tick, performance_tick,
            duration_ticks: ticks - performance_tick });
    }
    Ok(ProjectedVisitRoute { visits: result, visit_segments })
}

fn check_prepared_roster(
    score: &HashMap<String, Json<'_>>, companion: &HashMap<String, Json<'_>>,
) -> Result<(), ByteError> {
    let authority = string(companion, "authorityParticipantId")?;
    if !valid_identifier(&authority) || !valid_identifier(&string(companion, "sessionId")?) {
        return Err(INVALID);
    }
    let Some(participants) = companion.get("participants") else { return Ok(()) };
    let Json::Array(participants) = participants else { return Err(INVALID) };
    let Some(Json::Array(tracks)) = score.get("tracks") else { return Err(INVALID) };
    let mut track_ids = std::collections::HashSet::new();
    for track in tracks {
        if !track_ids.insert(string(object(track)?, "id")?) {
            return Err(INVALID);
        }
    }
    let mut ids = std::collections::HashSet::new();
    for participant in participants {
        let participant = object(participant)?;
        let id = string(participant, "participantId")?;
        if participant.len() != 3 || !valid_identifier(&id) || !ids.insert(id) ||
            !matches!(string(participant, "kind")?.as_str(), "human" | "softwareAgent" | "physicalRobot")
        {
            return Err(INVALID);
        }
        let Some(Json::Array(assigned)) = participant.get("assignedTrackIds") else { return Err(INVALID) };
        let mut assigned_ids = std::collections::HashSet::new();
        for track in assigned {
            let Json::String(id) = track else { return Err(INVALID) };
            if !valid_identifier(id) || !track_ids.contains(id) || !assigned_ids.insert(id) {
                return Err(INVALID);
            }
        }
    }
    if !ids.contains(&authority) { return Err(INVALID); }
    Ok(())
}

fn unique_record<'a, 'b>(
    values: Option<&'a Json<'b>>, id: &str,
) -> Result<&'a HashMap<String, Json<'b>>, ByteError> {
    let Some(Json::Array(values)) = values else { return Err(INVALID) };
    let mut found = None;
    for value in values {
        let row = object(value)?;
        if string(row, "id")? == id && found.replace(row).is_some() {
            return Err(INVALID);
        }
    }
    found.ok_or(INVALID)
}

pub(crate) fn check_source_declaration<'a>(
    bytes: &[u8],
    profile: Option<&CompanionMetadata>,
    score_version: &str,
    binding: &OstfpResourceBinding,
    resource_ids: Vec<&str>,
    include_dependencies: bool,
    mut resolve: impl FnMut(&str) -> Result<(&'a AssetMetadata, &'a OstfpMemberDeclaration), ByteError>,
) -> Result<(), ByteError> {
    let value = parse(bytes)?;
    let root = object(&value)?;
    let kind = binding.resource_kind.as_str();
    let (field, type_field, allowed): (_, _, &[_]) = match profile {
        None if kind == "coreResource" => {
            if string(root, "format")? != "OSTF" || string(root, "version")? != score_version {
                return Err(INVALID);
            }
            ("resources", "kind", &["audio", "midi", "text", "other"])
        }
        Some(profile) => {
            let (expected_kind, family, current, candidate, field, type_field, allowed): (_, _, _, _, _, _, &[_]) =
                match profile.role.as_str() {
                    "productionSession" => ("productionAsset", "OSTF-Production-Session", "0.7.0", "0.8.0",
                        "assets", "purpose", &["pluginState", "renderedAudio", "other", "audioSource"]),
                    "dsp" => ("dspResource", "OSTF-Portable-DSP", "1.0.0", "1.1.0",
                        "resources", "kind", &["coefficients", "state", "evidence", "other"]),
                    "expression" => ("expressionResource", "OSTF-Musical-Expression", "1.0.0", "1.1.0",
                        "resources", "kind", &["vocabulary", "calibration", "mapping", "evidence", "other"]),
                    "generation" if score_version == "5.4.0" =>
                        ("generationResource", "OSTF-Generative-Music", "1.1.0", "",
                            "resources", "kind", &["snapshot-project", "engine-state", "parameters", "evidence", "other"]),
                    "reproducibility" if score_version == "5.4.0" =>
                        ("reproducibilityResource", "OSTF-Reproducibility", "1.0.0", "",
                            "resources", "kind", &["source", "reference", "output", "recipe", "state",
                                "environment", "evidence", "document", "other"]),
                    _ => return Err(ByteError::UnsupportedFormat),
                };
            let version = if score_version == "5.4.0" { current } else { candidate };
            if kind != expected_kind || profile.family != family || profile.version != version ||
                string(root, "profile")? != family || string(root, "profileVersion")? != version
            {
                return Err(INVALID);
            }
            (field, type_field, allowed)
        }
        None => return Err(INVALID),
    };
    let Some(Json::Array(rows)) = root.get(field) else { return Err(INVALID) };
    let mut index = std::collections::HashMap::new();
    for row in rows {
        let row = object(row)?;
        let id = string(row, "id")?;
        if id.is_empty() || index.insert(id, row).is_some() {
            return Err(INVALID);
        }
    }
    if kind == "reproducibilityResource" {
        check_resource_dependencies(rows)?;
    }
    let mut pending = Vec::new();
    pending.extend(resource_ids);
    let mut seen = std::collections::HashSet::new();
    while let Some(id) = pending.pop() {
        if !seen.insert(id) { continue; }
        let row = *index.get(id).ok_or(INVALID)?;
        let (asset, declaration) = resolve(id)?;
        if string(row, "uri")?.is_empty() || !allowed.contains(&string(row, type_field)?.as_str())
            || (!matches!(kind, "coreResource") && !row.contains_key("sha256"))
            || (profile.is_some() && kind != "productionAsset"
                && (!row.contains_key("mediaType") || !row.contains_key("byteLength")))
            || (row.contains_key("sha256") && digest(&string(row, "sha256")?)? != declaration.sha256)
            || (row.contains_key("mediaType") && string(row, "mediaType")? != asset.media_type)
            || (row.contains_key("purpose") && string(row, "purpose")? != asset.purpose)
            || (row.contains_key("byteLength") && Some(byte_length(row, "byteLength")?) != declaration.byte_length)
        {
            return Err(INVALID);
        }
        if include_dependencies {
            if let Some(Json::Array(dependencies)) = row.get("dependencies") {
                for dependency in dependencies.iter().rev() {
                    let Json::String(target) = dependency else { return Err(INVALID) };
                    pending.push(target.as_str());
                }
            }
        }
    }
    Ok(())
}

fn check_resource_dependencies(rows: &[Json]) -> Result<(), ByteError> {
    let mut indices = std::collections::HashMap::new();
    for (index, row) in rows.iter().enumerate() {
        indices.insert(string(object(row)?, "id")?, index);
    }
    let mut dependents = vec![Vec::new(); rows.len()];
    let mut remaining = vec![0; rows.len()];
    for (index, row) in rows.iter().enumerate() {
        let Some(dependencies) = object(row)?.get("dependencies") else { continue };
        let Json::Array(dependencies) = dependencies else { return Err(INVALID) };
        let mut seen = std::collections::HashSet::new();
        for dependency in dependencies {
            let Json::String(id) = dependency else { return Err(INVALID) };
            let &target = indices.get(id).ok_or(INVALID)?;
            if !seen.insert(target) {
                return Err(INVALID);
            }
            dependents[target].push(index);
            remaining[index] += 1;
        }
    }
    let mut ready: Vec<_> = (0..rows.len()).filter(|&index| remaining[index] == 0).collect();
    let mut visited = 0;
    while let Some(index) = ready.pop() {
        visited += 1;
        for &dependent in &dependents[index] {
            remaining[dependent] -= 1;
            if remaining[dependent] == 0 {
                ready.push(dependent);
            }
        }
    }
    if visited != rows.len() { return Err(INVALID); }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn validates_external_declarations_without_changing_local_projection() {
        let pin = "0".repeat(64);
        let asset = r#"{"id":"remote","uri":"https://example.invalid/asset","purpose":"preset","onMissing":"warn","authorizationRequired":true}"#;
        let manifest = |external: &str| format!(r#"{{
            "packageFormat":"OSTFP","packageVersion":"2.0.0",
            "score":{{"format":"OSTF","version":"6.0.0","path":"score.ostf","sha256":"{pin}"}},
            "documents":[],"assets":[],"externalAssets":{external}
        }}"#);
        let good = manifest(&format!("[{asset}]"));
        let (local, external) = decode_external_assets(good.as_bytes()).unwrap();
        assert_eq!(local, decode_ostfp_manifest_json(good.as_bytes()).unwrap());
        assert_eq!(external.len(), 1);
        assert_eq!(external[0].id, "remote");
        assert_eq!(external[0].sha256, None);
        assert!(!external[0].required);
        for bad in [
            format!("[{asset},{asset}]"),
            format!("[{}]", asset.replace("https://", "file:///")),
            format!("[{}]", asset.replace("true", "false")),
            format!("[{},{}]", asset, asset.replace("remote", "other").replace(r#""purpose":"preset""#, r#""sha256":"bad","purpose":"preset""#)),
        ] {
            let bytes = manifest(&bad);
            assert!(matches!(decode_external_assets(bytes.as_bytes()), Err(INVALID)));
            assert_eq!(decode_ostfp_manifest_json(bytes.as_bytes()).unwrap(), local);
        }
    }

    #[test]
    fn compares_evidence_numbers_without_float_rounding() {
        for (left, right, expected) in [
            ("1", "1.0", true),
            ("-0", "0e999999999999999999999999", true),
            ("0.00120", "12e-4", true),
            ("9007199254740992", "9007199254740993", false),
            ("1e999", "2e999", false),
            ("-1", "1.0", false),
            ("1", "true", false),
            (r#"{"a":[1,2],"b":null}"#, r#"{"b":null,"a":[1e0,2.00]}"#, true),
            ("[1,2]", "[2,1]", false),
        ] {
            assert_eq!(equal_json(&parse(left.as_bytes()).unwrap(), &parse(right.as_bytes()).unwrap()),
                expected, "{left} vs {right}");
        }
    }

    #[test]
    fn checks_prepared_snapshot_score_and_visit_reference() {
        let metadata = CompanionMetadata {
            path: "session.json".into(), role: "distributedSession".into(),
            family: "OSTF-Prepared-Distributed-Session".into(), version: "0.1.0".into(),
        };
        let direct = r#"{"id":"v","ordinal":0,"sourceRange":{"start":0,"duration":20}}"#;
        let section = r#"{"id":"w","ordinal":1e0,"sourceSectionIds":["b","a"]}"#;
        let valid_route = format!("{section},{direct}");
        for (visits, reference, revision, length_delta, timeline_end, expected) in [
            (valid_route.as_str(), "v", "rev", 0, "30", Ok(())),
            (r#"{"id":"v","ordinal":0,"sourceRange":{"start":29,"duration":2}}"#, "v", "rev", 0, "30", Err(INVALID)),
            (direct, "v", "rev", 0, "null", Err(INVALID)),
            (direct, "missing", "rev", 0, "30", Err(INVALID)),
            (direct, "v", "stale", 0, "30", Err(INVALID)),
            (direct, "v", "rev", 1, "30", Err(INVALID)),
            (r#"{"id":"v","ordinal":1,"sourceSectionIds":["a"]}"#, "v", "rev", 0, "30", Err(INVALID)),
            (r#"{"id":"v","ordinal":0,"sourceSectionIds":["a","overlap"]}"#, "v", "rev", 0, "30", Err(INVALID)),
            (r#"{"id":"v","ordinal":0,"sourceSectionIds":["missing"]}"#, "v", "rev", 0, "30", Err(INVALID)),
            (r#"{"id":"v","ordinal":0,"sourceRange":{"start":0,"duration":9007199254740991}},{"id":"w","ordinal":1,"sourceSectionIds":["a"]}"#,
                "v", "rev", 0, "9007199254740991", Err(INVALID)),
        ] {
            let score = format!(r#"{{"format":"OSTF","version":"6.0.0","document":{{"id":"s","revisionId":"rev"}},
                "timeline":{{"duration":{timeline_end},"sections":[{{"id":"a","start":0,"duration":20}},{{"id":"b","start":20,"duration":10}},
                    {{"id":"overlap","start":19,"duration":10}}]}},
                "performancePlans":[{{"id":"p","mode":"orderedFinite","visits":[{visits}]}}]}}"#);
            let digest: String = crate::sha256(score.as_bytes()).unwrap().iter()
                .map(|byte| format!("{byte:02x}")).collect();
            let length = score.len() + length_delta;
            let session = format!(r#"{{"profile":"OSTF-Prepared-Distributed-Session","profileVersion":"0.1.0",
                "score":{{"byteLength":{length},"sha256":"{digest}"}},"recordType":"snapshot","sessionStatus":"prepared",
                "stateRevision":0,"sessionId":"session","authorityParticipantId":"host",
                "documentId":"s","revisionId":"{revision}","performancePlanId":"p","visitId":"{reference}"}}"#);
            let actual = check_candidate_score_pins(score.as_bytes(), &[(&metadata, session.as_bytes())]);
            assert_eq!(actual.as_ref().map(|_| ()).map_err(|error| *error), expected);
            if let Ok(Some(details)) = actual {
                let route = details.route;
                assert_eq!(route.anchor_index, 0);
                assert_eq!(route.visits[1], OstfpPreparedVisit {
                    visit_id: "w".into(), source_tick: 20, performance_tick: 20, duration_ticks: 30,
                });
            }
        }
    }

    #[test]
    fn checks_prepared_roster_assignments_and_authority() {
        let score = parse(br#"{"tracks":[{"id":"t"}]}"#).unwrap();
        for (authority, assignments, expected) in [
            ("host", r#"["t"]"#, Ok(())),
            ("guest", r#"["t"]"#, Err(INVALID)),
            ("host", r#"["missing"]"#, Err(INVALID)),
            ("host", r#"["t","t"]"#, Err(INVALID)),
        ] {
            let value = format!(r#"{{"sessionId":"session","authorityParticipantId":"{authority}",
                "participants":[{{"participantId":"host","kind":"human","assignedTrackIds":{assignments}}}]}}"#);
            let session = parse(value.as_bytes()).unwrap();
            assert_eq!(check_prepared_roster(object(&score).unwrap(), object(&session).unwrap()), expected);
        }
    }

    #[test]
    fn checks_production_pin_against_complete_bytes_independent_of_order() {
        let score = br#"{"format":"OSTF","version":"6.0.0","document":{"id":"s","revisionId":"r"}}"#;
        let hex_digest = |bytes: &[u8]| crate::sha256(bytes).unwrap().iter()
            .map(|byte| format!("{byte:02x}")).collect::<String>();
        let score_hash = hex_digest(score);
        let production = format!(r#"{{"profile":"OSTF-Production-Session","profileVersion":"0.8.0","score":{{"formatVersion":"6.0.0","sha256":"{score_hash}"}}}}"#);
        let production_hash = hex_digest(production.as_bytes());
        let expression = format!(r#"{{"profile":"OSTF-Musical-Expression","profileVersion":"1.1.0","score":{{"formatVersion":"6.0.0","sha256":"{score_hash}","documentId":"s","revisionId":"r"}},"productionSha256":"{production_hash}"}}"#);
        let metadata = |role: &str, family: &str, version: &str| CompanionMetadata {
            path: format!("{role}.json"), role: role.into(), family: family.into(), version: version.into(),
        };
        let expression_metadata = metadata("expression", "OSTF-Musical-Expression", "1.1.0");
        let production_metadata = metadata("productionSession", "OSTF-Production-Session", "0.8.0");
        for incompatible_expression in [
            expression.replace(r#""profileVersion":"1.1.0""#, r#""profileVersion":"1.0.0""#),
            expression.replace(r#""formatVersion":"6.0.0""#, r#""formatVersion":"5.4.0""#),
            expression.replace(r#""documentId":"s""#, r#""documentId":"different-song""#),
            expression.replace(r#""revisionId":"r""#, r#""revisionId":"older-revision""#),
        ] {
            assert_eq!(
                check_candidate_score_pins(score, &[
                    (&expression_metadata, incompatible_expression.as_bytes()),
                    (&production_metadata, production.as_bytes()),
                ]),
                Err(INVALID),
            );
        }
        let expression = (&expression_metadata, expression.as_bytes());
        assert_eq!(check_candidate_score_pins(score, &[expression, (&production_metadata, production.as_bytes())]), Ok(None));
        assert_eq!(check_candidate_score_pins(score, &[expression]), Err(INVALID));
        let changed = production + "\n";
        assert_eq!(check_candidate_score_pins(score, &[expression, (&production_metadata, changed.as_bytes())]), Err(INVALID));
    }

    #[test]
    fn checks_candidate_companion_and_binding_matrix() {
        let digest = "0".repeat(64);
        let expression = format!(r#"{{"id":"expr","path":"expression.json","role":"expression","family":"OSTF-Musical-Expression","version":"1.1.0","sha256":"{digest}"}}"#);
        let manifest = |documents: &str, kind: &str| format!(r#"{{
            "packageFormat":"OSTFP","packageVersion":"2.0.0",
            "score":{{"format":"OSTF","version":"6.0.0","path":"score.ostf","sha256":"{digest}"}},
            "documents":[{documents}],"assets":[],
            "bindings":[{{"documentPath":"expression.json","resourceKind":"{kind}","resourceId":"r","assetId":"a"}}]
        }}"#);
        assert!(decode_bindings(manifest(&expression, "expressionResource").as_bytes()).is_ok());
        let other = expression.replace("expression.json", "other.json").replace("\"expr\"", "\"other\"");
        for (documents, kind) in [
            (format!("{expression},{other}"), "expressionResource"),
            (expression.replace("1.1.0", "1.0.0"), "expressionResource"),
            (expression.replace("OSTF-Musical-Expression", "OSTF-Portable-DSP"), "expressionResource"),
            (expression.replace("\"expr\"", "\"bad id\""), "expressionResource"),
            (expression, "dspResource"),
        ] {
            assert!(matches!(decode_bindings(manifest(&documents, kind).as_bytes()), Err(INVALID)));
        }
    }

    #[test]
    fn rejects_invalid_json_and_duplicate_keys() {
        for value in [
            r#"{"x":1,"\u0078":2}"#,
            r#"{"x":{"y":1,"y":2}}"#,
            r#"{"x":"\uD800"}"#,
            r#"{"x":01}"#,
            r#"{"x":1e}"#,
            r#"{"x":true,}"#,
            "/* comment */ {}",
        ] {
            assert!(matches!(Parser(value.chars()).value(0), Err(ByteError::InvalidManifest)));
        }
        assert_eq!(decode_ostfp_manifest_json(b"{\"x\":\"\xff\"}"), Err(INVALID));
        let deep = "[".repeat(65) + "0" + &"]".repeat(65);
        assert_eq!(decode_ostfp_manifest_json(deep.as_bytes()), Err(ByteError::ResourceLimit));
    }

    #[test]
    fn decodes_surrogate_pairs_and_rejects_trailing_values() {
        let manifest = concat!(
            r#"{"packageFormat":"OSTFP","packageVersion":"2.0.0","score":{"format":"OSTF","version":"6.0.0","path":"\uD834\uDD1E.ostf","#,
            r#""sha256":"0000000000000000000000000000000000000000000000000000000000000000"},"documents":[],"assets":[]}"#,
        );
        let decoded = decode_ostfp_manifest_json(manifest.as_bytes()).unwrap();
        assert_eq!(decoded.score.path, "\u{1d11e}.ostf");
        assert_eq!(decode_ostfp_manifest_json((manifest.to_owned() + " {}").as_bytes()), Err(INVALID));
    }
}
