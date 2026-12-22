// SPDX-License-Identifier: MIT
//! Independent consumer. Build once and pass two shared library paths.

#[cfg(target_os = "windows")]
#[path = "../../../examples/sdk/package-c-rust/windows_dll.rs"]
mod loader;
#[cfg(any(target_os = "linux", target_os = "macos"))]
#[path = "posix_library.rs"]
mod loader;

use std::{env, error::Error, fs, mem, path::Path, ptr};
use loader::Library;

type AbiVersion = unsafe extern "C" fn() -> u32;
type Title = unsafe extern "C" fn(*const u8, u64, u64, *mut u8, u64, *mut u64) -> i32;

fn check(library: &Path, score: &[u8], title: &[u8]) -> Result<(), Box<dyn Error>> {
    let dll = Library::load(library)?;
    // The DLL supplies the two signatures published in ostf_rust_score.h.
    let version: AbiVersion = unsafe { mem::transmute(dll.symbol(c"ostf_rust_score_abi_version")?) };
    assert_eq!(unsafe { version() }, 1);
    let read: Title = unsafe { mem::transmute(dll.symbol(c"ostf_rust_score_title_v1")?) };
    let mut required = 999;
    let source_size = score.len() as u64;
    // All spans refer to live caller-owned storage.
    unsafe {
        assert_eq!(read(score.as_ptr(), source_size, source_size, ptr::null_mut(), 0, &mut required), 1);
        assert_eq!(required, title.len() as u64);

        let mut output = vec![b'!'; title.len() + 1];
        assert_eq!(read(score.as_ptr(), source_size, source_size, output.as_mut_ptr(),
                        required - 1, &mut required), 1);
        assert!(output.iter().all(|byte| *byte == b'!'));
        assert_eq!(required, title.len() as u64);
        assert_eq!(read(score.as_ptr(), source_size, source_size, output.as_mut_ptr(),
                        required, &mut required), 0);
        assert_eq!(&output[..title.len()], title);
        assert_eq!(output[title.len()], b'!');

        let snapshot = output.clone();
        required = 999;
        assert_eq!(read(b"{".as_ptr(), 1, 1, output.as_mut_ptr(), 1, &mut required), 4);
        assert_eq!(read(score.as_ptr(), source_size, source_size - 1,
                        output.as_mut_ptr(), 1, &mut required), 3);
        assert_eq!(read(ptr::null(), 1, 1, output.as_mut_ptr(), 1, &mut required), 2);
        assert_eq!(required, 999);
        assert_eq!(output, snapshot);

        let mut aliased = score.to_vec();
        assert_eq!(read(aliased.as_ptr(), source_size, source_size, aliased.as_mut_ptr(),
                        source_size, &mut required), 2);
        assert_eq!(required, 999);
        assert_eq!(aliased, score);
    }
    Ok(())
}

fn main() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = env::args_os().skip(1).collect();
    let [score, title, baseline, update] = args.as_slice() else {
        return Err("usage: check SCORE TITLE_FILE BASELINE_LIBRARY UPDATE_LIBRARY".into());
    };
    assert_ne!(fs::read(baseline)?, fs::read(update)?, "build two distinct shared libraries");
    let score = fs::read(score)?;
    let title = fs::read(title)?;
    assert!(!title.is_empty());
    for path in [baseline, update] {
        check(Path::new(path), &score, &title)?;
        println!("Passed with {}", Path::new(path).display());
    }
    Ok(())
}
