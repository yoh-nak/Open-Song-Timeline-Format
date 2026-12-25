# JavaScript · Open packages and resolve resources

[![English](../../../../../images/nav/lang-en.svg)](archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/archive.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/archive.md)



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
| [openProject](#openproject) | Open a score or project while retaining its original bytes. | Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets. |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [packageScore](#packagescore) | Give someone a standalone score as a project. | Get an OSTFP that preserves the original score, adds a Manifest and has been read back. |
| [preflightEditionOstfp](#preflighteditionostfp) | Check available operations and required checks before opening an OSTFP | Assess exact retention, reading, preview, editing, rendering and real-time execution individually. |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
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

[JA](../../../../ja/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#addcandidateproductionhostextension)

**When to use**　Save new host-extension settings in an existing production session.

**What you get**　Get a package with the extension added to a supported Production document.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Append a new host extension to an existing candidate Production member.

~~~js
await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6850) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[JA](../../../../ja/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#addostfpscoresubtitle)

**When to use**　Add a subtitle to a score that has none.

**What you get**　Get the bytes of the score or project with the subtitle added.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~js
await addOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6055) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[JA](../../../../ja/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**When to use**　Keep a checkpoint to restore the current project.

**What you get**　Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~js
await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3564) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[JA](../../../../ja/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [ES](../../../../es/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#assessostfpnativerestore)

**When to use**　Check the requirements before restoring saved plug-in state in another host.

**What you get**　Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Bind a host's renderer observation to an active saved device and an exact archive.

~~~js
await assessOstfpNativeRestore(project, request)
~~~

**Returns** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[Declaration](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [Operation contract](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [Usage example](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[JA](../../../../ja/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#attachdraftpackageevidence)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Author and attach an active draft evidence document without binding its own ZIP identity.

~~~js
await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3519) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[JA](../../../../ja/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [ES](../../../../es/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#audiomodelplaybackerror)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

~~~js
AudioModelPlaybackError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new AudioModelPlaybackError(reason, renderId, editPlanId, sourceTick, interval)` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5750) · [Operation contract](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[JA](../../../../ja/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [ES](../../../../es/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#bindostfpproductionwave)

**When to use**　Use the original WAV that is unbound in the package again.

**What you get**　Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a verified original PCM WAVE for an unbound Production audio source.

~~~js
await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [Operation contract](../../API_REFERENCE.md#bind-the-original-production-wav) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[JA](../../../../ja/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection)

**When to use**　Return a Visit to the default Take Group Comp.

**What you get**　Stage a candidate that removes one Visit override and keeps the selections for other Visits.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Remove a finite Visit override so playback uses the saved Take Group selection.

~~~js
await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [Operation contract](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## extractOstfpInterchangeOriginal

[JA](../../../../ja/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [ES](../../../../es/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal)

**When to use**　Recover the original external file retained during import.

**What you get**　Get the bytes and identity of the selected source in its original media format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~js
await extractOstfpInterchangeOriginal(source, limits, sourceId)
~~~

**Returns** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3208) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[JA](../../../../ja/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint)

**When to use**　Add a device step automation point at an unoccupied Source Tick.

**What you get**　Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage one new normalized point at an unoccupied Source Tick in a saved device step lane.

~~~js
await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6744) · [Operation contract](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect saved Render references before changing the default Audio Comp selection.

~~~js
await inspectCandidateAudioCompSelection(source, limits, groupId, compId)
~~~

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6514) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes)

**When to use**　Check whether a saved freeze matches its playback interval.

**What you get**　Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Check a freeze draft's embedded render and expected frame count without playing or rewriting the project.

~~~js
await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)
~~~

**Returns** `Promise<DraftOstfpTrackFreezeInspection>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [Operation contract](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes)

**When to use**　Show saved freeze status in a DAW and check broken references.

**What you get**　Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect saved draft freeze records against declared Production inputs and an independently known Score digest.

~~~js
inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)
~~~

**Returns** `DraftTrackFreezeInspection`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [Operation contract](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [Usage example](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspecteditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspecteditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspecteditionostfp)

**When to use**　Open a released 6.0 project with its associated documents.

**What you get**　Access the project after checking Manifest 2.0.0 and its bindings to supported documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open an edition package for read-only inspection, including all supported companion forms.

~~~js
await inspectEditionOstfp(source, limits, externalAssets)
~~~

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3404) · [Operation contract](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate)

**When to use**　Open a project written in a specific candidate or early draft version.

**What you get**　Inspect supported content and access the original package and embedded documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open the M5 candidate package within the scoped companion contract.

~~~js
await inspectNativeOstfpCandidate(source, limits)
~~~

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3398) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectnativeostfpdraft)

**When to use**　Open a project written in a specific candidate or early draft version.

**What you get**　Inspect supported content and access the original package and embedded documents.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Open a draft-1 package and retain the exact outer and history member bytes.

~~~js
await inspectNativeOstfpDraft(source, limits)
~~~

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3392) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfp)

**When to use**　Explore the score and resources inside a project.

**What you get**　Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without writing to disk.

~~~js
await inspectOstfp(source, limits)
~~~

**Returns** `Promise<OpenedOstfp>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3146) · [Operation contract](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [Usage example](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection)

**When to use**　Identify renders affected by choosing another vocal take.

**What you get**　Find the saved comp ID and the render references to review.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

~~~js
await inspectOstfpAudioCompSelection(source, limits, groupId, compId)
~~~

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6521) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfphostinventory)

**When to use**　List documents and assets a host must handle before loading.

**What you get**　List the package contents. The host retrieves external assets.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return the saved version combination and local binding targets of an inspected OSTFP.

~~~js
await inspectOstfpHostInventory(project)
~~~

**Returns** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[Declaration](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpmigrationsource)

**When to use**　Assess an older project before migration.

**What you get**　Inspect the original, score and package versions, documents, assets and blockers.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect migration input without changing any original package bytes or version.

~~~js
await inspectOstfpMigrationSource(source, limits)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4871) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpprefix)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Recognize the first two local records. Retain the input without extracting any members.

~~~js
inspectOstfpPrefix(source, maxByteLength)
~~~

**Returns** `OstfpPrefixInspection`

[Declaration](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension)

**When to use**　Pass production host-extension data to a compatible adapter.

**What you get**　Identify the extension payload and its document. The adapter interprets its internal format.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Read one opaque Production host extension without changing the package or its source bytes.

~~~js
await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)
~~~

**Returns** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6341) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfptoolseditscope)

**When to use**　Check companion documents before requesting velocity, scale or note split edits.

**What you get**　Get the OSTFP identity and the path, role and reason for each document that needs review.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Inspect edit dependencies, optionally using authorized external bytes in an edition package.

~~~js
await inspectOstfpToolsEditScope(source, limits, options)
~~~

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6309) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Inspect package and companion review requirements before proposing a velocity edit.

~~~js
await inspectOstfpVelocityEditScope(source, limits, options)
~~~

**Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6331) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[JA](../../../../ja/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [ES](../../../../es/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset)

**When to use**　Check whether a separately obtained audio asset is the one a project requires.

**What you get**　Compare bytes already obtained by the host with the declaration. The caller controls retrieval.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check bytes supplied by a host after authorization, without fetching the URI.

~~~js
await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)
~~~

**Returns** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate)

**When to use**　I want to apply a chord candidate to a copy of an existing OSTFP.

**What you get**　Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a new OSTFP 2.0 archive after checking a Harmony candidate and its original archive identity.

~~~js
await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6161) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate)

**When to use**　Apply a Melody candidate to a clip in an existing project.

**What you get**　Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a new OSTFP 2.0 with Melody notes in one Clip and rebind routing-only Production.

~~~js
await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6174) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [ES](../../../../es/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate)

**When to use**　Apply a three-part Phrase to an existing project in one edit.

**What you get**　Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return one OSTFP 2.0 with three verified Phrase parts and rebind routing-only Production.

~~~js
await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6187) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L160)

## openProject

[JA](../../../../ja/sdk/reference/javascript/archive.md#openproject) · [ES](../../../../es/sdk/reference/javascript/archive.md#openproject) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#openproject)

**When to use**　Open the user's chosen .ostf or .ostfp in an editor.

**What you get**　Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Open a standalone Score or an OSTFP by its bytes and declared edition.

~~~js
await openProject(source, limits)
~~~

**Returns** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3174) · [Operation contract](../../API_REFERENCE.md#edition-companion-resources) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpVelocityEditReviewError

[JA](../../../../ja/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [ES](../../../../es/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror)

**When to use**　Identify dependent package documents before changing note velocities.

**What you get**　Read the package identity and see which documents need review and why.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

~~~js
OstfpVelocityEditReviewError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new OstfpVelocityEditReviewError(reviews)` | — |

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6301) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## packageScore

[JA](../../../../ja/sdk/reference/javascript/archive.md#packagescore) · [ES](../../../../es/sdk/reference/javascript/archive.md#packagescore) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#packagescore)

**When to use**　Give someone a standalone score as a project.

**What you get**　Get an OSTFP that preserves the original score, adds a Manifest and has been read back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Create a three-member OSTFP from a standalone Score, preserving its original bytes.

~~~js
await packageScore(source, limits, projectId, title)
~~~

**Returns** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3153) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[JA](../../../../ja/sdk/reference/javascript/archive.md#preflighteditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#preflighteditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#preflighteditionostfp)

**When to use**　Check available operations and required checks before opening an OSTFP.

**What you get**　Assess exact retention, reading, preview, editing, rendering and real-time execution individually.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Assess opening and exact input retention. Opt in to a separately verified Score overview.

~~~js
await preflightEditionOstfp(source, limits, externalAssets, options)
~~~

**Returns** `Promise<EditionOstfpPreflight>`

[Declaration](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition)

**When to use**　Preview adding a subtitle to a song that has none.

**What you get**　Get a preview that can be compared with the original identity.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview the package impact of inserting a missing Score subtitle.

~~~js
await previewOstfpScoreSubtitleAddition(source, subtitle, limits)
~~~

**Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5966) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~js
await previewOstfpScoreSubtitleEdit(source, subtitle, limits)
~~~

**Returns** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5957) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview the package impact of deleting an existing Score subtitle.

~~~js
await previewOstfpScoreSubtitleRemoval(source, limits)
~~~

**Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5975) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [ES](../../../../es/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoretitleedit)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Inventory the verified native digest bindings affected by a Score title edit.

~~~js
await previewOstfpScoreTitleEdit(source, title, limits)
~~~

**Returns** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L5948) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## readCoreSourceFramePositions

[JA](../../../../ja/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [ES](../../../../es/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readcoresourceframepositions)

**When to use**　Map Score events through tempo changes to audio sample positions.

**What you get**　Integrates frames from the original BPM values and returns exact fractions and rounded positions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Map ordered Source Ticks to exact frames and nearest-even sample indices at a chosen sample rate.

~~~js
readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)
~~~

**Returns** `readonly CoreSourceFramePosition[]`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1569) · [Operation contract](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[JA](../../../../ja/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [ES](../../../../es/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readcoresourcetickpositions)

**When to use**　Place WAV note candidates on the score from the WAV origin.

**What you get**　Convert audio frame positions to reduced Source Tick fractions through tempo changes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Map nondecreasing audio frame offsets from an explicit Source Tick through the written tempo map.

~~~js
readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)
~~~

**Returns** `readonly CoreSourceTickPosition[]`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L1602) · [Usage example](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[JA](../../../../ja/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [ES](../../../../es/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readostfpdocumentbytes)

**When to use**　Extract a specific score or sidecar exactly as stored.

**What you get**　Get the document bytes after checking the declared path and digest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Read one uniquely declared Score or companion by its exact stored path and digest.

~~~js
await readOstfpDocumentBytes(source, limits, path)
~~~

**Returns** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4847) · [Operation contract](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[JA](../../../../ja/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removecandidateproductionhostextension)

**When to use**　Remove one specified host extension from a project.

**What you get**　Get the package with the uniquely identified extension removed.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Remove a uniquely identified host extension from candidate Production.

~~~js
await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6880) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[JA](../../../../ja/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint)

**When to use**　Remove one point from a device's step automation.

**What you get**　Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage removal of one point from a saved device step lane with at least two points.

~~~js
await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6752) · [Operation contract](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[JA](../../../../ja/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removeostfpscoresubtitle)

**When to use**　Remove a saved subtitle.

**What you get**　Get output with the subtitle field removed.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~js
await removeOstfpScoreSubtitle(source, expected, limits)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6062) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence)

**When to use**　Keep evidence linked to the current Manifest after renaming a project.

**What you get**　Get the renamed package with the affected evidence bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the candidate Manifest title and explicitly reissue its embedded evidence.

~~~js
await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3555) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension)

**When to use**　Apply reviewed host-extension settings to a project.

**What you get**　Get a package with the extension payload updated. The host interprets it and decides compatibility.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Replace one existing opaque payload in a candidate OSTFP without rebinding Score.

~~~js
await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6842) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidatescoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~js
await replaceCandidateScoreTitle(source, limits, title)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3574) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence)

**When to use**　Keep evidence linked to the current Manifest after renaming a project.

**What you get**　Get the renamed package with the affected evidence bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~js
await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3539) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence)

**When to use**　Change a draft score title or subtitle and keep dependent documents consistent.

**What you get**　Apply supported metadata edits and reissue evidence. Edit options govern associated renders.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~js
await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3546) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[JA](../../../../ja/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~js
await replaceMinimalOstfpScoreTitle(source, expected, title, limits)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6034) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint)

**When to use**　Edit one saved step automation point for a device.

**What you get**　Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a normalized value change at an existing Source Tick in one saved device step lane.

~~~js
await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6736) · [Operation contract](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [Usage example](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfppluginstate)

**When to use**　Save an edited state in an existing plug-in slot.

**What you get**　Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage replacement of one exclusively bound native plug-in state in OSTFP 2.0.

~~~js
await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6606) · [Operation contract](../../API_REFERENCE.md#replace-saved-plug-in-state) · [Usage example](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle)

**When to use**　Correct the wording of an existing subtitle.

**What you get**　Get output containing the replacement subtitle.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~js
await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6048) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpscoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~js
await replaceOstfpScoreTitle(source, expected, title, limits)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6041) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [ES](../../../../es/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpsidechaingain)

**When to use**　Save the static signal gain into a compressor or other detector.

**What you get**　Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a static gain change on one saved Production sidechain connection.

~~~js
await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6679) · [Operation contract](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [Usage example](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[JA](../../../../ja/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [ES](../../../../es/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#setcandidatescoresubtitle)

**When to use**　Set a subtitle in a standalone 6.0 score or supported package.

**What you get**　Receive the edited output separately from the original input.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set a candidate Score subtitle, or remove it by supplying null.

~~~js
await setCandidateScoreSubtitle(source, limits, subtitle)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3580) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[JA](../../../../ja/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [ES](../../../../es/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence)

**When to use**　Change a draft score title or subtitle and keep dependent documents consistent.

**What you get**　Apply supported metadata edits and reissue evidence. Edit options govern associated renders.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Set a draft Score subtitle, or remove it by supplying null.

~~~js
await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3586) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackfreeze)

**When to use**　Save a verified render as freeze audio.

**What you get**　Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage an externally rendered PCM WAVE as an explicit draft freeze. The host owns conditional persistence.

~~~js
await stageDraftTrackFreeze(source, limits, request, render, externalAssets)
~~~

**Returns** `Promise<DraftTrackFreezeStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [Operation contract](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackrerender)

**When to use**　Switch a frozen track to a new render.

**What you get**　Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Replace one saved freeze with a new host render and retain the previous WAVE for existing references.

~~~js
await stageDraftTrackRerender(source, limits, request, render, externalAssets)
~~~

**Returns** `Promise<DraftTrackFreezeStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [Operation contract](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [Usage example](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze)

**When to use**　Unfreeze a track while keeping the current mixer settings.

**What you get**　Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage removal of one freeze record while retaining the render and all existing mixer settings.

~~~js
await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)
~~~

**Returns** `Promise<DraftTrackUnfreezeStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [Operation contract](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [Usage example](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [ES](../../../../es/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall)

**When to use**　Unfreeze every track in the project at once.

**What you get**　Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Validate all saved frozen tracks and clear their records in one candidate while retaining all render assets.

~~~js
await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)
~~~

**Returns** `Promise<DraftTrackUnfreezeAllStaging>`

[Declaration](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [Operation contract](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [Usage example](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection)

**When to use**　Use another take or silence for one repeat of a section.

**What you get**　Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a finite Visit override for an OSTFP with supported Production routing and companions.

~~~js
await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [Operation contract](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop)

**When to use**　Change the starting frame and length played from a bound WAV.

**What you get**　Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a source-frame crop of a bound native Audio Region in a reviewed OSTFP.

~~~js
await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [Operation contract](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [ES](../../../../es/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove)

**When to use**　Move a bound Audio Region to another position in the song.

**What you get**　Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Stage a timeline move of a bound native Audio Region in a reviewed OSTFP.

~~~js
await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [Operation contract](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[JA](../../../../ja/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [ES](../../../../es/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension)

**When to use**　Apply reviewed host-extension settings to a project.

**What you get**　Get a package with the extension payload updated. The host interprets it and decides compatibility.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Production](../../../../../OVERVIEW.md#production)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~js
await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6858) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## validateCandidateAudioModel

[JA](../../../../ja/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatecandidateaudiomodel)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report Audio Model findings in a candidate OSTFP package.

~~~js
await validateCandidateAudioModel(source, limits)
~~~

**Returns** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3490) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[JA](../../../../ja/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups)

**When to use**　Catch broken take group or comp references before playback.

**What you get**　Locate membership and selection problems in a supported Production document.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

~~~js
await validateCandidateAudioTakeGroups(source, limits, maxChecks)
~~~

**Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4931) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[JA](../../../../ja/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatedraftaudiomodel)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report Audio Model findings from the native package reader.

~~~js
await validateDraftAudioModel(source, limits)
~~~

**Returns** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3485) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateeditionostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateeditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateeditionostfp)

**When to use**　Open a 6.0 project and find issues in takes or companion documents.

**What you get**　Use the report to find the package member and JSON Pointer.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check a 6.0 OSTFP's bound members, Take Groups, Generation Context and Reproducibility graph.

~~~js
await validateEditionOstfp(source, limits, externalAssets)
~~~

**Returns** `Promise<EditionOstfpValidationReport>`

[Declaration](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfp) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfp)

**When to use**　Explain which step failed when opening a project.

**What you get**　Use diagnostics to see how far ZIP, Manifest and reference inspection progressed.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

~~~js
await validateOstfp(source, limits)
~~~

**Returns** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3292) · [Operation contract](../../API_REFERENCE.md#ostfpの段階別validator) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpaudiomodel)

**When to use**　Check a saved Audio Model and its render references before replaying nondestructive edits.

**What you get**　Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Inspect the supported Audio Model semantics of a baseline OSTFP project.

~~~js
await validateOstfpAudioModel(source, limits)
~~~

**Returns** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3495) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups)

**When to use**　Catch broken take group or comp references before playback.

**What you get**　Locate membership and selection problems in a supported Production document.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

~~~js
await validateOstfpAudioTakeGroups(source, limits, maxChecks)
~~~

**Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L4926) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure)

**When to use**　Find invalid resource declarations in an embedded score.

**What you get**　Use the member and diagnostic location to find the declaration to correct.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Report resource structure findings at the actual Manifest Score member path.

~~~js
await validateOstfpCoreResourceStructure(source, limits)
~~~

**Returns** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3257) · [Operation contract](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure)

**When to use**　Catch errors in asset lists and resource bindings before loading them.

**What you get**　Locate structural errors in Manifest asset and binding entries.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report Manifest asset and binding structure without resolving the declarations.

~~~js
await validateOstfpManifestAssetStructure(source, limits)
~~~

**Returns** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3227) · [Operation contract](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpmanifeststructure)

**When to use**　Validate the Manifest document on its own.

**What you get**　Locate structural issues in the Manifest independently of package validation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

~~~js
await validateOstfpManifestStructure(source, limits)
~~~

**Returns** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3234) · [Operation contract](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [ES](../../../../es/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpresourcestructure)

**When to use**　Check resource entries across score and DSP documents.

**What you get**　Get structural issues grouped by supported document.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Report baseline Score and supported companion resource structure findings.

~~~js
await validateOstfpResourceStructure(source, limits)
~~~

**Returns** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L3265) · [Operation contract](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[JA](../../../../ja/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writecandidateaudiocompselection)

**When to use**　Change which audio comp will be selected when the project reopens.

**What you get**　Get a package with the saved selection updated. The playback engine assembles the audio for that selection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

~~~js
await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6384) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpaudiocompselection)

**When to use**　Change which audio comp will be selected when the project reopens.

**What you get**　Get a package with the saved selection updated. The playback engine assembles the audio for that selection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

~~~js
await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6395) · [Operation contract](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities)

**When to use**　Adjust the velocities of output notes from an accepted comp.

**What you get**　Get a score or package with the matching output velocities updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

~~~js
await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6128) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpnotesplits)

**When to use**　Save note splits in an OSTFP project that also contains assets.

**What you get**　Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

![The pitch 60 consistency sound is divided into two sounds of the same height.](../../../../../../sdk/reference/music/note-split.svg)

In this standalone Core edit, the held note at ticks 800–1040 becomes two notes at the same pitch, from 800 to 900 and from 920 to 1040. The 20 ticks between them are silent.

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

~~~js
await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6200) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpnotevelocities)

**When to use**　Save note velocity edits inside an OSTFP project.

**What you get**　Get a ZIP with the selected velocities and affected bindings updated for a supported package layout.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

![Comparison of speed of 3 sounds. Only the two sounds you choose will change.](../../../../../../sdk/reference/music/velocity.svg)

In this standalone Core edit, the first note’s velocity rises from 60 to 70. The second note had no saved velocity and now receives 50. The note outside the selection stays at 55.

Write direct Score Note velocity changes with optional routing-only Production.

~~~js
await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6076) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpscaleadditions)

**When to use**　Save an agreed scale so another application can read it without the tool.

**What you get**　Get the score or supported package with the scale added over the selected interval.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

~~~js
await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6146) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [ES](../../../../es/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpvelocitybatch)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Core](../../../../../OVERVIEW.md#core)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

~~~js
await writeOstfpVelocityBatch(source, expected, limits, edits, options)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/package.ts#L6113) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
