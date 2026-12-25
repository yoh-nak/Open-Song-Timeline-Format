# Python · Open packages and resolve resources

[![English](../../../../../images/nav/lang-en.svg)](archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/archive.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/archive.md)



Open packages and resolve resources

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [add_candidate_production_host_extension](#add_candidate_production_host_extension) | Save new host-extension settings in an existing production session. | Get a package with the extension added to a supported Production document. |
| [add_ostfp_score_subtitle](#add_ostfp_score_subtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [append_candidate_history_snapshot_and_reissue_evidence](#append_candidate_history_snapshot_and_reissue_evidence) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [assess_ostfp_native_restore](#assess_ostfp_native_restore) | Check the requirements before restoring saved plug-in state in another host | Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check. |
| [attach_draft_package_evidence](#attach_draft_package_evidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [bind_ostfp_production_wave](#bind_ostfp_production_wave) | Use the original WAV that is unbound in the package again | Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references. |
| [CandidateAudioCompRenderReference](#candidateaudiocomprenderreference) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [CandidateAudioCompSelectionInspection](#candidateaudiocompselectioninspection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [clear_ostfp_audio_visit_comp_selection](#clear_ostfp_audio_visit_comp_selection) | Return a Visit to the default Take Group Comp | Stage a candidate that removes one Visit override and keeps the selections for other Visits. |
| [CoreSourceFramePosition](#coresourceframeposition) | Check the integer placement of an event near a half frame | Carries the Source Tick and reduced fraction, with exact half frames rounded to the even integer. |
| [CoreSourceTickPosition](#coresourcetickposition) | Find the exact tick position of an audio event | Return the audio frame and exact Source Tick as numerator and denominator strings. |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [DraftAudioModelValidation](#draftaudiomodelvalidation) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | Unfreeze every track in the project at once | Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved. |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | Unfreeze a track while keeping the current mixer settings | Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved. |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | Open a 6.0 project and find issues in takes or companion documents | Use the report to find the package member and JSON Pointer. |
| [extract_ostfp_interchange_original](#extract_ostfp_interchange_original) | Recover the original external file retained during import. | Get the bytes and identity of the selected source in its original media format. |
| [insert_ostfp_device_automation_point](#insert_ostfp_device_automation_point) | Add a device step automation point at an unoccupied Source Tick. | Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points. |
| [inspect_candidate_audio_comp_selection](#inspect_candidate_audio_comp_selection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspect_draft_ostfp_track_freezes](#inspect_draft_ostfp_track_freezes) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [inspect_draft_track_freezes](#inspect_draft_track_freezes) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [inspect_edition_ostfp](#inspect_edition_ostfp) | Open a released 6.0 project with its associated documents. | Access the project after checking Manifest 2.0.0 and its bindings to supported documents. |
| [inspect_native_ostfp_candidate](#inspect_native_ostfp_candidate) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspect_native_ostfp_draft](#inspect_native_ostfp_draft) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspect_ostfp](#inspect_ostfp) | Explore the score and resources inside a project. | Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes. |
| [inspect_ostfp_audio_comp_selection](#inspect_ostfp_audio_comp_selection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspect_ostfp_host_inventory](#inspect_ostfp_host_inventory) | List documents and assets a host must handle before loading. | List the package contents. The host retrieves external assets. |
| [inspect_ostfp_migration_source](#inspect_ostfp_migration_source) | Assess an older project before migration. | Inspect the original, score and package versions, documents, assets and blockers. |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspect_ostfp_production_host_extension](#inspect_ostfp_production_host_extension) | Pass production host-extension data to a compatible adapter. | Identify the extension payload and its document. The adapter interprets its internal format. |
| [inspect_ostfp_tools_edit_scope](#inspect_ostfp_tools_edit_scope) | Check companion documents before requesting velocity, scale or note split edits | Get the OSTFP identity and the path, role and reason for each document that needs review. |
| [inspect_ostfp_velocity_edit_scope](#inspect_ostfp_velocity_edit_scope) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [inspect_supplied_ostfp_external_asset](#inspect_supplied_ostfp_external_asset) | Check whether a separately obtained audio asset is the one a project requires. | Compare bytes already obtained by the host with the declaration. The caller controls retrieval. |
| [materialize_ostfp_harmony_candidate](#materialize_ostfp_harmony_candidate) | I want to apply a chord candidate to a copy of an existing OSTFP | Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes. |
| [materialize_ostfp_melody_candidate](#materialize_ostfp_melody_candidate) | Apply a Melody candidate to a clip in an existing project | Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments. |
| [materialize_ostfp_phrase_candidate](#materialize_ostfp_phrase_candidate) | Apply a three-part Phrase to an existing project in one edit | Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments. |
| [open_project](#open_project) | Open a score or project while retaining its original bytes. | Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets. |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | Check the trim, gain and fades of a comped take. | Compare candidate and output regions using their IDs, status and expected frame ranges. |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | Check the trim, gain and fades of a comped take. | Compare candidate and output regions using their IDs, status and expected frame ranges. |
| [OstfpAudioTakeGroupValidation](#ostfpaudiotakegroupvalidation) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [OstfpAudioVisitGroup](#ostfpaudiovisitgroup) | Determine which take and passage plays during repetitions or jumps. | Map each Visit to its source-score interval and trace the selected comp and asset ranges. |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | Determine which take and passage plays during repetitions or jumps. | Map each Visit to its source-score interval and trace the selected comp and asset ranges. |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | Determine which take and passage plays during repetitions or jumps. | Map each Visit to its source-score interval and trace the selected comp and asset ranges. |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | Determine which take and passage plays during repetitions or jumps. | Map each Visit to its source-score interval and trace the selected comp and asset ranges. |
| [OstfpAutomationValue](#ostfpautomationvalue) | Show which parameter value applies at the playback cursor. | Associate the lane and control target with the value's source and evaluated result. |
| [OstfpCoreResourceStructureDiagnostic](#ostfpcoreresourcestructurediagnostic) | Find invalid resource declarations in an embedded score. | Use the member and diagnostic location to find the declaration to correct. |
| [OstfpCoreResourceStructureInspection](#ostfpcoreresourcestructureinspection) | Find invalid resource declarations in an embedded score. | Use the member and diagnostic location to find the declaration to correct. |
| [OstfpDocumentBytes](#ostfpdocumentbytes) | Extract a specific score or sidecar exactly as stored. | Get the document bytes after checking the declared path and digest. |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | Map a fit Region's playback position to the waveform cursor | Read the exact source frame as a fraction and check the stored pitch policy. |
| [OstfpFitPhase](#ostfpfitphase) | Find the source offset when starting playback inside an audio region. | Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling. |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | Schedule MIDI notes and events across finite Visit boundaries. | Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes. |
| [OstfpFixedVisitGate](#ostfpfixedvisitgate) | Schedule MIDI notes and events across finite Visit boundaries. | Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes. |
| [OstfpFixedVisitMidiEvent](#ostfpfixedvisitmidievent) | Schedule MIDI notes and events across finite Visit boundaries. | Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes. |
| [OstfpFrameFraction](#ostfpframefraction) | Find the source offset when starting playback inside an audio region. | Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling. |
| [OstfpInspection](#ostfpinspection) | Explore the score and resources inside a project. | Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes. |
| [OstfpInterchangeOriginal](#ostfpinterchangeoriginal) | Recover the original external file retained during import. | Get the bytes and identity of the selected source in its original media format. |
| [OstfpLimits](#ostfplimits) | Bound memory use when opening a large project. | Set limits appropriate to the caller on archive size, member count and decompressed data. |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | Select a take at playback using manual choices or activation order. | Supply live selection conditions to inspect the chosen comp, region and reasons for any fallback. |
| [OstfpManifestAssetStructureInspection](#ostfpmanifestassetstructureinspection) | Catch errors in asset lists and resource bindings before loading them. | Locate structural errors in Manifest asset and binding entries. |
| [OstfpManifestStructureInspection](#ostfpmanifeststructureinspection) | Validate the Manifest document on its own. | Locate structural issues in the Manifest independently of package validation. |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpMidiEntryState](#ostfpmidientrystate) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpMigrationSource](#ostfpmigrationsource) | Assess an older project before migration. | Inspect the original, score and package versions, documents, assets and blockers. |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | Place a saved Region using its original audio and exact timing | Read the referenced audio, crop window, sample rate and exact start and end positions. |
| [OstfpNativePhase](#ostfpnativephase) | Find the source offset when starting playback inside an audio region. | Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling. |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | Check whether a saved sidechain matches a port observed by the host | Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch. |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | Check whether a saved sidechain matches a port observed by the host | Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch. |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | Find the asset needed to restore a saved plug-in state. | Match the state asset to its device and check availability before handing it to the host. |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | Find where an output frame comes from during a repeat or jump | Identify the Visit and segment and obtain the original Source Tick before rounding. |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | Show candidate regions and mute state at a given tick. | Follow the current selection and routing to determine which regions and channels can play. |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | Show candidate regions and mute state at a given tick. | Follow the current selection and routing to determine which regions and channels can play. |
| [OstfpPlaybackDeviceState](#ostfpplaybackdevicestate) | Display the saved order and state of mixer inserts. | Inspect enabled and bypassed devices, including any plug-in and saved state declared for a slot. |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | List the audio asset selected for each region of a song. | Use saved selections and reported problems to identify playable regions. |
| [OstfpPlaybackNativeState](#ostfpplaybacknativestate) | Find the asset needed to restore a saved plug-in state. | Match the state asset to its device and check availability before handing it to the host. |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | List the audio asset selected for each region of a song. | Use saved selections and reported problems to identify playable regions. |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | Inspect the graph and connections needed to run a device with Portable DSP. | Find output nodes, referenced resources and required sidechains for execution. |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | Inspect the graph and connections needed to run a device with Portable DSP. | Find output nodes, referenced resources and required sidechains for execution. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | Display the saved order and state of mixer inserts. | Inspect enabled and bypassed devices, including any plug-in and saved state declared for a slot. |
| [OstfpProductionHostExtension](#ostfpproductionhostextension) | Pass production host-extension data to a compatible adapter. | Identify the extension payload and its document. The adapter interprets its internal format. |
| [OstfpProductionRoute](#ostfpproductionroute) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpProductionRoutingIssue](#ostfpproductionroutingissue) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | Read a saved sidechain source, gain and pan | Use the connection ID to read the source channel and pan, destination device and port, gain, tap and mute controls. |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | Locate fallback audio when a plug-in is unavailable. | Find the asset's declared device or region and its availability. |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | Find why an asset referenced by a graph or sidecar cannot be used. | Trace the source and target, resolution status and any metadata issue. |
| [OstfpResourceStructureInspection](#ostfpresourcestructureinspection) | Check resource entries across score and DSP documents. | Get structural issues grouped by supported document. |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | Find why an asset referenced by a graph or sidecar cannot be used. | Trace the source and target, resolution status and any metadata issue. |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | Check which signal paths remain active under solo or sidechaining. | Inspect the selected source channels and sidechain connections and their enabled state. |
| [OstfpSoloInspection](#ostfpsoloinspection) | Check which signal paths remain active under solo or sidechaining. | Inspect the selected source channels and sidechain connections and their enabled state. |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | Locate fallback audio when a plug-in is unavailable. | Find the asset's declared device or region and its availability. |
| [OstfpValidationReport](#ostfpvalidationreport) | Explain which step failed when opening a project. | Use diagnostics to see how far ZIP, Manifest and reference inspection progressed. |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [OstfpVelocityEditScope](#ostfpvelocityeditscope) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | Determine whether each track sounds on a repeat. | Inspect how the Visit is realized, solo state and routing to the master for that pass. |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | Determine whether each track sounds on a repeat. | Inspect how the Visit is realized, solo state and routing to the master for that pass. |
| [package_score](#package_score) | Give someone a standalone score as a project. | Get an OSTFP that preserves the original score, adds a Manifest and has been read back. |
| [preflight_edition_ostfp](#preflight_edition_ostfp) | Check available operations and required checks before opening an OSTFP | Assess exact retention, reading, preview, editing, rendering and real-time execution individually. |
| [preview_ostfp_score_subtitle_addition](#preview_ostfp_score_subtitle_addition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [preview_ostfp_score_subtitle_edit](#preview_ostfp_score_subtitle_edit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [preview_ostfp_score_subtitle_removal](#preview_ostfp_score_subtitle_removal) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [preview_ostfp_score_title_edit](#preview_ostfp_score_title_edit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | Keep the reviewed project in history before binding a WAV | Specify the history destination and new evidence IDs, then recover the pre-edit evidence from history. |
| [read_core_source_frame_positions](#read_core_source_frame_positions) | Map Score events through tempo changes to audio sample positions | Integrates frames from the original BPM values and returns exact fractions and rounded positions. |
| [read_core_source_tick_positions](#read_core_source_tick_positions) | Place WAV note candidates on the score from the WAV origin | Convert audio frame positions to reduced Source Tick fractions through tempo changes. |
| [read_ostfp_document_bytes](#read_ostfp_document_bytes) | Extract a specific score or sidecar exactly as stored. | Get the document bytes after checking the declared path and digest. |
| [remove_candidate_production_host_extension](#remove_candidate_production_host_extension) | Remove one specified host extension from a project. | Get the package with the uniquely identified extension removed. |
| [remove_ostfp_device_automation_point](#remove_ostfp_device_automation_point) | Remove one point from a device's step automation. | Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points. |
| [remove_ostfp_score_subtitle](#remove_ostfp_score_subtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [replace_candidate_package_title_and_reissue_evidence](#replace_candidate_package_title_and_reissue_evidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replace_candidate_production_host_extension](#replace_candidate_production_host_extension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [replace_candidate_score_title](#replace_candidate_score_title) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replace_draft_package_title_and_reissue_evidence](#replace_draft_package_title_and_reissue_evidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replace_draft_score_title_and_reissue_evidence](#replace_draft_score_title_and_reissue_evidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [replace_minimal_ostfp_score_title](#replace_minimal_ostfp_score_title) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replace_ostfp_device_automation_point](#replace_ostfp_device_automation_point) | Edit one saved step automation point for a device. | Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash. |
| [replace_ostfp_plugin_state](#replace_ostfp_plugin_state) | Save an edited state in an existing plug-in slot. | Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot. |
| [replace_ostfp_score_subtitle](#replace_ostfp_score_subtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replace_ostfp_score_title](#replace_ostfp_score_title) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replace_ostfp_sidechain_gain](#replace_ostfp_sidechain_gain) | Save the static signal gain into a compressor or other detector | Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest. |
| [set_candidate_score_subtitle](#set_candidate_score_subtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [set_draft_score_subtitle_and_reissue_evidence](#set_draft_score_subtitle_and_reissue_evidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [stage_draft_track_freeze](#stage_draft_track_freeze) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [stage_draft_track_rerender](#stage_draft_track_rerender) | Switch a frozen track to a new render | Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks. |
| [stage_draft_track_unfreeze](#stage_draft_track_unfreeze) | Unfreeze a track while keeping the current mixer settings | Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved. |
| [stage_draft_track_unfreeze_all](#stage_draft_track_unfreeze_all) | Unfreeze every track in the project at once | Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved. |
| [stage_ostfp_audio_visit_comp_selection](#stage_ostfp_audio_visit_comp_selection) | Use another take or silence for one repeat of a section | Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices. |
| [stage_ostfp_native_audio_region_crop](#stage_ostfp_native_audio_region_crop) | Change the starting frame and length played from a bound WAV | Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo. |
| [stage_ostfp_native_audio_region_move](#stage_ostfp_native_audio_region_move) | Move a bound Audio Region to another position in the song | Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved. |
| [transfer_reviewed_production_host_extension](#transfer_reviewed_production_host_extension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [UnboundOstfpResource](#unboundostfpresource) | Locate the package asset referenced by a document resource ID. | Follow bindings by document, resource type and ID to find unresolved resources. |
| [validate_candidate_audio_model](#validate_candidate_audio_model) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validate_candidate_audio_take_groups](#validate_candidate_audio_take_groups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [validate_draft_audio_model](#validate_draft_audio_model) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validate_edition_ostfp](#validate_edition_ostfp) | Open a 6.0 project and find issues in takes or companion documents | Use the report to find the package member and JSON Pointer. |
| [validate_ostfp](#validate_ostfp) | Explain which step failed when opening a project. | Use diagnostics to see how far ZIP, Manifest and reference inspection progressed. |
| [validate_ostfp_audio_model](#validate_ostfp_audio_model) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validate_ostfp_audio_take_groups](#validate_ostfp_audio_take_groups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [validate_ostfp_core_resource_structure](#validate_ostfp_core_resource_structure) | Find invalid resource declarations in an embedded score. | Use the member and diagnostic location to find the declaration to correct. |
| [validate_ostfp_manifest_asset_structure](#validate_ostfp_manifest_asset_structure) | Catch errors in asset lists and resource bindings before loading them. | Locate structural errors in Manifest asset and binding entries. |
| [validate_ostfp_manifest_structure](#validate_ostfp_manifest_structure) | Validate the Manifest document on its own. | Locate structural issues in the Manifest independently of package validation. |
| [validate_ostfp_resource_structure](#validate_ostfp_resource_structure) | Check resource entries across score and DSP documents. | Get structural issues grouped by supported document. |
| [write_candidate_audio_comp_selection](#write_candidate_audio_comp_selection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |
| [write_ostfp_audio_comp_selection](#write_ostfp_audio_comp_selection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |
| [write_ostfp_comp_output_velocities](#write_ostfp_comp_output_velocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [write_ostfp_note_splits](#write_ostfp_note_splits) | Save note splits in an OSTFP project that also contains assets. | Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated. |
| [write_ostfp_note_velocities](#write_ostfp_note_velocities) | Save note velocity edits inside an OSTFP project. | Get a ZIP with the selected velocities and affected bindings updated for a supported package layout. |
| [write_ostfp_scale_additions](#write_ostfp_scale_additions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [write_ostfp_velocity_batch](#write_ostfp_velocity_batch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |

## add_candidate_production_host_extension

[JA](../../../../ja/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#add_candidate_production_host_extension)

**When to use**　Save new host-extension settings in an existing production session.

**What you get**　Get a package with the extension added to a supported Production document.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Append a new host extension to an existing candidate Production member.

~~~python
add_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**Call** `add_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7147) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1720)

## add_ostfp_score_subtitle

[JA](../../../../ja/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#add_ostfp_score_subtitle)

**When to use**　Add a subtitle to a score that has none.

**What you get**　Get the bytes of the score or project with the subtitle added.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~python
add_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**Call** `add_ostfp_score_subtitle(source, expected, subtitle, limits)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6615) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## append_candidate_history_snapshot_and_reissue_evidence

[JA](../../../../ja/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence)

**When to use**　Keep a checkpoint to restore the current project.

**What you get**　Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~python
append_candidate_history_snapshot_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**Call** `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3898) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assess_ostfp_native_restore

[JA](../../../../ja/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [ES](../../../../es/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [ZH](../../../../zh/sdk/reference/python/archive.md#assess_ostfp_native_restore)

**When to use**　Check the requirements before restoring saved plug-in state in another host.

**What you get**　Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Bind a host's renderer observation to an active saved device and an exact archive.

~~~python
assess_ostfp_native_restore(project: OstfpInspection, request: Mapping[str, object]) -> dict[str, object]
~~~

**Call** `assess_ostfp_native_restore(project, request)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_ostfp_native_restore.py#L10) · [Operation contract](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [Usage example](../../../../../../examples/sdk/check-native-restore-preflight.py#L79)

## attach_draft_package_evidence

[JA](../../../../ja/sdk/reference/python/archive.md#attach_draft_package_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#attach_draft_package_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#attach_draft_package_evidence)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Append one active evidence document bound to the projected Manifest.

~~~python
attach_draft_package_evidence(source: bytes | bytearray, limits: OstfpLimits, role: Literal['generation', 'reproducibility'], identifier: str, path: str, max_document_bytes: int) -> ByteSequence
~~~

**Call** `attach_draft_package_evidence(source, limits, role, identifier, path, max_document_bytes)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3865) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## AudioModelPlaybackError

[JA](../../../../ja/sdk/reference/python/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/python/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/python/archive.md#audiomodelplaybackerror)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
AudioModelPlaybackError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, reason: Literal['selection-conflict', 'unresolved-plan', 'participant-mute-automation'], render_id: str, edit_plan_id: str, source_tick: int, interval: tuple[str, str, int, int] \| None=None)` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6413) · [Operation contract](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bind_ostfp_production_wave

[JA](../../../../ja/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [ES](../../../../es/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [ZH](../../../../zh/sdk/reference/python/archive.md#bind_ostfp_production_wave)

**When to use**　Use the original WAV that is unbound in the package again.

**What you get**　Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a verified original PCM WAVE for an unbound Production audio source.

~~~python
bind_ostfp_production_wave(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, resource_id: str, asset_id: str, member_path: str, wav: bytes | bytearray, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Call** `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav, review=review)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L65) · [Operation contract](../../API_REFERENCE.md#bind-the-original-production-wav) · [Usage example](../../../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py#L895)

## CandidateAudioCompRenderReference

[JA](../../../../ja/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [ES](../../../../es/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [ZH](../../../../zh/sdk/reference/python/archive.md#candidateaudiocomprenderreference)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
CandidateAudioCompRenderReference
~~~

**Public members**

| Declaration | Description |
|---|---|
| `render_id: str` | — |
| `region_id: str` | — |
| `pointer: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7048)

## CandidateAudioCompSelectionInspection

[JA](../../../../ja/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [ES](../../../../es/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#candidateaudiocompselectioninspection)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
CandidateAudioCompSelectionInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `document_path: str` | — |
| `existing_comp_id: str \| None` | — |
| `requires_review: bool` | — |
| `render_references: tuple[CandidateAudioCompRenderReference, ...]` | — |

**Used by** [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) · [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7055)

## clear_ostfp_audio_visit_comp_selection

[JA](../../../../ja/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection)

**When to use**　Return a Visit to the default Take Group Comp.

**What you get**　Stage a candidate that removes one Visit override and keeps the selections for other Visits.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Remove a finite Visit override so playback uses the saved Take Group selection.

~~~python
clear_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Call** `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, review=review)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L158) · [Operation contract](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## CoreSourceFramePosition

[JA](../../../../ja/sdk/reference/python/archive.md#coresourceframeposition) · [ES](../../../../es/sdk/reference/python/archive.md#coresourceframeposition) · [ZH](../../../../zh/sdk/reference/python/archive.md#coresourceframeposition)

**When to use**　Check the integer placement of an event near a half frame.

**What you get**　Carries the Source Tick and reduced fraction, with exact half frames rounded to the even integer.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

One Source Tick, reduced exact frame fraction and nearest-even index.

~~~python
CoreSourceFramePosition
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_tick: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |
| `sample_frame: int` | — |

**Used by** [read_core_source_frame_positions](archive.md#read_core_source_frame_positions)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1794)

## CoreSourceTickPosition

[JA](../../../../ja/sdk/reference/python/archive.md#coresourcetickposition) · [ES](../../../../es/sdk/reference/python/archive.md#coresourcetickposition) · [ZH](../../../../zh/sdk/reference/python/archive.md#coresourcetickposition)

**When to use**　Find the exact tick position of an audio event.

**What you get**　Return the audio frame and exact Source Tick as numerator and denominator strings.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Audio frame offset and its reduced exact Source Tick fraction.

~~~python
CoreSourceTickPosition
~~~

**Public members**

| Declaration | Description |
|---|---|
| `audio_frame: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |

**Used by** [read_core_source_tick_positions](archive.md#read_core_source_tick_positions)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1872)

## DraftAudioModelDeferredRender

[JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodeldeferredrender)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
DraftAudioModelDeferredRender
~~~

**Public members**

| Declaration | Description |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `blocked_by: DraftAudioModelDiagnostic` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3803)

## DraftAudioModelDiagnostic

[JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodeldiagnostic)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
DraftAudioModelDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3795)

## DraftAudioModelValidation

[JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [ES](../../../../es/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodelvalidation)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
DraftAudioModelValidation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `diagnostics: tuple[DraftAudioModelDiagnostic, ...]` | — |
| `deferred_renders: tuple[DraftAudioModelDeferredRender, ...]` | — |
| `scope: str` | — |

**Used by** [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) · [validate_draft_audio_model](archive.md#validate_draft_audio_model) · [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3811)

## DraftBoundTrackFreeze

[JA](../../../../ja/sdk/reference/python/archive.md#draftboundtrackfreeze) · [ES](../../../../es/sdk/reference/python/archive.md#draftboundtrackfreeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftboundtrackfreeze)

**When to use**　Check whether a saved freeze matches its playback interval.

**What you get**　Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftBoundTrackFreeze
~~~

**Public members**

| Declaration | Description |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: tuple[str, ...]` | — |
| `observed_frame_count: int \| None` | — |
| `expected_frame_count: int \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L40)

## DraftOstfpTrackFreezeInspection

[JA](../../../../ja/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftostfptrackfreezeinspection)

**When to use**　Check whether a saved freeze matches its playback interval.

**What you get**　Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftOstfpTrackFreezeInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `production_path: str` | — |
| `records: tuple[DraftBoundTrackFreeze, ...]` | — |

**Used by** [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L48)

## DraftTrackFreezeInspection

[JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezeinspection)

**When to use**　Show saved freeze status in a DAW and check broken references.

**What you get**　Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
DraftTrackFreezeInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `records: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**Used by** [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L34)

## DraftTrackFreezeRecordInspection

[JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezerecordinspection)

**When to use**　Show saved freeze status in a DAW and check broken references.

**What you get**　Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
DraftTrackFreezeRecordInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `channel_id: str` | — |
| `render_asset_id: str` | — |
| `end_tick: int` | — |
| `score_sha256: str` | — |
| `input_project_sha256: str` | — |
| `issues: tuple[str, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L24)

## DraftTrackFreezeStaging

[JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezestaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackfreezestaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezestaging)

**When to use**　Save a verified render as freeze audio.

**What you get**　Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftTrackFreezeStaging
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**Used by** [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) · [stage_draft_track_rerender](archive.md#stage_draft_track_rerender)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L55)

## DraftTrackUnfreezeAllStaging

[JA](../../../../ja/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackunfreezeallstaging)

**When to use**　Unfreeze every track in the project at once.

**What you get**　Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftTrackUnfreezeAllStaging
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**Used by** [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L69)

## DraftTrackUnfreezeStaging

[JA](../../../../ja/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [ES](../../../../es/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackunfreezestaging)

**When to use**　Unfreeze a track while keeping the current mixer settings.

**What you get**　Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftTrackUnfreezeStaging
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| None` | — |

**Used by** [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L62)

## EditionOstfpValidationReport

[JA](../../../../ja/sdk/reference/python/archive.md#editionostfpvalidationreport) · [ES](../../../../es/sdk/reference/python/archive.md#editionostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/python/archive.md#editionostfpvalidationreport)

**When to use**　Open a 6.0 project and find issues in takes or companion documents.

**What you get**　Use the report to find the package member and JSON Pointer.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Result and available locations from the bounded 6.0 package checks.

~~~python
EditionOstfpValidationReport
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `error_member_path: str \| None` | — |
| `error_pointer: str \| None` | — |
| `error_target_id: str \| None` | — |

**Used by** [validate_edition_ostfp](archive.md#validate_edition_ostfp)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L22)

## extract_ostfp_interchange_original

[JA](../../../../ja/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [ES](../../../../es/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [ZH](../../../../zh/sdk/reference/python/archive.md#extract_ostfp_interchange_original)

**When to use**　Recover the original external file retained during import.

**What you get**　Get the bytes and identity of the selected source in its original media format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~python
extract_ostfp_interchange_original(source: bytes | bytearray, limits: OstfpLimits, source_id: str) -> OstfpInterchangeOriginal
~~~

**Call** `extract_ostfp_interchange_original(source, limits, source_id)`

**Returns** `OstfpInterchangeOriginal`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3560) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1055)

## insert_ostfp_device_automation_point

[JA](../../../../ja/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#insert_ostfp_device_automation_point)

**When to use**　Add a device step automation point at an unoccupied Source Tick.

**What you get**　Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage one new normalized point at an unoccupied Source Tick in a saved device step lane.

~~~python
insert_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**Call** `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7441) · [Operation contract](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L64)

## inspect_candidate_audio_comp_selection

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect saved Render references before changing the default Audio Comp selection.

~~~python
inspect_candidate_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**Call** `inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)`

**Returns** `CandidateAudioCompSelectionInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7063) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1190)

## inspect_draft_ostfp_track_freezes

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes)

**When to use**　Check whether a saved freeze matches its playback interval.

**What you get**　Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Check a freeze draft's embedded render and expected frame count without playing or rewriting the project.

~~~python
inspect_draft_ostfp_track_freezes(source: bytes, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftOstfpTrackFreezeInspection
~~~

**Call** `inspect_draft_ostfp_track_freezes(source, limits, external_assets=external_assets)`

**Returns** `DraftOstfpTrackFreezeInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L164) · [Operation contract](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L113)

## inspect_draft_track_freezes

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_draft_track_freezes)

**When to use**　Show saved freeze status in a DAW and check broken references.

**What you get**　Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect saved draft freeze records using declarations and the caller's active Score digest.

~~~python
inspect_draft_track_freezes(source: bytes, max_byte_length: int, active_score_sha256: str) -> DraftTrackFreezeInspection
~~~

**Call** `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)`

**Returns** `DraftTrackFreezeInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L98) · [Operation contract](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [Usage example](../../../../../../examples/sdk/track-freeze/check.py#L48)

## inspect_edition_ostfp

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_edition_ostfp)

**When to use**　Open a released 6.0 project with its associated documents.

**What you get**　Access the project after checking Manifest 2.0.0 and its bindings to supported documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect OSTFP 2.0.0 with optional host-authorized, digest-pinned external bytes.

~~~python
inspect_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpInspection
~~~

**Call** `inspect_edition_ostfp(source, limits, external_assets=external_assets)`

**Returns** `OstfpInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4136) · [Operation contract](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [Usage example](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L34)

## inspect_native_ostfp_candidate

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_native_ostfp_candidate)

**When to use**　Open a project written in a specific candidate or early draft version.

**What you get**　Inspect supported content and access the original package and embedded documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open the M5 candidate package within the scoped companion contract.

~~~python
inspect_native_ostfp_candidate(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**Call** `inspect_native_ostfp_candidate(source, limits)`

**Returns** `OstfpInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4130) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/compare-high-pass-biquad.py#L121)

## inspect_native_ostfp_draft

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_native_ostfp_draft)

**When to use**　Open a project written in a specific candidate or early draft version.

**What you get**　Inspect supported content and access the original package and embedded documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open a draft-1 package and retain exact outer and history member bytes.

~~~python
inspect_native_ostfp_draft(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**Call** `inspect_native_ostfp_draft(source, limits)`

**Returns** `OstfpInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3788) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1709)

## inspect_ostfp

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp)

**When to use**　Explore the score and resources inside a project.

**What you get**　Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without filesystem access.

~~~python
inspect_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**Call** `inspect_ostfp(source, limits)`

**Returns** `OstfpInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3494) · [Operation contract](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [Usage example](../../../../../../examples/sdk/check-adoption.py#L62)

## inspect_ostfp_audio_comp_selection

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

~~~python
inspect_ostfp_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**Call** `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)`

**Returns** `CandidateAudioCompSelectionInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7072) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1012)

## inspect_ostfp_host_inventory

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_host_inventory)

**When to use**　List documents and assets a host must handle before loading.

**What you get**　List the package contents. The host retrieves external assets.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return a host inventory without downloading or rewriting project content.

~~~python
inspect_ostfp_host_inventory(project: OstfpInspection) -> dict[str, object]
~~~

**Call** `inspect_ostfp_host_inventory(project)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L8) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map.py#L80)

## inspect_ostfp_migration_source

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_migration_source)

**When to use**　Assess an older project before migration.

**What you get**　Inspect the original, score and package versions, documents, assets and blockers.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect migration input without changing any original package bytes or version.

~~~python
inspect_ostfp_migration_source(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationSource
~~~

**Call** `inspect_ostfp_migration_source(source, limits)`

**Returns** `OstfpMigrationSource`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5328) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L902)

## inspect_ostfp_prefix

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_prefix)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Recognize the first two local records and retain the supplied bytes.

~~~python
inspect_ostfp_prefix(source: bytes | bytearray, max_byte_length: int) -> OstfpPrefixInspection
~~~

**Call** `inspect_ostfp_prefix(source, max_byte_length)`

**Returns** `OstfpPrefixInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L18) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_production_host_extension

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension)

**When to use**　Pass production host-extension data to a compatible adapter.

**What you get**　Identify the extension payload and its document. The adapter interprets its internal format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Read one opaque Production host extension and retain the source bytes.

~~~python
inspect_ostfp_production_host_extension(source: bytes | bytearray, limits: OstfpLimits, namespace: str, version: str, *, candidate: bool=False) -> OstfpProductionHostExtension | None
~~~

**Call** `inspect_ostfp_production_host_extension(source, limits, namespace, version, candidate=candidate)`

**Returns** `OstfpProductionHostExtension | None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6885) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1658)

## inspect_ostfp_tools_edit_scope

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope)

**When to use**　Check companion documents before requesting velocity, scale or note split edits.

**What you get**　Get the OSTFP identity and the path, role and reason for each document that needs review.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Inspect edit dependencies, optionally using authorized external bytes in an edition package.

~~~python
inspect_ostfp_tools_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**Call** `inspect_ostfp_tools_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**Returns** `OstfpVelocityEditScope`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6849) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.py#L540)

## inspect_ostfp_velocity_edit_scope

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Inspect package and companion review requirements before proposing a velocity edit.

~~~python
inspect_ostfp_velocity_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**Call** `inspect_ostfp_velocity_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**Returns** `OstfpVelocityEditScope`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6868) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.py#L542)

## inspect_supplied_ostfp_external_asset

[JA](../../../../ja/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [ES](../../../../es/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset)

**When to use**　Check whether a separately obtained audio asset is the one a project requires.

**What you get**　Compare bytes already obtained by the host with the declaration. The caller controls retrieval.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check bytes supplied by a host after authorization, without fetching the URI.

~~~python
inspect_supplied_ostfp_external_asset(project: OstfpInspection, asset_id: str, source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**Call** `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L46) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map.py#L85)

## materialize_ostfp_harmony_candidate

[JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate)

**When to use**　I want to apply a chord candidate to a copy of an existing OSTFP.

**What you get**　Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a new OSTFP 2.0 after checking the Harmony candidate and archive identity.

~~~python
materialize_ostfp_harmony_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate) -> ByteSequence
~~~

**Call** `materialize_ostfp_harmony_candidate(source, expected, limits, request, candidate)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6729) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/compose-offline.py#L81)

## materialize_ostfp_melody_candidate

[JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate)

**When to use**　Apply a Melody candidate to a clip in an existing project.

**What you get**　Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a new OSTFP 2.0 with Melody notes in one Clip and rebind routing-only Production.

~~~python
materialize_ostfp_melody_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate) -> ByteSequence
~~~

**Call** `materialize_ostfp_melody_candidate(source, expected, limits, request, candidate)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6743) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.py#L25)

## materialize_ostfp_phrase_candidate

[JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [ES](../../../../es/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate)

**When to use**　Apply a three-part Phrase to an existing project in one edit.

**What you get**　Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return one OSTFP 2.0 with three verified Phrase parts and rebind routing-only Production.

~~~python
materialize_ostfp_phrase_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate) -> ByteSequence
~~~

**Call** `materialize_ostfp_phrase_candidate(source, expected, limits, request, candidate)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6757) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/compose-offline.py#L110)

## open_project

[JA](../../../../ja/sdk/reference/python/archive.md#open_project) · [ES](../../../../es/sdk/reference/python/archive.md#open_project) · [ZH](../../../../zh/sdk/reference/python/archive.md#open_project)

**When to use**　Open the user's chosen .ostf or .ostfp in an editor.

**What you get**　Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Open a standalone Score or an OSTFP by its bytes and declared edition.

~~~python
open_project(source: bytes | bytearray, limits: OstfpLimits) -> CoreInspection | OstfpInspection
~~~

**Call** `open_project(source, limits)`

**Returns** `CoreInspection | OstfpInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3525) · [Operation contract](../../API_REFERENCE.md#edition-companion-resources) · [Usage example](../../../../../../examples/sdk/compose-offline.py#L75)

## OstfpAudioCropCheck

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiocropcheck)

**When to use**　Check the trim, gain and fades of a comped take.

**What you get**　Compare candidate and output regions using their IDs, status and expected frame ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAudioCropCheck
~~~

**Public members**

| Declaration | Description |
|---|---|
| `group_id: str` | — |
| `comp_id: str` | — |
| `output_region_id: str` | — |
| `candidate_region_id: str \| None` | — |
| `status: Literal['exact', 'differs', 'unresolved']` | — |
| `gain_status: Literal['exact', 'differs', 'unresolved']` | — |
| `ideal_frame_range: tuple[OstfpFrameFraction, OstfpFrameFraction] \| None` | — |
| `fade_status: Literal['exact', 'differs', 'unrepresentable', 'unresolved']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L367)

## OstfpAudioSelectionDiagnostic

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic)

**When to use**　Check the trim, gain and fades of a comped take.

**What you get**　Compare candidate and output regions using their IDs, status and expected frame ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAudioSelectionDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: Literal['missing-region', 'conflicting-region', 'invalid-take-group-channel', 'missing-active-comp', 'managed-region-automation', 'duplicate-visit-override', 'unresolved-finite-visit', 'invalid-visit-source', 'visit-override-outside-group', 'unresolved-visit-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| _AudioTransitionCode \| _AudioMemberCode \| _AudioCropDiagnosticCode` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `subject_id: str` | — |
| `crop_check: 'OstfpAudioCropCheck \| None'` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L237)

## OstfpAudioTakeGroupValidation

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation)

**When to use**　Catch broken take group or comp references before playback.

**What you get**　Locate membership and selection problems in a supported Production document.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAudioTakeGroupValidation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `production_present: bool` | — |
| `diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |
| `scope: Literal['ostfp-audio-take-group-selection']` | — |

**Used by** [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) · [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5229)

## OstfpAudioVisitGroup

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitgroup)

**When to use**　Determine which take and passage plays during repetitions or jumps.

**What you get**　Map each Visit to its source-score interval and trace the selected comp and asset ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAudioVisitGroup
~~~

**Public members**

| Declaration | Description |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: Literal['saved', 'visit']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L289)

## OstfpAudioVisitInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitinspection)

**When to use**　Determine which take and passage plays during repetitions or jumps.

**What you get**　Map each Visit to its source-score interval and trace the selected comp and asset ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAudioVisitInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `groups: tuple[OstfpAudioVisitGroup, ...]` | — |
| `segments: tuple[OstfpAudioVisitSegment, ...]` | — |
| `slices: tuple[OstfpAudioVisitSlice, ...]` | — |
| `crop_checks: tuple[OstfpAudioCropCheck, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L379)

## OstfpAudioVisitSegment

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitsegment)

**When to use**　Determine which take and passage plays during repetitions or jumps.

**What you get**　Map each Visit to its source-score interval and trace the selected comp and asset ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAudioVisitSegment
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_start_tick: int` | — |
| `source_end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `entry: Literal['visit-entry', 'continuous', 'hard-cut']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L296)

## OstfpAudioVisitSlice

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitslice)

**When to use**　Determine which take and passage plays during repetitions or jumps.

**What you get**　Map each Visit to its source-score interval and trace the selected comp and asset ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAudioVisitSlice
~~~

**Public members**

| Declaration | Description |
|---|---|
| `region_id: str` | — |
| `asset_id: str` | — |
| `segment_index: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `region_start_offset_ticks: int` | — |
| `region_end_offset_ticks: int` | — |
| `region_duration_ticks: int` | — |
| `phase: OstfpNativePhase \| OstfpFitPhase` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L352)

## OstfpAutomationValue

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpautomationvalue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpautomationvalue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpautomationvalue)

**When to use**　Show which parameter value applies at the playback cursor.

**What you get**　Associate the lane and control target with the value's source and evaluated result.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpAutomationValue
~~~

**Public members**

| Declaration | Description |
|---|---|
| `lane_id: str` | — |
| `target_kind: str` | — |
| `target_id: str` | — |
| `parameter: str` | — |
| `source: _AutomationSource` | — |
| `value: float \| bool \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L403)

## OstfpCoreResourceStructureDiagnostic

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic)

**When to use**　Find invalid resource declarations in an embedded score.

**What you get**　Use the member and diagnostic location to find the declaration to correct.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpCoreResourceStructureDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `member_path: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3581)

## OstfpCoreResourceStructureInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection)

**When to use**　Find invalid resource declarations in an embedded score.

**What you get**　Use the member and diagnostic location to find the declaration to correct.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpCoreResourceStructureInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3636)

## OstfpDocumentBytes

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpdocumentbytes) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpdocumentbytes)

**When to use**　Extract a specific score or sidecar exactly as stored.

**What you get**　Get the document bytes after checking the declared path and digest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpDocumentBytes
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `declaration: MigrationProfileDeclaration` | — |
| `member: ByteSequence` | — |
| `scope: str` | — |

**Used by** [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5293)

## OstfpFitAudioRegionFrame

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfitaudioregionframe)

**When to use**　Map a fit Region's playback position to the waveform cursor.

**What you get**　Read the exact source frame as a fraction and check the stored pitch policy.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Exact source frame of a bound fit Audio Region at an authored Source Tick.

~~~python
OstfpFitAudioRegionFrame
~~~

**Public members**

| Declaration | Description |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `source_tick: int` | — |
| `source_frame: OstfpFrameFraction` | — |
| `pitch_policy: Literal['followRate', 'preserve']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1814) · [Operation contract](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFitPhase

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpfitphase) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfitphase) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfitphase)

**When to use**　Find the source offset when starting playback inside an audio region.

**What you get**　Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpFitPhase
~~~

**Public members**

| Declaration | Description |
|---|---|
| `denominator: str` | — |
| `start_numerator: str` | — |
| `end_numerator: str` | — |
| `mode: Literal['fit']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L344)

## OstfpFixedVisitEvents

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitevents)

**When to use**　Schedule MIDI notes and events across finite Visit boundaries.

**What you get**　Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpFixedVisitEvents
~~~

**Public members**

| Declaration | Description |
|---|---|
| `gates: tuple[OstfpFixedVisitGate, ...]` | — |
| `midi_events: tuple[OstfpFixedVisitMidiEvent, ...]` | — |
| `unsupported_track_ids: tuple[str, ...]` | — |
| `midi_entry_warnings: tuple[OstfpMidiEntryWarning, ...]` | — |
| `midi_entry_order: tuple[OstfpMidiEntryOrder, ...]` | — |
| `midi_entry_state: tuple[OstfpMidiEntryState, ...]` | — |
| `midi_entry_programs: tuple[OstfpMidiEntryProgram, ...]` | — |
| `clip_choice_dependency_diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L558)

## OstfpFixedVisitGate

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitgate)

**When to use**　Schedule MIDI notes and events across finite Visit boundaries.

**What you get**　Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpFixedVisitGate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `note_id: str` | — |
| `source_attack_tick: int` | — |
| `source_release_tick: int` | — |
| `onset: bool` | — |
| `cut: bool` | — |
| `conditional: bool` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L495)

## OstfpFixedVisitMidiEvent

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitmidievent)

**When to use**　Schedule MIDI notes and events across finite Visit boundaries.

**What you get**　Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpFixedVisitMidiEvent
~~~

**Public members**

| Declaration | Description |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `target_note_id: str \| None` | — |
| `status: Literal['untargeted', 'target-not-active', 'conditional-target', 'target-active']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L507)

## OstfpFrameFraction

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpframefraction) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpframefraction) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpframefraction)

**When to use**　Find the source offset when starting playback inside an audio region.

**What you get**　Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpFrameFraction
~~~

**Public members**

| Declaration | Description |
|---|---|
| `numerator: str` | — |
| `denominator: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L305)

## OstfpInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpinspection)

**When to use**　Explore the score and resources inside a project.

**What you get**　Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `stored_renderers: OstfpStoredRenderersInspection \| None` | — |
| `playback: OstfpPlaybackInspection \| None` | — |
| `production_routing: OstfpProductionRoutingInspection \| None` | — |
| `portable_device_dependencies: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection` | — |
| `score_path: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `opaque_document_paths: tuple[str, ...]` | — |
| `required_opaque_document_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `unbound_resources: tuple[UnboundOstfpResource, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |
| `dsp_graph_ids: tuple[str, ...]` | — |
| `scope: str` | — |
| `history: NativeHistoryValidation \| None` | — |
| `resolve_external_asset(self, asset_id: str) -> ByteSequence` | Return the verified host-supplied snapshot of a Manifest external asset. |
| `inspect_prepared_session_route(self) -> dict[str, object] \| None` | Check the starting conditions and play routes saved in the prepared session. Return the verified snapshot anchor and finite Score route, if present. |
| `inspect_performance_plan_route(self, plan_id: str) -> dict[str, object]` | Follow a limited play plan and see which areas of the score are played in what order. Inspect the finite route of the verified Score member. |
| `inspect_production_device_chain(self, channel_id: str) -> tuple[OstfpProductionDeviceSlot, ...]` | Get the channel’s equipment slot and stored state in order. Read saved slots and opaque local state in channel order. |
| `inspect_production_sidechain(self, connection_id: str) -> OstfpProductionSidechain` | Read the saved source, destination and controls for one sidechain connection. |
| `inspect_fit_audio_region_frame(self, region_id: str, source_tick: int, max_checks: int) -> 'OstfpFitAudioRegionFrame'` | Read an exact source position and pitch policy for a fit Region at the requested Source Tick. Read a bound fit Region's exact source frame at an in-range Source Tick. |
| `inspect_plan_source_ticks(self, plan_id: str, output_frames: Sequence[int], sample_rate_hz: int, max_checks: int) -> tuple['OstfpPlanSourceTick', ...]` | Map finite Plan output frames to their Visit and original Source Tick. Map output frames from the start of an ordered finite Plan to exact original Source Ticks. |
| `inspect_fit_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction, ...]` | Request integer or fractional Source Ticks together and read fit Region source frames in input order. Map ordered integer or rational Source Ticks with one bound Region lookup. |
| `inspect_native_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction \| None, ...]` | Map Source Ticks to the native crop, with None for positions without a source frame. |
| `inspect_native_audio_region_placement(self, region_id: str, max_checks: int) -> 'OstfpNativeAudioRegionPlacement'` | Read exact Source Tick placement and the bound native audio crop. |
| `inspect_native_audio_region_placements(self, region_ids: Sequence[str], max_checks: int) -> tuple['OstfpNativeAudioRegionPlacement', ...]` | Read several saved native placements with one shared check budget. |
| `inspect_production_sidechains(self, device_id: str) -> tuple[OstfpProductionSidechain, ...]` | Read saved sidechains targeting a device in Production order. |
| `inspect_native_sidechain_binding(self, connection_id: str, port: OstfpNativeSidechainPort) -> OstfpNativeSidechainBindingStatus` | Compare one saved connection with an adapter's live sidechain port observation. |
| `inspect_audio_visit_override_diagnostics(self, max_checks: int, include_saved_selection: bool=False) -> tuple[OstfpAudioSelectionDiagnostic, ...]` | Visit shows the voice selection problem arising from another take specification along with the object. |
| `validate_visit_audio_model(self, plan_id: str, visit_id: str, max_checks: int, max_intervals: int) -> tuple[int, int]` | Check the audio model within Visit and get the number of confirmed areas and the end of Visit. Return the checked interval count and exclusive Visit end Tick. |
| `inspect_visit_playback(self, plan_id: str, visit_id: str, visit_tick: int, max_checks: int) -> OstfpVisitPlaybackInspection` | Check the selection and production status in the carcass position in Visit. Combine a finite Visit decision with Production state at one Visit-relative Tick. |
| `inspect_playback_at(self, source_tick: int) -> OstfpPlaybackAtInspection` | Check the material and preparation required for play at the score. Report bounded playback prerequisites at one original source Tick. |
| `inspect_production_automation(self, source_tick: int) -> tuple[OstfpAutomationValue, ...]` | The indicated ticket on the score evaluates the value of the stored automation trains. Evaluate the authored automation lanes at one original source Tick. |
| `inspect_live_audio_comp(self, group_id: str, *, manual_comp_id: object=_ABSENT, launch_index: object=_ABSENT, unit_draw: object=_ABSENT) -> OstfpLiveAudioInspection` | Check the comp selected in the live start conditions and keep the saved options. Inspect a free launch without updating transport or saved selection. |
| `inspect_audio_visit(self, plan_id: str, visit_id: str, max_checks: int) -> OstfpAudioVisitInspection` | In this repeated play Visit, we will check which comp audio zone is used. Inspect finite-Visit source slices without mutating saved selection. |
| `read_member(self, path: str) -> ByteSequence` | Read the files in the package in the specified path. |
| `resolve_resource(self, document_path: str, resource_kind: str, resource_id: str) -> ByteSequence` | Identify and use the asset referred to in the document. |

**Used by** [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) · [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) · [inspect_draft_history_project](migrate.md#inspect_draft_history_project) · [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) · [inspect_edition_generation_context](generation.md#inspect_edition_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L629) · [Operation contract](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpInterchangeOriginal

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpinterchangeoriginal)

**When to use**　Recover the original external file retained during import.

**What you get**　Get the bytes and identity of the selected source in its original media format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpInterchangeOriginal
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_id: str` | — |
| `resource_id: str` | — |
| `media_type: str` | — |
| `output: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

**Used by** [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3552)

## OstfpLimits

[JA](../../../../ja/sdk/reference/python/archive.md#ostfplimits) · [ES](../../../../es/sdk/reference/python/archive.md#ostfplimits) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfplimits)

**When to use**　Bound memory use when opening a large project.

**What you get**　Set limits appropriate to the caller on archive size, member count and decompressed data.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpLimits
~~~

**Public members**

| Declaration | Description |
|---|---|
| `max_archive_bytes: int` | — |
| `max_members: int` | — |
| `max_expanded_bytes: int` | — |

**Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_zip.py#L12) · [Operation contract](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpliveaudioinspection)

**When to use**　Select a take at playback using manual choices or activation order.

**What you get**　Supply live selection conditions to inspect the chosen comp, region and reasons for any fallback.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpLiveAudioInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: _LiveAudioSource` | — |
| `fallback_reason: _LiveAudioFallback \| None` | — |
| `region_ids: tuple[str, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L391)

## OstfpManifestAssetStructureInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection)

**When to use**　Catch errors in asset lists and resource bindings before loading them.

**What you get**　Locate structural errors in Manifest asset and binding entries.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpManifestAssetStructureInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3586)

## OstfpManifestStructureInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmanifeststructureinspection)

**When to use**　Validate the Manifest document on its own.

**What you get**　Locate structural issues in the Manifest independently of package validation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpManifestStructureInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3604)

## OstfpMidiEntryOrder

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientryorder) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientryorder) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientryorder)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpMidiEntryOrder
~~~

**Public members**

| Declaration | Description |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: int \| None` | — |
| `order: int` | — |
| `order_status: Literal['unique-key', 'tied-key', 'unresolved-route']` | — |
| `value: int \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L530)

## OstfpMidiEntryProgram

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientryprogram) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientryprogram) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientryprogram)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpMidiEntryProgram
~~~

**Public members**

| Declaration | Description |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bank_msb: int \| None` | — |
| `bank_lsb: int \| None` | — |
| `status: Literal['explicit', 'missing-bank', 'ambiguous-order']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L550)

## OstfpMidiEntryState

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientrystate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientrystate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientrystate)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpMidiEntryState
~~~

**Public members**

| Declaration | Description |
|---|---|
| `bus_id: str` | — |
| `channel: int` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `controller: int \| None` | — |
| `source_entry_tick: int` | — |
| `value: int \| None` | — |
| `status: Literal['explicit', 'tied-key']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L539)

## OstfpMidiEntryWarning

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientrywarning) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmidientrywarning) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientrywarning)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpMidiEntryWarning
~~~

**Public members**

| Declaration | Description |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `channel: int \| None` | — |
| `source_event_tick: int` | — |
| `source_entry_tick: int` | — |
| `bus_id: str \| None` | — |
| `bus_status: Literal['resolved', 'undeclared', 'missing', 'ambiguous']` | — |
| `effective_channel: int \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L516)

## OstfpMigrationSource

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpmigrationsource) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmigrationsource)

**When to use**　Assess an older project before migration.

**What you get**　Inspect the original, score and package versions, documents, assets and blockers.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpMigrationSource
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `profiles: tuple[MigrationProfileDeclaration, ...]` | — |
| `assets: tuple[MigrationAssetDeclaration, ...]` | — |
| `inventory_status: str` | — |
| `package_diagnostic: Diagnostic \| None` | — |
| `inspection: OstfpInspection \| None` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**Used by** [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) · [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5261)

## OstfpNativeAudioRegionPlacement

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement)

**When to use**　Place a saved Region using its original audio and exact timing.

**What you get**　Read the referenced audio, crop window, sample rate and exact start and end positions.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Exact positions of a saved native Audio Region and its bound source crop.

~~~python
OstfpNativeAudioRegionPlacement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `sample_rate_hz: int` | — |
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1827) · [Operation contract](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativephase) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativephase) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativephase)

**When to use**　Find the source offset when starting playback inside an audio region.

**What you get**　Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpNativePhase
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `status: Literal['integrated', 'missing-sample-rate', 'invalid-tempo-map', 'missing-tempo', 'precision-limit']` | — |
| `start: OstfpFrameFraction \| None` | — |
| `end: OstfpFrameFraction \| None` | — |
| `exhaustion: Literal['exhausted-at-entry', 'reaches-window-end', 'within-window'] \| None` | — |
| `mode: Literal['native']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L333)

## OstfpNativeSidechainBindingStatus

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus)

**When to use**　Check whether a saved sidechain matches a port observed by the host.

**What you get**　Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpNativeSidechainBindingStatus = Literal['device-mismatch', 'port-mismatch', 'width-mismatch', 'disabled', 'matched']
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L590)

## OstfpNativeSidechainPort

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativesidechainport) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativesidechainport) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativesidechainport)

**When to use**　Check whether a saved sidechain matches a port observed by the host.

**What you get**　Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

A sidechain input observed on one loaded device by a host adapter.

~~~python
OstfpNativeSidechainPort
~~~

**Public members**

| Declaration | Description |
|---|---|
| `device_id: str` | — |
| `format: Literal['clap', 'vst3', 'au']` | — |
| `plugin_id: str` | — |
| `port_id: str` | — |
| `channels: int` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L580) · [Operation contract](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativestateinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpnativestateinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativestateinspection)

**When to use**　Find the asset needed to restore a saved plug-in state.

**What you get**　Match the state asset to its device and check availability before handing it to the host.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpNativeStateInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `required_by_saved_selection: bool` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L261)

## OstfpPlanSourceTick

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplansourcetick) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplansourcetick) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplansourcetick)

**When to use**　Find where an output frame comes from during a repeat or jump.

**What you get**　Identify the Visit and segment and obtain the original Source Tick before rounding.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Original Source Tick of an output frame in an ordered finite Plan.

~~~python
OstfpPlanSourceTick
~~~

**Public members**

| Declaration | Description |
|---|---|
| `output_frame: int` | — |
| `visit_id: str` | — |
| `segment_index: int` | — |
| `source_tick: OstfpFrameFraction` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1804) · [Operation contract](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackatinspection)

**When to use**　Show candidate regions and mute state at a given tick.

**What you get**　Follow the current selection and routing to determine which regions and channels can play.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackAtInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `source_tick: int` | — |
| `regions: tuple[OstfpPlaybackAtRegion, ...]` | — |
| `device_states: tuple[OstfpPlaybackDeviceState, ...]` | — |
| `portable_devices: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `native_state_requirements: tuple[OstfpPlaybackNativeState, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L467)

## OstfpPlaybackAtRegion

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackatregion) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackatregion) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackatregion)

**When to use**　Show candidate regions and mute state at a given tick.

**What you get**　Follow the current selection and routing to determine which regions and channels can play.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackAtRegion
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `region_muted: bool` | — |
| `channel_muted: bool \| None` | — |
| `status: _AudioRegionStatus` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L413)

## OstfpPlaybackDeviceState

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackdevicestate)

**When to use**　Display the saved order and state of mixer inserts.

**What you get**　Inspect enabled and bypassed devices, including any plug-in and saved state declared for a slot.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackDeviceState
~~~

**Public members**

| Declaration | Description |
|---|---|
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L424)

## OstfpPlaybackInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackinspection)

**When to use**　List the audio asset selected for each region of a song.

**What you get**　Use saved selections and reported problems to identify playable regions.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `regions: tuple[OstfpPlaybackRegionInspection, ...]` | — |
| `selection_issues: tuple[str, ...]` | — |
| `selection_diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L251)

## OstfpPlaybackNativeState

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybacknativestate)

**When to use**　Find the asset needed to restore a saved plug-in state.

**What you get**　Match the state asset to its device and check availability before handing it to the host.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackNativeState
~~~

**Public members**

| Declaration | Description |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L431)

## OstfpPlaybackRegionInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackregioninspection)

**When to use**　List the audio asset selected for each region of a song.

**What you get**　Use saved selections and reported problems to identify playable regions.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackRegionInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `source_asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `status: _AudioRegionStatus` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L210)

## OstfpPlaybackRouteAt

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackrouteat)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackRouteAt
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |
| `gate: _PlaybackRouteGate` | — |
| `tap_point: Literal['preFader', 'postFader'] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L441)

## OstfpPlaybackRoutingAt

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackroutingat)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpPlaybackRoutingAt
~~~

**Public members**

| Declaration | Description |
|---|---|
| `edges: tuple[OstfpPlaybackRouteAt, ...]` | — |
| `master_path_channel_ids: tuple[str, ...] \| None` | — |
| `solo: OstfpSoloInspection \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L460)

## OstfpPortableDeviceInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpportabledeviceinspection)

**When to use**　Inspect the graph and connections needed to run a device with Portable DSP.

**What you get**　Find output nodes, referenced resources and required sidechains for execution.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~python
OstfpPortableDeviceInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `routing: OstfpPortableRoutingInspection \| None` | — |
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `graph_id: str \| None` | — |
| `status: Literal['disabled', 'missing-graph', 'role-mismatch', 'missing-production-pin', 'invalid-connections', 'instantaneous-cycle', 'mapped']` | — |
| `output_node_ids: tuple[str, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L169)

## OstfpPortableRoutingInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpportableroutinginspection)

**When to use**　Inspect the graph and connections needed to run a device with Portable DSP.

**What you get**　Find output nodes, referenced resources and required sidechains for execution.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~python
OstfpPortableRoutingInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `channel_id: str \| None` | — |
| `slot_status: Literal['missing-slot', 'ambiguous-slot', 'slot-width-mismatch', 'mapped']` | — |
| `sidechains: tuple[OstfpSidechainInspection, ...]` | — |
| `missing_required_sidechain_port_ids: tuple[str, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L161)

## OstfpPrefixInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpprefixinspection)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpPrefixInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `scope: str` | — |

**Used by** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L13)

## OstfpProductionDeviceSlot

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductiondeviceslot)

**When to use**　Display the saved order and state of mixer inserts.

**What you get**　Inspect enabled and bypassed devices, including any plug-in and saved state declared for a slot.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpProductionDeviceSlot
~~~

**Public members**

| Declaration | Description |
|---|---|
| `device_id: str` | — |
| `role: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `on_unavailable: Literal['reportAndPreserve', 'preserveAndBypass', 'preserveAndSilence'] \| None` | — |
| `plugin: Mapping[str, object] \| None` | — |
| `state: OstfpNativeStateInspection \| None` | — |
| `state_bytes: ByteSequence \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L613)

## OstfpProductionHostExtension

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionhostextension) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionhostextension)

**When to use**　Pass production host-extension data to a compatible adapter.

**What you get**　Identify the extension payload and its document. The adapter interprets its internal format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpProductionHostExtension
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `production: ByteSequence` | — |
| `original: ByteSequence` | — |
| `data: object` | — |
| `inspection_scope: str` | — |

**Used by** [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6877)

## OstfpProductionRoute

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroute) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroute) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroute)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpProductionRoute
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L181)

## OstfpProductionRoutingInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroutinginspection)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpProductionRoutingInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `edges: tuple[OstfpProductionRoute, ...]` | — |
| `issues: tuple[OstfpProductionRoutingIssue, ...]` | — |
| `cycle_status: Literal['detected', 'indeterminate', 'not-detected']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L196)

## OstfpProductionRoutingIssue

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroutingissue)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpProductionRoutingIssue
~~~

**Public members**

| Declaration | Description |
|---|---|
| `path: str` | — |
| `code: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L190)

## OstfpProductionSidechain

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionsidechain) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpproductionsidechain) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionsidechain)

**When to use**　Read a saved sidechain source, gain and pan.

**What you get**　Use the connection ID to read the source channel and pan, destination device and port, gain, tap and mute controls.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Saved connection, destination and source controls in a resolved Production routing graph.

~~~python
OstfpProductionSidechain
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `source_channels: int` | — |
| `source_gain_db: float` | — |
| `source_muted: bool` | — |
| `target_channel_id: str` | — |
| `target_device_id: str` | — |
| `target_port_id: str` | — |
| `tap_point: Literal['preFader', 'postFader']` | — |
| `follow_mute: bool` | — |
| `gain_db: float` | — |
| `enabled: bool` | — |
| `source_pan: float \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L594) · [Operation contract](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfprenderalternativeinspection)

**When to use**　Locate fallback audio when a plug-in is unavailable.

**What you get**　Find the asset's declared device or region and its availability.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpRenderAlternativeInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `device_id: str` | — |
| `graph_id: str` | — |
| `asset_id: str` | — |
| `asset_status: _StoredAssetStatus` | — |
| `region_ids: tuple[str, ...]` | — |
| `saved_region_ids: tuple[str, ...]` | — |
| `issues: tuple[str, ...]` | — |
| `relationship: Literal['unassessed', 'approximation'] \| None` | — |
| `basis: Literal['author-declaration', 'authored-fixture'] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L269)

## OstfpResourceMetadataIssue

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourcemetadataissue)

**When to use**　Find why an asset referenced by a graph or sidecar cannot be used.

**What you get**　Trace the source and target, resolution status and any metadata issue.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpResourceMetadataIssue = Literal['coefficient-byte-length', 'sample-rate', 'audio-channels', 'source-frame-range', 'sample-loop-range']
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L130)

## OstfpResourceStructureInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourcestructureinspection)

**When to use**　Check resource entries across score and DSP documents.

**What you get**　Get structural issues grouped by supported document.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpResourceStructureInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3654)

## OstfpResourceUseInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourceuseinspection)

**When to use**　Find why an asset referenced by a graph or sidecar cannot be used.

**What you get**　Trace the source and target, resolution status and any metadata issue.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpResourceUseInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `dsp_graph_id: str \| None` | — |
| `metadata_issues: tuple[OstfpResourceMetadataIssue, ...]` | — |
| `document_path: str` | — |
| `source_pointer: str` | — |
| `target_document_path: str \| None` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `status: Literal['bound', 'unbound', 'undeclared', 'wrong-kind', 'missing-production', 'missing-production-pin']` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L134)

## OstfpScoreSubtitleEditPreview

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview for a Score subtitle replacement.

~~~python
OstfpScoreSubtitleEditPreview
~~~

**Used by** [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5427)

## OstfpScoreSubtitlePresenceEditPreview

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview for adding or removing the Score subtitle.

~~~python
OstfpScoreSubtitlePresenceEditPreview
~~~

**Used by** [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) · [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5432)

## OstfpScoreTitleEditPreview

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoretitleeditpreview)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview for a Score title replacement.

~~~python
OstfpScoreTitleEditPreview
~~~

**Used by** [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5422)

## OstfpScoreTitleImpact

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoretitleimpact)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpScoreTitleImpact
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `pointer: str` | — |
| `target_path: str` | — |
| `kind: Literal['score-digest', 'companion-digest', 'production-digest']` | — |
| `current_sha256: str` | — |
| `resulting_sha256: str \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5398)

## OstfpSidechainInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpsidechaininspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpsidechaininspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpsidechaininspection)

**When to use**　Check which signal paths remain active under solo or sidechaining.

**What you get**　Inspect the selected source channels and sidechain connections and their enabled state.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpSidechainInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `target_port_id: str` | — |
| `enabled: bool` | — |
| `status: _SidechainStatus` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L152)

## OstfpSoloInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpsoloinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpsoloinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpsoloinspection)

**When to use**　Check which signal paths remain active under solo or sidechaining.

**What you get**　Inspect the selected source channels and sidechain connections and their enabled state.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpSoloInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `active: bool` | — |
| `selected_source_channel_ids: tuple[str, ...]` | — |
| `source_channel_ids_with_master_path: tuple[str, ...]` | — |
| `eligible_sidechain_ids: tuple[str, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L452)

## OstfpStoredRenderersInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpstoredrenderersinspection)

**When to use**　Locate fallback audio when a plug-in is unavailable.

**What you get**　Find the asset's declared device or region and its availability.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~python
OstfpStoredRenderersInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `native_states: tuple[OstfpNativeStateInspection, ...]` | — |
| `alternatives: tuple[OstfpRenderAlternativeInspection, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L283)

## OstfpValidationReport

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpvalidationreport) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvalidationreport)

**When to use**　Explain which step failed when opening a project.

**What you get**　Use diagnostics to see how far ZIP, Manifest and reference inspection progressed.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpValidationReport
~~~

**Public members**

| Declaration | Description |
|---|---|
| `stage: Literal['zip', 'manifest', 'members', 'resources', 'reproducibility-graph', 'take-groups', 'special-tracks', 'core-vocal-references', 'interchange', 'generation-context']` | — |
| `original: ByteSequence` | — |
| `manifest: ByteSequence \| None` | — |
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `unbound_evidence: tuple[UnboundOstfpResource, ...]` | — |
| `unbound_evidence_truncated: bool` | — |

**Used by** [validate_ostfp](archive.md#validate_ostfp)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3683)

## OstfpVelocityEditReview

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditreview)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

~~~python
OstfpVelocityEditReview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `role: str` | — |
| `reasons: tuple[str, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6830)

## OstfpVelocityEditReviewError

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

~~~python
OstfpVelocityEditReviewError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, reviews: tuple[OstfpVelocityEditReview, ...])` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6836) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVelocityEditScope

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditscope)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

~~~python
OstfpVelocityEditScope
~~~

**Public members**

| Declaration | Description |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `package_review_required: bool` | — |
| `reviews: tuple[OstfpVelocityEditReview, ...]` | — |

**Used by** [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) · [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6843)

## OstfpVisitPlaybackInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvisitplaybackinspection)

**When to use**　Determine whether each track sounds on a repeat.

**What you get**　Inspect how the Visit is realized, solo state and routing to the master for that pass.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpVisitPlaybackInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `fixed_events: OstfpFixedVisitEvents` | — |
| `score_tracks: tuple[OstfpVisitScoreTrackInspection, ...]` | — |
| `visit_tick: int` | — |
| `segment_index: int` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L570)

## OstfpVisitScoreTrackInspection

[JA](../../../../ja/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [ES](../../../../es/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection)

**When to use**　Determine whether each track sounds on a repeat.

**What you get**　Inspect how the Visit is realized, solo state and routing to the master for that pass.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
OstfpVisitScoreTrackInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `track_id: str` | — |
| `channel_id: str \| None` | — |
| `enabled: bool` | — |
| `realization: _VisitRealization` | — |
| `realization_source: Literal['part', 'plan-default']` | — |
| `status: _VisitTrackStatus` | — |
| `solo_selected: bool \| None` | — |
| `master_path: bool \| None` | — |
| `playing_role: str \| None` | — |
| `playing_role_source: Literal['visit-part', 'direction', 'track'] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L481)

## package_score

[JA](../../../../ja/sdk/reference/python/archive.md#package_score) · [ES](../../../../es/sdk/reference/python/archive.md#package_score) · [ZH](../../../../zh/sdk/reference/python/archive.md#package_score)

**When to use**　Give someone a standalone score as a project.

**What you get**　Get an OSTFP that preserves the original score, adds a Manifest and has been read back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Create and reopen a score-only OSTFP without reserializing its Score.

~~~python
package_score(source: bytes | bytearray, limits: OstfpLimits, project_id: str, title: str) -> OstfpInspection
~~~

**Call** `package_score(source, limits, project_id, title)`

**Returns** `OstfpInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3501) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/check-addressed-note-ump-route.py#L264)

## preflight_edition_ostfp

[JA](../../../../ja/sdk/reference/python/archive.md#preflight_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#preflight_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#preflight_edition_ostfp)

**When to use**　Check available operations and required checks before opening an OSTFP.

**What you get**　Assess exact retention, reading, preview, editing, rendering and real-time execution individually.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Assess opening and exact retention, optionally checking a reviewed archive pin first.

~~~python
preflight_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None, include_score_overview: bool=False, expected_archive_sha256: str | None=None) -> dict[str, object]
~~~

**Call** `preflight_edition_ostfp(source, limits, external_assets=external_assets, include_score_overview=include_score_overview, expected_archive_sha256=expected_archive_sha256)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L111) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L36)

## preview_ostfp_score_subtitle_addition

[JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition)

**When to use**　Preview adding a subtitle to a song that has none.

**What you get**　Get a preview that can be compared with the original identity.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview the package impact of inserting a missing Score subtitle.

~~~python
preview_ostfp_score_subtitle_addition(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**Call** `preview_ostfp_score_subtitle_addition(source, subtitle, limits)`

**Returns** `OstfpScoreSubtitlePresenceEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6521) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_edit

[JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~python
preview_ostfp_score_subtitle_edit(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitleEditPreview
~~~

**Call** `preview_ostfp_score_subtitle_edit(source, subtitle, limits)`

**Returns** `OstfpScoreSubtitleEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6510) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_removal

[JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview the package impact of deleting an existing Score subtitle.

~~~python
preview_ostfp_score_subtitle_removal(source: bytes | bytearray, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**Call** `preview_ostfp_score_subtitle_removal(source, limits)`

**Returns** `OstfpScoreSubtitlePresenceEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6532) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_title_edit

[JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [ES](../../../../es/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_title_edit)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Inventory the verified native digest bindings affected by a Score title edit.

~~~python
preview_ostfp_score_title_edit(source: bytes | bytearray, title: str, limits: OstfpLimits) -> OstfpScoreTitleEditPreview
~~~

**Call** `preview_ostfp_score_title_edit(source, title, limits)`

**Returns** `OstfpScoreTitleEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6499) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1189)

## ProductionWaveEvidenceReview

[JA](../../../../ja/sdk/reference/python/archive.md#productionwaveevidencereview) · [ES](../../../../es/sdk/reference/python/archive.md#productionwaveevidencereview) · [ZH](../../../../zh/sdk/reference/python/archive.md#productionwaveevidencereview)

**When to use**　Keep the reviewed project in history before binding a WAV.

**What you get**　Specify the history destination and new evidence IDs, then recover the pre-edit evidence from history.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~python
ProductionWaveEvidenceReview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `history_id: str` | — |
| `history_path: str` | — |
| `new_ids: Mapping[str, str]` | — |
| `max_document_bytes: int` | — |

**Used by** [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) · [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) · [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) · [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) · [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L20) · [Operation contract](../../API_REFERENCE.md#bind-the-original-production-wav)

## read_core_source_frame_positions

[JA](../../../../ja/sdk/reference/python/archive.md#read_core_source_frame_positions) · [ES](../../../../es/sdk/reference/python/archive.md#read_core_source_frame_positions) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_core_source_frame_positions)

**When to use**　Map Score events through tempo changes to audio sample positions.

**What you get**　Integrates frames from the original BPM values and returns exact fractions and rounded positions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Map ordered Source Ticks to exact frames and nearest-even sample indices.

~~~python
read_core_source_frame_positions(source: bytes | bytearray, source_ticks: Sequence[int], sample_rate_hz: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceFramePosition, ...]
~~~

**Call** `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

**Returns** `tuple[CoreSourceFramePosition, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1841) · [Operation contract](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [Usage example](../../../../../../examples/sdk/check-addressed-note-mpe-route.py#L40)

## read_core_source_tick_positions

[JA](../../../../ja/sdk/reference/python/archive.md#read_core_source_tick_positions) · [ES](../../../../es/sdk/reference/python/archive.md#read_core_source_tick_positions) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_core_source_tick_positions)

**When to use**　Place WAV note candidates on the score from the WAV origin.

**What you get**　Convert audio frame positions to reduced Source Tick fractions through tempo changes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Map nondecreasing audio frame offsets from an explicit Source Tick through the written tempo map.

~~~python
read_core_source_tick_positions(source: bytes | bytearray, audio_frames: Sequence[int], sample_rate_hz: int, origin_source_tick: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceTickPosition, ...]
~~~

**Call** `read_core_source_tick_positions(source, audio_frames, sample_rate_hz, origin_source_tick, max_input_bytes, max_checks)`

**Returns** `tuple[CoreSourceTickPosition, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1880) · [Operation contract](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [Usage example](../../../../../../examples/sdk/audio-analysis/analysis.py#L83)

## read_ostfp_document_bytes

[JA](../../../../ja/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [ES](../../../../es/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_ostfp_document_bytes)

**When to use**　Extract a specific score or sidecar exactly as stored.

**What you get**　Get the document bytes after checking the declared path and digest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Read one uniquely declared Score or companion by its exact stored path and digest.

~~~python
read_ostfp_document_bytes(source: bytes | bytearray, limits: OstfpLimits, path: str) -> OstfpDocumentBytes
~~~

**Call** `read_ostfp_document_bytes(source, limits, path)`

**Returns** `OstfpDocumentBytes`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5302) · [Operation contract](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L201)

## remove_candidate_production_host_extension

[JA](../../../../ja/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_candidate_production_host_extension)

**When to use**　Remove one specified host extension from a project.

**What you get**　Get the package with the uniquely identified extension removed.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Remove a uniquely identified host extension from candidate Production.

~~~python
remove_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str) -> ByteSequence
~~~

**Call** `remove_candidate_production_host_extension(source, expected, limits, namespace, version)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7173) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1729)

## remove_ostfp_device_automation_point

[JA](../../../../ja/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_ostfp_device_automation_point)

**When to use**　Remove one point from a device's step automation.

**What you get**　Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage removal of one point from a saved device step lane with at least two points.

~~~python
remove_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int) -> ByteSequence
~~~

**Call** `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7449) · [Operation contract](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L65)

## remove_ostfp_score_subtitle

[JA](../../../../ja/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_ostfp_score_subtitle)

**When to use**　Remove a saved subtitle.

**What you get**　Get output with the subtitle field removed.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~python
remove_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits) -> ByteSequence
~~~

**Call** `remove_ostfp_score_subtitle(source, expected, limits)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6623) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_package_title_and_reissue_evidence

[JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence)

**When to use**　Keep evidence linked to the current Manifest after renaming a project.

**What you get**　Get the renamed package with the affected evidence bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the candidate Manifest title and explicitly reissue embedded evidence.

~~~python
replace_candidate_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**Call** `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3910) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_ostfp_tempo_save.py#L23)

## replace_candidate_production_host_extension

[JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_production_host_extension)

**When to use**　Apply reviewed host-extension settings to a project.

**What you get**　Get a package with the extension payload updated. The host interprets it and decides compatibility.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Replace one existing opaque payload in candidate OSTFP without rebinding Score.

~~~python
replace_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**Call** `replace_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7139) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1734)

## replace_candidate_score_title

[JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_candidate_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_score_title)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~python
replace_candidate_score_title(source: bytes | bytearray, limits: OstfpLimits, title: str)
~~~

**Call** `replace_candidate_score_title(source, limits, title)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3981) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/daw-extensions/reopen_shared_ostfp.py#L47)

## replace_draft_package_title_and_reissue_evidence

[JA](../../../../ja/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence)

**When to use**　Keep evidence linked to the current Manifest after renaming a project.

**What you get**　Get the renamed package with the affected evidence bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~python
replace_draft_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int) -> dict[str, object]
~~~

**Call** `replace_draft_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3891) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_draft_score_title_and_reissue_evidence

[JA](../../../../ja/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence)

**When to use**　Change a draft score title or subtitle and keep dependent documents consistent.

**What you get**　Apply supported metadata edits and reissue evidence. Edit options govern associated renders.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~python
replace_draft_score_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**Call** `replace_draft_score_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3920) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_minimal_ostfp_score_title

[JA](../../../../ja/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~python
replace_minimal_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**Call** `replace_minimal_ostfp_score_title(source, expected, title, limits)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6593) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_device_automation_point

[JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_device_automation_point)

**When to use**　Edit one saved step automation point for a device.

**What you get**　Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a normalized value change at an existing Source Tick in one saved device step lane.

~~~python
replace_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**Call** `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7433) · [Operation contract](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L140)

## replace_ostfp_plugin_state

[JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_plugin_state)

**When to use**　Save an edited state in an existing plug-in slot.

**What you get**　Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage replacement of one exclusively bound native plug-in state in OSTFP 2.0.

~~~python
replace_ostfp_plugin_state(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, channel_id: str, device_id: str, plugin_format: Literal['vst3', 'clap', 'au'], plugin_id: str, state: bytes | bytearray) -> ByteSequence
~~~

**Call** `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7180) · [Operation contract](../../API_REFERENCE.md#replace-saved-plug-in-state) · [Usage example](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L613)

## replace_ostfp_score_subtitle

[JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_score_subtitle)

**When to use**　Correct the wording of an existing subtitle.

**What you get**　Get output containing the replacement subtitle.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~python
replace_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**Call** `replace_ostfp_score_subtitle(source, expected, subtitle, limits)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6607) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_score_title

[JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_score_title) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_score_title)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~python
replace_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**Call** `replace_ostfp_score_title(source, expected, title, limits)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6600) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1201)

## replace_ostfp_sidechain_gain

[JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [ES](../../../../es/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain)

**When to use**　Save the static signal gain into a compressor or other detector.

**What you get**　Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a static gain change on one saved Production sidechain connection.

~~~python
replace_ostfp_sidechain_gain(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, connection_id: str, target_device_id: str, gain_db: float) -> ByteSequence
~~~

**Call** `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7383) · [Operation contract](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [Usage example](../../../../../../examples/sdk/replay-direct-sidechain-auditions.py#L202)

## set_candidate_score_subtitle

[JA](../../../../ja/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [ES](../../../../es/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#set_candidate_score_subtitle)

**When to use**　Set a subtitle in a standalone 6.0 score or supported package.

**What you get**　Receive the edited output separately from the original input.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set a candidate Score subtitle, or remove it by supplying None.

~~~python
set_candidate_score_subtitle(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None)
~~~

**Call** `set_candidate_score_subtitle(source, limits, subtitle)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3987) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## set_draft_score_subtitle_and_reissue_evidence

[JA](../../../../ja/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [ES](../../../../es/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence)

**When to use**　Change a draft score title or subtitle and keep dependent documents consistent.

**What you get**　Apply supported metadata edits and reissue evidence. Edit options govern associated renders.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Set a draft Score subtitle, or remove it by supplying None.

~~~python
set_draft_score_subtitle_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**Call** `set_draft_score_subtitle_and_reissue_evidence(source, limits, subtitle, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3929) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## stage_draft_track_freeze

[JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_freeze) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_freeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_freeze)

**When to use**　Save a verified render as freeze audio.

**What you get**　Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage an externally rendered PCM WAVE as a draft freeze. The host owns conditional persistence.

~~~python
stage_draft_track_freeze(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**Call** `stage_draft_track_freeze(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**Returns** `DraftTrackFreezeStaging`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L221) · [Operation contract](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L74)

## stage_draft_track_rerender

[JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_rerender) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_rerender) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_rerender)

**When to use**　Switch a frozen track to a new render.

**What you get**　Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Replace one saved freeze with a new host render while retaining the previous WAVE.

~~~python
stage_draft_track_rerender(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**Call** `stage_draft_track_rerender(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**Returns** `DraftTrackFreezeStaging`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L230) · [Operation contract](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [Usage example](../../../../../../examples/sdk/track-freeze/check-host.py#L161)

## stage_draft_track_unfreeze

[JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_unfreeze)

**When to use**　Unfreeze a track while keeping the current mixer settings.

**What you get**　Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage removal of one freeze record while retaining the render and all mixer settings.

~~~python
stage_draft_track_unfreeze(source: bytes, limits: OstfpLimits, *, channel_id: str, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeStaging
~~~

**Call** `stage_draft_track_unfreeze(source, limits, channel_id=channel_id, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**Returns** `DraftTrackUnfreezeStaging`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L326) · [Operation contract](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L139)

## stage_draft_track_unfreeze_all

[JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [ES](../../../../es/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all)

**When to use**　Unfreeze every track in the project at once.

**What you get**　Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Validate all saved frozen tracks and clear their records in one candidate while retaining all render assets.

~~~python
stage_draft_track_unfreeze_all(source: bytes, limits: OstfpLimits, *, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeAllStaging
~~~

**Call** `stage_draft_track_unfreeze_all(source, limits, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**Returns** `DraftTrackUnfreezeAllStaging`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L337) · [Operation contract](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [Usage example](../../../../../../examples/sdk/check-frozen-mixed-live.py#L28)

## stage_ostfp_audio_visit_comp_selection

[JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection)

**When to use**　Use another take or silence for one repeat of a section.

**What you get**　Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a finite Visit override for an OSTFP with supported Production routing and companions.

~~~python
stage_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, comp_id: str | None, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Call** `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, review=review)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L148) · [Operation contract](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## stage_ostfp_native_audio_region_crop

[JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop)

**When to use**　Change the starting frame and length played from a bound WAV.

**What you get**　Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a source-frame crop of a bound native Audio Region in a reviewed OSTFP.

~~~python
stage_ostfp_native_audio_region_crop(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, source_start_frame: int, source_frame_count: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Call** `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, review=review)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L125) · [Operation contract](../../API_REFERENCE.md#stage-a-native-audio-region-crop)

## stage_ostfp_native_audio_region_move

[JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [ES](../../../../es/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move)

**When to use**　Move a bound Audio Region to another position in the song.

**What you get**　Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a timeline move of a bound native Audio Region in a reviewed OSTFP.

~~~python
stage_ostfp_native_audio_region_move(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, start_tick: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Call** `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, review=review)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L138) · [Operation contract](../../API_REFERENCE.md#stage-a-native-audio-region-move)

## transfer_reviewed_production_host_extension

[JA](../../../../ja/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [ES](../../../../es/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension)

**When to use**　Apply reviewed host-extension settings to a project.

**What you get**　Get a package with the extension payload updated. The host interprets it and decides compatibility.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~python
transfer_reviewed_production_host_extension(source: bytes | bytearray, expected_source: ArtifactIdentity, target: bytes | bytearray, expected_target: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, reviewed_payload: bytes) -> ByteSequence
~~~

**Call** `transfer_reviewed_production_host_extension(source, expected_source, target, expected_target, limits, namespace, version, reviewed_payload)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7155) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1708)

## UnboundOstfpResource

[JA](../../../../ja/sdk/reference/python/archive.md#unboundostfpresource) · [ES](../../../../es/sdk/reference/python/archive.md#unboundostfpresource) · [ZH](../../../../zh/sdk/reference/python/archive.md#unboundostfpresource)

**When to use**　Locate the package asset referenced by a document resource ID.

**What you get**　Follow bindings by document, resource type and ID to find unresolved resources.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
UnboundOstfpResource
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L122)

## validate_candidate_audio_model

[JA](../../../../ja/sdk/reference/python/archive.md#validate_candidate_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_candidate_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_candidate_audio_model)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report Audio Model findings in a candidate OSTFP package.

~~~python
validate_candidate_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**Call** `validate_candidate_audio_model(source, limits)`

**Returns** `DraftAudioModelValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3834) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_candidate_audio_take_groups

[JA](../../../../ja/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [ES](../../../../es/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_candidate_audio_take_groups)

**When to use**　Catch broken take group or comp references before playback.

**What you get**　Locate membership and selection problems in a supported Production document.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

~~~python
validate_candidate_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**Call** `validate_candidate_audio_take_groups(source, limits, max_checks)`

**Returns** `OstfpAudioTakeGroupValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5383) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1063)

## validate_draft_audio_model

[JA](../../../../ja/sdk/reference/python/archive.md#validate_draft_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_draft_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_draft_audio_model)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report Audio Model findings from the native package reader.

~~~python
validate_draft_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**Call** `validate_draft_audio_model(source, limits)`

**Returns** `DraftAudioModelValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3829) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_edition_ostfp

[JA](../../../../ja/sdk/reference/python/archive.md#validate_edition_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#validate_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_edition_ostfp)

**When to use**　Open a 6.0 project and find issues in takes or companion documents.

**What you get**　Use the report to find the package member and JSON Pointer.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check bound members, Take Groups, Generation Context and the Reproducibility graph.

~~~python
validate_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> EditionOstfpValidationReport
~~~

**Call** `validate_edition_ostfp(source, limits, external_assets=external_assets)`

**Returns** `EditionOstfpValidationReport`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L33) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.py#L385)

## validate_ostfp

[JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp)

**When to use**　Explain which step failed when opening a project.

**What you get**　Use diagnostics to see how far ZIP, Manifest and reference inspection progressed.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

~~~python
validate_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpValidationReport
~~~

**Call** `validate_ostfp(source, limits)`

**Returns** `OstfpValidationReport`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3694) · [Operation contract](../../API_REFERENCE.md#ostfpの段階別validator) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L997)

## validate_ostfp_audio_model

[JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_audio_model)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report supported Audio Model findings for OSTFP 5.4.

~~~python
validate_ostfp_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**Call** `validate_ostfp_audio_model(source, limits)`

**Returns** `DraftAudioModelValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3839) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1011)

## validate_ostfp_audio_take_groups

[JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups)

**When to use**　Catch broken take group or comp references before playback.

**What you get**　Locate membership and selection problems in a supported Production document.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

~~~python
validate_ostfp_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**Call** `validate_ostfp_audio_take_groups(source, limits, max_checks)`

**Returns** `OstfpAudioTakeGroupValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5376) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L952)

## validate_ostfp_core_resource_structure

[JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure)

**When to use**　Find invalid resource declarations in an embedded score.

**What you get**　Use the member and diagnostic location to find the declaration to correct.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Report resource structure findings at the actual Manifest Score member path.

~~~python
validate_ostfp_core_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpCoreResourceStructureInspection
~~~

**Call** `validate_ostfp_core_resource_structure(source, limits)`

**Returns** `OstfpCoreResourceStructureInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3642) · [Operation contract](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L955)

## validate_ostfp_manifest_asset_structure

[JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure)

**When to use**　Catch errors in asset lists and resource bindings before loading them.

**What you get**　Locate structural errors in Manifest asset and binding entries.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report Manifest asset and binding structure without resolving the declarations.

~~~python
validate_ostfp_manifest_asset_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestAssetStructureInspection
~~~

**Call** `validate_ostfp_manifest_asset_structure(source, limits)`

**Returns** `OstfpManifestAssetStructureInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3593) · [Operation contract](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L960)

## validate_ostfp_manifest_structure

[JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_manifest_structure)

**When to use**　Validate the Manifest document on its own.

**What you get**　Locate structural issues in the Manifest independently of package validation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

~~~python
validate_ostfp_manifest_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestStructureInspection
~~~

**Call** `validate_ostfp_manifest_structure(source, limits)`

**Returns** `OstfpManifestStructureInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3611) · [Operation contract](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L961)

## validate_ostfp_resource_structure

[JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [ES](../../../../es/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_resource_structure)

**When to use**　Check resource entries across score and DSP documents.

**What you get**　Get structural issues grouped by supported document.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report baseline Score and supported companion resource structure findings.

~~~python
validate_ostfp_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpResourceStructureInspection
~~~

**Call** `validate_ostfp_resource_structure(source, limits)`

**Returns** `OstfpResourceStructureInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3660) · [Operation contract](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1231)

## write_candidate_audio_comp_selection

[JA](../../../../ja/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_candidate_audio_comp_selection)

**When to use**　Change which audio comp will be selected when the project reopens.

**What you get**　Get a package with the saved selection updated. The playback engine assembles the audio for that selection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

~~~python
write_candidate_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None, *, retire_render_ids: tuple[str, ...]=(), retirement_history_id: str | None=None) -> ByteSequence
~~~

**Call** `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id, retire_render_ids=retire_render_ids, retirement_history_id=retirement_history_id)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6931) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1103)

## write_ostfp_audio_comp_selection

[JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection)

**When to use**　Change which audio comp will be selected when the project reopens.

**What you get**　Get a package with the saved selection updated. The playback engine assembles the audio for that selection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

~~~python
write_ostfp_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None) -> ByteSequence
~~~

**Call** `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6940) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L960)

## write_ostfp_comp_output_velocities

[JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities)

**When to use**　Adjust the velocities of output notes from an accepted comp.

**What you get**　Get a score or package with the matching output velocities updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

~~~python
write_ostfp_comp_output_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange], *, candidate: bool=False) -> ByteSequence
~~~

**Call** `write_ostfp_comp_output_velocities(source, expected, limits, max_checks, group_id, comp_id, selected_note_ids, changes, candidate=candidate)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6680) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L285)

## write_ostfp_note_splits

[JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_note_splits) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_note_splits) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_note_splits)

**When to use**　Save note splits in an OSTFP project that also contains assets.

**What you get**　Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

![The pitch 60 consistency sound is divided into two sounds of the same height.](../../../../../../sdk/reference/music/note-split.svg)

In this standalone Core edit, the held note at ticks 800–1040 becomes two notes at the same pitch, from 800 to 900 and from 920 to 1040. The 20 ticks between them are silent.

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

~~~python
write_ostfp_note_splits(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str], *, candidate: bool=False) -> ByteSequence
~~~

**Call** `write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, candidate=candidate)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6713) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.py#L151)

## write_ostfp_note_velocities

[JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_note_velocities)

**When to use**　Save note velocity edits inside an OSTFP project.

**What you get**　Get a ZIP with the selected velocities and affected bindings updated for a supported package layout.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

![Comparison of speed of 3 sounds. Only the two sounds you choose will change.](../../../../../../sdk/reference/music/velocity.svg)

In this standalone Core edit, the first note’s velocity rises from 60 to 70. The second note had no saved velocity and now receives 50. The note outside the selection stays at 55.

Write direct Score Note velocity changes with optional routing-only Production.

~~~python
write_ostfp_note_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, *, track_id: str, clip_id: str, selected_note_ids: list[str], changes: list[DraftVelocityChange], candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None, reviewed_score: ArtifactIdentity | None=None) -> ByteSequence
~~~

**Call** `write_ostfp_note_velocities(source, expected, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes, candidate=candidate, external_assets=external_assets, reviewed_score=reviewed_score)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6636) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/host.py#L138)

## write_ostfp_scale_additions

[JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_scale_additions)

**When to use**　Save an agreed scale so another application can read it without the tool.

**What you get**　Get the score or supported package with the scale added over the selected interval.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

~~~python
write_ostfp_scale_additions(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, start_tick: int, end_tick: int, proposal: bytes, *, candidate: bool=False) -> ByteSequence
~~~

**Call** `write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, candidate=candidate)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6698) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.py#L126)

## write_ostfp_velocity_batch

[JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [ES](../../../../es/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_velocity_batch)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

~~~python
write_ostfp_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, edits: Sequence[DraftClipVelocityEdit], *, candidate: bool=False) -> ByteSequence
~~~

**Call** `write_ostfp_velocity_batch(source, expected, limits, edits, candidate=candidate)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6665) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L368)
