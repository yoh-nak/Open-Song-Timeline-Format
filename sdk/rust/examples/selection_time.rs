use std::error::Error;
use std::fs::File;
use std::io::Read;

use ostf_sdk_development::{elapsed_sample_frames, elapsed_score_seconds, inspect_score_overview, ByteSequence};

fn main() -> Result<(), Box<dyn Error>> {
    let mut args = std::env::args_os().skip(1);
    let path = args.next().ok_or("Pass a .ostf file, start tick and end tick")?;
    let parse_tick = |arg: Option<std::ffi::OsString>| -> Result<u64, Box<dyn Error>> {
        Ok(arg.as_deref().and_then(|value| value.to_str()).ok_or("Expected a tick")?.parse()?)
    };
    let start = parse_tick(args.next())?;
    let end = parse_tick(args.next())?;
    let rate = args.next().map(|arg| -> Result<u32, Box<dyn Error>> {
        Ok(arg.to_str().ok_or("Expected a sample rate in Hz")?.parse()?)
    }).transpose()?;
    if args.next().is_some() {
        return Err("Expected a .ostf file, start tick, end tick and optional sample rate".into());
    }
    const LIMIT: u64 = 8 * 1024 * 1024;
    let mut data = Vec::new();
    File::open(path)?.take(LIMIT + 1).read_to_end(&mut data)?;
    let song = ByteSequence::capture(&data, LIMIT)?;
    if let Some(hz) = rate {
        let frames = elapsed_sample_frames(&song, start, end, hz)?;
        println!("{}/{} frames", frames.numerator, frames.denominator);
    } else {
        let score = inspect_score_overview(&song)?;
        println!("{:.6} s", elapsed_score_seconds(&score, start, end)?);
    }
    Ok(())
}
