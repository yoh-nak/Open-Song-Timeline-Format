use std::collections::{hash_map::Entry, HashMap, HashSet};

use crate::{ByteError, ByteSequence, MAX_SAFE_COUNT, OstfpPreparedSegment, OstfpPreparedVisit};
use crate::manifest_json::{object, parse, project_finite_visit_route, score_integer, string, visit_count, visit_range, Json};

/// The timed route of an orderedFinite Score plan, without a session anchor.
#[derive(Debug, Eq, PartialEq)]
pub struct ScorePerformancePlanRoute {
    pub plan_id: String,
    pub default_realization: String,
    pub visits: Vec<OstfpPreparedVisit>,
    pub visit_segments: Vec<Vec<OstfpPreparedSegment>>,
    pub visit_parts: Vec<Vec<ScoreVisitPart>>,
}

/// An authored Track realization and optional role for one finite Visit.
#[derive(Debug, Eq, PartialEq)]
pub struct ScoreVisitPart {
    pub track_id: String,
    pub realization: String,
    pub role: Option<String>,
    pub replaces_direction_ids: Option<Vec<String>>,
}

/// Inspect one finite plan from exact standalone 5.4 or candidate 6.0 Score bytes.
/// This checks timing, ordering and Track references without applying playback.
pub fn inspect_score_performance_plan_route(score: &ByteSequence, plan_id: &str) -> Result<ScorePerformancePlanRoute, ByteError> {
    inspect_score_performance_plan_bytes(score.as_bytes(), plan_id).map(|(_, route)| route)
}

pub(crate) fn inspect_score_performance_plan_bytes(
    bytes: &[u8], plan_id: &str,
) -> Result<(String, ScorePerformancePlanRoute), ByteError> {
    let result = (|| {
        let root = parse(bytes)?;
        let root = object(&root)?;
        let version = string(root, "version")?;
        if string(root, "format")? != "OSTF" || !matches!(version.as_str(), "5.4.0" | "6.0.0") {
            return Err(ByteError::UnsupportedFormat);
        }
        let Some(Json::Array(plans)) = root.get("performancePlans") else { return Err(INVALID) };
        let mut selected = None;
        for plan in plans {
            let plan = object(plan)?;
            if string(plan, "id")? == plan_id && selected.replace(plan).is_some() { return Err(INVALID); }
        }
        let plan = selected.ok_or(INVALID)?;
        let default_realization = string(plan, "defaultRealization")?;
        if plan_id.is_empty() || string(plan, "mode")? != "orderedFinite" ||
            !matches!(default_realization.as_str(), "fixed" | "silent" | "unspecified") {
            return Err(INVALID);
        }
        let projected = project_finite_visit_route(root, plan)?;
        if projected.visits.is_empty() { return Err(INVALID); }
        let visit_parts = inspect_visit_parts(root, plan, &projected.visit_segments)?;
        Ok((version, ScorePerformancePlanRoute { plan_id: plan_id.into(), default_realization,
            visits: projected.visits, visit_segments: projected.visit_segments, visit_parts }))
    })();
    result.map_err(|error| if error == ByteError::InvalidManifest { INVALID } else { error })
}

fn inspect_visit_parts(
    score: &HashMap<String, Json<'_>>, plan: &HashMap<String, Json<'_>>,
    visit_segments: &[Vec<OstfpPreparedSegment>],
) -> Result<Vec<Vec<ScoreVisitPart>>, ByteError> {
    let Some(Json::Array(tracks)) = score.get("tracks") else { return Err(INVALID) };
    let mut track_by_id = HashMap::new();
    for track in tracks {
        let track = object(track)?;
        let id = string(track, "id")?;
        if id.is_empty() || track_by_id.insert(id, track).is_some() { return Err(INVALID); }
    }
    let Some(Json::Array(visits)) = plan.get("visits") else { return Err(INVALID) };
    let mut result: Vec<Vec<ScoreVisitPart>> = (0..visits.len()).map(|_| Vec::new()).collect();
    let mut roles_by_track = HashMap::new();
    for visit in visits {
        let visit = object(visit)?;
        let ordinal = usize::try_from(visit_count(visit.get("ordinal"))?).map_err(|_| INVALID)?;
        let segments = visit_segments.get(ordinal).ok_or(INVALID)?;
        let output = result.get_mut(ordinal).ok_or(INVALID)?;
        let Some(Json::Array(parts)) = visit.get("parts") else { return Err(INVALID) };
        let mut seen_tracks = HashSet::new();
        for part in parts {
            let part = object(part)?;
            let track_id = string(part, "trackId")?;
            let track = track_by_id.get(&track_id).ok_or(ByteError::UnresolvedResource)?;
            let realization = string(part, "realization")?;
            if !seen_tracks.insert(track_id.clone()) || !matches!(realization.as_str(), "fixed" | "open" | "silent") {
                return Err(INVALID);
            }
            let role = part.get("role").map(|value| match value {
                Json::String(role) if !role.is_empty() => Ok(role.clone()),
                _ => Err(INVALID),
            }).transpose()?;
            let replaces_direction_ids = part.get("replacesDirectionIds").map(|value| {
                let Json::Array(ids) = value else { return Err(INVALID) };
                ids.iter().map(|value| match value {
                    Json::String(id) if !id.is_empty() => Ok(id.clone()),
                    _ => Err(INVALID),
                }).collect::<Result<Vec<_>, _>>()
            }).transpose()?;
            let mut replacements = HashSet::new();
            for id in replaces_direction_ids.iter().flatten() {
                if !replacements.insert(id.as_str()) { return Err(INVALID); }
            }
            let mut checked_replacements = HashSet::new();
            if let Some(role) = &role {
                let timed_roles = match roles_by_track.entry(track_id.clone()) {
                    Entry::Occupied(entry) => entry.into_mut(),
                    Entry::Vacant(entry) => entry.insert(inspect_timed_playing_roles(track)?),
                };
                for segment in segments {
                    let start = segment.source_start_tick;
                    let end = start + segment.duration_ticks;
                    let first = timed_roles.partition_point(|direction| direction.end <= start);
                    for direction in timed_roles[first..].iter().take_while(|direction| direction.start < end) {
                        if replacements.contains(direction.id.as_str()) {
                            checked_replacements.insert(direction.id.as_str());
                        } else if direction.role != *role {
                            return Err(INVALID);
                        }
                    }
                }
            }
            if checked_replacements.len() != replacements.len() { return Err(INVALID); }
            output.push(ScoreVisitPart { track_id, realization, role, replaces_direction_ids });
        }
    }
    Ok(result)
}

struct TimedPlayingRole {
    id: String,
    role: String,
    start: u64,
    end: u64,
}

fn inspect_timed_playing_roles(track: &HashMap<String, Json<'_>>) -> Result<Vec<TimedPlayingRole>, ByteError> {
    let Some(directions) = track.get("directions") else { return Ok(Vec::new()) };
    let Json::Array(directions) = directions else { return Err(INVALID) };
    let mut ids = HashSet::new();
    let mut roles = Vec::new();
    for direction in directions {
        let direction = object(direction)?;
        if string(direction, "type")? != "playingRole" { continue; }
        let (start, end) = visit_range(direction)?;
        let id = string(direction, "id")?;
        let params = object(direction.get("parameters").ok_or(INVALID)?)?;
        let role = string(params, "role")?;
        if id.is_empty() || role.is_empty() || !ids.insert(id.clone()) { return Err(INVALID); }
        roles.push(TimedPlayingRole { id, role, start, end });
    }
    roles.sort_unstable_by_key(|direction| direction.start);
    if roles.windows(2).any(|pair| pair[0].end > pair[1].start) { return Err(INVALID); }
    Ok(roles)
}

#[derive(Debug, PartialEq)]
pub struct ScoreOverview {
    pub version: String,
    pub title: String,
    pub primary_melody_track_id: Option<String>,
    pub melody_track_ids: Option<Vec<String>>,
    pub primary_lyric_document_id: Option<String>,
    pub special_tracks: Vec<ScoreSpecialTrackOverview>,
    pub ppq: u32,
    pub tempos: Vec<ScoreTempoOverview>,
    pub meters: Vec<ScoreMeterOverview>,
    pub sections: Vec<ScoreSectionOverview>,
    pub initial_key: Option<ScoreKeyOverview>,
    pub key_changes: Vec<ScoreKeyChangeOverview>,
    pub duration_ticks: Option<u64>,
    pub bar_origin_tick: Option<u64>,
    pub tracks: Vec<ScoreTrackOverview>,
}

#[derive(Debug, Eq, PartialEq)]
pub enum ScoreKeyState {
    Tonal { step: char, alter: i8, mode: String },
    Atonal,
    Unspecified,
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreKeyOverview {
    pub state: ScoreKeyState,
    pub label: Option<String>,
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreKeyChangeOverview {
    pub id: String,
    pub at_tick: u64,
    pub key: ScoreKeyOverview,
    pub label: Option<String>,
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreSpecialTrackOverview {
    pub id: String,
    pub name: String,
    pub target: ScoreSpecialTrackTarget,
}

#[derive(Debug, Eq, PartialEq)]
pub enum ScoreSpecialTrackTarget {
    Lyrics { document_id: String, voice_ids: Option<Vec<String>> },
    Vocal { voice_id: String, track_id: String, document_id: String },
    Chorus { member_track_ids: Vec<String> },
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
    pub name: Option<String>,
    pub enabled: bool,
    pub start_tick: u64,
    pub duration_ticks: u64,
    pub note_count: usize,
    pub notes: Vec<ScoreNoteOverview>,
}

#[derive(Debug, Eq, PartialEq)]
pub enum ScoreNoteTarget {
    Pitch(u8),
    SoundSlot(String),
}

#[derive(Debug, Eq, PartialEq)]
pub struct ScoreNoteOverview {
    pub id: String,
    pub relative_start_tick: i64,
    pub start_tick: u64,
    pub duration_ticks: u64,
    pub target: ScoreNoteTarget,
    pub velocity: Option<u8>,
    pub enabled: bool,
}

const INVALID: ByteError = ByteError::InvalidStructure;

/// Read a limited Score projection for display. The supplied original bytes are preserved.
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError> {
    inspect_score_bytes(score.as_bytes())
}

/// Elapsed seconds for a display selection over the half-open source-tick range [start_tick, end_tick).
/// Uses the authored tempo in effect at each tick. Performance-plan repeats are outside this clock.
pub fn elapsed_score_seconds(score: &ScoreOverview, start_tick: u64, end_tick: u64) -> Result<f64, ByteError> {
    if start_tick > end_tick || end_tick > MAX_SAFE_COUNT {
        return Err(ByteError::InvalidArgument);
    }
    if !(1..=960_000).contains(&score.ppq) {
        return Err(ByteError::InvalidStructure);
    }
    let mut previous_tick = None;
    for tempo in &score.tempos {
        if tempo.at_tick > MAX_SAFE_COUNT || previous_tick.is_some_and(|tick| tick >= tempo.at_tick)
            || !(tempo.bpm > 0.0 && tempo.bpm <= 1000.0) {
            return Err(ByteError::InvalidStructure);
        }
        previous_tick = Some(tempo.at_tick);
    }
    if start_tick == end_tick {
        return Ok(0.0);
    }

    let next = score.tempos.partition_point(|tempo| tempo.at_tick <= start_tick);
    let mut bpm = score.tempos[..next].last().ok_or(ByteError::UnresolvedResource)?.bpm;
    let segment_seconds = |ticks: u64, bpm: f64| (60.0 * ticks as f64 / f64::from(score.ppq)) / bpm;
    let mut cursor = start_tick;
    let mut seconds = 0.0;
    for tempo in score.tempos[next..].iter().take_while(|tempo| tempo.at_tick < end_tick) {
        seconds += segment_seconds(tempo.at_tick - cursor, bpm);
        cursor = tempo.at_tick;
        bpm = tempo.bpm;
    }
    seconds += segment_seconds(end_tick - cursor, bpm);
    if !seconds.is_finite() {
        return Err(ByteError::ResourceLimit);
    }
    Ok(seconds)
}

pub(crate) fn inspect_score_bytes(bytes: &[u8]) -> Result<ScoreOverview, ByteError> {
    inspect(bytes).map_err(|error| match error {
        ByteError::InvalidManifest => INVALID,
        other => other,
    })
}

#[cfg(test)]
mod tests {
    #[test]
    fn checks_baseline_visit_part_ownership_and_replacements() {
        let input = r#"{"format":"OSTF","version":"5.4.0","timeline":{"duration":960},
          "tracks":[{"id":"lead","directions":[{"id":"timed-role","type":"playingRole","start":0,"duration":480,"parameters":{"role":"solo"}}]}],
          "performancePlans":[{"id":"plan","mode":"orderedFinite","defaultRealization":"fixed","visits":[
            {"id":"second","ordinal":1,"sourceRange":{"start":480,"duration":480},
             "parts":[{"trackId":"lead","realization":"open","role":"support","replacesDirectionIds":[]}]},
            {"id":"first","ordinal":0,"sourceRange":{"start":0,"duration":480},
             "parts":[{"trackId":"lead","realization":"fixed","role":"support","replacesDirectionIds":["timed-role"]}]}
          ]}]}"#;
        let inspect = |value: &str| {
            inspect_score_performance_plan_route(&ByteSequence::capture(value.as_bytes(), 4096).unwrap(), "plan")
        };
        let route = inspect(input).unwrap();
        assert_eq!(route.visit_parts[0][0].replaces_direction_ids, Some(vec!["timed-role".into()]));
        assert_eq!(route.visit_parts[1][0].replaces_direction_ids, Some(vec![]));
        let reversed_sections = input
            .replace(r#""timeline":{"duration":960}"#,
                r#""timeline":{"duration":960,"sections":[{"id":"a","start":0,"duration":240},{"id":"b","start":240,"duration":240}]}"#)
            .replace(r#""sourceRange":{"start":0,"duration":480}"#, r#""sourceSectionIds":["b","a"]"#);
        let section_route = inspect(&reversed_sections).unwrap();
        assert_eq!(section_route.visit_parts, route.visit_parts);
        assert_eq!(section_route.visit_segments[0], vec![
            OstfpPreparedSegment { source_start_tick: 240, performance_start_tick: 0, duration_ticks: 240 },
            OstfpPreparedSegment { source_start_tick: 0, performance_start_tick: 240, duration_ticks: 240 },
        ]);
        assert_eq!(inspect(&input.replace(r#""trackId":"lead""#, r#""trackId":"missing""#)),
            Err(ByteError::UnresolvedResource));
        assert_eq!(inspect(&input.replace(r#"["timed-role"]"#, "[]")), Err(INVALID));
        assert_eq!(inspect(&input.replace(r#""replacesDirectionIds":[]"#, r#""replacesDirectionIds":["timed-role"]"#)),
            Err(INVALID));
        for (id, start) in [("other-role", 479), ("timed-role", 480)] {
            let extra = format!(r#",{{"id":"{id}","type":"playingRole","start":{start},"duration":1,"parameters":{{"role":"solo"}}}}]"#);
            let invalid = input.replace(r#""role":"solo"}}]"#, &format!(r#""role":"solo"}}}}{extra}"#));
            assert_ne!(invalid, input);
            assert!(parse(invalid.as_bytes()).is_ok());
            assert_eq!(inspect(&invalid), Err(INVALID));
        }
    }

    use super::*;

    #[test]
    fn preserves_authored_key_modes_and_rejects_mixed_states() {
        let key = parse(br#"{"state":"tonal","tonic":{"step":"G","alter":-1},"mode":"authored-mode"}"#).unwrap();
        assert_eq!(key_overview(&key).unwrap().state, ScoreKeyState::Tonal {
            step: 'G', alter: -1, mode: "authored-mode".into(),
        });
        for value in [
            r#"{"state":"atonal","mode":"minor"}"#,
            r#"{"state":"tonal","tonic":{"step":"G","alter":3},"mode":"major"}"#,
        ] {
            assert_eq!(key_overview(&parse(value.as_bytes()).unwrap()), Err(INVALID));
        }
    }

    #[test]
    fn checks_vocal_event_order_and_curve_gate() {
        let note = ScoreNoteOverview { id: "n".into(), relative_start_tick: 5, start_tick: 15,
            duration_ticks: 10, target: ScoreNoteTarget::Pitch(60), velocity: None, enabled: true };
        let clip = ScoreClipOverview { id: "c".into(), name: None, enabled: true,
            start_tick: 10, duration_ticks: 30, note_count: 1, notes: vec![note] };
        let notes = HashMap::from([("n", &clip.notes[0])]);
        for (value, expected) in [
            (r#"{"phonemeEvents":[{"start":-4,"duration":5},{"start":-4,"duration":6}]}"#, Ok(())),
            (r#"{"phonemeEvents":[{"start":-4,"duration":5,"order":0},{"start":-4,"duration":6,"order":-1}]}"#, Ok(())),
            (r#"{"phonemeEvents":[{"start":0,"duration":5},{"start":0,"duration":6,"order":1}]}"#, Err(INVALID)),
            (r#"{"phonemeEvents":[{"start":0,"duration":5,"order":1},{"start":0,"duration":6,"order":1}]}"#, Err(INVALID)),
            (r#"{"breathEvents":[{"start":28,"duration":3}]}"#, Err(INVALID)),
            (r#"{"pitchCurves":[{"targetNoteId":"n","unit":"cents","interpolation":"linear","points":[{"at":5,"value":0},{"at":14,"value":-80}]}]}"#, Ok(())),
            (r#"{"pitchCurves":[{"targetNoteId":"n","unit":"cents","interpolation":"step","points":[{"at":15,"value":0}]}]}"#, Err(INVALID)),
            (r#"{"expressionCurves":[{"parameter":"tension","interpolation":"step","points":[{"at":9,"value":0},{"at":9,"value":1}]}]}"#, Err(INVALID)),
            (r#"{"expressionCurves":[{"parameter":"tension","interpolation":"step","points":[{"at":9,"value":1.2}]}]}"#, Err(INVALID)),
            (r#"{"breathEvents":[{"start":5,"duration":3,"intensity":-0.1}]}"#, Err(INVALID)),
        ] {
            let value = parse(value.as_bytes()).unwrap();
            assert_eq!(check_vocal_timing(object(&value).unwrap(), &clip, &notes), expected);
        }
    }

    #[test]
    fn checks_vocal_event_reference_types() {
        let document = "doc".to_owned();
        let units = HashMap::from([("unit".to_owned(), &document)]);
        let owned = HashSet::from(["pitched", "slot"]);
        let pitched = HashSet::from(["pitched"]);
        for (json, expected) in [
            (r#"{"pitchCurves":[{"id":"c","targetNoteId":"pitched"}]}"#, Ok(())),
            (r#"{"pitchCurves":[{"id":"c","targetNoteId":"slot"}]}"#, Err(INVALID)),
            (r#"{"expressionCurves":[{"id":"c","targetNoteId":"unowned"}]}"#, Err(ByteError::UnresolvedResource)),
            (r#"{"phonemeEvents":[{"id":"e","unitId":"missing"}]}"#, Err(ByteError::UnresolvedResource)),
        ] {
            let value = parse(json.as_bytes()).unwrap();
            assert_eq!(check_vocal_event_refs(object(&value).unwrap(), &document, &units, &owned, &pitched,
                &mut HashSet::new()), expected);
        }
    }

    #[test]
    fn elapsed_seconds_follow_authored_tempos_at_selection_boundaries() {
        let data = br#"{"format":"OSTF","version":"6.0.0","ppq":480,"song":{"title":"Three beats"},
            "timeline":{"tempoChanges":[{"at":0,"bpm":120},{"at":480,"bpm":60},{"at":960,"bpm":240}],
            "meterChanges":[{"at":0,"numerator":4,"denominator":4}],"sections":[]},
            "tracks":[],"soundSlots":[],"lyrics":{"documents":[],"phrases":[],"units":[],"alignments":[]},"resources":[]}"#;
        let mut score = inspect_score_overview(&ByteSequence::capture(data, 4096).unwrap()).unwrap();
        for (start, end, seconds) in [(0, 1440, 1.75), (240, 720, 0.75), (480, 960, 1.0), (960, 960, 0.0)] {
            assert_eq!(elapsed_score_seconds(&score, start, end), Ok(seconds));
        }
        assert_eq!(elapsed_score_seconds(&score, 480, 0), Err(ByteError::InvalidArgument));
        assert_eq!(elapsed_score_seconds(&score, 0, MAX_SAFE_COUNT + 1), Err(ByteError::InvalidArgument));
        score.tempos[0].at_tick = 120;
        assert_eq!(elapsed_score_seconds(&score, 0, 480), Err(ByteError::UnresolvedResource));
        score.tempos[2].at_tick = 480;
        assert_eq!(elapsed_score_seconds(&score, 120, 120), Err(ByteError::InvalidStructure));
        score.tempos.clear();
        assert_eq!(elapsed_score_seconds(&score, 0, 0), Ok(0.0));
        assert_eq!(elapsed_score_seconds(&score, 0, 1), Err(ByteError::UnresolvedResource));
        score.tempos.push(ScoreTempoOverview { at_tick: 0, bpm: f64::from_bits(1) });
        assert_eq!(elapsed_score_seconds(&score, 0, 480), Err(ByteError::ResourceLimit));
        score.tempos[0].bpm = f64::NAN;
        assert_eq!(elapsed_score_seconds(&score, 0, 480), Err(ByteError::InvalidStructure));
        score.ppq = 0;
        score.tempos.clear();
        assert_eq!(elapsed_score_seconds(&score, 0, 0), Err(ByteError::InvalidStructure));
    }

    #[test]
    fn reads_bounded_score_overview() {
        let data = r#"{"format":"OSTF","version":"5.4.0","ppq":960,"song":{"title":"春","primaryMelodyTrackId":"t","melodyTrackIds":["t"],"primaryLyricDocumentId":"ly"},
            "timeline":{"tempoChanges":[{"at":0,"bpm":120}],"meterChanges":[{"at":0,"numerator":7,"denominator":8,"beatGroups":[2,2,3]}],
            "sections":[{"id":"s","name":"Intro","start":0,"duration":480}],"duration":480,"barOrigin":0},
            "soundSlots":[{"id":"kick"}],
            "lyrics":{"documents":[{"id":"ly"},{"id":"other-ly"}],"phrases":[{"id":"ph","documentId":"ly"}],
              "units":[{"id":"u","phraseId":"ph"}],"alignments":[{"id":"al","unitIds":["u"],"noteIds":["n"],"voiceId":"v"}],
              "voices":[{"id":"v","trackId":"t","documentId":"ly"}]},
            "resources":[{"id":"res"}],"harmony":{"chords":[{"id":"chord"}]},
            "specialTracks":{"profileVersion":"1.0.0","id":"sp","tracks":[
              {"id":"ch","name":"Choir","kind":"chorus","memberTrackIds":["vt"]},
              {"id":"vt","name":"Voice","kind":"vocal","voiceId":"v"}
            ]},
            "tracks":[{"id":"t","name":"Lead","clips":[{"id":"c","name":"Pickup","enabled":false,"start":40,"duration":120,
              "vocalPerformances":[{"id":"vp","voiceId":"v","noteIds":["n"]}],"notes":[
              {"id":"n","start":-10,"duration":20,"soundSlotId":"kick","velocity":100,"enabled":false}
            ]}]}]}"#;
        let original = ByteSequence::capture(data.as_bytes(), 4096).unwrap();
        let overview = inspect_score_overview(&original).unwrap();
        assert_eq!(overview.title, "春");
        assert_eq!(overview.primary_lyric_document_id.as_deref(), Some("ly"));
        assert_eq!(overview.special_tracks[1].target, ScoreSpecialTrackTarget::Vocal {
            voice_id: "v".into(), track_id: "t".into(), document_id: "ly".into(),
        });
        assert_eq!(overview.primary_melody_track_id.as_deref(), Some("t"));
        assert_eq!(overview.melody_track_ids, Some(vec!["t".into()]));
        assert_eq!(overview.meters[0].beat_groups.as_deref(), Some(&[2, 2, 3][..]));
        assert_eq!(overview.sections[0].duration_ticks, 480);
        assert_eq!(overview.duration_ticks, Some(480));
        assert_eq!(overview.bar_origin_tick, Some(0));
        assert_eq!(overview.tracks[0].clips[0].start_tick, 40);
        assert_eq!(overview.tracks[0].clips[0].name.as_deref(), Some("Pickup"));
        assert!(!overview.tracks[0].clips[0].enabled);
        let note = &overview.tracks[0].clips[0].notes[0];
        assert_eq!(note.start_tick, 30);
        assert_eq!(note.target, ScoreNoteTarget::SoundSlot("kick".into()));
        assert_eq!(note.velocity, Some(100));
        assert!(!note.enabled);
        assert_eq!(inspect_score_bytes(data.replace("\"soundSlotId\":\"kick\"", "\"soundSlotId\":\"missing\"").as_bytes()),
            Err(ByteError::UnresolvedResource));
        let duplicate = data.replace("]}]}]}", r#"]},{"id":"c2","start":0,"duration":80,
            "notes":[{"id":"n","start":0,"duration":20,"pitch":64}]}]}]}"#);
        assert_ne!(duplicate, data);
        let distinct = duplicate.replace(r#""id":"n","start":0"#, r#""id":"n2","start":0"#);
        assert!(inspect_score_bytes(distinct.as_bytes()).is_ok());
        assert_eq!(inspect_score_bytes(duplicate.as_bytes()), Err(INVALID));
        assert_eq!(inspect_score_bytes(data.replace("\"primaryMelodyTrackId\":\"t\"", "\"primaryMelodyTrackId\":\"n\"").as_bytes()),
            Err(ByteError::UnresolvedResource));
        assert_eq!(inspect_score_bytes(data.replace("\"primaryLyricDocumentId\":\"ly\"", "\"primaryLyricDocumentId\":\"ph\"").as_bytes()),
            Err(ByteError::UnresolvedResource));
        for (from, to) in [("\"phraseId\":\"ph\"", "\"phraseId\":\"ly\""),
            ("\"memberTrackIds\":[\"vt\"]", "\"memberTrackIds\":[\"t\"]"),
            ("\"id\":\"vp\",\"voiceId\":\"v\"", "\"id\":\"vp\",\"voiceId\":\"t\""),
            ("\"noteIds\":[\"n\"]", "\"noteIds\":[\"t\"]"), ("\"trackId\":\"t\"", "\"trackId\":\"n\"")] {
            assert_eq!(inspect_score_bytes(data.replace(from, to).as_bytes()), Err(ByteError::UnresolvedResource));
        }
        assert_eq!(original.as_bytes(), data.as_bytes());
        for (from, to) in [("\"at\":0", "\"at\":1"), ("\"duration\":120", "\"duration\":0"),
            ("\"denominator\":8", "\"denominator\":3"), ("[2,2,3]", "[2,3]"),
            ("\"melodyTrackIds\":[\"t\"]", "\"melodyTrackIds\":[]"),
            ("\"melodyTrackIds\":[\"t\"]", "\"melodyTrackIds\":[\"t\",\"t\"]"),
            ("\"id\":\"s\"", "\"id\":\"n\""),
            ("\"id\":\"res\"", "\"id\":\"ly\""),
            ("\"id\":\"ph\"", "\"id\":\"t\""),
            ("\"id\":\"v\",\"trackId\":\"t\",\"documentId\":\"ly\"",
             "\"id\":\"v\",\"trackId\":\"t\",\"documentId\":\"other-ly\""),
            ("\"unitIds\":[\"u\"]", "\"unitIds\":[\"u\",\"u\"]"),
            ("\"memberTrackIds\":[\"vt\"]", "\"memberTrackIds\":[\"vt\",\"vt\"]"),
            ("\"id\":\"chord\"", "\"id\":\"ch\""),
            ("\"id\":\"s\"", "\"id\":\"\"")] {
            assert_eq!(inspect_score_bytes(data.replace(from, to).as_bytes()), Err(INVALID));
        }
    }
}

pub(crate) fn clock_fields<'a, 'b>(
    root: &'b HashMap<String, Json<'a>>,
) -> Result<(String, u64, &'b [Json<'a>]), ByteError> {
    let version = string(root, "version")?;
    if string(root, "format")? != "OSTF" || !matches!(version.as_str(), "5.4.0" | "6.0.0") {
        return Err(ByteError::UnsupportedFormat);
    }
    let ppq = visit_count(root.get("ppq"))?;
    if !(1..=960_000).contains(&ppq) { return Err(INVALID); }
    let timeline = object(root.get("timeline").ok_or(INVALID)?)?;
    match timeline.get("tempoChanges") {
        Some(Json::Array(changes)) if !changes.is_empty() => Ok((version, ppq, changes)),
        _ => Err(INVALID),
    }
}

pub(crate) fn tempo_change<'a>(change: &Json<'a>, previous: Option<u64>) -> Result<(u64, &'a str), ByteError> {
    let change = object(change)?;
    let at = visit_count(change.get("at"))?;
    if previous.map_or(at != 0, |tick| at <= tick) { return Err(INVALID); }
    match change.get("bpm") {
        Some(Json::Number(token)) => Ok((at, token)),
        _ => Err(INVALID),
    }
}

fn inspect(bytes: &[u8]) -> Result<ScoreOverview, ByteError> {
    let root = parse(bytes)?;
    let root = object(&root)?;
    let (version, ppq, changes) = clock_fields(root)?;
    let song = object(root.get("song").ok_or(INVALID)?)?;
    let title = string(song, "title")?;
    let timeline = object(root.get("timeline").ok_or(INVALID)?)?;
    let mut tempos: Vec<ScoreTempoOverview> = Vec::with_capacity(changes.len());
    for change in changes {
        let (at_tick, token) = tempo_change(change, tempos.last().map(|tempo| tempo.at_tick))?;
        let bpm: f64 = token.parse().map_err(|_| INVALID)?;
        if !(bpm > 0.0 && bpm <= 1000.0) { return Err(INVALID); }
        tempos.push(ScoreTempoOverview { at_tick, bpm });
    }
    let Some(Json::Array(rows)) = root.get("tracks") else { return Err(INVALID) };
    let Some(Json::Array(slots)) = root.get("soundSlots") else { return Err(INVALID) };
    let mut slot_ids = HashSet::new();
    for slot in slots {
        let id = string(object(slot)?, "id")?;
        if id.is_empty() || !slot_ids.insert(id) { return Err(INVALID); }
    }
    let mut track_ids = HashSet::new();
    let mut note_tracks = HashMap::new();
    let mut entity_ids = slot_ids.clone();
    let mut tracks = Vec::with_capacity(rows.len());
    for row in rows {
        let row = object(row)?;
        let id = string(row, "id")?;
        if id.is_empty() || !entity_ids.insert(id.clone()) { return Err(INVALID); }
        track_ids.insert(id.clone());
        let name = string(row, "name")?;
        let Some(Json::Array(clip_rows)) = row.get("clips") else { return Err(INVALID) };
        let mut clips = Vec::with_capacity(clip_rows.len());
        for clip in clip_rows {
            let clip = object(clip)?;
            let id = string(clip, "id")?;
            if id.is_empty() || !entity_ids.insert(id.clone()) { return Err(INVALID); }
            let name = clip.contains_key("name").then(|| string(clip, "name")).transpose()?;
            let enabled = enabled_field(clip)?;
            let (start_tick, end) = visit_range(clip)?;
            let Some(Json::Array(notes)) = clip.get("notes") else { return Err(INVALID) };
            let notes = notes.iter().map(|note| note_overview(object(note)?, start_tick, &slot_ids))
                .collect::<Result<Vec<_>, _>>()?;
            for note in &notes {
                if !entity_ids.insert(note.id.clone()) { return Err(INVALID); }
                note_tracks.insert(note.id.clone(), tracks.len());
            }
            clips.push(ScoreClipOverview { id, name, enabled, start_tick, duration_ticks: end - start_tick,
                note_count: notes.len(), notes });
        }
        tracks.push(ScoreTrackOverview { id, name, clips });
    }
    let meters = meters(timeline)?;
    let sections = sections(timeline)?;
    for section in &sections {
        if !entity_ids.insert(section.id.clone()) { return Err(INVALID); }
    }
    let initial_key = song.get("key").map(key_overview).transpose()?;
    let mut key_changes = Vec::new();
    for change in collection(timeline.get("keyChanges"))? {
        let change = object(change)?;
        let id = string(change, "id")?;
        let at_tick = visit_count(change.get("at"))?;
        if id.is_empty() || !entity_ids.insert(id.clone()) || at_tick == 0 { return Err(INVALID); }
        let key = key_overview(change.get("key").ok_or(INVALID)?)?;
        let label = change.contains_key("label").then(|| string(change, "label")).transpose()?;
        key_changes.push(ScoreKeyChangeOverview { id, at_tick, key, label });
    }
    let (primary_lyric_document_id, special_tracks) = check_lyrics(root, song, &mut entity_ids, &tracks, &note_tracks)?;
    for id in collection_ids(root.get("resources"))? {
        if !entity_ids.insert(id) { return Err(INVALID); }
    }
    let primary_melody_track_id = song.contains_key("primaryMelodyTrackId")
        .then(|| string(song, "primaryMelodyTrackId")).transpose()?;
    if primary_melody_track_id.as_ref().is_some_and(|id| !track_ids.contains(id)) {
        return Err(ByteError::UnresolvedResource);
    }
    let melody_track_ids = song.get("melodyTrackIds").map(|values| {
        let Json::Array(values) = values else { return Err(INVALID) };
        let mut seen = HashSet::new();
        let mut ids = Vec::with_capacity(values.len());
        for value in values {
            let Json::String(id) = value else { return Err(INVALID) };
            if !track_ids.contains(id) { return Err(ByteError::UnresolvedResource); }
            if !seen.insert(id) { return Err(INVALID); }
            ids.push(id.clone());
        }
        if primary_melody_track_id.as_ref().is_some_and(|id| !seen.contains(id)) {
            return Err(INVALID);
        }
        Ok(ids)
    }).transpose()?;
    let optional_tick = |key| timeline.get(key).map(|value| visit_count(Some(value))).transpose();
    Ok(ScoreOverview { version, title, primary_melody_track_id, melody_track_ids, primary_lyric_document_id, special_tracks,
        ppq: ppq as u32, tempos, meters, sections, initial_key, key_changes,
        duration_ticks: optional_tick("duration")?, bar_origin_tick: optional_tick("barOrigin")?, tracks })
}

fn key_overview(value: &Json<'_>) -> Result<ScoreKeyOverview, ByteError> {
    let key = object(value)?;
    let state = match string(key, "state")?.as_str() {
        "tonal" => {
            let tonic = object(key.get("tonic").ok_or(INVALID)?)?;
            let step = string(tonic, "step")?;
            let alter = score_integer(tonic.get("alter"))?;
            let mode = string(key, "mode")?;
            if step.len() != 1 || !matches!(step.as_bytes()[0], b'A'..=b'G') ||
                !(-2..=2).contains(&alter) || mode.is_empty()
            {
                return Err(INVALID);
            }
            ScoreKeyState::Tonal { step: step.as_bytes()[0] as char, alter: alter as i8, mode }
        }
        value @ ("atonal" | "unspecified") if !key.contains_key("tonic") && !key.contains_key("mode") => {
            if value == "atonal" {
                ScoreKeyState::Atonal
            } else {
                ScoreKeyState::Unspecified
            }
        }
        _ => return Err(INVALID),
    };
    let label = key.contains_key("label").then(|| string(key, "label")).transpose()?;
    Ok(ScoreKeyOverview { state, label })
}

fn check_lyrics(
    root: &HashMap<String, Json<'_>>, song: &HashMap<String, Json<'_>>, entity_ids: &mut HashSet<String>,
    tracks: &[ScoreTrackOverview], note_tracks: &HashMap<String, usize>,
) -> Result<(Option<String>, Vec<ScoreSpecialTrackOverview>), ByteError> {
    let primary = song.contains_key("primaryLyricDocumentId")
        .then(|| string(song, "primaryLyricDocumentId")).transpose()?;
    let empty_lyrics = HashMap::new();
    let lyrics = root.get("lyrics").map(object).transpose()?.unwrap_or(&empty_lyrics);
    let documents: HashSet<_> = collection_ids(lyrics.get("documents"))?.into_iter().collect();
    if primary.as_ref().is_some_and(|id| !documents.contains(id)) {
        return Err(ByteError::UnresolvedResource);
    }
    for field in ["documents", "phrases", "units", "alignments", "voices"] {
        for id in collection_ids(lyrics.get(field))? {
            if !entity_ids.insert(id) { return Err(INVALID); }
        }
    }
    let track_indices: HashMap<_, _> = tracks.iter().enumerate().map(|(index, track)| (track.id.as_str(), index)).collect();
    let mut phrases = HashMap::new();
    for phrase in collection(lyrics.get("phrases"))? {
        let phrase = object(phrase)?;
        let document_id = string(phrase, "documentId")?;
        if !documents.contains(&document_id) { return Err(ByteError::UnresolvedResource); }
        phrases.insert(string(phrase, "id")?, document_id);
    }
    let mut units = HashMap::new();
    for unit in collection(lyrics.get("units"))? {
        let unit = object(unit)?;
        let document_id = phrases.get(&string(unit, "phraseId")?).ok_or(ByteError::UnresolvedResource)?;
        units.insert(string(unit, "id")?, document_id);
    }
    let mut voices = HashMap::new();
    for voice in collection(lyrics.get("voices"))? {
        let voice = object(voice)?;
        let document_id = string(voice, "documentId")?;
        if !documents.contains(&document_id) { return Err(ByteError::UnresolvedResource); }
        let track = *track_indices.get(string(voice, "trackId")?.as_str()).ok_or(ByteError::UnresolvedResource)?;
        voices.insert(string(voice, "id")?, (document_id, track));
    }
    let mut aligned_notes = HashMap::<String, HashSet<&str>>::new();
    for alignment in collection(lyrics.get("alignments"))? {
        let alignment = object(alignment)?;
        let voice_id = alignment.contains_key("voiceId").then(|| string(alignment, "voiceId")).transpose()?;
        let owner = voice_id.as_ref().map(|id| voices.get(id).ok_or(ByteError::UnresolvedResource)).transpose()?;
        for id in reference_list(alignment, "unitIds")? {
            let document_id = *units.get(id).ok_or(ByteError::UnresolvedResource)?;
            if owner.is_some_and(|(expected, _)| expected != document_id) { return Err(INVALID); }
        }
        let notes = reference_list(alignment, "noteIds")?;
        for id in &notes {
            let track = *note_tracks.get(*id).ok_or(ByteError::UnresolvedResource)?;
            if owner.is_some_and(|(_, expected)| *expected != track) { return Err(INVALID); }
        }
        if let Some(voice_id) = voice_id {
            aligned_notes.entry(voice_id).or_default().extend(notes);
        }
    }
    for (track_index, track) in collection(root.get("tracks"))?.iter().enumerate() {
        for (clip_index, clip) in collection(object(track)?.get("clips"))?.iter().enumerate() {
            let performances = collection(object(clip)?.get("vocalPerformances"))?;
            if performances.is_empty() { continue; }
            let clip = &tracks[track_index].clips[clip_index];
            let local_notes: HashSet<_> = clip.notes.iter()
                .map(|note| note.id.as_str()).collect();
            let pitched_notes: HashSet<_> = clip.notes.iter()
                .filter(|note| matches!(note.target, ScoreNoteTarget::Pitch(_)))
                .map(|note| note.id.as_str()).collect();
            let note_index: HashMap<_, _> = clip.notes.iter().map(|note| (note.id.as_str(), note)).collect();
            let mut clip_voices = HashSet::new();
            for performance in performances {
                let performance = object(performance)?;
                let id = string(performance, "id")?;
                if id.is_empty() || !entity_ids.insert(id) { return Err(INVALID); }
                let voice_id = string(performance, "voiceId")?;
                let (voice_document, voice_track) = voices.get(&voice_id).ok_or(ByteError::UnresolvedResource)?;
                if *voice_track != track_index || !clip_voices.insert(voice_id.clone()) { return Err(INVALID); }
                let aligned = aligned_notes.get(&voice_id);
                let owned = if performance.contains_key("noteIds") {
                    let explicit = reference_list(performance, "noteIds")?;
                    if !explicit.is_subset(&local_notes) { return Err(ByteError::UnresolvedResource); }
                    if aligned.is_some_and(|aligned| {
                        local_notes.intersection(aligned).any(|id| !explicit.contains(id))
                    }) {
                        return Err(INVALID);
                    }
                    explicit
                } else {
                    aligned.iter().flat_map(|ids| local_notes.intersection(ids).copied()).collect()
                };
                check_vocal_event_refs(performance, voice_document, &units, &owned, &pitched_notes, entity_ids)?;
                check_vocal_timing(performance, clip, &note_index)?;
            }
        }
    }
    Ok((primary, special_tracks(root, &documents, &voices, tracks, entity_ids)?))
}

fn special_tracks(
    root: &HashMap<String, Json<'_>>, documents: &HashSet<String>,
    voices: &HashMap<String, (String, usize)>, tracks: &[ScoreTrackOverview], entity_ids: &mut HashSet<String>,
) -> Result<Vec<ScoreSpecialTrackOverview>, ByteError> {
    let Some(profile) = root.get("specialTracks") else { return Ok(Vec::new()) };
    let profile = object(profile)?;
    let id = string(profile, "id")?;
    if string(profile, "profileVersion")? != "1.0.0" || id.is_empty() || !entity_ids.insert(id.clone()) {
        return Err(INVALID);
    }
    let Some(Json::Array(rows)) = profile.get("tracks") else { return Err(INVALID) };
    let mut special_ids = HashSet::from([id]);
    let mut vocal_ids = HashSet::new();
    let mut declared_voices = HashSet::new();
    let mut overview = Vec::with_capacity(rows.len());
    for row in rows {
        let row = object(row)?;
        let id = string(row, "id")?;
        if id.is_empty() || !entity_ids.insert(id.clone()) { return Err(INVALID); }
        special_ids.insert(id.clone());
        let target = match string(row, "kind")?.as_str() {
            "lyrics" => {
                let document_id = string(row, "documentId")?;
                if !documents.contains(&document_id) { return Err(ByteError::UnresolvedResource); }
                let voice_ids = if row.contains_key("voiceIds") {
                    let ids = ordered_references(row, "voiceIds")?;
                    for id in &ids {
                        let (actual, _) = voices.get(*id).ok_or(ByteError::UnresolvedResource)?;
                        if actual != &document_id { return Err(INVALID); }
                    }
                    Some(ids.into_iter().map(str::to_owned).collect())
                } else { None };
                ScoreSpecialTrackTarget::Lyrics { document_id, voice_ids }
            }
            "vocal" => {
                let voice_id = string(row, "voiceId")?;
                let (document_id, track_index) = voices.get(&voice_id).ok_or(ByteError::UnresolvedResource)?;
                if !declared_voices.insert(voice_id.clone()) { return Err(INVALID); }
                vocal_ids.insert(id.clone());
                ScoreSpecialTrackTarget::Vocal { voice_id, track_id: tracks[*track_index].id.clone(),
                    document_id: document_id.clone() }
            }
            "chorus" => ScoreSpecialTrackTarget::Chorus {
                member_track_ids: ordered_references(row, "memberTrackIds")?.into_iter().map(str::to_owned).collect(),
            },
            _ => return Err(INVALID),
        };
        overview.push(ScoreSpecialTrackOverview { id, name: string(row, "name")?, target });
    }
    for track in &overview {
        if let ScoreSpecialTrackTarget::Chorus { member_track_ids } = &track.target {
            if !member_track_ids.iter().all(|id| vocal_ids.contains(id)) { return Err(ByteError::UnresolvedResource); }
        }
    }
    check_special_id_collisions(root, &special_ids)?;
    Ok(overview)
}

fn check_special_id_collisions(
    root: &HashMap<String, Json<'_>>, special_ids: &HashSet<String>,
) -> Result<(), ByteError> {
    let check = |value: &HashMap<String, Json<'_>>| {
        if matches!(value.get("id"), Some(Json::String(id)) if special_ids.contains(id)) {
            return Err(INVALID);
        }
        Ok(())
    };
    let check_fields = |owner: &HashMap<String, Json<'_>>, fields: &[&str]| {
        for field in fields {
            for row in collection(owner.get(*field))? { check(object(row)?)?; }
        }
        Ok(())
    };
    check_fields(root, &["drumKits", "contributors", "takeGroups", "ensembleInteractions", "performancePlans"])?;
    for (container, fields) in [
        ("timeline", &["keyChanges"][..]), ("harmony", &["chords", "scales"][..]),
        ("midi", &["buses"][..]), ("song", &["alternateTitles", "credits", "genres", "moods"][..]),
        ("provenance", &["records"][..]), ("presentation", &["roleDefinitions"][..]),
        ("phraseLibrary", &["templates", "instances"][..]), ("generation", &["processes"][..]),
    ] {
        if let Some(owner) = root.get(container) { check_fields(object(owner)?, fields)?; }
    }
    if let Some(scale) = root.get("song").map(object).transpose()?.and_then(|song| song.get("scale")) {
        check(object(scale)?)?;
    }
    if let Some(choices) = root.get("clipChoices") {
        for group in collection(object(choices)?.get("groups"))? {
            let group = object(group)?;
            check(group)?;
            check_fields(group, &["candidates"])?;
        }
    }
    for plan in collection(root.get("performancePlans"))? {
        check_fields(object(plan)?, &["visits"])?;
    }
    for track in collection(root.get("tracks"))? {
        let track = object(track)?;
        check_fields(track, &["directions"])?;
        for clip in collection(track.get("clips"))? {
            check_fields(object(clip)?, &["midiEvents"])?;
        }
    }
    Ok(())
}

fn check_vocal_timing(
    performance: &HashMap<String, Json<'_>>, clip: &ScoreClipOverview,
    notes: &HashMap<&str, &ScoreNoteOverview>,
) -> Result<(), ByteError> {
    let mut phoneme_orders = HashMap::<i64, (bool, HashSet<i64>)>::new();
    for field in ["phonemeEvents", "techniques", "breathEvents"] {
        for event in collection(performance.get(field))? {
            let event = object(event)?;
            let start = score_integer(event.get("start"))?;
            let duration = visit_count(event.get("duration"))? as i64;
            if start < -(clip.start_tick as i64) || duration == 0 || start + duration > clip.duration_ticks as i64 {
                return Err(INVALID);
            }
            if field != "phonemeEvents" && event.contains_key("intensity") {
                vocal_value(event.get("intensity"), true)?;
            }
            if field == "phonemeEvents" {
                let (omitted, orders) = phoneme_orders.entry(start).or_default();
                if event.contains_key("order") {
                    if *omitted || !orders.insert(score_integer(event.get("order"))?) { return Err(INVALID); }
                } else {
                    if !orders.is_empty() { return Err(INVALID); }
                    *omitted = true;
                }
            }
        }
    }
    for field in ["pitchCurves", "expressionCurves"] {
        for curve in collection(performance.get(field))? {
            let curve = object(curve)?;
            if !matches!(string(curve, "interpolation")?.as_str(), "step" | "linear") {
                return Err(INVALID);
            }
            let pitch_gate = if field == "pitchCurves" {
                if string(curve, "unit")? != "cents" { return Err(INVALID); }
                let target = string(curve, "targetNoteId")?;
                let note = notes.get(target.as_str()).ok_or(ByteError::UnresolvedResource)?;
                Some(note.relative_start_tick..note.relative_start_tick + note.duration_ticks as i64)
            } else {
                if !matches!(string(curve, "parameter")?.as_str(),
                    "dynamics" | "breathiness" | "tension" | "brightness" | "voicing")
                {
                    return Err(INVALID);
                }
                None
            };
            let points = collection(curve.get("points"))?;
            if points.is_empty() { return Err(INVALID); }
            let mut previous = None;
            for point in points {
                let point = object(point)?;
                let at = score_integer(point.get("at"))?;
                vocal_value(point.get("value"), field == "expressionCurves")?;
                if at < -(clip.start_tick as i64) || at > clip.duration_ticks as i64 ||
                    previous.is_some_and(|prior| prior >= at) ||
                    pitch_gate.as_ref().is_some_and(|gate| !gate.contains(&at))
                {
                    return Err(INVALID);
                }
                previous = Some(at);
            }
        }
    }
    Ok(())
}

fn vocal_value(value: Option<&Json<'_>>, normalized: bool) -> Result<(), ByteError> {
    let Some(Json::Number(token)) = value else { return Err(INVALID) };
    let value: f64 = token.parse().map_err(|_| INVALID)?;
    if !value.is_finite() || (normalized && !(0.0..=1.0).contains(&value)) {
        return Err(INVALID);
    }
    Ok(())
}

fn check_vocal_event_refs(
    performance: &HashMap<String, Json<'_>>, document_id: &str, units: &HashMap<String, &String>,
    owned: &HashSet<&str>, pitched: &HashSet<&str>, entity_ids: &mut HashSet<String>,
) -> Result<(), ByteError> {
    let mut pitch_targets = HashSet::new();
    for field in ["phonemeEvents", "pitchCurves", "expressionCurves", "techniques", "breathEvents"] {
        for event in collection(performance.get(field))? {
            let event = object(event)?;
            let id = string(event, "id")?;
            if id.is_empty() || !entity_ids.insert(id) { return Err(INVALID); }
            let target_field = if field == "phonemeEvents" {
                let unit = string(event, "unitId")?;
                let actual = *units.get(&unit).ok_or(ByteError::UnresolvedResource)?;
                if actual != document_id { return Err(INVALID); }
                "noteId"
            } else {
                "targetNoteId"
            };
            if field == "pitchCurves" || (field != "breathEvents" && event.contains_key(target_field)) {
                let target = string(event, target_field)?;
                if !owned.contains(target.as_str()) { return Err(ByteError::UnresolvedResource); }
                if field == "pitchCurves" && (!pitched.contains(target.as_str()) || !pitch_targets.insert(target)) {
                    return Err(INVALID);
                }
            }
        }
    }
    Ok(())
}

fn reference_list<'a>(
    row: &'a HashMap<String, Json<'_>>, field: &str,
) -> Result<HashSet<&'a str>, ByteError> {
    Ok(ordered_references(row, field)?.into_iter().collect())
}

fn ordered_references<'a>(
    row: &'a HashMap<String, Json<'_>>, field: &str,
) -> Result<Vec<&'a str>, ByteError> {
    let Some(Json::Array(values)) = row.get(field) else { return Err(INVALID) };
    let mut ids = HashSet::new();
    let mut ordered = Vec::with_capacity(values.len());
    for value in values {
        let Json::String(id) = value else { return Err(INVALID) };
        if id.is_empty() || !ids.insert(id.as_str()) { return Err(INVALID); }
        ordered.push(id.as_str());
    }
    if ids.is_empty() { return Err(INVALID); }
    Ok(ordered)
}

fn collection<'a, 'b>(value: Option<&'a Json<'b>>) -> Result<&'a [Json<'b>], ByteError> {
    match value {
        None => Ok(&[]),
        Some(Json::Array(rows)) => Ok(rows),
        _ => Err(INVALID),
    }
}

fn collection_ids(value: Option<&Json<'_>>) -> Result<Vec<String>, ByteError> {
    collection(value)?.iter().map(|row| {
        let id = string(object(row)?, "id")?;
        if id.is_empty() { return Err(INVALID); }
        Ok(id)
    }).collect()
}

fn note_overview(
    note: &HashMap<String, Json<'_>>, clip_start: u64, slots: &HashSet<String>,
) -> Result<ScoreNoteOverview, ByteError> {
    let id = string(note, "id")?;
    let relative_start_tick = score_integer(note.get("start"))?;
    let start_tick = clip_start.checked_add_signed(relative_start_tick).filter(|&tick| tick <= MAX_SAFE_COUNT).ok_or(INVALID)?;
    let duration_ticks = visit_count(note.get("duration"))?;
    if id.is_empty() || duration_ticks == 0 { return Err(INVALID); }
    let target = match (note.get("pitch"), note.get("soundSlotId")) {
        (Some(pitch), None) => ScoreNoteTarget::Pitch(midi_value(pitch, 0)?),
        (None, Some(Json::String(id))) if slots.contains(id) => ScoreNoteTarget::SoundSlot(id.clone()),
        (None, Some(Json::String(_))) => return Err(ByteError::UnresolvedResource),
        _ => return Err(INVALID),
    };
    let velocity = note.get("velocity").map(|value| midi_value(value, 1)).transpose()?;
    let enabled = enabled_field(note)?;
    Ok(ScoreNoteOverview { id, relative_start_tick, start_tick, duration_ticks, target, velocity, enabled })
}

fn enabled_field(fields: &HashMap<String, Json<'_>>) -> Result<bool, ByteError> {
    match fields.get("enabled") {
        None => Ok(true),
        Some(Json::Bool(value)) => Ok(*value),
        _ => Err(INVALID),
    }
}

fn midi_value(value: &Json<'_>, minimum: u64) -> Result<u8, ByteError> {
    let count = visit_count(Some(value))?;
    if !(minimum..=127).contains(&count) { return Err(INVALID); }
    Ok(count as u8)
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
