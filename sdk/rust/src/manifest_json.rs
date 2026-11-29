use std::collections::HashMap;
use std::str::Chars;

use crate::{ByteError, OstfpManifestProjection, OstfpMemberDeclaration, MAX_SAFE_COUNT};
use crate::manifest::OstfpResourceBinding;

const INVALID: ByteError = ByteError::InvalidManifest;

enum Json<'a> {
    Object(HashMap<String, Json<'a>>),
    Array(Vec<Json<'a>>),
    String(String),
    Number(&'a str),
    Literal,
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
            _ if self.prefix("true") || self.prefix("false") || self.prefix("null") => Ok(Json::Literal),
            _ => Err(INVALID),
        }
    }
}

fn object<'a, 'b>(value: &'b Json<'a>) -> Result<&'b HashMap<String, Json<'a>>, ByteError> {
    match value {
        Json::Object(fields) => Ok(fields),
        _ => Err(INVALID),
    }
}

fn string(fields: &HashMap<String, Json<'_>>, key: &str) -> Result<String, ByteError> {
    match fields.get(key) {
        Some(Json::String(value)) => Ok(value.clone()),
        _ => Err(INVALID),
    }
}

fn member(fields: &HashMap<String, Json<'_>>, length: Option<&str>) -> Result<OstfpMemberDeclaration, ByteError> {
    let hex = string(fields, "sha256")?;
    if hex.len() != 64 || !hex.bytes().all(|c| matches!(c, b'0'..=b'9' | b'a'..=b'f')) {
        return Err(INVALID);
    }
    let mut digest = [0; 32];
    for (index, byte) in digest.iter_mut().enumerate() {
        *byte = u8::from_str_radix(&hex[index * 2..index * 2 + 2], 16).map_err(|_| INVALID)?;
    }
    let byte_length = match length {
        None => None,
        Some(key) => match fields.get(key) {
            Some(Json::Number(raw)) => Some(raw.parse::<u64>().ok().filter(|&n| n <= MAX_SAFE_COUNT).ok_or(INVALID)?),
            _ => return Err(INVALID),
        },
    };
    Ok(OstfpMemberDeclaration { path: string(fields, "path")?, sha256: digest, byte_length })
}

fn members(root: &HashMap<String, Json<'_>>, field: &str, length: Option<&str>, optional: bool)
    -> Result<Vec<OstfpMemberDeclaration>, ByteError> {
    match root.get(field) {
        Some(Json::Array(rows)) => rows.iter().map(|row| member(object(row)?, length)).collect(),
        None if optional => Ok(Vec::new()),
        _ => Err(INVALID),
    }
}

fn parse(bytes: &[u8]) -> Result<Json<'_>, ByteError> {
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

type BindingProjection = (OstfpManifestProjection, Vec<String>, Vec<OstfpResourceBinding>);

pub(crate) fn decode_bindings(bytes: &[u8]) -> Result<BindingProjection, ByteError> {
    let value = parse(bytes)?;
    let root = object(&value)?;
    let manifest = project(root)?;
    let Some(Json::Array(assets)) = root.get("assets") else { return Err(INVALID) };
    let ids = assets.iter().map(|asset| string(object(asset)?, "id")).collect::<Result<Vec<_>, _>>()?;
    let Some(Json::Array(rows)) = root.get("bindings") else { return Err(INVALID) };
    let bindings = rows.iter().map(|row| {
        let row = object(row)?;
        Ok(OstfpResourceBinding {
            document_path: string(row, "documentPath")?,
            resource_kind: string(row, "resourceKind")?,
            resource_id: string(row, "resourceId")?,
            asset_id: string(row, "assetId")?,
        })
    }).collect::<Result<_, ByteError>>()?;
    Ok((manifest, ids, bindings))
}

#[cfg(test)]
mod tests {
    use super::*;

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
