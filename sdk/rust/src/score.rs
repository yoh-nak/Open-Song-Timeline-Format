use std::collections::HashSet;

use crate::{ByteError, ByteSequence};
use crate::manifest_json::{object, parse, string, visit_count, visit_range, Json};

#[derive(Debug, PartialEq)]
pub struct ScoreOverview {
    pub version: String,
    pub title: String,
    pub ppq: u32,
    pub tempos: Vec<ScoreTempoOverview>,
    pub tracks: Vec<ScoreTrackOverview>,
}

#[derive(Debug, PartialEq)]
pub struct ScoreTempoOverview {
    pub at_tick: u64,
    pub bpm: f64,
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreTrackOverview {
    pub id: String,
    pub name: String,
    pub clips: Vec<ScoreClipOverview>,
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreClipOverview {
    pub id: String,
    pub start_tick: u64,
    pub duration_ticks: u64,
    pub note_count: usize,
}

const INVALID: ByteError = ByteError::InvalidStructure;

/// Read a limited Score projection for display. The supplied original bytes are preserved.
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError> {
    inspect_score_bytes(score.as_bytes())
}

pub(crate) fn inspect_score_bytes(bytes: &[u8]) -> Result<ScoreOverview, ByteError> {
    inspect(bytes).map_err(|error| match error {
        ByteError::InvalidManifest => INVALID,
        other => other,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reads_bounded_score_overview() {
        let data = r#"{"format":"OSTF","version":"5.4.0","ppq":960,"song":{"title":"春"},
            "timeline":{"tempoChanges":[{"at":0,"bpm":120}]},
            "tracks":[{"id":"t","name":"Lead","clips":[{"id":"c","start":40,"duration":120,"notes":[]}]}]}"#;
        let original = ByteSequence::capture(data.as_bytes(), 4096).unwrap();
        let overview = inspect_score_overview(&original).unwrap();
        assert_eq!(overview.title, "春");
        assert_eq!(overview.tracks[0].clips[0].start_tick, 40);
        assert_eq!(original.as_bytes(), data.as_bytes());
        for (from, to) in [("\"at\":0", "\"at\":1"), ("\"duration\":120", "\"duration\":0")] {
            assert_eq!(inspect_score_bytes(data.replace(from, to).as_bytes()), Err(INVALID));
        }
    }
}

fn inspect(bytes: &[u8]) -> Result<ScoreOverview, ByteError> {
    let root = parse(bytes)?;
    let root = object(&root)?;
    let version = string(root, "version")?;
    if string(root, "format")? != "OSTF" || !matches!(version.as_str(), "5.4.0" | "6.0.0") {
        return Err(ByteError::UnsupportedFormat);
    }
    let ppq = visit_count(root.get("ppq"))?;
    if !(1..=960_000).contains(&ppq) { return Err(INVALID); }
    let title = string(object(root.get("song").ok_or(INVALID)?)?, "title")?;
    let timeline = object(root.get("timeline").ok_or(INVALID)?)?;
    let Some(Json::Array(changes)) = timeline.get("tempoChanges") else { return Err(INVALID) };
    let mut tempos: Vec<ScoreTempoOverview> = Vec::with_capacity(changes.len());
    for change in changes {
        let change = object(change)?;
        let at_tick = visit_count(change.get("at"))?;
        let Some(Json::Number(token)) = change.get("bpm") else { return Err(INVALID) };
        let bpm: f64 = token.parse().map_err(|_| INVALID)?;
        if !(bpm > 0.0 && bpm <= 1000.0) ||
            tempos.last().map_or(at_tick != 0, |tempo| tempo.at_tick >= at_tick)
        {
            return Err(INVALID);
        }
        tempos.push(ScoreTempoOverview { at_tick, bpm });
    }
    if tempos.is_empty() { return Err(INVALID); }
    let Some(Json::Array(rows)) = root.get("tracks") else { return Err(INVALID) };
    let mut track_ids = HashSet::new();
    let mut tracks = Vec::with_capacity(rows.len());
    for row in rows {
        let row = object(row)?;
        let id = string(row, "id")?;
        if id.is_empty() || !track_ids.insert(id.clone()) { return Err(INVALID); }
        let name = string(row, "name")?;
        let Some(Json::Array(clip_rows)) = row.get("clips") else { return Err(INVALID) };
        let mut clip_ids = HashSet::new();
        let mut clips = Vec::with_capacity(clip_rows.len());
        for clip in clip_rows {
            let clip = object(clip)?;
            let id = string(clip, "id")?;
            if id.is_empty() || !clip_ids.insert(id.clone()) { return Err(INVALID); }
            let (start_tick, end) = visit_range(clip)?;
            let Some(Json::Array(notes)) = clip.get("notes") else { return Err(INVALID) };
            clips.push(ScoreClipOverview { id, start_tick, duration_ticks: end - start_tick, note_count: notes.len() });
        }
        tracks.push(ScoreTrackOverview { id, name, clips });
    }
    Ok(ScoreOverview { version, title, ppq: ppq as u32, tempos, tracks })
}
