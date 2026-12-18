<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-009.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-009.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-009.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-009.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)



Eight scores were checked against published OSTF 6.0.0 and development amendment D6-113. Reopening with released SDK 1.1.25 and the working tree preserved two voices, eight bars, the meter change and repeated attack positions. The working tree retains legacy groups and supports explicit migration and display loss diagnostics.

Multi-measure rests now use a standard span. Both SDKs read the legacy extension and produced identical migrated scores.

Both SDKs grouped four silent measures between two notes and restored the original six-measure score byte for byte.

Both SDKs divided the lower voice of a 6/8 measure into two dotted quarter rests with no change to playback.

Both SDKs split a whole note into four tied quarters, kept one playback attack and restored the original bytes on clearing the splits.

Both SDKs marked the second and third tied notes of a triplet at one third and two thirds of a quarter note while preserving a single playback attack.

Both SDKs kept one F sharp sounding across three bars and added courtesy signs in parentheses and square brackets at the two barlines.

Both SDKs added three courtesy accidentals and restored the original score bytes on clearing them.

Both SDKs added a sharp to the second grace note before G4 while preserving the seven playback notes.

Both SDKs reproduced the same score bytes with four grace notes and seven unchanged playback notes.

Both SDKs added two slurs and four symbols to the seven-note dynamics study. Removing them restored the original bytes, including hairpins.

Both SDKs reproduced six marks and two hairpins on seven notes. Removing the marks and hairpins restored the original score bytes.

Both SDKs performed bars 1, 2, 3, 4, 5, 2, 3, 6 from a six-bar D.S. al Coda score. Removing the jump restored the original bytes.

Both SDKs read six attacks from five written notes in the order 1, 2, 3, 2, 4, 5. Removing repeats restored the source bytes.

Both SDKs paired a 480-tick pickup with a 720-tick closing measure in 5/8. Restoring the original ending reproduced the source bytes.

Both SDKs reproduced a two-eighth pickup followed by 2+3 and 3+2+2 in 3360 ticks.

Both SDKs reproduced 41 eighth notes and 16 beam groups across five meters in 9840 ticks.

Both SDKs split four sixteenths into two pairs. Reopening the archive and repeating the split after automatic regrouping restored the original score bytes.

Both SDKs converted a seven-note part between concert pitch, B-flat and E-flat. Playback stayed identical and the B-flat bytes were restored.

Both SDKs respelled a tied C sharp as D flat across a key signature change. All nine playback notes remained identical.

The triplet and quintuplet in the piano study both reach tick 480. Filling and clearing the rest restored the original bytes.

Both SDKs reproduced a dotted piano study with ten playback notes and three ties. Switching between ties and dots preserved playback.

Both SDKs moved a tied middle C to the treble staff without changing any of the 12 playback notes. Reapplying the edit reproduced the same bytes.

The two SDKs reopened a two-voice OSTFP and changed a sustained lower note while preserving all seven upper notes.

Both SDKs saved the same triad across a barline, tied each pitch, changed the third and reopened a fresh OSTFP. The default still rejects overlaps.

SDK 1.1.17 was published. The seven public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [Publication receipt](../../../releases/receipts/SDK-1.1.17.json)

Opening diagnostics now distinguish repeated external asset IDs from collisions with embedded asset IDs. Windows C, Python and JavaScript agreed on the cause, target and location and verified original OSTFP and Score preservation.

The acceptance test now exercises five concurrent external-asset findings in one OSTFP. Windows matched causes, IDs and locations across three runtimes, rejected the old archive digest, reopened the corrected archive and preserved the exact Score bytes.

Opening preflight now identifies the external asset ID and Manifest field when authorizationRequired is missing, false or numeric. Windows matched three invalid declarations and four prior recovery states in C, Python and JavaScript. The change is staged separately from SDK 1.1.17 for three-platform verification after integration.

The SDK 1.1.17 candidate includes opening diagnostics and optional preset recovery acceptance. On the implementation commit, Windows and Ubuntu agreed on four states and 24 saved Comp cases. The candidate will be checked for distribution and compatibility on three systems against SDK 1.1.16.

The post-release distribution run found a compatibility regression in the companion error metadata. The established documentId field is restored, and preflight continues to identify the affected Region.

The optional external preset handoff now checks absence, digest mismatch, recovery and withdrawal in C, Python and JavaScript. The four Windows controls passed with the same archive and Score identities.

After SDK 1.1.16, the opening diagnostics shifted public API source links. The index and four reader editions were regenerated from the full checkout. The initial Ubuntu native acceptance passed. The distribution job stopped at stale API links and will rerun on the corrected commit.

SDK 1.1.16 was published. The seven public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [Publication receipt](../../../releases/receipts/SDK-1.1.16.json)

In the Windows replay, all three bindings blocked editing and rendering for the two malformed mute cases. The C client retained the verified Score overview and the exact OSTFP archive.

Windows handoff replay passed 24 retained-render cases. C, Python and JavaScript agree on the positions and causes for the two invalid mute fields.

The Windows Package C handoff passed 24 retained-render cases. A missing mute flag and a string in place of a boolean both identify the Production field and preserve the original archive. Hosted integration is pending.

The saved Comp CI check compares candidate lists, preview readiness, original preservation and diagnostic locations in eight cases. It accepted the measured Windows report and rejected 30 controls with altered diagnostic fields. Record the three operating systems' results after integration into develop.

Windows MSVC and the unchanged C client passed 22 retained-render cases. A channel mismatch points to the Comp reference. A mute flag inconsistent with the saved selection points to the Region field. Both findings preserve the original archive. STATUS.json records the evidence and the integration step.

Opening preflight now distinguishes missing Regions, missing active Comps, and channels that cannot own a Take Group when it withholds retained render candidates. Windows recovery checks with C, Python and JavaScript covered 20 retained-render cases and original archive preservation.

The reference host can now export new OSTFP and WAV files on Windows exFAT. Reopening after export, exclusive concurrent publication, existing file preservation and staging cleanup passed. The WAV example uses the explicitly selected Python reader to publish the file.

Opening preflight now reports repeated saved Take or Comp membership when it withholds retained-render candidates. Windows acceptance with the unchanged C client checked the location of the duplicate reference, Region ID and exact archive preservation.
The SDK 1.1.16 candidate passed the macOS native job. The three-system aggregation found four fixture archive hashes differed because an added ZIP member inherited the host clock and creator platform. The fixture metadata is fixed for verification on the updated candidate commit.

Prepared SDK 1.1.16 as a release candidate. The published 1.1.15 packages are the immediate compatibility baseline for distribution and acceptance on all three systems.

Compatibility checks against the public SDK 1.1.15 packages covered 592 Python call signatures and checkpoint saving and recovery across the released and development SDKs. The missing Score API translations identified by distribution CI were added and all four reader editions regenerated.

The three-platform acceptance report now checks retained candidate identity for saved Comps. The verifier accepted the measured Windows report and rejected seven alterations covering missing evidence, wrong Region IDs, a repeated archive identity, and preview readiness without decoder checks.

GitHub Actions passed OSTFP asset recovery and saved Comp checks using the relocated Package C SDK on Linux and Windows. The API reference was regenerated from current SDK declarations to address the stale references found by distribution checks. The macOS native job was queued.

Package C ABI now includes the saved active Comp output among retained-render Region IDs when saved Take Group membership and mute flags agree. The unchanged SDK 1.1.15 C client on Windows matched Python and JavaScript for active and inactive Comps and withheld the list for duplicate membership. Comp segment and Visit evaluation stays with the edition reader.

The Package C ABI opening report now identifies retained render candidates for ordinary Regions when verified. On Windows, the unchanged 1.1.15 C client verified 16 cases. Verified candidate identities matched Python and JavaScript, and Take Group cases deferred the candidate list.

The opening check now excludes a retained render that refers only to a muted inactive Comp. An active Comp still requires a separate preview check. On Windows the unchanged SDK 1.1.15 C client was compared with Python and JavaScript across 16 cases including active and inactive Comp outputs.

Package C, Python and JavaScript now return the same unavailable-preview reason when a retained render refers only to muted ordinary regions. The unchanged Windows SDK 1.1.15 C client used the new DLL to check 14 cases and an unmuted control.

The development JavaScript CLI explains how to choose a writable destination with hard-link support when hard-link publication fails. Windows checks covered new output on exFAT, a missing input, and an existing NTFS output. The input diagnostic and overwrite refusal were verified.

The development Python converter can create new files on Windows exFAT. The checks verified output, original byte preservation, refusal to overwrite, one winner during concurrent saves, and staging cleanup. The change is outside the SDK 1.1.15 candidate. JavaScript CLI output still requires hard links.

The SDK 1.1.15 CI packages replayed CLAP sidechain fixtures saved on Linux, macOS and Windows in an isolated Windows x64 environment. All six cases at 44.1 kHz and 48 kHz matched eight curve points and eight stereo PCM frames each. A changed curve was rejected.

The SDK 1.1.15 CI packages were installed in an isolated Windows environment. The JavaScript CLI could not create a hard link for a new output on exFAT. The same save worked on NTFS. The four language editions now state the destination requirement.

The reviewed OSTFP with a required companion yielded 30,000 frames at 48 kHz through Windows Media Foundation. Its PCM matched the Transit receiving evidence. A changed companion identity and stale digests were refused, and existing output was preserved.

The adoption matrix records the reviewed OSTFP and receipt SHA-256 values and reuses them during verification. On Windows x64 the Transit capture was recorded in the matrix, which verified all 48 retained files and reproduced the receiving result.

The Transit capture can now be replayed with previously reviewed OSTFP and receipt SHA-256 values. The checks matched the saved media, Undo and reopened placement, and both mixdown channels. The result identifies the OSTFP and receipt replay as its source verification basis.

Windows x64 C ABI 1, Python and JavaScript checked the OSTFP behind the Transit handoff. They agreed on the required companion location, the preview prerequisite, the stale review refusal and exact preservation. The C ABI requires a separate check for document reading. Python and JavaScript allow bounded reading.

A separate Windows x64 run opened this export directly in Transit 0.7.6 with null audio. The clip moved from frames [12000, 42000) to [0, 30000), Undo restored its original placement, and a fresh process reopened the saved project. At 48 kHz the saved mono media matched the reference PCM exactly. The stereo bounce differed by at most 1.12e-8 per channel after the expected -3 dB gain.

The current export with a required receipt was compared with the DAWproject used in two archived Windows receiving-host captures. The WAV, arrangement and routing matched after removing only the Application version attribute. The original captures were replayed and still match at frames 12000 through 42000 at 48 kHz.

The DAWproject conversion checks the required handoff receipt and records that the companion remains in the source. Its complete ZIP matched the prior conversion byte for byte, with audio at frames 12000 through 42000 at 48 kHz.

The SQLite reference host saved the required companion review with the retained-audio selection in the same revision. A fresh connection matched 30,000 PCM frames. Undo removed the audio selection and its review and kept the original. The host refused absent or stale approval and a missing preset.

Python and JavaScript reference hosts opened the same OSTFP with a required handoff receipt and matched the saved WAV, PCM and Tick-to-frame boundaries. JavaScript also refused a stale archive pin, a different receipt, an unsupported document role and an existing output path.

The reference host reassesses saved audio when the required receipt matches a separately reviewed receipt and the OSTFP matches its reviewed SHA-256. The approved WAV matched. Stale approval, a changed embedded receipt and a request outside the approved range preserved existing output.

C, Python and JavaScript now report the document ID, ZIP path and Manifest required field for opaque required supplements and metadata. All three checked both optional and required documents. The reference host refused preview when it could not establish the required semantics and preserved the input OSTFP and existing WAV.

C, Python and JavaScript now match the asset ID, ZIP path and Manifest field when the length of an embedded asset disagrees with sizeBytes. If both length and SHA-256 disagree, the report identifies length first. The original remains available for exact retention, and the verified score overview can still be read.

C, Python and JavaScript replayed separate SHA-256 mismatches for the score, a companion and an asset in the same OSTFP. The diagnostic retains the ZIP member path and adds manifestPointer for the Manifest declaration. All three preserved the original and refused edition reading. They also matched the score overview when its bytes passed verification.

HPSS shared and static libraries can now be installed with CMake. On Windows x64 with MSVC Release, a separate C project located the relocated installation and reconstructed PCM in both builds. Installation checks on Linux and macOS remain pending.

Both SDKs saved identical bytes for a melody across two bars and verified edits and rejection of unsupported input.

The offline Python example transposes a selected sustain. Raising the middle 300 ms of the bundled WAV by 300 cents measured 523.28 Hz with identical surrounding PCM.

SDK 1.1.15 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and the sizes and SHA-256 digests of seven downloaded assets matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [Publication receipt](../../../releases/receipts/SDK-1.1.15.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

After verifying the embedded Score hash, C, Python and JavaScript check its version and format. A version mismatch points to /version, and a format mismatch points to /format in the Score. The original archive remains available for exact preservation.

The C, Python and JavaScript reference hosts agree on unsupported OSTFP packages and incompatible Score declarations. The positions are `/packageVersion` and `/score/version`. Both cases allow retaining the original archive and block reads, edits and other operations.

The same OSTFP was checked in C, Python and JavaScript. Diagnostics and original-byte preservation agreed for a missing required preset, a same-size hash mismatch, an archive replaced after review and a damaged ZIP. Following recovery, C requires companion validation. Python and JavaScript report the edition read as ready.

Package C ABI 1 gained a single entry point for a reviewed OSTFP SHA-256 and opening assessment. Windows tests verified stale refusal before ZIP parsing and the existing result after a match. The existing reference-client option uses the reviewed opening call. A stale approval is reported before a missing selected asset. CI now compares the diagnostics and preservation status across three environments. The published older evidence still verifies.

SDK 1.1.14 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and the sizes and SHA-256 digests of seven downloaded assets matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [Publication receipt](../../../releases/receipts/SDK-1.1.14.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

An independent Windows DAW placed the approved recovery audio. Its master callback captures matched after applying and after reopening in a separate process, and after native Undo the output stayed within the silence tolerance.

Recovery audio is read from the current host revision and placed on the 48 and 96 kHz project clocks. PCM matched across three block sizes and the revision after Undo rendered silence.

The SQLite reference host ties approved recovery audio to the project revision. It commits playback selection and Undo in one save and rejects competing applies or approvals from before Undo.

The JavaScript reference host checks the delivery approved by Python and refuses changes to assets or payload bytes before committing. It creates a new destination and preserves existing files.

Added a delivery review hash for recovered audio and native state. An inventory or authorized asset change after assessment preserves the input OSTFP and any existing output. Missing required media and a stale assessment have distinct diagnostics.

Generalized callback wait correlation for SDK 1.1.13. None of the 44 queries from a separate Windows process fit wholly inside the 89 playback callbacks. The saved diagnostic reports no attributed samples. Windows denied the system profiling rights required to record independent kernel events.

SDK 1.1.13 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and all six GitHub downloads matched the recorded sizes and SHA-256 digests. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [Publication receipt](../../../releases/receipts/SDK-1.1.13.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

Added calibrated resource counters for the same retained audio enabled during playback. The replay checked Transit PCM against 88 playing callbacks out of 97 recorded. During playback the Debug CRT allocation and free counters and the host-process I/O counters recorded no increases. The replay refused an uncalibrated control and detected reported activity in a positive control.

The second DAW also ran the same required-preset recovery during playback in separate processes for restoration, withdrawal, reopen and a late enable. Transit used its silent device at 48 kHz. All four runs checked 43,000 stereo frames. The late run began sounding at frame 18,432 and matched the independently captured offline PCM from that point.

Captured the master output of an independent DAW during required preset restoration, withdrawal and reopen. Each Windows x64 WASAPI 48 kHz capture covered 43,000 stereo frames. Nonzero PCM matched exactly across the 30,000-frame target after restoration and reopen. The withdrawal capture stayed within the silence limit throughout.

The second DAW refused direct open of the same OSTFP and preserved the open session. It accepted the SDK-prepared DAWproject as one track. The Windows x64 export covered 43,000 frames and matched the expected -3 dB center pan within about 1.09e-8.

Added a master PCM verifier for playback after restoring a required preset. Published SDK 1.1.12 reproduced the same 30,000 frames. Generated controls verified the replay. Live DAW captures remain pending.

SDK 1.1.12 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and all six GitHub downloads matched the recorded sizes and SHA-256 digests. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [Publication receipt](../../../releases/receipts/SDK-1.1.12.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

The Package C recovery report and the saved REAPER and Transit captures were bundled with the published SDK 1.1.11 wheel. An offline replay in a separate extraction verified 44 files and reproduced the results. A one-byte evidence change was rejected.

The Package C preset recovery report was matched against saved Windows x64 captures from REAPER 7.86 and Transit 0.7.6. Both place the same recovered WAV at frames 12,000 through 42,000, and each host's PCM matched before and after reopening.

Package C, Python and JavaScript compared supplying, withdrawing and restoring a required preset for the same OSTFP with linear automation. On Windows x64, processing was blocked after withdrawal and the restored 30,000-frame WAV matched the first WAV byte for byte.

Distribution acceptance now retries the same offline DSP export after withdrawing a required preset. On Windows x64, the installed SDK 1.1.11 Python and JavaScript checks agreed and confirmed that the original OSTFP and previously exported WAV were preserved.

The retained WAV replay now preflights Portable DSP. On Windows x64, Python and JavaScript agreed on the preflight and PCM for four cases covering delay, a nonzero crop, a recovered preset with linear automation, and optional assets. A graph sample rate mismatch was refused and the existing WAV was preserved.

The Windows x64 C ABI, Python and JavaScript reference hosts recovered the required OSTFP preset and checked the fallback WAV. Export was refused after withdrawal of the preset or a ZIP comment change. A changed archive was refused before opening external media. The source and saved WAV were preserved.

SDK 1.1.11 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and all five GitHub downloads matched the recorded sizes and SHA-256 digests. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [Publication receipt](../../../releases/receipts/SDK-1.1.11.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Added a Portable DSP C ABI query for compressor detector inputs and block layout. It identifies rejected settings and required scratch space without a handle or PCM.

Added PCM-free preflight for serial Portable DSP offline rendering in Python and JavaScript. It shares validation with the renderer and checks the detector width, port ID and resource limits.

Replayed retained sidechain captures from two independent DAWs with SDK 1.1.10. Python, JavaScript and the C ABI matched 8,191 frames at 44.1 kHz and 131,069 frames at 48 kHz. The replay refuses a mismatch between the Python and JavaScript SDK versions.

Both published SDK 1.0.0 implementations returned SDK.INVALID_ARGUMENT for a stereo main input with a mono detector. The control with a stereo detector produced the same Float32 PCM in both SDK 1.0.0 and 1.1.10.

Added an x86-64 reference test that prepares the CLAP sidechain inputs before timing only the callback. It measures normal and subnormal samples twice each in reverse order and checks the PCM and restoration of the host floating-point mode.

The Windows CLAP sidechain performance warning was reproduced with the same released binary. The independent validator warned in one of six full runs and two of six isolated runs. Rejections now record SHA-256 digests for the binaries and logs, the exit code and the reason.

The Python and JavaScript OSTFP preflight APIs can now take the SHA-256 of a reviewed archive. In the Windows x64 control, changing only the ZIP comment produced the same finding as Package C. Original retention remained available while opening and asset inspection stopped.

Added a repeatable distribution test for the JavaScript instrument recall reference, using synthetic captures from two hosts and six refusal controls. The published npm package and wheel passed the local replay.

SDK 1.1.10 was published. Distribution and native acceptance passed on Windows, macOS and Ubuntu, and the sizes and SHA-256 digests of all five GitHub downloads matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [Publication receipt](../../../releases/receipts/SDK-1.1.10.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [Release note](releases/SDK-1.1.10.md)

Added a JavaScript reference verifier for saved instrument recall. Archived captures from two independent Windows x64 hosts matched the approved preset and the Python PCM observations after reopening. The verifier refused a stale OSTFP, missing and mismatched assets, a different saved state, changed reopened audio and unchanged alternate-preset audio.

The previous SDK 1.1.10 candidate build passed all 28 CI jobs, but the packaged installation examples pointed to 1.1.9. The examples were corrected and CI now checks them against the package filenames.

The Package C ABI 1 opening preview returns the verified Score path, version, title, PPQ and identity in scoreOverview. On Windows x64, the existing C consumer, Python and JavaScript agreed when a required asset was missing, mismatched or restored. Next, check the develop acceptance tests on Linux and macOS.

The Python and JavaScript opening reports can optionally return a verified Score overview while an external asset is missing. It gives the Score path, title, version, PPQ and hash separately from whether the whole project can be read.

Package C reports the render alternative ID and regionIds position when a retained render points to a missing Region or a Region that uses another asset. The separately verified Score overview remains readable. [Recovery steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Python and JavaScript report the same diagnostic code, cause, document path, JSON Pointer and target ID as C for the retained-render Region references and a missing Production pin.

If a retained render names audio absent from Production, C, Python and JavaScript report the audioAssetId location and the render alternative ID and block preview.

When the retained audio asset is declared in Production but lacks its own Manifest binding, C, Python and JavaScript report the audioAssetId location and block preview.

C, Python and JavaScript report the exact field and retained alternative ID and block preview when a retained render references non-audio data or a missing device, graph or source channel.

For a retained render, C, Python and JavaScript identify the second regionIds element when an ID repeats and the coverage object when the ending Tick exceeds the limit.

C, Python and JavaScript identify the exact field and require separate review for a retained render marked as an approximation or author declaration. A retained render with no saved Region remains readable and offers no preview.

The instrument recall query accepts the previously reviewed OSTFP SHA-256. If the measured evidence comes from another archive, it returns SDK.STALE_ARTIFACT before replaying the DAW capture.

SDK 1.1.9 was published. Distribution and native acceptance passed on Windows, macOS and Ubuntu, and the sizes and SHA-256 digests of all five GitHub downloads matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [Publication receipt](../../../releases/receipts/SDK-1.1.9.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [Release note](releases/SDK-1.1.9.md)

SDK 1.1.8 is published. Distribution and native acceptance passed on Windows, macOS and Ubuntu. The five assets downloaded from GitHub matched their expected sizes and SHA-256 digests. Next, compare the missing ZIP member and absent fallback render diagnostics on all three platforms. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [Publication receipt](../../../releases/receipts/SDK-1.1.8.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [Release note](releases/SDK-1.1.8.md)

SDK 1.1.7 was formally released. Distribution checks passed on Windows, macOS and Linux. All five published files were downloaded and verified by size and SHA-256. The specification remains OSTF 6.0.0. Changes to OSTFP opening diagnostics and Portable DSP verified separately after the release candidate was frozen are now integrated into develop. Distribution checks on the integrated revision are pending on all three platforms. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [Publication receipt](../../../releases/receipts/SDK-1.1.7.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

SDK 1.1.6 was formally released. The tag points to the commit that passed distribution CI on Windows, macOS and Linux. The five published assets were downloaded again and verified by size and SHA-256. OSTF remains at 6.0.0. The Package C ABI 1 opening preview reports asset, Score and Production diagnostics and identifies the original archive. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [Publication receipt](../../../releases/receipts/SDK-1.1.6.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

The distribution workflow now retains the first save, second save and Undo from both reopen directions after required preset recovery. The Windows hosts saved identical archives and Undo after the second edit restored the exact first save. The verifier refused a missing direction, a substituted preset or Undo, and an incorrect OS. [Acceptance procedure](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

If a Portable DSP document declares a retained render and omits the Production SHA-256, C identifies the document and location and blocks project opening and audition. The archive identity and verified Score overview remain available. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Regenerated example line links in the six API reference files flagged by Ubuntu distribution CI. The native matrix now requires the damaged ZIP, Manifest and version declarations, and source audio versus retained audition controls. The verifier accepted the Windows observation and refused 12 altered reports. [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

The native acceptance matrix now requires the WAV identity from the JavaScript reopen. Downloaded Windows and Ubuntu CI evidence recorded the same 96,044-byte output and SHA-256 as the Python preview. Both captured reports rejected a missing JavaScript record, a mismatched hash and an invalid byte length. The three-platform aggregate now checks diagnostic locations and operation readiness for three missing embedded members and one duplicate declaration. It accepted the observed Windows report and rejected ten reports with omitted or altered values. The C opening preview now rules out saved-audio playback when there is no Production asset binding. On Windows it agreed with Python and JavaScript, while the package with a retained candidate still required checks before playback. The Windows C, Python and JavaScript readers distinguished ordinary WAV inputs from retained alternatives. They did not offer an ordinary input as a retained renderer, and the explicitly retained WAV reopened byte-identically.

Python and JavaScript reopened the same OSTFP using handoff reports from the published SDK 1.1.7 wheel and the current development SDK. They verified the required preset and WAV and reproduced the saved WAV byte for byte. A report with a substituted declared version was refused before WAV export. The C acceptance replay now includes the independent JavaScript reopen. The Python and JavaScript Tools reference hosts enforce the project byte limit on initial reading. On Windows, they refused oversized and missing projects and preserved the working file and existing SQLite checkpoint. Both hosts also refuse the preview when the working file disappears or changes during the Tool proposal. Windows tests preserved the competing state and created no Undo entry. The Python and JavaScript hosts reopened each other's saved OSTFP after recovery, previewed and saved a second edit, and undid it. On Windows, the second archives agreed and Undo restored the first saved archive exactly. Published SDK readers also reopened the twice-edited OSTFP. JavaScript 1.0.0 read the save with no external assets. JavaScript and Python 1.1.7 also read the recovered save with the required preset supplied by the host and matched the archive, Score and attachment identities. Required preset recall checks the archive identity from the earlier assessment. The Windows CLAP reference test refused a ZIP comment change before starting the instrument and matched the saved PCM when the archive and preset were both correct. The retained Transit and REAPER instrument recall captures were reverified against the OSTFP SHA-256 from capture time. Both reopened PCM digests matched the records. An archive with only a changed ZIP comment was refused before reading DAW data.

Python and JavaScript now report the package and Score versions declared in the Manifest before opening an OSTFP with missing assets or an unsupported edition. Declared and verified versions remain separate from opening permissions. Five duplicate verification downloads for SDK 1.1.7 totaling 45,763,296 bytes were removed from drive C. The verified originals and publication receipt were retained. C now distinguishes an unsupported package version from a mismatched Score version. On Windows, C, Python and JavaScript preserved and refused both archives and agreed on the Score version diagnostic.

The integrated distribution run found missing Portable DSP consumer headers and a relative Python import path that broke in the relocated Package C replay. Both repairs passed locally on Windows x64. The detached Portable DSP package passed both CTest cases, and the byte-contract suites passed 75 Python and 82 JavaScript tests. The integrated matrix is pending. [CI before the fix](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

Opening diagnostics now identify the position of a non-object entry in a Production channel array. On Windows x64, the C, Python and JavaScript reference hosts reported SDK.INVALID_MANIFEST at /channels/1 in production.json for the same OSTFP. The archive identities matched and C could read the verified Score overview. The C opening preview now reports the Manifest declaration location and target ID when a declared Score, companion or asset is missing from the ZIP. On Windows x64, the C, Python and JavaScript reference hosts agreed on the findings and original archive identity. The existing C asset-only check still refuses the archive. Linux and macOS verification remains pending. The Windows C, Python and JavaScript reference hosts checked malformed Manifest JSON and missing package and Score version declarations. They retained the original identity and blocked opening and later operations. C opening reports located the declarations and the older asset-only API kept its error status. On Windows, C, Python and JavaScript returned the same input identity and refused a truncated OSTFP ZIP. The existing asset-only C status error was also confirmed. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The C opening preview keeps the Score overview available after a companion document or audio asset fails verification, provided that the Score hash and structure pass. A Score hash mismatch or structural error still blocks that overview. Full project opening and playback remained blocked. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The C reference host reports the selected asset ID and input position when a file cannot be opened or exceeds the supplied-byte limit. On Windows x64, the C, Python and JavaScript diagnoses matched for a missing first or second file and an oversized file. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

On Windows x64, a C consumer built outside the SDK source tree verified archive freshness against a relocated SDK installation. The same previously compiled C consumer produced byte-identical reports with the old and new DLLs for both missing and verified required assets. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The C reference host checks the reviewed OSTFP SHA-256. A matching archive yields the existing opening report. Changing only the ZIP comment produces the same diagnostic as Python before any selected asset file is read. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTest now runs the CLAP capture comparison and the independent validator. All five selected Windows x64 tests passed. The validator reported one warning about subnormal input timing in Debug. [Reproduction steps](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

The capture CLAP module ran the common DSP chain in the 48 kHz reference host and matched 96,000 stereo frames from frame zero on the host timeline. The replay command checks timeline placement and waveform. The isolated independent DAW session did not start capture. [Reproduction steps](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

The CLAP reference host discovers the existing gain plug-in parameter ID and sends frame-offset events. With the host-side low-pass and delay on Windows x64, it matched the common waveform and reset silence for three sample rates and four block sizes. [Reproduction steps](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

A Windows 11 x64 WASAPI reference host ran the installed Debug DLL (Portable DSP C ABI 1) with the stereo planar chain. Its calculated PCM matched for 64 blocks at each of 44.1, 48 and 96 kHz. The observed Debug CRT allocations and frees, and process read, write and other I/O operations, were zero at all three rates. The host compares PCM before submitting silence. Long runs in an independent host and physical output require separate checks. [Reproduction steps](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

The external C program verified the shared gain, low-pass and delay fixture through the installed Debug DLL in 12 configurations. It checked the waveform and reset behavior and observed Debug CRT allocation, deallocation and process I/O for each processing block. [Reproduction steps](../sdk/portable-dsp/README.md#build-and-run)

The C sample was built as a separate project and verified the installed shared library through the public C ABI. The C and C++ tests share the same inputs and expected values and verify gain event timing, stereo output and silence after reset at three sample rates and four block sizes. [Reproduction steps](../sdk/portable-dsp/README.md#build-and-run)

The prepared gain, one-pole low-pass and fixed-delay chain matched the calculated output at three sample rates and four block sizes. Gain changes, the three-frame delay and silence after reset matched the reference. The probe observed no C++ allocation or deallocation during processing. [Reproduction steps](../sdk/portable-dsp/README.md#build-and-run)

SDK 1.1.7 collects OSTFP companion reference diagnostics, access to the Score overview during asset recovery and independent reproduction of saved WAV audio. The candidate fixes platform-specific ZIP metadata in the test fixture and regenerates sample links in the API reference. [Release note](releases/SDK-1.1.7.md)

The C API can keep the bounded Score overview available when a missing or mismatched required asset blocks full OSTFP opening. When the preset was missing and the Score was invalid, both findings were reported and the original archive stayed intact. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

After verifying the required preset, the JavaScript reference host independently reopened the same OSTFP as the Python reference and wrote the saved WAV to another file. Both WAVs matched byte for byte. The checks refused a modified review receipt and substituted evidence. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript agree on the opening diagnostics for a companion's Score document ID and revision ID. Stale IDs identify the exact field. Matching IDs passed the opening checks when the host supplied the verified asset. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript agreed on version and SHA-256 mismatches in Portable DSP and Musical Expression Score pins. The diagnostic reports the companion ID, member path and relevant field. The original stays intact and the C API can read the Score overview. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript agreed on valid and stale Musical Expression references to Production. The mismatch reports the document ID, member path and JSON Pointer, while the Score overview and original archive remain available. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

An installed Python SDK rechecked the existing receipt and exported the same WAV from a copy with updated ZIP timestamps. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

After repairing the DSP reference, the replay refused playback with the old receipt and created no WAV. With an explicit receipt reviewing the changed DSP, the saved WAV matched playback of the original reviewed project byte for byte. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript verified reopening a separate OSTFP after repairing the stale DSP reference to Production and supplying the authorized preset. The refused original and every unrelated embedded file remained byte-identical. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript now report the DSP document ID, path and JSON Pointer when a Portable DSP document references an outdated Production SHA-256. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

On a development branch separate from the 1.1.6 candidate, the readers detect Production references to the wrong Score version or SHA-256. C, Python and JavaScript agree on the document ID, path and JSON Pointer. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Grouped the OSTFP opening diagnostics for SDK 1.1.6. The existing C ABI 1 calls remain available. The candidate distribution workflow checks asset verification, Score and Production Session diagnostics, and retained preview after recovery. [Release note](releases/SDK-1.1.6.md)

Added the Package C ABI 1 opening preview for declared versions, preservation and operation status. On Windows x64, C and Python agreed for missing, mismatched and verified required presets. The legacy Score overview and preservation of an unsupported edition also passed. For optional presets, C, Python and JavaScript agreed on diagnostic codes, asset IDs and JSON Pointers for missing, mismatched and recovered assets. A missing optional preset leaves the Score overview available. Legacy C API output matched byte for byte. Removing build intermediates reclaimed 10,376,080 bytes. The next check is CI across three operating systems. The opening preview now reports the actual member path and a diagnostic after verifying the assets of an OSTFP containing an invalid score. It returns the original SHA-256 and keeps save and execution blocked. The C API also reports the member path and original archive identity when the embedded score, companion or asset hash differs from its Manifest declaration. C, Python and JavaScript also agreed on the member path and JSON Pointer for an invalid Production Session channel list. The C API reports Score overview readiness separately. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Package C and Python agreed on missing, mismatched and verified required preset bytes for the same OSTFP. The preview WAV matched the reviewed digest after recovery. A stale receipt left the original and existing WAV intact. The public acceptance command and the native CI on three operating systems now include this test. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

SDK 1.1.5 candidate brings together the JavaScript reference host edit after recovery, the real DAW preset reopen check, the CLAP sidechain regression test, and retention of failure evidence. The specification is OSTF 6.0.0. Distribution CI verifies the candidate commit on Windows, macOS, and Linux. [Release note](releases/SDK-1.1.5.md)

SDK 1.1.5 was released from the commit that passed distribution CI on all three operating systems. All five public files were downloaded again and verified by size and SHA-256. The specification is OSTF 6.0.0. The release includes reference hosts for sharing reviewed edits after asset recovery, plus acceptance tests for preset reopening and the CLAP sidechain. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [Publication receipt](../../../releases/receipts/SDK-1.1.5.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

The SDK 1.1.4 candidate includes reviewed velocity edits after asset recovery and restoration of the host floating-point state in Gain CLAP. It uses OSTF 6.0.0. Distribution verification will run on all three operating systems before publication. [Release note](releases/SDK-1.1.4.md)

SDK 1.1.4 was released from the commit that passed distribution CI on all three operating systems. All five public assets were downloaded again and verified by size and SHA-256. The specification is OSTF 6.0.0. Reviewed edits after asset recovery were released as a preview. Removing three verified intermediate ZIPs for SDK 1.1.3 reclaimed about 58 MB. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [Publication receipt](../../../releases/receipts/SDK-1.1.4.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

The Windows CLAP sidechain fixture processed 16 consecutive blocks containing subnormals and checked output, input bytes, and restoration of the floating-point mode on success and refusal. The independent validator passed 32 cases on the same binary. Repeating the timing case four times gave two passes and two warnings. CI retains the raw JSON and stderr when the validator warns. [Verification procedure](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

One note using the mapped preset was saved in a Windows DAW. A fresh process reopened the project and rendered it again. All 10,240 stereo frames at 48 kHz matched exactly, with a maximum difference of one PCM24 code from the reference waveform. The 12 preset state bytes matched across saves. An acceptance check now verifies reopening with just the two WAV files. [Reproduction steps](SDK_ADOPTION.md#instrument-preset-map-draft)

The JavaScript and Python reference hosts verified recovery on the same OSTFP, exchanged proposals, saved, reopened and executed Undo. The saved OSTFP files were byte-identical, and changed proposals and competing saves or Undo were refused. A real DAW has yet to verify direct saves through the JavaScript host. The next check runs the test in distribution CI on three operating systems. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

In a live Windows DAW, an approved velocity was applied to the MIDI take after asset recovery. The edited project and the project after Undo were both saved. Reopening them in a new process preserved the corresponding MIDI bytes. A stale Undo was refused after a competing edit. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

The Python reference host accepted a reviewed preview after asset recovery, saved the velocity edit to SQLite, reopened it and performed Undo. A Score that differs from the preview or a competing save is refused. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

After asset recovery, a velocity edit that matches the reviewed Score can be staged as an OSTFP. TypeScript and Python produced identical output. The checks verified updated Production references, preserved external declarations and packaged assets, and successful reopening. [Usage](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

A Windows DAW called the Python reference host and ran five pre-edit recovery checks. The archive, MIDI events, revision and Undo and Redo labels were preserved. The existing Undo and Redo worked, and the MIDI events matched after reopening the native project in a fresh process. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The Package C ABI and Tools asset recovery checks now have a reproducible command. Windows replay compared a missing, mismatched and verified preset and confirmed that the archive stayed intact and the host stopped before contacting a Tool. Distribution CI confirmed matching decisions on all three operating systems. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

Edit-scope checks after asset recovery were staged for SDK 1.1.3, with a reassessment test in distribution CI on all three operating systems. The Windows DAW trial stopped during startup plug-in scanning. Editing and reopen remain unverified in that host. [Release note](releases/SDK-1.1.3.md)

SDK 1.1.3 was released. The tag pins the commit verified by distribution CI on all three operating systems. All five public assets were downloaded again and checked for size and SHA-256. The specification is OSTF 6.0.0. Edit-scope checking after asset recovery is a preview. Deleting ten verified duplicate downloads from earlier releases recovered about 90 MB. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [Publication receipt](../../../releases/receipts/SDK-1.1.3.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

The JavaScript and Python Tools reference hosts now check assets after recovery. They used the same OSTFP to compare a missing, mismatched and verified preset, a stale archive hash and an unreadable file. After verification, reading was ready and editing still required dependency review. Every case preserved the source archive, Undo history and output directory. The next step is to reproduce the reassessment in an independent live host. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The retained-audio receiver now accepts the OSTFP hash established during opening. It rejects a stale hash before opening assets or the receipt. All 29 preview and recovery regressions passed with the SDK 1.1.1 Python distribution. Removing three duplicate CI archives after publication freed about 58 MB.

Separate from the SDK 1.1.2 candidate, the edit scope can now be inspected for an OSTFP with restored required assets. The shared TypeScript and Python fixture compares original identity, refusals for missing or mismatched bytes, and the package and companion reviews that remain after verifying the assets.

The fallback WAV recovered with the required preset matched the saved and reopened REAPER and Transit recordings. The range was frames 12000 to 42000 at 48 kHz. Both replays matched the WAV hash and render source identities. Missing or changed presets and stale OSTFP or receipt selections were refused with position-specific diagnostics. The verification reused existing host recordings.

SDK 1.1.2 was published. The release tag pins the commit that passed all 28 distribution CI jobs across three operating systems. The five public files were downloaded again and verified by size and SHA-256. The specification edition is OSTF 6.0.0. The next edit-scope work was recorded on a separate branch. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [Publication receipt](../../../releases/receipts/SDK-1.1.2.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

The JavaScript and Python reference hosts now verify a user-selected required preset and WAV and reassess the same OSTFP. They check the archive hash before opening assets. The shared fixture covers missing files, hash mismatches, recovery, revocation, stale archive selection and an unreadable local file. Preview, editing, rendering and real-time processing retain their individual checks. The released SDK 1.1.0 npm archive and wheel replayed the workflow, including the SDK 1.0 calling convention and nine native DSP preflight tests. Next, compare the native reference readers on the same fixture. [Recovery steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The existing Windows x64 Package C ABI reference reader also matched five asset decisions for the same OSTFP, the optional and duplicate asset controls, and the original archive hash. The generated API reference difference flagged by distribution CI was corrected and will be rechecked in the next candidate.

The asset recovery workflow was staged as SDK 1.1.1, a patch candidate using OSTF 6.0.0 and carrying forward the stable SDK 1.0 operations. Distribution is verified against the candidate commit, with separate approval for formal publication. [Release notes](releases/SDK-1.1.1.md)

SDK 1.1.1 was published. The release tag pins the commit that passed all 28 distribution CI jobs across three operating systems. The five public files were downloaded again and verified by size and SHA-256. The specification edition is OSTF 6.0.0. The next milestone continues retained-audio handoff on a separate branch. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [Publication receipt](../../../releases/receipts/SDK-1.1.1.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

SDK 1.1.0 is being prepared for an interim formal release. The specification reference is OSTF 6.0.0 and the published compatibility baseline is SDK 1.0.0. The candidate covers verified work to date. Formal publication follows package checks and hash verification for the candidate.

SDK 1.1.0 was published for OSTF 6.0.0. The release tag pins commit 55fd568e7f1d, which passed distribution CI on Windows, macOS and Linux. All five public assets were downloaded again and verified by size and SHA-256. MIDI 2.0 save and reopen in independent DAWs, AU host coverage and further real-time safety verification remain open. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [Publication receipt](../../../releases/receipts/SDK-1.1.0.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

CI for candidate `5415c1543f20` CI passed the same cases on both reference Tools hosts. The Windows DSP WAV job timed out at 8 minutes after uploading artifacts, so the job limit is now 15 minutes. The stability gate flagged six API signature differences. The review confirmed the additional arguments and inspection result changes. The `sdk/SCOPE.json` file records the exact digests and compatibility rationale. All five gate unit tests passed. The next step is distribution CI for the commit containing this change.

The Windows CLAP reference fixture can now query wait chains from an observer thread. In Transit, the mutex calibration succeeded and replay checked 201 callbacks and 96,000 stereo frames at 48 kHz. Zero wait samples could be attributed to a callback, leaving wait status inconclusive. The REAPER attempts produced no usable capture.

The Python and JavaScript receiving examples now bind sustained sidechain recordings to the saved graph in the OSTFP being opened. All JSON results matched in six cases covering the standard and strict policies, the original projection, a mismatched graph ID, a missing DSP document and a changed compressor ratio. The ratio diagnostic located the field in the DSP document while the project remained readable.

The saved Portable DSP compressor graph matched detector inputs measured in two independent DAWs. On Windows x64 at 48 kHz, the saved graph and C ABI each reproduced 96,000 stereo frames from each capture byte for byte. The C ABI kept continuous state across 488 and 950 observed processing blocks. Relocation preserved the result, and a control without the DSP document was rejected. One host still failed the strict resource condition in the live observation.

The SDK adoption matrix can now replay a paired MIDI 2.0 save and reopen capture. A relocation control using recorded reference-host traces reproduced the saved Clip File, ordered UMP and 8,000 stereo PCM frames. It refused a one-byte change to the reopened PCM at its receipt location. A separate run checked the supplied binary bytes. Positive delivery across an independent DAW save and reopen remains unverified.

The MIDI 2.0 acceptance example now checks a receipt that binds the saved project, host executable, CLAP binary and both captures. Nineteen regression tests passed, including substitution and duplicate-session refusals. Replay reproduced delivery in the reference host and absent delivery in the independent DAW. Positive delivery across an independent DAW save and reopen remains unverified.

The SDK rebuilt the inputs from the same OSTFP and compared the saved Portable DSP graph with the CLAP sidechain in REAPER 7.86. On Windows x64 at 48 kHz, 3,000 stereo frames matched exactly at each stage: active, detached, Undo and reopen. The capture was taken before device output. Verified saved-state and asset handoffs are candidates for an interim release, pending distribution checks on three operating systems at a pinned commit.

The sidechain DAWproject handoff can now calculate the detector-active and detector-silent waveforms with a saved Portable DSP graph. The generated DAWproject was byte-identical to the one imported into Transit. All five retained captures matched the graph waveforms, including import, active, detached, Undo and reopen. A different compressor ratio was refused before export with the saved field location.

Transit and REAPER each processed a fresh 96,000-frame capture. Detector input and PCM matched within tolerance and all observed callbacks met their deadlines. The strict resource policy refused this capture because of recorded Transit process activity. The Python and JavaScript readers agreed on the first callback location and its counter values.

Saved-graph preflight can now verify a CLAP endpoint observation. Silent output on Windows x64 measured 300 blocks per route at 48 kHz and 480 frames. Neither route showed heap allocation or I/O in the observed scope. Every CLAP block met its deadline, and one C ABI block exceeded it. The preflight refused the observation with a different CLAP module.

Startup preflight now refuses an unreadable OSTFP or unsupported DSP graph before loading the library. With endpoint observations bound to the same C ABI 1 binaries, 48 kHz met the rate-preservation requirement and 96 kHz was refused because the endpoint converted it to 48 kHz. The 96,000-frame comparison from two independent hosts replayed successfully, and the policy requiring no callback resource activity refused the recorded activity.

Both Python and TypeScript refused two cases with boolean detector coefficients or input width. The Windows x64 preflight loaded C ABI 1, matched the valid saved configuration, and refused the invalid configuration with a pointer in the original node order before checking the endpoint.

The Portable DSP offline renderer now locates invalid input IDs, nodes and connection endpoints. TypeScript and Python agreed on the JSON Pointers in eight additional cases using the second graph in the saved document. Across all 43 cases, codes, messages and successful PCM matched the earlier local distributions.

Native DAW save and reopen evidence is now bound to the receiver checks for the same Score. Both MultitrackStudio Lite 11.4.2 exports contained the same performance, but strict mode refused differences from the source UMP in group, pitch attributes and event timing. A mismatched embedded Clip File reports the member path and packet position.

MIDI 2.0 processing ran in the CLAP reference host and produced identical PCM across block partitions and reopening. Replaying the retained REAPER capture for the same Score confirmed identical MPE notes and PCM before and after reopening. The MIDI 2.0 control reported absent capability declaration and UMP delivery. Changing only the UMP target produced a JSON diagnostic with the packet position and frame.

The same OSTFP was reopened and rendered through FluidSynth 2.6.3 for MPE and the MIDI 2.0 reference receiver. On Windows x64 at 48 kHz each route reproduced its PCM exactly after reopening. The MPE test kept the other voice byte-identical, and the MIDI 2.0 test detected a wrong Note Index.

Added a reference example that checks MIDI 1.0, MPE and MIDI 2.0 before exporting the same score with two overlapping notes of the same pitch. Python 3.11.0 and 3.13.9 produced identical JSON using the installed SDK. Playback and port delivery are outside this check.

The acceptance ZIP reproduced the same MIDI diagnostics from its bundled wheel after extraction to a new location. The replay verified 822 inventory files.

The Windows development checkout passed the npm and wheel distribution suite. The 18 staged schemas and specification sources were regenerated, and the package SHA-256 digests matched. Release evaluation requires distribution tests on Windows, Ubuntu and macOS for the pinned candidate commit.

When native restoration fails on multiple tracks, each track can now switch to its reviewed replacement WAV. The CLAP reference host submitted two distinct saved states to an incompatible control plug-in, which rejected both. SDK 1.0.0 reproduced both WAVs byte for byte and kept the other track on its native path when only one refusal was supplied. Duplicate receipts and substituted state from another track returned the receipt location while preserving the original OSTFP and the existing output. Relocating the acceptance ZIP reproduced the output.

An audition mismatch and a native state refusal were replayed on separate tracks of the same project. Reusing the audition evidence required matching the original archive and receipt, preset, approved WAV, notes and clock. REAPER and Transit saved their native projects and reopened them in new processes. All four 48 kHz PCM24 exports matched the approved 10,240-frame stereo sum exactly. The relocated 26-file ZIP reproduced the comparison and refused repinned substitutions of a media reference, PCM and the original audition receipt.

The mixed-reason case ran in REAPER with direct master routing. The lead changed to the native instrument only when its restored state matched the current generation and route before the boundary. Fresh-process reopen reproduced the decision. Late, withheld, stale and foreign controls kept the lead WAV. The peer WAV continued in all cases, with 30,720 stereo frames checked per run at 48 kHz. Retained cycles matched exactly and the switched cycle differed by at most one PCM24 code. The relocated 73-file ZIP reproduced the results.

Transit 0.7.6 ran the same mixed case on Windows x64 using its null audio backend at 48 kHz with 512-frame callbacks. Each of the six cases was checked over 36,864 stereo frames. Late, withheld, stale and foreign readiness kept both retained WAVs exact. The native lead started one frame early on first playback and after reopening the prepared session. The unaligned difference peaked at 19,019 PCM24 codes. Accounting for the observed offset brought the lead and master differences within one code, and the peer WAV stayed aligned. The relocated 69-file ZIP reproduced the checks. Sample-aligned switching and physical output are unverified.

The MIDI events delivered to the CLAP instrument in Transit were captured in the fresh, reopened and late-readiness cases. The score places onset and release at frames 25,576 and 28,651, and all three runs delivered them at 25,575 and 28,650. The difference arises upstream of the selector, and the instrument output was identical in the control that retained the WAVs. The relocated 48-file ZIP reproduced the result and the checker rejected a trace with a one-frame onset edit.

The reference restore gate now offers an opt-in timing check for hosts that require sample-aligned playback. It keeps the retained WAV unless it receives evidence for the same route, state and generation before the boundary. A mismatch reports the first differing position and the expected and observed frames. In Transit, a valid instrument state without qualifying advance timing evidence produced source-timing-unavailable and both WAVs matched exactly. The next checks will compare additional rates and block sizes and verify a sample-aligned native route on a real host.

The same timing check ran on a WASAPI device. The requested buffer was 128 frames and the observed callbacks were 480 frames. At 48 kHz both retained WAVs matched exactly over 36,864 stereo frames. The instrument's onset and release events arrived one frame early, matching the 512-frame null audio backend. Measurements were taken from the host callback. The timing at the physical output remains unmeasured.

Both the device and project were set to 44.1 kHz, and the WASAPI callbacks measured 441 frames. Converting the score-relative time from the clip origin gave expected note-on and note-off frames of 25,495 and 28,320. The instrument received those exact frames on first playback and after reopening in a separate process. Timing proof was unavailable before the switch boundary, so both retained WAVs remained selected. The selector and master PCM each matched bit for bit after reopen. A relocated 33-file ZIP reproduced the results and rejected an altered rate and a one-frame onset change.

At 44.1 kHz in Transit, measured rehearsal timing qualified the native switch before the boundary on first playback and after reopening in a separate process. The reference adapter checks that the current and rehearsal projects match apart from the title derived from the save destination, then binds the observed onset and release frames to the active route. The comparison covered 36,864 stereo frames per run. After the switch the selector and direct instrument PCM matched bit for bit, and the peer maximum difference was 0.0625 PCM24 code. Instrument, selector and master PCM each reproduced bit for bit across reopen. The relocated 66-file ZIP reproduced the result and rejected edits to the timing generation, rehearsal tempo and retained WAV. Timing at the physical output remains unmeasured.

Two windows on either side of the native switch were checked through WASAPI process loopback. Playback followed a capture-ready notification, with 44.1 and 48 kHz recorded separately. The two window offsets matched within each of the four recordings covering first playback and reopen. Peak absolute difference was 0.000424 at 44.1 kHz and 0.003155 against a linearly converted reference at 48 kHz. A concurrent capture with altered window spacing was rejected even though WASAPI reported no discontinuity. A relocated 109-file ZIP reproduced the results. The measurements cover process loopback. Physical output timing remains unmeasured.

The same strict timing conditions were tested in REAPER at 48 kHz. CLAP input in the rehearsal and live runs delivered onset and release at frames 25,576 and 28,651. Valid timing selected the native source at frame 24,576 on first playback and after reopening in another process. An onset modified by one frame and a missing timing receipt both preserved the two WAVs exactly. The comparison covered 30,720 stereo frames per case. A 54-file ZIP replay reproduced the result after relocation and rejected edited timing and rehearsal-project evidence. The measurements cover instrument and host callbacks.

The REAPER master tap mutes its output by default, so pass-through was enabled explicitly for output capture. At 48 kHz over WASAPI, initial playback and a separate-process reopen each checked 24,289 stereo frames across three playback windows and their intervening silence. The process-only capture matched host PCM bit for bit. After applying the measured Windows playback level, the isolated endpoint capture had a peak absolute error of 8.36×10⁻¹⁰ and a continuous device clock. A relocated 71-file ZIP reproduced these checks, and both capture checks rejected modified PCM in silence. The capture covers digital output. The physical connector remains unmeasured.

Four original frozen-track ZIPs can now replay the REAPER timing controls, REAPER WASAPI output and Transit process loopback together with SDK 1.0.0. The acceptance profile pins archive SHA-256 and size and identifies the recorded host, adapter and measurement scope. The runner extracts one recording ZIP at a time and cleans it up when finished. The Windows x64 run reproduced the reports and rejected a swapped archive and an equal-size one-byte edit. The original inputs are local test records and may contain paths from the recording machine.

The third-party replay copies use relative media paths in 22 saved projects and clear the recording machine's RPP render destinations. WAVs sit at the referenced locations, and the original OSTFP and PCM bytes are preserved. The before-and-after project and suite SHA-256 values are recorded, and the three timing, audio and switching results reproduced. The 56-file ZIP was extracted separately and replayed with installed SDK 1.0.0 without launching a DAW. Controls refused injected local paths in RPP, Transit and nested OSTFP text.

The acceptance example now requests reading, preservation of unknown data, editing and offline rendering from one offer. It checks selection of a read-only viewer and selection of an offer that also preserves and edits. The bounded 48 kHz stereo render requires further checks, and 44.1 kHz mono is refused with locations for both limits. All four results matched in Python and JavaScript from the checkout and installed SDK 1.0.0. The specification and public API are unchanged.

The installed Windows C ABI DLL ran gain, biquad and delay in series. At 48 and 96 kHz, the 17 stereo frames matched the reference PCM for both four- and seven-frame partitions. Across 16 processing windows, shared Debug CRT allocations and releases and process I/O increments were all zero. The synchronous read and heap controls registered activity.

A separate observer thread sampled the same Windows C ABI processing chain. Each of five runs processed 32,768 128-frame blocks at 48 kHz. No waits or unknown states were seen in 115 active snapshots. The known mutex and its owner were detected in every run, and a control with a wait in the processing window failed. Short waits between samples, waits unsupported by the Windows observer and DAW deadlines remain unverified.

The acceptance ZIP can now include the Windows wait-chain test. Staging verifies the original logs and library hashes and retains observations without machine paths. Offline replay recalculates the five runs and the injected-wait control. It refused four changes to log bytes, sample rate, run count and the detected wait count in the control.

The WASAPI device records now support separate recomputation of DSP time and estimated queue margin at submission. A 48 kHz endpoint drove 300 blocks at each client rate of 44.1, 48 and 96 kHz. The 900 blocks had no DSP budget overrun, empty queue or estimated queue-budget overrun. The probe submitted silence, and audible dropout was outside the test.

Windows x64 WASAPI at 48 kHz submitted audio for 250 blocks in each of the baseline and stall control runs. The baseline matched all 96,000 stereo loopback frames and both guards, with zero DSP overruns and queue warnings. In the control the queue ran empty at block 80 and both channels were zero where a pulse was expected, with zero DSP overruns. The estimated sample time from the packet clock fell during the stall. The report can be replayed against the PCM hash. The next step is a relocatable acceptance fixture. Physical output was not measured.

The acceptance ZIP includes the WASAPI baseline and stall control. After extraction to a different directory, offline replay reproduced both results without launching the test executable. Packaging refused the two runs in reverse order before writing the ZIP.

The mono-sidechain compressor was also checked for 300 callbacks per client rate at 48 and 96 kHz on a 48 kHz WASAPI endpoint. Both runs had zero DSP overruns, empty queues or estimated queue-budget overruns. PCM was checked before silent submission. The next step is to capture detector-dependent stereo PCM through loopback.

On 48 kHz WASAPI, the mono-sidechain compressor matched all 96,000 stereo frames, including pulses attenuated by the detector and pulses that retained their amplitude. In the submission stall control, the queue emptied at block 80 and a pulse was missing at relative frame 33,120. Both runs can be replayed from the acceptance ZIP. Measurements cover process loopback.

Running the same sidechain test with a 44.1 kHz client on a 48 kHz mix enabled rate conversion, and the first pulse amplitude failed the exact comparison. The acceptance ZIP includes the mismatch record and Float32 capture. Replay from another directory reproduced the first difference and refused a report with an altered difference position.

The C ABI was replayed at the measured block boundaries of two 44.1 kHz DAWs and compared directly with the retained CLAP callbacks. All 8,191 stereo frames matched bit for bit in both runs. A program channel swap was detected at frame 0. Disconnecting the detector or delaying it by one frame first differed at frame 1,025. The acceptance ZIP and a local C ABI library reproduce the comparison.

The Windows VST3 reference host reopened 48 kHz mono and 44.1 kHz stereo projects in fresh processes. The four cases covered the original OSTFP and a detector-gain edit. Active main and auxiliary inputs, the main output, post-render state bytes and 720 frames of PCM matched after reopening. The stereo run detected a channel swap, a disconnected detector and a one-frame detector delay. Replay refused evidence with a changed auxiliary width, state bytes or a reused process ID.

An independent VST3 DAW imported distinct 44.1 kHz stereo program channels, the mono detector and the saved state. It disconnected the pre-fader detector route, restored it with Undo and reopened the saved project in a fresh process. The active, undone and reopened stereo bounces matched all 720 measured reference-host frames exactly. Disconnecting changed the output. Both native state chunks matched the original bytes in all four saves. Replay refused altered process, tap, module and controller state evidence.

Two independent VST3 DAWs were checked with the same OSTFP. One used a mono auxiliary input, and the other requested a stereo auxiliary input. For the latter, the test module kept the second auxiliary input unconnected and refused nonzero samples on it. All 720 stereo frames at 44.1 kHz matched byte for byte across the two hosts at all four stages: active, disconnected, Undo and fresh-process reopen. The evidence retains each module identity and the bus negotiation log. A comparison claiming the different modules were the same binary was refused.

The same VST3 module captured auxiliary input from two DAWs. One duplicated the mono detector onto the second channel at 360 of the 720 frames with nonzero samples. The other kept the second channel silent throughout. The test build accepted silence or identical samples. The active, detached, Undo and fresh-process reopen captures from the two hosts matched byte for byte over 720 stereo frames at every phase. An independent auxiliary signal and an altered capture with a refreshed hash were both refused.

The Windows x64 reference-host test also ran with input tracing disabled. At 44.1 kHz, 258 callbacks per layout covered 32,765 frames. At 48 kHz, 1,033 callbacks per layout covered 131,069 frames. Both the silent and duplicated layouts matched the mono detector PCM byte for byte. Debug CRT allocations, frees and process I/O counter increments were all zero during processing. Each rate's calibration detected one allocation, one free and one synchronous read. Seven CTests and eleven Python acceptance replay tests passed. Blocking waits, real DAW deadlines and physical output remain unverified.

Software playback at 44.1 kHz was measured in two Windows x64 DAWs using the same VST3 binary. REAPER was checked from frame 4,096 in 112 calls and Transit from the start in 70 calls. Left output matched reference PCM byte for byte for the shared 28,669 frames. The longest processor calls were 3.3 and 10.0 microseconds, respectively, and none exceeded its block period. Relocating the acceptance ZIP reproduced the results. Controls that changed detector input, playback position or an input partition were rejected.

The trace now records both output channels on the same callback boundaries. At 48 kHz with device playback, REAPER and Transit matched the reference PCM byte for byte in both channels over 32,765 frames from the start. The maximum processor call took 4.4 microseconds in REAPER and 3.7 in Transit. At 44.1 kHz with software playback, both channels matched in the common 28,669-frame window. The 49-file ZIP reproduced the result after relocation. Controls rejected modified or truncated right PCM and a missing device observation. The capture point was the plug-in output. Physical output and host-wide deadlines remain unverified.

At 48 kHz, VST3 output and WASAPI process loopback were compared from the same playback. Transit matched all 32,765 stereo sample values, and the right-channel byte differences were signed zeros. REAPER's master values matched both VST3 outputs. Its earlier loopback had a signal extent 928 frames shorter, and a repeat with the master tap matched a linear gain over the first 512 frames. No packet anomaly flags appeared in the comparison windows. The relocated 45-file ZIP reproduced the results. Strict comparison refused the REAPER result, and altered process IDs and capture readiness times were also refused.

[All entries](PROGRESS.md) · 801–900

<a id="固定540のvalidatorでも歌唱参照を検査"></a>
## Fixed 5.4.0 Validator also check the song references

With TypeScript and Python's single Core CLI and gradual OSTFP Validator, it reports unresolved Voice of input without Special Tracks in the core-vocal-references stage. The package diagnosis retains the full bite of the input. Both CLI refused the test score with end code 1, and both SDK package return test passed. Windows has 59 TypeScript and Python 49.

<a id="候補readerでspecial-tracksがない歌唱参照を検査"></a>
## Candidate Reader Without Special Tracks Song Reference Tested

The single OSTF and OSTFP of the candidate version connected the song reference test to the usual path to open. We refuse unresolved Voice references without Special Tracks. Both SDKs passed the single and package return case, and all 59 TypeScript and Python all 49 passed on Windows. The previous committee e0dc2ae public layout audit was successful on the GitHub Actions 46234531573, as well as on the Ubuntu macOS.

<a id="正式発行までの未確定事項を検証記録と対応づけ"></a>
## Check uncertain things until official release.

The public policy, standard text and version, schema identifier, SDK public side, compatible routes, evidence of testing of material and remaining work. Additional language and host verification policies of D6-109 have been updated to the current non-product-dependent policy. The corresponding register was passed and the identification and public status of the candidate version remained.

<a id="公開配置の規範資料に未記載のファイルがないことを検証"></a>
## Verify that there are no unlisted files in the public layout standard documents.

The candidate's public layout was verified in accordance with the regulatory collection of each file and intermediate directory lists below normative. The return case added unlisted documents to the candidate suitability exam. Windows has rejected the unlisted material and passed the existing results and 15 schemes.

<a id="候補公開配置の再生成を配布監査へ追加"></a>
## Add to the revision of the candidate public layout to the distribution audit

Standards generated the candidate public layout, including this text, from the same input to two directories and confirmed that the full byte of the catalogue and the identification information of the published file match. This image was added to the distribution audit and the verifier of the preserved results. The existing Windows distribution record has also passed. The entire CI, including additional projects, will be verified by the following execution.

<a id="候補コンパニオン6役割の原典と意味条件を整理"></a>
## Candidate Companion 6 role original and meaning conditions.

Fixed 5.4.0 package rules, the candidate version of the transition book, the active members' identificator and reference conditions were matched by role-level. Reproduced the candidate public layout and verified the standard text co-packing and 15 schemes offline compilation. Official release is not implemented.

<a id="coreとmanifestの候補規則を固定原典へ対応づけ"></a>
## Keep Core and Manifest's candidate rules in a fixed original.

The D6-106 Core version selection, Manifest's Score Declaration, Asset Binding, Additional Documents and History, 5.4.0 original items and candidate terms and judgments were followed. The corresponding register and fixed Portable DSP case candidate transfer, reverse projection and original restoration have been executed and passed. The Python launched version 46233946396 was successful with Ubuntu and macOS.

<a id="候補sdk対応表に成果物再照合の証拠を反映"></a>
## The candidate SDK responding table reflects evidence of re-resultation of results.

The Ubuntu and macOS test record is updated to 46233608780, including the results review. Windows Audit confirmed operations isolated SDKs between the song reference and PCM asset travel, adds the three-generation Core response that does not require Special Tracks for the reference test of the corresponding table. The matching bookbook, existing Windows distribution and SDK support range have passed.

<a id="両非windows環境で保存済み成果物の照合まで完了"></a>
## Both of them have been saved in a non-Windows environment until the results are finished.

At GitHub Actions 46233608780, both the Ubuntu and macOS jobs of approximately 4237c ended, passing both the isolated distribution matching test and the re-connection of the saved results. The performance after the Python start is traced by 46233946396

<a id="草案適合監査のpython起動を17回から1回に削減"></a>
## Reduce Python Startup from 17 to 1 times.

Generation Exchange’s range and time limit 17 cases were combined to one Python run, keeping independent input and diagnosis. With Windows's isolated npm wheel, the entire design scheme matching test passed and 17 cases were verified. The time required in macOS is checked again.

<a id="macos監査の時間切れを確認"></a>
## Confirm the expiry of macOS audits.

GitHub Actions 46232591868's macOS jobs ended with a subprocess of 600 seconds of the matching test and did not reach re-consumption of the saved results. Keeping the case, macOS extended its subprocess maximum to 900 seconds. The Ubuntu limit is 600 seconds.

<a id="配布監査の長時間工程をログで識別"></a>
## Identify the long-time work of the distribution audit.

In the run 46232591868 Ubuntu Jobs, we confirmed the success of all projects, including the revision of stored results. macOS Jobs is conducting a distribution audit step, including candidate conformity at the time of confirmation. To track the waiting points in re-execution, isolated CLI, candidate scheme, and score-OSTFP journey starts to be shown individually. Testing and differentiation tests have passed.

<a id="各osの配布監査で保存済み成果物を再照合"></a>
## Repeat the results stored in each OS distribution audit.

The distribution audit of Ubuntu and macOS added a work to re-download and match the npm, wheel, schema and logs generated in the same running from the report. The candidate distribution specifications listed the results of the audit and the rescued results. The verifier has passed through the existing results of Windows. Added CI projects are verified by running on GitHub.

<a id="同梱台帳の不一致を候補適合試験で常時検査"></a>
## Not agreeing with the corresponding list of candidates in regular examination.

The name space of the same package book and the production version transfer changed separately, adding two return cases refusing to re-calculate the length of the catalogue SHA-256 to the candidate scheme review. Windows's existing isolation npm and wheel passed the entire candidate matching test, and the 15 schemes compiled by public ID was also re-confirmed.

<a id="候補配布に収録した移行台帳とスキーマ識別子を照合"></a>
## Candidate to the transfer book and schema identifier.

In the public layout audit of version 2, the name space of the recorded booklet, the candidate and inherited file collection and the partner edition transfer is matched with the value of the generator. It is reflected in the rules of public distribution. Both two tests passed the existing Windows audit results and changed the name space and the production edition move individually to re-calculate the catalogue SHA-256 were rejected. The publication and official publication of the URL is not implemented.

<a id="候補版のsdk対応範囲と移行台帳を照合"></a>
## Candidate SDK Response Range and Transition Book

In SDK support range, it recorded Ubuntu and macOS’ distribution audit jobs, source committees, processing systems and testing operations. Public policy responded to the candidate version combination, transition and reverse projections from 5.4, and evidence of runtime. The 19 classifications and fixed documents of the corresponding bookbook have passed 89 and Windows Distribution Audit’s SDK compatible range has passed. The official version of the standard text and the identification scheme will continue.

<a id="linuxとmacosの隔離配布監査が通過"></a>
## Isolated distribution audits for Linux and macOS are passed.

With GitHub Actions running 46231857910, the bb38ea5 Ubuntu 24.04 and macOS 15 jobs were successful together. Corrected examples and tests that read the existing work tree build results and verified the CLI, candidate scheme, and song asset travel from npm isolation wheel in Node 22.13.1 and Python 3.13.9. For Windows Native VST3, see the previous Windows Audit records. The following is to comply with the scope of public response and standard text and compatible transition book.

<a id="linuxとmacosの配布監査経路を追加"></a>
## Added Distribution Audit Routes for Linux and macOS

It added Ubuntu 24.04 and macOS 15 configurations to GitHub Actions so that it could play the same distribution audits outside of Windows. deploy a fixed original in Node 22.13.1 and Python 3.13.9 to perform existing isolated installations and audits of the candidate schemes. Because the non-Windows runtime in the local Windows was not available, the judgment is made in the running log on the host.

<a id="候補版の共通往復検証を製品非依存の名称に整理"></a>
## Order the common return verification of the candidate version to the product's non-dependent name.

As Candidate Score and OSTFP's storage tests were a common verification using fixed Portable DSP cases, they changed the scripts, test output, and new audit reports as Candidate travel verification. The fields of the existing report and the result pass can be read on the verifier. After the change of name production, single Score and OSTFP testing, existing distribution audit and SDK response range combination passed. The entire distribution audit in the new name is not carried out.

<a id="隔離配布物で歌唱素材と候補スキーマを再検証"></a>
## Isolated distribution with singing asset and candidate scheme re-check

A clean build of 4f5af9b4e2a8c90a36174d5150900fbebfb9f255 ran on Windows x64 with Node.js 22.13.1 and Python 3.13.9. The CLI check exceeded the default 180-second timeout. Retrying with 600 seconds completed the distribution audit. The isolated npm and wheel checks passed for singing references and PCM round trips, as did the CLI, VST3 and 15 candidate schemas in the public layout. The artifacts and logs in sdk-distribution-TCLJdj and the identities of 19 draft and 16 candidate files were checked against SDK coverage. Other operating systems were not audited in this run.

<a id="候補ostfp素材移行修正後の全sdk回帰検証"></a>
## All SDK return verification after OSTFP asset transfer modification

Windows clean 6d07c3765a97d5c82077c360da16369abffeb5d4 rebuilt TypeScript and run three test files registered in package.json with OSTF_TEST_PYTHON. 59 cases passed. Python’s unittest discovery passed 49 times. The next is to rebuild the latest distribution and match the compatibility with the candidate scheme from the isolated installation.

<a id="sdk間の歌唱素材往復でpcm-wavのフレームを照合"></a>
## SONG ACSET between SDKs Combined with the PCM WAV Frame

The clear bond asset that is associated with the song reference has been updated to a 48kHz, 16-bit PCM WAV active. In the OSTFP journey of TypeScript → Python → TypeScript, we used Python standardwave and TypeScript PCM testing to verify two-frame formats and sample values. The Windows target test passed in both languages. The subject is the test sound recovery, and playback on the market DAW is not verified.

<a id="候補ostfpの歌唱データをsdk間で往復"></a>
## Candidate OSTFP's Song Data Translated Between SDKs

I downloaded the candidate OSTFP stored in Windows's TypeScript SDK in Python SDK and checked the lyrics, Voice references and explicit binding asset. In Python, the song name was re-edited and saved, and re-readed on the TypeScript side to combine the original byte of the song name, Voice, explicit binding asset and unbinding attachment. One subject test that specified OSTF_TEST_PYTHON was passed. Market hosts and audio decoding are not verified.

<a id="候補移行で明示束縛したcore素材を解決"></a>
## Core asset is clearly linked to the candidate transfer.

5.4.0 OSTFP, including the original song references and sound-based test asset, replicated the failure that became standalone-resource-unverified in the transition from the draft to the candidate. The two SDKs were modified to the Core test at the time of transition, so as to deliver the clear bond of the verified package. TypeScript build and one subject test for both languages passed. After changing the name of the candidate version and re-read, asset byts can be obtained from binding. The journey between audio decoding and independent hosts is not verified.

<a id="候補ostfpの歌唱参照と素材保持を再読込で確認"></a>
## Candidate OSTFP's song reference and asset retain checked by re-read

5.4.0 OSTFP was transferred to a candidate through the 6.0 draft and changed the score song name and re-readed after saving. We re-examined the content of lyrics and Voice and matched the complete byte of the unbinded same name attached voice.txt. In Windows, one of the existing objects tests for TypeScript and Python were run and both passed. The following is to check the travel, including clearly binding song related assets and the storage results of different hosts.

<a id="歌唱参照とパッケージ素材の境界を明確化"></a>
## Sing references and clarify the boundaries of package asset

Fixed 5.4.0 Core schemes include lyricDocument, lyricVoice, vocalProfile and vocalPerformance. It described the hereditary rules that don’t secretly link Core ID and asset pass in the 6.0 draft and added examples to the developer guide to extract and test Scores from the candidate OSTFP. The following is to link the storage and re-read examples of this combination to the appropriate test.

<a id="歌詞歌唱のローカル参照検査を公開"></a>
## Lyrics – Local reference test of the song.

With TypeScript and Python, Core 5.4.0, 6.0.0-draft.1 and candidate 6.0.0 lyrics, Voice and VocalPerformance references can be tested without Special Tracks. Return the original ID and job order. TypeScript build and one subject test for both languages passed. Next, check the lyrics asset references in the package and the boundaries of the external song data.

<a id="製品固有のsdk統合を撤去"></a>
## Remove Product-Independent SDK Integration

We removed the integration specifications and guidelines dedicated to Studio from public materials. Dedicated receipt samples, fixed product extension checks, product binary and private settings deal with the distribution test scores have been removed. Common OSTF Tools contract and anonymous VST3 pathway ⁇ ined. Using the existing isolated npm wheel and anonymous VST3 in Windows, check_installed_sdk_clis.mjs was completed with end code 0. The 19 classifications and fixed documents of the corresponding book were also included. C++ product demonstration deleted the dedicated test input and transferred the common vector of the frame limit to any fourth argument. The C++ test is not performed. Next is to check the common lyrics and song references.

<a id="2026-11-29--製品非依存の配布監査で共通提案apiを検証"></a>
## 2026-11-29 — Check the common proposed API in non-dependent product distribution audits

is clean. `618cdf9a035ec30fdd777e905f7279ed627a424c` It was rebuilt in Windows x64's Node.js 22.13.1 and Python 3.11.9. The extension requirements generated by isolated npm and wheel API were fully consistent, and independent VST3 responded. The conventional velocity proposals, the rejection of non-responsive operations, CLI, SQLite, Render, and candidate public schemes passed.`sdk-distribution-rU8olV` The distribution and logs. The following goes on to verify the standard’s other common features and non-Windows environments.

<a id="2026-11-29--共通提案要求を配布試験に接続"></a>
## 2026-11-29 — Joint proposal requests to distribute to the exam

In the independent VST3 distribution test, the speedity and extension operations requirements were installed and generated from TypeScript SDK. If Python wheel is also specified, it will generate, analyze and verify that the byte that is sent corresponds to the same extension requirements. We conducted the text and book review. The following is to conduct a clean distribution audit using the test module.

<a id="2026-11-29--両sdkで共通提案要求を組み立てる"></a>
## 2026-11-29 — The two SDKs have joint proposals.

TypeScript and Python generated common proposal requests from negotiated objects and operations, adding an API to test four fields on the recipient side. Keeping the operational unique JSON in the original byte and refusing unconventional operations, objects disconformity, excess size, additional keys, repeated keys. TypeScript builds and 14 tests, and 12 Python tests passed. The requirements generated by both SDKs were completely consistent, and the independent Windows VST3 returned the proposal for unregistered extensions. Product-indicated processing and operation-indicated input verification is placed on the call side.

<a id="2026-11-29--sdkの公開面と配布検証から製品依存を除去"></a>
## 2026-11-29 — Remove product dependency from the public side and distribution verification of SDK

I have looked at the public side of TypeScript, Python, C++ and Rust. No public function with the Studio name or core implementation that fixed the Studio name space was confirmed. The multi-purpose Production Extension API was ⁇ ined so that the calling side would specify any name space and version. From the API reference and shared test, the Studio-indicated name space was removed and the verification of SDK-adaptive tables was translated into real product-free distribution audits. Product audits are kept as any integrated record. It has passed 13 isolated TypeScript, 11 Python, product binary-free distribution records and existing any product distribution records.

In the C++ trial of common proposals transfer, each proposal retained an existing IID. Build independent Windows test tools and obtained traditional velocity proposals with the same common IID and unregistered test extension operations and confirmed the refusal of non-response operations. The CLI test for isolated distribution was passed. The interoperability of common transportation by real products is not verified.

<a id="2026-11-29--汎用sdkの開発方針と拡張交渉を確認"></a>
## 2026-11-29 — Confirm the development policy and expansion negotiations of the SDK

AGENTS.md and the development plan reflected SDK’s target use priorities, Studio derived polypropylene operations priorities, product-indicated processing separation, and initial release conditions. Current proposal testing, limited editing and storage are separated from the product selection algorithm, and dependence on Windows modules and default pre-set is in any distribution test. The existing proposed routes for VST3 were listed in the draft policy to add common transportation to use operational IIDs. Not registered operations to the Core, and inter-compatible extension operations, mandatory functions, and operations provided by only one side were combined in a common vector. It has passed 13 TypeScript and 11 Python. Next, the common transfer will be tested while ⁇ ining existing operations, and the entire standard SDK implementation will also be parallel.

<a id="2026-11-29--studio本体で外部sdk作成の候補を開く"></a>
## 2026-11-29 — Open a candidate for external SDK creation in the Studio Console

Windows Studio (SHA-256) `be74c79e3c4f655c8206dcc79170a09c0dcb37483e0def933b3145f3e6337b2d`In the isolated SDK generating single 6.0 candidates and candidates OSTFP, SDK changed the turn name to candidates OSTFP opening the start test passed. Change after candidate ZIP (SHA-256 `29f7c9b722853c030e39198424cb33e56c7735ec17e0aba6205dd7240ce490c7`2) has kept two assets and one history, and the previous after-bits opened in Studio matched. The fixed 5.4 timeline exam was also passed. The editing of the candidate by the Studio console is not verified.

<a id="2026-11-29--studio実製品3種を同じ配布監査で検証"></a>
## 2026-11-29 — Studio verifies three real products with the same distribution audit.

In the first review, the parallel building updated the Studio-made Note Split and detected and stopped the incompatibility of the input hash. Fix the binary on the out-of-distribution work folder and clean. `f1da73fa06e4c06fe2461918ae0e55c22b456084` and performed again.`sdk-distribution-I3XtxU` In Scale Editor's status recovery, Velocity Shaper's foreign language travel, Note Split's storage, re-read, competition and endowment, 15 public schemes and distribution were matched by separate commands. In SDK’s response range, we also recorded the hash of real product 3 modules. The existing review read-up test from the Studio side and the single core and OSTFP 1.4 disk travel test from the Note Split were also passed. The candidate editing storage of the Studio console and third-party DAW's interconnection have not been verified.

<a id="2026-11-29--studio製note-splitの提案を確定再読込undo"></a>
## 2026-11-29 — Confirm and re-read the proposal for Studio-made Notes Split.

Distribution to CLI Audit. `OSTF_STUDIO_NOTE_SPLIT_MODULE` I added it. The independent flow of Windows used 2 notes and 4 pronunciations of the actual product, and saved 5.4 and 6.0 candidate OSTFPs in a isolated TypeScript and Python SDK to re-read each other. Candidate's Score byte, note's location and velocity, out-of-selection notes, rejected the old choice and competition in SQLite to maintain a different project, and confirmed the complete consistency of the former ZIP in the Undo re-connection after. Travel through the Studio and third party DAW is not verified. Next, we will summarize the test of the actual product 3 modules into a clean distribution review.

<a id="2026-11-29--note-splitterの確定競合undoを独立ホストで検証"></a>
## 2026-11-29 — Note Splitter Confirm, Competition and Endo Verified by Independent Host

The test VST3 distribution proposals obtained from public IID were checked for the selection time modification and host booking ID. In the existing SQLite checkpoint API, the candidate OSTFP was conditionally saved and refused to reuse competition and old options based on the same modification. Maintain the name space of different projects, closed and reopened SQLite after Undo to verify full consistency with the original ZIP. Product DAW and Studio console’s Under-Save routes are not verified.

Studio-made Note Split Windows Module (SHA-256) `9530fdfe4e641b62ecec5c7be6857edcd66fa45eb03223f7828ea694eb59dabd`It was discovered in an independent field. Two notes of the public proposal; each of the four pronunciations passed a separate SDK test for both languages. Next, this product proposal also passes the candidate OSTFP confirmation, re-read and Undo test.

<a id="2026-11-29--公開vst3のnote-splitter提案をostfpに保存"></a>
## 2026-11-29 — Save the Public VST3 Note Splitter Proposal to OSTFP

Independent Windows Prolov has saved the split proposals obtained in public IID from the test VST3 to the 5.4 and 6.0 OSTFP candidates with a isolated TypeScript and Python SDK. The full byte of the Score matched in mutual re-coding, after division not ID, time and velocity, not of empty proposal and not of optional content, and the candidate OSTFP plug-in status. The following is the confirmation of the public proposal and the pathway to connect the host’s revision and Undo, and the verification in the actual product modules.

<a id="2026-11-29--note-splitterの公開vst3試作iid"></a>
## 2026-11-29 — Note Splitter VST3 Test IID

In the studio, the Note Division Proposal Test by SDK has begun to be used. `split-notes` We added public VST3 test IID. Implemented the public interface of C++ and host Helper, and built a Windows Test VST3 and independent flow. Normal VST3 classes were excluded, and the proposals obtained from the test tool matched the common vector in the existing parter of the isolated TypeScript and Python SDK. The adoption to the actual product and the editing confirmation and storage journey by proposals obtained from public IID have not been verified.

<a id="2026-11-29--lf版規範文書を含む配布監査完走"></a>
## 2026-11-29 — Distribution audit, including LF version standard documents, is completed.

Windows x64 Node.js 22.13.1 and Python 3.11.9 `7baff02fd942b84adc5520a5c1b823915ba812f0` The distribution audit was re-examined.`sdk-distribution-2GGbqT` The npm, wheel, CLI, SQLite, Render scheme verification passed and joined the publicly candidate scheme 15 and standard source 6 files. The standard source packed was completely in line with the Git blob of the generator commit. The OSTF Tools used in this run is the test input.

<a id="2026-11-29--規範文書付き配布監査と改行の再現性"></a>
## 2026-11-29 — Regular documentation with distribution audits and revisionability.

is clean. `6a2a6ab433fd6bdce2c9680786113c8264127a3d` Windows x64 uses Node.js 24.19.0 and Python 3.13.9. `sdk-distribution-TeARVU` The audit is completed. The actual product Scale Editor setup recovery, Velocity Shaper's foreign language travel, publicly compiled 15 schemes, and the hashing of the same-packed standard source passed. He then solved the difference that arose from the work tree's CRLF and made it possible to distribute the standard source in LF. The six files that were reproduced were fully compatible with the same file of the commit, and 15 schemes were able to compile. Re-examination of the distribution form and other environments outside Windows is not performed.

<a id="2026-11-29--公開候補の規範文書を配布目録に束縛"></a>
## 2026-11-29 — The public candidate's standard documents are bound to the distribution list.

In Catalog Version 2, the candidate standard 4 documents, transition records, and CC0 licenses were recorded in the original relative path, making it possible to match the length and SHA-256 . 15 Scheme offline compilation, verification of the old catalogue, removal from the list of candidate documents and the refusal to modify the same length. Next, we will re-execute the distribution audit with a new catalogue and continue to verify the necessary document form for official release.

<a id="2026-11-29--公開候補目録に版結合と継承元zipを固定"></a>
## 2026-11-29 — Public list of candidates fixed the edition bond and hereditary ZIP.

The list of public layouts included a core, Manifest, Score combination and a fixed 5.4 ZIP version and length SHA-256 in the list. The identification of all 16 members that were reproduced was reviewed and matched with JVPL03, and 15 schemes were able to compile offline. Controversy entries, which changed the catalogue version, the score version link, and the successor ZIP hash each were rejected. We also checked the old records. The following is the candidate material that can track the version of the standard document and the distribution verification outside of Windows.

<a id="2026-11-29--公開配置コンパイル込みの低バージョン配布監査"></a>
## 2026-11-29 — Public layout compilation low version distribution audit

Windows x64 Node.js 22.13.1 and Python 3.11.9, Clean `cd696ceebc773ad7d8ce96bc683c0132bb35a7c2` The distribution audit was re-examined.`sdk-distribution-JVPL03` After the npm, wheel, CLI, SQLite, Render and candidate conformity test, the public layout CLI ⁇  a compilation of 15 schemes. In another command, the distribution log scheme identification information was re-connected. The development charter added reference orders to the candidate version, the priority of the standards, the transition book and the scope of verification. Next, the candidate version and standard text will be fixed into the distribution directory and continue the distribution verification outside of Windows.

<a id="2026-11-29--nodejs-22で公開配置の単独コンパイルを確実に実行"></a>
## 2026-11-29 — Node.js 22 is a public layout for a single compilation.

The Node.js 22.13.1 `import.meta.main` Due to the undefined, the public layout of the previous audit CLI was completed without carrying out the compilation alone. The entry point assessment was modified and the distribution audit confirmed that CLI ⁇  the number of compilations. The previous time. `Xfoc5I` The public layout was compiled offline from Node.js 22.13.1 and 24.19.0 in the CLI after modification, confirming 15 schemes in both. Node.js 22.13.1 also confirmed failure due to a lack of argument.

<a id="2026-11-29--nodejs-22とpython-311で配布監査完走"></a>
## 2026-11-29 — Node.js 22 and Python 3.11 are available.

is clean. `bf737d5220d30da5c7d584f70be34ed566f9e433` From that, Windows x64's Node.js 22.13.1 and Python 3.11.9 rebuild the npm and wheel, isolated CLI, OSTF Tools Test Input, SQLite, Render, Design and Candidate Scheme review was completed.`sdk-distribution-Xfoc5I` We have shared the hash and logs. 48 Python tests using the new wheel and the unicode 15.0 official NFC and NFD standardized vector 19.074 lines were also passed. This distribution audit does not carry out native VST3. The following is the verification of distribution outside of Windows and the confirmation of the standard text and identificator of the official version.

<a id="2026-11-29--python-311でunicode-15のzipパスを検査"></a>
## 2026-11-29 — Test the ZIP Pass of Unicode 15 in Python 3.11

The re-audit was stopped after passing the Render Project, and Python 3.11 had Unicode 14 because it was not ASCII in the draft scheme audit. It supplemented the 10 characters combination class added in Unicode 15 and ⁇ ined the collision ratio of UTF-8 flag, NFC and small characters. One return test was conducted with Python 3.11.9 and matched with the standardization and comparison key of Python 3.13.9 with 3,004 entries. Next, make the wheel after the correction and run the entire distribution audit again.

<a id="2026-11-29--配布監査のrender試験からソースローダー依存を除去"></a>
## 2026-11-29 — Remove the source loader dependency from the Render test of the distribution audit

Node.js 22.13.1 and Python 3.11.9 rebuild the npm wheel, and CLI, tool editing, and SQLite work passed. As the Render test launched and stopped the source loader for Node.js 24, the distribution audits modified it to download directly the isolated JavaScript installed. The Render subject test passed at the same runtime. Next, the entire distribution audit will be re-executed with a clean committee.

<a id="2026-11-29--windows-x64で最低版に近い配布実行を検証"></a>
## 2026-11-29 — Check the distribution running near the lowest version in Windows x64

The combination of Node.js 22.13.1 and Python 3.11.9 also completed the CLI test in both languages. The speed editing and the re-read of the Note Splitter.

The official Node.js has received 22.0.0 and 22.13.1 in line with the distributed SHA-256 and the integrated distribution of Python 3.11.9 has also been launched. Using the existing audit isolation npm, we completed the Validator Converter, candidate reference diagnosis, storage, transfer and recovery CLI test at Node.js 22.0.0. By installing the existing wheel offline to Python 3.11.9, checkpoint exchange with Node.js 22.13.1 passed a full consistent re-sending, SQLite transfer, competition, and backup response loss recovery. The exam used the existing distribution. There will remain rebuild and distribution tests in each environment.

<a id="2026-11-29--ランタイム条件とsqliteの追加実測"></a>
## 2026-11-29 — Runtime Conditions and Additional Testing of SQLite

In the compliance scan testing, both SDK versions and runtime conditions were matched with npm and Python package definitions. Node.js 22 adds the conditions for using the SQLite adapter in a standard boot to the API reference. The Node.js 24.22.3 and Python 3.13.9 re-execute the checkpoint test of existing isolated distribution and passed the full consistency re-sending, SQLite transfer, competition, and reserve response loss recovery. Node.js 22 and Python 3.11 are still being tested.

<a id="2026-11-29--sdk対応範囲と配布監査を直接照合"></a>
## 2026-11-29 — SDK support range and distribution audit directly.

Results to the verifier. `--scope sdk/SCOPE.json` I added it. The existing `sdk-distribution-OJG6jU` In contrast, the recorded source committees, runtime, candidate public schemes and Studio real products test evidence were accompanied. In the counter-examination, the runtime, the candidate Manifest version, and the source committees each rejected the disagreement. Next, the verified combination will be put down into the official version of the response environment and operating range.

<a id="2026-11-29--sdkの機械可読な対応範囲を候補版に照合"></a>
## 2026-11-29 — SDK’s machine readable response range to the candidate version.

`sdk/SCOPE.json` Windows x64 build-isolation install performance, verified runtime, Core 6.0.0 and Manifest 2.0.0 version combination, candidate verified target operations recorded. In compliance checking, the recorded candidate edition is transferred to the notebook and the version of TypeScript SDK is matched with the package definition. The release of formal standards, SDK responsibility declarations, and other environments will continue to be verified individually.

<a id="2026-11-29--実製品を含む配布一式の監査"></a>
## 2026-11-29 — Distribution of real products.

`07fa1f02f57e9d8cfd59c7a84dc422766d3949ca` Clean work tree. `sdk-distribution-OJG6jU` The audit is completed. Scale Editor's undefault settings recovery and Velocity Shaper's candidate OSTFP reciprocal re-readings passed by isolated npm wheel. In a separate command, CLI logs, distribution items, design and candidate schemes, candidate test logs and ID information for entries for Studio were combined. In the contrast test of synthetic data, the same length of log changes and the lack of real product records were rejected. The following is the official version of the standard text, the version identificator and SDK's action that indicates responsibility, match with confirmed evidence.

<a id="2026-11-29--配布cliログとネイティブ試験入力の識別"></a>
## 2026-11-29 — Distribution CLI logs and identifying native test entries

The distribution audit was installed and saved the CLI logs and their hash. If you do any test of VST3, the Prove Test Module/Real Product Module’s length and the hash must be matched before the execution. The results verifier responds to the role of the log and specified test input. Check the Node and existing. `sdk-distribution-jB3RIO` The verification passed. The following is to combine the actual product log and identification information with the new audit results.

<a id="2026-11-29--実製品の非既定設定を復元"></a>
## 2026-11-29 — Restore the unprecedented setup of the actual product.

In the Studio Scale Editor test for Windows Synth, we changed the window width of the obtained default component status from 1120 to 1320. The actual product accepted the setting and re-output status to the OSTFP and re-applicated the candidate OSTFP from the separate process that re-readed. The re-acquired settings matched the original storage byte and the public proposal for the code also matched. Controller status, other settings, and product DAW configuration recovery are not verified.

<a id="2026-11-29--scale-editorの実製品コンポーネント状態を再適用"></a>
## 2026-11-29 — Reapply the actual product component status in Scale Editor

Windows verification process. `--capture-state` I added it. The designated class. `IComponent::getState` Acquired up to 65,536 bytes and used the default status acquired from the Studio Scale Editor for the 5.4 and 6.0 candidate OSTFP asset binding. The candidate re-read from the OSTFP to the same class of different processes. `setState` After submitting, the public proposal to the same code was accepted. In both languages, SDKs also confirmed the consistency of Score and Production documents and status asset. Other settings other than the default, controller side status and product DAW recovery are not verified. Next, we will check the restore of the setup that can be distinguished from the default value.

<a id="2026-11-29--scale-editor構成を伴うostfpの編集保存"></a>
## 2026-11-29 — Save OSTFP with Scale Editor configuration

The actual product proposals obtained by the known IID of Windows Synth Scale Editor were confirmed in both languages isolated SDK to the 5.4 and 6.0 OSTFP candidates with Production Session. After re-reading, the score, production documentation, binding state byte matched, tool and sound source order, bipass, unavailable time policy, competition refusal and endowed. The state of the composition used untransparent byte lines for maintenance testing. Next, in the state obtained from the actual product, each verifies the public proposals for setup restoration and after restoration to different instances.

<a id="2026-11-29--実製品scale提案を両言語の隔離sdkで比較"></a>
## 2026-11-29 — Comparing Scale proposals with both languages isolated SDK

Installed CLI extended any Studio product test. The same Scale proposals obtained from the actual product are determined by isolated TypeScript and Python for fixed 5.4 and 6.0 candidate OSTFP each. Both SDKs re-coded scores matched by byte units, refused competition and confirmed that they would fully restore the original ZIP in Undo. The results are ahead. `sdk-distribution-jB3RIO` I reused it. Next is the candidate OSTFP, which includes the Production Session configuration in Scale Editor, matching both the established Score and tool settings. Studio `467a6cc064dca7b0689eb607cf27f28e86b9e7f9` So the 6.0 candidates use the read-specific resume display, so the Studio and third-party DAW's editing storage and re-read real product test requires a matching building.

<a id="2026-11-29--配布一式の再検証とstudio製scale-editorの公開契約"></a>
## 2026-11-29 — Distributed one-form re-check and Studio Scale Editor public contract

`3b02c192b2e4a087a66a5828381ad76022abfd74` In the clean work tree, we used TypeScript 5.9.3 and Python 3.13.9 to re-check the isolated npm wheel. The first time the installed CLI project was over 180 seconds, and the re-examination successfully changed the subproject top limit to 600 seconds.`sdk-distribution-jB3RIO/verification.json` And the distribution material, schemes, candidate logs, and the identification information for the exam entries for Studio. Fixed 0.7 checkpoint foreign language exchange, SQLite transfer, competition and response loss recovery were also re-confirmed.

In a separate run using the same isolated distribution, the Studio Scale Editor’s Windows Synth version with public IID was discovered at the minimum host and the suggestions for host-created code were confirmed in TypeScript SDK. 5.4 and 6.0 candidates confirmed the single score and OSTFP re-downloaded score's byte consistency, the old editing refusal, and the original ZIP recovery by Undo. The Studio. `tools/check_scale_sdk.py` But the same product module was tested with the Python reference host and the proposal, confirmation, re-read and original restoration of Core 5.4/OSTFP 1.4 passed. The product module SHA-256 `79db8c4e6827157423d0dc18a5fb16ff7803ec2759897e18f48bfd3d3dcf85e3`and Studio app and third-party DAW's mutual reserve and tool configuration recovery on the candidate are not verified. Next, the same product proposal is confirmed and compared with the candidate OSTFP in the isolated distribution of Python.

<a id="2026-11-29--distributed-sessionのホスト適合条件を明文化"></a>
## 2026-11-29 — Distributed Session Hosting Conditions

In this article of conformity, independent history, continuation, certification, clock and delivery are divided and the authorization ID and clock anchor that is transferred from the host and the actual synchronization and certification verification conditions are listed. Added reopen and re-send to the API reference if the storage results are unknown. The 19 series of compliance records and fixed 89 members have passed the test. The execution code has not changed. The following is to meet the rest conditions of product limit and the standard and distribution SDK issuing conditions.

<a id="2026-11-29--sqlite保存応答喪失後の固定07復旧"></a>
## 2026-11-29 — SQLite saved back 0.7 fixed after loss of response

Simulating the situation of loss of stored response and immediate re-coding immediately after the event entry into SQLite in both TypeScript and Python distribution, SDK `unknown` I confirmed to return it. Opening the DB on the other SDK and re-sending the same event, it was treated as re-sending to maintain the fixed state of the Modification 2 and the common vector byte line. The subject distribution examination unit and book review passed. Restoration within the product and forced stops of the OS and power disruptions have not been verified.

<a id="2026-11-29--sqliteチェックポイントの異言語プロセス間競合"></a>
## 2026-11-29 — Competition between SQLite checkpoints trans-language processes

The isolated distribution of TypeScript and Python SDK connected from a separate process to the same SQLite DB and both competed with the same storage candidate after reading Modification 1. Only one team succeeded, and the opponent returned the competition. The final modification was 2 and the storage byte matched the confirmed record. The subject examination included in the distribution audit was conducted again. Product hosts, recovery in the event of disorders, clock synchronization, communication delivery are subject to another verification.

<a id="2026-11-29--配布sdk間でsqliteの固定07チェックポイントを再開"></a>
## 2026-11-29 — Restart the fixed 0.7 checkpoint of SQLite between the distributed SDK

Isolated distribution TypeScript SDK is ready to SQLite DB and saved the fixed 0.7 state, closed the connection and opened the same DB in Python SDK and confirmed the event. Re-opened with TypeScript and confirmed full consistency with the common vector, refusal to update by old storage modifications, re-sending modifications and maintenance of the byte lines. The distribution audits were conducted by the subject examination unit and conformity book check. This time it was used for a sequential connection to the same local DB, with product host, certification, synchronized clock, network delivery and simultaneous access resistance not verified.

<a id="2026-11-29--固定07チェックポイントの配布sdk間交換"></a>
## 2026-11-29 — Fixed 0.7 checkpoint distribution SDK exchange

In both isolated installed SDKs, read the preparation check points saved to each other and established the same fixed 0.7 event. The prepared record of 1,748 bytes and the confirmation of 2,312 bytes both matched the common vector and confirmed that Python’s confirmed record was re-read and re-send in TypeScript and no additional writing. The examination was included in the distribution audit. Additional examination units and book checks have been carried out, and the entire distribution audit after the addition has not been carried out again. The following is to match the real host storage pathway and the corresponding range of clock and communication.

<a id="2026-11-29--固定07の独立履歴と共通チェックポイントを検証"></a>
## 2026-11-29 — Verify a fixed 0.7 independent history and common checkpoint.

With a separate distribution TypeScript and Python SDK, fixed 0.7 ready-made documents and 4 events were entered into the independent history API. The same stop status, modification 4 and final Visit were introduced, the same byte re-send was not accepted and the history broken in order was refused. Complete work of the received event and prepared documents. In addition to the draft scheme audit, each of the two SDKs conducted one source test for the conservation of common checkpoints and the refusal to damage. Next is the test to exchange the stored checkpoints directly between the distributed SDKs.

<a id="2026-11-29--固定distributed-session-07のイベント保全"></a>
## 2026-11-29 — Fixed Distributed Session 0.7

Four types of start-to-distribution changes, visitor changes and stops re-published to fixed 0.7 were recorded in each 5.4 distribution test ZIP. The design scheme audition of TypeScript and Python SDK, all four types of pre-tested `draft-companion-unsupported` Returning, we confirmed that the review extract retains the full byte of the event document and each ZIP. The recorded and stored history and the state transition are beyond this scope of verification. The following is the distribution range and fixed version of the independent life cycle test in the conformity book.

<a id="2026-11-29--固定distributed-session-07の変換拒否と原本保全"></a>
## 2026-11-29 — Fixed Distributed Session 0.7 Conversion Refusal and Original Conservation

The fixed 0.7 prepared document, clearly projected to 5.4 from the candidate, was tested with a isolated TypeScript and Python SDK. 5.4 The Silent Transition to the Project. `draft-companion-unsupported` And returning the document pass, Writer refuses to convert. The review extract retained the full byte of the document and ZIP original, and refused to indicate that the upper limit is below one byte. The entire schema audition passed. The following is to check the routes and response range to separate the fixed 0.7 running event series.

<a id="2026-11-29--役割別の変換診断と配布試験を対応付け"></a>
## 2026-11-29 — To respond to a different conversion diagnosis and distribution test.

The corresponding book. `companionDiagnosticEvidence` The diagnosis was confirmed with a pre-test from fixed 5.4 and reverse projection from the candidate to 5.4. It re-executed the Candidate Scheme Audit with the isolated installed TypeScript and Python SDK, and verified the reasons and membership passes to prevent the re-projection of Generation, Reproducibility and Prepared Session. Unreasonable diagnosis from fixed 0.7 documents to the draft remains a role-specific distribution test. Next is fixed 0.7 conversion refusal and history preservation confirmation.

<a id="2026-11-29--付属文書の変換診断とrust証拠診断の整合"></a>
## 2026-11-29 — Combination of Conversion Diagnosis and Rust evidence diagnosis

In the transition contract, the role of other conversion obstacles and Writer's diagnosis were listed. Rust's candidate Package Evidence distinguishes the objective disagreement between structural fraud and real Manifest, and the latter `SDK.STALE_ARTIFACT` to do it. Windows Rust 1.85.1 has passed a shared integration test of 18 units, including valid and old evidence objects. TypeScript and Python conversion APIs have not changed. The following is to link the evidence of the distribution examination that corresponds to the version and diagnostic table.

<a id="2026-11-29--60候補のアクティブ付属文書を継承規則に対応付け"></a>
## 2026-11-29 — 6.0 Active Annex documents of the candidate to comply with heritage rules

It listed the six roles of the Manifest individually, and set up the conditions for fixed 5.4 series and version, candidate family version, re-binding and history. Compatibility Book Tool combines the roles and versions of the table with the transfer book. 19 series, fixed 89 members, draft band 19 files and 65 files between references test passed. Since the SDK code and scheme values have not changed, the distribution test refer to existing evidence. The following is the response table for different conversion failures and diagnosis.

<a id="2026-11-29--60候補の規範適用順を明文化"></a>
## 2026-11-29 — 6.0 Candidate's Rules of Application

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` In the edition link, the procedure to choose the standard, fixed 5.4 and candidate differences priority relations, withdrawn draft differences, structure and meaning matching, re-binding when converting, candidate URL and matching dependency treatment were added. D6-106 was updated to the adoption decision for development. The 19 series and fixed 89 members of the Compatibility Book test and differentiation test were passed. The SDK test is not re-examined due to the modification of the document. The following is the active version of each attached document and the heritage terms in a table.

<a id="2026-11-29--typescriptpythonの隔離配布監査を再実行"></a>
## 2026-11-29 — Re-execute TypeScript and Python isolated distribution audits

is clean. `cab2ce2` I used Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 and setuptools 77.0.3 Local npm wheel production and isolation installation, both SDK's CLI, OSTF Tools' JSON fiction, transition and restoration, draft 18 and candidate 15 schemes, public scheduled layout, Studio receipt checkers passed. The audit record. `artifacts/sdk-distribution-dkUdZW/verification.json`and Travel with product version Studio and third party DAW is not included in this re-execution. The following is to determine the adoption of this standard and the formally declared operations other scope of verification.

<a id="2026-11-29--候補スキーマ再監査とrust適合性台帳"></a>
## 2026-11-29 — Candidate scheme review and Rust compliance book

Played 15 schemes and public scheduled layout 16 files, and performed a difference from fixed 5.4 in Node 24.19.0 and local AJV 2020, public scheduled ID and reference, and tested TypeScript candidate Reader. Python launching is not available, and this candidate review does not implement Python routes. In Rust 1.85.1, 18 units and 10 all-integrated passed, adding the location of the target operations and tests to the conformity book. Next, re-checking the distribution pathways including Python and updating the standard adoption and target operations remaining conditions.

<a id="2026-11-29--rust-sdkの調性読取とリリース条件再点検"></a>
## 2026-11-29 — Rust SDK's compatibility read and release conditions check again

Fixed 5.4 Core `key`and`keyChange` According to the definition, the initial harmony and harmony changes, the writing of the main sound, the unregistered mode name, the differentiation between unregistered and unindicated. Windows Rust 1.85.1 has passed a single integration of 18 ZIPs and one TypeScript generator candidate. Confirmed the remaining conditions of public policy and recorded the need for official identification and regulation confirmation of this text, the conformity of the response declaration as a whole, and the distribution verification for each subject environment. The following update is the validation of the suitability book and the candidate scheme.

<a id="2026-11-29--rust-sdkのspecial-tracks-id衝突とボーカル値域"></a>
## 2026-11-29 — Rust SDK's Special Tracks ID collision and vocal value range

In line with Python SDK’s Special Tracks Reference Test, we will test the harmony, MIDI, History, Take Group and other non-projected statements and the collision of Special Tracks ID. Test the vocal curve by matching the units and parameters, the limit values and the normalization values range, and the strength of the Technique Breath Event. Windows Rust 1.85.1 has passed a single 17 ZIPs and one TypeScript generator candidate integration. Next remaining Core reference verification and re-check of release conditions.

<a id="2026-11-29--rust-sdkのspecial-tracksとchorusメンバー照合"></a>
## 2026-11-29 — Rust SDK’s Special Tracks and Horus Members

Fixed 5.4 `ostf-special-tracks-1.0.schema.json` Following the Special Tracks chapter, we return the summary of Lyrics, Vocal, Horus in declaration order. Lyrics Documents and Voice Properties, Core Track that responds to Voice, the same Voice's Vocal Declaration Repeat, and the Horus Members check that the same Profile's Vocal Declaration is referred to. Windows Rust 1.85.1 passes a single 17 ZIPs and one TypeScript generator candidate integration. ID collision with the unprojected core area, all scheme items, vocal values are the next project.

<a id="2026-11-29--rust-sdkのボーカルイベント時刻とカーブ範囲"></a>
## 2026-11-29 — Rust SDK's vocal event time and curve range

In accordance with the vocal time rule of the fixed 5.4 full-range manual, the same Voice, Clip and StartTick phoneme event refuses to repeat the non-defined mixture of order and order values. The event's absolute start, clip end, the increased single score of the curve point, and the Pitch Curve point's target Note gate (half-open interval) are connected. Windows Rust 1.85.1 has passed 17 single and one candidate ZIP integration. The following is the Horus member reference and vocal parameters meaning limitation.

<a id="2026-11-29--rust-sdkのボーカルカーブとイベント参照"></a>
## 2026-11-29 — Rust SDK's vocal curves and events

Following the fixed 5.4 core scheme and the vocal ownership rules of the full-range manual, the Voice Repeat in the Clip, the ID of the curve and event, the explicit reference to the Voice owned Note, the Pitch Curve pitch note, and the phoneme Event lyrics document. TypeScript generating candidates added Pitch Curve and Phoneme Event to ZIP. Windows Rust 1.85.1 has passed 16 single and one integrated. The following is the phoneme event order of the same tick, the curve range, and the Horus members.

<a id="2026-11-29--rust-sdkのvocal-performance所有参照と歌詞付き候補zip"></a>
## 2026-11-29 — Rust SDK's Vocal Performance ownership references and lyrics with candidate ZIP

Fixed 5.4 `vocalPerformance` According to the definition, the Performance Voice belongs to the Track of the clip and it is checked that the clear Note list contains only the Notes of the same clip and all the Local Alignment of the same Voice. He generated and read candidate ZIPs, including lyrics, Voice, Alignment, and Vocal Performance, with TypeScript SDK and Rust. Windows Rust 1.85.1 has passed 15 units and one integration. The following is a reference to the Vocal Carb Event and the membership of the Choras.

<a id="2026-11-29--rust-sdkの歌詞内部とvoiceの参照検査"></a>
## 2026-11-29 — Rust SDK Lyrics Internal and Voice Reference Testing

Fixed 5.4 `lyricPhrase`、`lyricUnit`、`lyricAlignment`、`lyricVoice` According to the definition, reference in lyrics, link to Notes Track, text document in the Alignment that specified Voice and track. A Voice Signed Alignment confirms its existence. Windows Rust 1.85.1 has passed 15 single and one candidate ZIP return test. The positive exam of the lyrics link was confirmed in a single test. The following is a reference to the candidate ZIP, Vocal Performance and the test of the unrespondered core areas.

<a id="2026-11-29--rust-sdkの主歌詞文書参照と歌詞素材id"></a>
## 2026-11-29 — Rust SDK's main lyrics Document Reference and lyrics Asset ID

Fixed 5.4 `schema/ostf-5.4.0.schema.json` And with Python SDK’s Song reference,`primaryLyricDocumentId` Check the lyrics document and return to the summary. Add the document, phrase, unit, allegnment, voice and asset declaration ID to the existing Core summary ID index. Windows Rust 1.85.1 has passed a single 15 ZIPs and one TypeScript generator candidate integration. The following is to solve the link and references to the Note Track within lyrics.

<a id="2026-11-29--rust-sdkのscore主要idとメロディートラック参照"></a>
## 2026-11-29 — Rust SDK’s Score Main ID and Melody Track

In line with the fixed 5.4 Core ID rules and Python SDK's Song Reference Test, it refuses the ID collision between Track, Clip, Note, Sound Slot and Section. The main melody and melody list Track match, the list replications, the main melody list members are also checked and returned as a summary. Windows Rust 1.85.1 passes a single 15 ZIPs and one TypeScript generator candidate integration. The following is to check the lyrics document references and other Core ID areas that are not included in the summary.

<a id="2026-11-29--rust-sdkのクリップ表示とノートid照合"></a>
## 2026-11-29 — Rust SDK’s clip display and note ID

In the Score Summary, it returns any display name and validity of the clip. Fixed 5.4 `docs/COMPLETE_MANUAL.md` In accordance with the rules of the Core ID, the clip ID and note ID of the subject to read are matched each in the whole Score. Windows Rust 1.85.1 has passed a single 15 ZIPs and one TypeScript generator candidate integration. The entire document, including other types of IDs, is tested as follows.

<a id="2026-11-29--rust-sdkのscoreノート概要"></a>
## 2026-11-29 — Rust SDK’s Score Note

5.4 and 6.0 scores are based on the note’s clip relative position, absolute position, length, pitch or sound slot, velocity, and validity. Notes before the clip start also treat if the absolute position is not negative. Sound Slot declaration indexed and unresolved note reference returns the diagnosis. Windows Rust 1.85.1 has passed 15 single tests and one integrated ZIP test for TypeScript generating candidates. The following is the display name and validity of the clip, and the note ID’s meaning check. Notes editing and the overall score compliance verification are different.

<a id="2026-11-29--rust-sdkのscore概要に拍子とsectionを追加"></a>
## 2026-11-29 — Add time signature and Section to the Rust SDK’s Score Review

Combined with the corresponding item of the C++ reference summary, you get time signature column, shooting group, section, any song length and bar original point. Check time signature’s time, division and group total and section ID and area. Windows Rust 1.85.1 has passed 15 single tests and one integrated ZIP test for TypeScript generating candidates. The following is the reading of individual notes and sound slot references.

<a id="2026-11-29--rust-sdkの参照用score概要"></a>
## 2026-11-29 — Rust SDK Reference Score Summary

See the Studio Co-operative C++ Reference Summary and get from 5.4 and 6.0 candidates' single Score and certified OSTFP titles, PPQ, tempo column, track, clip area, and note numbers. The candidate ZIP routes also match the Manifest and Score versions. Windows Rust 1.85.1 has passed 15 single tests and one integrated ZIP test for TypeScript generating candidates. Time signature, Section, note content and reference integrity testing are the following work.

<a id="2026-11-29--rust-sdkのprepared-session演奏位置api"></a>
## 2026-11-29 — Rust SDK Prepared Session Playing Location API

Python SDK’s Prepared Session verification results, returning the verified Visit to play order `candidate_prepared_route` I added it. Returns each Visit's starting source, accumulated play stick, length and standard snapshot to the sequence position of Visit. Windows Rust 1.85.1 has passed a single 14 ZIP integration test with different source and play order. Next, we will review the Rust’s Score Reading and Meaning Verification Response Table and expand its range according to the Priorities of Studio Use.

<a id="2026-11-29--rust-sdkのprepared-session有限演奏プラン検証"></a>
## 2026-11-29 — Rust SDK Prepared Session Limited Play Plan

The Python SDK `_ordered_finite_visits` and `_visit_source_ranges` Refer to Visit ID and consecutive ordinal, explanatory zone or section reference, visit area repeat, accumulated play tacks upper boundaries. Section is indexed once when necessary. Windows Rust 1.85.1 has passed a single integration of 14 ZIPs and one TypeScript SDK generator candidate. Section routes and exceeding the upper limit were confirmed individually. The open API of the play location and the whole score will be validated.

<a id="2026-11-29--rust-sdkのprepared-session参加者とトラック割当"></a>
## 2026-11-29 — Rust SDK’s Prepared Session Participants and track allocations

The Prepared Session candidate’s list of participants is matched with the track ID of the 5.4 inherited score. If there is a list of participants, check the presence of the session authority, the unity of the participant ID, the type of regulations, the share duplication and undefined track within the participants. Windows Rust 1.85.1 has passed 14 single and 1 ZIP integration test generated by TypeScript SDK. The integration exam included the real track percentage. The following is the limited play plan’s Visit order, area reference, and play tacks verification.

<a id="2026-11-29--typescript生成候補zipとrust-sdkの相互運用"></a>
## 2026-11-29 — TypeScript Generation Candidate ZIP and Rust SDK Interoperation

Through TypeScript SDK creation, attachment and transfer API, we generated a candidate ZIP with both Prepared Distributed Session and Generation Reproducibility Package Evidence. TypeScript candidate tested with Reader and confirmed the original ZIP in Rust, the presence of three roles, score-visit references, and evidence subject Manifest. Windows Rust 1.85.1 has passed 13 single and one interoperability tests. Participants in Rust and the meaning of the play route will remain verified.

<a id="2026-11-29--rust-sdkのpackage-evidence数値照合"></a>
## 2026-11-29 — Rust SDK Package Evidence

The candidate compares the subjects of the Manifest and Package Evidence in a structural comparison, and the numbers are rounded to the double-flowing minority points without a 10-fold value. Non-zero values that exceed the 64-bit range with a post-regular index are equal only in the case of the same number tokens. Windows Rust 1.85.1 has passed 13 units and 1 shared integration. In the ZIP integration test, Manifest’s total asset head and the small number of evidence sides matched, and the old subjects rejected as usual. The following is the Prepared Session and Package Evidence Interoperation Test with ZIP candidates for existing SDK generations.

<a id="2026-11-29--rust-sdkの候補package-evidence対象照合"></a>
## 2026-11-29 — Rust SDK’s Package Evidence Candidate

Candidates and Python. `_package_evidence.py` According to both evidence documents, except the description of the Manifest, Generation and Reproducibility. `subject` and to compare. Identification, type, version and reproductibility of the evidence. `assertion` I also check. The key order of the JSON object is ignored, but the listing of numbers requires consistency at this stage. Windows Rust 1.85.1 passed 12 units and two shared integrations, and the evidence document itself has been valid but denied the old objects. The following is the disagreement of the number matching and the evidence produced by SDK, the ZIP candidate for the Prepared Session.

<a id="2026-11-29--rust-sdkのprepared-distributed-session参照検査"></a>
## 2026-11-29 — Rust SDK Prepared Distributed Session

`spec/6.0/native-session-snapshot.draft-1.schema.json` See the candidate series and Python candidate Reader and check the Prepared Distributed Session 0.1.0's Score Complete Bite Identification, Document ID and Revision ID, Limited Play Plan and Visit unanimous reference. Windows Rust 1.85.1 has 12 single and two integrated passes. The snapshot exam is single, and the snapshot match on the ZIP candidate, the participant table and the playing path meaning verification has not been carried out. Next is the active subject of Package Evidence.

<a id="2026-11-29--rust-sdkの候補production-sessionピン検証"></a>
## 2026-11-29 — Rust SDK Candidate Production Session Pine Verification

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` Following the full job bond, the candidate's Score matched API `productionSha256` I also check. Not depending on the document order, refusing any documents that have changed the job as a reference or equal value as JSON. Windows Rust 1.85.1 has passed 11 single and 2 integrated. The existing studio. `portable-dsp.candidate.ostfp` I have a score and production pine. Prepared Distributed Session and Package Evidence.

<a id="2026-11-29--rust-sdkの候補manifest文書idとscoreピン"></a>
## 2026-11-29 — Rust SDK Candidate Manifest Document ID and ScorePin

Python candidate Reader's document description and ScorePin limitations, with the candidate Manifest's document ID form and duplication. `required` Test the type. From this article of Production Session, Expression, and Portable DSP, we added API that match the Score version, SHA-256 and the specified document ID and Revision ID. Windows Rust 1.85.1 has passed 10 single and 2 shared tests. The Expression test confirmed that asset bonds were valid, but if the Scorepin disconnected, it would refuse. The following is the add-on pin to Production, related to the Score of other attached documents, in real samples.

<a id="2026-11-29--rust-sdkの60候補manifest役割検査"></a>
## 2026-11-29 — Rust SDK's 6.0 candidate Manifest role test

`spec/6.0/DRAFT_SCHEMA_BUNDLE.md` And Python candidate Reader, when reading the OSTFP 2.0.0 bonds, active attached document 6 roles duplicates, series and versions per role, asset bonds owned documents and types are tested. Additional DSP cases are treated as arbitrary. The fixed 5.4 route is as usual. Windows Rust 1.85.1 has 10 single and 4 integrated passes. The following is the text of the candidate attached documents with the link to the score, and the Manifest document ID, etc. This verification does not include the conformity of the meaning of this article.

<a id="2026-11-29--rust-sdkのmanifest素材束縛一括照合"></a>
## 2026-11-29 — Rust SDK’s Manifest Asset

The document pass asset type and asset ID indexed bonds and shared the existing individual reference and 5.4 Reproducibility dependency reference. The new one-screen API compiles the manifest bonds of the Manifest in the same document and type and complies with the declaration of this article. Windows Rust 1.85.1 has passed nine single and four integrated (including six fixed 5.4 distribution cases). Non-binded declarations and the whole document’s meaning verification are subject to. The following is to match the Manifest meaning test required when reading the 6.0 candidate package with the existing SDK.

<a id="2026-11-29--rust-sdkの共有依存と54-expression素材束縛の検証"></a>
## 2026-11-29 — Rust SDK shared dependence and 5.4 Expression asset binding verification

Added shared fiction using fixed 5.4 Expression 1.0.0 and Reproducibility 1.0.0 asset declaration. Expression’s embedded asset acquisition, the repeated elimination and acquisition of dependent IDs shared in two branches, and the only dependent asset confirmed SHA-256 disconformity refusal. Windows Rust 1.85.1 has passed nine single and two shared fiction tests. The test package is intended for the verification of limited asset references, and the conformity verification of the entire document is not carried out. The following is the Manifest bonding one-scale and reference index improvement.

<a id="2026-11-29--rust-sdkのreproducibility依存素材の一括参照"></a>
## 2026-11-29 — Rust SDK Reproducibility Dependent Asset

Fixed 5.4 Reproducibility 1.0.0 resource dependency and OSTFP 1.4.0 asset bonds have been used to add APIs to gather and obtain the original byts of the starting point and the progressive dependency asset. The order of achievement prioritized the depth of the declaration order that was the beginning point. Windows Rust 1.85.1 passed nine single and three shared fiction tests, rejecting the linking failure and cycle. In the current project, the re-execution of real distribution examples and the meaning verification of the full textbook are not carried out. 5.4 Expression asset binding examples and dependency sharing cases are verified.

<a id="2026-11-29--rust-sdkの固定54配布例での素材参照検証"></a>
## 2026-11-29 — Rust SDK’s fixed 5.4 distribution case asset reference verification

Fixed 5.4 ZIP `examples/` In the six OSTFP originals included, the original job retention and the membership of Manifest were verified.`09-reproducibility.ostfp` Two of them,`10-generative-portable-project.ostfp` Four of the Generation Production Session and Portable DSPs were able to get the same job as the corresponding members.`03-musical-expression.ostfp` The unconnected photo returned the empty result. As this distribution example does not have a bond of Expression asset, the 5.4 Expression bond case is required separately. Nine units of Windows Rust 1.85.1 and one distribution case test with the Node in the Deflate back end passed. The following is a reference to the dependent asset.
