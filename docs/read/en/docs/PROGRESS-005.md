<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-005.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-005.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-005.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-005.md)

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

[All entries](PROGRESS.md) · 401–500

<a id="2026-11-28--音声takeのsection束縛派生出自評価を保持"></a>
## 2026-11-28 — Sound Take Section Binding, Derivate, Output, Retention

Production Session 0.7.0 Voice Take Group's Section reference and keep the candidate parentTakeId, origin, and ratings in OSTFP 1.4 Common Score Save. Use the existing Section and derivative reference test to cross the area of Section and Group, and make sure that the candidate parents are present in the same Group and that the derivative does not circulate. The source is treated as stored information, and the ratings are tested by 0 to 1. Specifications, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. After the velocity editing, it retained Production, including Section, derivative, origin, and rating, with each byte other than the Score Hash, and refused the self-circulation and out-of-range assessment of the unresolved Section/Mother Take. The rebuilding of the distribution and the return of Studio real products were not carried out.

The next project combines Visit and play methods specified by the Core 5.4.0 Performance Plan with the existing input limit in the Note Splitter. Notes Splitter with Performance Plan is not completed.

<a id="2026-11-28--音声compのライブ選択と履歴をscore編集後も保持"></a>
## 2026-11-28 — Keep AudioComp's live selection and history after scores editing.

Keep Production Session 0.7.0's live policy and selection history in the OSTFP 1.4 Common Score Save. Reuse the existing selection test to test mode, current referenced candidates, weight, repeat, and history sequence. Comp IDs that have been deleted in the past are kept in history. Storage does not carry out selection and does not add history. Standard draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. For example, with weight-based choices, the same pickup input returns the same selection result before velocity editing and remains byts other than the history of Production, including the deleted Comp. Repeated and rejected no live candidates. The rebuilding of the distribution and the return to the Studio real products have not been carried out.

As a subsequent project, we confirmed the existing audit points to check the Voice Take Group’s Section anchor solution and candidate parent ID. Section binding and the extent to which the candidate’s derivative and evaluation information can be retained.

<a id="2026-11-28--ostfpの有限visit別音声comp選択をscore編集後も保持"></a>
## 2026-11-28 — OSTFP's limited Visit separate Audio Comp option keeps after scores editing

Processing stored visitSelections in Production Session 0.7.0 with OSTFP 1.4 Score Editing, which can keep the Performance Plan. Repeat the existing limited Visit diagnosis to test the solution, duplication, and crossings between the Plan, Visit and Comp. Sound Take Group keeps the stored employment status and Visit different designations and does not play assets or choices. Specifications, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. Three Visits that play the same Score range, clear noise, group stored assets, and clear comp designations are distinguished after speedity editing and re-download, and render asset can be resolved with the same byte. References to non-existent Visit were refused at the time of storage. The current Note Splitter Core storage range does not include the Performance Plan. The distribution and the return of Studio real products are not carried out.

As a subsequent project, we verified the existing SDK code to test the sequence of live selection mode and history. Set the range that you can retain live selection and history references during Score editing.

<a id="2026-11-28--ostfpのレンダー済み音声compをscore編集後も保持"></a>
## 2026-11-28 — Keep OSTFP’s rendered audio comp even after scores editing.

Production Session 0.7.0 rendered mode Comp has been added to the common Score Saving Path in OSTFP 1.4. The output reference, layout and frame range, separation from the candidate asset, local bonding, recruitment and mut state are matched by existing testing. Maintain the render and candidate asset, output settings, recruitment status, transfer records and update the Score and Production Hash reference. No sound is reproduced during storage. Standard draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. The re-read after note division confirmed that the re-read test results and both the WAV bytes of the candidate and render were consistent, and that the candidate asset would refuse to be re-used when saved. The audio history, sound equality, rebuilding of the distribution, and travel in Studio real products are not verified.

As a subsequent project, the Voice Take Group’s Visit selection, live selection, and selection history are preserved and defined as different from Comp. Use the existing Visit diagnosis to determine the scale that you can maintain Visit ID and individual recruitment even after Score editing.

<a id="2026-11-28--レンダー済みcompの候補素材再利用を診断"></a>
## 2026-11-28 — Rendered Comp's candidate asset recycling diagnosis

Under the 5.4.0 audio Comp materialization rules, both SDK validators report rendered-output-reuses-source-asset when a rendered Comp output in Production Session 0.7.0 directly reuses a candidate asset declaration from the same group. The diagnostic points to that output reference. The specification, API and examples were updated.

TypeScript builds and 58 and Python 47 have passed. In the same asset ID indicating example, a diagnosis was made and it was confirmed that this diagnosis did not occur if the candidate and output were bound by a separate local WAV. Audio reproduction, reconstruction of the distribution, and re-working in Studio real products are not carried out.

The next project will set the scope to maintain the candidate asset, the selection of the Comp, the record of transfer, and the rendered asset only at the time of storage. Use existing asset bonds and structural testing. The asset separation does not prove rendering history or sound equality. Rendered Comp with Score Editing is still not supported.

<a id="2026-11-28--線形クロスフェード付き音声compの検証と保存"></a>
## 2026-11-28 — Verification and storage of linear cross-feed audio comp

Production Session 0.7.0's Regions Mode Comp, the migration output was responded from the direction of the feed to the candidate around. If the candidate is agreed within the declared extension range, the frame response, gene, migratory feed and the remaining former feed will be matched. The output competing by the allocation is unresolved and it is diagnosed that if the same side of the ex-feed movements are repeated, the reproduction cannot be confirmed.

As a subsequent project, there was no excess of output range and linear transition that could accurately match the full output frame-gen feed to the common score storage route of OSTFP 1.4. Linear transfer records and sound asset keep the original bit. Standard draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. If you change the one-sided genes of the crossfeed only - 3 dB, the difference is ⁇  and refuses to save. In the accurate response examples, the Tick 920 playback test results and the WAV byte were matched even after note division and re-read. Next, we will look at the realised render output and future treatment separately. Rendering, rebuilding of the distribution and the return of Studio real products have not been carried out.

<a id="2026-11-28--クロスフェード外の音声comp出力を個別に照合"></a>
## 2026-11-28 — Crossfeed Output Audio Comp is individually connected.

Even in the Migration Production Session 0.7.0 Regions Mode Comp, both SDKs combine asset frame, gene and feed for one source choice and non-crossing output with Migration Window. The output and window are considered half-open intervals. The standard draft, API and range of responses have been updated.

TypeScript builds and 58 and Python 47 have passed. When only the output between the third zone after the migration was converted to -3 dB, we ⁇  crop-gain-differs and confirmed that they did not report in the equal genes.

In the next project, we will respond to the right candidate that is next to the exhaust output to the transfer window and test the asset frame and the transfer feed. Output frame support that crosses the moving window, storage of the moving comp, reconstruction of the distribution, and travel in the Studio real products are not carried out.

<a id="2026-11-28--音声compの線形遷移を含む出力範囲を検証"></a>
## 2026-11-28 — Verify the output range including linear transmission of Audio Comp.

Production Session 0.7.0 Regions Method Comp Validator, in addition to the existing cross-feed window, duplicate and feed testing, assures that the combination between output areas will cover the source choice without excess. Repeat is counted only once. Report outputs to the lack or outside the source range as transition-output-coverage. The standard draft and API range have been updated.

TypeScript builds and 58 and Python 47 have passed. In the 40 Tick’s declared crossfeed examples, it was confirmed that no new diagnosis was made to the full output range and that the crossfeed hand ⁇  a 1 Tick deficiency.

As a subsequent project, the existing cutting test confirmed the point where the frame response to each candidate in the transfer and comp was unresolved. Before moving to save, each output extended in the migration window will be addressed to the former candidate, combining the asset frame and gene, and the migration feed. The storage of the transferred Comp, the reconstruction of the distribution, and the return to the Studio real products this time have not been carried out.

<a id="2026-11-28--ostfpの複数区間compの出力と無音を保持"></a>
## 2026-11-28 — Maintain the output and noise of OSTFP's multi-zone comp

Production Session 0.7.0 Migration-free Regions Method Comp made it possible to deal with multiple source and no-sound areas with OSTFP 1.4 common score storage. The output is matched in Tick order and requires that the source area be covered without exaggeration. The existing frame support, gene, feed, selection and mute testing continue to apply. Projects, APIs and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. After the Note Division, the comp stored playback test results were consistent, confirming that from the start of the Tick 920 no-sound zone the audio area would be empty and rejected output that only covered the source zone until the middle of the way. The rebuilding of the distribution and the return on the Studio real products were not carried out this time.

As a subsequent project, the existing linear migration testing confirmed that the output duplication zone and both sides of the feud were matched. If the transfer is permitted, it is necessary to incorporate the declared duplicates into the excess assessment and maintain the frame-response verification of each output. Rendered output continues to work.

<a id="2026-11-28--ostfpの単一区間compの出力と選択を保持"></a>
## 2026-11-28 — Keep output and selection of OSTFP's single range comp

Production Session 0.7.0's stored audio comp was added to the OSTFP 1.4's common score storage, without a single zone, region mode and migration. Comp area and output cover the entire group, and if you choose a candidate, one independent output and 0 in no-sound area. Use the existing cutting test to require that the candidate and output frame, gene, feed match, and that the choice and mute integrate. Standard draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. After the note split, the selection Comp output and the candidate's reproductive test results matched, and the different output of the gene refused to save. Audio rendering, rebuilding of the distribution, and the return on the Studio real products this time have not been carried out.

We have confirmed the existing comp test. Cutting test assesses the frame response for each output. To respond to multiple zones, in addition, check each source zone is covered without exaggeration with output groups and not put output between no-sound areas before storing. Multi-zone, migratory and rendered output are outside the scope of this conservation path.

<a id="2026-11-28--ostfpの未採用音声take候補をscore編集後も保持"></a>
## 2026-11-28 — OSTFP's unrequired voice Take candidates after scores editing

Production Session 0.7.0 was empty with the Comp list, and activeCompId added zero sound Take Group to the OSTFP 1.4 common Score storage path. Re-use existing selection and interval audits and check the own channel, mut, semi-open range, multiplication between candidates and groups, and candidate IDs. Candidates with Section Binding, Visit Live Selection, Selection History, derivative or rating are not included in this range. Standard draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. The recording area remains candidate in the re-read after the note division, and the reproduction test results match the previous editing. The group's 1 Tick found the candidate refused the diagnosis indicating the candidate reference. The rebuilding of the distribution and the return on the Studio real products were not carried out this time.

As a subsequent project, the existing SDK realised Comp output to be solved apart from the candidate area and confirmed the points to test frame cutting and output repeat. Comp maintenance during storage extends after combining effective output references, cuts and selection tests. Comp output storage and retention render applicability is not supported.

<a id="2026-11-28--ostfpの単独音声領域をscore編集後も保持"></a>
## 2026-11-28 — Keep OSTFP's single audio area after scored editing.

Production Session 0.7.0 adds the single audio area of Track or Audio Track to the Common Score Editing Path in OSTFP 1.4. Check the link to local asset, semi-open Tick zone, source frame range, feed, play mode and pitch policy. Keep the audio area and asset byts and update the hash reference for Score Production. Projects, manuals, APIs and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. After the note division in both SDKs, we received the same reproductive test results in Tick 799, 800, 920 and 1040. The area requiring two frame for the asset of one frame was rejected. Audio rendering, rebuilding of the distribution, and the return on the Studio real products this time have not been carried out.

In the subsequent project, it was confirmed that SDK classified the audio area of the subject to control as candidate·selected-comp·inactive-comp and Comp's frame cut out and test. To move on to save with Take/Comp, determine the scope to maintain the stored selection and reference integrity of the entire candidate. The validity of the retention render is assessed separately.

<a id="2026-11-28--ostfpの未使用音声素材をscore編集後も保持"></a>
## 2026-11-28 — Keep the unused audio asset of OSTFP even after scored editing.

Production Session 0.7.0 has added unused audioSource to the OSTFP 1.4 Common Score Saving Pathway without devices or audio areas. Examine the sample declaration of a fixed scheme and solve a clear local Manifest bond with an existing asset bond. Treatment of declarations and storage bits, no audio decoding. Updated design, API, manual and asset examples.

TypeScript builds and 58 and Python 47 have passed. Input with a 1 frame monoral WAV verified that the Note split score matched single editing, and that the same audio byte could be solved even after re-download and refused the declaration of sample rate 0. The rebuilding of the distribution and the return on the Studio real products were not carried out this time.

As a subsequent project, we verified the fixed scheme audioRegions and the SDK's inspectPlayback. Normally the area refer to the Tick coordinates and frame range of the asset throughout the Score. When expanding the storage range, make sure that you choose the same area and play time before editing, and the areas under Take/Comp control and the storage render will continue to be separated. The audio area storage is not supported.

<a id="2026-11-28--ostfpのproduction添付資料をscore編集後も保持"></a>
## 2026-11-28 — Keep OSTFP’s Production attachments after scores editing.

Production Session 0.7.0 `purpose: "other"` Asset was permitted by the common Score editing path of OSTFP 1.4 that is not play-based. Confirm the declaration field of Production and in the same document in Manifest 1.4. `productionAsset` Fix the bonds with an existing asset test. A separate use and an explicitly non-binded asset are distinguished by a pre-view. Update the hash reference for Score Production and keep the asset declaration, binding and byte. Projects, APIs, manuals and asset bonds have been updated.

TypeScript builds and 58 and Python 47 have passed. Notes with attachments have confirmed the refusal of the same ZIP configuration, except for not division, adding scale, re-read speed storage, and binding. The rebuilding of the distribution and the return on the Studio real products were not carried out this time.

The next project is fixed Production 0.7.0. `audioSource` It was confirmed that it required sample rate, frame number, channel number and media type after de-sign. The following is limited to unused audio asset, setting the declaration and local binding check range. The application of the sound area and retention render is assessed separately.

<a id="2026-11-28--ostfpのミキサーオートメーション付きscore保存"></a>
## 2026-11-28 — OSTFP mixer with automated score

Production Session 0.7.0 has made it possible to maintain channel and send automation with OSTFP 1.4 shared score writing. Both SDKs verify the reference solution, value range and order by the authorisation field of the line, object and point and the existing evaluator. The objectives of the device are out of the target. As a subsequent project, the same Production's free description and an explicit empty list of devices were also added to the subject. No new schemes or transitions.

TypeScript builds and 58 and Python 47 have passed. The common sample confirmed that the value of Tick 480 before re-read was consistent, that the 6dB-send was invalid, refused to specify the non-existing sand, and that it kept out of the Production's Score Hash. The rebuilding of the distribution and the rebuilding of the Studio real products have not been carried out this time.

Next is the Asset Declaration of Production. The fixed scheme’s purpose distinguishes pluginState, renderedAudio, audioSource, and others. The first candidate to consider re-binding is not used to inherit the applicability of the render and the first candidate to consider re-binding is not referred to from the playback to the local other asset. It requires the Manifest bond and asset identity.

<a id="2026-11-28--ostfpのscore編集でbusとセンドを保持"></a>
## 2026-11-28 — Keep Bus and Sand in OSTFP's Score Editing

Production Session 0.7.0 is in line with the existing scheme and the output and send rules for fixed 5.4.0 materials. Expand the common score editing pathway of OSTFP 1.4 and combines the Track Bus Masters with no device, track reference, send shape, output and send reference solution and non-circularity. Use common rebound for note division, adding scale, and speed storage. Production retains other byts than the Score Hash, while Manifest updates the Score and Production hash. Reference defects and cycles are ⁇  as production-routing-invalid in the pre-reference.

TypeScript builds and 58 and Python 47 have passed. In the example of having a pre-feader sent from Track to Bus, they checked recharge and byte retention and rejected the bus's self-circulation and output points that do not exist. The distribution and real-life product shipping this time is not performed.

The following project tested the automation of Production 0.7.0 and both SDK ratings. Channel/Send may be targeted to the IDs that are ⁇ ined, but DeviceControl and AudioRegion are outside this storage range. If the same Send ID is on multiple channels, the target will be scattered by the evaluator. When expanding the storage range, check the shape of the rail with the united owners and compare the ratings with the re-read candidates while ⁇ ining the Score Tick. Automated storage is not supported.

<a id="2026-11-28--note-splitterの確率とベロシティ偏差"></a>
## 2026-11-28 — Note Splitter Probability and velocity Disadvantages

Core 5.4.0's Note dividing is the SDK's both overtaking the obvious probability 0 and 1 and relative velocity deviation. The abandonment is ⁇ ined. The proposal that the middle probability, no distortion of the original velocity, or any pronunciation will make the end point out of the range is rejected. OSTFP 1.4 also uses the same score writing. Updated the draft, API, manual, and return examples.

As a subsequent project, we tested the fixed 5.4.0 Portable DSP § 13 and fixed case 05 . Since the source range of the retention render is the same but does not limit to represent the pronunciation after editing, the existing Companion rejection was clarified and back-to-back rejection of fixed case 03-05, in both SDKs. The following is to identify the storage range that does not depend on render, etc. from the reference Production.

TypeScript builds and 58 and Python 47 have passed. The rebuilding of the distribution and the rebuilding of the Studio real products have not been carried out this time.

<a id="2026-11-28--production-session付きostfpのnote-splitter保存"></a>
## 2026-11-28 — Save the OSTFP Note Splitter with Production Session

Core 5.4.0's Direct Note Division is also applied to OSTFP 1.4 with Production Session 0.7.0 only with Track Master Routing. Sharing existing Companion testing and re-binding on both SDKs, updating the Score Reference in Production and Score Production SHA-256 in Manifest. Dividing is the outstanding release velocity of the previous Note and keeps it missed. Projects, API materials, developer manuals and response range have been updated.

There were 13 TypeScript builds and 11 Python builds passed. Re-read, asset byte maintenance, the same content other than the hash in Production, Studio host extension refusal to Production, release velocity 0 succession confirmed. This project does not carry out distribution verification and the return of Studio real products. The following is to define the possibility and velocity deviation in Note, and to deal with reference Production in a separate process.

<a id="2026-11-28--ostfp-14のnote-splitter保存"></a>
## 2026-11-28 — Save the OSTFP 1.4 Note Splitter

Both SDKs have added a public API that applies single-core Note Division with OSTFP 1.4 without Companion. Close the original ZIP ID and update the Manifest’s Score Hash to maintain the local asset. There were 13 TypeScript builds and 11 Python builds passed. It confirmed that the after-division score matched the single Core storage results and refused to enter with the old ZIP ID and the Company document.

In the offline distribution test, we isolated the npm distribution and Python wheel. Both SDKs re-download the split OSTFP and the full score byte matched. Next, we will consider the re-binding and heredity rules of the Note properties if routing dedicated Production. The actual product travel with the studio tools is not verified.

<a id="2026-11-28--単体coreのnote-splitter保存候補"></a>
## 2026-11-28 — One-core Note Splitter Save Candidate

TypeScript and Python have added an API that generates single Core 5.4.0 storage candidates. Combined with the length of the original SHA-256 score and request the range of Notes to select the specified clip from the score. Set the old ID for the first pronunciation, the new ID tested for the additional pronunciation. Objects are non-dependent basic direct notes and will be treated as non-responsible if they accompany the disagreements of the objects Notes or Score's lyrics, harmony, Take Group, extension, etc.

There were 13 TypeScript builds and 11 Python builds passed. Maintain the pitch of the previous Note, make sure that the byts outside the replacement point of the Select Note are consistent and reject the Note with velocity deviation. Next, connect this limited range to OSTFP 1.4 without Companion and check the journey between asset retention and distribution SDKs. Real product travel with Studio is not verified.

<a id="2026-11-28--note-splitterの改訂照合とid割り当て"></a>
## 2026-11-28 — Remove the Note Splitter ID.

The TypeScript and Python SDK, in line with the modification of the proposal at the time of selection, added a confirmed candidate creation API that leaves the original Note ID to the first pronunciation. Additional pronunciation is assigned to the new ID booked by the host in the proposal order. Refuse conflict with existing and booked IDs or incompatibility of ID numbers. The list of empty pronunciation is excluded from the confirmed candidate. Updated specifications and API references.

There have been 12 TypeScript builds and 10 Python builds passed. The maintenance of the former ID, the old modification, the collision with the existing and selected ID, the lack of ID was confirmed. Next, set the safely saved range of single clips and implement a saved pathway that can keep properties and references. Score's writing and the journey with real products are outside this scope of verification.

<a id="2026-11-28--note-splitterの発音提案契約"></a>
## 2026-11-28 — Note Splitter's Proposal Agreement

The Studio. `NoteSplitPlan.h` and `SectionToolEdits.cpp` Reference and the combination between the produced pronunciation and the former Note area held by the host was described in the OSTF Tools draft. It added a public API to TypeScript and Python to test up to 65.536 bytes of JSON proposals. The order, repeat, the range of the previous Note, velocity, and select ID are checked and the empty pronunciation list is unchanged.

There have been 12 TypeScript builds and 10 Python builds passed. In common examples accepted the gap between pronunciation and end consistency, refusing out-of-selection ID, duplicate zone, exceeding between the original zone, and out-of-range speed. The following is to fill up the modification link before storage, the new Note ID and the rules of maintenance of the existing reference. Production of pronunciation, score writing and travel of Studio products are outside this scope of verification.

<a id="2026-11-28--非採用compの出力noteをostfpへ保存"></a>
## 2026-11-28 — Save the Output Notes of Non-Recruitment Comp to OSTFP

In both SDKs, the explicit Comp output Note editing is linked to the OSTFP 1.4 Company Review. Close the original ZIP ID and update the reference to the routing dedicated Production that complies with the Final Score from Manifest. Published in the OSTF Tools and API Reference.

TypeScript builds and all 56 and Python all 45 have passed. Unemployed comp edited synthetic OSTFP reopened, single-save expectations were confirmed by full byte consistency with Score, production's specified hash update, old ZIP ID refusal. In the first test of TypeScript, the name replications of the test variables were corrected and all of them were run again. The next work is in the studio. `NoteSplitPlan.h` and `SectionToolEdits.cpp` I checked the Note Splitter limit. Next, the contract will continue to deliver the pronunciation after selection snapshots and division. The actual product editing is not verified.

<a id="2026-11-28--非採用compの出力noteをcoreへ保存"></a>
## 2026-11-28 — Save the output note of the non-employed Comp to Core

Both SDKs have added a single Core 5.4.0 public API that applies velocity changes only to the Comp Output Notes specified by the host. Close the identificator of the previous Score and check the values before choice and change in the existing single-save track. The SDK API reference and the OSTF Tools draft have added contracts to save without changing the employment status.

There were 11 TypeScript builds and 9 Python builds passed. In the synthetic case, the output notes of the non-adopted Comp were from 60 to 74, and the files byte other than the modified value was consistent. I refused to verify the value after re-download and if I passed the Recruitment Comp Note as an unrecruitment Comp edit subject. The following is to connect to the OSTFP 1.4 Company Review with Save. The re-editing process with the actual product is not verified.

<a id="2026-11-28--明示指定したcompの出力note所有者"></a>
## 2026-11-28 — Clearly specified Comp Output Notes Owner

The Studio. `SectionToolEdits.cpp` Then you create a candidate from the project of the non-employed Comp and give the Comp ID during the editing. Both SDKs are specified for comp. `outputClipIds` In this section, you have solved the option Note and added an API that returns Track, Clip, Note ID and the original velocity. No source notes are returned, and the non-employed comp is also read with a clear ID. The draft and API reference have been updated.

There were 11 TypeScript builds and 9 Python builds passed. In a synthetic case, we refused the error of SourceNote. The Core 5.2.0 exam for the study is `compA` The `n4` The `outA`not recruitment. `compB` The `n6` The `outB` Both SDKs were combined and the original value was 95. The following is in the saved version, which edits the non-employed Comp and verifies that the status of employment and source Note are retained. The re-editing process with the actual product is not verified.

<a id="2026-11-28--compのソースnoteと出力noteの明示リンク"></a>
## 2026-11-28 — Comp's Source Note and Output Note

Both SDKs have been announced as Core 5.2.0/5.4.0 option Comp. `noteLinks` Added a public API to get it. With the existing top-limit Take Group testing, connect both ends of the link and keep the link declaration order. SDK does not automatically select the place to write using a link. Updated the OSTF Tools draft and API reference.

There have been 11 TypeScript builds and 9 Python objects passed. The Studio. `03-midi-take-comp.ostf` The `compA` and `n1 → n4` and `n3 → n5`、`compB` The list was returned by both SDKs. Rejected the link to the output Note that does not exist in the synthetic case. Next is the studio. `SectionToolEdits.cpp` The pathway to project a non-employed Comp and create an editing candidate, and match the actual entry point. The real product is not verified.

<a id="2026-11-28--studioのcore-52コンピング例を限定読み取り"></a>
## 2026-11-28 — Studio Core 5.2 Computing Examples

The Core 5.2.0 Comp reference solution reused the existing Take Group test with the upper limit. The Studio. `tests/fixtures/ostf52/03-midi-take-comp.ostf` Both SDKs have made it clear. `compA` The `[0,1920)`／`[1920,3840)` and`compB` The `[0,3840)` It was resolved in consensus. The latter verified different indications of the use comp during storage. The old version is limited to this reading path and the stored version has not changed.

TypeScript builds and all 56 and Python all 45 have passed. Next, Comp’s output Note and source Note respond to the Studio’s editing preparation. Current Studio Storage. `globalTools` The actual production process is not verified.

<a id="2026-11-28--coreのcomp選択と参照を検査して編集範囲を取得"></a>
## 2026-11-28 — Check Core's Comp selection and references to obtain editing range.

TypeScript and Python have added an API that returns the editing ownership range from the Core 5.4.0 Score byte and the Take Group Comp ID specified by the host. If you reuse the existing Take Group testing with the upper limit and include unresolved Take/Clip references, etc., you will refuse to create an editing range. The contract was published in the OSTF Tools and SDK API reference.

There have been 11 TypeScript builds and 9 Python objects passed. The correct two comp source areas and the refusal to indicate a non-existing clip were confirmed in synthesized core. The Studio. `tests/fixtures/ostf52/03-midi-take-comp.ostf` Core is 5.2.0 and is not used for this 5.4.0 route verification. The following is to match the difference with the old example, and the current Studio saved Comp or `globalTools` Check out the results.

<a id="2026-11-28--core-compの採用区間を編集所有者へ変換"></a>
## 2026-11-28 — Convert Core Comp's Recruitment Area to Editor Owner

Choose Score Comp and Core. `compRegions` In addition, the host added an API to both SDKs that converted the source area of the Comp chosen to the ownership area of Track, Clip and Take. We changed the common exam example to the Comp Region format and linked it to the route to Section range, candidate extract, editing plan, and Core/OSTFP re-read. The request for a no-sound zone is rejected as the editor is unresolved.

There have been 11 TypeScript builds and 9 Python objects passed. The following is from the core that the real Studio saved, select Comp and Take-Clip references. This is a synthesis of this area, and the study product. `globalTools` The current preservation cases, including the preservation, have not been tested.

<a id="2026-11-28--studio旧デモのproduction拡張読み取り"></a>
## 2026-11-28 — Studio Old Demonstration Production Extension Read

OSTFP 1.1.0/Core 5.1.0/Production 0.4.0 added a dedicated reading path to both SDKs. Check ZIP, Score Production’s hash and version, Score Reference for Production and Results `legacy-production` to distinguish. The entire verification and writing of the old form was out of this scope.

The Studio. `examples/demo-songs/first-light-vector.ostfp` Both SDK ⁇  the same Production SHA-256 and Studio Host extension. for example. `globalTools` No, the number 1 of synthetic OSTFP 1.4 was recorded as a different result. 11 TypeScript builds and targeted, 9 Python targeted passed, and the Hach of Production refused. In the current form. `globalTools` Check Studio’s storage examples and actual computing information including.

<a id="2026-11-28--studio保存例の版確認とホスト拡張の照合ツール"></a>
## 2026-11-28 — Studio Storage Exam Version Confirmation and Host Extension Converter Tools

I have studied 159 OSTFPs that read Manifest in the Studio work folder. Examples including the Studio Host Extension in OSTFP 1.4.0 and,`globalTools` There was no unusual example. For example, `examples/demo-songs/first-light-vector.ostfp` and `org.ostf.studio` Including the version 1.0 extension, it was OSTFP 1.1.0/Core 5.1.0.

`tools/check_studio_host_extension.mjs` Added and tested the same file in TypeScript and Python to make it possible to match the full byte ID of Production, the number of tools. Synthesized OSTFP 1.4.0 coincides with the number 1, and the above Studio examples are both SDK. `SDK.UNSUPPORTED_FORMAT` became . The following is to get the preservation examples of the target format from the current Studio and verify host extension and comping. The real product is not verified.

<a id="2026-11-28--ai開発ツール向けのdawostf-tools共通ガイド"></a>
## 2026-11-28 — DAW and OSTF Tools for AI Development Tools

Readme and SDK readme in both GitHub languages`docs/AI_DEVELOPMENT_GUIDE.ja.md` I made it to follow. The DAW consortium, the corresponding host, and the tool plugins have divided the start procedures and listed the requests and conformity confirmations that can be submitted to Codex and Claude Code. SDKs and samples are shared in the current repository. In the formal distribution stages, add a screen that has achieved the corresponding version, installed, read Core and OSTFP, and conducted VST3 verification. This time, we checked the link to the document and did not review the SDK operations and take pictures of the screen for distribution.

<a id="2026-11-28--studio-productionホスト拡張の読み取り"></a>
## 2026-11-28 — Studio Production Host Extension

The previous time. `hostData` It was the variable name in the studio implementation. The field that is stored in OSTFP is Production. `hostExtensions` The studio is `org.ostf.studio` The edition. `1.0` to `data.globalTools` to store it. Both SDKs have been charged from the name space and version, adding a reading-specific API that returns the Production document and the ZIP’s original byte.

There have been 11 TypeScript builds and 9 Python objects passed. in a synthesized studio format. `globalTools` Read and confirmed the rejection of Scale storage, including the original document and ZIP's full byte, different versions not detected and addiction uncertified extension. The following follows the examples and actual computing information that Studio itself saved. Reapplication of the plugin status and real product storage travel have not been verified.

<a id="2026-11-28--ルーティング専用productionを伴うscale追加保存"></a>
## 2026-11-28 — Additional Scale with routing dedicated Production

In both SDKs, the verified Companion testing and re-binding applied to Scale storage. Track Master only routing dedicated Production 0.7.0 updates the score hash and Manifest production document hash and retains other Production byts and assets. The SDK API reference and the OSTF Tools draft have been updated.

TypeScript builds and all 56 and Python all 45 have passed. Combined by the bits and hashs of synthetic Production, in fixed case 03-05, the rejection was confirmed by the non-subject Company. The next project, the studio. `src/ui/OstfpPreview.cpp` and `globalTools` The name of the production space. `hostData[].data` They confirmed that they were preserved and restored. The following is to verify the retention of this data with both SDKs. The real product storage is not verified.

<a id="2026-11-28--採用takeの候補からostfp再読み込みまでの共通試験"></a>
## 2026-11-28 — Common exam from the candidate to the OSTFP re-read.

`sdk/fixtures/tool-adopted-velocity-cases.json` We added exam examples that modeled the studio’s own area. Through the Section range solution, the conversion of Tick 320 to Score Tick 800 in the clip, the selection of the Take, the preview owner directly to the clip and the first response to the writing, both SDKs check Core and OSTFP one-time storage. Also check out the option Notes and the assets in the package.

TypeScript builds and all 56 and Python all 45 have passed. The following is to match Studio's real computing information with the test API and to examine the conditions that can re-bind routing dedicated Production with Scale storage. This common example is synthetic data, and the travel of Studio products and third-party DAW has not been verified.

<a id="2026-11-28--採用takeの提案をclip一括編集に変換"></a>
## 2026-11-28 — Convert the Take proposal to a clip editing.

Both SDKs have added an API that displays the choice candidates and suggestions with owners to the direct clip writing point designated by the host. Summarize the same post changes into one clip editing, refusing to repeat the same post Notes, not a candidate Note, the original value disconnection, the lack of post and the same address Notes. The test requires the same Note ID before writing, and the existing Core/OSTFP single-save refers to the actual property and original value.

There have been 11 TypeScript builds and 9 Python objects passed. The same Note ID of different Take was divided into different Clips and refused to go to the same Address Note if one side had missed the address and both were directed to the same address. The following is to use the examples of the Take Recruitment close to Studio and make a continued matching test from the candidate solution to the storage and re-download. The return to the actual product is not verified.

<a id="2026-11-28--採用takeの所有区間と編集候補noteの照合"></a>
## 2026-11-28 — Employment Take ownership areas and editing candidate notes.

In both SDKs, the recruitment area was combined with a Note list matching the Track-Clip-Take group and added an API returning the editing candidate in the initial order. Get Note ID, Pronounce StartTick, Pre-Chang and Calculate Value with an existing Range Solution API and keep the Owner and Area in the Result. Specifications and procedures included in the API reference.

There have been 11 TypeScript builds and 9 Python objects passed. It was confirmed that even if the same Note ID is in a separate Take, the original value would not be confused and refused to fail or repeat the list. The following is to verify the candidate and written direct clip response and connect from Studio's Employment Take to one-time saved candidate. The actual product editing is not verified.

<a id="2026-11-28--採用takeをまたぐ編集範囲の分割"></a>
## 2026-11-28 — Take to share the editing range.

The Studio. `src/ui/SectionToolEdits.cpp` provided an example of switching between adopted ranges. Both SDKs now split the requested range into half-open intervals using the Track, Clip and Take ownership supplied by the host. Missing or overlapping ownership returns a diagnostic. Examples appear in the OSTF Tools draft and API reference.

There have been 11 TypeScript builds and 9 Python objects passed. Divisions not dependent on the input order, both ends cut, switching Tick's Notes entered only the following areas, confirmed the diagnosis of failure and repeat. Next, create this input from Studio's Recruitment Take information and connect the note list for each area to the Clip owner of the API. The actual computing and storage of the product is not verified.

<a id="2026-11-28--chordsectionのベロシティ編集範囲"></a>
## 2026-11-28 — The speed of Chord Section.

Fixed Core 5.4.0 `$defs/chord`、`$defs/section` and the studio. `src/ui/SectionToolEdits.cpp` I saw it. Both SDKs solved the Score Tick range from the Chord Section ID and added public API that crossed any edited range. The contract was listed in the OSTF Tools draft and SDK API reference.

There were 10 TypeScript builds and 8 Python objects passed. The whole section, the crossover of the chord and host range, not included ends Notes extract, no crossover, duplicated IDs. In the subsequent research, Studio confirmed that the complex targets would be returned if the recruitment zone was overturned. The next range is to address the clear Take and Clip owners. The return to the actual product is not verified.

<a id="2026-11-28--複数clipのostfpベロシティ保存"></a>
## 2026-11-28 — Save multiple clips of OSTFP velocity

Both SDKs have been added to OSTFP 1.4 single-saving API. Through the existing Companion review and the former ZIP link, check all Clip changes and then reflect the final Score ID in the Manifest. Keep the local asset and re-examine the preserved candidate. The OSTF Tools draft and API references are listed.

TypeScript builds and all 54 and Python all 43 have passed. Two clips reopened changes and matched the original asset with the expected score full byte. The previous ZIP disconnected with the second clip's original value disconnected. The next work is in the studio. `src/ui/SectionToolEdits.cpp` I confirmed it. Chord is the ID and start/duration in the Score, and the Section corresponds to the Tick range of the Selected Section. Since multiple adoption Take areas may cross, range solution and adoption Take choice are verified separately. The return to the actual product is not verified.

<a id="2026-11-28--複数clipのベロシティ編集候補"></a>
## 2026-11-28 — Multi-clip speed editing candidates

TypeScript and Python have added an API that combines the core full byte ID at the time of choice and adds multiple Track/Clip owners' direct Notes to one candidate. Each clip passes through the clear selection and original verification. Repeats or failures of the same owner are refused without returning the candidate. Updated the OSTF Tools draft and API reference.

There have been nine TypeScript builds and seven Python objects passed. Editing two clips, re-testing in modified Score, and if the original value of the second clips is different, the same clips are duplicated. In Python’s first run, undefined return-value references were detected and modified by the typ note delay assessment. Next, connect to the OSTFP storage path and connect to the Studio’s Chord-Section area. The journey of Undo and Multi-Clip storage on the actual product is not verified.

<a id="2026-11-28--studio向けベロシティ編集範囲の解決"></a>
## 2026-11-28 — Solution of the speed editing range for Studio

The Studio. `src/ui/TrackTools.cpp` Combined with the start-up pronunciation Tick and Take choices, from the semi-open Score Tick area and the explicit choice that host solved, the API to return the editing candidate was added to both SDKs. The unset value is kept in null, and the default value for calculation is specified in arguments. Updated specifications and API references.

There have been eight TypeScript builds and six Python objects passed. Acceptance of the initial end, the exclusion of the final, the explicit choice of the empty, the refusal of the unknown ID of the other Take, the separation of the original value null and the calculation value 96. Chord Section’s area solution itself was the responsibility of the host. The following is to verify a summary of the proposals that go to multiple clips and to verify the area response from the Studio side. The re-editing of the actual product is not verified.

<a id="2026-11-28--ostfp-14のscale追加保存"></a>
## 2026-11-28 — Additional Scale of OSTFP 1.4

Both SDKs added Scale to the original ZIP ID and public API to update the Manifest’s Score SHA-256 . We used the existing repackage and re-testing routes and retained local assets. The entries with the Companion document will be refused until the updating terms of dependency are drawn up. External asset and Manifest metadata extensions also apply existing Score editing limits.

TypeScript builds and all 52 and Python all 41 have passed. Re-opened score and asset full byte, the rejection of the old ZIP ID and the rejection of entries with routing dedicated Production were confirmed. The next work is in the studio. `src/ui/TrackTools.cpp` The research and the pronunciation start Tick, edited Take, project and modification processing added to the development plan. Advance the standard value 96 for Studio calculations and the common API that keeps the original value unset. The real product is not verified.

<a id="2026-11-28--利用先優先のapi順序とcoreへのscale保存"></a>
## 2026-11-28 — Use priority API order and save Scale to Core

The studio committee. `d6cb481` I investigated the work tree. Scale synchronization and Note, Chord, Section, Take separate velocity editing were preceded, and the global tool status within Note Division, Global Audio Scope, and OSTFP was recorded in the M6 Development Plan as an API candidate in implementation. The implementation and implementation processes are being carried out before.

Added a single Core Scale Save API to TypeScript and Python. The previous score SHA-256 and the length.`harmony.scales` Keep the work out of the insert. In Python, the internal expression of JSON numbers is normalized into whole numbers and the adding Scale byte lines are combined in both SDKs. TypeScript builds and all 52 and Python all 41 have passed. Next is the scale storage of OSTFP, the speed target range used by Studio, and the tool status in implementation. Travel with Studio products is not verified.

<a id="2026-11-28--scale追加提案の改訂競合検査"></a>
## 2026-11-28 — Scale Additional Proposal Modification and Competition Testing

TypeScript and Python have added a public API to test additional candidates using the hosts keeped modifications and the current Scale layout list. Refuse conflict with existing IDs and inter-region repeat, including additions. The relationship between the existing Scale does not change. The OSTF Tools draft and SDK API reference also listed confirmation of fixed time modifications.

There were seven TypeScript builds and five Python objects passed. The contacting zone was accepted and rejected the unconformity of 1 tick, ID collision, and modification. The next is to implement the storage pathway to keep the core's original byte and the repair guard during storage. Application to Scale's real files and product travel through VST3 are not verified.

<a id="2026-11-28--scale-editorの和声範囲と追加提案"></a>
## 2026-11-28 — Scale Editor’s harmony range and additional suggestions

Fixed Core 5.4.0 `schema/ostf-5.4.0.schema.json` The `$defs/scale` and `spelledPitchClass` I saw it. The test agreement that hosts will deliver between the written semi-open Tick area and the harmonious context between it is listed in the OSTF Tools draft. With the open API of TypeScript and Python, you will test the formats and range of additional series with only the required items of the standard Scale. Core's hereditary scheme has not changed.

There were seven TypeScript builds and five Python objects passed. Accepted the Scale matching the end of the area and rejected a sequence, repeated ID that exceeds the range of 1 tick, which does not include the interval of 0 of the main sound. Next, the competition with current modifications and existing scales and references will be matched on the host side and implement a pathway to determine the additions. Replacement and deletion, individual targets, Scale proposals through VST3, the actual product editing processes are not implemented or not verified.

<a id="2026-11-28--ベロシティ提案を取得するvst3試作abi"></a>
## 2026-11-28 — Get the VST3 test ABI for the speed proposal

The OSTF Tools draft added IID for the proposal, optional snapshots JSON, and host-owned output buffer rules. The C++ SDK `readVelocityProposal` And anonymously implemented Windows VST3. The minimum host gets two suggestions in the choice you expect, and another option. `kResultFalse` I confirmed it.

We rebuilt anonymous modules and hosts with LLVM-MinGW. The offline distribution test was at end code 0 and both SDK were able to check the proposals obtained from the native VST3 and re-load the stored OSTF and OSTFP to each other to match the full bit of Score. Real product connectivity with Velocity Shaper, DAW’s Undo, Scale Editor’s proposal contracts and real product travel are left work.

<a id="2026-11-28--ベロシティ提案の試作json契約"></a>
## 2026-11-28 — Speed Proposal for JSON Contract

In the OSTF Tools project, a change sequence of up to 65,536 bytes has noted ID, prior and after changes. Added public decoder to TypeScript and Python. Repeated Notes IDs and the Added Modification Information by the Tools are rejected, and the choices and modifications held by the Host are matched with the existing confirmation pathway. We have described the use of SDK API references.

TypeScript builds and all 51 and Python 40 have passed. In an anonymous Windows VST3 offline distribution test, both SDKs were able to decode JSON proposals and re-download OSTF and OSTFP each other. The following is to verify the editing interface of VST3 that carries this data contract and the editing path in the corresponding Studio Building.

<a id="2026-11-28--windows-vst3プローブのロード初期化診断"></a>
## 2026-11-28 — Windows VST3 Prometheus Load and Initialization Diagnosis

`sdk/cpp/tests/tools_vst3_loader_win.cpp` The charging, initialization and termination processing was replaced by a clear call. Traditionally, these processing could be ignored when the assertion was disabled. It distinguishes the failure of loads and lifecycles from the result of non-response plugins, which are listed in the OSTF Tools draft and C++ SDK README.

With LLVM-MinGW and JUCE 9.0.5 VST3 header `NDEBUG` I made the building. Anonymous modules were successful with one compatible, usually one, and the non-existent modules returned Windows error 126 and end value 4. The existing Studio-made Scale Editor and Velocity Shaper can be loaded, but the common IID viewing continues. `tresult 1` I returned it. The following real product verification requires a Studio Building that publishes a common IID. The delivery of the editing proposals through VST3 was not verified.

<a id="2026-11-28--配布sdk間のベロシティ編集往復"></a>
## 2026-11-28 — Distributed speed between SDKs

`tools/check_installed_sdk_clis.mjs` So, the installed Python SDK also delivered the same score, OSTFP 1.4 and test proposals and saved both formats. We opened output with TypeScript and Python to each other, and confirmed that the full byte of Score matched the expectations. During the OSTFP storage, both SDKs used the identification information of the pre-save list.

The offline distribution verification that specified anonymous Windows VST3 flow was end code 0. Capacity negotiations and existing distribution CLI tests have also passed. The test range was added to the OSTF Tools draft and C++ SDK README. The following is to check the common IID response with the Studio-made tool. Proposals presented by the actual product, scale editing, and travel with third party DAW are not verified.

<a id="2026-11-28--匿名vst3の操作交渉からホスト側保存まで"></a>
## 2026-11-28 — From anonymous VST3 operating negotiations to host-side storage

`tools/check_installed_sdk_clis.mjs` After negotiating capacity in anonymous Windows VST3 descriptions, we added a test to apply common velocity editing proposals from the TypeScript host. Save OSTF single and OSTFP 1.4 and reopened Score matched the full bit both expected. In OSTFP, the identification information of the preserved list was transferred to the preserved API. In the OSTF Tools and C++ SDK README, the hosts were to provide a test proposal.

The offline distribution verification that specified anonymous flow has passed. Both SDKs verified capacity negotiations and existing CLIs, and the storage journey was carried out in a TypeScript installation environment. The routes, scale editing, and travel with the real product tools to submit proposals through VST3 are not verified. The following is to check the findings in the Studio Building that publishes a common IID.

<a id="2026-11-28--インストール済みsdkでのvst3能力交渉"></a>
## 2026-11-28 — VST3 capacity negotiations on installed SDK

`tools/check_installed_sdk_clis.mjs` To that, the Windows Anonymous VST3 Prolove added a distribution test to transfer the description returned to both SDKs. npm distribution and wheel off-line reconstruct and isolate install, and both SDK modified 1 option note for speed operations agreement and,`edit-transaction` I confirmed the inappropriation if not. The existing distribution CLI test has also passed. The method of re-execution is described in C++ SDK README.

The studio’s investigation did not confirm the publication of the common IID to the current source. The project was carried out within the OSTF repository. Next, prepare a building to publish the common IID on the Studio side and check operating negotiations and editing travel.

<a id="2026-11-28--vst3能力記述子のsdk検証"></a>
## 2026-11-28 — VST3 Capacity Descriptor SDK Verification

TypeScript and Python have decoded the capability descriptors received in the discovery as UTF-8 JSON, adding a public API to test 65,536 byte upgrades, modifications and operations, objects and necessary features. The existing capacity can be tested and data transferred to negotiations. The contract was listed in the OSTF Tools draft and SDK API reference.

There have been six TypeScript builds and four objects passed by Python 3.13.9. Windows's anonymous VST3 flow was able to verify the scripts with TypeScript and negotiate the speedity editing for modified 1 choice note. Common IID implementation, rebuilding and editing of real products are not confirmed. Next, check the same path in the studio-side corresponding building.

<a id="2026-11-28--vst3プラグイン側の記述子応答"></a>
## 2026-11-28 — VST3 Plugin Side Description Subject Response

C++ to SDK `writeToolDescription` Add and return the capacity description from the interface obtained with a common IID, with the OSTF Tools draft `sdk/cpp/README.md` I have written it. Requirements of the required size, unwritten in case of lack of capacity, accurate copies of length, argument and size refusal were confirmed in the process test. The anonymous VST3 was reconstructed with the LLVM-MinGW and JUCE 9.0.5 co-packed header, and the Windows host identified one tool and one normal component.

The following is to connect the common IID and described sub-response with the Studio made VST3 component of a different repository. This test is aimed at anonymous modules, and the rebuilding, operating negotiations, and editing of Studio products are not carried out.

<a id="2026-11-28--vst3発見診断の段階別表示"></a>
## 2026-11-28 — VST3 diagnosis of the phase.

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` And with Windows Prolove, IID scan, scan size, and copy can be distinguished. IID at the meeting. `kNoInterface` It is a normal non-response and if the same value returns during the description sub-requisite, it is an error to obtain. This is recorded in the OSTF Tools draft.

LLVM-MinGW and JUCE 9.0.5 built C++ process test and Windows flow with VST3 header. The inprocess exam and anonymous real load exam passed. The existing Windows Scale Editor and Velocity Shaper are both described before subscription. `queryInterface` and `tresult 1` I returned it. The current source of the Studio has verified the IID for the existing ProjectScales in the Scale Editor. Next, prepare a path to publish the common IID to the VST3 adapter on the side of the Studio and verify operating negotiations and editing routes in the corresponding building.

<a id="2026-11-28--windows版studioツールのiid照会"></a>
## 2026-11-28 — Windows Studio Tools.

`sdk/cpp/tests/tools_vst3_loader_win.cpp` Repaired and listed the audio class of the VST3 factory to allow us to view the common IID.`--fixture` Therefore, one tool for the test and one common component are required. The existing LLVM-MinGW and JUCE 9.0.5 of the Studio side were built with a VST3 header, and the test module passed.

The local Windows Scale Editor and Velocity Shaper both were able to generate audio classes from the factory. It is a common IID processing for both of them. `tresult 1` I couldn’t get it back, and it was not found as a tool. Next, the Studio side component follows the path to publish the IID of the draft and verifies operating negotiations and editing routes in the corresponding building. The actual product is not verified.

<a id="2026-11-28--deflate圧縮した履歴スナップショット"></a>
## 2026-11-28 — Deflate Compressed History Snapshot

`tools/check_native_draft_schemas.mjs` It added a history example of OSTFP 2.0.0-draft.1 that only deflates Scores in the Python standard library. Restored the full byte and ID of both SDKs compressed ZIPs, confirmed the acceptance of equal values and rejection of the entire ZIP, the total after-deployment, each upper limit of members, and the lack of one unit. The common verification that specified the generating schemes, Ajv 2020, and Python 3.13.9 was the end code 0. D6-103 describes how to count when compression.

In the subsequent study, the studio found that there were Windows Scale Editor and Velocity Shaper VST3 bandages on the side. The current minimum host requires a fixed two-class configuration for the exam. List the class of the real product band to make it possible to view the common IID, then check the discovery and editing journey. Real product band loads and editing routes are not implemented.

<a id="2026-11-28--試作履歴スナップショットのzip上限"></a>
## 2026-11-28 — Test history of snapshots ZIP upper limit

`tools/check_native_draft_schemas.mjs` We added limit tests for history snapshots in prototype OSTFP 2.0.0-draft.1. With the outer limits held constant, both SDKs could restore the inner ZIP when its actual total bytes, expanded bytes and member count were used as the limits. Lowering any one limit by one yielded `SDK.RESOURCE_LIMIT` became . The D6-103 and SDK API references described the boundary conditions.

The common verification that specified the generating schemes, Ajv 2020, and Python 3.13.9 was end code 0. This ZIP history is a test example of stored, and the following applies the same conditions to history including compressed members. The real product DAW and Studio-made tools are not verified.

<a id="2026-11-28--履歴スナップショット復元の拒否条件"></a>
## 2026-11-28 — Rejection of the history of Snapshot Recovery Conditions

`tools/check_native_draft_schemas.mjs` The two SDK joint verification, single core, OSTFP 1.4.0 and declared history, test version and declared history, actually standard version ZIP, snapshot recovery API `SDK.UNSUPPORTED_FORMAT` I confirmed that he refused. Supported test ZIPs can be restored with full bit, and the outdoors history can also be kept at the stage of opening the external package. Updated the D6-103 and SDK API reference.

The common verification that specified the generating schemes, Ajv 2020, and Python 3.13.9 was end code 0. Next, the test snapshot recovery ZIP upper limit is matched by the limit value. Real product DAW and Studio-made tools have not been verified.

<a id="2026-11-28--d6-103履歴復元の形式版対応表"></a>
## 2026-11-28 — D6-103 History Recovery Format and Version Response Table

`spec/6.0/DECISIONS.md` In fixed OSTFP 1.4.0 transition and OSTFP 2.0.0-draft.1 snapshot recovery path recorded.`tools/check_native_draft_schemas.mjs` To the same trial ZIP fully restored byte with both SDK snapshots API and added cases to refuse in the transitional original API. The common verification that specified the generating schemes, Ajv 2020, and Python 3.13.9 was the end code 0.

The following is to verify the species differences and version differences rejection cases directly for Snapshot API. Real product DAW and Studio-made tools have not been verified.

<a id="2026-11-28--sdk配布物の保存前照会とd6-103履歴照合"></a>
## 2026-11-28 — SDK distribution storage pre-view and D6-103 history record

`tools/check_sdk_distribution.mjs` In npm and wheel reconstructed and installed offline in the isolated environment. Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 and setuptools 77.0.3 used. With both SDK’s public API, the same OSTFP 1.4 received the same SHA-256 length and empty review results. Validator, PCM audit, extract, transfer, Render audit, recovery and existing output protection also passed through the distribution CLI. The first time failed in the sequence of the existing build dependency read limit, and the next further test by Python upper limit arguments. Access was switched to approved execution, the upper limit was modified to the keyword argument and run again.

`sdk/API_REFERENCE.md` And the studio coordination specifications listed the use of preservation examples and the revision confirmation when written by the host. The D6-103 was the external history identifier testing and the independent format, version and upper limit testing of the internal ZIP at the time of restoration. Next, fill out the corresponding version of each recovery route and the corresponding test response table. Real product DAW and Studio-made tools have not been verified.

<a id="2026-11-28--ostfpベロシティ編集の保存前照会"></a>
## 2026-11-28 — OSTFP velocity editing preservation

`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` and `sdk/API_REFERENCE.md` It has been added to the OSTFP 1.4 preservation. by TypeScript. `inspectOstfpVelocityEditScope` and Python. `inspect_ostfp_velocity_edit_scope` The storage and use the Common Company Decision to return archive identification information, the entire Manifest re-confirmation flag, and the reason for each document. When stored, the value prior to the target selection and change is checked again.

TypeScript builds and all 50 and Python’s all 39 have passed. Combined the routing-specific synthetic examples and fixed 5.4.0 examples 03 to 05 reviews.`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` We have added the host side procedure. The following is the public API verification from installed distribution and the D6-103 history documentation. Real product DAW and Studio-made tools have not been verified.

<a id="2026-11-28--ostfpベロシティ編集を阻む文書の診断"></a>
## 2026-11-28 — OSTFP velocity diagnoses document blocking editing

Fixed 5.4.0 for example 03.04.05 and `docs/PACKAGE_AND_MIGRATION.md` See the Renderer Alternative Rules. The two SDKs are stored. `SDK.UNSUPPORTED_FORMAT` In addition, the documents, roles and reasons required to be confirmed were returned to the Manifest order. Expression for example 03, Audio Region for example 04, DSP for example 05, retaining render alternatives and supplementary documents were combined in a common vector.

There were five builds in TypeScript 5.9.3 and three objects in Python 3.13.9. Supported routing dedicated Production is also confirmed to be stored as usual. The reconstruction of the distribution, re-rendering and re-rendering of the existing render, and verification of the actual product VST3 have not been carried out.

The following is to consider whether the diagnosis can be obtained in a read-to-read special review before storing, so that the study can separate the description and confirmation operations.

<a id="2026-11-28--ostfpベロシティ編集でルーティング専用productionを再束縛"></a>
## 2026-11-28 — OSTFP velocity re-binding the routing dedicated Production in editing

Fixed 5.4.0's Production 0.7.0's score reference was verified. On both SDK's OSTFP 1.4 editing routes, Track and Master only supported Production without device send or other Companion. After the change, it reflects SHA-256 in Production and updates SHA-256 in modified Production to Manifest. Asset keeps the same job.

In both SDKs, the synthesis of the same configuration was confirmed to keep byts and assets other than the Score pin of Production. In fixed cases 03.04.05 the configuration with Expression, Portable DSP and Keep Renderer alternatives was rejected. Exam 04.05 re-examined the upper limit of the examination in accordance with a fixed case. TypeScript 5.9.3 builds and all 50 and Python 3.13.9 all 39 passed. The following is to clarify the possibility and necessary evidence of updating on Production’s running device and existing render, Expression and DSP.

<a id="2026-11-28--トップreadmeを英語日本語で提供"></a>
## 2026-11-28 — Top Reading in English and Japanese.

Readme in English, Japanese version. `README.ja.md` and linked to each other. We placed the SVG button in the repository to the existing support and GitHub Issues at the beginning of both pages.

<a id="2026-11-28--githubトップreadmeを規格開発の案内に更新"></a>
## 2026-11-28 — Updates GitHub’s top README to the Standard Development Guide

The OSTF 6.0 is under development and the parallel development of API and SDK is described in README. The current standard draft, SDK materials, and Studio co-ordinate materials have been prepared and the same support site for Buy Me a Coffee as the OSTF Studio and the OSTF Repository’s public Issues link.

<a id="2026-11-28--companionのないostfp-14へ選択ベロシティを保存"></a>
## 2026-11-28 — Save the selection speed to OSTFP 1.4 without Companion

In both SDKs, we used the existing package editing routes and added an API to select OSTFP 1.4 without Companion to the Clip Note to write velocity changes. Combine the original ZIP ID, the target Note core value, and output score SHA-256 to keep the actual asset. Read the ZIP output and return it. If the original ZIP ID is old and if the re-binding conditions have an uncertain Companion.

The package from common Core examples, edited Score expectations, Manifest’s Score pin, asset, and the old original rejection were confirmed in both SDKs. In fixed case 03 confirmed the rejection of Companion. TypeScript 5.9.3 builds and all 50 and Python 3.13.9 all 39 passed. Real product VST3, OSTFP 6.0 testing, distribution rebuilding has not been carried out.

The following is to arrange the conditions in which Production, Expression, and Portable DSP changes of play affect dependent data, or to fix each case. The proof processing of the history of D6-103 is also ongoing.

<a id="2026-11-28--単体coreベロシティ編集をpythonに実装"></a>
## 2026-11-28 — Install Core velocity in Python.

Python has also added a public API to update only the target tokens, matching the original value, velocity range and deviation of the selected clip note. It used common input and output in TypeScript and Python to confirm the full byte of 5.4.0 and 6.0 trials, the file storage and re-download of 5.4.0, and the re-application refusal on the old original values. Save the index list of unselected notes. Node 24.19.0 has passed four TypeScript objects and all 38 Python 3.13.9.

In the preservation of OSTFP, the draft recorded the conditions for re-connecting dependency pin from Score to Active Document. The following is to see the existing package editing processing and verify confirmation and re-binding from compatible Companion configuration. TakeGroup, real product VST3, studio real machines and distribution materials have not been rebuilt this time.

<a id="2026-11-28--選択ベロシティを単体coreに保存して読み戻す"></a>
## 2026-11-28 — Save and read the speed in a single core.

Using the Core example that does not use Studio-indicated metadata, it added a process to TypeScript to write the velocity of the clip note immediately. Track, clip notes and original values. The specified values are replaced by the token, the unidentified values are updated in the standard field insert, and other byts, including the index list of the unselected notes, are retained.

TypeScript 5.9.3 builds and all 49 passed. Fixed 5.4.0 output was saved and read back into a temporary file, and test Core output was also compared. We refused the reapplication of the original value. Python support, real product VST3, third-party DAW real machine, TakeGroup and OSTFP storage, distribution rebuilding has not been carried out.

The following is to arrange the path to generate the same Core editing results in Python and the conditions to match the dependency pin when the score changes in OSTFP. The history of D6-103 is also re-edited.

<a id="2026-11-28--windowsの最小ホストで試験用vst3を実ロード"></a>
## 2026-11-28 — Download VST3 for Test with Windows's Minimum Host

Added a C++ test module and Windows loader that does not link to Studio. Clang 23.1.6 and JUCE 9.0.5 are packed with the Steinberg header, separate static links and open Windows modules from the loader. `GetPluginFactory` I called him. They generated two classes of factory and obtained a candidate declaration from one class that meets the common IID, excluding the normal class. He passed through the release of Androde.

Test discoveries are confirmed by ABI, DAW's band search, playbus, editing through VST3, and Undo, the real product operations, the rebuilding of the distribution is not carried out. The following is to verify the editing confirmation and storage journey to the standard Core of a third party score with independent input. There is also evidence for the re-publishment of the D6-103 history.

<a id="2026-11-28--ostf-toolsのvst3発見abiをcで試作"></a>
## 2026-11-28 — OSTF Tools VST3 Discover ABI in C++

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` to try it,`FUnknown` In accordance with the calling terms, the discovery interface, the host side reading processing with a maximum limit has been implemented. The project also listed the upper limits of the UTF-8 capacity declaration, buffer ownership, size checking, and treatment in case of capacity deficiency.

With Clang 23.1.6 and JUCE 9.0.5, the Steinberg header built and conducted the C++17 test without linking the Studio console. Successful copies, length unconformities, 65536 bytes exceeding, unresistant IIDs, reference releases were confirmed. The first dynamic link was run again with a static link because the DLL was missing when running. Real load of the VST3 modules, real product editing confirmation, distribution rebuilding has not been carried out.

The following is to check the discovery between the test VST3 module and the minimum host, and then verify the editing and storage of third-party scores. There is also evidence for the re-publishment of the D6-103 history.

<a id="2026-11-28--ostf-toolsの能力交渉を両sdkで照合"></a>
## 2026-11-28 — The OSTF Tools capacity negotiations are combined with both SDKs.

We added capacity negotiation and testing IID to Python’s public entrance. The TypeScript side changed the same operating ID to return once and updated the design and Studio coordination specifications. Maximum common revision, target range, host needs, duplicate operating ID and lack of common version were combined in six cases of JSON. TypeScript 5.9.3 has been formally built with three objects and one objects in Python 3.13.9. Native VST3, Python editing transactions, distribution rebuilding has not been carried out.

Next is the C++ discovery ABI and third-party creation Score editing results. There is also evidence for the re-publishment of the D6-103 history.

<a id="2026-11-28--studio向け連携仕様と対応状況を公開ブランチに収録"></a>
## 2026-11-28 — Studio coordinates and responds to public brands.

`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` I added it. Fixed 5.4 and 6.0 testing identification, SDK version, operational implementation and verification range, and the Studio side compiled a formula that recorded the use commitment and actual results. The study integration policy can be seen. SDK implementation and Studio side sources have not changed.

<a id="2026-11-28--ostf-toolsの選択ベロシティ編集を参照実装"></a>
## 2026-11-28 — Select the OSTF Tools to edit speed.

Fixed 5.4.0 `SDK_CONTRACT.md` See the proposals, confirmations and Core’s speed and speed deviation and add a memory host to TypeScript that deals with 1 Take. The host's choice of ownership, standard modification, original value, and the end point of deviation to be kept, check and retain, and repeat the modification at the time of confirmation. Returning the fixed batch in one end.

It was built with TypeScript 5.9.3 and passed two capacity selection and editing objective tests. Unselected notes, separate hosts, competition, invalid endpoint, canceled and consumed handles were rejected. Native VST3, Python, Permanence, Scale Editing, and Real Product Travel are not verified.

Next is the discovery of C++ and the implementation of the joint agreement between ABI and Python, and the third-party Score using the storage journey. There is also evidence for the re-publishment of the D6-103 history.

<a id="2026-11-28--第三者dawとstudio製ツールの受け入れ条件"></a>
## 2026-11-28 — Third party DAW and Studio-made tools acceptance conditions

With the new OSTF and OSTFP created by third-party DAW, M6 added a test using the actual product’s Scale Editor and Velocity Shaper directly through the Studio console. It is not dependent on the origin of the song or Studio's unique metadata. The code defined the scale established in the Studio to read back, speed confirmation and reopening of the tool configuration of Undo, OSTFP. Real products and unknown native VST3 tests are not verified. This change is a specification and acceptance condition, and the operation is confirmed until the choice of the ability of the existing TypeScript Mock.

<a id="2026-11-28--ostf-toolsの任意契約をm6へ追加"></a>
## 2026-11-28 — Add any contract of OSTF Tools to M6

on the studio side. `docs/OSTF_TOOLS.ja.md` to join them,`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` The capacity negotiations, VST3 common IID testing, selective editing and play processing, host confirmation, and Underto, the production session preservation policy. Fixed 5.4.0 SDK contracts use the proposals and fixed boundaries. TypeScript reference implementation added trial IID and capacity selection, and verified the IID viewing, version, operation, subject, and required features selection, and the exclusion of non-resistant classes with the Studio non-dependent Mockhost. TypeScript builds and objective tests have passed.

The following is to connect the editing transactions to a common contract and to gradually set up VST3’s C++ ABI header, real binary’s minimum host test, and Python’s response range. Discovered and verified in the Native VST3 Undo was not implemented, not verified. Proof arrangements for the D6-103 Generation Reproducibility re-publishment are left as a continued item.

<a id="2026-11-28--履歴zipを明示的に開く際の形式版検査"></a>
## 2026-11-28 — Examination of formats and versions when opening ZIP.

In the transition results from example 03, the identifier stored non-ZIP, declared and internal versions of different ZIPs, and ZIPs declared as non-requested versions each. Both SDKs uploaded the external package and ⁇  the history ID missed in the 5.4 projection of active state. In the original repair, each. `SDK.INVALID_PACKAGE_HEADER`、`SDK.INVALID_MANIFEST`、`SDK.UNSUPPORTED_FORMAT` I returned it.

We conducted a common test of Node 24.19.0, Python 3.13.9 and Ajv 8.17.1. There are no changes to SDK and distribution. The following is to respond to the conditions that the remaining work of D6-103 can re-publish the Generation Reproducibility, which has been evacuated into history, to the active state, with the available fixed examples.

<a id="2026-11-28--履歴zipの独立した上限と原本復元投影を照合"></a>
## 2026-11-28 — Independent upper limits of ZIP and original recovery and projections.

In fixed 5.4.0 case 03 transition results only changed the title of Manifest and transferred the same OSTFP to both SDKs. The recovery result coincided with fixed case 03 and full byte. Projections to 5.4 retained the current title and removed history and transition references from output Manifest, reporting the subject history ID. Keeping the external top limit, lowering each top limit of the archive manager, developer and members of the ZIP history individually, both SDKs will be restored. `SDK.RESOURCE_LIMIT` and refused it.

We conducted a common test of Node 24.19.0, Python 3.13.9 and Ajv 8.17.1. There are no changes to SDK and distribution. The following is to compare the operations that even the hash and length are the right history members, which require the verification of the form or version of the entrance.

<a id="2026-11-28--d6-103の継承所有履歴投影の対応付け"></a>
## 2026-11-28 — D6-103 inheritance, ownership, history and projecting.

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md`The prototype Manifest change inventory and the observed migration, projection and original restoration results were mapped to D6-103. Shared tests now cover a standalone Core history entry, incorrectly using its ID as a migration source, and a case-folded name collision between history and active members. Ajv 8.17.1 accepted all three structures. Both SDKs on Node 24.19.0 and Python 3.13.9 accepted the Core history and reported the last two as `SDK.INVALID_MANIFEST` and refused it. There are no changes in SDK and distribution.

The following is to verify the independent upper limit when opening the ZIP in history and the test that does not confuse the original recovery and current state projections with a common input.

<a id="2026-11-28--十進時間比較の対応版と正式採用条件"></a>
## 2026-11-28 — 10 hours comparison and formal application conditions.

The D6-104 and SDK references recorded compatibility with the compatible version, interpretation of numbers, and existing Generation Exchange 1.1. The public test API of both SDKs is fixed 5.4.0 and `6.0.0-draft.1` Score, different formats or uncertain official version of the letter line. `6.0.0` and `SDK.UNSUPPORTED_FORMAT` and refuse it. Add examples of testing at the time the official version identifiers are established.

The two SDK's joint tests confirmed the acceptance of two corresponding versions and the refusal of different formats and non-responsive versions. It passed a common test with 45 builds of TypeScript, 36 Python and AJV 8.17.1. The rebuilding of the distribution is not carried out.

Next to the D6-103 recruitment judgment, test Manifest's history and active document responsibilities, 5.4 project conditions, and verified evidence.

<a id="2026-11-28--十進visit時間比較の公開試作api"></a>
## 2026-11-28 — The time comparison of the public API.

`compareDraftVisitDurationLimit` and `compare_draft_visit_duration_limit` Added to the public entrance of the package. Select the original score and selected Offer, the maximum byte limit for each document, and the limited Visit range. The D6-104 and SDK API references listed call examples and diagnoses. The existing fixed Generation Exchange 1.1 relations and time determinations are as usual.

Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 and Ajv 8.17.1 have passed a joint test of TypeScript buildings with 45 and Python 36. The same ten-degree limit input confirmed the test and existing match differences, and the document size upper limit of the public entrance and the upper limit field failure were also checked.

With setuptools 77.0.3 Python wheel rebuilt npm distribution with fixed TypeScript and installed off-line into the isolated environment. The public decimal API of both distribution was 0.96 seconds, and the existing distribution CLI test was successful. Distribution information is local. `artifacts/sdk-distribution-wB0YGq/verification.json` is there.

The following is to arrange the compatibility conditions that are inherited in the official version of the public trial's range and on the decimal comparison of D6-104.

<a id="2026-11-28--厳密なvisit分割のテンポ境界と件数上限"></a>
## 2026-11-28 — Strict Visit Division Rate Limit and Top Number Limit

Following the fixed 5.4.0 interval switching time rate re-evaluation, six common entries were added to the Visit route for decimal time comparison. Multi-tempo real time 0.97 seconds and the upper limit straight below, the starting rate in the latter half zone is missing, the first tempo is set to start at the same time with the partial range, and both SDK's judgment for the limit between 128 and 129 areas was consistent. TypeScript has improved to explore the pace first applied to the selection range for two minutes.

It passed a joint test, including TypeScript build and 45 tests, 36 Python tests and AJVs. Connections and rebuilding of the existing public Offer connections are not carried out.

Next, we will prepare a contract that will clearly choose the decimal comparison in the trial SDK and implement a call pathway that can be distinguished from the existing fixed 1.1 API.

<a id="2026-11-28--visitとテンポマップを十進時間比較に接続"></a>
## 2026-11-28 — Connect Visit and Tempo maps to a decimal time comparison

In both SDK internal trials, I performed a JSON test of Score once and made it possible to re-use the reading of the original number tokens. In accordance with the rules of fixed 5.4.0 limited Visit and Generation 1.1 half-open intervals, we selected the source range from the Performance Tick range within a single Visit, and implemented processing that is divided by each pace limit to a rigorous calculation.

With the common input of both SDKs, Visit confirmed the total 1.21 seconds, upper straight below, partial range 0.605 seconds, and visit limit rejection of entry. A joint test, including the official build of TypeScript and AJV, was carried out. All different language tests, rebuilding of the distribution, and connection to the public Offer API have not been performed.

The following is to verify the pace changes in Visit, the lack of starting pace, and the excess of intervals after division individually on this path.

<a id="2026-11-28--複数テンポ区間の厳密な時間積算"></a>
## 2026-11-28 — Multiple time intervals.

Both SDK's D6-104 trials were expanded to the timing of the selected multi-tempo range. With a maximum of 128 districts, the agreed cumulative molecule and divider and final comparison crossover was limited to 2048 bits. In total input, the 1.21 second upper limit was just below the upper limit, exceeding the accumulated number top limit, and verified the exceeding of the range number. A joint test, including the official build of TypeScript and AJV, was carried out. The behavior and distribution of the Public Offer API has not changed, and all language tests have not been performed in this project.

Next, we will summarize several JSON tests and consider the connection between the selected areas from the general Visit and tempo map processing.

<a id="2026-11-28--単一テンポ区間の厳密な時間比較"></a>
## 2026-11-28 — Strict time comparison of one rate.

As a D6-104 trial, it added processing to the TypeScript and Python’s Generation Exchange to compare the real time between the selected single-tempo range from the original JSON number in total number ratio. More than 2048 bits. `SDK.NUMBER_RANGE` I return it. The existing public Offer comparisons continue to use traditional numerical interpretations.

With six input based on fixed Generation 1.1 both SDK test results matched the independent decimal logical processing. The two SDK’s common rejection cases against excessive crossover have also passed. A common test, including TypeScript 5.9.3 builds and 45 builds, Python 3.13.9 36 builds, and Ajv 8.17.1 passed. The rebuilding of the distribution is not carried out.

Next, we extend this method to the accumulation between multiple tempo zones and verify the accumulation limit and diagnosis.

<a id="2026-11-28--元のjson数値を取得する十進比較基盤"></a>
## 2026-11-28 — The original JSON number is based on the comparison.

D6-104 is a decimal comparison of TypeScript. `json.ts` and Python. `_json.py` It added internal processing to convert specific numbers from the original JSON into total proportions. Go through the existing JSON test and check the scale top limit. The two SDK's common input performed six cases of small numbers, index listings, letters and missing passes, and excessive scales. We have performed a joint test with the TypeScript build. Connection and rebuilding of distributors to the Public Offer API has not been carried out.

The following is to use this total number ratio to implement the test time limit comparison between a single zone and the diagnosis if the accumulation result exceeds the performance maximum.

<a id="2026-11-28--offerの十進数比較と既存sdkの互換性を評価"></a>
## 2026-11-28 — Comparison of Offer's Decimal Number and Compatibility of Existing SDKs

The public Offer and independent decimal logical calculations were compared with six input based on fixed 5.4.0 Generation 1.1. Node 24.19.0, Python 3.13.9 and AJV 8.17.1 have been tested. The upper limit. `0.96` And, at 0.3 BPM, two cases of the maximum 200 seconds will become the maximum just with a rigorous ten-degree calculation, and in both current SDKs `incompatible` It became. The remaining four cases agreed.

The D6-104 recorded the conditions for keeping the behavior of the existing 1.1 API and introducing strict comparisons on the test 6.0 side. There are no changes to SDK and distribution. Next is the processing to obtain the original JSON numeric tokens limited and the design of numeric execution upper limits and diagnosis.

<a id="2026-11-28--分数bpmとoffer上限の数値境界を照合"></a>
## 2026-11-28 — The score limit of the BPM and Offer.

Fixed 5.4.0 `docs/COMPLETE_MANUAL.md` Time and Generation 1.1 `#/$defs/EngineOffer/properties/maxDurationSeconds` I saw it. In 187.5 BPM, the 750 Tick's 0.25 seconds with the next binary64 upper limit, and in 62.5 BPM, the 960 Tick's 24/25 seconds with the two binary64 upper limit, compared in public Offer review. Node 24.19.0 and Python 3.13.9 both SDKs matched five cases, and a common test, including Ajv 8.17.1, passed.

The Ten Commandments. `0.96` The current SDK recorded cases that were lower than the mathematical second number of the same record in D6-104. SDK and distribution are not changed. The following is to compare the existing behavior and compatibility when taking the BPM and the upper decimal interpretation in the same input.

<a id="2026-11-28--テンポが欠けたvisit区間のoffer判定を統一"></a>
## 2026-11-28 — The time is missing, the offer of the Visit area is united.

Fixed 5.4.0 `docs/COMPLETE_MANUAL.md` See the time change rate re-evaluation. Traditionally, when the known area first exceeds the upper limit, before checking the pace gap between the latter areas. `incompatible` I got it back. Both SDKs first match the start rate of all areas included in the selection range, and if they include unknown areas, not in connection order. `unconfirmed` I return it. There are no changes in form and public API.

The two unknown intervals in the front and back of the tempo and the part range that starts with the same Tick as the first tempo indicated, were confirmed by both SDK’s public API. Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 and Ajv 8.17.1 have passed TypeScript Build with 45 tests, 36 of Python, and common tests. The rebuilding of the distribution is not carried out.

The following is the accuracy of the time limit, including the score tempo, and the number limit for both SDKs.

<a id="2026-11-28--offerの実時間をvisit内の複数ソース区間で照合"></a>
## 2026-11-28 — The real time of the offer is matched between multiple sources within Visit.

Fixed 5.4.0 `docs/COMPLETE_MANUAL.md` See the Visit Connection and Range Rate Review and the Half-Open Interval in Generation 1.1. We linked the source order and the opposite two areas, and added examples including pace changes to the public Submit Offer. In both SDKs Node 24.19.0 and Python 3.13.9, if the total 1.375 seconds and the partial range of 0.75 seconds are equal to the upper limit, no time limit is indicated and the total upper limit is lowered to 1.3749 seconds. `incompatible` It became. A joint test, including the test core structure, was passed in Ajv 8.17.1. There are no changes in SDK and distribution.

The following is to verify the judgment if the pace cannot be solved at the front of the source area, by fixed standards and public Offer.

<a id="2026-11-28--generation-exchangeの半開区間とvisit境界の検証"></a>
## 2026-11-28 — Generation Exchange half-open interval and Visit limit verification

Fixed 5.4.0 `schema/ostf-generative-music-1.1.schema.json#/$defs/PerformanceTickRange` See the half-open interval. Three boundaries have been added to the joint entry of Public Submit and Offer. In both SDKs in Node 24.19.0 and Python 3.13.9, the range that touches the Visit end and the range that starts from the beginning of the following Visit is less than 1 Tick for time limit. `incompatible` It became. Visit to the border. `unconfirmed` I ⁇  it. A common test, including Ajv 8.17.1, was passed. There are no changes to SDK and distribution.

The following is the range that includes multiple segments and pace shifts within Visit, matching the real-time accumulation and the limit of the Offer.

<a id="2026-11-28--d6-104の継承条項と両sdkのvisit検査を整理"></a>
## 2026-11-28 — D6-104 Hereditary Conditions and both SDK Visit Examination

Fixed 5.4.0 Core Limited Visit, Document Resource Binding, and Generation Exchange 1.1 anchors supported the inheritance, verified behavior and residual work of D6-104. Both SDKs transferred the limited Visit sequence check to a common verification code, making it available from the preparation of the trial session, fixed 0.7 event location checking, and Generation Exchange range solution. The structure of the file and public API has not changed.

TypeScript 5.9.3 builds, TypeScript 45 and Python 36 passed. In the joint tests of Node 24.19.0, Python 3.13.9 and Ajv 8.17.1, the public Submit's sequence number resolved and the failure unsolved. The distribution is not rebuilt after this change.

The following is when the non-zero Performance Tick range in Generation Exchange fits the Visit limit and compares the fixed standard and SDK judgment if it crosses the limit.

<a id="2026-11-28--visit順序修正後のオフライン配布検査"></a>
## 2026-11-28 — Offline distribution check after visit order modification

`tools/check_sdk_distribution.mjs` It was run in Node 24.19.0, TypeScript 5.9.3, Python 3.13.9 and setuptools 77.0.3 npm archives and Python wheel rebuilt and installed offline in the isolated environment. In both CLI validator, PCM audit, extract, transfer, Render audit, restoration, and existing output non-writing were confirmed. The local. `artifacts/sdk-distribution-UzNTIV/verification.json` Identification of the distribution.

The following is to address the time and reference adoption judgment of D6-104 and to meet the succession conditions from fixed 5.4.0 and the scope completed by implementation and verification.

<a id="2026-11-28--generation-exchangeの公開submit検査でvisitの欠番を照合"></a>
## 2026-11-28 — Generation Exchange Submit Tests Identify Visit Failures

Based on fixed 5.4.0 cases 10 and 11, we created a score snapshot, Request and parent OSTFP with two Visit shots and re-calculated the identification information of the changed byts. The same ZIP and Submit were transferred to the public API of TypeScript and Python. Number of sequence. `[1, 0]` When the number 0 of the Visit is inserted anker. `resolved`and If you change only Visit to sequence 2, the same anchor will be both SDKs. `unresolved` I ⁇  it. Node 24.19.0, Python 3.13.9 and AJV 8.17.1 have been tested. There is no change in the SDK and no reconstruction of the distribution.

Next, build the npm and Python wheel, including Visit order modifications, and reload the CLI testing installed in a isolated environment.

<a id="2026-11-28--visit序数をcore移行とgeneration-exchangeで照合"></a>
## 2026-11-28 — The number of visits is transferred to Core and Generation Exchange.

In accordance with the regulations of continuous Visit sequence of fixed 5.4.0 Core, both SDK’s Generation Exchange resolved the Performance Tick range to refuse more than a Visit sequence in the Plan. This will only use the sequence number in line with the existing failure and repeated testing.

The 5.4 Core in a common input with different sequence and sequence ranges, both SDK transition to 6.0 trial and projection to 5.4 were performed. Maintain sequence and sequence numbers and fully restore the 5.4 byte of the projector. It has passed a joint test, including the official build of TypeScript and 45 of them, 36 of Python and AJV. A dedicated refusal case and rebuilding of the distribution to the Generation Exchange range testing has not been carried out.

Next, through the Open API of Generation Exchange, both SDKs agree that the range will not be solved with a failure in the sequence number.

<a id="2026-11-28--セッションのvisit順序を固定coreと整合"></a>
## 2026-11-28 — Integrate the session’s Visit order with fixed Core.

Fixed 5.4.0 `#/$defs/performanceVisit` and `docs/COMPLETE_MANUAL.md` See the sequence and order rules. Both SDK testing sessions were prepared and fixed 0.7 event location testing was used in sequence.`ordinal` Refused the absence, repeat and out of the range and modified to calculate the position in order. No new testing has been added to the general download of the package.

TypeScript has been formally built and 45 tests have passed. Three rejection numbers added later also passed through the TypeScript objective test. Python has passed 36 cases, including rejection. The two-way existing session tests replaced the sequence and ⁇ ined the expectations of the traditional coordinates. Additional example Visit also added a sequence number, and a common test passed, including a re-publishing test of a fixed 0.7 event by AJV. The rebuilding of the distribution is not carried out.

The following is to match the other Performance Tick calculation routes and the conditions to keep sequence in the transition between generations.

<a id="2026-11-28--同じ資源idを持つcoreとexpressionの束縛を照合"></a>
## 2026-11-28 — Connect the bonds of Core and Expression with the same resource ID.

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` The document has been referred to by the resource bond. He declared the same resource ID to Core and Expression and set up a test OSTFP with separate assets. Both SDKs returned the full bit of each asset. When the core pass sets a binding type for Expression, AJV 8.17.1 accepts the Manifest structure and Node 24.19.0 and Python 3.13.9 SDK both. `SDK.INVALID_MANIFEST` and refused it. There are no changes to SDK and distribution.

The following is the common entry that has been revealed in the previous Visit. `ordinal` For the lack of fixed core scheme, test session preparation, old version download and verification boundaries.

<a id="2026-11-28--共有素材と束縛の重複を照合"></a>
## 2026-11-28 — Sharing assets and binding duplicates.

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Along with that, the common input was added if the same asset was solved from different Expression resource IDs and the same bond was recorded twice. Both SDKs in Node 24.19.0 and Python 3.13.9 return the full byte of the shared asset from both IDs and duplicate it. `SDK.INVALID_MANIFEST` and refused it. The test included Ajv 8.17.1 passed. There is no change in SDK.

The following is to verify the binding scope when the same resource ID is used in another document or different roles.

<a id="2026-11-28--expression資源の媒体型と長さを照合"></a>
## 2026-11-28 — The media type and length of the expression resources.

Fixed 5.4.0 Expression 1.0.0 Scheme `#/$defs/Resource` I used the example 03. From the transition results of example 03, the correct resource bonds, the media types on the document side alone different bonds, and the length of the document side alone made different bonds. Ajv 8.17.1 accepted the structure of three Expression documents. Both SDKs in Node 24.19.0 and Python 3.13.9 return the full byte of the asset with the right binding, with the remaining two returning. `SDK.INVALID_MANIFEST` and refused it. There are no changes in SDK and distribution.

The following is if we refer to the same asset from multiple resources and the duplication of bonds to the same resource.

<a id="2026-11-28--core資源束縛の解決とsha-256照合"></a>
## 2026-11-28 — Core Resource Binding Solutions and SHA-256 Combination

Fixed 5.4.0 Core `#/$defs/resource` We have compared the asset rules. Core’s URI and ZIP’s asset passes are different in common ZIP, with both SDK solution API returning the same full byte. If you change only the SHA-256 core, both SDKs will `SDK.INVALID_MANIFEST` I returned it. It was verified in Node 24.19.0, Python 3.13.9 and Ajv 8.17.1. SDK is not changed.

When generating Core passes to AJV, it is necessary to visit the conventional test. `ordinal` I realized that there was no. I have modified the input for testing and passed the structural test. The coverage of the Visit obligatory items on the SDK side is verified separately.

As the fixed core resource forms have no medium type and length, then the Expression resource with both items verifies the value of the document side and the asset match.
