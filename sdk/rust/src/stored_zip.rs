use std::collections::HashSet;
use std::ops::Range;

use crate::ostfp::{local_u16 as u16_at, local_u32 as u32_at, LOCAL_HEADER};
use crate::{inspect_ostfp_prefix, require_count, ByteError, ByteSequence};

const INVALID: ByteError = ByteError::InvalidPackageHeader;
const UNSUPPORTED: ByteError = ByteError::UnsupportedFormat;

#[derive(Debug, Eq, PartialEq)]
pub struct OstfpStoredMember {
    path: String,
    data: Range<usize>,
}

impl OstfpStoredMember {
    pub fn path(&self) -> &str {
        &self.path
    }

    pub fn byte_length(&self) -> u64 {
        self.data.len() as u64
    }
}

#[derive(Debug, Eq, PartialEq)]
pub struct OstfpStoredZipInspection {
    original: ByteSequence,
    members: Vec<OstfpStoredMember>,
}

impl OstfpStoredZipInspection {
    pub fn original(&self) -> &ByteSequence {
        &self.original
    }

    pub fn members(&self) -> &[OstfpStoredMember] {
        &self.members
    }

    pub fn read_member(&self, path: &str, max_byte_length: u64) -> Result<Option<&[u8]>, ByteError> {
        require_count(max_byte_length)?;
        let Some(member) = self.members.iter().find(|member| member.path == path) else {
            return Ok(None);
        };
        if member.byte_length() > max_byte_length {
            return Err(ByteError::ResourceLimit);
        }
        Ok(Some(&self.original.as_bytes()[member.data.clone()]))
    }
}

fn end_record(bytes: &[u8]) -> Result<usize, ByteError> {
    let last = bytes.len().checked_sub(22).ok_or(INVALID)?;
    (last.saturating_sub(65535)..=last)
        .rev()
        .find(|&at| u32_at(bytes, at) == 0x0605_4b50 && usize::from(u16_at(bytes, at + 20)) == last - at)
        .ok_or(INVALID)
}

const fn crc_table() -> [u32; 256] {
    let mut table = [0; 256];
    let mut index = 0;
    while index < table.len() {
        let mut value = index as u32;
        let mut bit = 0;
        while bit < 8 {
            value = if value & 1 == 0 { value >> 1 } else { (value >> 1) ^ 0xedb8_8320 };
            bit += 1;
        }
        table[index] = value;
        index += 1;
    }
    table
}

fn crc32(bytes: &[u8]) -> u32 {
    const TABLE: [u32; 256] = crc_table();
    !bytes.iter().fold(u32::MAX, |crc, byte| {
        (crc >> 8) ^ TABLE[((crc as u8) ^ byte) as usize]
    })
}

fn ascii_path(name: &[u8]) -> Result<&str, ByteError> {
    let path = std::str::from_utf8(name).map_err(|_| UNSUPPORTED)?;
    if path.len() > 4096 || path.split('/').any(|part| {
        part.is_empty() || part.ends_with('.') || !part.bytes().all(|byte| {
            byte.is_ascii_alphanumeric() || matches!(byte, b'-' | b'_' | b'.')
        })
    }) {
        return Err(UNSUPPORTED);
    }
    Ok(path)
}

fn verify_descriptor(bytes: &[u8], crc: u32, packed: u32, size: u32) -> Result<(), ByteError> {
    let fields = match bytes.len() {
        12 => bytes,
        16 if u32_at(bytes, 0) == 0x0807_4b50 => &bytes[4..],
        _ => return Err(INVALID),
    };
    if u32_at(fields, 0) != crc || u32_at(fields, 4) != packed || u32_at(fields, 8) != size {
        return Err(INVALID);
    }
    Ok(())
}

/// Inspect a single-disk ZIP32 OSTFP with stored, ordinary ASCII file members.
pub fn inspect_ostfp_stored_zip(
    source: &[u8],
    max_archive_bytes: u64,
    max_members: u64,
    max_expanded_bytes: u64,
) -> Result<OstfpStoredZipInspection, ByteError> {
    require_count(max_members)?;
    require_count(max_expanded_bytes)?;
    let original = inspect_ostfp_prefix(source, max_archive_bytes)?.original;
    let bytes = original.as_bytes();
    let tail = end_record(bytes)?;
    let count = usize::from(u16_at(bytes, tail + 10));
    let central_size = u32_at(bytes, tail + 12);
    let central = u32_at(bytes, tail + 16);
    if u16_at(bytes, tail + 4) != 0 || u16_at(bytes, tail + 6) != 0
        || count == 65535 || central_size == u32::MAX || central == u32::MAX
    {
        return Err(UNSUPPORTED);
    }
    if count as u64 > max_members {
        return Err(ByteError::ResourceLimit);
    }
    let central = central as usize;
    if count < 2 || usize::from(u16_at(bytes, tail + 8)) != count
        || central > tail || central_size as usize != tail - central || count > (tail - central) / 46
    {
        return Err(INVALID);
    }
    let mut entries = Vec::with_capacity(count);
    let mut cursor = central;
    for _ in 0..count {
        if tail - cursor < 46 || u32_at(bytes, cursor) != 0x0201_4b50 {
            return Err(INVALID);
        }
        let length = 46 + usize::from(u16_at(bytes, cursor + 28))
            + usize::from(u16_at(bytes, cursor + 30)) + usize::from(u16_at(bytes, cursor + 32));
        if length > tail - cursor {
            return Err(INVALID);
        }
        entries.push((u32_at(bytes, cursor + 42), cursor));
        cursor += length;
    }
    if cursor != tail {
        return Err(INVALID);
    }
    entries.sort_unstable();
    let mut names = HashSet::with_capacity(count);
    let mut members = Vec::with_capacity(count);
    let mut local = 0;
    let mut expanded = 0;
    for (index, &(offset, entry)) in entries.iter().enumerate() {
        let flags = u16_at(bytes, entry + 8);
        let descriptor = flags & 8 != 0;
        let packed = u32_at(bytes, entry + 20);
        let size = u32_at(bytes, entry + 24);
        let attributes = u32_at(bytes, entry + 38);
        if flags & !0x0808 != 0 || u16_at(bytes, entry + 10) != 0
            || u16_at(bytes, entry + 30) != 0 || u16_at(bytes, entry + 34) != 0
            || attributes & 0x10 != 0 || !matches!((attributes >> 16) & 0xf000, 0 | 0x8000)
            || size == u32::MAX || offset == u32::MAX
        {
            return Err(UNSUPPORTED);
        }
        let name_length = usize::from(u16_at(bytes, entry + 28));
        let name = &bytes[entry + 46..entry + 46 + name_length];
        let path = ascii_path(name)?;
        if !names.insert(path.to_ascii_lowercase())
            || (index == 0 && path != "mimetype") || (index == 1 && path != "manifest.json")
            || packed != size || offset as usize != local || central - local < 30 + name_length
        {
            return Err(INVALID);
        }
        expanded += u64::from(size);
        if expanded > max_expanded_bytes {
            return Err(ByteError::ResourceLimit);
        }
        let crc = u32_at(bytes, entry + 16);
        let matches_local = |offset, expected| {
            let value = u32_at(bytes, offset);
            value == expected || (descriptor && value == 0)
        };
        if u32_at(bytes, local) != LOCAL_HEADER || u16_at(bytes, local + 6) != flags
            || u16_at(bytes, local + 8) != 0 || !matches_local(local + 14, crc)
            || !matches_local(local + 18, packed) || !matches_local(local + 22, size)
            || usize::from(u16_at(bytes, local + 26)) != name_length
        {
            return Err(INVALID);
        }
        if u16_at(bytes, local + 28) != 0 {
            return Err(UNSUPPORTED);
        }
        let data = local + 30 + name_length;
        if &bytes[local + 30..data] != name || size as usize > central - data {
            return Err(INVALID);
        }
        let end = data + size as usize;
        let next = entries.get(index + 1).map_or(central, |&(at, _)| at as usize);
        if descriptor {
            if next < end || next > central {
                return Err(INVALID);
            }
            verify_descriptor(&bytes[end..next], crc, packed, size)?;
        } else if end != next {
            return Err(INVALID);
        }
        if crc32(&bytes[data..end]) != crc {
            return Err(INVALID);
        }
        members.push(OstfpStoredMember { path: path.to_owned(), data: data..end });
        local = next;
    }
    if local != central {
        return Err(INVALID);
    }
    Ok(OstfpStoredZipInspection { original, members })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn checks_standard_crc_vector() {
        assert_eq!(crc32(b"123456789"), 0xcbf4_3926);
    }

    #[test]
    fn distinguishes_descriptor_signature_from_crc_by_extent() {
        let fields = [0x50, 0x4b, 0x07, 0x08, 1, 0, 0, 0, 1, 0, 0, 0];
        assert_eq!(verify_descriptor(&fields, 0x0807_4b50, 1, 1), Ok(()));
        assert_eq!(verify_descriptor(&fields, 0x0807_4b50, 2, 1), Err(INVALID));
    }

    #[test]
    #[ignore = "requires OSTF_TEST_DESCRIPTOR_DIR containing generated descriptor fixtures"]
    fn verifies_shared_zip32_descriptor_fixtures() {
        let directory = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_DESCRIPTOR_DIR").unwrap());
        for suffix in ["signed", "unsigned"] {
            let bytes = std::fs::read(directory.join(format!("ostfp-score-binding-descriptor-{suffix}.ostfp"))).unwrap();
            let archive = inspect_ostfp_stored_zip(&bytes, 65536, 16, 65536).unwrap();
            assert_eq!(archive.original().as_bytes(), bytes);
            assert_eq!(archive.read_member("assets/sample.txt", 65536).unwrap().unwrap(), b"score resource");
        }
        let invalid = std::fs::read(directory.join("ostfp-descriptor-wrong-size.ostfp")).unwrap();
        assert_eq!(inspect_ostfp_stored_zip(&invalid, 65536, 16, 65536), Err(INVALID));
    }

    #[test]
    #[ignore = "requires OSTF_TEST_STORED_ZIP pointing to a stored candidate OSTFP"]
    fn verifies_stored_candidate_archive() {
        const LIMIT: u64 = 2_000_000;
        let path = std::env::var_os("OSTF_TEST_STORED_ZIP").unwrap();
        let bytes = std::fs::read(path).unwrap();
        let archive = inspect_ostfp_stored_zip(&bytes, LIMIT, 100, LIMIT).unwrap();
        assert_eq!(archive.original().as_bytes(), bytes);
        assert_eq!(archive.members()[0].path(), "mimetype");
        let manifest = archive.read_member("manifest.json", LIMIT).unwrap().unwrap();
        assert_eq!(manifest.first(), Some(&b'{'));
        assert_eq!(archive.read_member("manifest.json", 0), Err(ByteError::ResourceLimit));
        assert_eq!(archive.read_member("absent", LIMIT), Ok(None));
        let mut corrupted = bytes.clone();
        corrupted[archive.members()[1].data.start] ^= 1;
        assert_eq!(inspect_ostfp_stored_zip(&corrupted, LIMIT, 100, LIMIT), Err(INVALID));
        assert_eq!(inspect_ostfp_stored_zip(&bytes[..bytes.len() - 1], LIMIT, 100, LIMIT), Err(INVALID));
        assert_eq!(inspect_ostfp_stored_zip(&bytes, LIMIT, 1, LIMIT), Err(ByteError::ResourceLimit));
        assert_eq!(inspect_ostfp_stored_zip(&bytes, LIMIT, 100, 1), Err(ByteError::ResourceLimit));
    }
}
