# TypeScript · Open packages and resolve resources

[![English](../../../../../images/nav/lang-en.svg)](archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/archive.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/archive.md)



Open packages and resolve resources

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [addCandidateProductionHostExtension](#addcandidateproductionhostextension) | Save new host-extension settings in an existing production session. | Get a package with the extension added to a supported Production document. |
| [addOstfpScoreSubtitle](#addostfpscoresubtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [appendCandidateHistorySnapshotAndReissueEvidence](#appendcandidatehistorysnapshotandreissueevidence) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [assessOstfpNativeRestore](#assessostfpnativerestore) | Check the requirements before restoring saved plug-in state in another host | Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check. |
| [attachDraftPackageEvidence](#attachdraftpackageevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [bindOstfpProductionWave](#bindostfpproductionwave) | Use the original WAV that is unbound in the package again | Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references. |
| [clearOstfpAudioVisitCompSelection](#clearostfpaudiovisitcompselection) | Return a Visit to the default Take Group Comp | Stage a candidate that removes one Visit override and keeps the selections for other Visits. |
| [CoreSourceFramePosition](#coresourceframeposition) | Check the integer placement of an event near a half frame | Carries the Source Tick and reduced fraction, with exact half frames rounded to the even integer. |
| [CoreSourceTickPosition](#coresourcetickposition) | Find the exact tick position of an audio event | Return the audio frame and exact Source Tick as numerator and denominator strings. |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [DraftScoreMetadataEditOptions](#draftscoremetadataeditoptions) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [DraftTrackFreezeRequest](#drafttrackfreezerequest) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | Unfreeze every track in the project at once | Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved. |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | Unfreeze a track while keeping the current mixer settings | Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved. |
| [EditionOstfpPreflight](#editionostfppreflight) | Check available operations and required checks before opening an OSTFP | Assess exact retention, reading, preview, editing, rendering and real-time execution individually. |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | Open a 6.0 project and find issues in takes or companion documents | Use the report to find the package member and JSON Pointer. |
| [extractOstfpInterchangeOriginal](#extractostfpinterchangeoriginal) | Recover the original external file retained during import. | Get the bytes and identity of the selected source in its original media format. |
| [insertOstfpDeviceAutomationPoint](#insertostfpdeviceautomationpoint) | Add a device step automation point at an unoccupied Source Tick. | Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points. |
| [inspectCandidateAudioCompSelection](#inspectcandidateaudiocompselection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspectDraftOstfpTrackFreezes](#inspectdraftostfptrackfreezes) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [inspectDraftTrackFreezes](#inspectdrafttrackfreezes) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [inspectEditionOstfp](#inspecteditionostfp) | Open a released 6.0 project with its associated documents. | Access the project after checking Manifest 2.0.0 and its bindings to supported documents. |
| [inspectNativeOstfpCandidate](#inspectnativeostfpcandidate) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspectNativeOstfpDraft](#inspectnativeostfpdraft) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspectOstfp](#inspectostfp) | Explore the score and resources inside a project. | Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes. |
| [inspectOstfpAudioCompSelection](#inspectostfpaudiocompselection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspectOstfpHostInventory](#inspectostfphostinventory) | List documents and assets a host must handle before loading. | List the package contents. The host retrieves external assets. |
| [inspectOstfpMigrationSource](#inspectostfpmigrationsource) | Assess an older project before migration. | Inspect the original, score and package versions, documents, assets and blockers. |
| [inspectOstfpPrefix](#inspectostfpprefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspectOstfpProductionHostExtension](#inspectostfpproductionhostextension) | Pass production host-extension data to a compatible adapter. | Identify the extension payload and its document. The adapter interprets its internal format. |
| [inspectOstfpToolsEditScope](#inspectostfptoolseditscope) | Check companion documents before requesting velocity, scale or note split edits | Get the OSTFP identity and the path, role and reason for each document that needs review. |
| [inspectOstfpVelocityEditScope](#inspectostfpvelocityeditscope) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [inspectSuppliedOstfpExternalAsset](#inspectsuppliedostfpexternalasset) | Check whether a separately obtained audio asset is the one a project requires. | Compare bytes already obtained by the host with the declaration. The caller controls retrieval. |
| [materializeOstfpHarmonyCandidate](#materializeostfpharmonycandidate) | I want to apply a chord candidate to a copy of an existing OSTFP | Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes. |
| [materializeOstfpMelodyCandidate](#materializeostfpmelodycandidate) | Apply a Melody candidate to a clip in an existing project | Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments. |
| [materializeOstfpPhraseCandidate](#materializeostfpphrasecandidate) | Apply a three-part Phrase to an existing project in one edit | Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments. |
| [OpenedOstfp](#openedostfp) | Inspect audio frames or sidechains in an opened project | Keeps the original bytes and references available and exposes the audio-frame mappings and sidechain routes on the reader result. |
| [openProject](#openproject) | Open a score or project while retaining its original bytes. | Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets. |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | Check the trim, gain and fades of a comped take. | Compare candidate and output regions using their IDs, status and expected frame ranges. |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | Check the trim, gain and fades of a comped take. | Compare candidate and output regions using their IDs, status and expected frame ranges. |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | Determine which take and passage plays during repetitions or jumps. | Map each Visit to its source-score interval and trace the selected comp and asset ranges. |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | Determine which take and passage plays during repetitions or jumps. | Map each Visit to its source-score interval and trace the selected comp and asset ranges. |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | Determine which take and passage plays during repetitions or jumps. | Map each Visit to its source-score interval and trace the selected comp and asset ranges. |
| [OstfpAutomationValue](#ostfpautomationvalue) | Show which parameter value applies at the playback cursor. | Associate the lane and control target with the value's source and evaluated result. |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | Map a fit Region's playback position to the waveform cursor | Read the exact source frame as a fraction and check the stored pitch policy. |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | Schedule MIDI notes and events across finite Visit boundaries. | Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes. |
| [OstfpInspection](#ostfpinspection) | Explore the score and resources inside a project. | Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes. |
| [OstfpLimits](#ostfplimits) | Bound memory use when opening a large project. | Set limits appropriate to the caller on archive size, member count and decompressed data. |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | Select a take at playback using manual choices or activation order. | Supply live selection conditions to inspect the chosen comp, region and reasons for any fallback. |
| [OstfpLiveAudioOptions](#ostfpliveaudiooptions) | Select a take at playback using manual choices or activation order. | Supply live selection conditions to inspect the chosen comp, region and reasons for any fallback. |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpMidiEntryState](#ostfpmidientrystate) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | Determine the starting MIDI state after jumping into a song. | Inspect event order, bank, program, inherited values and uncertainties at the entry point. |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | Place a saved Region using its original audio and exact timing | Read the referenced audio, crop window, sample rate and exact start and end positions. |
| [OstfpNativePhase](#ostfpnativephase) | Find the source offset when starting playback inside an audio region. | Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling. |
| [OstfpNativeRestoreRequest](#ostfpnativerestorerequest) | Check the requirements before restoring saved plug-in state in another host | Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check. |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | Check whether a saved sidechain matches a port observed by the host | Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch. |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | Check whether a saved sidechain matches a port observed by the host | Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch. |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | Find the asset needed to restore a saved plug-in state. | Match the state asset to its device and check availability before handing it to the host. |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | Find where an output frame comes from during a repeat or jump | Identify the Visit and segment and obtain the original Source Tick before rounding. |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | Show candidate regions and mute state at a given tick. | Follow the current selection and routing to determine which regions and channels can play. |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | Show candidate regions and mute state at a given tick. | Follow the current selection and routing to determine which regions and channels can play. |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | List the audio asset selected for each region of a song. | Use saved selections and reported problems to identify playable regions. |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | List the audio asset selected for each region of a song. | Use saved selections and reported problems to identify playable regions. |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | Inspect the graph and connections needed to run a device with Portable DSP. | Find output nodes, referenced resources and required sidechains for execution. |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | Inspect the graph and connections needed to run a device with Portable DSP. | Find output nodes, referenced resources and required sidechains for execution. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | Display the saved order and state of mixer inserts. | Inspect enabled and bypassed devices, including any plug-in and saved state declared for a slot. |
| [OstfpProductionRoute](#ostfpproductionroute) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | Trace a channel's audio route to the master output. | Follow input and output connections to identify missing routes and other reported problems. |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | Read a saved sidechain source, gain and pan | Use the connection ID to read the source channel and pan, destination device and port, gain, tap and mute controls. |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | Locate fallback audio when a plug-in is unavailable. | Find the asset's declared device or region and its availability. |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | Find why an asset referenced by a graph or sidecar cannot be used. | Trace the source and target, resolution status and any metadata issue. |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | Find why an asset referenced by a graph or sidecar cannot be used. | Trace the source and target, resolution status and any metadata issue. |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | Check which signal paths remain active under solo or sidechaining. | Inspect the selected source channels and sidechain connections and their enabled state. |
| [OstfpSoloInspection](#ostfpsoloinspection) | Check which signal paths remain active under solo or sidechaining. | Inspect the selected source channels and sidechain connections and their enabled state. |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | Locate fallback audio when a plug-in is unavailable. | Find the asset's declared device or region and its availability. |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | Determine whether each track sounds on a repeat. | Inspect how the Visit is realized, solo state and routing to the master for that pass. |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | Determine whether each track sounds on a repeat. | Inspect how the Visit is realized, solo state and routing to the master for that pass. |
| [packageScore](#packagescore) | Give someone a standalone score as a project. | Get an OSTFP that preserves the original score, adds a Manifest and has been read back. |
| [preflightEditionOstfp](#preflighteditionostfp) | Check available operations and required checks before opening an OSTFP | Assess exact retention, reading, preview, editing, rendering and real-time execution individually. |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | Keep the reviewed project in history before binding a WAV | Specify the history destination and new evidence IDs, then recover the pre-edit evidence from history. |
| [readCoreSourceFramePositions](#readcoresourceframepositions) | Map Score events through tempo changes to audio sample positions | Integrates frames from the original BPM values and returns exact fractions and rounded positions. |
| [readCoreSourceTickPositions](#readcoresourcetickpositions) | Place WAV note candidates on the score from the WAV origin | Convert audio frame positions to reduced Source Tick fractions through tempo changes. |
| [readOstfpDocumentBytes](#readostfpdocumentbytes) | Extract a specific score or sidecar exactly as stored. | Get the document bytes after checking the declared path and digest. |
| [removeCandidateProductionHostExtension](#removecandidateproductionhostextension) | Remove one specified host extension from a project. | Get the package with the uniquely identified extension removed. |
| [removeOstfpDeviceAutomationPoint](#removeostfpdeviceautomationpoint) | Remove one point from a device's step automation. | Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points. |
| [removeOstfpScoreSubtitle](#removeostfpscoresubtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [replaceCandidatePackageTitleAndReissueEvidence](#replacecandidatepackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceCandidateProductionHostExtension](#replacecandidateproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [replaceCandidateScoreTitle](#replacecandidatescoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceDraftPackageTitleAndReissueEvidence](#replacedraftpackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceDraftScoreTitleAndReissueEvidence](#replacedraftscoretitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [replaceMinimalOstfpScoreTitle](#replaceminimalostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceOstfpDeviceAutomationPoint](#replaceostfpdeviceautomationpoint) | Edit one saved step automation point for a device. | Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash. |
| [replaceOstfpPluginState](#replaceostfppluginstate) | Save an edited state in an existing plug-in slot. | Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot. |
| [replaceOstfpScoreSubtitle](#replaceostfpscoresubtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replaceOstfpScoreTitle](#replaceostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceOstfpSidechainGain](#replaceostfpsidechaingain) | Save the static signal gain into a compressor or other detector | Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest. |
| [setCandidateScoreSubtitle](#setcandidatescoresubtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [setDraftScoreSubtitleAndReissueEvidence](#setdraftscoresubtitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [stageDraftTrackFreeze](#stagedrafttrackfreeze) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [stageDraftTrackRerender](#stagedrafttrackrerender) | Switch a frozen track to a new render | Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks. |
| [stageDraftTrackUnfreeze](#stagedrafttrackunfreeze) | Unfreeze a track while keeping the current mixer settings | Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved. |
| [stageDraftTrackUnfreezeAll](#stagedrafttrackunfreezeall) | Unfreeze every track in the project at once | Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved. |
| [stageOstfpAudioVisitCompSelection](#stageostfpaudiovisitcompselection) | Use another take or silence for one repeat of a section | Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices. |
| [stageOstfpNativeAudioRegionCrop](#stageostfpnativeaudioregioncrop) | Change the starting frame and length played from a bound WAV | Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo. |
| [stageOstfpNativeAudioRegionMove](#stageostfpnativeaudioregionmove) | Move a bound Audio Region to another position in the song | Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved. |
| [transferReviewedProductionHostExtension](#transferreviewedproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [UnboundOstfpResource](#unboundostfpresource) | Locate the package asset referenced by a document resource ID. | Follow bindings by document, resource type and ID to find unresolved resources. |
| [validateCandidateAudioModel](#validatecandidateaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateCandidateAudioTakeGroups](#validatecandidateaudiotakegroups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [validateDraftAudioModel](#validatedraftaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateEditionOstfp](#validateeditionostfp) | Open a 6.0 project and find issues in takes or companion documents | Use the report to find the package member and JSON Pointer. |
| [validateOstfp](#validateostfp) | Explain which step failed when opening a project. | Use diagnostics to see how far ZIP, Manifest and reference inspection progressed. |
| [validateOstfpAudioModel](#validateostfpaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateOstfpAudioTakeGroups](#validateostfpaudiotakegroups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [validateOstfpCoreResourceStructure](#validateostfpcoreresourcestructure) | Find invalid resource declarations in an embedded score. | Use the member and diagnostic location to find the declaration to correct. |
| [validateOstfpManifestAssetStructure](#validateostfpmanifestassetstructure) | Catch errors in asset lists and resource bindings before loading them. | Locate structural errors in Manifest asset and binding entries. |
| [validateOstfpManifestStructure](#validateostfpmanifeststructure) | Validate the Manifest document on its own. | Locate structural issues in the Manifest independently of package validation. |
| [validateOstfpResourceStructure](#validateostfpresourcestructure) | Check resource entries across score and DSP documents. | Get structural issues grouped by supported document. |
| [writeCandidateAudioCompSelection](#writecandidateaudiocompselection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |
| [writeOstfpAudioCompSelection](#writeostfpaudiocompselection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |
| [writeOstfpCompOutputVelocities](#writeostfpcompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeOstfpNoteSplits](#writeostfpnotesplits) | Save note splits in an OSTFP project that also contains assets. | Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated. |
| [writeOstfpNoteVelocities](#writeostfpnotevelocities) | Save note velocity edits inside an OSTFP project. | Get a ZIP with the selected velocities and affected bindings updated for a supported package layout. |
| [writeOstfpScaleAdditions](#writeostfpscaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeOstfpVelocityBatch](#writeostfpvelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |

## addCandidateProductionHostExtension

[JA](../../../../ja/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#addcandidateproductionhostextension)

**When to use**　Save new host-extension settings in an existing production session.

**What you get**　Get a package with the extension added to a supported Production document.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Append a new host extension to an existing candidate Production member.

~~~typescript
addCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**Call** `await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6850) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#addostfpscoresubtitle)

**When to use**　Add a subtitle to a score that has none.

**What you get**　Get the bytes of the score or project with the subtitle added.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~typescript
addOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Call** `await addOstfpScoreSubtitle(source, expected, subtitle, limits)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6055) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[JA](../../../../ja/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**When to use**　Keep a checkpoint to restore the current project.

**What you get**　Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~typescript
appendCandidateHistorySnapshotAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Call** `await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3564) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[JA](../../../../ja/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [ES](../../../../es/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#assessostfpnativerestore)

**When to use**　Check the requirements before restoring saved plug-in state in another host.

**What you get**　Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Bind a host's renderer observation to an active saved device and an exact archive.

~~~typescript
assessOstfpNativeRestore(project: OstfpInspection<CoreReadVersion>, request: OstfpNativeRestoreRequest): Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...
~~~

**Call** `await assessOstfpNativeRestore(project, request)`

**Returns** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[Declaration](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [Operation contract](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [Usage example](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[JA](../../../../ja/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#attachdraftpackageevidence)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Author and attach an active draft evidence document without binding its own ZIP identity.

~~~typescript
attachDraftPackageEvidence(source: Uint8Array, limits: OstfpLimits, role: PackageEvidenceRole, id: string, path: string, maxDocumentBytes: number): Promise<ByteSequence>
~~~

**Call** `await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3519) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[JA](../../../../ja/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#audiomodelplaybackerror)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
AudioModelPlaybackError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(readonly reason: "selection-conflict" \| "unresolved-plan" \| "participant-mute-automation", readonly renderId: string, readonly editPlanId: string, readonly sourceTick: number, readonly interval?: Readonly<{ planId: string; visitId: string; startTick: number; endTick: number }>): AudioModelPlaybackError` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5750) · [Operation contract](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[JA](../../../../ja/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [ES](../../../../es/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#bindostfpproductionwave)

**When to use**　Use the original WAV that is unbound in the package again.

**What you get**　Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a verified original PCM WAVE for an unbound Production audio source.

~~~typescript
bindOstfpProductionWave(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, resourceId: string, assetId: string, memberPath: string, wav: Uint8Array, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Call** `await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [Operation contract](../../API_REFERENCE.md#bind-the-original-production-wav) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[JA](../../../../ja/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection)

**When to use**　Return a Visit to the default Take Group Comp.

**What you get**　Stage a candidate that removes one Visit override and keeps the selections for other Visits.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Remove a finite Visit override so playback uses the saved Take Group selection.

~~~typescript
clearOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Call** `await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [Operation contract](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## CoreSourceFramePosition

[JA](../../../../ja/sdk/reference/typescript/archive.md#coresourceframeposition) · [ES](../../../../es/sdk/reference/typescript/archive.md#coresourceframeposition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#coresourceframeposition)

**When to use**　Check the integer placement of an event near a half frame.

**What you get**　Carries the Source Tick and reduced fraction, with exact half frames rounded to the even integer.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

One Source Tick, reduced exact frame fraction and nearest-even index.

~~~typescript
CoreSourceFramePosition
~~~

**Public members**

| Declaration | Description |
|---|---|
| `sourceTick: number` | — |
| `numerator: string` | Reduced exact frame numerator and denominator, written as decimal strings. |
| `denominator: string` | — |
| `sampleFrame: number` | Nearest sample index, rounded to the even index at exact half frames. |

**Used by** [readCoreSourceFramePositions](archive.md#readcoresourceframepositions)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1527)

## CoreSourceTickPosition

[JA](../../../../ja/sdk/reference/typescript/archive.md#coresourcetickposition) · [ES](../../../../es/sdk/reference/typescript/archive.md#coresourcetickposition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#coresourcetickposition)

**When to use**　Find the exact tick position of an audio event.

**What you get**　Return the audio frame and exact Source Tick as numerator and denominator strings.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Audio frame offset and its reduced exact Source Tick fraction.

~~~typescript
CoreSourceTickPosition
~~~

**Public members**

| Declaration | Description |
|---|---|
| `audioFrame: number` | — |
| `numerator: string` | — |
| `denominator: string` | — |

**Used by** [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1595)

## DraftAudioModelDeferredRender

[JA](../../../../ja/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftAudioModelDeferredRender
~~~

**Public members**

| Declaration | Description |
|---|---|
| `renderId: string` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `blockedBy: DraftAudioModelDiagnostic` | — |

**Used by** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3457)

## DraftAudioModelDiagnostic

[JA](../../../../ja/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftAudioModelDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

**Used by** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3452)

## DraftBoundTrackFreeze

[JA](../../../../ja/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftboundtrackfreeze)

**When to use**　Check whether a saved freeze matches its playback interval.

**What you get**　Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftBoundTrackFreeze
~~~

**Public members**

| Declaration | Description |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: readonly ("unbound-render" \| "unsupported-pcm" \| "pcm-declaration-mismatch" \| "timing-unavailable" \| "render-length-mismatch")[]` | — |
| `observedFrameCount: number \| null` | — |
| `expectedFrameCount: number \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L36)

## DraftOstfpTrackFreezeInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection)

**When to use**　Check whether a saved freeze matches its playback interval.

**What you get**　Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftOstfpTrackFreezeInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `productionPath: string` | — |
| `records: readonly DraftBoundTrackFreeze[]` | — |

**Used by** [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes)

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L44)

## DraftScoreMetadataEditOptions

[JA](../../../../ja/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [ES](../../../../es/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions)

**When to use**　Change a draft score title or subtitle and keep dependent documents consistent.

**What you get**　Apply supported metadata edits and reissue evidence. Edit options govern associated renders.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~typescript
DraftScoreMetadataEditOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `reissueAudioRenders?: boolean` | — |

**Used by** [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) · [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3594)

## DraftTrackFreezeInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezeinspection)

**When to use**　Show saved freeze status in a DAW and check broken references.

**What you get**　Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `records: readonly DraftTrackFreezeRecordInspection[]` | — |

**Used by** [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes)

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L31)

## DraftTrackFreezeRecordInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection)

**When to use**　Show saved freeze status in a DAW and check broken references.

**What you get**　Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeRecordInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `scoreSha256: string` | — |
| `inputProjectSha256: string` | — |
| `issues: readonly ( "missing-channel" \| "ambiguous-channel" \| "ineligible-channel" \| "stale-score" \| "missing-render-asset" \| "ambiguous-render-asset" \| "invalid-render-declaration" \| "channel-count-mismatch" )[]` | — |

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L19)

## DraftTrackFreezeRequest

[JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezerequest)

**When to use**　Save a verified render as freeze audio.

**What you get**　Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `inputProjectSha256: string` | — |

**Used by** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L50)

## DraftTrackFreezeStaging

[JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezestaging)

**When to use**　Save a verified render as freeze audio.

**What you get**　Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftTrackFreezeStaging
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**Used by** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L57)

## DraftTrackUnfreezeAllStaging

[JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging)

**When to use**　Unfreeze every track in the project at once.

**What you get**　Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftTrackUnfreezeAllStaging
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: readonly DraftTrackFreezeRecordInspection[]` | — |

**Used by** [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall)

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L69)

## DraftTrackUnfreezeStaging

[JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [ES](../../../../es/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackunfreezestaging)

**When to use**　Unfreeze a track while keeping the current mixer settings.

**What you get**　Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
DraftTrackUnfreezeStaging
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| null` | — |

**Used by** [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze)

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L63)

## EditionOstfpPreflight

[JA](../../../../ja/sdk/reference/typescript/archive.md#editionostfppreflight) · [ES](../../../../es/sdk/reference/typescript/archive.md#editionostfppreflight) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#editionostfppreflight)

**When to use**　Check available operations and required checks before opening an OSTFP.

**What you get**　Assess exact retention, reading, preview, editing, rendering and real-time execution individually.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Portable opening assessment. Preview concerns saved retained audio only.

~~~typescript
EditionOstfpPreflight
~~~

**Public members**

| Declaration | Description |
|---|---|
| `version: 1` | — |
| `originalIdentity: ArtifactIdentity \| null` | — |
| `declaredVersions: Readonly<{ package: string; score: string }> \| null` | Version pair claimed by the Manifest. This does not imply support or verification. |
| `documentVersions: Readonly<{ package: string; score: string; documents: readonly Readonly<{ path: string; family: string; version: string }>[]; }> \| null` | — |
| `scoreOverview?: Readonly<{ memberPath: string; version: "6.0.0"; title: string; ppq: number; identity: Readonly<ArtifactIdentity>; }> \| null` | Separately verified Score metadata, present only when explicitly requested. |
| `verifiedExternalAssets?: readonly Readonly<{ id: string; pointer: string; identity: Readonly<ArtifactIdentity>; }>[]` | Assets whose supplied bytes matched a Manifest declaration, in declaration order. |
| `operations: Readonly<Record<"read" \| "preserve" \| "edit" \| "preview" \| "offlineRender" \| "realTime", Operation> & { readScore?: Operation }>` | — |
| `retainedAudioCandidates: readonly Readonly<{ id: string; deviceId: string; graphId: string; assetId: string; assetStatus: string; savedRegionIds: readonly string[]; relationship: string \| null; issues: readonly string[]; }>[]` | — |
| `findings: readonly Finding[]` | — |

**Used by** [preflightEditionOstfp](archive.md#preflighteditionostfp)

[Declaration](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L109)

## EditionOstfpValidationReport

[JA](../../../../ja/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [ES](../../../../es/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#editionostfpvalidationreport)

**When to use**　Open a 6.0 project and find issues in takes or companion documents.

**What you get**　Use the report to find the package member and JSON Pointer.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Result and available locations from the bounded 6.0 package checks.

~~~typescript
EditionOstfpValidationReport
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: OstfpInspection<"6.0.0"> \| null` | — |
| `diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string }>[]` | — |
| `error: Readonly<Diagnostic> \| null` | — |
| `errorMemberPath: string \| null` | — |
| `errorPointer: string \| null` | — |
| `errorTargetId?: string` | Identifies the resource, asset or document named by the primary error, when available. |

**Used by** [validateEditionOstfp](archive.md#validateeditionostfp)

[Declaration](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L16)

## extractOstfpInterchangeOriginal

[JA](../../../../ja/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal)

**When to use**　Recover the original external file retained during import.

**What you get**　Get the bytes and identity of the selected source in its original media format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~typescript
extractOstfpInterchangeOriginal(source: Uint8Array, limits: OstfpLimits, sourceId: string): Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>
~~~

**Call** `await extractOstfpInterchangeOriginal(source, limits, sourceId)`

**Returns** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3208) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[JA](../../../../ja/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint)

**When to use**　Add a device step automation point at an unoccupied Source Tick.

**What you get**　Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage one new normalized point at an unoccupied Source Tick in a saved device step lane.

~~~typescript
insertOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**Call** `await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6744) · [Operation contract](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect saved Render references before changing the default Audio Comp selection.

~~~typescript
inspectCandidateAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**Call** `await inspectCandidateAudioCompSelection(source, limits, groupId, compId)`

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6514) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes)

**When to use**　Check whether a saved freeze matches its playback interval.

**What you get**　Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Check a freeze draft's embedded render and expected frame count without playing or rewriting the project.

~~~typescript
inspectDraftOstfpTrackFreezes(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftOstfpTrackFreezeInspection>
~~~

**Call** `await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)`

**Returns** `Promise<DraftOstfpTrackFreezeInspection>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [Operation contract](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes)

**When to use**　Show saved freeze status in a DAW and check broken references.

**What you get**　Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect saved draft freeze records against declared Production inputs and an independently known Score digest.

~~~typescript
inspectDraftTrackFreezes(source: Uint8Array, maxByteLength: number, activeScoreSha256: string): DraftTrackFreezeInspection
~~~

**Call** `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)`

**Returns** `DraftTrackFreezeInspection`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [Operation contract](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [Usage example](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspecteditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspecteditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspecteditionostfp)

**When to use**　Open a released 6.0 project with its associated documents.

**What you get**　Access the project after checking Manifest 2.0.0 and its bindings to supported documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open an edition package for read-only inspection, including all supported companion forms.

~~~typescript
inspectEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**Call** `await inspectEditionOstfp(source, limits, externalAssets)`

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3404) · [Operation contract](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate)

**When to use**　Open a project written in a specific candidate or early draft version.

**What you get**　Inspect supported content and access the original package and embedded documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open the M5 candidate package within the scoped companion contract.

~~~typescript
inspectNativeOstfpCandidate(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**Call** `await inspectNativeOstfpCandidate(source, limits)`

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3398) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectnativeostfpdraft)

**When to use**　Open a project written in a specific candidate or early draft version.

**What you get**　Inspect supported content and access the original package and embedded documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open a draft-1 package and retain the exact outer and history member bytes.

~~~typescript
inspectNativeOstfpDraft(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>
~~~

**Call** `await inspectNativeOstfpDraft(source, limits)`

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3392) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfp)

**When to use**　Explore the score and resources inside a project.

**What you get**　Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without writing to disk.

~~~typescript
inspectOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OpenedOstfp>
~~~

**Call** `await inspectOstfp(source, limits)`

**Returns** `Promise<OpenedOstfp>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3146) · [Operation contract](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [Usage example](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

~~~typescript
inspectOstfpAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**Call** `await inspectOstfpAudioCompSelection(source, limits, groupId, compId)`

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6521) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfphostinventory)

**When to use**　List documents and assets a host must handle before loading.

**What you get**　List the package contents. The host retrieves external assets.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return the saved version combination and local binding targets of an inspected OSTFP.

~~~typescript
inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>): Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>
~~~

**Call** `await inspectOstfpHostInventory(project)`

**Returns** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[Declaration](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpmigrationsource)

**When to use**　Assess an older project before migration.

**What you get**　Inspect the original, score and package versions, documents, assets and blockers.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect migration input without changing any original package bytes or version.

~~~typescript
inspectOstfpMigrationSource(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**Call** `await inspectOstfpMigrationSource(source, limits)`

**Returns** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4871) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpprefix)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Recognize the first two local records. Retain the input without extracting any members.

~~~typescript
inspectOstfpPrefix(source: Uint8Array, maxByteLength: number): OstfpPrefixInspection
~~~

**Call** `inspectOstfpPrefix(source, maxByteLength)`

**Returns** `OstfpPrefixInspection`

[Declaration](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension)

**When to use**　Pass production host-extension data to a compatible adapter.

**What you get**　Identify the extension payload and its document. The adapter interprets its internal format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Read one opaque Production host extension without changing the package or its source bytes.

~~~typescript
inspectOstfpProductionHostExtension(source: Uint8Array, limits: OstfpLimits, namespace: string, version: string, options: { readonly candidate?: boolean } = {}): Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>
~~~

**Call** `await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)`

**Returns** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6341) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfptoolseditscope)

**When to use**　Check companion documents before requesting velocity, scale or note split edits.

**What you get**　Get the OSTFP identity and the path, role and reason for each document that needs review.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Inspect edit dependencies, optionally using authorized external bytes in an edition package.

~~~typescript
inspectOstfpToolsEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**Call** `await inspectOstfpToolsEditScope(source, limits, options)`

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6309) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Inspect package and companion review requirements before proposing a velocity edit.

~~~typescript
inspectOstfpVelocityEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**Call** `await inspectOstfpVelocityEditScope(source, limits, options)`

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6331) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[JA](../../../../ja/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [ES](../../../../es/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset)

**When to use**　Check whether a separately obtained audio asset is the one a project requires.

**What you get**　Compare bytes already obtained by the host with the declaration. The caller controls retrieval.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check bytes supplied by a host after authorization, without fetching the URI.

~~~typescript
inspectSuppliedOstfpExternalAsset(project: OstfpInspection<CoreReadVersion>, assetId: string, source: Uint8Array, maxByteLength: number): Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>
~~~

**Call** `await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)`

**Returns** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate)

**When to use**　I want to apply a chord candidate to a copy of an existing OSTFP.

**What you get**　Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a new OSTFP 2.0 archive after checking a Harmony candidate and its original archive identity.

~~~typescript
materializeOstfpHarmonyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate): Promise<ByteSequence>
~~~

**Call** `await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6161) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate)

**When to use**　Apply a Melody candidate to a clip in an existing project.

**What you get**　Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a new OSTFP 2.0 with Melody notes in one Clip and rebind routing-only Production.

~~~typescript
materializeOstfpMelodyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate): Promise<ByteSequence>
~~~

**Call** `await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6174) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [ES](../../../../es/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate)

**When to use**　Apply a three-part Phrase to an existing project in one edit.

**What you get**　Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return one OSTFP 2.0 with three verified Phrase parts and rebind routing-only Production.

~~~typescript
materializeOstfpPhraseCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate): Promise<ByteSequence>
~~~

**Call** `await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6187) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L160)

## OpenedOstfp

[JA](../../../../ja/sdk/reference/typescript/archive.md#openedostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#openedostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#openedostfp)

**When to use**　Inspect audio frames or sidechains in an opened project.

**What you get**　Keeps the original bytes and references available and exposes the audio-frame mappings and sidechain routes on the reader result.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Package reader result with source-frame calculations and detector-route inspection.

~~~typescript
OpenedOstfp
~~~

**Public members**

| Declaration | Description |
|---|---|
| `inspectFitAudioRegionFrame(regionId: string, sourceTick: number, maxChecks: number): OstfpFitAudioRegionFrame` | Read an exact source position and pitch policy for a fit Region at the requested Source Tick. Read a bound fit Region's exact source frame at an in-range Source Tick. |
| `inspectPlanSourceTicks(planId: string, outputFrames: readonly number[], sampleRateHz: number, maxChecks: number): readonly OstfpPlanSourceTick[]` | Map finite Plan output frames to their Visit and original Source Tick. Map output frames from the start of an ordered finite Plan to exact original Source Ticks. |
| `inspectFitAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly OstfpFitAudioRegionFrame["sourceFrame"][]` | Request integer or fractional Source Ticks together and read fit Region source frames in input order. Map ordered integer or rational Source Ticks with one bound Region lookup. |
| `inspectNativeAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly (OstfpPlanSourceTick["sourceTick"] \| null)[]` | Map Source Ticks to the native crop, with null for positions without a source frame. |
| `inspectNativeAudioRegionPlacement(regionId: string, maxChecks: number): OstfpNativeAudioRegionPlacement` | — |
| `inspectNativeAudioRegionPlacements(regionIds: readonly string[], maxChecks: number): readonly OstfpNativeAudioRegionPlacement[]` | — |
| `inspectProductionSidechain(connectionId: string): OstfpProductionSidechain` | — |
| `inspectProductionSidechains(deviceId: string): readonly OstfpProductionSidechain[]` | — |
| `inspectNativeSidechainBinding(connectionId: string, port: OstfpNativeSidechainPort): OstfpNativeSidechainBindingStatus` | — |

**Used by** [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [inspectOstfp](archive.md#inspectostfp) · [makeFullProjectInventory](exchange.md#makefullprojectinventory) · [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L429)

## openProject

[JA](../../../../ja/sdk/reference/typescript/archive.md#openproject) · [ES](../../../../es/sdk/reference/typescript/archive.md#openproject) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#openproject)

**When to use**　Open the user's chosen .ostf or .ostfp in an editor.

**What you get**　Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Open a standalone Score or an OSTFP by its bytes and declared edition.

~~~typescript
openProject(source: Uint8Array, limits: OstfpLimits): Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**Call** `await openProject(source, limits)`

**Returns** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3174) · [Operation contract](../../API_REFERENCE.md#edition-companion-resources) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpAudioCropCheck

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiocropcheck)

**When to use**　Check the trim, gain and fades of a comped take.

**What you get**　Compare candidate and output regions using their IDs, status and expected frame ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpAudioCropCheck
~~~

**Public members**

| Declaration | Description |
|---|---|
| `groupId: string` | — |
| `compId: string` | — |
| `outputRegionId: string` | — |
| `candidateRegionId: string \| null` | — |
| `status: "exact" \| "differs" \| "unresolved"` | — |
| `gainStatus: "exact" \| "differs" \| "unresolved"` | — |
| `fadeStatus: "exact" \| "differs" \| "unrepresentable" \| "unresolved"` | — |
| `idealFrameRange: Readonly<{ start: Readonly<{ numerator: string; denominator: string }>; end: Readonly<{ numerator: string; denominator: string }>; }> \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L239)

## OstfpAudioSelectionDiagnostic

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic)

**When to use**　Check the trim, gain and fades of a comped take.

**What you get**　Compare candidate and output regions using their IDs, status and expected frame ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpAudioSelectionDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: "missing-region" \| "conflicting-region" \| "invalid-take-group-channel" \| "missing-active-comp" \| "managed-region-automation" \| "duplicate-visit-override" \| "unresolved-finite-visit" \| "invalid-visit-source" \| "visit-override-outside-group" \| "unresolved-visit-comp" \| AudioTransitionCode \| AudioMemberCode \| AudioCropDiagnosticCode \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `subjectId: string` | — |
| `cropCheck?: OstfpAudioCropCheck` | — |

**Used by** [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) · [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L158)

## OstfpAudioVisitInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection)

**When to use**　Determine which take and passage plays during repetitions or jumps.

**What you get**　Map each Visit to its source-score interval and trace the selected comp and asset ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpAudioVisitInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `cropChecks: readonly OstfpAudioCropCheck[]` | — |
| `groups: readonly { readonly groupId: string; readonly compId: string \| null; readonly source: "saved" \| "visit" }[]` | — |
| `segments: readonly OstfpAudioVisitSegment[]` | — |
| `slices: readonly OstfpAudioVisitSlice[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L253)

## OstfpAudioVisitSegment

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment)

**When to use**　Determine which take and passage plays during repetitions or jumps.

**What you get**　Map each Visit to its source-score interval and trace the selected comp and asset ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpAudioVisitSegment
~~~

**Public members**

| Declaration | Description |
|---|---|
| `sourceStartTick: number` | — |
| `sourceEndTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `entry: "visit-entry" \| "continuous" \| "hard-cut"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L205)

## OstfpAudioVisitSlice

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitslice)

**When to use**　Determine which take and passage plays during repetitions or jumps.

**What you get**　Map each Visit to its source-score interval and trace the selected comp and asset ranges.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpAudioVisitSlice
~~~

**Public members**

| Declaration | Description |
|---|---|
| `regionId: string` | — |
| `assetId: string` | — |
| `segmentIndex: number` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `regionStartOffsetTicks: number` | — |
| `regionEndOffsetTicks: number` | — |
| `regionDurationTicks: number` | — |
| `phase: Readonly< OstfpNativePhase \| { mode: "fit"; denominator: string; startNumerator: string; endNumerator: string } >` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L222)

## OstfpAutomationValue

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpautomationvalue)

**When to use**　Show which parameter value applies at the playback cursor.

**What you get**　Associate the lane and control target with the value's source and evaluated result.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpAutomationValue
~~~

**Public members**

| Declaration | Description |
|---|---|
| `laneId: string` | — |
| `targetKind: string` | — |
| `targetId: string` | — |
| `parameter: string` | — |
| `source: "static" \| "point" \| "linear" \| "held" \| "unresolved-baseline" \| "outside-region"` | — |
| `value: number \| boolean \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L274)

## OstfpFitAudioRegionFrame

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe)

**When to use**　Map a fit Region's playback position to the waveform cursor.

**What you get**　Read the exact source frame as a fraction and check the stored pitch policy.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Exact source frame of a bound fit Audio Region at an authored Source Tick.

~~~typescript
OstfpFitAudioRegionFrame
~~~

**Public members**

| Declaration | Description |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sourceTick: number` | — |
| `sourceFrame: Readonly<{ numerator: string; denominator: string }>` | — |
| `pitchPolicy: "followRate" \| "preserve"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1545) · [Operation contract](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFixedVisitEvents

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpfixedvisitevents)

**When to use**　Schedule MIDI notes and events across finite Visit boundaries.

**What you get**　Relate note-on, note-off and discrete events in the Visit to their source tracks, clips and notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpFixedVisitEvents
~~~

**Public members**

| Declaration | Description |
|---|---|
| `midiEntryPrograms: readonly OstfpMidiEntryProgram[]` | — |
| `midiEntryState: readonly OstfpMidiEntryState[]` | — |
| `midiEntryOrder: readonly OstfpMidiEntryOrder[]` | — |
| `midiEntryWarnings: readonly OstfpMidiEntryWarning[]` | — |
| `gates: readonly { readonly trackId: string; readonly clipId: string; readonly noteId: string; readonly sourceAttackTick: number; readonly sourceReleaseTick: number; readonly onset: boolean; readonly cut: boolean; readonly conditional: boolean }[]` | — |
| `midiEvents: readonly { readonly trackId: string; readonly clipId: string; readonly eventId: string; readonly targetNoteId: string \| null; readonly status: "untargeted" \| "target-not-active" \| "conditional-target" \| "target-active" }[]` | — |
| `unsupportedTrackIds: readonly string[]` | — |
| `clipChoiceDependencyDiagnostics: readonly CoreTakeGroupDiagnostic[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L371)

## OstfpInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpinspection)

**When to use**　Explore the score and resources inside a project.

**What you get**　Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `inspectPreparedSessionRoute(): Readonly<{ planId: string; visitId: string; anchorIndex: number; route: ReturnType<typeof inspectBoundScorePerformancePlanRoute> }> \| null` | Check the starting conditions and play routes saved in the prepared session. |
| `inspectPerformancePlanRoute(planId: string): ReturnType<typeof inspectBoundScorePerformancePlanRoute>` | Follow a limited play plan and see which areas of the score are played in what order. |
| `inspectProductionDeviceChain(channelId: string): readonly OstfpProductionDeviceSlot[]` | Get the channel’s equipment slot and stored state in order. |
| `inspectAudioVisitOverrideDiagnostics(maxChecks: number, includeSavedSelection?: boolean): readonly OstfpAudioSelectionDiagnostic[]` | Visit shows the voice selection problem arising from another take specification along with the object. |
| `inspectVisitPlayback(planId: string, visitId: string, visitTick: number, maxChecks: number): OstfpVisitPlaybackInspection` | Check the selection and production status in the carcass position in Visit. |
| `inspectPlaybackAt(sourceTick: number): OstfpPlaybackAtInspection` | Check the material and preparation required for play at the score. |
| `inspectProductionAutomation(sourceTick: number): readonly OstfpAutomationValue[]` | The indicated ticket on the score evaluates the value of the stored automation trains. |
| `inspectLiveAudioComp(groupId: string, options?: OstfpLiveAudioOptions): OstfpLiveAudioInspection` | Check the comp selected in the live start conditions and keep the saved options. |
| `validateVisitAudioModel(planId: string, visitId: string, maxChecks: number, maxIntervals: number): { readonly checkedIntervals: number; readonly visitEndTick: number }` | Check the audio model within Visit and get the number of confirmed areas and the end of Visit. |
| `inspectAudioVisit(planId: string, visitId: string, maxChecks: number): OstfpAudioVisitInspection` | In this repeated play Visit, we will check which comp audio zone is used. |
| `storedRenderers: OstfpStoredRenderersInspection \| null` | — |
| `playback: OstfpPlaybackInspection \| null` | — |
| `productionRouting: OstfpProductionRoutingInspection \| null` | — |
| `portableDeviceDependencies: readonly OstfpPortableDeviceInspection[]` | — |
| `scope: "manifest-member-bindings"` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection<Version>` | — |
| `history?: Awaited<ReturnType<typeof validateNativeOstfpHistory>>` | — |
| `scorePath: string` | — |
| `memberPaths: readonly string[]` | — |
| `opaqueDocumentPaths: readonly string[]` | — |
| `requiredOpaqueDocumentPaths: readonly string[]` | — |
| `dspGraphIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |
| `unboundResources: readonly UnboundOstfpResource[]` | — |
| `unresolvedExternalAssetIds: readonly string[]` | — |
| `resolveExternalAsset(assetId: string): ByteSequence` | Return the verified host-supplied snapshot of a Manifest external asset. |
| `readMember(path: string): ByteSequence` | Read the files in the package in the specified path. |
| `resolveResource(documentPath: string, resourceKind: string, resourceId: string): ByteSequence` | Identify and use the asset referred to in the document. |

**Used by** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) · [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) · [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) · [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) · [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L394) · [Operation contract](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpLimits

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfplimits) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfplimits) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfplimits)

**When to use**　Bound memory use when opening a large project.

**What you get**　Set limits appropriate to the caller on archive size, member count and decompressed data.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpLimits
~~~

**Public members**

| Declaration | Description |
|---|---|
| `maxArchiveBytes: number` | — |
| `maxMembers: number` | — |
| `maxExpandedBytes: number` | — |

**Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)

[Declaration](../../../../../../sdk/typescript/src/zip.ts#L18) · [Operation contract](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpliveaudioinspection)

**When to use**　Select a take at playback using manual choices or activation order.

**What you get**　Supply live selection conditions to inspect the chosen comp, region and reasons for any fallback.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpLiveAudioInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `groupId: string` | — |
| `compId: string \| null` | — |
| `source: "saved" \| "manual" \| "cycle" \| "random" \| "weighted" \| "fallback"` | — |
| `fallbackReason: "unknown-manual-comp" \| "missing-launch-index" \| "missing-unit-draw" \| null` | — |
| `regionIds: readonly string[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L266)

## OstfpLiveAudioOptions

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpliveaudiooptions)

**When to use**　Select a take at playback using manual choices or activation order.

**What you get**　Supply live selection conditions to inspect the chosen comp, region and reasons for any fallback.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpLiveAudioOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `manualCompId?: string \| null` | — |
| `launchIndex?: number` | — |
| `unitDraw?: number` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L260)

## OstfpMidiEntryOrder

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientryorder)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryOrder
~~~

**Public members**

| Declaration | Description |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: number \| null` | — |
| `order: number` | — |
| `value: number` | — |
| `orderStatus: "unique-key" \| "tied-key" \| "unresolved-route"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L346)

## OstfpMidiEntryProgram

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientryprogram)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryProgram
~~~

**Public members**

| Declaration | Description |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bankMsb: number \| null` | — |
| `bankLsb: number \| null` | — |
| `status: "explicit" \| "missing-bank" \| "ambiguous-order"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L364)

## OstfpMidiEntryState

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientrystate)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryState
~~~

**Public members**

| Declaration | Description |
|---|---|
| `busId: string` | — |
| `channel: number` | — |
| `eventType: OstfpMidiEntryWarning["eventType"]` | — |
| `controller: number \| null` | — |
| `sourceEntryTick: number` | — |
| `value: number \| null` | — |
| `status: "explicit" \| "tied-key"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L354)

## OstfpMidiEntryWarning

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientrywarning)

**When to use**　Determine the starting MIDI state after jumping into a song.

**What you get**　Inspect event order, bank, program, inherited values and uncertainties at the entry point.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpMidiEntryWarning
~~~

**Public members**

| Declaration | Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `eventId: string` | — |
| `eventType: "controlChange" \| "programChange" \| "pitchBend"` | — |
| `channel: number \| null` | — |
| `sourceEventTick: number` | — |
| `sourceEntryTick: number` | — |
| `busId: string \| null` | — |
| `busStatus: "resolved" \| "undeclared" \| "missing" \| "ambiguous"` | — |
| `effectiveChannel: number \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L333)

## OstfpNativeAudioRegionPlacement

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement)

**When to use**　Place a saved Region using its original audio and exact timing.

**What you get**　Read the referenced audio, crop window, sample rate and exact start and end positions.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Exact positions of a saved native Audio Region and its bound source crop.

~~~typescript
OstfpNativeAudioRegionPlacement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sampleRateHz: number` | — |
| `sourceStartFrame: number` | — |
| `sourceFrameCount: number` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1556) · [Operation contract](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativephase) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativephase) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativephase)

**When to use**　Find the source offset when starting playback inside an audio region.

**What you get**　Read start and end phase and fractional frames to choose boundary rounding and end-of-asset handling.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
type OstfpNativePhase = Readonly<{ mode: "native"; sourceStartFrame: number; sourceFrameCount: number; } & ( { status: "missing-sample-rate" | "invalid-tempo-map" | "missing-tempo" | "precision-limit" } | { status: "integrated"; start: { readonly numerator: string; readonly denominator: string }; end: { readonly numerator: string; readonly denominator: string }; exhaustion: "exhausted-at-entry" | "reaches-window-end" | "within-window" } )>
~~~

[Declaration](../../../../../../sdk/typescript/src/package.ts#L213)

## OstfpNativeRestoreRequest

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativerestorerequest)

**When to use**　Check the requirements before restoring saved plug-in state in another host.

**What you get**　Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpNativeRestoreRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `channelId: string` | — |
| `deviceId: string` | — |
| `expectedArchiveSha256: string` | — |
| `renderer: { readonly format: string; readonly pluginId: string; readonly version?: string; readonly namespace?: string; } \| null` | — |

**Used by** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore)

[Declaration](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L5)

## OstfpNativeSidechainBindingStatus

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus)

**When to use**　Check whether a saved sidechain matches a port observed by the host.

**What you get**　Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
type OstfpNativeSidechainBindingStatus = "device-mismatch" | "port-mismatch" | "width-mismatch" | "disabled" | "matched"
~~~

[Declaration](../../../../../../sdk/typescript/src/package.ts#L459)

## OstfpNativeSidechainPort

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativesidechainport)

**When to use**　Check whether a saved sidechain matches a port observed by the host.

**What you get**　Compare device and plug-in identity, port ID and channel count to distinguish the causes of a mismatch.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

A sidechain input observed on one loaded device by a host adapter.

~~~typescript
OstfpNativeSidechainPort
~~~

**Public members**

| Declaration | Description |
|---|---|
| `deviceId: string` | — |
| `format: "clap" \| "vst3" \| "au"` | — |
| `pluginId: string` | — |
| `portId: string` | — |
| `channels: number` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L451) · [Operation contract](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativestateinspection)

**When to use**　Find the asset needed to restore a saved plug-in state.

**What you get**　Match the state asset to its device and check availability before handing it to the host.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpNativeStateInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `deviceId: string` | — |
| `assetId: string` | — |
| `requiredBySavedSelection: boolean` | — |
| `status: OstfpStoredAssetStatus \| "missing-plugin"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L180)

## OstfpPlanSourceTick

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplansourcetick)

**When to use**　Find where an output frame comes from during a repeat or jump.

**What you get**　Identify the Visit and segment and obtain the original Source Tick before rounding.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Original Source Tick of an output frame in an ordered finite Plan.

~~~typescript
OstfpPlanSourceTick
~~~

**Public members**

| Declaration | Description |
|---|---|
| `outputFrame: number` | — |
| `visitId: string` | — |
| `segmentIndex: number` | — |
| `sourceTick: Readonly<{ numerator: string; denominator: string }>` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1537) · [Operation contract](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackatinspection)

**When to use**　Show candidate regions and mute state at a given tick.

**What you get**　Follow the current selection and routing to determine which regions and channels can play.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpPlaybackAtInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `sourceTick: number` | — |
| `regions: readonly OstfpPlaybackAtRegion[]` | — |
| `deviceStates: readonly { readonly deviceId: string; readonly enabled: boolean; readonly bypass: boolean }[]` | — |
| `portableDevices: readonly OstfpPortableDeviceInspection[]` | — |
| `nativeStateRequirements: readonly Pick<OstfpNativeStateInspection, "deviceId" \| "assetId" \| "status">[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L311)

## OstfpPlaybackAtRegion

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackatregion)

**When to use**　Show candidate regions and mute state at a given tick.

**What you get**　Follow the current selection and routing to determine which regions and channels can play.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpPlaybackAtRegion
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `assetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `regionMuted: boolean` | — |
| `channelMuted: boolean \| null` | — |
| `status: OstfpPlaybackRegionInspection["status"]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L283)

## OstfpPlaybackInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackinspection)

**When to use**　List the audio asset selected for each region of a song.

**What you get**　Use saved selections and reported problems to identify playable regions.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpPlaybackInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `selectionDiagnostics: readonly OstfpAudioSelectionDiagnostic[]` | — |
| `regions: readonly OstfpPlaybackRegionInspection[]` | — |
| `selectionIssues: readonly string[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L172)

## OstfpPlaybackRegionInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection)

**When to use**　List the audio asset selected for each region of a song.

**What you get**　Use saved selections and reported problems to identify playable regions.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpPlaybackRegionInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `sourceAssetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `status: "not-required" \| "selection-conflict" \| "invalid-channel" \| "undeclared" \| "wrong-kind" \| "source-frame-range" \| "bound" \| "unbound"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L150)

## OstfpPlaybackRouteAt

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackrouteat)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpPlaybackRouteAt
~~~

**Public members**

| Declaration | Description |
|---|---|
| `gate: "passes" \| "disabled" \| "muted" \| "unresolved"` | — |
| `tapPoint: "preFader" \| "postFader" \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L293)

## OstfpPlaybackRoutingAt

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackroutingat)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpPlaybackRoutingAt
~~~

**Public members**

| Declaration | Description |
|---|---|
| `solo: OstfpSoloInspection \| null` | — |
| `edges: readonly OstfpPlaybackRouteAt[]` | — |
| `masterPathChannelIds: readonly string[] \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L305)

## OstfpPortableDeviceInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection)

**When to use**　Inspect the graph and connections needed to run a device with Portable DSP.

**What you get**　Find output nodes, referenced resources and required sidechains for execution.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~typescript
OstfpPortableDeviceInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `routing: OstfpPortableRoutingInspection \| null` | — |
| `deviceId: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `graphId: string \| null` | — |
| `status: "disabled" \| "missing-graph" \| "role-mismatch" \| "missing-production-pin" \| "invalid-connections" \| "instantaneous-cycle" \| "mapped"` | — |
| `outputNodeIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L123)

## OstfpPortableRoutingInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpportableroutinginspection)

**When to use**　Inspect the graph and connections needed to run a device with Portable DSP.

**What you get**　Find output nodes, referenced resources and required sidechains for execution.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~typescript
OstfpPortableRoutingInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `channelId: string \| null` | — |
| `slotStatus: "missing-slot" \| "ambiguous-slot" \| "slot-width-mismatch" \| "mapped"` | — |
| `sidechains: readonly OstfpSidechainInspection[]` | — |
| `missingRequiredSidechainPortIds: readonly string[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L116)

## OstfpPrefixInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpprefixinspection)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpPrefixInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `scope: "local-header-prefix"` | — |

**Used by** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[Declaration](../../../../../../sdk/typescript/src/ostfp.ts#L3)

## OstfpProductionDeviceSlot

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot)

**When to use**　Display the saved order and state of mixer inserts.

**What you get**　Inspect enabled and bypassed devices, including any plug-in and saved state declared for a slot.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpProductionDeviceSlot
~~~

**Public members**

| Declaration | Description |
|---|---|
| `deviceId: string` | — |
| `role: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `onUnavailable: "reportAndPreserve" \| "preserveAndBypass" \| "preserveAndSilence" \| null` | — |
| `plugin: Readonly<RecordValue> \| null` | — |
| `state: OstfpNativeStateInspection \| null` | — |
| `stateBytes: ByteSequence \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L479)

## OstfpProductionRoute

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionroute) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionroute) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionroute)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpProductionRoute
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: "output" \| "send" \| "sidechain"` | — |
| `sourceChannelId: string` | — |
| `targetChannelId: string` | — |
| `enabled: boolean` | — |
| `id?: string` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L134)

## OstfpProductionRoutingInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection)

**When to use**　Trace a channel's audio route to the master output.

**What you get**　Follow input and output connections to identify missing routes and other reported problems.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpProductionRoutingInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `edges: readonly OstfpProductionRoute[]` | — |
| `issues: readonly { readonly path: string; readonly code: string }[]` | — |
| `cycleStatus: "detected" \| "indeterminate" \| "not-detected"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L142)

## OstfpProductionSidechain

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionsidechain)

**When to use**　Read a saved sidechain source, gain and pan.

**What you get**　Use the connection ID to read the source channel and pan, destination device and port, gain, tap and mute controls.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Saved connection, destination and source controls in a resolved Production routing graph.

~~~typescript
OstfpProductionSidechain
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `sourceChannels: 1 \| 2` | — |
| `sourceGainDb: number` | — |
| `sourcePan?: number` | The saved source pan, when present in the Production channel. |
| `sourceMuted: boolean` | — |
| `targetChannelId: string` | — |
| `targetDeviceId: string` | — |
| `targetPortId: string` | — |
| `tapPoint: "preFader" \| "postFader"` | — |
| `followMute: boolean` | — |
| `gainDb: number` | — |
| `enabled: boolean` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L462) · [Operation contract](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection)

**When to use**　Locate fallback audio when a plug-in is unavailable.

**What you get**　Find the asset's declared device or region and its availability.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpRenderAlternativeInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `relationship?: "unassessed" \| "approximation"` | — |
| `basis?: "author-declaration" \| "authored-fixture"` | — |
| `deviceId: string` | — |
| `graphId: string` | — |
| `assetId: string` | — |
| `assetStatus: OstfpStoredAssetStatus` | — |
| `regionIds: readonly string[]` | — |
| `savedRegionIds: readonly string[]` | — |
| `issues: readonly string[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L187)

## OstfpResourceMetadataIssue

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue)

**When to use**　Find why an asset referenced by a graph or sidecar cannot be used.

**What you get**　Trace the source and target, resolution status and any metadata issue.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
type OstfpResourceMetadataIssue = | "coefficient-byte-length" | "sample-rate" | "audio-channels" | "source-frame-range" | "sample-loop-range"
~~~

[Declaration](../../../../../../sdk/typescript/src/package.ts#L90)

## OstfpResourceUseInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpresourceuseinspection)

**When to use**　Find why an asset referenced by a graph or sidecar cannot be used.

**What you get**　Trace the source and target, resolution status and any metadata issue.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpResourceUseInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `dspGraphId: string \| null` | — |
| `metadataIssues: readonly OstfpResourceMetadataIssue[]` | — |
| `documentPath: string` | — |
| `sourcePointer: string` | — |
| `targetDocumentPath: string \| null` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |
| `status: "bound" \| "unbound" \| "undeclared" \| "wrong-kind" \| "missing-production" \| "missing-production-pin"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L97)

## OstfpScoreSubtitleEditPreview

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview for a Score subtitle replacement.

~~~typescript
OstfpScoreSubtitleEditPreview
~~~

**Used by** [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4965)

## OstfpScoreSubtitlePresenceEditPreview

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview for adding or removing the Score subtitle.

~~~typescript
OstfpScoreSubtitlePresenceEditPreview
~~~

**Used by** [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) · [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4967)

## OstfpScoreTitleEditPreview

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview for a Score title replacement.

~~~typescript
OstfpScoreTitleEditPreview
~~~

**Used by** [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4964)

## OstfpScoreTitleImpact

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoretitleimpact)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpScoreTitleImpact
~~~

**Public members**

| Declaration | Description |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |
| `targetPath: string` | — |
| `kind: "score-digest" \| "companion-digest" \| "production-digest"` | — |
| `currentSha256: string` | — |
| `resultingSha256?: string` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4945)

## OstfpSidechainInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpsidechaininspection)

**When to use**　Check which signal paths remain active under solo or sidechaining.

**What you get**　Inspect the selected source channels and sidechain connections and their enabled state.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpSidechainInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `targetPortId: string` | — |
| `enabled: boolean` | — |
| `status: "unknown-port" \| "duplicate-target" \| "invalid-target" \| "missing-source" \| "invalid-source" \| "width-mismatch" \| "disabled" \| "mapped"` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L108)

## OstfpSoloInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpsoloinspection)

**When to use**　Check which signal paths remain active under solo or sidechaining.

**What you get**　Inspect the selected source channels and sidechain connections and their enabled state.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpSoloInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `active: boolean` | — |
| `selectedSourceChannelIds: readonly string[]` | — |
| `sourceChannelIdsWithMasterPath: readonly string[]` | — |
| `eligibleSidechainIds: readonly string[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L298)

## OstfpStoredRenderersInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection)

**When to use**　Locate fallback audio when a plug-in is unavailable.

**What you get**　Find the asset's declared device or region and its availability.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~typescript
OstfpStoredRenderersInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `nativeStates: readonly OstfpNativeStateInspection[]` | — |
| `alternatives: readonly OstfpRenderAlternativeInspection[]` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L200)

## OstfpVelocityEditReview

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvelocityeditreview)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
OstfpVelocityEditReview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `documentPath: string` | — |
| `role: string` | — |
| `reasons: readonly string[]` | — |

**Used by** [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) · [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6295)

## OstfpVelocityEditReviewError

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
OstfpVelocityEditReviewError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(readonly reviews: readonly OstfpVelocityEditReview[]): OstfpVelocityEditReviewError` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6301) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVisitPlaybackInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection)

**When to use**　Determine whether each track sounds on a repeat.

**What you get**　Inspect how the Visit is realized, solo state and routing to the master for that pass.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpVisitPlaybackInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `fixedEvents: OstfpFixedVisitEvents` | — |
| `scoreTracks: readonly OstfpVisitScoreTrackInspection[]` | — |
| `visitTick: number` | — |
| `segmentIndex: number` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L385)

## OstfpVisitScoreTrackInspection

[JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [ES](../../../../es/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection)

**When to use**　Determine whether each track sounds on a repeat.

**What you get**　Inspect how the Visit is realized, solo state and routing to the master for that pass.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
OstfpVisitScoreTrackInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `trackId: string` | — |
| `channelId: string \| null` | — |
| `enabled: boolean` | — |
| `realization: "fixed" \| "open" \| "silent" \| "unspecified"` | — |
| `realizationSource: "part" \| "plan-default"` | — |
| `playingRole: string \| null` | — |
| `playingRoleSource: "visit-part" \| "direction" \| "track" \| null` | — |
| `status: "track-disabled" \| "fixed-input" \| "requires-realization" \| "silent" \| "unspecified"` | — |
| `soloSelected: boolean \| null` | — |
| `masterPath: boolean \| null` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L320)

## packageScore

[JA](../../../../ja/sdk/reference/typescript/archive.md#packagescore) · [ES](../../../../es/sdk/reference/typescript/archive.md#packagescore) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#packagescore)

**When to use**　Give someone a standalone score as a project.

**What you get**　Get an OSTFP that preserves the original score, adds a Manifest and has been read back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Create a three-member OSTFP from a standalone Score, preserving its original bytes.

~~~typescript
packageScore(source: Uint8Array, limits: OstfpLimits, projectId: string, title: string): Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**Call** `await packageScore(source, limits, projectId, title)`

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3153) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[JA](../../../../ja/sdk/reference/typescript/archive.md#preflighteditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#preflighteditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#preflighteditionostfp)

**When to use**　Check available operations and required checks before opening an OSTFP.

**What you get**　Assess exact retention, reading, preview, editing, rendering and real-time execution individually.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Assess opening and exact input retention. Opt in to a separately verified Score overview.

~~~typescript
preflightEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>, options: Readonly<{ includeScoreOverview?: boolean; expectedArchiveSha256?: string }> = {}): Promise<EditionOstfpPreflight>
~~~

**Call** `await preflightEditionOstfp(source, limits, externalAssets, options)`

**Returns** `Promise<EditionOstfpPreflight>`

[Declaration](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition)

**When to use**　Preview adding a subtitle to a song that has none.

**What you get**　Get a preview that can be compared with the original identity.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview the package impact of inserting a missing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleAddition(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**Call** `await previewOstfpScoreSubtitleAddition(source, subtitle, limits)`

**Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5966) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleEdit(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitleEditPreview>>
~~~

**Call** `await previewOstfpScoreSubtitleEdit(source, subtitle, limits)`

**Returns** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5957) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview the package impact of deleting an existing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleRemoval(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**Call** `await previewOstfpScoreSubtitleRemoval(source, limits)`

**Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5975) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [ES](../../../../es/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoretitleedit)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Inventory the verified native digest bindings affected by a Score title edit.

~~~typescript
previewOstfpScoreTitleEdit(source: Uint8Array, title: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreTitleEditPreview>>
~~~

**Call** `await previewOstfpScoreTitleEdit(source, title, limits)`

**Returns** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5948) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## ProductionWaveEvidenceReview

[JA](../../../../ja/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [ES](../../../../es/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#productionwaveevidencereview)

**When to use**　Keep the reviewed project in history before binding a WAV.

**What you get**　Specify the history destination and new evidence IDs, then recover the pre-edit evidence from history.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

~~~typescript
ProductionWaveEvidenceReview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `historyId: string` | — |
| `historyPath: string` | — |
| `newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>` | — |
| `maxDocumentBytes: number` | — |

**Used by** [bindOstfpProductionWave](archive.md#bindostfpproductionwave) · [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) · [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) · [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) · [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove)

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L11) · [Operation contract](../../API_REFERENCE.md#bind-the-original-production-wav)

## readCoreSourceFramePositions

[JA](../../../../ja/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [ES](../../../../es/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readcoresourceframepositions)

**When to use**　Map Score events through tempo changes to audio sample positions.

**What you get**　Integrates frames from the original BPM values and returns exact fractions and rounded positions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Map ordered Source Ticks to exact frames and nearest-even sample indices at a chosen sample rate.

~~~typescript
readCoreSourceFramePositions(source: Uint8Array, sourceTicks: readonly number[], sampleRateHz: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceFramePosition[]
~~~

**Call** `readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)`

**Returns** `readonly CoreSourceFramePosition[]`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1569) · [Operation contract](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[JA](../../../../ja/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [ES](../../../../es/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readcoresourcetickpositions)

**When to use**　Place WAV note candidates on the score from the WAV origin.

**What you get**　Convert audio frame positions to reduced Source Tick fractions through tempo changes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Map nondecreasing audio frame offsets from an explicit Source Tick through the written tempo map.

~~~typescript
readCoreSourceTickPositions(source: Uint8Array, audioFrames: readonly number[], sampleRateHz: number, originSourceTick: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceTickPosition[]
~~~

**Call** `readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)`

**Returns** `readonly CoreSourceTickPosition[]`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1602) · [Usage example](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[JA](../../../../ja/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [ES](../../../../es/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readostfpdocumentbytes)

**When to use**　Extract a specific score or sidecar exactly as stored.

**What you get**　Get the document bytes after checking the declared path and digest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Read one uniquely declared Score or companion by its exact stored path and digest.

~~~typescript
readOstfpDocumentBytes(source: Uint8Array, limits: OstfpLimits, path: string): Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>
~~~

**Call** `await readOstfpDocumentBytes(source, limits, path)`

**Returns** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4847) · [Operation contract](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[JA](../../../../ja/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removecandidateproductionhostextension)

**When to use**　Remove one specified host extension from a project.

**What you get**　Get the package with the uniquely identified extension removed.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Remove a uniquely identified host extension from candidate Production.

~~~typescript
removeCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string): Promise<ByteSequence>
~~~

**Call** `await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6880) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[JA](../../../../ja/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint)

**When to use**　Remove one point from a device's step automation.

**What you get**　Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage removal of one point from a saved device step lane with at least two points.

~~~typescript
removeOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number): Promise<ByteSequence>
~~~

**Call** `await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6752) · [Operation contract](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removeostfpscoresubtitle)

**When to use**　Remove a saved subtitle.

**What you get**　Get output with the subtitle field removed.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~typescript
removeOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Call** `await removeOstfpScoreSubtitle(source, expected, limits)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6062) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence)

**When to use**　Keep evidence linked to the current Manifest after renaming a project.

**What you get**　Get the renamed package with the affected evidence bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the candidate Manifest title and explicitly reissue its embedded evidence.

~~~typescript
replaceCandidatePackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Call** `await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3555) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension)

**When to use**　Apply reviewed host-extension settings to a project.

**What you get**　Get a package with the extension payload updated. The host interprets it and decides compatibility.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Replace one existing opaque payload in a candidate OSTFP without rebinding Score.

~~~typescript
replaceCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**Call** `await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6842) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidatescoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~typescript
replaceCandidateScoreTitle(source: Uint8Array, limits: OstfpLimits, title: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Call** `await replaceCandidateScoreTitle(source, limits, title)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3574) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence)

**When to use**　Keep evidence linked to the current Manifest after renaming a project.

**What you get**　Get the renamed package with the affected evidence bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~typescript
replaceDraftPackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Call** `await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3539) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence)

**When to use**　Change a draft score title or subtitle and keep dependent documents consistent.

**What you get**　Apply supported metadata edits and reissue evidence. Edit options govern associated renders.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~typescript
replaceDraftScoreTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Call** `await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3546) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[JA](../../../../ja/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~typescript
replaceMinimalOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Call** `await replaceMinimalOstfpScoreTitle(source, expected, title, limits)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6034) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint)

**When to use**　Edit one saved step automation point for a device.

**What you get**　Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a normalized value change at an existing Source Tick in one saved device step lane.

~~~typescript
replaceOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**Call** `await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6736) · [Operation contract](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfppluginstate)

**When to use**　Save an edited state in an existing plug-in slot.

**What you get**　Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage replacement of one exclusively bound native plug-in state in OSTFP 2.0.

~~~typescript
replaceOstfpPluginState(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, channelId: string, deviceId: string, pluginFormat: "vst3" | "clap" | "au", pluginId: string, state: Uint8Array): Promise<ByteSequence>
~~~

**Call** `await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6606) · [Operation contract](../../API_REFERENCE.md#replace-saved-plug-in-state) · [Usage example](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle)

**When to use**　Correct the wording of an existing subtitle.

**What you get**　Get output containing the replacement subtitle.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~typescript
replaceOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Call** `await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6048) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpscoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~typescript
replaceOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Call** `await replaceOstfpScoreTitle(source, expected, title, limits)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6041) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [ES](../../../../es/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpsidechaingain)

**When to use**　Save the static signal gain into a compressor or other detector.

**What you get**　Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a static gain change on one saved Production sidechain connection.

~~~typescript
replaceOstfpSidechainGain(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, connectionId: string, targetDeviceId: string, gainDb: number): Promise<ByteSequence>
~~~

**Call** `await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6679) · [Operation contract](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [Usage example](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [ES](../../../../es/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#setcandidatescoresubtitle)

**When to use**　Set a subtitle in a standalone 6.0 score or supported package.

**What you get**　Receive the edited output separately from the original input.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set a candidate Score subtitle, or remove it by supplying null.

~~~typescript
setCandidateScoreSubtitle(source: Uint8Array, limits: OstfpLimits, subtitle: string | null): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Call** `await setCandidateScoreSubtitle(source, limits, subtitle)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3580) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [ES](../../../../es/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence)

**When to use**　Change a draft score title or subtitle and keep dependent documents consistent.

**What you get**　Apply supported metadata edits and reissue evidence. Edit options govern associated renders.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Set a draft Score subtitle, or remove it by supplying null.

~~~typescript
setDraftScoreSubtitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, subtitle: string | null, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Call** `await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3586) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackfreeze)

**When to use**　Save a verified render as freeze audio.

**What you get**　Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage an externally rendered PCM WAVE as an explicit draft freeze. The host owns conditional persistence.

~~~typescript
stageDraftTrackFreeze(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**Call** `await stageDraftTrackFreeze(source, limits, request, render, externalAssets)`

**Returns** `Promise<DraftTrackFreezeStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [Operation contract](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackrerender)

**When to use**　Switch a frozen track to a new render.

**What you get**　Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Replace one saved freeze with a new host render and retain the previous WAVE for existing references.

~~~typescript
stageDraftTrackRerender(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**Call** `await stageDraftTrackRerender(source, limits, request, render, externalAssets)`

**Returns** `Promise<DraftTrackFreezeStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [Operation contract](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [Usage example](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze)

**When to use**　Unfreeze a track while keeping the current mixer settings.

**What you get**　Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage removal of one freeze record while retaining the render and all existing mixer settings.

~~~typescript
stageDraftTrackUnfreeze(source: Uint8Array, limits: OstfpLimits, channelId: string, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeStaging>
~~~

**Call** `await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)`

**Returns** `Promise<DraftTrackUnfreezeStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [Operation contract](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [Usage example](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [ES](../../../../es/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall)

**When to use**　Unfreeze every track in the project at once.

**What you get**　Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Validate all saved frozen tracks and clear their records in one candidate while retaining all render assets.

~~~typescript
stageDraftTrackUnfreezeAll(source: Uint8Array, limits: OstfpLimits, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeAllStaging>
~~~

**Call** `await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)`

**Returns** `Promise<DraftTrackUnfreezeAllStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [Operation contract](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [Usage example](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection)

**When to use**　Use another take or silence for one repeat of a section.

**What you get**　Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a finite Visit override for an OSTFP with supported Production routing and companions.

~~~typescript
stageOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, compId: string | null, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Call** `await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [Operation contract](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop)

**When to use**　Change the starting frame and length played from a bound WAV.

**What you get**　Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a source-frame crop of a bound native Audio Region in a reviewed OSTFP.

~~~typescript
stageOstfpNativeAudioRegionCrop(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, sourceStartFrame: number, sourceFrameCount: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Call** `await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [Operation contract](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [ES](../../../../es/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove)

**When to use**　Move a bound Audio Region to another position in the song.

**What you get**　Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a timeline move of a bound native Audio Region in a reviewed OSTFP.

~~~typescript
stageOstfpNativeAudioRegionMove(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, startTick: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Call** `await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [Operation contract](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[JA](../../../../ja/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [ES](../../../../es/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension)

**When to use**　Apply reviewed host-extension settings to a project.

**What you get**　Get a package with the extension payload updated. The host interprets it and decides compatibility.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~typescript
transferReviewedProductionHostExtension(source: Uint8Array, expectedSource: Readonly<ArtifactIdentity>, target: Uint8Array, expectedTarget: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, reviewedPayload: Uint8Array): Promise<ByteSequence>
~~~

**Call** `await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6858) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## UnboundOstfpResource

[JA](../../../../ja/sdk/reference/typescript/archive.md#unboundostfpresource) · [ES](../../../../es/sdk/reference/typescript/archive.md#unboundostfpresource) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#unboundostfpresource)

**When to use**　Locate the package asset referenced by a document resource ID.

**What you get**　Follow bindings by document, resource type and ID to find unresolved resources.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
UnboundOstfpResource
~~~

**Public members**

| Declaration | Description |
|---|---|
| `documentPath: string` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L84)

## validateCandidateAudioModel

[JA](../../../../ja/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatecandidateaudiomodel)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report Audio Model findings in a candidate OSTFP package.

~~~typescript
validateCandidateAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**Call** `await validateCandidateAudioModel(source, limits)`

**Returns** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3490) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[JA](../../../../ja/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups)

**When to use**　Catch broken take group or comp references before playback.

**What you get**　Locate membership and selection problems in a supported Production document.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

~~~typescript
validateCandidateAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**Call** `await validateCandidateAudioTakeGroups(source, limits, maxChecks)`

**Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4931) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[JA](../../../../ja/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatedraftaudiomodel)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report Audio Model findings from the native package reader.

~~~typescript
validateDraftAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**Call** `await validateDraftAudioModel(source, limits)`

**Returns** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3485) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateeditionostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateeditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateeditionostfp)

**When to use**　Open a 6.0 project and find issues in takes or companion documents.

**What you get**　Use the report to find the package member and JSON Pointer.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check a 6.0 OSTFP's bound members, Take Groups, Generation Context and Reproducibility graph.

~~~typescript
validateEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<EditionOstfpValidationReport>
~~~

**Call** `await validateEditionOstfp(source, limits, externalAssets)`

**Returns** `Promise<EditionOstfpValidationReport>`

[Declaration](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfp) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfp)

**When to use**　Explain which step failed when opening a project.

**What you get**　Use diagnostics to see how far ZIP, Manifest and reference inspection progressed.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

~~~typescript
validateOstfp(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>
~~~

**Call** `await validateOstfp(source, limits)`

**Returns** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3292) · [Operation contract](../../API_REFERENCE.md#ostfpの段階別validator) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpaudiomodel)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect the supported Audio Model semantics of a baseline OSTFP project.

~~~typescript
validateOstfpAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**Call** `await validateOstfpAudioModel(source, limits)`

**Returns** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3495) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups)

**When to use**　Catch broken take group or comp references before playback.

**What you get**　Locate membership and selection problems in a supported Production document.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

~~~typescript
validateOstfpAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**Call** `await validateOstfpAudioTakeGroups(source, limits, maxChecks)`

**Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4926) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure)

**When to use**　Find invalid resource declarations in an embedded score.

**What you get**　Use the member and diagnostic location to find the declaration to correct.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Report resource structure findings at the actual Manifest Score member path.

~~~typescript
validateOstfpCoreResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**Call** `await validateOstfpCoreResourceStructure(source, limits)`

**Returns** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3257) · [Operation contract](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure)

**When to use**　Catch errors in asset lists and resource bindings before loading them.

**What you get**　Locate structural errors in Manifest asset and binding entries.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report Manifest asset and binding structure without resolving the declarations.

~~~typescript
validateOstfpManifestAssetStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**Call** `await validateOstfpManifestAssetStructure(source, limits)`

**Returns** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3227) · [Operation contract](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpmanifeststructure)

**When to use**　Validate the Manifest document on its own.

**What you get**　Locate structural issues in the Manifest independently of package validation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

~~~typescript
validateOstfpManifestStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**Call** `await validateOstfpManifestStructure(source, limits)`

**Returns** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3234) · [Operation contract](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [ES](../../../../es/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpresourcestructure)

**When to use**　Check resource entries across score and DSP documents.

**What you get**　Get structural issues grouped by supported document.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report baseline Score and supported companion resource structure findings.

~~~typescript
validateOstfpResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**Call** `await validateOstfpResourceStructure(source, limits)`

**Returns** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3265) · [Operation contract](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[JA](../../../../ja/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writecandidateaudiocompselection)

**When to use**　Change which audio comp will be selected when the project reopens.

**What you get**　Get a package with the saved selection updated. The playback engine assembles the audio for that selection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

~~~typescript
writeCandidateAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null, retirement?: { readonly renderIds: readonly string[]; readonly historyId: string }): Promise<ByteSequence>
~~~

**Call** `await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6384) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpaudiocompselection)

**When to use**　Change which audio comp will be selected when the project reopens.

**What you get**　Get a package with the saved selection updated. The playback engine assembles the audio for that selection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

~~~typescript
writeOstfpAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null): Promise<ByteSequence>
~~~

**Call** `await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6395) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities)

**When to use**　Adjust the velocities of output notes from an accepted comp.

**What you get**　Get a score or package with the matching output velocities updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

~~~typescript
writeOstfpCompOutputVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Call** `await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6128) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpnotesplits)

**When to use**　Save note splits in an OSTFP project that also contains assets.

**What you get**　Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

![The pitch 60 consistency sound is divided into two sounds of the same height.](../../../../../../sdk/reference/music/note-split.svg)

In this standalone Core edit, the held note at ticks 800–1040 becomes two notes at the same pitch, from 800 to 900 and from 920 to 1040. The 20 ticks between them are silent.

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

~~~typescript
writeOstfpNoteSplits(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Call** `await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6200) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpnotevelocities)

**When to use**　Save note velocity edits inside an OSTFP project.

**What you get**　Get a ZIP with the selected velocities and affected bindings updated for a supported package layout.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

![Comparison of speed of 3 sounds. Only the two sounds you choose will change.](../../../../../../sdk/reference/music/velocity.svg)

In this standalone Core edit, the first note’s velocity rises from 60 to 70. The second note had no saved velocity and now receives 50. The note outside the selection stays at 55.

Write direct Score Note velocity changes with optional routing-only Production.

~~~typescript
writeOstfpNoteVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; readonly reviewedScore?: Readonly<ArtifactIdentity>; } = {}): Promise<ByteSequence>
~~~

**Call** `await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6076) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpscaleadditions)

**When to use**　Save an agreed scale so another application can read it without the tool.

**What you get**　Get the score or supported package with the scale added over the selected interval.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

~~~typescript
writeOstfpScaleAdditions(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, startTick: number, endTick: number, proposal: Uint8Array, options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Call** `await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6146) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [ES](../../../../es/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpvelocitybatch)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

~~~typescript
writeOstfpVelocityBatch(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, edits: readonly DraftClipVelocityEdit[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Call** `await writeOstfpVelocityBatch(source, expected, limits, edits, options)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6113) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
