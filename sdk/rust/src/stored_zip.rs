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
    inflated: Option<Vec<u8>>,
}

impl OstfpStoredMember {
    pub fn path(&self) -> &str {
        &self.path
    }

    pub fn byte_length(&self) -> u64 {
        self.inflated.as_ref().map_or(self.data.len(), Vec::len) as u64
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
        Ok(Some(self.member_bytes(member)))
    }

    pub(crate) fn member_bytes<'a>(&'a self, member: &'a OstfpStoredMember) -> &'a [u8] {
        member.inflated.as_deref().unwrap_or_else(|| &self.original.as_bytes()[member.data.clone()])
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

fn u64_at(bytes: &[u8], at: usize) -> u64 {
    u64::from(u32_at(bytes, at)) | (u64::from(u32_at(bytes, at + 4)) << 32)
}

struct DirectoryExtent {
    count: u64,
    start: u64,
    size: u64,
    end: usize,
}

fn directory_extent(bytes: &[u8], end: usize, allow_wide: bool) -> Result<DirectoryExtent, ByteError> {
    let on_disk = u64::from(u16_at(bytes, end + 8));
    let basic = DirectoryExtent { count: u64::from(u16_at(bytes, end + 10)),
        start: u64::from(u32_at(bytes, end + 16)), size: u64::from(u32_at(bytes, end + 12)), end };
    if u16_at(bytes, end + 4) != 0 || u16_at(bytes, end + 6) != 0 {
        return Err(UNSUPPORTED);
    }
    let sentinel = on_disk == 65535 || basic.count == 65535
        || basic.start == u64::from(u32::MAX) || basic.size == u64::from(u32::MAX);
    if !sentinel && basic.start + basic.size == end as u64 && on_disk == basic.count {
        return Ok(basic);
    }
    if !allow_wide && sentinel {
        return Err(UNSUPPORTED);
    }
    if !allow_wide || end < 76 || u32_at(bytes, end - 20) != 0x0706_4b50 {
        return Err(INVALID);
    }
    let locator = end - 20;
    let record = locator - 56;
    if u32_at(bytes, locator + 4) != 0 || u32_at(bytes, locator + 16) != 1 {
        return Err(UNSUPPORTED);
    }
    if u64_at(bytes, locator + 8) != record as u64 || u32_at(bytes, record) != 0x0606_4b50 {
        return Err(INVALID);
    }
    if u64_at(bytes, record + 4) != 44 || u32_at(bytes, record + 16) != 0 || u32_at(bytes, record + 20) != 0 {
        return Err(UNSUPPORTED);
    }
    let wide = DirectoryExtent { count: u64_at(bytes, record + 32), start: u64_at(bytes, record + 48),
        size: u64_at(bytes, record + 40), end: record };
    if u64_at(bytes, record + 24) != wide.count
        || (on_disk != 65535 && on_disk != wide.count)
        || (basic.count != 65535 && basic.count != wide.count)
        || (basic.start != u64::from(u32::MAX) && basic.start != wide.start)
        || (basic.size != u64::from(u32::MAX) && basic.size != wide.size)
    {
        return Err(INVALID);
    }
    Ok(wide)
}

fn wide_fields<const N: usize>(extra: &[u8], raw: [u32; N], allow_wide: bool) -> Result<[u64; N], ByteError> {
    let count = raw.iter().filter(|&&value| value == u32::MAX).count();
    if extra.is_empty() && count == 0 {
        return Ok(raw.map(u64::from));
    }
    if !allow_wide || (extra.len() >= 4 && u16_at(extra, 0) != 1) {
        return Err(UNSUPPORTED);
    }
    if count == 0 || extra.len() != 4 + count * 8 || usize::from(u16_at(extra, 2)) != count * 8 {
        return Err(INVALID);
    }
    let mut cursor = 4;
    Ok(raw.map(|value| {
        if value != u32::MAX {
            return u64::from(value);
        }
        let expanded = u64_at(extra, cursor);
        cursor += 8;
        expanded
    }))
}

fn verify_descriptor(bytes: &[u8], crc: u32, packed: u64, size: u64, wide: bool) -> Result<(), ByteError> {
    let width = if wide { 20 } else { 12 };
    let fields = match bytes.len() {
        length if length == width => bytes,
        length if length == width + 4 && u32_at(bytes, 0) == 0x0807_4b50 => &bytes[4..],
        _ => return Err(INVALID),
    };
    let (actual_packed, actual_size) = if wide {
        (u64_at(fields, 4), u64_at(fields, 12))
    } else {
        (u64::from(u32_at(fields, 4)), u64::from(u32_at(fields, 8)))
    };
    if u32_at(fields, 0) != crc || actual_packed != packed || actual_size != size {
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
    inspect_zip(source, max_archive_bytes, max_members, max_expanded_bytes, None, false)
}

/// Validate stored and Deflate members in single-disk ZIP32.
///
/// The inflater receives raw Deflate bytes and a fixed-size output slice. It returns
/// true only if the stream ended after consuming all input and writing all output.
pub fn inspect_ostfp_zip32(
    source: &[u8],
    max_archive_bytes: u64,
    max_members: u64,
    max_expanded_bytes: u64,
    mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool,
) -> Result<OstfpStoredZipInspection, ByteError> {
    inspect_zip(source, max_archive_bytes, max_members, max_expanded_bytes, Some(&mut inflate), false)
}

/// Validate single-disk ZIP32 or ZIP64, using the same raw Deflate callback contract as ZIP32.
pub fn inspect_ostfp_zip(
    source: &[u8],
    max_archive_bytes: u64,
    max_members: u64,
    max_expanded_bytes: u64,
    mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool,
) -> Result<OstfpStoredZipInspection, ByteError> {
    inspect_zip(source, max_archive_bytes, max_members, max_expanded_bytes, Some(&mut inflate), true)
}

type Inflate<'a> = dyn FnMut(&[u8], &mut [u8]) -> bool + 'a;

fn inspect_zip(
    source: &[u8],
    max_archive_bytes: u64,
    max_members: u64,
    max_expanded_bytes: u64,
    mut inflate: Option<&mut Inflate<'_>>,
    allow_wide: bool,
) -> Result<OstfpStoredZipInspection, ByteError> {
    require_count(max_members)?;
    require_count(max_expanded_bytes)?;
    let original = inspect_ostfp_prefix(source, max_archive_bytes)?.original;
    let bytes = original.as_bytes();
    let DirectoryExtent { count, start, size, end: tail } =
        directory_extent(bytes, end_record(bytes)?, allow_wide)?;
    if count > max_members {
        return Err(ByteError::ResourceLimit);
    }
    if count < 2 || start > tail as u64 || size != tail as u64 - start || count > size / 46
    {
        return Err(INVALID);
    }
    let central = start as usize;
    let count = count as usize;
    let mut entries = Vec::new();
    entries.try_reserve_exact(count).map_err(|_| ByteError::ResourceLimit)?;
    let mut cursor = central;
    for _ in 0..count {
        if tail - cursor < 46 || u32_at(bytes, cursor) != 0x0201_4b50 {
            return Err(INVALID);
        }
        let name_end = 46 + usize::from(u16_at(bytes, cursor + 28));
        let extra_end = name_end + usize::from(u16_at(bytes, cursor + 30));
        let length = extra_end + usize::from(u16_at(bytes, cursor + 32));
        if length > tail - cursor {
            return Err(INVALID);
        }
        let raw = [u32_at(bytes, cursor + 24), u32_at(bytes, cursor + 20), u32_at(bytes, cursor + 42)];
        let [size, packed, offset] = wide_fields(&bytes[cursor + name_end..cursor + extra_end], raw, allow_wide)?;
        if offset > central as u64 {
            return Err(INVALID);
        }
        let wide_sizes = raw[0] == u32::MAX || raw[1] == u32::MAX;
        entries.push((offset as usize, cursor, packed, size, wide_sizes));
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
    for (index, &(offset, entry, packed, size, wide_sizes)) in entries.iter().enumerate() {
        let flags = u16_at(bytes, entry + 8);
        let descriptor = flags & 8 != 0;
        let method = u16_at(bytes, entry + 10);
        let deflated = method == 8 && inflate.is_some();
        let attributes = u32_at(bytes, entry + 38);
        let allowed_flags = if deflated { 0x080e } else { 0x0808 };
        if flags & !allowed_flags != 0 || (method != 0 && !deflated)
            || u16_at(bytes, entry + 34) != 0
            || attributes & 0x10 != 0 || !matches!((attributes >> 16) & 0xf000, 0 | 0x8000)
        {
            return Err(UNSUPPORTED);
        }
        let name_length = usize::from(u16_at(bytes, entry + 28));
        let name = &bytes[entry + 46..entry + 46 + name_length];
        let path = ascii_path(name)?;
        if !names.insert(path.to_ascii_lowercase())
            || (index == 0 && path != "mimetype") || (index == 1 && path != "manifest.json")
            || (!deflated && packed != size) || offset != local || central - local < 30 + name_length
        {
            return Err(INVALID);
        }
        if size > max_expanded_bytes - expanded || size > usize::MAX as u64 {
            return Err(ByteError::ResourceLimit);
        }
        expanded += size;
        let crc = u32_at(bytes, entry + 16);
        let matches_local = |value, expected| {
            value == expected || (descriptor && value == 0)
        };
        if u32_at(bytes, local) != LOCAL_HEADER || u16_at(bytes, local + 6) != flags
            || u16_at(bytes, local + 8) != method || !matches_local(u64::from(u32_at(bytes, local + 14)), u64::from(crc))
            || usize::from(u16_at(bytes, local + 26)) != name_length
        {
            return Err(INVALID);
        }
        let extra_start = local + 30 + name_length;
        let extra_length = usize::from(u16_at(bytes, local + 28));
        if extra_length > central - extra_start {
            return Err(INVALID);
        }
        let data = extra_start + extra_length;
        let raw = [u32_at(bytes, local + 22), u32_at(bytes, local + 18)];
        let [local_size, local_packed] = wide_fields(&bytes[extra_start..data], raw, allow_wide)?;
        if &bytes[local + 30..extra_start] != name || packed > (central - data) as u64
            || !matches_local(local_size, size) || !matches_local(local_packed, packed)
        {
            return Err(INVALID);
        }
        let end = data + packed as usize;
        let next = entries.get(index + 1).map_or(central, |entry| entry.0);
        if descriptor {
            if next < end || next > central {
                return Err(INVALID);
            }
            let wide_descriptor = wide_sizes || raw.contains(&u32::MAX);
            verify_descriptor(&bytes[end..next], crc, packed, size, wide_descriptor)?;
        } else if end != next {
            return Err(INVALID);
        }
        let mut inflated = None;
        if deflated {
            let mut output = Vec::new();
            output.try_reserve_exact(size as usize).map_err(|_| ByteError::ResourceLimit)?;
            output.resize(size as usize, 0);
            if !inflate.as_mut().ok_or(UNSUPPORTED)?(&bytes[data..end], &mut output) {
                return Err(INVALID);
            }
            inflated = Some(output);
        }
        if crc32(inflated.as_deref().unwrap_or(&bytes[data..end])) != crc {
            return Err(INVALID);
        }
        members.push(OstfpStoredMember { path: path.to_owned(), data: data..end, inflated });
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
    use std::io::Write;
    use std::process::{Command, Stdio};

    fn inflate_with_node(input: &[u8], output: &mut [u8]) -> bool {
        let script = r#"
            const input = require('node:fs').readFileSync(0);
            const size = Number(process.argv[1]);
            const result = require('node:zlib').inflateRawSync(input, {info:true,maxOutputLength:Math.max(1,size)});
            if (result.engine.bytesWritten !== input.length || result.buffer.length !== size) process.exit(1);
            process.stdout.write(result.buffer);
        "#;
        let mut child = Command::new("node").args(["-e", script, &output.len().to_string()])
            .stdin(Stdio::piped()).stdout(Stdio::piped()).spawn().unwrap();
        child.stdin.take().unwrap().write_all(input).unwrap();
        let result = child.wait_with_output().unwrap();
        if !result.status.success() || result.stdout.len() != output.len() {
            return false;
        }
        output.copy_from_slice(&result.stdout);
        true
    }

    #[test]
    #[ignore = "requires Node, OSTF_TEST_DESCRIPTOR_DIR and OSTF_TEST_BASELINE_EXAMPLES"]
    fn verifies_deflated_candidate_and_baseline_originals() {
        const LIMIT: u64 = 2_000_000;
        let dir = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_DESCRIPTOR_DIR").unwrap());
        let bytes = std::fs::read(dir.join("ostfp-score-binding-descriptor-deflate.ostfp")).unwrap();
        let inspected = inspect_ostfp_zip32(&bytes, LIMIT, 100, LIMIT, inflate_with_node).unwrap();
        assert_eq!(inspected.original().as_bytes(), bytes);
        assert_eq!(inspected.read_member("assets/sample.txt", LIMIT).unwrap().unwrap(), b"score resource");
        assert_eq!(inspect_ostfp_zip32(&bytes, LIMIT, 100, LIMIT, |_, _| false), Err(INVALID));
        assert_eq!(inspect_ostfp_zip32(&bytes, LIMIT, 100, LIMIT, |_, _| true), Err(INVALID));
        let baseline = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_BASELINE_EXAMPLES").unwrap());
        for name in ["03-musical-expression", "04-portable-dsp", "05-dsp-fallback",
            "09-reproducibility", "10-generative-portable-project", "12-generation-candidate"] {
            let bytes = std::fs::read(baseline.join(format!("{name}.ostfp"))).unwrap();
            let inspected = inspect_ostfp_zip32(&bytes, LIMIT, 100, LIMIT, inflate_with_node).unwrap();
            assert_eq!(inspected.original().as_bytes(), bytes);
            assert_eq!(inspected.read_member("manifest.json", LIMIT).unwrap().unwrap().first(), Some(&b'{'));
            let bindings = crate::inspect_ostfp_manifest_bindings(&inspected, LIMIT, LIMIT).unwrap();
            if name == "03-musical-expression" {
                assert_eq!(bindings.declared_resource("expression.json", "expressionResource", "missing"), Ok(None));
            }
            let expected: &[(&str, &str, &str, &str)] = match name {
                "09-reproducibility" => &[
                    ("reproducibility.json", "reproducibilityResource", "reference-a", "resources/reference-a.json"),
                    ("reproducibility.json", "reproducibilityResource", "reference-b", "resources/reference-b.json"),
                ],
                "10-generative-portable-project" => &[
                    ("production.json", "productionAsset", "source-audio", "assets/source.wav"),
                    ("dsp.json", "dspResource", "two-tap-coefficients", "resources/two-tap.f64le"),
                    ("generation.json", "generationResource", "snapshot-current", "contexts/base.ostfp"),
                    ("generation.json", "generationResource", "request-original-bytes", "resources/request.json"),
                ],
                _ => &[],
            };
            for &(document, kind, id, member) in expected {
                let asset = bindings.declared_resource(document, kind, id).unwrap().unwrap();
                assert_eq!(asset, inspected.read_member(member, LIMIT).unwrap().unwrap(), "{name}: {id}");
            }
        }
    }

    #[test]
    fn checks_standard_crc_vector() {
        assert_eq!(crc32(b"123456789"), 0xcbf4_3926);
    }

    #[test]
    fn distinguishes_descriptor_signature_from_crc_by_extent() {
        let fields = [0x50, 0x4b, 0x07, 0x08, 1, 0, 0, 0, 1, 0, 0, 0];
        assert_eq!(verify_descriptor(&fields, 0x0807_4b50, 1, 1, false), Ok(()));
        assert_eq!(verify_descriptor(&fields, 0x0807_4b50, 2, 1, false), Err(INVALID));
    }

    #[test]
    #[ignore = "requires OSTF_TEST_DESCRIPTOR_DIR containing generated ZIP64 fixtures"]
    fn verifies_shared_zip64_fixtures() {
        let dir = std::path::PathBuf::from(std::env::var_os("OSTF_TEST_DESCRIPTOR_DIR").unwrap());
        for name in ["zip64", "zip64-descriptor-signed", "zip64-descriptor-unsigned"] {
            let bytes = std::fs::read(dir.join(format!("ostfp-score-binding-{name}.ostfp"))).unwrap();
            let archive = inspect_ostfp_zip(&bytes, 65536, 16, 65536, |_, _| panic!("stored fixture")).unwrap();
            assert_eq!(archive.original().as_bytes(), bytes);
            assert_eq!(archive.read_member("assets/sample.txt", 65536).unwrap().unwrap(), b"score resource");
            assert_eq!(inspect_ostfp_stored_zip(&bytes, 65536, 16, 65536), Err(UNSUPPORTED));
        }
        for name in ["zip64-invalid-locator", "zip64-descriptor-invalid-size"] {
            let bytes = std::fs::read(dir.join(format!("ostfp-{name}.ostfp"))).unwrap();
            assert_eq!(inspect_ostfp_zip(&bytes, 65536, 16, 65536, |_, _| false), Err(INVALID));
        }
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
