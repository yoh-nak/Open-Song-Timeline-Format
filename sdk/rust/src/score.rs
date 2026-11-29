use std::collections::{HashMap, HashSet};

use crate::{ByteError, ByteSequence};
use crate::manifest_json::{object, parse, string, visit_count, visit_range, Json};

#[derive(Debug, PartialEq)]
pub struct ScoreOverview {
    pub version: String,
    pub title: String,
    pub ppq: u32,
    pub tempos: Vec<ScoreTempoOverview>,
    pub meters: Vec<ScoreMeterOverview>,
    pub sections: Vec<ScoreSectionOverview>,
    pub duration_ticks: Option<u64>,
    pub bar_origin_tick: Option<u64>,
    pub tracks: Vec<ScoreTrackOverview>,
}

#[derive(Debug, PartialEq)]
pub struct ScoreTempoOverview {
    pub at_tick: u64,
    pub bpm: f64,
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreMeterOverview {
    pub at_tick: u64,
    pub numerator: u8,
    pub denominator: u8,
    pub beat_groups: Option<Vec<u8>>,
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreSectionOverview {
    pub id: String,
    pub name: String,
    pub start_tick: u64,
    pub duration_ticks: u64,
    pub role: Option<String>,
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
            "timeline":{"tempoChanges":[{"at":0,"bpm":120}],"meterChanges":[{"at":0,"numerator":7,"denominator":8,"beatGroups":[2,2,3]}],
            "sections":[{"id":"s","name":"Intro","start":0,"duration":480}],"duration":480,"barOrigin":0},
            "tracks":[{"id":"t","name":"Lead","clips":[{"id":"c","start":40,"duration":120,"notes":[]}]}]}"#;
        let original = ByteSequence::capture(data.as_bytes(), 4096).unwrap();
        let overview = inspect_score_overview(&original).unwrap();
        assert_eq!(overview.title, "春");
        assert_eq!(overview.meters[0].beat_groups.as_deref(), Some(&[2, 2, 3][..]));
        assert_eq!(overview.sections[0].duration_ticks, 480);
        assert_eq!(overview.duration_ticks, Some(480));
        assert_eq!(overview.bar_origin_tick, Some(0));
        assert_eq!(overview.tracks[0].clips[0].start_tick, 40);
        assert_eq!(original.as_bytes(), data.as_bytes());
        for (from, to) in [("\"at\":0", "\"at\":1"), ("\"duration\":120", "\"duration\":0"),
            ("\"denominator\":8", "\"denominator\":3"), ("[2,2,3]", "[2,3]"),
            ("\"id\":\"s\"", "\"id\":\"\"")] {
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
    let meters = meters(timeline)?;
    let sections = sections(timeline)?;
    let optional_tick = |key| timeline.get(key).map(|value| visit_count(Some(value))).transpose();
    Ok(ScoreOverview { version, title, ppq: ppq as u32, tempos, meters, sections,
        duration_ticks: optional_tick("duration")?, bar_origin_tick: optional_tick("barOrigin")?, tracks })
}

fn meters(timeline: &HashMap<String, Json<'_>>) -> Result<Vec<ScoreMeterOverview>, ByteError> {
    let Some(Json::Array(rows)) = timeline.get("meterChanges") else { return Err(INVALID) };
    let mut result: Vec<ScoreMeterOverview> = Vec::with_capacity(rows.len());
    for row in rows {
        let row = object(row)?;
        let at_tick = visit_count(row.get("at"))?;
        let numerator = visit_count(row.get("numerator"))?;
        let denominator = visit_count(row.get("denominator"))?;
        if !(1..=64).contains(&numerator) || denominator > 64 || !denominator.is_power_of_two() ||
            result.last().map_or(at_tick != 0, |meter| meter.at_tick >= at_tick)
        {
            return Err(INVALID);
        }
        let beat_groups = if let Some(value) = row.get("beatGroups") {
            let Json::Array(groups) = value else { return Err(INVALID) };
            if groups.is_empty() || groups.len() > 64 { return Err(INVALID); }
            let mut sizes = Vec::with_capacity(groups.len());
            let mut sum = 0;
            for group in groups {
                let size = visit_count(Some(group))?;
                if !(1..=64).contains(&size) { return Err(INVALID); }
                sum += size;
                sizes.push(size as u8);
            }
            if sum != numerator { return Err(INVALID); }
            Some(sizes)
        } else {
            None
        };
        result.push(ScoreMeterOverview { at_tick, numerator: numerator as u8,
            denominator: denominator as u8, beat_groups });
    }
    if result.is_empty() { return Err(INVALID); }
    Ok(result)
}

fn sections(timeline: &HashMap<String, Json<'_>>) -> Result<Vec<ScoreSectionOverview>, ByteError> {
    let Some(Json::Array(rows)) = timeline.get("sections") else { return Err(INVALID) };
    let mut ids = HashSet::new();
    rows.iter().map(|row| {
        let row = object(row)?;
        let id = string(row, "id")?;
        let name = string(row, "name")?;
        if id.is_empty() || name.is_empty() || !ids.insert(id.clone()) { return Err(INVALID); }
        let (start_tick, end) = visit_range(row)?;
        let role = row.contains_key("role").then(|| string(row, "role")).transpose()?;
        Ok(ScoreSectionOverview { id, name, start_tick, duration_ticks: end - start_tick, role })
    }).collect()
}
