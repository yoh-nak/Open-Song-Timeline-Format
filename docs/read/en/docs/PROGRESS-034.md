<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-034.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-034.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-034.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-034.md)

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

[All entries](PROGRESS.md) · 3301–3400

<a id="2つのdawで同じostf由来のtuning設定を再検証"></a>
## Reverify the same OSTF-derived Tuning state in two DAWs

REAPER and Transit saved and reopened the state generated from the same OSTF score. Each host reproduced the same state and PCM, and the PCM difference between hosts stayed within tolerance. REAPER rejected a malformed state and preserved the previous state and PCM. Both captures are in the adoption matrix. [Acceptance procedure](SDK_ADOPTION.md#save-a-score-derived-tuning-schedule)

<a id="ostfのpitch-bendからvst3-tuningを生成しdawで再読込"></a>
## Generate VST3 Tuning from OSTF Pitch Bend and reopen in a DAW

An OSTF score with a tempo change produced reference adapter state that targets one of two overlapping notes. Transit saved the project and a fresh process reopened it. The restored state bytes, event positions, note IDs and 10000 PCM frames were checked. [Acceptance procedure](SDK_ADOPTION.md#save-a-score-derived-tuning-schedule)

<a id="2つのdawでvst3-tuning参照経路を保存再読込"></a>
## Save and reopen the VST3 Tuning reference route in two DAWs

REAPER and Transit on Windows x64 used the same reference adapter to send Tuning to one of two notes at the same pitch. Each host reproduced its 10000 PCM frames byte for byte after reopening in a fresh process. The difference between hosts was within tolerance. Saving and reopening Tuning edited in a DAW requires a separate test. [Acceptance procedure](SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices)

<a id="vst3参照インストラメントでノートごとの音程変化に対応"></a>
## Per-note pitch changes in the reference VST3 instrument

Two notes of the same pitch overlapped. Only one was raised one octave, lowered one octave and returned to its note-on pitch. At 44.1 and 48 kHz, PCM matched the two independent voices, including the unaffected note and release periods. The checks covered host discovery of Tuning and rejection at or above Nyquist. [Acceptance procedure](SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices)

<a id="公開sdk-100でproject-syncの採取と再検証を確認"></a>
## Capture and reverify Project Sync with the published SDK 1.0.0

The wheel and npm package matched the release hashes and were installed in isolated directories. The Windows reference host and native VST3 captured and reverified 11 stages, seven OSTFPs and eight host transaction records. The distribution workflow is configured for Windows capture and Linux offline replay. [Acceptance procedure](SDK_ADOPTION.md#replay-audited-project-sync-captures)

<a id="project-syncの採取記録を受入マトリクスで再検証"></a>
## Reverify Project Sync captures through the adoption matrix

The matrix retains Tool proposal messages, the host transaction log and seven OSTFPs to reverify editing, observation, Undo and reopen in another environment. The control used the Windows reference host and VST3. Live capture from an independent DAW is still required. [Acceptance procedure](SDK_ADOPTION.md#replay-audited-project-sync-captures)

<a id="ostf-toolsで範囲を限定したキー変更を検証"></a>
## Verify a bounded native key change through OSTF Tools

An OSTF Tools edit-scale proposal was verified as a native key change in Transit. At 120 BPM, 960 PPQ and 48 kHz, Score range [480, 960) corresponds to frames [12,000, 24,000). A minor was inserted between an existing C-major key and the closing G-major change, and an unrelated MIDI note was preserved. Save, one native Undo, Redo and separate-process reopen were checked. The Core candidate was saved separately. The checker refused a stale saved state, a missing closing key, an unsupported mode and duplicate key boundaries. The 22-file replay ZIP was verified in a detached directory with SDK 1.0.0.

The same OSTF Tools scale proposal was projected onto the Transit 0.7.6 project key lane and a dedicated MIDI take in REAPER 7.86. Windows x64 captured identical Core candidates, preservation of C major, the closing G major and unrelated MIDI, native Undo and Redo, and reopen in fresh processes. The common projector uses each host’s declared key and scale map. Six SDK 1.0.0 regression tests passed. An isolated replay of the 55-file ZIP agreed and rejected a modified key signature. The next step is to check the current revision and key lane immediately before the host opens its Undo transaction.

The Windows x64 REAPER 7.86 reference checks the project, revision, take ID and MIDI immediately before opening the Undo transaction. A D-major change after the A-minor preview advanced the revision from 2 to 3 and caused refusal. Undo restored the MIDI and advanced the revision to 4, so the original proposal was still refused. A fresh preview was applied, saved, undone, redone and reopened in another process. With SDK 1.0.0 the earlier capture still matched, the 80-file ZIP replayed in isolation, and changes to the recorded revision or Undo history were rejected. The next step is to check whether Transit can compare its native revision at commit.

Added a common guarded apply path for scale edits. It returns a machine-readable diagnostic and sends no edit if the host lacks a revision-checked transaction. A capable host receives the reviewed project ID, revision and snapshot digest with the edit. In Windows x64 Transit 0.7.6, refusal kept the competing D major and Undo history. In an isolated control, passing the expected revision to the ordinary key command still let A minor overwrite D major. Nine regression tests and an isolated replay of the 15-file ZIP passed with the published SDK 1.0.0.

Connected Python's shared Apply function to the REAPER 7.86 reference host. On Windows x64, a revision 2 preview was refused at revision 4, preserving the key and Undo history. A new request at revision 4 applied in one host Undo transaction and returned revision 5. Native MIDI, Undo, Redo and fresh-process reopen matched. With SDK 1.0.0, isolated replay of the 96-file ZIP succeeded and rejected changes to the request and receipt. The scope is a key edit in a dedicated MIDI take.

Added an optional SDK acceptance row that replays key edits in two independent hosts and the Python submission. Seven applicable rows passed with the published SDK 1.0.0 on Windows x64. The matrix held 135 evidence files, and verification from another directory reproduced the stored requests and receipts. An altered request was rejected even after its SHA-256 was updated in the inventory. The full OSTF Tools suite was reserved for its separate run.

Added generation of a native restore plan from OSTFP that identifies the main input, detector track, plug-in state and auxiliary input. The Windows x64 Transit 0.7.6 run used the plan for an active CLAP route, disconnect, Undo and reopen in another process. The 3,000 stereo frames at 48 kHz matched the corresponding reference at every phase with zero error. The input WAVs and state bytes matched those used by the retained REAPER capture. Replay refused a plan with the detector's main output enabled and a modified detector WAV. Thirteen regression tests passed.

Added reception of an approved retained WAV when the device or auxiliary port for the selected sidechain is unavailable. The review binds the source OSTFP, restore plan, program and detector inputs, plug-in state, playback window and WAV digest. The isolated Windows x64 Transit 0.7.6 run observed the missing CLAP device and imported only the retained WAV. All 3,000 frames at 48 kHz matched the original render with zero error on save and fresh-process reopen. The OSTFP and plug-in state were preserved byte-for-byte. Twenty-four regression tests passed. Isolated verification of the 11-file ZIP succeeded and rejected a modified device state.

Verified switching from retained WAV back to the native route in REAPER 7.86 on Windows x64. The gate bound the received OSTFP and review to the auxiliary port, the state read back and the auditioned project. An audio mismatch kept the retained WAV selected. Only a matching audition authorized the switch, which could be undone to retained playback and redone in one step. The retained, isolated native and freshly reopened master audio were byte-identical over 3,000 frames at 48 kHz. Fourteen focused regression tests passed.

Measured the playing switch from retained audio to the native sidechain in REAPER 7.86 on Windows x64. Both prepared stereo routes remained active. The selector chose native at frame 49,333 at 48 kHz with observed callback lengths of 144 and 1,024 frames. Stale generation and late readiness each kept retained audio selected for all 3,000 measured frames. The maximum absolute error was about 1.5×10^-16. The source selected per frame and the master PCM were checked separately. Fourteen focused regression tests passed.

A running REAPER 7.86 session on Windows x64 sought backwards from about frame 36,863 and observed frame 13,023. Readiness from generation 9 was invalidated, leaving retained audio selected throughout the 3,000 frames. Renewing readiness with generation 10 switched the native source at frame 49,333 for the final 1,667 frames. At 48 kHz and an observed 1,024-frame callback, the maximum error was about 1.5×10^-16. The relocated capture replayed, and altered generation and selection records were rejected.

Added sample-aligned switching between prepared native sidechain and retained audio in the Portable DSP C++ reference. In the standalone Windows x64 MSVC trial at 48 kHz, no C++ allocations or frees were observed in 672 callbacks using the 144-frame partition or 96 using the 1,024-frame partition. The switch and every output sample over the same 3,000 frames matched the reference. Stale generation, not-ready or late data and a wrong route kept retained audio selected. All 14 Portable DSP tests passed. DAW callback deadlines and direct C runtime allocations are separate verification work.

Freeze inspection, staging, rerender, single and bulk unfreeze and the receiving CLI now verify authorized external bytes by Manifest ID. The SDK snapshots the bytes before reusing them to check the output. Python and TypeScript produced identical candidates and refused missing, changed and undeclared assets. The checked handoff ZIP did not contain the external preset bytes.

OSTFP inspection now retrieves the authorized, SHA-256-verified snapshot by Manifest ID. Changes to the caller’s original buffer after inspection do not affect this snapshot. The frozen-track receiving example reports the digest and byte length. On Windows, the TypeScript compiler and the shared Python and JavaScript freeze regression checked snapshot isolation and confirmed that external bytes stay outside ZIP members.

The independent Windows x64 CLAP reference host passed the verified external preset to the instrument. It read back the processed state and supplied it to a fresh host process, which reported the same audio check result and gain of 0.5. Saving and reopening a DAW project remains unverified because the test DAW did not open its control port.

In an isolated REAPER 7.86 setup, the host loaded the external preset returned by OSTFP inspection into the CLAP instrument. The returned state bytes matched the verified preset before saving and after reopening in a separate process. The other track used its retained WAV. Both exports were identical to the reviewed mix across 10,240 stereo PCM24 frames at 48 kHz. Transit save and reopen remain unverified for this case.

The frozen-track receiving example now explicitly checks an external preset against the chosen restore channel. It verifies the declared purpose, reviewed renderer and exact saved state before writing output. CLI tests compared the existing call and explicit check, then refused digest-valid assets for another state, purpose, renderer or retained-audio channel. Three regression tests using a standalone minimal OSTFP also passed.

The interim release assessment uses SDK 1.0.0 and OSTF specification 6.0.0 as its published baseline. Verified external asset and frozen-track handoff behavior can be included in an interim candidate. The develop working tree has changes beyond the publication-record commit and the distribution commit has yet to be selected. Before publication, check 1.0 compatibility after isolated installation, verify Windows, Ubuntu and macOS packages from that commit, and compare package lengths and SHA-256 digests. Keep unverified independent DAW and native features within explicitly described preview scope. Next pin the changes for distribution and review the stable API and preview descriptions.

The interim release preparation adds the frozen-track receiving regression to distribution CI. A wheel built from the development sources with pinned setuptools was installed by pip into an isolated Windows directory and ran all three new tests. TypeScript keeps the external asset reader optional on the existing structural type and exposes it on the edition reader result. The regenerated public API index and the type check for callers without the new member passed.

The published SDK 1.0.0 npm and wheel archives matched the receipt digests. On Windows, the current TypeScript build and an isolated Python wheel were compared with them. All 10 npm entry points and the 330 JavaScript, 512 TypeScript and 603 Python root names were retained. Six SQLite handoffs across the published and development versions and four interrupted handoffs also passed. This comparison used local development sources. Distribution verification for a pinned candidate commit across all three operating systems remains pending.

The development npm and wheel were built and installed in isolation on Windows x64. Both archive digests and installed file identities were verified. The public API and SQLite handoff comparisons with SDK 1.0.0 passed using the installed package in each language. The three new external preset tests passed on Python 3.11.0. Node.js 22.0.0 encountered an access denial at the Windows user directory before it loaded the SDK. Distribution CI now also retains a comparison with SDK 1.0.0 alongside the existing SDK 0.15.0 checks.

With read access available, Node.js 22.0.0 opened the isolated npm package and passed all 24 Core note-window cases. The complete minimum-runtime distribution suite remains pending. The three-platform distribution audit now checks the SDK 1.0.0 compatibility report against the published receipt, candidate commit and the npm and wheel digests. Local controls rejected a different commit, npm archive, wheel and published baseline.

The same isolated packages reproduced ten MusicXML opening-tempo cases and three repeat cases under Node.js 22.0.0 and Python 3.11.0. The test evidence was byte-identical to the standard runtime. It covered Core and OSTFP candidates, recording windows, performance Visits and refusal of an unsupported repeat instruction. The combined Windows launch did not resolve the Python package in its child process, so the emitters and checkers ran separately against the same package inputs and outputs.

The same isolated packages on Node.js 22.0.0 and Python 3.11.0 agreed on four capability workflows, three version or operation refusals and two offline DSP graphs. The three-platform minimum-runtime audit now checks diagnostic codes and paths, the shared profile and DSP output hashes. Local controls rejected a missing report and altered diagnostic paths. The isolated npm and wheel CLI replay exited successfully and its log is tied to the original package digests. Remaining checks include schema-enabled distribution and three-platform CI for a pinned release commit.

The shared DSP fixtures passed four basic graph cases and two sidechain cases at 44.1 and 48 kHz through an existing Portable DSP C ABI 1 build on Windows x64. Float32 sample values matched, with four signed-zero differences in silent samples. The isolated TypeScript SDK verified Visit positions, latency-compensated bypass, seeks, resets and tail at 48 and 96 kHz. The native reference check now falls back to the Python platform identifier when Python 3.11.0 reports an empty machine name. This run covered offline processing.

For the 48 kHz REAPER and Transit callback captures, the byte lengths and SHA-256 digests of both host executables, the common CLAP module and both project files matched. The insertion-point PCM matched across all 96,000 stereo frames. Changing one byte while retaining project length was refused. This result replays recorded files without relaunching the DAWs. The ten existing regressions now also cover source identity checks, relocated captures and input order.

Bundle replay can now check the independently recorded ZIP digest and its 24 inventory entries after relocation. The two 44.1 kHz comparisons and one 48 kHz comparison reproduced the recorded alignment across 96,000 stereo frames apiece. The check refused an incorrect digest and a same-length change after extraction. Eleven regressions passed, including verification of the earlier distribution format.

The schema-enabled distribution run stopped while a reproducibility test assembled its input because Python returned an empty machine name on Windows. The test and example now fall back to the platform identifier. The SDK still rejects an empty architecture. All 39 tests passed when replayed against the same isolated wheel, and the example recorded AMD64. The draft and candidate schema conformance checks continue against the same installed packages.

The same Windows npm and wheel passed draft and candidate conformance, and all 18 candidate schemas compiled under local and proposed public identifiers. The Production version tests now check the exact JSON Pointer, document ID and diagnostic code for the Manifest, companion payload and Score reference in both SDKs. The isolated installations and package digests were rechecked. These were phase replays. The aggregate distribution test for a pinned release commit remains pending.

The receiver can extract approved WAVs for explicitly selected frozen tracks without a scan. An optional copy of the original OSTFP preserves instrument state and references byte for byte in the handoff ZIP. In a real DAW save-and-reopen run, both tracks reproduced 10240 frames of PCM. Omitting one selection refused the handoff with the channel and renderer and preserved the existing output.

Connected the retained DAWproject acceptance bundle to the existing capability query. Callers can inspect CLAP gates, PCM, the peer’s native note IDs, VST3 onset precision and VST3 offline processing separately. An Implementation Profile citation links only when its operation ID and evidence digest match.

Added an acceptance bundle path for the DAWproject CLAP match and VST3 refusal alongside the SDK 1.0.0 Python wheel, npm archive and conformance examples. It replays two independent DAW saves, 48 kHz PCM equivalence, and the VST3 one-frame and process-mode differences without launching the DAWs.

Captured raw VST3 events from a direct DAWproject import. At 48 kHz before and after reopen, both releases and velocities matched, while the first onset arrived at frame 1 instead of frame 0. All rendered pulses matched their raw trace positions. The host reported VST3 mode 0 during the export. The mode 2 offline requirement produced a separate diagnostic.

Imported the same DAWproject into an independent DAW through a test bridge and verified three tracks and all 17 notes before and after reopen. Two gates and velocities matched in both hosts at 48 kHz using the same CLAP binary. One host correlated notes through dedicated instances without native note IDs. With other tracks silent, 30000 frames of offline output exactly matched the summed callback audio. The extra-instrument control produced a peak error of 0.223738.

The second Windows x64 host opened the overlap-isolated DAWproject and rendered 44.1 kHz stereo through the two VST3 pulse instruments. All nine onset positions and 196000 PCM frames matched after reopen. A WAV with the isolated C4 one frame late was rejected. Release and velocity traces in this host and matched-condition PCM comparisons between hosts remain unverified.

Added a verifier that compares instrument events from an overlap-isolated DAWproject with the reviewed score. The Windows x64 CLAP capture matched note starts, releases and velocities at 48 kHz before and after reopen. A release one frame early was rejected. VST3 comparison and diagnostics were tested on synthetic traces. Live instrument events and audio in the second independent DAW remain unverified.

The same DAWproject with overlapping pitches isolated was saved and reopened by two independent Windows x64 hosts. Python SDK 1.0.0 verified the clock and all 17 note gates across three tracks after normalizing 480 and 960 PPQ. The releases of the two C4 notes on separate tracks matched. A one-tick release change was rejected. Audio was not compared between the two hosts.

The save and reopen checker can now use the reviewed Score to verify an overlap-isolated export from independent DAWs. It rejoins split tracks and checks pitch, velocity and both gate boundaries. All seven tests passed with the published Python SDK 1.0.0. The earlier separate fixture from Transit and Fender Studio Pro also replayed. Cleanup removed 25 identical verification copies and 52 regenerable outputs on drive C.

The DAWproject note exporter can place same-pitch overlaps on separate tracks. In Transit 0.7.6 on Windows x64, a single track released the first note early at frame 6667. With separate CLAP instances, the first note released at frame 26667 and the second at frame 20000. Saving and reopening reproduced the events and 30000-frame WAV at 48 kHz for each case. All six regressions passed with SDK 1.0.0.

The editable-note DAWproject exporter now reports unsupported MIDI events such as CC and pitch bend and unsupported note fields with their source IDs and JSON Pointers. Same-pitch overlap on one track is reported at the unfolded performance tick. The output retains both note lengths. All six tests passed with both current source and the published Python SDK 1.0.0.

The distribution workflow now requires two overlap controls in each Package C receipt from Windows, Linux and macOS. The new Windows x64 consumer passed both controls. The old archive replayed in ordinary mode and its executable failed strict mode. The three-platform aggregator refused synthetic input missing the record for one platform. Updated hosted CI has not run.

The OSTFP C ABI now refuses an overlapping JSON output or size result before processing. The C library and independent C example were built with MSVC on Windows x64. Refusal preserved the original bytes with zero and two supplied assets. The shared JavaScript replay also passed the existing external asset checks.

The adoption matrix now includes a retained WAV export with two optional OSTFP assets. The retained Python wheel and npm archive were unpacked into an isolated environment. Three checks were replayed after relocating the capture. JavaScript verified the Python PCM, asset identities, incorrect-file diagnostic and Manifest position, and the preserved WAV. A changed pointer was rejected.

The standalone OSTFP retained WAV exporter now accepts multiple caller-selected audio and preset files by ID. It shares bounded file reading with the receiver command. Supplying both optional assets produced bytes identical to the output for the same reviewed window without those assets. The exporter diagnoses incorrect or missing files and preserves prior output and the original OSTFP. Four focused regression tests passed.

The OSTF Tools reference adapter can now check the project instance and revision together when it mutates a project. In REAPER 7.86 on Windows x64, the active project switched to a different instance with the same revision 2 after preflight. The DAW refused all three requests to edit, undo or redo, and the replacement notes, OSTFP and history remained intact. The reattached control passed edit, Undo, Redo, save and reopen. All nine preflight tests also passed with the published Python SDK 1.0.0.

The independent native DAW adapter now binds editing grants to the attached project instance. REAPER 7.86 switched to another project with the same native revision 2, and the adapter refused Apply, Undo and Redo before transmitting a mutation. It also refused a no-op proposal. After reattaching and editing, Undo restored velocity 100, and Redo, save and reopening in another process preserved velocity 90.

The independent SQLite reference host now binds its edit, Undo and Redo revision token to the project identity and database location. A copy containing the same OSTFP rejects pending proposals from the original project. A proposal that changes no note velocity preserves the revision and both history stacks. Legacy checkpoints remain readable and gain an identity on the next successful write. All six tests passed against the current source and the published Python SDK 1.0.0.

TypeScript, JavaScript and Python capability checks now return the dependency ID and its JSON Pointer in the original profile when availability is unknown or unavailable. Existing diagnostic codes and paths are preserved. Both SDKs verified that the pointer follows the original array position after a reorder.

CLAP reference callbacks can now be correlated by thread ID with a separate capture of scheduler waiting intervals. The verifier distinguishes no observed waits from missing measurements and rejects missing sleep calibration, event loss, another process or incomplete coverage. Synthetic input distinguished callback waits from background waits. The existing Transit recording was replayed with scheduler waits marked unmeasured. Windows system profiling policy prevented WPR from starting the actual capture in this environment.

The corrected CLAP module was verified in Transit 0.7.6 on Windows x64. In the withdrawal case, the request was queued at frame 22,560 and cancelled at frame 36,960 in the same playback generation. Retained audio continued past frame 49,333. The uncancelled case selected the native path at frame 49,333 for 1,667 frames. Both 3,000-frame stereo captures at 48 kHz matched the reference PCM exactly. Replay rejected a modified withdrawal receipt.

The CLAP reference adapter now withdraws a pending switch when its armed frame is set to zero during playback. After a completed switch, native playback continues for that generation. Both selector plug-ins were rebuilt on Windows x64. The standalone test passed cancellation, rearming and cancellation after a switch. The two hardware captures used the earlier binary.

The same CLAP binary was tested with Transit 0.7.6 on Windows x64 hardware. Its 480-frame callback switched at project frame 49,333, matching the 1,024-frame REAPER callback. Without an arm request, retained audio continued. Both host observation points yielded byte-identical stereo PCM for 3,000 frames at 48 kHz. A backward seek to frame 12,000 in Transit invalidated the old request. Only a renewed request switched sources. Blocking waits on hardware and checks on other operating systems remain open.

Connected the C++ selector to a separate CLAP reference adapter. REAPER 7.86 on Windows x64 WASAPI selected native at project frame 49,333 inside a 1,024-frame callback at 48 kHz. The unarmed run stayed on retained audio. Both 3,000-frame master captures matched the reference exactly. Across 223 adapter calls the Debug CRT recorded zero allocations and frees. The longest QPC span was 111.2 microseconds. Process-wide I/O counters recorded zero reads and writes and one other operation. Relocated replay matched and rejected an altered split.

<a id="2つの独立dawでノート分割とostfpのundo再読込を照合"></a>
## Note splitting, Undo and OSTFP reopen across two independent DAWs

On Windows x64, Transit 0.7.6 replayed the Tool proposal used in REAPER 7.86. One native Undo restored the notes and the embedded OSTFP. Redo was confirmed, as was its invalidation by a new edit after Undo. Four fresh processes reopened the saved states, and the notes and OSTFP bytes were compared across both DAWs. The next step is to verify live connection and revision notifications in an independent host. [Acceptance procedure](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="macos-auの2レート実測を再検証する手順を追加"></a>
## Adding replay for the macOS AU two-rate measurements

The 44.1 and 48 kHz AU checks compare restored property lists, bus layouts, 512- and 257-frame partitions and the original OSTFP against an OSTFP with only its detector gain changed. The earlier reference bundle passed ordinary replay and was refused by the mode requiring nine new native captures. CI is configured to capture on macOS and replay the evidence on Windows.

<a id="toolsを含めたwindowsの受入試験を実行"></a>
## Running Windows acceptance with OSTF Tools enabled

All 14 enabled checks passed in the Windows matrix, including Tools editing, saving and discovery, offline processing and rate conversion. The multi-OS comparison report replays route captures under the matrix that retained them and displays them separately from checks that match across operating systems.

<a id="レート変換の比較を受入マトリクスから再検証"></a>
## Replaying rate conversion from the adoption matrix

Transit and the independent WASAPI host captures can now be retained with their own control audio, callback traces and endpoint packet receipts. The adoption matrix checks the SDK, ABI and reference library identities and replays the output verification for each route. [Acceptance procedure](SDK_ADOPTION.md#retain-rate-conversion-routes-in-the-adoption-matrix)

<a id="独立wasapiホストで441-khzのdsp処理と48-khz出力を照合"></a>
## Checking 44.1 kHz DSP and 48 kHz output in an independent WASAPI host

The independent reference host loaded the same CLAP module and matched the same 88,200 frames of the 44.1 kHz reference PCM as Transit. Its 48 kHz output matched the active span of 40 frames from the control PCM played through the same route, with a maximum absolute difference of 9.32 × 10⁻¹⁰. The Transit route yielded 95 active frames, so the results were recorded per route. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzのプロジェクトを48-khz共有出力で検証"></a>
## Checking a 44.1 kHz project through 48 kHz shared output

Transit’s 44.1 kHz callback matched the reference over all 88,200 frames. Playing the reference PCM as a WAV in a separate process through the same output route yielded 95 continuous active frames in each 48 kHz capture, with a maximum absolute error of 4.66 × 10⁻¹⁰. A fixed capture interval separated verification from host shutdown. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="2つのdawで48-khzのエンドポイント波形を照合"></a>
## Comparing 48 kHz endpoint waveforms across two DAWs

The 29 active frames from REAPER and Transit were byte-identical. Predicting the waveform from the Windows master and application levels read during playback gave a maximum absolute error of about 4 × 10⁻¹⁰ in both DAWs. The environment volume stayed unchanged. Exact comparison with the original DSP reference PCM and error after applying playback levels were recorded separately. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="音声セッション照会を採取スレッドから分離"></a>
## Moving audio-session checks off the capture thread

The device frame positions were continuous through the active region of all three control runs. REAPER runs with 144- and 1,024-frame blocks also captured the 29 active frames. Both the control and REAPER had about 7.15% of the reference amplitude. The probe detected competing playback before and during capture and exited without saving PCM in both tests. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="reaperの48-khzエンドポイント採取を単独検証"></a>
## Checking REAPER endpoint capture on its own at 48 kHz

Callbacks at 144 and 1,024 frames per block both matched the reference PCM. Every sample in the two endpoint captures was zero. With the effect removed in the same DAW, the longer control tone was partially captured. Packet time had gaps at 144 frames and overlaps at 1,024. The next step is to use the control tone to check capture continuity. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

All three instrumented control captures without a DAW failed verification. The longest audio-session query in each run took 46–141 ms. The probe records the duration and rejects formats other than stereo before capturing.

<a id="reaperとtransitで48-khzのプロセス出力を照合"></a>
## Compare 48 kHz process output in REAPER and Transit

With the same CLAP binary and saved gain schedule, the REAPER callbacks matched the reference with 144- and 1,024-frame blocks. Both process captures matched the 29 active frames captured in Transit byte for byte. Packet timestamps were continuous, and the two DAWs' results can be replayed from another directory. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインのプロセス採取を48-khzで照合"></a>
## Compare the saved-gain process capture at 48 kHz

The Transit project, shared mix and capture were all set to 48 kHz. In both runs, the 29-frame active process PCM matched the reference. With a 44.1 kHz project, the PCM differed even when captured at 44.1 kHz, while 48 kHz capture reported a rate difference. Each CLAP callback matched and the packet clock was continuous over the signal. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="同じwavでwasapiの単独採取と同時採取を比較"></a>
## Compare standalone and paired WASAPI captures using the same WAV

The same 48 kHz control WAV was played one second after capture readiness. Each of the three acquisition modes was tested three times. Process-only runs matched the source PCM and packet timing in all three trials. Endpoint-only PCM differed in all three trials, and paired capture differed on the process side with packet-clock gaps in all three. The verifier now checks standalone captures individually. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="同じ48-khzのwavで既定エンドポイント採取を対照検証"></a>
## Check the default endpoint capture with a 48 kHz WAV

Playing a known 48 kHz stereo WAV produced a signal in both the process and default endpoint captures. Neither reproduced the complete source PCM. Process packet timestamps revealed a gap within the signal despite zero discontinuity flags. The checker can now replay a comparison against the control WAV. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzのコールバックと48-khzの出力経路を照合"></a>
## Compare the 44.1 kHz callback and the 48 kHz output path

The Transit callback matched all 88,200 frames at 44.1 kHz. A 95-frame signal in the 48 kHz WASAPI process capture corresponded to silence in the default endpoint capture. The replay can distinguish missing coverage from a PCM mismatch. The cause of the silent endpoint capture remains unconfirmed. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzの書き出しをreaperとtransitで照合"></a>
## Compare the 44.1 kHz export in REAPER and Transit

The shared saved gain, filter and delay fixture was exported offline in Transit 0.7.6 on Windows x64. Using the same CLAP binary as REAPER, the callbacks and PCM24 audio matched the reference in both hosts for all 88,200 stereo frames. Short blocks at the boundaries were also checked. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

Transit also reproduced all 88,200 frames in its 44.1 kHz real-time CLAP callback. All 253 measured 441-frame calls completed within 10 ms. The track output was disconnected during the measurement. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzの保存済みゲインをc-abiとdawで照合"></a>
## Verify saved gain at 44.1 kHz through the C ABI and DAW

Added 44.1 kHz to the shared gain, filter and delay fixture with a tempo change. The C ABI matched all 30 frames at four block sizes. In REAPER 7.86 on Windows x64, the callbacks and exports at block sizes of 144 and 1,024 matched the reference across all 88,200 frames. An export shifted by one frame was refused at frame 143. [Acceptance procedure](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="埋め込みostfpの履歴を2ホストで比較する受入手順"></a>
## Compare embedded OSTFP histories from two hosts

Added a procedure to replay Apply, save, reopen, Undo and Redo for the same note edit in each host and compare the notes and candidate OSTFP contents. Fixtures with different ZIP compression matched. Captures naming the same executable or different proposals were refused. A recording from another DAW can be compared with the same command. [Acceptance procedure](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="pythonとnodejsで同じノート分割候補を照合"></a>
## Compare the same note split in Python and Node.js

Node.js staged a note split from the selection and proposal captured in the native embedded OSTFP test. With the same host-assigned note IDs, the result matched the Python candidate's Manifest and member bytes. The ZIP digests differ, so Apply checks the candidate generated for the particular host. A second DAW needs project-owned OSTFP and shared Undo before the embedded transaction can be measured there. [Acceptance procedure](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="ノート分割と埋め込みostfpを同じundoで復元"></a>
## Restore a note split and embedded OSTFP with one Undo

In REAPER 7.86 on Windows x64, an OSTF Tools proposal split one note into two with a gap and saved the edit and the embedded OSTFP in the same Undo entry. The test covered Undo, Redo, discarding Redo after a separate edit, and reopening in a fresh process. The reference test confirmed that the writer refuses a split unless the Tool declares it and preserves audio and Tool settings after a split. The next step is to capture the same embedded history in another DAW. [Acceptance procedure](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="埋め込みostfpとノートのundoredoを照合"></a>
## Verify Undo and Redo of embedded OSTFP and notes

Committed an OSTF Tools edit in REAPER 7.86. Undo restored both the original archive and velocity 90. Redo restored both the candidate archive and velocity 80. A different track rename after undo removed Redo, and a fresh process reopened the source OSTFP and notes intact. The adoption checker can replay the recorded history. [Acceptance procedure](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="単独音源の出力ゲインでプレッシャーを再現"></a>
## Reproduce pressure with gain on a dedicated instrument instance

Added playback verification for a single host and for a host pair. After stopping Transit, unloading the instrument and waiting for the trace captured the gain change at frame 3,600 with 480-frame callbacks. In REAPER and Transit, the two instrument outputs matched byte for byte over 12,000 frames before and after reopening. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

On Windows x64, REAPER 7.86 and Transit 0.7.6 delivered an output gain change to the same CLAP instrument. Both hosts retained the preset and frame 3,600 change after saving and reopening. All four offline exports matched byte for byte over 24,000 stereo frames, and the untouched solo matched across hosts. A comparison now accepts the evidence from two independently collected host captures. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

Added a command for other host developers to generate the same OSTFP and preset as the existing test, a frame-based plan and analytically generated expected WAV files. It can verify a single host capture. The saved and reopened Windows outputs differed from the expected signal by at most 7.45 × 10⁻⁹. Captures from another OS can be compared against the same plan. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

In REAPER 7.86 the sum of the two instruments matched the master within 3.73 × 10⁻⁹. Immediate onset showed a linear fade in the first block of the WASAPI process capture. With 12,000 frames of initial silence, all 24,000 frames matched the master byte for byte at both 144 and 1,024 frames per block, before and after reopening. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

The Windows x64 Debug reference host measured the instrument while it processed gain changes. The controls detected allocations, frees and a synchronous read, and the measured callbacks recorded zero for each. The test compared the gain result with both the scaled clean signal and native pressure, then checked the other instrument and PCM across block sizes. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

Captured two CLAP instrument outputs during REAPER 7.86 playback. At 48 kHz, the observed callback sizes were 144 and 1,024 frames and gain changed at frame 3,600. For each instrument, 12,000 frames matched byte for byte across save, reopen and callback sizes. The maximum difference from the offline mix was 3.73 × 10⁻⁹. Every measured callback finished within its audio block duration. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

Added a cross-OS comparison command. It replays both captures and uses the same OSTFP, preset and SDK version to compare instrument assignment and refusal conditions. It reports PCM byte equality and maximum sample error separately. A duplicate of the Windows capture was refused. A native capture on another OS remains to be collected.

On REAPER 7.86 for Windows x64, the CLAP instance dedicated to the target note received gain 0.12598425 at frame 3,600. The mix was byte-identical after reopening, and the untargeted solo matched its clean reference. The difference from native pressure in Transit 0.7.6 was at most 3.73 × 10⁻⁹. The test refuses a shared instance and exposes the bounded route in the acceptance query. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="重なった2音の片方だけにプレッシャーを適用"></a>
## Apply pressure to one of two overlapping notes

Two instances with the same preset were tested with pressure value 32 on the first note at frame 3,600. Transit 0.7.6 delivered CLAP Pressure only to the target, and its mix differed from the attenuated reference by at most 3.73 × 10⁻⁹. REAPER 7.86's tested route delivered no pressure to the instrument and its mix matched the untreated version. Both hosts preserved the second solo and reproduced their results after reopening. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="2つの音源インスタンスで同音高の発音を維持"></a>
## Preserve overlapping same-pitch notes with two instrument instances

Two notes at the same pitch were routed to separate instances of the instrument with the same authorized preset. Transit 0.7.6 and REAPER 7.86 retained gates at frames 0–4,800 and 2,400–7,200. The 24,000 stereo Float32 frames matched before and after reopen and between hosts. The maximum error against the sum of the solos was 3.73 × 10⁻⁹. Controls with changed instrument state, note end or solo PCM were refused. [Acceptance procedure](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="同音高の重なりをclapコールバックで照合"></a>
## Compare overlapping same-pitch notes at the CLAP callback

CLAP note input and audio were captured in two DAWs before and after reopening. On the same MIDI channel, one host kept the authored starts and ends and the other ended the first note when the second began. After assigning the notes to separate channels, one host preserved both timings and channels. In the other, the instrument received both notes on the same channel with changed end positions. The capability query exposes state recall and note delivery as separate results. [Reproduction steps](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="必須音源プリセットを2つのdawで再読込"></a>
## Reopen a required instrument preset in two DAWs

Transit 0.7.6 and REAPER 7.86 on Windows x64 saved the 12 CLAP state bytes authorized by the OSTFP and reopened their projects in separate processes. Within each host, the 24,000-frame stereo Float32 audio matched. Between hosts, the first difference appeared at frame 2,400 at the start of the second same-pitch note. A portable acceptance bundle and the capability query expose state recall and cross-host waveform differences separately. [Reproduction steps](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="96-khzの受入試験を別のフォルダーで再実行"></a>
## Replay 96 kHz acceptance in a separate directory

The original OSTFP, saved DAW project, exports, callback and digital capture reproduced the same result after copying. The callback matched the expected 60,000 frames. The capture covered the window without packet-clock gaps and was refused for PCM differences. Controls with modified callback audio, packet timestamps and the conversion observation were also refused. [Acceptance procedure](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="96-khzのdaw内再生とデジタル収録を照合"></a>
## Compare in-DAW playback and digital capture at 96 kHz

In Transit 0.7.6 at 96 kHz, 60,000 playback frames matched the expected waveform. The 125 callbacks in the reviewed window had 448 or 512 frames. The WASAPI recording had no packet-clock gaps and its waveform differed. A separate measurement confirmed that the 48 kHz shared endpoint enabled rate conversion on a 96 kHz stream. The procedure now reproduces the expected waveform and checks the callback independently. [Reproduction steps](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="96-khzの直線ゲインを保存再読込"></a>
## Save and reopen linear gain at 96 kHz

The OSTFP media rate determined the conversion from Ticks to frames. The 96 kHz fixture matched a 60,000-frame retained WAV and a native plan with 60,000 gain values. Transit 0.7.6 exported identical audio over 84,128 frames after reopening in a separate process, with zero error against the reference. The 44.1 kHz control with a fractional end frame was refused while preserving the original OSTFP and existing output. Next, compare live callback and digital output at 96 kHz. [Reproduction steps](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="2つ目のdawでフレームごとのゲインを保存再生"></a>
## Save and play frame-held gain in a second DAW

Transit 0.7.6 on Windows x64 saved 30,000 gain values and reopened them in a fresh process. Both stereo exports matched over 42,128 frames, and the WASAPI recording matched the reference over the reviewed 30,000 frames. A control with only four boundary points still differed by up to 0.007804 after reopen and was refused by the verifier. Next, check that the same Tick positions map to the correct frames at a different sample rate. [Reproduction steps](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="独立dawで直線ゲインの連続再生を照合"></a>
## Verify continuous linear gain playback in an independent DAW

REAPER 7.86 WASAPI playback measured CLAP callbacks in 256- and 480-frame blocks. In both runs, 30,000 stereo frames matched the offline reference and the digital recording, with no packet-clock gaps in the reviewed window. The new procedure verifies playback positions, audio and packet clocks together. Next, reopen the same saved gain in another DAW and compare the output with the same reference. [Comparison procedure](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="フレームごとのclapゲイン通知を計測"></a>
## Measure one CLAP gain event per frame

A Windows x64 reference host sent one gain value per frame for 30,000 frames. Both Float32 channels matched the expected values at 48 and 96 kHz with 256- and 480-frame blocks. Over 362 callbacks, the shared Debug CRT observed no allocations or frees, and process I/O counters did not increase. Five tests passed, including the existing CLAP host test. Next, play the same event density continuously in an independent DAW and compare digital output with callback timing. [Reproduction steps](SDK_ADOPTION.md#observe-dense-gain-in-the-clap-reference-callback)

<a id="オフラインのブロック分割を変えて直線ゲインを照合"></a>
## Verify linear gain with different offline block partitions

REAPER's CLAP callbacks processed blocks of 256 and 480 frames. The same linear gain across the tempo change produced byte-identical Float32 in the clip and byte-identical PCM24 renders. The verifier checks callback starts, block lengths and silence before and after the clip. [Conformance procedure](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="テンポ変更をまたぐ直線ゲインをネイティブdawで復元"></a>
## Restore linear gain across a tempo change in a native DAW

The receiver sends linear gain as frame segments split at tempo boundaries. REAPER's ordinary linear envelope differed by up to 65,312 PCM24 codes after reopen. With one held value per frame, the reopened render differed by at most one code. The receiver refuses a request before writing when it exceeds the adapter's declared event limit. [Acceptance procedure](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="保存済みのステップゲインをネイティブdawで復元"></a>
## Restore saved step gain in a native DAW

The reference adapter verifies the automation target, unit and range and gives the host gain values and frames calculated from source ticks. REAPER restored the changes at frames 24,000 and 30,000 in a fresh process. All 42,128 PCM24 frames matched the reference. Moving one recorded point by one frame was rejected during offline verification. [Gain automation handoff](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="同じclapエフェクトの状態を2つのdawで復元"></a>
## Restore the same CLAP effect state in two DAWs

REAPER and Transit saved the same twelve-byte state from the OSTFP and reopened it in fresh processes. REAPER PCM24 and Transit Float32 both matched the 0.75 gain reference exactly over 30,000 stereo frames. The source audio, scan, saved state and exports can be replayed through the adoption matrix. [Native state acceptance procedure](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="代替wav付きostfpからネイティブエフェクトの状態を復元"></a>
## Recall native effect state from an OSTFP with retained audio

The reference receiver can explicitly extract saved state when a host scan lists the effect ID. Transit copied the mono source to both input channels of the CLAP effect and saved the effect at a gain of 0.75. The twelve state bytes and 30,000 output frames matched after reopening in a separate process. The receiver refused native preparation for the linear automation fixture because host-side mapping is required. [Native state handoff](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="dawprojectの書き出し前に省略と代替を確認"></a>
## Review omissions and substitutions before exporting DAWproject

The preview identifies the clip placement and WAV, lists information preserved in the source OSTFP, and identifies automation already rendered into the audio. Export with the reviewed preview digest to reject changes. The saved preview can be replayed without launching a DAW. [Pre-export review](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="同じ代替音声を2つのdawで照合"></a>
## Compare the same retained audio in two DAWs

Transit opened the legacy DAWproject accepted by Studio Pro, but skipped one clip. With the track binding moved to the current layout, Transit placed the same WAV, supported move and Undo, saved the session and reopened it. Replay compares the original OSTFP, WAV and normalized arrangement across both captures and records the digest of the file each host actually opened. [DAWproject receiving procedure](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="異なるdawの出力構成で保存記録を再検証"></a>
## Replay saved evidence for different DAW output layouts

A single checker now handles mono and stereo exports. Replay verified placement and audio from the earlier Studio Pro mono Float32 capture and the Transit stereo Float32 capture. For legacy DAWproject files, replay normalizes only the track binding before comparison. A fresh direct import of the linear-gain fixture in Studio Pro could not be completed. [Replay instructions](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="直線ゲイン付きの代替wavをdawprojectで引き継ぐ"></a>
## Transfer the linear-gain fallback WAV via DAWproject

A checker now regenerates the DAWproject from the OSTFP and preset and verifies the saved reception record without launching a DAW. It rejects separate substitutions of the preset, Undo record, baked lane ID or saved media.

The verified required-preset linear-gain fallback was exported as a clip from frame 12,000 up to frame 42,000 at 48 kHz. Transit 0.7.6 imported the clip directly, undid its move, saved and reopened it in a fresh process. The copied media exactly matched the original PCM. Both Float32 channels matched the reference with the −3 dB path gain to a maximum error of 1.09 × 10⁻⁸ and silence outside the clip. The OSTFP retains the editable automation and preset reference. [DAWproject receiving procedure](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="必須プリセット付きの代替wavを検証"></a>
## Verify retained WAV with a required preset

The conformance matrix now includes linear gain with a required preset. It keeps both the missing and the digest mismatch reports. Replay verifies the diagnostics and identities of the original archive and receipt and confirms that no WAV was created on refusal. Existing matrices remain readable with their original verification scope.

In a receiving environment where the native effect was absent from the scan, the reference checks verified the required preset and the retained WAV with linear gain in the same handoff. Python and JavaScript used distinct codes for missing and mismatched presets and matched 30,000 frames at 48 kHz when supplied with the correct preset. The verified external data also carries through to the in-memory package used for rerendering. This reference test ran on Windows x64. Other operating systems and direct OSTFP opening by independent DAWs remain unverified. Next, reuse these assets and diagnostics in native acceptance tests. [Reproduction steps](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="テンポ変更をまたぐ直線ゲインの代替wavを検証"></a>
## Verify a retained WAV with linear gain across a tempo change

Linear gain on the Source Tick clock was mapped to audio frames. Where the tempo doubled, gain stayed continuous and its per-sample slope doubled. All 30,000 frames from Python and JavaScript matched the integer reference WAV. Editing only the endpoint made both implementations detect the first difference in the old WAV at frame 18,010. [Verify a fallback WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="ゲイン変化を含む代替wavをjavascriptと適合試験で再検証"></a>
## Reverify automated fallback WAV in JavaScript and conformance checks

JavaScript recalculated the gain steps from the saved lane and matched the Float64 and PCM16 verified by Python. Both implementations found the first difference at frame 18,005 when given the old WAV. The conformance matrix retains the save and reopen evidence from both DAWs in a dedicated group. [Verify a fallback WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="保存したゲイン変化まで含めて代替wavを照合"></a>
## Verify a retained WAV with saved gain changes

When the receiving scan does not find the native effect, the receiver applies saved input gain before the filter and delay and compares 30,000 frames of the retained WAV. Changing only the second gain value and updating the hashes causes the old WAV to be refused and identifies the first differing frame. [Verify a fallback WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="オートメーション付きostfpの静的代替レンダーを検出"></a>
## Detect static fallback renders in OSTFP files with automation

The static DSP fallback receiver now detects saved automation. The test added a gain-step lane and updated the document and receipt hashes. The receiver returned the affected lane's ID and location without exporting the static WAV. The test preserved an existing WAV, and both prior static DAW captures replayed successfully. [Verify a fallback WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="発音対象を失ったmidi-20書き出しも証跡に保持"></a>
## Retain MIDI 2.0 exports with missing note addresses

Exports can match before save and after reopen even when per-note pressure was lost. When the pressure-retargeting control is unavailable, the original clip, both exports and the native project can still be retained and the capabilities query explains why. [Export and reopen verification](SDK_ADOPTION.md#exchange-the-audition-as-a-midi-20-clip-file)

<a id="独立clapホストのmidi-20対応宣言を確認"></a>
## Verify an independent CLAP host's MIDI 2.0 declaration

The test host stalled in the note-ports extension during activation. After a local correction to the external binding registration, the same plug-in received the host's MIDI 2.0 declaration. Both 509- and 257-frame partitions matched the order and timing of seven UMP packets and 8000 stereo frames against the reference. [Callback-only verification procedure](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="独立clapホストライブラリのumpとpcmを照合"></a>
## Compare UMP and PCM from an independent CLAP host library

An independent CLAP host library delivered seven UMP packets on Windows x64. With maximum block sizes of 509 and 257 frames, all 8000 stereo frames matched the reference host byte for byte. The standard handler supplied no host capability declaration, and the replay retained that diagnostic. [Callback-only verification procedure](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="ソング位置を提供しないclapホストのump試験を追加"></a>
## Add a UMP test for CLAP hosts without song transport

Added frame-indexed UMP export and callback-only verification for host libraries. The Windows x64 reference host supplied no song position, and seven packets and 8000 stereo frames matched across 16 callbacks. DAW project save and reopen are still covered by the separate check with song positions. [Callback-only verification procedure](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="独立dawでmidi-10の発音と範囲外入力の無音を確認"></a>
## Verify MIDI 1.0 sound and out-of-route silence in an independent DAW

An independent Windows x64 DAW sent the same five MIDI 1.0 messages to the plain instrument and the scoped MPE/MIDI 2.0 instrument. Every callback succeeded, and 6000 stereo frames for each instrument matched byte for byte before save and after reopen. The plain instrument produced sound and the scoped instrument remained silent because the input was outside its route. [Capture and comparison procedure](SDK_ADOPTION.md#use-one-instrument-with-configured-midi-20-and-mpe-routes)

<a id="独立dawのmidi-10配送を適合試験と能力照会に追加"></a>
## Add independent DAW MIDI 1.0 delivery to acceptance and capability inquiry

The MIDI 1.0 traces before save and after reopen are retained with identities that can be checked against the saved project. The capability query reports the independent DAW MIDI 1.0 observation, absent UMP delivery in a second DAW, reference host UMP delivery and file re-export results separately. [Delivery verification procedure](SDK_ADOPTION.md#check-the-host-declaration-and-delivered-ump-independently)

<a id="midi-20の配送判定をコールバック境界まで照合"></a>
## Check MIDI 2.0 delivery against callback boundaries

The CLAP verifier now checks event offsets against the actual callback boundaries. Two reference host runs matched all seven UMPs and their PCM. A native MIDI 1.0 control project in an independent Windows x64 DAW delivered three MIDI 1.0 messages before and after reopening and was refused as MIDI 2.0 delivery. [Delivery verification procedure](SDK_ADOPTION.md#check-the-host-declaration-and-delivered-ump-independently)

<a id="midi-20の再書き出しで失われた情報を特定"></a>
## Identify data loss in MIDI 2.0 re-exports

The before-save and reopened exports of the independent DAW each had two omitted Pitch 7.9 attributes, two changed Per-Note Management messages and eight added channel packets. The new adoption matrix records the diagnostics, and earlier evidence was verified again. [Compare MIDI 2.0 exports](SDK_ADOPTION.md#exchange-the-audition-as-a-midi-20-clip-file)

<a id="auの直接試聴を441-khzと複数のブロック分割に拡張"></a>
## Extend direct AU audition to 44.1 kHz and a second block partition

The prior four-frame macOS capture and saved state were verified. Reference PCM was computed on Windows for the original and detector-gain-edited versions at 44.1 and 48 kHz. The macOS job compares PCM from processing each OSTFP in 512-frame and 257-frame blocks. [Direct AU audition verification](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="windowsのコールバック証跡をsdk適合試験マトリクスに統合"></a>
## Integrate Windows callback evidence into the SDK adoption matrix

The local adoption matrix retained four CLAP and VST3 observations and verified them after relocation. Cross-platform distribution comparison checks the Windows commit and architecture and records the accepted evidence with the Windows results. [Include the evidence in the adoption matrix](SDK_ADOPTION.md#verify-the-windows-callback-evidence-bundle)

<a id="clapとvst3のコールバック証跡を配布検証に追加"></a>
## Add CLAP and VST3 callback evidence to distribution verification

The Windows Debug distribution workflow now bundles the two probes and plug-ins, four test logs and a receipt with SHA-256 identities. A fresh local build recorded the evidence and verified it after relocation. [Distribution evidence verification](SDK_ADOPTION.md#verify-the-windows-callback-evidence-bundle)

<a id="vst3のサイドチェイン処理でコールバック内の資源使用を検証"></a>
## Verify callback resource use in VST3 sidechain processing

The Windows x64 reference host measured 512 callbacks each at 44.1 kHz with 64 frames and 48 kHz with 256 frames. PCM matched the reference, including the short final block. No shared Debug CRT allocations or frees and no increase in the process I/O counters were observed during processing. [VST3 callback verification](SDK_ADOPTION.md#observe-vst3-sidechain-callback-resources)

<a id="clapのサイドチェイン処理でコールバック内の資源使用を検証"></a>
## Verify callback resource use in CLAP sidechain processing

The Windows x64 reference host measured 512 callbacks each at 44.1 kHz with 64 frames and 48 kHz with 256 frames. PCM matched the reference in both cases, with no observed shared Debug CRT allocations or frees and no increase in process I/O counters. Device deadlines are covered by a separate test. [Callback resource verification](SDK_ADOPTION.md#observe-clap-sidechain-callback-resources)

<a id="441-khzでもvst3サイドチェインのマスターpcmを検証"></a>
## Verify VST3 sidechain master PCM at 44.1 kHz

A Windows x64 DAW restored VST3 from a 44.1 kHz mono source. All 720 frames in each phase matched the reference within tolerance after connect, detach, Undo and reopen in a fresh process. The test used the host's Dummy Audio backend and recorded the capture scope and measured rate. [Verification at a second sample rate](SDK_ADOPTION.md#verify-a-master-capture-at-a-second-sample-rate)

<a id="2つ目のdawでvst3のモノ入力とプリセット復元を検証"></a>
## Verify mono VST3 input and preset restoration in a second DAW

A mono OSTFP with the same VST3 component state was used to verify preset restoration, state readback, save, Undo and reopen. Import and disconnection were separate Undo operations. The test compared saved pan and PCM. [Mono input and preset verification steps](SDK_ADOPTION.md#prepare-a-reference-preset-and-verify-a-mono-vst3-host)

<a id="外部dawのvst3サイドチェインを保存して再検証"></a>
## Save and replay a VST3 sidechain in an external DAW

The test restored the VST3 component state from the original OSTFP. State matched with the route active, detached, undone and reopened. Each 720-frame offline render and process capture was within tolerance. [VST3 restore and replay](SDK_ADOPTION.md#reopen-a-native-vst3-sidechain)

<a id="実測1441024フレームのブロックでpcmを比較"></a>
## Compare PCM at observed block sizes of 144 and 1,024 frames

The 128-frame setting produced observed 144-frame blocks, and the 1,024-frame setting produced observed 1,024-frame blocks. In both partitions, the master and process captures of active, detached, Undo and reopen each matched all 3,000 frames. [Block records and replay](SDK_ADOPTION.md#compare-two-observed-master-block-partitions)

<a id="2つ目のdawで同じostfpのサイドチェインを復元"></a>
## Restore the same OSTFP sidechain in a second DAW

The test restored CLAP state from the same OSTFP and compared the master and process captures for the active, detached, Undo and reopened phases. All 3,000 frames matched for each phase. [Replay instructions with timeline placement](SDK_ADOPTION.md#replay-a-second-host-with-a-timeline-aligned-master-capture)

<a id="プロセス収録と音声出力先の収録を個別に検証"></a>
## Verify the process and endpoint captures separately

All 3,000 frames matched the reference in each of three process-only captures. The three endpoint-only captures reported 61 to 78 discontinuities. Master PCM matched in all six trials. [Independent capture steps](SDK_ADOPTION.md#run-the-two-observers-independently)

<a id="windowsの音声出力先を同時に観測"></a>
## Capture the Windows render endpoint in the same run

Added simultaneous capture from the master tap, target process and default render endpoint. The master matched in all six event-driven runs, and all six endpoint captures reported discontinuities. The two loopbacks need to be tested independently. [Render endpoint capture steps](SDK_ADOPTION.md#observe-the-shared-endpoint-in-the-same-run)

<a id="マスター出力とプロセス収録を同じ再生で照合"></a>
## Compare the master output and process capture during the same playback

In six new processes, the master output matched the OSTFP reference every time. Only the process capture was silent in the three runs immediately after readiness. Both matched in the three runs one second later. This places the observed divergence after the master tap. [Simultaneous capture comparison](SDK_ADOPTION.md#compare-the-master-tap-and-the-process-capture)

<a id="再読込後のpcm不一致をパケット時刻と照合"></a>
## Compare reopened PCM mismatches with packet clocks

In the earlier mismatch, 75 frames from 1824 through 1898 were silent. Playback immediately after the capture readiness signal in new processes failed all three comparisons. Playback one second after the signal matched all three times. The six receipts reported zero discontinuity and timestamp error flags. [Packet clock verification](SDK_ADOPTION.md#compare-real-time-process-output-with-the-same-ostfp)

<a id="外部dawのリアルタイム出力をostfp参照値と照合"></a>
## Compare external DAW real-time output with the OSTFP reference

An external Windows x64 DAW supplied process captures for the active, detached, Undo and fresh-process reopen phases. The test compared 3,000 frames from each capture against the reference from the original OSTFP. [Capture records and replay steps](SDK_ADOPTION.md#compare-real-time-process-output-with-the-same-ostfp)

<a id="外部dawのネイティブ取り込みを受入マトリクスで再検証"></a>
## Replay the external DAW native import with the adoption matrix

The check regenerates imported inputs and reference PCM from the original OSTFP. It compares the active, detached, Undo and reopened WAVs and binds each routing observation to the hashes of the DAW project and WAV. [Evidence format and replay instructions](SDK_ADOPTION.md#replay-the-native-host-saves)

<a id="sdkで開いたostfpから外部dawにサイドチェインを構成"></a>
## Reconstruct a sidechain in an external DAW from an OSTFP opened by the SDK

The SDK checked the original media and plug-in state and created a session through the DAW's audio import, restore and routing APIs. The active, detached, Undo and fresh-process reopen PCM matched the reference computed from the original OSTFP. [Preparation and import instructions](SDK_ADOPTION.md#reconstruct-the-selected-sidechain-through-native-host-apis)

<a id="dawproject受信後のサイドチェインを保存記録から再検証"></a>
## Replay sidechain routing after DAWproject import

The adoption matrix retains the receiver's routing observation and the saved project and WAV from all five phases. Replay recalculates PCM from the original OSTFP and checks each saved file against the hashes in its routing observation. [Evidence format and replay instructions](SDK_ADOPTION.md#replay-the-saved-dawproject-sidechain-route)

<a id="ostfpのサイドチェイン入力をdawproject経由で引き継ぎ"></a>
## Hand off OSTFP sidechain inputs through DAWproject

The handoff writes a muted detector input and records the original route and plug-in state in the preview. An external Windows DAW opened the DAWproject, set up the detector, saved the project and verified Undo and reopen. All five exports matched the PCM reference derived from the OSTFP. [Conversion and acceptance steps](SDK_ADOPTION.md#hand-the-selected-sidechain-inputs-to-a-dawproject-receiver)

<a id="3形式のostfp直接試聴を保存して再検証"></a>
## Retain and replay direct OSTFP auditions across three formats

The matrix distinguishes measured CLAP and VST3 PCM from AU reference PCM. It reconstructs media, score time and state from the original OSTFP and verifies the evidence without executable files. [Save and replay the evidence](SDK_ADOPTION.md#replay-retained-direct-auditions)

<a id="ostfpの直接試聴をau参照ホストへ接続"></a>
## Connect direct OSTFP audition to the AU reference host

The receiver checks the 48 kHz mono inputs, output and detector port, then reads back the saved property list before sending PCM. Four samples from the existing macOS recording matched the computed reference. A new native run of the AU path is still pending. [AU acceptance procedure](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="ostfpの直接試聴をvst3参照ホストへ接続"></a>
## Connect direct OSTFP audition to the VST3 reference host

On Windows, the host read back the saved state and auditioned 48 kHz mono and 44.1 kHz stereo with a mono detector. It also auditioned the detector-gain edit and verified that the program input and plug-in state were preserved. [VST3 acceptance procedure](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="ostfpを直接開いてサイドチェインの試聴を準備"></a>
## Open OSTFP directly to prepare a sidechain audition

The SDK resolved media, saved state, detector ports and score placement, then fed the CLAP reference host from memory. Three cases at 44.1 and 48 kHz matched the existing PCM byte for byte. Missing assets on active routes and incompatible ports were refused before playback. [Reference host audition steps](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="共有ostfp由来のdaw計測を受入マトリクスに収録"></a>
## Retain DAW captures from the shared OSTFP in the acceptance matrix

The matrix retains the detector inputs, processor and recorded PCM, and callback clocks from two DAWs. It binds them to the original OSTFP used in the three-format reference test and replays the checks after relocation without starting plug-ins. [Save and verify the measurement records](SDK_ADOPTION.md#retain-the-projected-daw-captures-in-the-acceptance-matrix)

<a id="共有ostfp由来のサイドチェイン入力を2つのdawで計測"></a>
## Measure sidechain inputs from the shared OSTFP in two DAWs

The saved CLAP inputs were expanded into 3,000-frame WAVs. Two independent DAWs captured the callbacks, detector input and output PCM. In each run, the processor output and the separately recorded DAW output matched byte for byte. [WAV preparation and measurement steps](SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws)

<a id="共有ostfpを別の参照ホストで再計測して照合"></a>
## Cross-check the shared OSTFP in a second reference host

The four original cases can now be reopened and captured byte for byte. The acceptance comparison checks saved state and source material and compares PCM for formats run on both receivers. A CI step now checks native coverage on Windows and macOS. Local verification used two Windows captures. [Host-to-host verification steps](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="3形式の共有サイドチェイン試験を受入マトリクスに収録"></a>
## Add the shared three-format sidechain test to the acceptance matrix

The matrix retains the routes, gain edits and PCM from the shared OSTFP. Verification works after moving its folder and requires no plug-in execution. It identifies the new CLAP and VST3 captures separately from the AU reference values compared with an earlier capture. [Replay the acceptance matrix](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="clapvst3auで1つのサイドチェイン検出素材を共有"></a>
## One sidechain detector shared by CLAP, VST3 and AU

We checked all three formats’ ports in one OSTFP. Python and JavaScript verified that changing only the VST3 or AU detector gain preserves the other routes and saved plug-in states, and that the original OSTFP can be restored byte for byte. We captured CLAP and VST3 again on Windows. The AU sample values were checked against the existing macOS capture. A fresh AU run on the shared OSTFP remains unverified. [Shared project and verification steps](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="clapvst3auのサイドチェイン記録を形式別に再検証"></a>
## Replay CLAP, VST3 and AU sidechain evidence by format

The Windows CLAP and VST3 reference hosts reran the shared OSTFP and verified the VST3 detector gain edit and original-state reopen. The separate retained AU capture verified its route and PCM. The adoption matrix retains each format's ports and binding refusals. [Capture format and verification steps](SDK_ADOPTION.md#retain-sidechain-evidence-by-plug-in-format)

<a id="サイドチェイン計測アダプターをソースから再現"></a>
## Reproduce the sidechain detector adapter from source

Both the Portable DSP and independent scalar variants were built from the shared source and tested again in two DAWs. Callback detector and PCM values matched the reference. The separately recorded downstream output also matched the plug-in output byte for byte. [Build and test the reference adapter](SDK_ADOPTION.md#build-the-detector-adapter-from-source)

<a id="オートメーションの処理境界で検出入力を直接計測"></a>
## Measure detector input directly at an automation boundary

Two DAWs recorded 3,000 frames each of detector input before and after gain and matched the OSTFP-derived reference. The point at project frame 5,120 aligned with a host callback start in one run and a DSP sub-block start in the other. [Recording and replay instructions](SDK_ADOPTION.md#observe-the-detector-at-an-automation-boundary)

<a id="サイドチェインのdaw記録を受入マトリクスに追加"></a>
## Add DAW sidechain captures to the adoption matrix

The sidechain measured in two DAWs can now be replayed using detector input reconstructed from the saved OSTFP and the recorded processor spans. The report records the source frame, expected detector sample and automation gain at the start of each span. [Capture format and verification steps](SDK_ADOPTION.md#retain-sidechain-playback-in-the-adoption-matrix)

<a id="保存済みゲインのdaw記録を受入マトリクスで再検証"></a>
## Replay saved-gain DAW captures in the adoption matrix

Three 48 kHz loop captures and one 96 kHz offline export were saved with the SDK and C ABI versions. After relocation, 102 files verified with no DAW running. Altered input WAV, PCM, block timing or ABI data was refused even after recomputing inventory hashes. [Capture format and verification steps](SDK_ADOPTION.md#retain-independent-daw-captures-in-the-adoption-matrix)

<a id="ブロック途中のclap位置通知でゲインとdsp状態を復元"></a>
## Restore gain and DSP state at a CLAP position change within a block

The reference host delivered forward and backward jumps within eight-frame callbacks at 48 and 96 kHz. PCM matched the reference. An out-of-block event was refused before audio or DSP state changed. Each rate measured 520 callbacks with no increase in shared Debug CRT allocation/free or process I/O counters. Host-split processing also passed again in two DAWs. [Reproduce the conformance test](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="ブロック長で割り切れないループのclap通知を検証"></a>
## Verify CLAP signalling when the loop length is not a multiple of the block size

A 24,144-frame loop at 48 kHz showed that both DAWs split callbacks at the wrap and reproduced the expected saved-gain PCM. One host also supplied seconds loop bounds. The verifier identifies block starts, within-block events, seconds loop bounds, and missing evidence. [Reproduce the conformance test](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="ループ境界で保存済みゲインとdspの履歴を検証"></a>
## Verify saved gain and DSP history at loop boundaries

Two DAWs played a 48 kHz loop with two wraps for each block size of 144, 480 and 1,024 frames. The measured PCM matched an oracle that restored gain on each project position jump and cleared filter and delay history. The hosts did not call CLAP reset at the wraps. [Reproduce the conformance test](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="実dawの96-khz書き出しで保存済みゲインを照合"></a>
## Verify saved gain in a 96 kHz DAW export

A Windows DAW processed the OSTFP-derived gain steps using blocks of 144 and 1,024 frames. All 192,000 frames matched both the Float32 callback and PCM24 export references. The offline timing and audio comparison were recorded separately. Playback through a 96 kHz device remains unverified. [Reproduce the conformance test](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインの音声処理でメモリー確保とioを計測"></a>
## Measure allocation and I/O during saved gain processing

The Windows reference host measured 516 callbacks each at 48 and 96 kHz and compared PCM across seeks and resets. No shared Debug CRT allocation, free or process I/O increase was observed. Calibration detected allocation, free and a synchronous read. [Reproduce the conformance test](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインを再生中のシークで復元"></a>
## Restore the saved gain after a seek during playback

Two DAWs sought to frame 64,800 at 48 kHz. The captured playback matched the output with the saved gain restored and the filter and delay history cleared. One host called CLAP reset and the other signalled the seek by jumping its play position. [Reproduce the conformance test](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインを2つのdawのclapコールバックで検証"></a>
## Saved gain verified in CLAP callbacks in two DAWs

At 48 kHz, both DAWs matched the expected filter and delay output for all 96,000 stereo frames in blocks of 144, 480 or 1,024 frames. With 144-frame blocks a gain change fell on the first frame of the second block. [Prepare the input and replay the verification](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)
