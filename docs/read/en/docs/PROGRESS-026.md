<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-026.md)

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

[All entries](PROGRESS.md) · 2501–2600

<a id="linuxで他のosのサイドチェインを再生する"></a>
## Replay sidechain projects from other operating systems on Linux

Reopen the OSTFP files saved by macOS and Windows in the distribution check's Linux CLAP host. Attach the verification log for both sample rates to the report.

GitHub Actions replayed the macOS and Windows OSTFP files at 44.1 and 48 kHz. All eight changes and the PCM matched in each replay. [Linux replay log](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48020390160/job/147321845126)

<a id="サイドチェイン曲線を3つのosで照合する"></a>
## Compare sidechain curves across three operating systems

Compare saved changes and output PCM at 48 kHz and 44.1 kHz in the distribution check.

PCM matched byte for byte at both rates on Linux, macOS and Windows. Reopening the Linux and macOS OSTFP files on Windows also reproduced the parameter changes and PCM. [GitHub Actions comparison](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48018063449/job/147313874188)

<a id="保存済みサイドチェインの再生証跡を持ち運ぶ"></a>
## Make saved sidechain replay evidence portable

Record the OSTFP, frame-aligned changes and output PCM, and verify them in a fresh CLAP process.

<a id="441-khzの素材配置とサイドチェイン曲線を同時に照合する"></a>
## Verify native placement with saved sidechain curves at 44.1 kHz

Interpolate a detector that starts between frames and replay it with the saved threshold and ratio through both SDKs.

<a id="pythonとtypescriptで保存済みのサイドチェイン曲線を照合する"></a>
## Verify saved sidechain curves with Python and TypeScript

Reopen the same OSTFP with both SDKs and compare native parameter values, sample-frame positions, and output from separate CLAP processes.

<a id="保存済みのサイドチェイン曲線をclapで再生する"></a>
## Replay saved sidechain curves through CLAP

Map OSTFP threshold and ratio Source Ticks to sample frames and compare the CLAP audio against direct C++.

<a id="全フレームのサイドチェイン変更を分割して照合する"></a>
## Verify full-block sidechain automation across partitions

Change threshold and ratio on every frame and compare the output of the whole eight-frame block and its 3-, 1- and 4-frame partition against the direct C++ curve.

<a id="しきい値とレシオの同時変更をフレーム単位で照合する"></a>
## Verify simultaneous threshold and ratio changes at the sample frame

Compare the two CLAP automation events at the same frame with the direct C++ compressor curve and measure processing time.

<a id="短いブロックでもサイドチェインを比較する"></a>
## Compare sidechain processing with shorter blocks

Allow the sample rate and block size to be set and compare the CLAP and C++ output at 44.1 kHz with 64-frame blocks.

<a id="clap経由とc直接呼び出しのサイドチェインを測る"></a>
## Measure CLAP and direct C++ sidechain processing

Check both outputs with the same audio and key signal, then compare per-block processing times.

<a id="python-apiのサンプルリンクを再生成する"></a>
## Regenerate the Python API example link

Relink the saved Source Tick conversion call in the mixer example and fix the API reference comparison that failed in SDK distribution CI.

<a id="単体zipからportable-dspを組み込む手順を検証する"></a>
## Verify Portable DSP integration from the standalone source ZIP

Extract the committed source ZIP, run its C++ tests, and check both the installed-library examples and the optional CLAP reference host. [Standalone build and tests](../sdk/portable-dsp/README.md#build-and-run)

<a id="準備済みportable-dsp処理のヒープ使用を実測する"></a>
## Measure heap use during prepared Portable DSP processing

Measure C++ allocations and releases inside prepared processing calls in the standalone core test. [Standalone build and tests](../sdk/portable-dsp/README.md#build-and-run)

<a id="mcpのwav照合失敗の原因を識別する"></a>
## Identify WAV verification failure reasons over MCP

Give external applications a machine-readable reason when a WAV or report fails verification. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="mcpで複数の書き出し結果を選んで照合する"></a>
## Select and verify multiple mixer exports over MCP

Let the client select a WAV and report pair by an identifier configured at startup. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="mcpから指定済みのwavと計測レポートを照合する"></a>
## Verify a selected WAV and measurement report over MCP

Use a read-only MCP tool to check the file pair selected by the operator at startup. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="外部アプリからwav照合の入出力を照会する"></a>
## Describe WAV verification inputs and results for external applications

Expose the WAV verifier's argument order and input and output JSON Schemas before opening files. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="wavと計測レポートのコピーを照合する"></a>
## Verify a copied WAV against its measurement report

Check the copied WAV and recount PCM frames inside and outside the reported ranges without opening the source project. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="pcmの計測結果をwavのバイト列に紐付ける"></a>
## Bind the PCM measurement to the WAV bytes

Record the SHA-256 and byte count before publishing the finished WAV so that a copy can be checked against the measurement report. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="経路の到達可能区間と実際のpcmを照合する"></a>
## Compare measured PCM with possible signal ranges

Merge overlapping ranges for the selected route and count exported nonzero PCM frames inside and outside those ranges. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="wavを書きながらpcmピークと無音フレームを測る"></a>
## Measure PCM peaks and silent frames during WAV export

The exported quantized PCM provides per-channel peaks, the number of frames with all channels zero and the start and end of nonzero signal. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="経路ごとにクリップの信号が届き得る区間を確認する"></a>
## Inspect possible clip contribution ranges by route

The preview combines clip placement, mutes along the route and Send enable state to report where the signal can reach the selected tap. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="試聴前にミュートとセンド無効の区間を確認する"></a>
## Inspect mute and disabled Send intervals before previewing

Track, Bus and Master mute ranges and disabled Send ranges can be inspected separately on the same frame grid as clip placement. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="事前検証でクリップの配置とwavの読み取り範囲を確認する"></a>
## Inspect clip placement and source WAV reads in preflight

Per track, the report shows where clips enter the timeline, which source WAV frames are read, the fractional frame position and intervals with no clip coverage before mixing. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="書き出す区間とミックスを事前に検証する"></a>
## Validate the selected interval and mix before exporting

Preparation matches the audition and reports planned frames and the number of initialized gain devices in JSON. It checks PCM crops and mixer routes before WAV export. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="試聴前に保存済みのミキサー経路を確認する"></a>
## Inspect saved mixer routes before previewing

The inspection reads saved destinations, Sends, gain lanes and selectable master routes as JSON. Clips and sample positions are checked at render time. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="production-sessionのミックスをライブラリなしで書き出す"></a>
## Export a Production Session mix without a shared library

When the selected paths have no devices, the preview writes a WAV with saved clip and mixer controls without loading a Portable DSP shared library. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="デバイスのないトラックをミックスに加える"></a>
## Include a device-free track in the mix

The preview uses the track’s saved clip levels, fades, fader and routing. It can mix with tracks that have devices at the source WAV rate. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="マスターでトラックの直接出力とバス出力を合わせる"></a>
## Combine track and Bus outputs at the master

Select the saved direct route to the master and mix the track’s post-fader signal with Bus outputs. The combined signal passes through the master device and fader. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="合算したバス出力にマスターの保存済みデバイスを適用する"></a>
## Apply a saved master device to the summed Bus outputs

Sum the signals reaching the master, apply the saved Portable DSP gain device, then apply master fader, stereo balance and mute. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="子バスの出力を親バスで受けて試聴する"></a>
## Preview a child Bus through its parent

The preview follows saved output routes and sums the child Bus output with the parent’s local signal. The parent device and fader process the sum before it reaches the master. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="複数のバスを一つのマスターで試聴する"></a>
## Preview multiple Buses at one master

Each Bus runs its saved device and fader, then the aligned signals are summed before applying the master controls. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="選んだバスをマスター出力で試聴する"></a>
## Preview the selected Bus at the master output

The preview follows the Bus’s saved direct output and writes a WAV with the master gain, stereo balance and mute applied. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="バスで直接出力とセンドを合算する"></a>
## Sum direct outputs and Sends at the Bus

The preview checks the saved direct output destination and combines the post-fader track signal with Sends at the same Bus input. Both routes from one track use one gain processor. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="センドの合算に保存済みバスデバイスを適用する"></a>
## Apply the saved Bus device to the summed Sends

The preview sums Sends into the same Bus in floating point and applies the saved Portable DSP gain. The WAV can capture the signal before or after the Bus fader. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="合算したセンドをバスのフェーダー後で試聴する"></a>
## Preview summed Sends after the Bus fader

Saved gain, stereo balance and mute automation can be applied to the summed Sends. The Windows check compared 4,275 frames through a tempo change and confirmed the muted Bus still has audible input. [Preview instructions](../../../MUSIC_GENERATION_ENGINE.md)

<a id="複数トラックのセンドを同じバス入力で合わせる"></a>
## Combine Sends from multiple tracks at one Bus input

Aligned two tracks with independent gain devices on the Score frame grid and summed them before PCM24 conversion. An independent calculation checked 4,275 frames, including the second track playing across a processing block boundary.

<a id="同じバスに入るトラックのセンドを合算する"></a>
## Sum an Audio Track's Sends into the same Bus

Combined the pre- and post-fader Sends at the same Bus input, with zero contribution from the disabled Send. An independent calculation covered 375 frames through the tempo change. The 225-frame selection matched the same part of the full export within one PCM24 unit.

<a id="保存済みセンドをバスの入力で試聴する"></a>
## Preview a saved Send at the Bus input

Exported the signal entering the Bus using the saved pre- or post-fader tap and Send gain. Checked source mute, Send enable and the Send gain through a tempo change. The direct track output matched the project without the Sends.

<a id="トラックの音量パンミュートのオートメーションを試聴する"></a>
## Audition track gain, pan and mute automation

Compared both taps against an independent calculation over 375 frames with a tempo change. The post-fader tap followed the saved gain, pan and mute, while the pre-fader tap retained the device output over the same range.

<a id="保存済みのフェーダー音量とパンを反映して試聴する"></a>
## Audition the saved fader and pan

Applied the saved fader and pan after the Audio Track device. Samples above the PCM limit at the pre-fader stage stay in floating point until WAV export.

<a id="同じオーディオトラックのクリップを重ねて試聴する"></a>
## Audition clips together on one Audio Track

Summed the native clips in floating point before applying the saved track device gain and writing PCM24. An independent calculation checked all 2250 output frames, including the overlap and a 375-frame gap. The 750-frame selection matched that section of the full render.

<a id="ネイティブクリップを先に来る終点まで書き出す"></a>
## Export the native clip up to its earlier endpoint

Exported 696 frames when the timeline ended first and 750 when the source crop ended first. Both were checked against an independent calculation. A selection crossing the source boundary stopped at the same frame.

<a id="録音クリップの区間書き出しで元のフェードを維持する"></a>
## Preserve the original fades when exporting part of a clip

Applied the saved fades before device processing using the original clip's Tick positions. An independent calculation covered all 375 frames across a tempo change. A 225-frame export that starts and ends inside the fades matched the same interval of the full render.

<a id="録音クリップのゲインをデバイスの前に適用する"></a>
## Apply clip gain before the track device

Applied the saved +6.02 dB clip gain before the track device. Samples exceeding the PCM range stayed in floating point until export to WAV. The 225-frame selection matched the same part of the full render.

<a id="録音クリップの一部をtickで指定して書き出す"></a>
## Export part of a recording clip by Tick

Exported 225 frames spanning a tempo change and 86 frames ending at the clip boundary. The two exports matched the corresponding sections of the whole processed WAV.

<a id="録音クリップのゲインをテンポ変更の前後で照合する"></a>
## Verify recording clip gain across a tempo change

Checked both channels of the 375-frame output for a recording clip that moves from 112 BPM to 140 BPM. The independent gain calculation used Score Ticks, with a maximum difference of 0.5 PCM units.

<a id="小数フレームに置いた録音クリップを試聴する"></a>
## Audition a recording placed at a fractional frame

The output begins at song frame 429 and interpolates the recording 3/7 of a frame after the start of its crop. It holds the last sample of the crop at the end and evaluates gain on the same timeline.

<a id="録音クリップに保存済みゲインを適用する"></a>
## Apply saved gain to a recorded clip

The example cropped 750 frames from an OSTFP recording and applied the saved gain of the track that owns the clip. It scheduled the gain change by the clip's position in the song and used the original WAV's separate crop offset.

<a id="保存済みゲインの処理前後を同じ演奏で測る"></a>
## Measure the same performance before and after applying saved gain

Measured peak and RMS before and after applying the gain lane to the same 90,000-frame lead render. The 6,000-frame comparison windows show Score positions and the gain event positions used in processing.

<a id="保存済みゲインを対象トラックの試聴に適用する"></a>
## Apply saved gain to the selected track audition

The audition example applies a gain lane saved in an OSTFP only to the track that owns the device. It also renders the same excerpt dry and displays the gain plan without creating a WAV.

<a id="ゲイン計画の処理前後を音声と実測図で比較する"></a>
## The one-second stereo chord shows gain steps and ramps in two WAVs and a measured peak and RMS comparison. Different processing block lengths produce an identical comparison. Interrupted ramps do not display a target-reached marker.

Compare before and after a gain plan with playable audio and measured levels

<a id="保存済みゲイン計画を単体ツールでwavに適用する"></a>
## Apply a saved gain plan to a WAV with the standalone tool

The standalone tool applied input-frame steps and ramps to PCM16 and PCM24 WAVs. It also saved the 268-frame plan from an OSTFP as a WAV without reading the original OSTFP.

<a id="線形ゲインの途中から始める試聴を照合する"></a>
## The Source Tick 3 to 9 excerpt starts at absolute frame 1125/7. The starting gain and values after the tempo change were compared with an independent calculation from that fractional origin across 268 frames. Rounding the origin first produced different results.

Compare an audition that starts in the middle of a gain ramp

<a id="テンポ変更をまたぐ線形ゲインをportable-dspで再生する"></a>
## The host splits Source Tick interpolation at tempo changes and automation points and converts it to sample-frame ramps. On Windows, all 514 stereo frames were compared with an independent calculation. The maximum sample error was about 3.0×10⁻⁸, and the output matched across three block sizes.

Play a linear gain ramp across a tempo change with Portable DSP

<a id="保存済みのゲインレーンをportable-dspの処理に渡す"></a>
## The OSTFP Production document and DSP graph yield an initial gain of 0.25 and step changes at frames 54 and 375. On Windows, the standalone C gain processor produced the same 482 stereo frames with three block sizes.

Apply a saved gain lane with Portable DSP

<a id="フレーム途中から始まる抜粋のカットオフ位置を照合する"></a>
## Compare cutoff positions when an excerpt starts between frames

With an excerpt starting at 5/8 of a frame, subtracting its start before rounding places cutoff changes at frames 0, 2 and 8. The result matches a WAV processed at those explicit positions and differs from the WAV produced by rounding the absolute positions first.

<a id="カットオフ変更を音声フレームへ丸める境界を確認する"></a>
## Check cutoff changes at frame-rounding boundaries

Half-frame positions 2.5 and 7.5 round to the even frames 2 and 8. When different Source Ticks land on the same frame or a change rounds to the WAV end, the client reports the position and refuses the export before rendering.

<a id="試聴wavの保存先が処理中に競合しても先着ファイルを保持する"></a>
## The test creates another WAV at the destination after filtering and just before publication. The export reports a failure, the first WAV is preserved byte for byte, and the temporary files are removed.

Preserve the WAV published first when an audition export conflicts

<a id="ローパスのカットオフ変更への対応を試聴前に確認する"></a>
## Check cutoff-plan support before rendering an audition

An older Portable DSP library refuses filtered export and description before rendering when cutoff changes are requested. The same library can save a normal audition WAV without low-pass filtering.

<a id="スコアで指定したローパス処理をwavに保存する"></a>
## Save a low-pass audition scheduled on the Score as WAV

The measurement plan can also save the filtered audition to a new PCM16 or PCM24 WAV. The client can describe the plan before rendering and protects an existing WAV at the destination.

<a id="テンポ変更を挟むカットオフの適用位置を照合する"></a>
## The audition changes the low-pass cutoff at three positions around a switch from 120 to 90 BPM. Measurements for the Score-tick plan match the explicit audio-frame plan across 90 windows. Delaying each change by one frame changes the RMS near the tempo boundary.

Compare cutoff timing on both sides of a tempo change

<a id="スコア上のカットオフ変更を試聴の計測図に重ねる"></a>
## Show Score-scheduled cutoff changes on the audition plot

The tempo map converts Source Tick cutoff changes to audio frames within the excerpt. The before-and-after peak and RMS plot shows that the 6/8 entrance and the cutoff land at the same frame.

<a id="wavのカットオフ変更前後を実測して図にする"></a>
## Plot the measured effect of WAV cutoff changes

On Windows, rendering the same stereo WAV with 257-frame and 4,096-frame blocks produced the same peak and RMS plot. The 200 Hz tone stays near its initial level, while the 8 kHz tone drops as the cutoff falls.

<a id="wavのカットオフ変更をjsonでまとめて指定する"></a>
## Schedule WAV cutoff changes in JSON

Changes follow input frame order. Filter history continues even with three changes in one processing block, and the CLI and local MCP WAV results match.

<a id="wavの指定フレームでローパスのカットオフを変更する"></a>
## Change low-pass cutoff at a selected WAV frame

The CLI and local MCP produced the same WAV across different block sizes when changing cutoff. A change at or beyond the input end produces no destination.

<a id="cとpythonの単体アプリからローパスのカットオフを変更する"></a>
## Change low-pass cutoff from standalone C and Python apps

The optional C ABI 1 function preserves filter history across the cutoff change. Older libraries still support filtering at a fixed cutoff.

<a id="リージョンのゲイン変換を含むサイドチェーン試験を照合する"></a>
## Compare sidechain samples with interpolated Region gain

The Node.js and Python versions used by distribution CI reproduce the difference when gain is applied before the FIR to a fitted Region. The test uses the existing numeric tolerance for the dB-to-amplitude step and keeps exact input digests, saved bytes and Undo comparisons.

<a id="cのローパスで履歴を保ったままカットオフを変更する"></a>
## Change a C++ low-pass cutoff while preserving history

The same filter instance switched from 12 kHz to 6 kHz at a sample boundary. The previous sample's response continued after the change, with matching interleaved and planar output.

<a id="拍子変更後の試聴を波形svgで表示する"></a>
## Plot the mixed-meter audition as an SVG waveform

The current WAV inspector measured stereo audio in 13 windows. The SVG has two channel panels, and its markers place 6/8 at frame 0 and the excerpt end at frame 308,571.

<a id="拍子変更後に作曲した4小節をportable-dspで試聴する"></a>
## Direct Core rendering and local MCP rendering from OSTFP produced identical stereo 48 kHz PCM24 WAVs of 308,571 frames. The 6/8 bar starts at the frame-zero marker.

Audition four composed bars after a meter change with Portable DSP

<a id="44のイントロに続く68の4小節を作曲する"></a>
## Compose four 6/8 bars after a 4/4 intro

Both SDK examples generated chords, lead, bass and drums for four 6/8 bars from Source Tick 1920. The Core and OSTFP results matched and preserved the surrounding meters, intro note, OSTFP mixer routes and attachment.

<a id="拍子が変わる曲の同じ小節に3パートを生成する"></a>
## Generate three parts in one bar of a song with meter changes

After a 4/4 intro, two melody notes, two bass notes and eight drum hits align at Source Tick 1920 in one 6/8 bar. The meter map survives the Core and OSTFP round trips. The generators refuse an off-grid start or a meter change inside the bar.

<a id="拍子が変わる曲の中でharmonyを4小節生成する"></a>
## Generate four Harmony bars in a song with meter changes

Harmony generation accepts four complete bars in one supported meter even when the song changes meter before or after the selection. The 6/8 example after a 4/4 intro verifies four chords and the preserved introductory chord and meter declarations after reopening Core and OSTFP.

<a id="ostf-toolsのsqliteチェックポイントを証跡から再検証する"></a>
## Recheck OSTF Tools SQLite checkpoints from retained evidence

The SQLite reference retains the closed database as evidence and checks its revision, saved project bytes and the second project's preservation. Linux and macOS replay their own evidence before upload. A separate Linux job also verifies both.

<a id="ostf-toolsの標準入出力試験をsqliteの保存処理につなぐ"></a>
## Connect the OSTF Tools standard-I/O tests to SQLite storage

The Python reference host can use SQLite over the standard-I/O path. During preview it reads the saved revision and bytes. Apply and Undo replace the checkpoint only at the expected revision. The final Core or OSTFP export is checked against the JavaScript host.

<a id="標準入出力の編集試験で古いundoによる上書きを防ぐ"></a>
## Prevent stale Undo from overwriting a newer edit in the standard-I/O test

The portable suite now includes saving a competing edit after reopening the first saved edit. It checks that stale Undo preserves the newer project and Undo depth in Core and OSTFP. The Linux CI external-adapter artifact replayed all 52 earlier cases on Windows.

<a id="外部ホストでもostf-toolsの標準入出力試験を実行する"></a>
## Run the OSTF Tools standard-I/O suite with an external host

An external host adapter can call the standard-I/O fixture Tool. The harness launches the independent Python reference host as an external adapter and compares it with JavaScript. The previous Linux CI artifact passed fingerprint verification and a 52-case offline replay on Windows.

<a id="ostf-toolsの編集試験をlinuxとmacosのciに追加する"></a>
## Add Linux and macOS CI for the OSTF Tools Editing Profile

The JavaScript and Python reference hosts use standard I/O to check cancelled previews, Apply, Save, reopen and Undo. A separate Linux job rechecks the evidence retained by both Linux and macOS without starting the hosts.

<a id="ostf-toolsのプレビューから適用と再読込までを照合する"></a>
## Check OSTF Tools from preview through Apply and reopen

Capture the preview candidate, saved state and Undo count before Apply. Compare the previewed edit with the Score saved and reopened after Apply. The test also checks that one Undo restores the original state for Core and OSTFP.

<a id="ostf-toolsのプレビューを取り消しても保存状態が変わらないことを確認する"></a>
## Verify that cancelling an OSTF Tools preview leaves the saved project unchanged

Preview-only cases are optional. They compare the valid edit candidate, the project saved during preview and the export after cancellation, and check that the Undo count is unchanged. Retained trial artifacts support offline rechecking.

<a id="ostf-toolsの編集要求と提案を元のスコアから照合する"></a>
## Check OSTF Tools requests and proposals against the original Score

Live and offline checks compare each request and proposal with the expected values derived from the original Score, selection and fixture case. This catches matching mistakes from both hosts even when the report fingerprints agree.

<a id="ostf-toolsの編集プロファイル試験を保存後に再検証する"></a>
## Recheck OSTF Tools Editing Profile runs from retained files

A two-host run can optionally retain the actual requests and proposals, saved projects, reopened Scores and final exports after Undo. The retained files and report let a verifier compare the edits and final states without relaunching the hosts.

<a id="nativeリージョンの波形を途中から読み出す"></a>
## Read a native Region waveform from a seek position

The test reads 110 actual stereo PCM16 frames with a 48 kHz Plan and a 44.1 kHz WAV. It compares a continuous read with out-of-order blocks and checks the silent crop tail and the restart at the repeated Visit.

<a id="planの出力フレームからnativeリージョンの素材位置を求める"></a>
## Find native Region asset positions from Plan output frames

Native Regions also accept exact Source Tick fractions from a Plan. Both SDKs now test tempo changes, Visit repeats and crop exhaustion with 48 kHz output and a 44.1 kHz asset.

<a id="planの正確なsource-tickをfitリージョンへ渡す"></a>
## Pass exact Plan Source Ticks to fit Regions

Pass a Plan fraction directly to the fit Region source-frame calculation without converting to floating point. Both reference tests compare a fraction derived from a decimal BPM and 110 audio reads through a repeat. The API reference documents the fraction format and precision limit.

<a id="小数bpmとvisitの保存順を検証する"></a>
## Verify decimal BPM and saved Visit order

The test compares two Scores with BPM tokens 96.100000000000001 and 96.1 and confirms that output frames map to different exact Source Tick fractions. Reversing the Visit JSON array preserves the result when the ordinals stay the same. JavaScript and Python on Windows verify a score-only OSTFP with no Production document.

<a id="有限planの出力フレームから元のsource-tickを取得する"></a>
## Read original Source Ticks from finite Plan output frames

The new API maps an output sample position to the original fractional Source Tick in a finite Plan with tempo changes and Visit jumps. At 48 kHz, frame 55 just after the repeat maps to Source Tick 1/75. JavaScript and Python on Windows verified the boundaries and source reads for 110 frames.

<a id="小数のsource-tickをまとめて素材フレームに変換する"></a>
## Convert fractional Source Ticks to source frames in one batch

Read fit Region source positions in one batch with a mix of integer and fractional Source Ticks. The API resolves the Region once and returns reduced fractions in input order. JavaScript and Python on Windows verified equivalent fractions, refusal outside the range or work limit, and the source read positions for 110 output frames.

<a id="fitリージョンの素材フレーム位置を分数で取得する"></a>
## Read fit Region source positions as fractions

The new API reads the source frame for a Source Tick without rounding. With 62 frames beginning at source frame 5 fitted to 3 Ticks, the position one Tick after the start is 77/3. JavaScript and Python on Windows verified both pitch policies, the Region boundaries, unsupported playback modes, and lookup or work-limit diagnostics.

<a id="重なったaudio-regionの片方だけをミュートする"></a>
## Mute one of two overlapping Audio Regions

The test layers native and fit Regions on the same detector source track and mutes only the fit Region. The native Region continues to feed the detector, and the shared FIR retains the previous fit sample for one frame. JavaScript and Python on Windows compared 110 stereo frames and checked repeating, clearing the Visit override, Save and Undo.

<a id="検出経路のfit-audio-regionでゲインを保持する"></a>
## Preserve gain on a fit Audio Region in the detector path

The reference hosts map an Audio Region fitted to the song duration from the original song position to the selected source window. They apply linear gain with followRate, where pitch follows playback speed. JavaScript and Python on Windows compared 110 frames at 48 kHz and checked clearing the Visit override, Save and Undo.

<a id="検出ポートへ直結するaudio-regionの線形ゲインを検証する"></a>
## Verify linear gain on an Audio Region feeding a detector directly

The hosts evaluate Audio Region gain for each frame using its original source position and apply it at the input of the track's FIR effect. Applying the same gain after the effect yields a different signal. JavaScript and Python on Windows compared 110 frames at 48 kHz and checked the repeat, the Region endpoint, clearing a Visit override on another track, Save and Undo.

<a id="検出経路にある通常audio-regionのオートメーションを保持する"></a>
## Preserve ordinary Audio Region automation in the detector path

Changing a separate track's Visit selection retains the gain and mute on the same non-Comp Audio Region, source media and Source Ticks. JavaScript and Python on Windows compared 110 frames at 48 kHz and verified the repeat, the Region endpoint, Save and Undo.

<a id="sendの有効化と送信元のミュートが同時に起きる場合を検証する"></a>
## Verify simultaneous Send enable and source mute

When a Send is enabled at the same Source Tick that its source is muted, the Send contributes nothing to the detector Bus until the source unmutes. Independent feeds remain. JavaScript and Python on Windows compared 110 frames at 48 kHz and checked clearing the Visit override, Save and Undo.

<a id="連続したvisit内でミュートが効くフレームを照合する"></a>
## Check the frames where mute takes effect within a continuous Visit

The test compares a mute point inside a continuous source segment at 48 kHz with direct detector and Bus inputs. Muting starts at zero-based frame 24, stops at frame 55 when the repeat starts, and starts again at frame 79. JavaScript and Python on Windows compared 110 frames and checked Save and Undo.

<a id="検出経路のaudio-trackミュートをvisit編集で保持する"></a>
## Preserve Audio Track mute in the detector path during Visit edits

When step mute takes effect on an Audio Track, its ordinary output and Send stop contributing to the detector Bus. A direct detector connection follows its mute policy. JavaScript and Python on Windows compared 110 frames and checked clearing the Visit override, Save and Undo.

<a id="上流busのミュートと別トラックの検出信号を照合する"></a>
## Check upstream Bus mute alongside an independent detector signal

Even when the detector Bus ignores its own mute for the key, muting the upstream Bus stops only that route. The independent track remains audible in the key, and the upstream signal returns at the start of the repeat. JavaScript and Python on Windows compared 110 frames and checked Save and Undo.

<a id="検出用busのミュートをvisit編集で保持する"></a>
## Preserve detector Bus mute in Visit edits

Step mute is evaluated at the original position in the song. The Bus output follows mute, and the detector signal stops when `followMute: true` is set. Repeating the range re-evaluates the saved value at its start. The Windows JavaScript and Python reference hosts compared 110 frames and checked Save and Undo.

<a id="ステレオトラックからモノラルbusへの経路をvisit編集で保持する"></a>
## Preserve a stereo track routed to a mono Bus in Visit edits

We routed a stereo track and a mono track to a mono detector Bus. The Windows JavaScript and Python hosts compared 110 frames from the same OSTFP using channel averaging and equal-power downmix. Save and Undo retained the channel widths and routing. A direct stereo connection to a mono detector port was rejected.
