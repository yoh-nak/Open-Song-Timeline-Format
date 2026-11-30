use std::error::Error;
use std::fs::File;
use std::io::Read;

use ostf_sdk_development::{inspect_score_overview, ByteSequence};

fn main() -> Result<(), Box<dyn Error>> {
    let path = std::env::args_os().nth(1).ok_or("Pass a .ostf score path")?;
    // Read one extra byte so an oversized score is rejected instead of truncated.
    const LIMIT: u64 = 8 * 1024 * 1024;
    let mut bytes = Vec::new();
    File::open(path)?.take(LIMIT + 1).read_to_end(&mut bytes)?;
    let score = inspect_score_overview(&ByteSequence::capture(&bytes, LIMIT)?)?;

    println!("{}", score.title);
    for track in &score.tracks {
        println!("  {}", track.name);
    }
    Ok(())
}
