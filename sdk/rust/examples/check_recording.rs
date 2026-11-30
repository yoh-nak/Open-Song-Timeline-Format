use std::error::Error;
use std::ffi::OsStr;
use std::fs::File;
use std::io::Read;
use std::process::ExitCode;

use ostf_sdk_development::{inspect_supplied_core_resource, ByteError, ByteSequence};

fn snapshot(path: &OsStr, limit: u64) -> Result<ByteSequence, Box<dyn Error>> {
    let mut data = Vec::new();
    File::open(path)?.take(limit + 1).read_to_end(&mut data)?;
    Ok(ByteSequence::capture(&data, limit)?)
}

fn limit(value: &OsStr) -> Result<u64, ByteError> {
    value.to_str().and_then(|s| s.parse::<u64>().ok())
        .filter(|&n| n <= 9_007_199_254_740_991).ok_or(ByteError::InvalidArgument)
}

fn hex(bytes: &[u8; 32]) -> String {
    bytes.iter().map(|byte| format!("{byte:02x}")).collect()
}

fn run() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = std::env::args_os().skip(1).collect();
    let (score_limit, resource_limit) = match args.as_slice() {
        [_, _, _] => (8 * 1024 * 1024, 64 * 1024 * 1024),
        [_, _, _, score, resource] => (limit(score)?, limit(resource)?),
        _ => return Err("Usage: check_recording SCORE RESOURCE_ID SELECTED_FILE [MAX_SCORE_BYTES MAX_FILE_BYTES]".into()),
    };
    let score = snapshot(&args[0], score_limit)?;
    let id = args[1].to_str().ok_or(ByteError::InvalidArgument)?;
    let selected = snapshot(&args[2], resource_limit)?;
    let result = inspect_supplied_core_resource(&score, id, &selected)?;
    println!("Resource: {:?} ({})", result.resource_id, result.kind);
    println!("Saved URI: {:?}", result.uri);
    match result.declared_sha256 {
        Some(digest) => println!("Matched saved SHA-256: {}", hex(&digest)),
        None => println!("No saved SHA-256"),
    }
    println!("Selected file: {} bytes, {}", result.resource_byte_length, hex(&result.resource_sha256));
    println!("Score: {} bytes, {}", result.score_byte_length, hex(&result.score_sha256));
    Ok(())
}

fn main() -> ExitCode {
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => { eprintln!("{error}"); ExitCode::FAILURE }
    }
}
