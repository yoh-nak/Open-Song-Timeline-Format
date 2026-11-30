use crate::manifest_json::{decimal_parts, object, parse};
use crate::score::{clock_fields, tempo_change};
use crate::{ByteError, ByteSequence, MAX_SAFE_COUNT};

/// Duration in sample frames before the host chooses an integer frame boundary.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct SampleFrameFraction {
    pub numerator: u64,
    pub denominator: u64,
}

const LIMIT: ByteError = ByteError::ResourceLimit;

fn gcd(mut a: u128, mut b: u128) -> u128 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a
}

impl SampleFrameFraction {
    fn reduced(numerator: u128, denominator: u128) -> Result<Self, ByteError> {
        let divisor = gcd(numerator, denominator);
        Ok(Self {
            numerator: u64::try_from(numerator / divisor).map_err(|_| LIMIT)?,
            denominator: u64::try_from(denominator / divisor).map_err(|_| LIMIT)?,
        })
    }

    fn add(self, other: Self) -> Result<Self, ByteError> {
        let (a, b) = (u128::from(self.denominator), u128::from(other.denominator));
        let common = gcd(a, b);
        let left = u128::from(self.numerator) * (b / common);
        let right = u128::from(other.numerator) * (a / common);
        Self::reduced(left.checked_add(right).ok_or(LIMIT)?, a * (b / common))
    }
}

// Decimal coefficient times 10^scale. Validate every tempo, including those outside the selection.
fn tempo_parts(token: &str) -> Result<(String, i64), ByteError> {
    let (negative, digits, scale) = decimal_parts(token).ok_or(LIMIT)?;
    if negative || digits.is_empty() { return Err(ByteError::InvalidStructure); }
    let places = i128::from(scale) + digits.len() as i128;
    if places > 4 || (places == 4 && digits != "1") { return Err(ByteError::InvalidStructure); }
    Ok((digits, scale))
}

fn segment(ticks: u64, rate: u32, ppq: u64, digits: &str, scale: i64) -> Result<SampleFrameFraction, ByteError> {
    let coefficient = digits.parse::<u128>().map_err(|_| LIMIT)?;
    let exponent = u32::try_from(scale.unsigned_abs()).map_err(|_| LIMIT)?;
    let power = 10u128.checked_pow(exponent).ok_or(LIMIT)?;
    let mut top = [60, u128::from(ticks), u128::from(rate), if scale < 0 { power } else { 1 }];
    let mut bottom = [u128::from(ppq), coefficient, if scale > 0 { power } else { 1 }];
    for n in &mut top {
        for d in &mut bottom {
            let divisor = gcd(*n, *d);
            *n /= divisor;
            *d /= divisor;
        }
    }
    let numerator = top.into_iter().try_fold(1u128, u128::checked_mul).ok_or(LIMIT)?;
    let denominator = bottom.into_iter().try_fold(1u128, u128::checked_mul).ok_or(LIMIT)?;
    SampleFrameFraction::reduced(numerator, denominator)
}

/// Measure a half-open source tick selection at a given sample rate using the original decimal BPM tokens.
/// Returns a reduced fraction of sample frames. The host chooses how to round it.
pub fn elapsed_sample_frames(
    score: &ByteSequence, start_tick: u64, end_tick: u64, sample_rate_hz: u32,
) -> Result<SampleFrameFraction, ByteError> {
    if start_tick > end_tick || end_tick > MAX_SAFE_COUNT || !(1..=768_000).contains(&sample_rate_hz) {
        return Err(ByteError::InvalidArgument);
    }
    measure(score, start_tick, end_tick, sample_rate_hz).map_err(|error| match error {
        ByteError::InvalidManifest => ByteError::InvalidStructure,
        other => other,
    })
}

fn measure(score: &ByteSequence, start: u64, end: u64, rate: u32) -> Result<SampleFrameFraction, ByteError> {
    let value = parse(score.as_bytes())?;
    let (_, ppq, changes) = clock_fields(object(&value)?)?;
    let mut total = SampleFrameFraction { numerator: 0, denominator: 1 };
    let mut previous = None;
    let mut clock = changes.iter().map(|change| {
        let (at, token) = tempo_change(change, previous)?;
        previous = Some(at);
        Ok::<_, ByteError>((at, tempo_parts(token)?))
    });
    // The clock has at least one tempo and starts at zero.
    let (mut at, mut tempo) = clock.next().ok_or(ByteError::InvalidStructure)??;
    for next in clock {
        let (boundary, next_tempo) = next?;
        let ticks = end.min(boundary).saturating_sub(start.max(at));
        if ticks > 0 { total = total.add(segment(ticks, rate, ppq, &tempo.0, tempo.1)?)?; }
        at = boundary;
        tempo = next_tempo;
    }
    let ticks = end.saturating_sub(start.max(at));
    if ticks > 0 { total = total.add(segment(ticks, rate, ppq, &tempo.0, tempo.1)?)?; }
    Ok(total)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn song(changes: &str) -> ByteSequence {
        let text = format!(r#"{{"format":"OSTF","version":"6.0.0","ppq":480,"timeline":{{"tempoChanges":[{changes}]}}}}"#);
        ByteSequence::capture(text.as_bytes(), 65536).unwrap()
    }

    fn frames(numerator: u64, denominator: u64) -> Result<SampleFrameFraction, ByteError> {
        Ok(SampleFrameFraction { numerator, denominator })
    }

    #[test]
    fn native_vectors_and_decimal_tempo_tokens() {
        for (bpm, num, den) in [("120", 735, 16), ("128", 11025, 256), ("89.5", 11025, 179),
                                ("120.1", 55125, 1201), ("120100e-3", 55125, 1201),
                                ("120.000000000000001", 787500000000000000, 17142857142857143)] {
            let score = song(&format!(r#"{{"at":0,"bpm":{bpm}}}"#));
            assert_eq!(elapsed_sample_frames(&score, 0, 1, 44100), frames(num, den));
        }
        let score = song(r#"{"at":0,"bpm":120},{"at":480,"bpm":60},{"at":960,"bpm":240}"#);
        for (start, end, whole) in [(0, 1440, 84000), (240, 720, 36000), (480, 960, 48000), (960, 960, 0)] {
            assert_eq!(elapsed_sample_frames(&score, start, end, 48000), frames(whole, 1));
        }
        let score = song(r#"{"at":0,"bpm":128},{"at":1,"bpm":89.5}"#);
        assert_eq!(elapsed_sample_frames(&score, 0, 2, 44100), frames(4_795_875, 45_824));
        assert_eq!(elapsed_sample_frames(&score, 1, 2, 44100), frames(11025, 179));
    }

    #[test]
    fn arithmetic_bounds_and_non_overlapping_tempos() {
        let score = song(r#"{"at":0,"bpm":1000},{"at":1,"bpm":1e-100}"#);
        assert_eq!(elapsed_sample_frames(&score, 0, 1, 768000), frames(96, 1));
        assert_eq!(elapsed_sample_frames(&score, 1, 1, 768000), frames(0, 1));
        assert_eq!(elapsed_sample_frames(&score, 0, 2, 768000), Err(LIMIT));
        for (start, end, rate) in [(1, 0, 1), (0, MAX_SAFE_COUNT + 1, 1), (0, 1, 0), (0, 1, 768001)] {
            assert_eq!(elapsed_sample_frames(&score, start, end, rate), Err(ByteError::InvalidArgument));
        }
        for changes in [r#"{"at":0,"bpm":120},{"at":2,"bpm":1000.0000000000000001}"#,
                        r#"{"at":0,"bpm":0}"#, r#"{"at":0,"bpm":-1}"#, r#"{"at":1,"bpm":120}"#,
                        r#"{"at":0,"bpm":120},{"at":0,"bpm":60}"#, ""] {
            assert_eq!(elapsed_sample_frames(&song(changes), 0, 0, 44100), Err(ByteError::InvalidStructure));
        }
        let max = SampleFrameFraction { numerator: u64::MAX, denominator: 1 };
        assert_eq!(max.add(max), Err(LIMIT));
    }
}
