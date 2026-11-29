use crate::{ByteError, ByteSequence};

pub(crate) const LOCAL_HEADER: u32 = 0x0403_4b50;
const MIME: &[u8] = b"application/vnd.ostf-project+zip";

/// Original OSTFP bytes after checking the first two local headers.
#[derive(Debug, Eq, PartialEq)]
pub struct OstfpPrefixInspection {
    pub original: ByteSequence,
}

pub(crate) fn local_u16(bytes: &[u8], offset: usize) -> u16 {
    u16::from_le_bytes([bytes[offset], bytes[offset + 1]])
}

pub(crate) fn local_u32(bytes: &[u8], offset: usize) -> u32 {
    u32::from(local_u16(bytes, offset)) | (u32::from(local_u16(bytes, offset + 2)) << 16)
}

fn check_prefix(bytes: &[u8]) -> Result<(), ByteError> {
    let invalid = ByteError::InvalidPackageHeader;
    if bytes.len() < 38
        || local_u32(bytes, 0) != LOCAL_HEADER
        || local_u16(bytes, 26) != 8
        || &bytes[30..38] != b"mimetype"
        || local_u16(bytes, 8) != 0
    {
        return Err(invalid);
    }
    if local_u16(bytes, 6) & 0x2049 != 0 {
        return Err(ByteError::UnsupportedFormat);
    }
    let payload = 38 + usize::from(local_u16(bytes, 28));
    let second = payload + MIME.len();
    let manifest_header_end = second + 43;
    if local_u32(bytes, 18) != MIME.len() as u32
        || local_u32(bytes, 22) != MIME.len() as u32
        || bytes.len() < manifest_header_end
        || &bytes[payload..second] != MIME
        || local_u32(bytes, second) != LOCAL_HEADER
        || local_u16(bytes, second + 26) != 13
        || &bytes[second + 30..manifest_header_end] != b"manifest.json"
        || bytes.len() < manifest_header_end + usize::from(local_u16(bytes, second + 28))
    {
        return Err(invalid);
    }
    Ok(())
}

/// Recognize a stored mimetype header and the following Manifest header.
///
/// Only local header identification is performed. Archive member validation is separate.
pub fn inspect_ostfp_prefix(
    source: &[u8],
    max_byte_length: u64,
) -> Result<OstfpPrefixInspection, ByteError> {
    let original = ByteSequence::capture(source, max_byte_length)?;
    check_prefix(original.as_bytes())?;
    Ok(OstfpPrefixInspection { original })
}

#[cfg(test)]
mod tests {
    use super::*;

    fn prefix() -> Vec<u8> {
        let mut bytes = vec![0; 38 + MIME.len() + 43];
        bytes[0..4].copy_from_slice(&LOCAL_HEADER.to_le_bytes());
        bytes[18..22].copy_from_slice(&(MIME.len() as u32).to_le_bytes());
        bytes[22..26].copy_from_slice(&(MIME.len() as u32).to_le_bytes());
        bytes[26] = 8;
        bytes[30..38].copy_from_slice(b"mimetype");
        let second = 38 + MIME.len();
        bytes[38..second].copy_from_slice(MIME);
        bytes[second..second + 4].copy_from_slice(&LOCAL_HEADER.to_le_bytes());
        bytes[second + 26] = 13;
        bytes[second + 30..second + 43].copy_from_slice(b"manifest.json");
        bytes
    }

    #[test]
    fn retains_exact_prefix_bytes() {
        let mut input = prefix();
        let output = inspect_ostfp_prefix(&input, 1000).unwrap();
        assert_eq!(output.original.as_bytes(), input.as_slice());
        input[30] = b'x';
        assert_ne!(output.original.as_bytes(), input.as_slice());
    }

    #[test]
    fn rejects_truncation_and_unsupported_mime_flags() {
        let mut input = prefix();
        for size in 0..input.len() {
            assert_eq!(inspect_ostfp_prefix(&input[..size], 1000), Err(ByteError::InvalidPackageHeader));
        }
        input[6] = 8;
        assert_eq!(inspect_ostfp_prefix(&input, 1000), Err(ByteError::UnsupportedFormat));
        assert_eq!(inspect_ostfp_prefix(&input, 0), Err(ByteError::ResourceLimit));
    }
}
