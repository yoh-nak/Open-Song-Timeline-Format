<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-025.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-025.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-025.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-025.md)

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

[All entries](PROGRESS.md) · 2401–2500

<a id="モノラルトラックからステレオbusへの経路をvisit編集で保持する"></a>
## Preserve a mono track routed to a stereo Bus in Visit edits

We routed a mono and a stereo track to the stereo detector Bus. The Windows JavaScript and Python hosts compared 110 frames from the same OSTFP under unity duplication and equal-power center pan. Save and Undo retained the channel widths and routing. Direct detector port connections still require matching widths.

<a id="モノラルの検出用busをvisit編集で保持する"></a>
## Preserve a mono detector Bus in Visit edits

Two mono tracks were summed on a mono Bus and hard clipped after the sum. JavaScript and Python on Windows compared 110 frames and checked both taps and bypass. Silencing one track on the repeat preserved the other. Save and Undo preserved the WAVs and routing.

<a id="sendのゲインと有効状態をvisit編集で保持する"></a>
## Preserve Send gain and enabled state in Visit edits

We verified a Send that was saved disabled and enabled during playback. At the original Source Ticks, the Send switched on at the source jump and off at repeat entry. The Windows JavaScript and Python references compared 110 stereo frames with step and linear Send gain. Saving the cleared override preserved both lanes, and Undo restored the original OSTFP.

<a id="sendで検出用busへ送る経路をvisit編集で保持する"></a>
## Preserve a Send to the detector Bus in Visit edits

We kept the track’s main output on the master and routed its Send to the detector Bus. The Windows JavaScript and Python references compared 110 stereo frames. Send gain applied at both tap positions. Track gain and pan applied only to the post-fader Send. Muting the track or disabling the Send removed its contribution. Save and Undo for the cleared repeat override preserved the Send and separate main output.

<a id="入れ子のbusを通る検出経路をvisit編集で保持する"></a>
## Preserve nested detector Buses in Visit edits

We summed two tracks through an inner Bus and applied a hard clip, then joined the third track at the outer Bus. The inner fader, pan and mute affected only that branch. The Windows JavaScript and Python references compared 110 stereo frames, Save and Undo, and preserved the inner automation. Feedback routing was rejected.

<a id="3本以上のトラックが入る検出用busをvisit編集で保持する"></a>
## Preserve a detector Bus fed by three or more tracks in Visit edits

We connected three tracks directly to one detector Bus. The third track sent only to the right channel, and muting it restored the two-input reference. The JavaScript and Python hosts on Windows verified explicit silence on the repeat, Save and Undo, and two compressors using different taps on the same Bus. Routes exceeding the check budget were rejected.

<a id="検出用busで合流後にかけるエフェクトをvisit編集で保持する"></a>
## Preserve post-sum detector Bus effects in Visit edits

We applied hard clipping to the detector Bus after summing two tracks. JavaScript and Python on Windows matched 110 stereo frames and showed that the result differs from clipping each input separately. Both taps received the Bus effect. Bus gain and pan affected only the post-fader tap. Saving the cleared override preserved the routing and graph, and Undo restored the original OSTFP.

<a id="bus入力の直列エフェクトをvisit編集で保持する"></a>
## Preserve serial Bus input effects in Visit edits

We placed gain and hard clipping in series on a track that outputs directly to the Bus. Reversing their order changed the detector signal. Bypassing the gain matched the hard-clip-only control. JavaScript and Python on Windows compared 110 stereo frames, preserved the effect order and graphs when saving a cleared repeat override, and restored the original OSTFP with Undo.

<a id="bus入力のfirで参照wavとフィルター履歴を保持する"></a>
## Preserve the bound WAV and filter history for a Bus input FIR

We bound a two-tap WAV with distinct left and right coefficients to the FIR on one Audio Track feeding the Bus. Windows JavaScript and Python references compared 110 stereo frames across the source jump and repeat. When one track fell silent on the repeat, the FIR used its previous sample for one more frame while the other track continued. Clearing the override and undoing the edit preserved the WAV bytes and binding. The edit rejects a missing binding or an exceeded check budget.

<a id="bus入力のエフェクトとフェーダーの順番をvisit編集で保持する"></a>
## Preserve effect and fader order on Bus inputs during Visit edits

An Audio Track that outputs directly to the Bus can use one supported Portable DSP effect. On Windows, JavaScript and Python references compare 110 stereo frames with hard clipping, track gain and pan, and Bus summing in that order. Clearing the repeat override preserves the effect graph and settings. Undo restores the original OSTFP.

<a id="busへ入力するトラックのゲインとパンをvisit編集で保持する"></a>
## Preserve gain and pan on Bus input tracks in Visit edits

We applied stepped and linear Audio Track automation before the Bus sum and verified that only that track’s contribution changed at both detector taps. The Windows JavaScript and Python reference hosts compared 110 stereo frames. Clearing the repeat override produced identical save candidates from both SDKs. Undo restored the original OSTFP byte for byte.

<a id="busのゲインとパンのオートメーションをvisit編集で保持する"></a>
## Preserve Bus gain and pan automation in Visit edits

We checked stepped and linear gain and pan automation on a Bus connected directly to the sidechain using the original Source Ticks. The JavaScript and Python hosts on Windows matched 110 stereo frames and confirmed that the controls apply only to the post-fader signal. Clearing the repeat override produced identical archives with both lanes and assets intact. Undo restored the original bytes.

<a id="busのフェーダー前の信号とミュートの扱いを検証する"></a>
## Verify the Bus pre-fader signal and mute policy

Visit edits can now preserve a pre-fader tap from a Bus fed directly by two Audio Tracks. The Windows JavaScript and Python reference hosts matched all 110 stereo frames and verified that Bus gain and pan affect only the post-fader tap. Muting the Bus cut its master path. The detector signal passed or was cut according to the connection setting. Clearing the repeat override on the connection that retained the signal survived Save and Undo restored the original OSTFP.

<a id="bus経由のサイドチェーンを保ったままvisitのテイクを編集する"></a>
## Edit a Visit take while preserving the Bus sidechain

Visit editing now clears a repeat take override or sets explicit silence when two stereo Audio Tracks output directly to a Bus. The Windows JavaScript and Python candidates match byte for byte. After clearing, the detector and compressor output match the saved default take. Revision-checked Save and Undo restore the exact original OSTFP. Nested Bus inputs are rejected.

<a id="2本のオーディオトラックからbus経由でサイドチェーンへ送る"></a>
## Send two Audio Tracks to a sidechain through a Bus

A saved OSTFP routes two Audio Tracks to a Bus and sends its post-fader signal to the compressor detector. Changing one take on the repeat changes the detector signal. Silencing that take leaves the other track audible at the detector. The Windows JavaScript and Python reference hosts matched the detector and output across all 110 stereo frames. At the time of this test, the Visit edit API refused to clear the selection on this Bus route.[Reproduction test](../../../../tools/check_production_wave_binding.py)

<a id="線形オートメーションの最初と最後の制御点を検証する"></a>
## Verify the first and last points of linear automation

The saved pan applies before the first point, and the final fader value is held after the last point. Across all 110 frames, including a source jump and repeat, the hosts verified that pan does not ramp before the first point and the fader does not change after the last. Save, reopen and Undo preserve both lanes.

<a id="線形フェーダーとパンをvisitのフレームで照合する"></a>
## Verify linear fader and pan at each Visit frame

The hosts mapped each output frame to its original Source Tick and checked the linear gain and pan values. After a source jump, the curve uses the destination time. A repeated Visit resumes at the time of its first output frame. Saving, reopening and undoing the cleared Comp override preserved both lanes.

<a id="段階式フェーダーとパンを同じサイドチェーンで使う"></a>
## The hosts evaluated pan and fader at the original Source Tick in each Visit. Where the fader changes from half gain to unity, the post-fader detector signal reaches twice the amplitude of the pan-only control. The pre-fader signals match. Clearing the override, saving and undoing preserve both lanes.

Use step fader and pan on the same sidechain source

<a id="visitの元の時刻でサイドチェーンのパンを評価する"></a>
## Evaluate sidechain pan at the original Source Tick for each Visit

Step pan was evaluated at the original Source Tick in each pass. A source jump takes the intervening value, and a repeat returns to the initial value. The change affects the post-fader tap. Clearing the override, saving and undoing preserved the automation.

<a id="保存したパンをサイドチェーンの読み取り結果に加える"></a>
## Expose saved pan in sidechain inspection

The sidechain reader exposes the saved source pan. The reference hosts verified that panning right reduces only the left post-fader level and that neither pan nor the fader affects the pre-fader signal. Clearing and undoing the Visit override preserved the saved pan.

<a id="左右別のwav係数でサイドチェーンを処理する"></a>
## Process a sidechain with separate left and right WAV coefficients

The two SDKs read a stereo WAV window as separate FIR coefficients and matched the convolution on each channel and the compressor gain shared by both channels. The checks covered clearing the Visit override, silence, and preserving the WAV and routing through Save and Undo. Editing was refused when a mono WAV was supplied for separate stereo coefficients.

<a id="wavの指定フレームを使うサイドチェーンのfir"></a>
## Use a WAV frame window for a sidechain FIR

Reading two frames from inside an OSTFP WAV as FIR coefficients reproduced the inline output. Saving the cleared Visit override preserved the WAV bytes. The edit was refused when the frame range, sample rate or channel count disagreed with the declaration.

<a id="ostfp内の係数ファイルを使うサイドチェーンのfir"></a>
## Use an OSTFP coefficient file for a sidechain FIR

A coefficient file referenced by the Manifest produced the same detector signal and compressor output as inline coefficients. Saving the Visit override clear preserved the coefficient bytes, and Undo restored the original OSTFP. Editing refused a missing binding, an inconsistent coefficient count and a nonfinite coefficient.

<a id="firを経由するサイドチェーンでvisitの境目を検証する"></a>
## Verify Visit boundaries with FIR in the sidechain source

The two SDKs matched detector audio from a two-tap FIR. The prior sample contributed at the source jump and the repeat boundary. With the second Visit set to silence, that contribution remained for its first frame only. The checks verified saving, reopening and undoing the override clear, and rejection when coefficients exceeded the validation limit.

<a id="送信元のハードクリップとフェーダーの順序を検証する"></a>
## Verify source hard clip and fader order

The verified route applies fixed gain, hard clip and the fader in that order before sending the detector signal to the compressor. Reversing the effects or applying the fader first changes the detector signal. Clearing the Comp override for the second Visit preserves the saved device order and route.

<a id="固定ゲインを通るサイドチェーンのvisit編集"></a>
## Edit a Visit with a fixed-gain sidechain source

The source's fixed gain was applied at both the pre-fader and post-fader taps. The reference hosts checked fourfold gain, a fader set to half gain and effect bypass, then saved, reopened and undid the removal of the second Visit Comp override.

<a id="左右で異なる検出信号を使うサイドチェーンのvisit編集を検証する"></a>
## Verify Visit editing with different left and right sidechain signals

The stereo detector peaks on the left in the first Visit and on the right in the second. Both SDKs matched all 110 frames and applied the same gain, computed from the highest peak in each frame, to both channels. The test covered clearing the second Visit override, silence, Save and Undo. Both SDKs refused the edit when a mono route was connected to the stereo detector.

<a id="サイドチェーン付きのvisit別comp指定を解除する"></a>
## Clear a per-Visit Comp override with a saved sidechain

Clearing the Comp override on the second pass preserves the route from another Audio Track to the compressor. Save and Undo retain the route, and the fixture checks the change to the second pass detector and output. The edit is refused if the required detector connection is disabled.

<a id="外部の検出信号でportable-dspコンプレッサーを実行する"></a>
## Run a Portable DSP compressor with an external detector signal

The serial renderer now accepts a port ID and detector PCM. The reference hosts used a Visit-derived detector signal and compared all 110 compressor output frames between SDKs. Both rejected an incorrect port, a length mismatch and a missing required input. A nonfinite sample returned the complete frames preceding the failure.

<a id="visitごとにサイドチェーンへ送る検出信号を確認する"></a>
## Verify the detector signal sent to a sidechain on each Visit

The reference hosts followed the saved sidechain route to a Portable DSP compressor detector port on another Audio Track. They assembled input from the WAV chosen for each Visit and compared pre- and post-fader taps, source mute handling, a disabled connection and silence on the second Visit. All 110 detector frames matched between SDKs in each state.

<a id="エフェクトチェーン付きのvisit別comp編集を保存undoする"></a>
## Save and undo Visit Comp edits with an effect chain

The reference hosts previewed and saved clearing a Comp override in an OSTFP with a four-slot effect chain, then restored the exact pre-edit OSTFP on Undo. Both hosts reopened each outcome, including when a competing silence edit won, and checked device order, bypass, DSP references and all 110 PCM frames.

<a id="visit再生でエフェクトの順序とバイパスを保持する"></a>
## Preserve effect order and bypass during Visit playback

Editing a Visit Comp on an Audio Track with gain, hard clip and FIR preserved the saved device order and bypass flags. Both reference hosts applied that order and passed audio through the bypassed slot. All 110 frames matched, and the output changed when the order was reversed or the slot was unbypassed.

<a id="繰り返すvisitの全区間を保存済みのfirに通す"></a>
## Run both repeated Visits through the saved FIR

The reference hosts used one continuous output clock for both Visits and ran the selected room take through the saved two-tap FIR. The previous sample contributed to the FIR output at the hard cut and at the repeat boundary. After mixing the dry stereo track, all 110 PCM frames matched between the SDKs for the default take, alternate take, silence and cleared selection.

<a id="audio-trackのportable-dspエフェクトを保持してvisitを編集する"></a>
## Edit a Visit while preserving an Audio Track's Portable DSP effect

Visit Comp set, silence and clear now work with a Portable DSP effect assigned to an Audio Track. The reference hosts resolve the saved device and graph and feed the FIR one frame from the selected WAV at the Visit entry. Both SDKs match the default, alternate and silent outputs and refuse edits if the graph and track channel counts differ.

<a id="fir素材と証跡を保持してvisit別compを保存undoする"></a>
## Save and undo Visit Comp edits while preserving the FIR source and evidence

The reference hosts saved and undid a reviewed Visit Comp edit on an OSTFP with a fixed WAV FIR graph. Both reopened the saved change, the restored archive and the competing edit, and checked the selected Comp, FIR resource and output. An obsolete Production pin in the DSP document prevented reopen even when package evidence was refreshed.

<a id="独立したportable-dspグラフを保持してvisitを編集する"></a>
## Edit a Visit while preserving detached Portable DSP graphs

Visit Comp set and clear now work for OSTFP with a gain or FIR graph that has one main input and no Production device connection. Both SDKs ran a FIR with a fixed WAV kernel and confirmed the same resource reference and output samples before and after the edit. The writer refuses graphs with sidechain inputs or missing required Production pins.

<a id="スコアを対象とするexpressionレーンを保持してvisitを編集する"></a>
## Edit a Visit while preserving Score-scoped Expression lanes

Setting and clearing a Visit Comp now works in OSTFP containing Source Tick Expression lanes that target the song or Core Tracks. Both SDKs read the lanes before and after the edit and found the same targets and interpolated values. Lanes that directly reference audio regions need a separate edit contract to account for their dependence on the active output.

<a id="visit別compの変更を証跡付きで保存undoする"></a>
## Save and undo a Visit Comp edit with package evidence

For OSTFP with package evidence, the SDK keeps the reviewed archive in history and reissues evidence for the Manifest produced by setting or clearing a Comp. The checks verified the Production pin in the companion document and restored the exact pre-edit OSTFP through Save and Undo in both reference hosts. Missing review and incomplete evidence IDs were also tested.

<a id="付随文書を保持してvisit別compを指定解除する"></a>
## Set or clear a Visit Comp while preserving companion documents

Setting and clearing a Visit Comp now works in OSTFP where Expression and Portable DSP declare resources only. Existing Production digest pins are refreshed. Companion documents with no Production pin keep their original bytes. Both SDKs produced identical OSTFP archives and kept the shared resource, Score and WAVs.

<a id="visitの無音指定を保存済みプロジェクトで解除undoする"></a>
## Save and undo clearing a Visit's silence override

The JavaScript and Python reference hosts used the public API to preview clearing an explicit silence override, then saved the candidate in SQLite. The second Visit played its default room take after Save. Undo restored the original OSTFP and the silence override. If an alternate take had already been saved, the hosts rejected stale Save or Undo. Each outcome kept the first Visit's Comp selection and matched all 110 stereo PCM frames.

<a id="sdkからvisit別のcompを指定解除する"></a>
## Set or clear a Visit-specific Comp from the SDK

The public TypeScript and Python APIs stage another Comp or explicit silence for a selected Visit. Clearing the override restores the default Take Group selection. Both SDKs produced identical OSTFP archives and kept the other Visit's selection and the WAVs. Package editing with devices or companion documents and verification in an independent DAW remain open.

<a id="sdk内部でvisit別のcomp選択を書き込む"></a>
## Write a Visit-specific Comp selection within the SDK

The internal TypeScript and Python writers check the reviewed OSTFP and stage a candidate that saves another Comp or explicit silence for a selected Visit. Tests covered the first override, adding one for a different Visit, and replacing a saved override. Selecting the same explicit value returns the original OSTFP. The writer covers Production Session without devices or companion documents. Public APIs and edits involving companion documents remain future work.

<a id="visit別のcomp選択をプレビュー保存undoする"></a>
## Preview, save and undo a Visit-specific Comp selection

The Python reference host staged a candidate that uses a different room take only on the second Visit, starting from an OSTFP that uses the default take on both. SQLite checks confirmed that preview kept the saved state intact, stale Save and Undo were rejected after a concurrent edit, and Undo restored the exact previous archive. JavaScript also reopened the candidate and history, preserved the first Visit playback plan and both WAVs, and matched all 110 PCM frames. The test fixture authors this edit. A general SDK writer and independent DAW verification remain open.

<a id="繰り返しの二回目だけ別のルームテイクを使う"></a>
## Use a different room take on the second Visit only

A saved per-Visit Comp selection played another room take only on the second Visit. Both SDKs preserved the first Visit's output, the default Comp outside the Visit and both WAVs. The reference hosts matched all 110 stereo PCM frames.

<a id="繰り返しの二回目だけルーム音声を無音にする"></a>
## Silence the room source on the second Visit only

The saved per-Visit selection in the Audio Take Group produced stereo and room audio on the first Visit, and stereo audio alone on the second. The first 55 frames matched the ordinary repeat and the room WAV bytes were preserved.

<a id="繰り返すvisitで出力サンプルの時刻を引き継ぐ"></a>
## Keep the sample clock continuous through a repeated Visit

The same two audio intervals were played twice. Both SDKs returned the same source ranges and phases for each Visit. The reference hosts kept one output clock across the Visits. All 110 stereo PCM frames matched, including the fractional start of the second Visit.

<a id="有限visitの途中で飛んでも元のフェードを保持する"></a>
## Preserve the original fade across a finite Visit cut

The PCM was checked after reopening a finite Visit that skips one source Tick. Both reference hosts retained the original region positions and fractional frame phase across the cut and produced the same 55 frames without restarting the fade.

<a id="テンポ変更の途中にあるフェードをサンプル単位で照合する"></a>
## Compare fade samples across a tempo change

Reference hosts using both SDKs rendered a stereo fade-in that crosses from 128 BPM to 96 BPM. All 86 stereo PCM frames matched at 48 kHz. Samples around the tempo boundary, the turn in the fade and the final frame matched expected values.

<a id="重なる音声リージョンのフェードをpcmで照合する"></a>
## Compare overlapping region fades in PCM

The two moved regions were reopened and summed with their saved linear fades. JavaScript and Python matched all 47 stereo PCM frames at 48 kHz. Samples near the fade start, turn and end matched the expected values.

<a id="重なる音声リージョンの移動でフェード設定を保持する"></a>
## Preserve fades when moving overlapping Audio Regions

Both SDKs retained the saved fades and WAVs when two ordinary regions were moved into the same interval. A combined fade longer than its region was rejected with a field pointer. A region managed by an Audio Take Group was also rejected.

<a id="テンポ変更をまたぐリージョン移動を保存してundoする"></a>
## Save and undo a region move across a tempo change

The region was moved across a change from 128 BPM to 96 BPM. Both SDKs agreed on exact timeline frame positions and cropped PCM. The reference hosts tested revision-checked Save, rejection of stale confirmation and restoration through Undo.

<a id="音声リージョンの開始位置を移動する"></a>
## Move the start of an Audio Region

Both SDKs can stage a new start in Source Ticks while preserving the WAV crop and region duration. In the 48 kHz test the mono source moved from frame 11250 to frame 5625, and the stereo output was preserved.

<a id="付随文書の参照更新と証拠の再発行を一度に照合する"></a>
## Verify companion pins and evidence reissue together

A single crop refreshed the Expression reference to Production and preserved the DSP document without a Production pin byte for byte. Both SDKs verified the new evidence against the updated Manifest declarations and recovered the pre-crop OSTFP by history ID.

<a id="切り出し後にexpressionとdspのproduction参照を更新する"></a>
## Update Production references in Expression and DSP after a crop

For Expression and Portable DSP documents with only resource declarations, the crop refreshes the Production references and Manifest digests. Both SDKs reopened the file and checked the shared resource and original WAV bytes. An authored Expression lane requires separate review and is refused by this operation.

<a id="切り出しのプレビューと確定を同じ改訂に結び付ける"></a>
## Tie crop preview and confirmation to the same revision

The reference hosts for both SDKs verified that preview leaves saved data intact. If another edit of the same OSTFP saves first, the stale confirmation is rejected. Replaying a committed request returns its original save receipt without changing the current revision.

<a id="音声リージョンの切り出しを公開sdkから準備する"></a>
## Stage an Audio Region crop through the public SDK

Both SDK package entry points now stage an OSTFP with a changed crop of a bound WAV. The tests cover reviewed evidence and ordinary edits without a new history entry. The host controls accepting the reviewed candidate and Undo.

<a id="音声リージョンの切り出しをsdk内部で保存候補にする"></a>
## Stage an Audio Region crop in the SDK

Both SDKs now stage a crop internally for a bound PCM WAV in device-free Production. They update the two frame fields and their verification data, then reopen the package. A stale source, missing review or out-of-range crop is refused. An unchanged crop returns the original bytes.

<a id="片方の音声リージョンだけを切り詰めて再読込する"></a>
## Shorten one Audio Region crop and reopen the project

The reference host shortened the mono crop from four frames to three. Both SDKs reopened the package and confirmed the stereo placement and PCM were preserved, with the expected change to the start sample and end of the mono output. The Python host also checked Save and Undo by revision.

<a id="再読込した二つのwavから48-khzのpcmを照合する"></a>
## Compare 48 kHz PCM from two reopened WAVs

The OSTFP was reopened with both bindings and the saved crops were rendered. The reference holds the preceding sample during rate conversion and sends mono to both channels. The two SDK runs produced byte-identical stereo PCM, including the silence between sources.

<a id="束縛した二つのwavの配置を再読込する"></a>
## Reopen both bound WAV placements

Both installed SDKs reopened the OSTFP and checked the channel, source crop and timeline placement of a 44.1 kHz stereo source and a 48 kHz mono source in one read. Before the second binding, the same request reported an unresolved source.

<a id="二つのwavを順に束縛して各段階を復元する"></a>
## Bind two WAVs in sequence and restore each stage

On Windows, both distributed SDKs bound two WAVs individually to the same OSTFP. The final evidence covered both bindings, and each pre-edit archive was recovered byte for byte by its history ID.

<a id="wav束縛の保存とundoでホスト改訂を照合する"></a>
## Check host revisions when saving and undoing a WAV binding

On Windows, both distributed SDKs reopened an OSTFP saved in SQLite and restored the pre-edit bytes from history. Late Save or Undo kept the previously committed revision and data. Testing in an actual DAW remains open.

<a id="wav束縛後のostfpを別ファイルに保存して復元する"></a>
## Save and restore the OSTFP after binding a WAV

An external WAV was bound and saved to a separate file. The selected history ID restored the original OSTFP byte for byte. On Windows an existing destination and an unknown history ID were rejected. Next, verify the host's revision-checked Save and Undo.

<a id="元の証拠を履歴に残してwavを束縛する"></a>
## Bind a WAV and retain the original evidence in history

Explicit history and evidence IDs let the candidate retain the pre-edit OSTFP and create package evidence referring to the added WAV. Reproducibility is marked unknown and the original evidence can be restored from history.

<a id="履歴内の証拠を保持してproduction-wavを束縛する"></a>
## Bind a Production WAV while preserving historical evidence

Both SDKs restored the exact historical ZIP including its original evidence after binding a WAV. The operation rejects evidence attached to the current package because it requires separate review.

<a id="expressionとportable-dspを保持してwavを束縛する"></a>
## Bind a WAV while preserving Expression and Portable DSP

An OSTFP containing Musical Expression and Portable DSP can now receive the original Production WAV. The candidate retains both companions, their Production and Score pins, and the shared asset bindings.

<a id="プラグインを使わずにproduction-wavの束縛を検証する"></a>
## Verify Production WAV binding in a plug-in-free project

In an OSTFP with two unbound resources, bind just the 44.1 kHz stereo WAV. The other source stays unbound. After reopening, the Audio Region resolves the saved sample rate and frame count. In the earlier CLAP binding run, the GitHub Linux and Windows outputs matched all 3000 reopened stereo frames for each route state.

<a id="元のproduction-wavを両sdkで再束縛する"></a>
## Bind the original Production WAV in both SDKs

The SDK binds an explicitly supplied original WAV to an unbound Production asset. The CLAP reference compared the candidate members from both SDKs and reopened the original audio.

<a id="clapの検出用wavを明示的に再束縛する"></a>
## Explicitly rebind the CLAP detector WAV

Supply the original WAV explicitly. Check its saved hash and audio metadata before adding the Manifest binding. The disabled route stays disabled and the enabled route plays the original detector audio. In the earlier gain-edit run, Linux and Windows matched after both save and Undo.

<a id="素材がない無効なclap経路のゲインを保存してundoする"></a>
## Save and undo gain on a disabled CLAP route with an unbound source

Preview, save, reopen, and undo a gain change on the disabled detector route. The source remains unbound and the audio matches after save and Undo. In the earlier 44.1 kHz run, the GitHub Linux, macOS, and Windows reopens matched all 3000 stereo frames byte for byte.

<a id="素材がない無効なclap検出経路を再オープンする"></a>
## Reopen a disabled CLAP detector with an unbound source

The OSTFP retains the Region and asset IDs while omitting the detector WAV and its Manifest binding. With the route disabled, the program output matches the case with the WAV present. Enabling the same route refuses playback because the source asset is unbound. In the earlier run with the WAV present, the GitHub Linux and Windows outputs matched over all 3000 frames.

<a id="無効にしたclap検出経路を再オープンする"></a>
## Reopen a disabled CLAP detector route

Save the project with the sidechain route disabled and the source channel unmuted. On reopen, verify the saved route against the live port and pass a silent detector signal to the compressor. The stereo program passes through unchanged. In the earlier mute-policy run, the GitHub artifacts from Linux and Windows matched all 3000 reopened stereo frames byte for byte for each policy.

<a id="clapの検出経路がミュートに追従する設定を検証する"></a>
## Verify whether the CLAP detector follows source mute

Use two OSTFP projects with a muted source channel and toggle only followMute on the post-fader route. Following mute silences the detector. The independent route produces the same stereo output as before the source was muted. In the earlier GitHub tap run, Linux and Windows produced byte-identical output for all 3000 reopened stereo frames per tap.

<a id="clapのプリポストフェーダーを再オープンで照合する"></a>
## Verify CLAP pre-fader and post-fader taps after reopening

Mix the same Regions and halve the amplitude with the route gain. The post-fader tap also applies the source channel gain and halves the amplitude again. The two reference hosts and the separate reopen process verify both outputs. In the earlier 44.1 kHz GitHub run, the Linux and Windows exports matched the reopen request and all 3000 stereo frames byte for byte.

<a id="保存したリージョンゲインでclapを再生する"></a>
## Replay CLAP with saved Region gain

Halve the amplitude of the program Region and the later detector Region, and mix the earlier detector Region at unity. Reopen the project using the saved gains and verify the source crop hashes and the resulting audio.

<a id="441-khzで主入力と検出入力を再生する"></a>
## Play program and detector inputs at 44.1 kHz

Added an OSTFP with 44.1 kHz WAVs. Both reference hosts use the same sample rate for the sources and CLAP processing and compare Region positions and the 50 ms release. The audio reopened in a separate process is also verified. The platform comparison also checks the 44.1 kHz reopen request and output PCM. The earlier GitHub distribution check stopped before the CLAP comparison because the API example link pointed to an old line. The TypeScript and JavaScript references were regenerated.

<a id="別プロセスで開き直したclap出力をos間で照合する"></a>
## Compare CLAP output reopened in separate processes across operating systems

Added the native main and detector inputs reopened in a separate process to the Linux, macOS and Windows comparison. The verifier reconstructs the reopen request from the original OSTFP and checks the request hash, input layouts and output audio.

<a id="音声のレイアウトを明記して別プロセスで開き直す"></a>
## Reopen the project in a separate process with explicit audio layouts

Added sample rate and channel order to the CLAP observation. A separate reference adapter reopens the OSTFP with a request for left-right program audio and a mono detector. The test checks both the returned input observation and output audio and rejects reversed stereo order.

<a id="clapのステレオ主入力を保存した位置に配置する"></a>
## Place the stereo CLAP main input at its saved position

The fractional fixture reads the main input through the same placement API as the detector and renders silence outside the saved range. It records each input crop and mixed signal and verifies both offline along with the output audio.

<a id="ネイティブリージョンの配置を一括で取得する"></a>
## Read native Region placements in a batch

Both SDKs can now read multiple placements in one call. They preserve request order and repeated IDs and calculate each boundary once per sample rate. The CLAP reference hosts fetch several detector Regions at once.

<a id="保存したネイティブリージョンの配置をsdkから読む"></a>
## Read saved native Region placement from the SDK

Both SDKs now read exact start and end positions, sample rate and the source crop by Region ID. The CLAP reference hosts use this query in constant-tempo, tempo-change and fractional-frame tests.

<a id="サンプルの間に始まる検出リージョンを再生する"></a>
## Play detector regions that start between samples

Added a fixture with boundaries between samples. Both reference hosts interpolate at the original phase and avoid reading outside the saved source range at its end. The observation includes the exact boundaries and rendered frame count.

<a id="テンポ変更をまたぐ検出リージョンを照合する"></a>
## Compare detector regions that cross a tempo change

Added an OSTFP that changes from 128 to 96 BPM. At 48 kHz the detector Region starts at frame 750 and ends at 2500, compared with 2250 at constant tempo. The reference hosts for both SDKs and the offline verifier checked that source playback continues at the saved sample rate.

<a id="複数リージョンの検出信号を3つのosで照合する"></a>
## Compare a multi-Region detector signal across three operating systems

Added CLAP exports with overlapping regions to the Linux, macOS and Windows comparison job. It verifies each export offline and compares the source crops and placements, mixed detector signal and stereo output. It records the maximum sample difference for each operating system.

<a id="複数リージョンの実clap出力をオフラインで検証する"></a>
## Verify native CLAP output from multiple regions offline

The exported OSTFP now provides enough information to reconstruct the source crops and detector signal and check the observation and stereo output without running CLAP. Windows verified 3,000 frames and rejected a crop at a different position, a repackaged OSTFP with a region unmuted, and changes to the mixed signal or output audio.

<a id="重なる検出リージョンを2つの参考ホストで照合する"></a>
## Compare overlapping detector regions in two reference hosts

The JavaScript reference host reopens the same OSTFP and resolves the region placements and source crops independently. The test compares crop hashes, the mixed detector signal and native CLAP stereo output with the Python test. It exports the OSTFP, audio and observation JSON for comparison.

<a id="重なるオーディオリージョンをclapの検出入力に送る"></a>
## Send overlapping audio regions to a CLAP detector

The Python reference host mixed overlapping regions using the saved placements and source crops in the OSTFP. Muted regions were excluded, and each region fell silent when its source window ended. Added a test comparing stereo output from the native CLAP plug-in.

<a id="デバイスに接続したサイドチェーンを一覧する"></a>
## List the sidechains connected to a device

Both SDKs can read sidechain connections by saved device ID in document order. The list includes disabled connections, and the CLAP and AU reference hosts select their input from it. Restored the Japanese, Spanish and Simplified Chinese Portable DSP heading links flagged by GitHub CI.

<a id="保存済みサイドチェーンの設定をsdkから読む"></a>
## Read saved sidechain controls from the SDK

Both SDKs gained an API that reads the source, destination, saved gain, tap point and mute settings by connection ID. The Windows CLAP reference checked the tap and mute cases. Windows also rechecked the macOS AU gain edit and both reopen captures.

<a id="auのゲイン変更と元の状態をオフラインで照合する"></a>
## Check an AU gain edit against the original offline

A new command checks both SDK archives, the reopen after the gain edit and the reopen of the original OSTFP without starting an AU. With a simulated probe on Windows, it refused a substituted TypeScript edit and an edited capture used as the original reopen result.

<a id="保存したauの検出ゲインを開き直して比較する"></a>
## Reopen and compare a saved AU detector gain

The separate macOS AU host receipt was downloaded and rechecked on Windows. A new test uses both SDKs to save the same AU connection gain and reopens the edited and original OSTFP files. With the simulated Windows probe, a reduction of about 6.02 dB halved the detector signal while preserving state and WAV bytes. The edited native AU output will be checked on macOS.

<a id="別プロセスで取得したauの音声と接続を照合する"></a>
## Check AU audio and routing from a separate host process

The native AU evidence from macOS CI was downloaded and rechecked on Windows, including the OSTFP, observation and four output samples. A new CLI invokes an adapter in a separate process and can recheck the same files and host receipt. On Windows, a simulated adapter verified rejection of modified input, a different port and an altered receipt.

<a id="auの入力範囲と出力の検証結果を保存する"></a>
## Save evidence of AU input crops and output

On macOS the native AU received program and detector samples cropped from saved WAVs and produced the four expected outputs. A new command exports the OSTFP, output PCM and routing and source observation for offline verification. On Windows the simulated probe path rejected changes to the crop, port, state or output.

<a id="保存済みwavをauのメイン入力と補助入力に渡す"></a>
## Feed saved WAVs to the AU program and auxiliary inputs

macOS CI verified the live AU auxiliary binding and four output samples. The new test reads four samples each from two WAVs saved in OSTFP at different source-frame starts and sends them to the program and auxiliary inputs. On Windows, a simulated probe exercised the cuts and both SDKs. The added native render will be checked in macOS CI.

<a id="auの補助入力を検証する参照試験を追加する"></a>
## Add a reference check for an AU auxiliary input

A separately identified AUv3 auxiliary-input variant was added. macOS CI now runs a test that reopens saved state and checks the binding in both SDKs. On Windows, a simulated probe exercised the Python and JavaScript comparison. The native build and audio comparison are pending on macOS.

<a id="vst3の補助入力を保存済みサイドチェーンと照合する"></a>
## Compare a VST3 auxiliary input with a saved sidechain

The Windows reference reopened VST3 and used both SDKs to check its live mono auxiliary input. They matched a mono source and rejected a stereo source and a main input. Four audio samples with the VST3 auxiliary signal applied and the existing gain test also matched.

<a id="保存済みサイドチェーンを実際の入力ポートと照合する"></a>
## Compare a saved sidechain with a live input port

The TypeScript and Python SDKs compare host-observed plug-in identity, port ID and channel count with a saved connection. On Windows, the live CLAP reference verified matching, channel-count mismatch and disabled connections. Live VST3 and AU inputs remain unverified.

<a id="検出入力のチャンネル数を接続前に確認する"></a>
## Check the detector channel count before binding

The new fixture connects a source declared stereo to a live CLAP mono detector. Windows verified that the Python and JavaScript reference clients refuse it before audio processing and that the offline verifier also rejects it. The valid 4,500-frame playback and saved-project comparisons passed.

<a id="複数のサイドチェーン接続から一つを編集する"></a>
## Edit one of several saved sidechain connections

Two instances of the same CLAP effect each had a saved detector connection. The Windows replay compared the TypeScript and Python results and verified that only the second connection changed. The disabled first connection retained its saved values. After reopening, its detector input was silent and its stereo output matched the dry input.

<a id="サイドチェーンの保存済みゲインを検証する"></a>
## Validate the saved sidechain gain

Both SDKs refuse to edit a saved connection with a nonnumeric or out-of-range gain. The reference replay covers those two malformed saved values alongside a valid edit.
