use std::error::Error;
use std::ffi::OsStr;
use std::fmt::Write;
use std::fs::File;
use std::io::Read;
use std::process::ExitCode;

use ostf_sdk_development::{inspect_ostfp_stored_zip, preflight_ostfp_external_assets, ByteError};

const ARCHIVE_LIMIT: u64 = 64 * 1024 * 1024;
const MEMBER_LIMIT: u64 = 64 * 1024 * 1024;
const MANIFEST_LIMIT: u64 = 1024 * 1024;

fn read_bytes(path: &OsStr, limit: u64) -> Result<Vec<u8>, Box<dyn Error>> {
    let mut bytes = Vec::new();
    File::open(path)?.take(limit + 1).read_to_end(&mut bytes)?;
    if bytes.len() as u64 > limit {
        return Err(ByteError::ResourceLimit.into());
    }
    Ok(bytes)
}

fn json_string(value: &str) -> String {
    let mut quoted = String::from("\"");
    for character in value.chars() {
        match character {
            '"' => quoted.push_str("\\\""),
            '\\' => quoted.push_str("\\\\"),
            c if c < ' ' => write!(quoted, "\\u{:04x}", u32::from(c)).expect("write to String"),
            c => quoted.push(c),
        }
    }
    quoted.push('"');
    quoted
}

fn run() -> Result<bool, Box<dyn Error>> {
    let args: Vec<_> = std::env::args_os().skip(1).collect();
    let [project, flag, inputs @ ..] = args.as_slice() else {
        return Err("Usage: check_ostfp_external_assets PROJECT.ostfp --external-assets [ID FILE ...]".into());
    };
    if flag != "--external-assets" || inputs.len() % 2 != 0 {
        return Err(ByteError::InvalidArgument.into());
    }
    let bytes = read_bytes(project, ARCHIVE_LIMIT)?;
    let archive = inspect_ostfp_stored_zip(&bytes, ARCHIVE_LIMIT, 1024, 2 * ARCHIVE_LIMIT)?;
    let mut remaining = MEMBER_LIMIT;
    let mut snapshots = Vec::new();
    for pair in inputs.chunks_exact(2) {
        let id = pair[0].to_str().ok_or(ByteError::InvalidArgument)?;
        let bytes = read_bytes(&pair[1], remaining)?;
        remaining -= bytes.len() as u64;
        snapshots.push((id, bytes));
    }
    let supplied: Vec<_> = snapshots.iter().map(|(id, bytes)| (*id, bytes.as_slice())).collect();
    let result = preflight_ostfp_external_assets(&archive, &supplied, MANIFEST_LIMIT, MEMBER_LIMIT, MEMBER_LIMIT)?;
    let digest: String = result.archive_sha256.iter().map(|byte| format!("{byte:02x}")).collect();
    let findings = result.findings.iter().map(|finding| format!(
        "{{\"code\":{},\"targetId\":{},\"pointer\":{},\"cause\":{}}}",
        json_string(finding.error.code()), json_string(&finding.target_id),
        json_string(&finding.pointer), json_string(finding.cause),
    )).collect::<Vec<_>>().join(",");
    let unresolved = result.unresolved_optional_asset_ids.iter().map(|id| json_string(id))
        .collect::<Vec<_>>().join(",");
    println!(
        "{{\"originalIdentity\":{{\"sha256\":\"{digest}\",\"byteLength\":{}}},\"findings\":[{findings}],\"unresolvedOptionalAssetIds\":[{unresolved}]}}",
        result.archive_byte_length,
    );
    Ok(result.findings.is_empty())
}

fn main() -> ExitCode {
    match run() {
        Ok(true) => ExitCode::SUCCESS,
        Ok(false) => ExitCode::FAILURE,
        Err(error) => { eprintln!("{error}"); ExitCode::FAILURE }
    }
}
