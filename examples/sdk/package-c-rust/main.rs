// SPDX-License-Identifier: MIT
//! Windows x64 example for the OSTFP Package C ABI 1.

use std::env;
use std::error::Error;
use std::ffi::{c_char, c_void};
use std::fs::File;
use std::io::{self, Read, Write};
use std::os::windows::ffi::OsStrExt;
use std::path::Path;
use std::ptr;

const ABI_VERSION: u32 = 1;
const OK: i32 = 0;
const BUFFER_TOO_SMALL: i32 = 1;
const STALE_ARTIFACT: i32 = 10;
const MAX_ARCHIVE_BYTES: u64 = 2_000_000;
const MAX_ASSET_BYTES: u64 = 1_000_000;
const MAX_ASSETS: usize = 32;
const MAX_REPORT_BYTES: u64 = 1_000_000;

#[repr(C)]
struct Limits {
    max_archive_bytes: u64,
    max_expanded_bytes: u64,
    max_members: u64,
    max_manifest_bytes: u64,
    max_member_bytes: u64,
    max_supplied_bytes: u64,
    max_supplied_assets: u64,
}

#[repr(C)]
struct Asset {
    id: *const c_char,
    id_size: u64,
    bytes: *const u8,
    size: u64,
}

const _: () = assert!(std::mem::size_of::<Limits>() == 56);
const _: () = assert!(std::mem::size_of::<Asset>() == 32);

type Symbol = unsafe extern "system" fn() -> isize;
type AbiVersion = unsafe extern "C" fn() -> u32;
type CheckArchive = unsafe extern "C" fn(*const u8, u64, u64, *const c_char, u64) -> i32;
type ReviewedOpening = unsafe extern "C" fn(
    *const u8, u64, *const Asset, u64, *const Limits,
    *const c_char, u64, *mut u8, u64, *mut u64,
) -> i32;

#[link(name = "kernel32")]
extern "system" {
    fn LoadLibraryExW(path: *const u16, file: *mut c_void, flags: u32) -> *mut c_void;
    fn GetProcAddress(module: *mut c_void, name: *const c_char) -> Option<Symbol>;
    fn FreeLibrary(module: *mut c_void) -> i32;
}

struct Library(*mut c_void);

impl Library {
    fn load(path: &Path) -> io::Result<Self> {
        let absolute = path.canonicalize()?;
        let path: Vec<u16> = absolute.as_os_str().encode_wide().chain([0]).collect();
        const LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR: u32 = 0x100;
        const LOAD_LIBRARY_SEARCH_SYSTEM32: u32 = 0x800;
        // The UTF-16 path stays live, and canonicalize supplies an absolute path.
        let module = unsafe {
            LoadLibraryExW(path.as_ptr(), ptr::null_mut(),
                           LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32)
        };
        if module.is_null() {
            return Err(io::Error::last_os_error());
        }
        Ok(Self(module))
    }

    fn symbol(&self, name: &std::ffi::CStr) -> Result<Symbol, Box<dyn Error>> {
        // The module remains loaded for this lookup and while its callers invoke the result.
        unsafe { GetProcAddress(self.0, name.as_ptr()) }.ok_or_else(|| {
            format!("Package C export {} is unavailable: {}", name.to_string_lossy(),
                    io::Error::last_os_error()).into()
        })
    }
}

impl Drop for Library {
    fn drop(&mut self) {
        // The handle is owned by this instance and came from LoadLibraryExW.
        unsafe { FreeLibrary(self.0) };
    }
}

fn read_limited(path: &Path, limit: u64) -> Result<Vec<u8>, Box<dyn Error>> {
    let mut bytes = Vec::new();
    File::open(path)?.take(limit + 1).read_to_end(&mut bytes)?;
    if bytes.len() as u64 > limit {
        return Err("input exceeds the byte limit".into());
    }
    Ok(bytes)
}

fn run() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = env::args_os().skip(1).collect();
    let [dll, archive_path, pin, supplied @ ..] = args.as_slice() else {
        return Err("usage: package-c-rust DLL ARCHIVE SHA256 [ASSET-ID FILE ...]".into());
    };
    let pin = pin.to_str().ok_or("expected a lowercase SHA-256 pin")?;
    if pin.len() != 64 || !pin.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b)) {
        return Err("expected a lowercase SHA-256 pin".into());
    }
    if supplied.len() % 2 != 0 || supplied.len() / 2 > MAX_ASSETS {
        return Err("expected at most 32 asset ID and file pairs".into());
    }

    let library = Library::load(Path::new(dll))?;
    // These names and signatures come from the versioned Package C header.
    let abi: AbiVersion = unsafe { std::mem::transmute(library.symbol(c"ostf_package_c_abi_version")?) };
    let found = unsafe { abi() };
    if found != ABI_VERSION {
        return Err(format!("expected Package C ABI {ABI_VERSION}, found {found}").into());
    }
    let preflight: ReviewedOpening = unsafe {
        std::mem::transmute(library.symbol(c"ostf_package_preflight_reviewed_opening_v1")?)
    };
    let check_archive: CheckArchive = unsafe {
        std::mem::transmute(library.symbol(c"ostf_package_check_archive_sha256_v1")?)
    };
    let archive = read_limited(Path::new(archive_path), MAX_ARCHIVE_BYTES)?;
    let freshness = unsafe {
        check_archive(archive.as_ptr(), archive.len() as u64, MAX_ARCHIVE_BYTES,
                      pin.as_ptr().cast(), pin.len() as u64)
    };
    let supplied = match freshness {
        OK => supplied,
        STALE_ARTIFACT => &[], // Request the refusal report without opening any asset files.
        status => return Err(format!("Package C archive check returned status {status}").into()),
    };
    let mut remaining = MAX_ASSET_BYTES;
    let mut snapshots = Vec::new();
    for pair in supplied.chunks_exact(2) {
        let id = pair[0].to_str().filter(|id| !id.is_empty() && id.len() <= 128 && id.is_ascii())
            .ok_or("expected an ASCII asset ID of 1 to 128 bytes")?;
        let bytes = read_limited(Path::new(&pair[1]), remaining)?;
        remaining -= bytes.len() as u64;
        snapshots.push((id, bytes));
    }
    let assets: Vec<_> = snapshots.iter().map(|(id, bytes)| Asset {
        id: id.as_ptr().cast(),
        id_size: id.len() as u64,
        bytes: bytes.as_ptr(),
        size: bytes.len() as u64,
    }).collect();
    let asset_pointer = if assets.is_empty() { ptr::null() } else { assets.as_ptr() };
    let limits = Limits {
        max_archive_bytes: MAX_ARCHIVE_BYTES,
        max_expanded_bytes: MAX_ARCHIVE_BYTES,
        max_members: 128,
        max_manifest_bytes: 65_536,
        max_member_bytes: MAX_ARCHIVE_BYTES,
        max_supplied_bytes: MAX_ASSET_BYTES,
        max_supplied_assets: MAX_ASSETS as u64,
    };
    let call = |output, capacity, size| {
        // Inputs and loaded DLL stay live across both calls. Output and its size
        // use distinct caller-owned storage and do not alias any input.
        unsafe {
            preflight(archive.as_ptr(), archive.len() as u64, asset_pointer, assets.len() as u64,
                      &limits, pin.as_ptr().cast(), pin.len() as u64, output, capacity, size)
        }
    };
    let mut size = 0;
    let status = call(ptr::null_mut(), 0, &mut size);
    if status != BUFFER_TOO_SMALL || !(1..=MAX_REPORT_BYTES).contains(&size) {
        return Err(format!("Package C report size query returned status {status}, size {size}").into());
    }
    let mut report = vec![0; size as usize];
    let status = call(report.as_mut_ptr(), report.len() as u64, &mut size);
    if status != OK || size != report.len() as u64 {
        return Err(format!("Package C report returned status {status}, size {size}").into());
    }
    io::stdout().lock().write_all(std::str::from_utf8(&report)?.as_bytes())?;
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{error}");
        std::process::exit(1);
    }
}
