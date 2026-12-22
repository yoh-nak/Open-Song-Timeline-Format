// SPDX-License-Identifier: MIT
#![deny(unsafe_op_in_unsafe_fn)]

use ostf_sdk_development::{inspect_score_overview, ByteSequence};
use std::{mem, panic, ptr, slice};

const MAX_SCORE_BYTES: u64 = 2_000_000;
const OK: i32 = 0;
const BUFFER_TOO_SMALL: i32 = 1;
const INVALID_ARGUMENT: i32 = 2;
const RESOURCE_LIMIT: i32 = 3;
const SCORE_REJECTED: i32 = 4;
const INTERNAL_ERROR: i32 = 5;

#[no_mangle]
pub extern "C" fn ostf_rust_score_abi_version() -> u32 {
    1
}

fn span(pointer: usize, length: u64) -> Option<std::ops::Range<usize>> {
    let length = usize::try_from(length).ok()?;
    if length > isize::MAX as usize || (pointer == 0 && length != 0) {
        return None;
    }
    Some(pointer..pointer.checked_add(length)?)
}

fn overlaps(a: &std::ops::Range<usize>, b: &std::ops::Range<usize>) -> bool {
    !a.is_empty() && !b.is_empty() && a.start < b.end && b.start < a.end
}

/// Read the title from a bounded standalone Core score.
///
/// # Safety
/// The caller provides valid initialized input and valid writable output spans.
/// The length pointer must be aligned and writable for one u64. Keep the input
/// unchanged during the call, and keep all storage live for its duration.
#[no_mangle]
pub unsafe extern "C" fn ostf_rust_score_title_v1(
    source: *const u8, source_size: u64, max_source_bytes: u64,
    output: *mut u8, capacity: u64, required: *mut u64,
) -> i32 {
    if max_source_bytes > MAX_SCORE_BYTES {
        return INVALID_ARGUMENT;
    }
    if source_size > max_source_bytes {
        return RESOURCE_LIMIT;
    }
    if required.is_null() || required.align_offset(mem::align_of::<u64>()) != 0 {
        return INVALID_ARGUMENT;
    }
    let (Some(input), Some(destination), Some(length)) = (
        span(source as usize, source_size), span(output as usize, capacity),
        span(required as usize, mem::size_of::<u64>() as u64),
    ) else {
        return INVALID_ARGUMENT;
    };
    if overlaps(&input, &destination) || overlaps(&input, &length) || overlaps(&destination, &length) {
        return INVALID_ARGUMENT;
    }
    let bytes = if source_size == 0 { &[] } else {
        // The caller supplies a live input span. Zero length uses the empty slice above.
        unsafe { slice::from_raw_parts(source, source_size as usize) }
    };
    match panic::catch_unwind(|| {
        let score = ByteSequence::capture(bytes, max_source_bytes)?;
        inspect_score_overview(&score).map(|overview| overview.title)
    }) {
        Ok(Ok(title)) => {
            let bytes = title.as_bytes();
            // The checked writable length slot is disjoint from both byte spans.
            unsafe { required.write(bytes.len() as u64) };
            if capacity < bytes.len() as u64 {
                return BUFFER_TOO_SMALL;
            }
            if !bytes.is_empty() {
                // The output span can hold the full title and cannot alias the source.
                unsafe { ptr::copy_nonoverlapping(bytes.as_ptr(), output, bytes.len()) };
            }
            OK
        }
        Ok(Err(_)) => SCORE_REJECTED,
        Err(_) => INTERNAL_ERROR,
    }
}
