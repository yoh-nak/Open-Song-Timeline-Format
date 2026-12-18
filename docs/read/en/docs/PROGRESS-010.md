<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-010.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-010.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-010.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-010.md)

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

[All entries](PROGRESS.md) · 901–1000

<a id="c-direction概要でvocalfreedomの設定と候補を取得"></a>
## C++ Direction Summary to get the vocalFreedom settings and candidates

The Voice, lyrics, melodic policies, compliance policies, arbitrary voice species, and alternative phrase candidates are returned in the form. Keep the listing order of candidates and phrases, and match CLI output with the candidate score. By means of public structural changes, the user will be rebuilt. Differences are tested and the results are waiting.

<a id="c-direction概要でphrasingの設定を取得"></a>
## C++ Direction is a phrasing setup.

Compliance policy, length and onset density range, deployment, circular, energy, and motivation reference returns in the form. Updated CLI examples and score density comparison of candidates. Public structures need to be rebuilt. The difference is checked, and I'm waiting.

<a id="c-direction概要からimprovisationのピッチ指定を取得"></a>
## C++ Direction Summary to Improvisation

Compliance Policy, Pitch Source Type, Harmony Scale ID's Specification Order, Explain Scale's Main Sound, Pitch and Any Label Returns in Form. We added four methods of parameters to the comparison objects of the CLI example. For public structure changes, the user side needs rebuilding. Differences are tested. The results are waiting.

<a id="c-direction概要から演奏ロールと音域を取得"></a>
## C++ Direction to play roles and audio fields.

Add the typing values of playingRole and pitchRange to the public review and match the original score in the CLI example. Other types of parameters remain public. After public structure changes, the user will be rebuilt. Differences are tested. Additional waiting. The previous phrasing listing test was passed on CI 46245289218, as well as Ubuntu and macOS.

<a id="c-score概要でtrack-directionの時刻と種類を取得"></a>
## The C++ Score Summary provides track direction time and type.

Track separate to return the ID, type, time and label of the Direction in declaration order and distinguish between points and intervals without length. I have updated the CLI examples and candidate score comparison. The public projection of the parameters remains. After public structure changes, the user will be rebuilt. The difference has been tested, and ICI is waiting for the result.

<a id="phrasingとvocalfreedomの対照試験を両osで確認"></a>
## Check the phrasing and vocalFreedom counter test on both OSs

In the native test of Ubuntu and macOS, it confirmed the rejection of the phrase length (46245115825), undeclared Voice (46245173810), and other document alternate phrase (46245224766). The normal example was accepted. The new listed value CI 46245289218 is running. Update the STATUS.json and SDK compatibility tables.

<a id="cでphrasingの列挙値を検査"></a>
## Test the list value of phrasing in C++.

Fixed Core’s development, contour, and energyShape are combined in a separate set of values. The rejection of the case of entering an effective ascending in the contour into energyShape was opposed to the acceptance of rising. Differences are tested. The results are waiting.

<a id="vocalfreedomの候補phrase文書所属を対照試験に追加"></a>
## VocalFreedom candidates add the phrase document to the counter exam

The Voice's lyrics document has added two candidates referring to the acceptance examples and a refusal examples that have moved one phrase to another existing document. Differentiate the existence of the Phrase ID and the voice belonging to the document. Differences are tested and the results are waiting.

<a id="cでvocalfreedomのvoiceと歌詞候補を照合"></a>
## In C++, vocalFreedom’s Voice and Lyrics Candidate

Resolve Voice from the same Track and check lyrics, melody policies, adherence, and arbitrary vocalizationKind. Request only alternatives and match each phrase to the Voice lyrics document. Add the correct Voice and non-proclaimed Voice counter test. Differences are tested and the results are waiting.

<a id="cでphrasing-directionの長さ密度motif参照を検査"></a>
## Test the length, density and motivation of the phrasing direction in C++.

Following fixed Core's phrasingDirectionParameters, check the adherence, presence of music properties, length and density number range, and reference to MotifRef's Frase Template. The upper length lower limit was added equal acceptance and reverse refusal. The listing values and VokalFreedom details remain. The difference is checked, I wait.

<a id="cでpitchrangeとplayingroleのパラメーターを検査"></a>
## Test the parameters of pitchRange and playingRole in C++

Check the top-down limit of the audio range from 0 to 127, up-to-down, strict/preferred, and playingRole refuses empty letters. Added acceptance examples that specified the same pitch to the upper bottom limit and only one rejection examples that lowered the upper limit. Differences are tested. Additional exam is waiting.

<a id="vendor-directionの点と区間を混在させる入力を検査"></a>
## Check the input to mix the point and area of vendor Direction.

The point indication added the acceptance examples including untransparent data and the refusal examples associated with the beginning and period of the same declaration. The test also confirms that the content of untransparent data is not interpreted. The difference is checked, I wait. The previous key inter-regional test was passed by both OS at CI 46244803566.

<a id="cでtrack-directionの点と区間の時刻を検査"></a>
## In C++, check the point and time between the track direction.

It distinguishes vendor’s point and range and other directions also limit start and end to the safe Tick range. The playingRole end added top-limit candidates and 1 Tick above candidates to the confrontation exam. Differences are tested. The results are waiting.

<a id="cでtrack-directionの宣言idを共通集合へ登録"></a>
## In C++, track Direction declaration ID is registered to the common collection.

Direction ID was combined with track, clip, note and other unread declarations, adding candidates to reuse Track ID to the refusal. Differences are tested. Additional exam is waiting. In the previous CI 46244669035, 46244741717, the harmony Scale range and the entire song and explanation scale test passed with Ubuntu and macOS. The entire inter-regional key testing is conducted at CI 46244803566.

<a id="cでimprovisationの全区間にわたり実効keyを検査"></a>
## In C++, you will be able to check the key through the entire Improvisation area.

The direction starts and changes within the range. If the end Tick is out of range, it will be accepted and the same Direction will be delayed by 1 Tick and if the end Tick is included, it will be added a counter test that will refuse. Differences are tested. The results are not confirmed.

<a id="cでimprovisationの曲全体scaleと明示scaleを検査"></a>
## In C++, the Improvisation song’s whole scale and explanation scale are tested.

The Core 5.4 inheritance will check the Direct Start, Duration and Adherence and when the songscale is selected, the existing entire song scale will be required. In explicitScale, we test the main sound and pitch. The whole song was added to the exams of Scale and No. Effective KeyScale’s entire area of solution is subject to the future. Differences are tested and the results are waiting.

<a id="和声scale参照の欠落とdirection範囲外の重複を試験"></a>
## Harmony Scale Reference Failure and Repeat External Direction Range Testing

A rejection case, except one of the Scale referred by Direction, and a rejection case that is outside the half-open interval of Direction with the same repeat. Additional exam is waiting. In CI 46244442985, the 7 Key mode was passed by both Ubuntu and macOS. Differences are tested.

<a id="cでimprovisation-directionの和声scale重複を検査"></a>
## C++ improvisation direction harmony scale repetition.

Following the fixed version of Complete Manual §103, resolve the HarmonyScales reference and check the half-open interval that crosses within the Direction. The reference order opposedly accepted the neighboring areas, and repeatedly added a test that refused. Differences are tested and the results are waiting. The previous 7 mode tests were passed on Ubuntu with CI 46244442985, and macOS was not completed.

<a id="実効keyの境界競合試験と和声の順序を両osで確認"></a>
## Check the limit, competition and harmony order in both OSs.

In CI 46244373067, after the modification, the harmony objects were ignored in order and booting speed sequence, and the effective Key switched, unknown mode, competition and recovery. The original test of Ubuntu and macOS has passed. The CI 46244442985, which has increased the full mode, is running at the time of confirmation. I have updated the STATUS.json and the corresponding table.

<a id="実効key-scaleで規定7モードを試験"></a>
## Key Scale test 7 modes.

Add minor, phrygian, lydian, mixolydian, and locrian to the existing major and dorian and match the complete pitch collection of the specified Tick. The recovery case from unknown modes and simultaneous competition is also ⁇ ined. Differences are tested. The results of the previous CI 46244373067 and additional tests are waiting to be confirmed.

<a id="実効keyのciを止めていた和声試験データを修正"></a>
## Fixed the harmony test data that stopped the Key’s CI.

CI 46244243771 failed to read the normal examples of harmony order on both OSs. Because the two declarations derived from the same Chord had the same ID, they assigned a unique ID to the speed sequence missing side. Differences are tested. The verification of the harmony order and effect key after modification is CI waiting.

<a id="c実効key-scaleの未知モード競合回復を試験"></a>
## C++ Effects Key Scale Unknown Mode, Competition and Recovery Test

In the unknown mode and simultaneously Tick's multiple modifications, the unresolved continues and the solution will be reopened with subsequent single modifications to the candidate OSTFP's CLI exam. Differences are tested. The results are not confirmed.

<a id="実効key-scaleをcli例と候補試験に接続"></a>
## Connect Key Scale to CLI exam and candidate exam.

Call API from the arbitrary KEY_TICK argument. The candidate in the OSTFP is C major right before the change, D.D.Dorian at the time of change, and unsolved at the time of the unconformity start. The existing output of one argument remains. Differences are tested. The results of the exam are waiting.

<a id="cで有効なkeyから規定のscaleを導出"></a>
## Improve standard scale from active key in C++.

In accordance with the Complete Manual §101 of fixed 5.4 documents, 7 types of default modes are derived from the initial key or immediate modification of the specified Tick. In unconformity, unidentified, unknown mode and simultaneous competition returns unresolved. The entire song’s Scale and harmony Scale are independent API. Differences are tested. The API-indicated execution test was not carried out.

<a id="曲全体のscaleのc出力を両osで確認"></a>
## Check the C++ output of the entire song Scale on both OSs.

In CI 46243959419, the Ubuntu-macOS Native Test matched SongScale with a candidate score. The verified output range for harmony zones, objects, pitch and booting was also included in the SDK response table. The CI 46244027813, which combines multiple objects' order and speed sequence disregard, is running at the time of confirmation. The scale choice remains.

<a id="和声概要で複数対象の順序と速度配列の省略を検査"></a>
## Harmony Overview Tests the order of multiple objects and the speed sequence.

Notes, Chord Track, Scale and Chord Voicing without a speed sequence were added to the same candidate. The original score and CLI summary match order and neglect. The new IU is not confirmed. In the previous CI 46243873243, duplicate pitch and zero-speed output passed through Ubuntu and macOS. Differences are tested.

<a id="c和声概要で曲全体のscaleを取得"></a>
## C++ Harmony is a full-scale version of the song.

Add any songscale to OstfScoreOverview and return the ID, head-sound, pitch labels that are written in the song. CLI also came out and added to the match with the candidate Score. Public structures need to be rebuilt. Differences are tested. Additional exam is waiting. In the previous CI 46243741183, 46243805162, the output fusion of species and pitch and other objects passed through Ubuntu and macOS.

<a id="c和声概要でボイシングを取得可能にする"></a>
## C++ Harmony to make it possible to voice.

Get from Chord the listed pitch and any speed sequence. Repeat pitch, no speed sequence, keep individual null and match existing counter case and CLI output. The public structure needs a rebuilding to change. Differences are tested and the results are waiting.

<a id="cの和声概要から和声の主音根音音程を取得"></a>
## The C++ harmony summary gives the core sound, root sound and pitch of harmony.

Tested Scale main sound and pitch, Chord root and base pitch reflected in public review and CLI examples. Keep the pitch order. The candidate score and output exam are updated. For public structural changes, the user will be rebuilt. Differences are tested. The results are not confirmed.

<a id="cの和声概要でscale対象を取得可能にする"></a>
## The C++ harmony summary makes Scale objects accessible.

We added the scale explanation objects in the harmony area in a group of species and IDs. Keep the declaration order and exit the objects in the CLI case. He added targets to the output score. For public structure changes, the user side needs rebuilding. The pitch sound project remains. The difference is checked, I wait.

<a id="cのscore概要からchordscaleの区間を取得可能にする"></a>
## C++ Score Summary makes it possible to obtain the Chord Scale area.

Add a list of harmony zones to the end of OstfScoreOverview and return the declaration order ID, start, length, and any labels for each type. The CLI example also extract the same information and match the candidate score in CI. Due to the increased layout of public structures, the user side will be rebuilt. Pitch and objects public projections, effective Scale choices remain. Differences are tested. I wait for the result. The previous booting test was passed on the Ubuntu macOS of CI 46243546410.

<a id="cの和声参照と曲全体のscaleを両osで確認"></a>
## C++ Harmony Reference and Scale of the entire song in both OSs

CI 46243278644, 46243354963, 46243414264 and 46243474208 were tested by Ubuntu macOS. Species different scale objects, pitch 0 lack, and the entire song’s scale ID collision and pitch repeat were refused. The latest Chord booting test is running at CI 46243546410. It was recorded in STATUS.json and SDK corresponding tables.

<a id="cで構造化chordとボイシングを検査"></a>
## Testing the structuring chord and voice in C++.

Refer to the Chord of Core 5.4 and check the root and pitch group, the basic writing, the boiling pitch and any velocity response. Repeated pitch and zero speed accepted, and added a test that refused long-range disconformity with the speed sequence. The difference is checked, I wait.

<a id="曲全体のscaleにもcの音程id検査を適用"></a>
## The entire song scale also applies C++ pitch ID testing.

In Core 5.4, the song.scale also applies the test of the writing and pitch collection as the harmony Scale, and it enables the ID to be registered in the common declaration collection. Normally, we added a rejection test, including identity collision with Track and repeated pitch. Differences are tested. I wait for the result.

<a id="cで和声scaleの主音と音程集合を検査"></a>
## Test the core sound and pitch collection of the harmony scale in C++

Following the spelledPitchClass and Scale intervals of the core, test the main sound scripture and unreplicated 0 to 11 pitch sets, including 0. Added candidates except 0 to be opposed to the existing normal example. The difference has been tested, and ICI is waiting for the result. Scale’s effective choice is out of scale.

<a id="cで和声scaleの対象参照を種別とidで解決"></a>
## In C++, harmony scale is defined by type and ID.

The Core 5.4 scale objects match the Section, Track, Clip, Chord Notes and refuse to fail, differentiate or repeat. Add a receiving example referring the same Chord ID as a Chord and a refusal example referring as a Note. Differences are tested. I wait for the result. The scale and pitch tests remain.

<a id="c概要のid時刻照合に和声chordsとscalesを追加"></a>
## Add harmony chords and scales to the C++ ID and time-resume.

Register the harmony event in Core 5.4 in the Common Declaration ID and check the period in a secure Tick range. I accepted the Chord of the Indigenous ID and added a counter test to refuse the same ID as Track. Harmony objects reference and pitch details remain. Differences are tested. The results are waiting. The previous vacuum kit and no declaration Slots and the lower MPE tests were passed by both OS at CI 46243087225 and 46243013890.

<a id="ドラムキットを指定できる推論trackをcで検査"></a>
## You can select the Drum Kit to test Track in C++

Following the description of Core 5.4's drumKitId, if there is only a pitchNote in the Track that has missed the sort, the kit will be refused to be specified. Track handling, including air track and slot, was ⁇ ined. I added a rejection to I.I. Differences are tested. The implementation results are not confirmed.

<a id="ドラムキットのnote所属を対照試験に追加"></a>
## Add the Note of the Drum Kit to the Confrontation Exam

The Sound Slot declared within the same Score was referred to by Note and added a test that returns a summary only if you are a member of the specified kit. Only change the list of kits and differentiate the existence of the slot and the kit belonging. Differences have been tested and the results are not confirmed.

<a id="cでドラムキットのsound-slot参照とtrack所属を検査"></a>
## In C++, check the sound slot reference and track membership.

Core 5.4 inherited drumKit ID and Sound Slot list read, and detect Notes using unreclamated Slots, unreclamated Kit, and out of Kit Slots. Accept the empty kit and add the counter test to refuse the unknown slot. Differences are tested. The results are waiting.

<a id="mpe下側ゾーンのメンバー対照試験を追加"></a>
## Add MPE Membership Confrontation Exam in the lower zone

The upper-zone members acceptance and master refusal passed through the CI 46242855732 as well as the Ubuntu macOS. If one member was declared in the lower zone, they accepted Channel 2 and added a test that refused 3 members outside of the general MIDI range. Differences are tested. The new exam is waiting.

<a id="cのmidi-note参照と明示チャンネルを両osで確認"></a>
## Check the MIDI Note reference and explanation channel in both OSs.

I checked the MIDI event’s Note reference at CI 46242707208 and rejected Track ID. In 46242779192 Notes accepted the explanation channel 16 and rejected 17. The Native Examination of both OS passed. MPE members' CI 46242855732 is running at the time of confirmation. It has recorded the verification range in STATUS.json and SDK corresponding tables.

<a id="cでmpe-noteの明示チャンネルをゾーンと照合"></a>
## In C++, the MPE Note canals are connected to the zone.

Core 5.4 Complete Manual §93–94 calculates the range of membership channels. He accepted the upper zone channel 15 and added a counter test to reject the Master 16 as the Note's explanation channel. The treatment of the channel is not changed. Differences are tested. The new exam is waiting. The previous CI 46242525094 was successful in both native and distribution operations, and the MIDI time and Pitch Bend test were successful in both 46242582254 and 46242641234 operations.

<a id="cでnoteに明示されたmidiチャンネルを検査"></a>
## Test the MIDI channels specified in Note in C++

Following the 1 to 16 set by Core 5.4, we added a counter test that accepted Channel 16 and rejected 17. Track's inheritance and MPE members' meaningful solutions are not implemented. Differences are tested. Additional exam is waiting.

<a id="cでmidiイベントのnote参照を解決"></a>
## C++ solves the MIDI Event Note Reference

The Core 5.4 MIDI event targetNoteId is linked to the Note in the Score and other valid IDs are refused. Check the Program Change and Channel Mode that has no reference. The Pitch Bend validity test and the same event refused to indicate the Track ID. The Channel Pitch means integrity. Differences are tested. The results are waiting.

<a id="cでmidiイベント型ごとの値を検査"></a>
## Test the value of each MIDI event type in C++.

Test the total number required in the 6 events type of Core. It distinguishes the control range between Control Change and Channel Mode, and the Pitch Bend is 14 bits. 16383 and 16384 counter-examinations were added. Physical output, channel resolution, and reference notes remain meaning integrity. Differences are tested. The results are waiting.

<a id="cでmidiイベントのid絶対tick明示チャンネルを検査"></a>
## In C++, check the MIDI event ID, Absolute Tick and Explain Channel.

The Core 5.4 Clip relative start is tested in the range that can be converted to a position above the Score, and negative relative start is permitted if the absolute position is non-negative. MIDI event ID is matched with the unread declaration and the explanation channel is 1 to 16. The score was accepted with 0 Tick and added a counter test rejected with 1. There will be other routing values. Differences are tested and the results are waiting.

<a id="cでtrackのmidiモードとmpeゾーンを検査"></a>
## Test the MIDI mode and MPE zone of Track in C++

Core 5.4 inheritance trackMidi and mpeSettings conditions, check out channels 1 to 16, exclusive settings for modes, MPE upper/lower and members 1 to 15. MPE members added 15 and 16 counter exam. Differences are tested and the results are waiting. The MIDI testing of the event unit remains.

<a id="c-score概要で論理midiバス参照を検査"></a>
## C++ Score Summary and Logical MIDI Bus Reference Test

Read the Core 5.4 inherited midi.buses and solve anybusId of Track within the same Score. BasID is in line with the main declaration. The bus declaration only changed the acceptance and refusal counter-examination added. MIDI mode, event significance verification, and physical port allocation are excluded. Differences are tested. The results are waiting. The previous ID control test CI 46242292311 confirmed passing on the Ubuntu native.

<a id="c歌唱カーブの制御点検査を読みやすく整理"></a>
## C++ singing curve control point testing is easy to read.

From the vocal performance reference solution, the control point test was extracted to the function. The pitch curve passes the area of the target Note, and the expression curve does not pass the area. Diagnosis and testing conditions are ⁇ ined. Differences have been tested and the results after the change are not confirmed. In the previous CI 46242212100, the change and refusal of asset ID collision passed on Ubuntu.

<a id="調変更と素材宣言の固有idを受理する対照試験"></a>
## Modification and asset declaration inherent ID acceptance of the counter test

Track and repeated rejection cases have been added to a standard example of an asset declaration and a change that only identifies the ID. Differences are tested. The results are waiting. The previous CI 46241991617 Ubuntu macOS confirmed the receipt at the maximum security end of the clip and the refusal at 1 Tick over.

<a id="調変更の衝突例を正しいキー構造に修正"></a>
## Modify the conflict case to the right key structure.

The pre-examination coherent objects were incomplete, and the pre-ID coherent structural testing could fail. The candidate set the state and scripture tonic along with the core, and the track and asset declaration ID collision was also added to the test. Differences are tested. The exam after the amendment is waiting. The previous CI 46241991617 passed the over-rejection and reception on the upper limit of the clip ends on Ubuntu.

<a id="c-score概要のid照合に調変更と素材宣言を追加"></a>
## Change the C++ Score ID and add asset declaration.

Like Rust Summary, the modification and Core Resources ID is matched with the main declaration. A rejection test for the candidate OSTFP to reuse the Track ID by modification was added. The processing of testing the hash and dependence of the asset is different. Differences have been tested and additional exam is waiting.

<a id="cの歌詞なし候補とclip終端超過の検証状況を更新"></a>
## C++ lyrics No candidates and Clip ends over verification status update

The refusal to refer to the unproclaimed Voice without block was confirmed by the Ubuntu macOS at CI 46241791277. Clip end rejection was confirmed by Ubuntu on CI 46241924973 and macOS is running. The final counter-examination is undergoing at CI 46241991617. Update the STATUS.json and SDK compatibility tables.

<a id="最大安全tickちょうどで終わるclipの対照試験"></a>
## Maximum Safety Tick Just Ending Clip Confrontation Test

Start 1 Tick early and finish matched with the maximum safe Tick, the normal example added to the existing test that refuses to exceed the end. Differences are tested. The results are waiting. In the previous CI 46241702278, macOS side has also verified the boundaries and breathing strength of the pitch control point.

<a id="cで安全なtick範囲を越えるclip終端を拒否"></a>
## C++ refuses to overcome the secure Tick range.

Clip starts and the length groups match, and both individually refuse if the end goes beyond the maximum safe Tick within the range. Added a return test with a 1 vacuum clip length to the maximum Tick. Differences are tested. Additional exam is waiting. The candidate who pointed out no announced Voice without block confirmed its refusal on Ubuntu on CI 46241791277. MacOS is confirmed.

<a id="ピッチ制御点の対照試験をubuntuで確認"></a>
## Check the control point with Ubuntu.

In the CI 46241702278 Ubuntu native test, the subject accepted the control point of the Start Note and rejected the control point of the End Tick and the breathing intensity outside the range. MacOS is waiting. No reference test CI 46241791277 was not completed at the time of confirmation. C++ README describes the lyrics and song references and the range of diagnosis during reading.

<a id="歌詞ブロックなしのscoreでも歌唱参照を検査"></a>
## Lyrics Without Blocks Score Also Singer Reference Check

Lyrics Without a Block Score also tests Vocal Performance. No voice declaration added the case referring to the song to the return exam. Differences are tested. Additional exam is waiting. The previous CI 46241647343 passed the out-of-range rejection of breathing intensity on Ubuntu.

<a id="ピッチ制御点の開始tickと終了tickを対照試験で確認"></a>
## Check the start and end of the pitch control point in the counter test.

To the rejection of the control point placed on the end of the target Note Tick, the same candidate added a normal example of moving the control point only to the beginning Tick. Compare the two ends of the half-open interval. The end Tick refusal was passed by Ubuntu on CI 46241574737 and macOS waited for the quo. The contrast and intensity tests are not confirmed. Differences are tested.

<a id="cで歌唱イベントの強度を検査し先行ciを確認"></a>
## Test the intensity of the song event in C++ and check the previous CI.

The arbitrary strength of the Technique Breath Event is limited to the numbers 0 to 1. A refusal test of breathing intensity 1.5 was added and a differential test was carried out. The new exam is waiting. 46241157184 passed the original and distribution audits of both OSs. 46241230316 and 46241314997 passed the native testing of both OSs and clearly rejected the contradictions of Notes and the unknown Notes of phoneme. The IC 46241574737 of the singing curb control point was not completed at the time of confirmation.

<a id="cで歌唱カーブの制御点と値を検査"></a>
## Test the control points and values of the singing curve in C++.

Check the support method, the pitch unit and expression parameters, the control point of non-lucky upgrade, the clip time range, the expression value 0 to 1. The pitch control point was limited to the target Note's half-open interval and the end point was added to the refusal test. Differences are tested. Native ICI is waiting for the result.

<a id="cで同時刻の音素順序を照合"></a>
## In C++, the phoneme order is simultaneous.

Repeat the explicit order within the same Voice simultaneous group, and refuse the mix of explicit and neglected as Rust. The candidate with the same time and order phoneme with different IDs added the OSTFP to the return exam. Differences are tested and the results are waiting. Carb control points and values are tested.

<a id="cで音素技法呼吸イベントの時刻を検査"></a>
## C++ testing phoneme and breathing events.

Make sure that the event starts not ahead of the 0 Tick of the score and has a positive length and does not exceed the end of the clip. Added a rejection example of the breathing event that starts from the end of the clip. Simultaneous phoneme order and curve control points and values are tested. Differences have been tested and additional exam is waiting.

<a id="cで歌唱カーブ技法の対象noteを照合"></a>
## In C++ singing carbs and techniques.

The object of the Pitch Curve is a pitch note that belongs to Vocal Performance and refuses to repeat the Pitch Curve to the same Note. Expression Curve and Technique verify their belongings when the objects are clarified. Identification of each event, including Breath Event. Added the unknown Pitch Curve subject return test. Differences have been tested and additional exam is waiting. Time, control points and values are tested.

<a id="cで音素イベントの歌詞unitとnote所属を検査"></a>
## Test the lyrics Unit and Notes of phoneme events in C++

Connect the phoneme event unit to the Voice lyrics document. If you do not have a list of notes, use the Voice-related alignment and the Clip-in-Note collection to match any note references in phoneme. Added the refusal test of unknown note. The phoneme’s time, value and other song events will be targeted in future. Differences are tested. Additional exam is waiting. After the revisions of the counter test, the Ubuntu native job of CI 46241157184 passed.

<a id="歌詞アラインメントとvocal-performanceの明示note所属を照合"></a>
## Lyrics Alignment and Vocal Performance Notes

If the alignment that specifies Voice refer to the Note of the same Clip, check that the Note is included in the Vocal Performance's Clear Note List. Added candidates that only designated another real-life Note to the refusal exam. The incident testing used by the secret membership was not implemented. Differences are tested. I wait for confirmation.

<a id="special-tracksなしのci対照試験をcli出力に合わせる"></a>
## The CLI output matchs the CI counter test without Special Tracks.

In Ubuntu CI 46241010030, the C++ build and candidate OSTFP read successfully, but the JSON comparison of the counter case failed. The CLI summarized the expectations with the actual output contract, as the Special Tracks list missed the keys when it was empty. Record the case name and observation values at the next failure. Differences are tested. The IA after the amendment is not confirmed.

<a id="c-score概要に歌詞アラインメント参照検査を追加"></a>
## C++ Score summary adds the lyrics link reference test

Unity Notes and any Voice References. If you want to clarify the Voice, it will also coincide with the Unit’s lyrics document and the Note’s Track. Added the refusal test of unknown note. The silent Notes of Vocal Performance by the Alignment are not supported. Differences are tested. The results are waiting.

<a id="c-score概要で歌詞phraseunitの親参照を確認"></a>
## C++ Score Summary Lyrics Phrase Unit Parent Reference

Solution references from Phrase to Lyrics documents, Units to Phrase and both declarations IDs are also registered in the common collection. The candidate who appointed an unknown parent added the OSTFP to the CI's refusal exam. The alignment is not responding. Differences are tested and the results are waiting. In the previous CI 46240807751, the Voice replication in the clip was refused on both OSs.

<a id="special-tracksなしの歌唱付きscoreを受理する対照試験"></a>
## Special Tracks Without Singing Score Accepting Controversy Exam

Added the right reference candidate OSTFP that only saved Special Tracks. In contrast to the existing test that refuses the missing Note of the composition, check that if you have a normal song reference, the Special Tracks list can read an empty review. Differences are tested. Additional exam is waiting. In the previous CI 46240737614, the missing Notes rejection of a candidate with Special Tracks passed on Ubuntu and macOS.

<a id="歌詞を含むscoreでspecial-tracksがなくても歌唱参照を照合"></a>
## Not even with special tracks, including lyrics.

In a lyrics block score, no matter the Special Tracks, it applies the reading test of the lyrics document, Voice and Vocal Performance. Added cases except only Special Tracks from the existing unknown Notes test. Lyrics No Block Trails, Lyrics Alignments and Events Details are subject to the future. Differences are tested. The results are waiting.

<a id="同一clipで同じvoiceを使うvocal-performanceの拒否試験を追加"></a>
## Add a Voice Performance Refusal Test using the same Voice in the same clip

I assigned the same Voice to another ID’s Vocal Performance, adding a case that refuses to repeat the Voice in the clip. Differences are tested. The results are waiting. In the previous CI 46240620609, both Ubuntu and macOS rejected Voice and Track’s declaration ID collision.

<a id="c-special-tracks読取でvocal-performanceの所属を検査"></a>
## Read C++ Special Tracks to test Vocal Performance.

Check that the Voice belongs to the same Track, that the Voice does not repeat within the clip, and that the Note reference is in the same clip. Vocal Performance ID is also in line with the unread declaration. The candidate added a rejection test to the OSTFP to set an unknown Note. Related output from the alignment, time of the event and parameters check, and routes without Special Tracks are not supported. Differences are tested and the results are waiting.

<a id="sectionのid衝突拒否を両osで確認"></a>
## Section ID Conflict Rejection in both OSs

In CI 46240480301 the Ubuntu macOS native test confirmed that it refused the ID collision between Track and Section. Additional rejection cases of documents passed through Ubuntu on CI 46240549941, and macOS is running at the time of confirmation. The voice refusal case CI 46240620609 is not completed. Then, in addition to the C++ summary ID match, determine the scope of checking whether Voice and Notes in Vocal Performance belong to the correct Track Clip.

<a id="cのspecial-tracks読取でvoiceと他の宣言とのid重複を拒否"></a>
## C++ Special Tracks Reader refuses to repeat ID with Voice and other declarations

Added the Voice that you read when solving Special Tracks to the common ID. I left the existing Voice reference and added a rejection example to CI to add the Voice with the same ID as Track. Differences are tested. The new exam is waiting. In the previous CI 46240419559, Track and Clip’s collision refusal passed on Ubuntu and macOS.

<a id="cの共通宣言id照合をsectionと歌詞文書へ拡張"></a>
## Extend the Common Declaration ID of C++ to Section and Lyrics Documents

Included the Section and lyrics documents that are already read in the summary of the main declaration ID. I added the input to repeat Track and Section, and keep the existing lyrics references, to repeat the ID of Track and lyrics documents, while keeping the existing lyrics references. The lyrics document consumption applies to the reading pathway that solves major lyrics or Special Tracks. Differences are tested. The results of the exam are waiting.

<a id="c-score概要の主要な宣言で種類をまたぐid重複を拒否"></a>
## C++ Score Summary Main Declaration Refuses to Repeat Type ID

Like Rust, Sound Slot Track Clip Notes are matched with the same declaration ID collection. The reference solution will continue to be identified by each type of declaration. The candidate OSTFP rejection test, which puts the same ID on Track and Clip, was added. Differences are tested. The results are waiting.

<a id="c-score概要でtrackをまたぐclip-id重複を拒否"></a>
## C++ Score Recognizes the Clip ID Repeat.

We expanded the coverage range of Clip ID to the whole Score. We put the same Clip ID on different Track and added the candidate OSTFP to the return test that left the additional side note empty. Differences are tested. I passed the CI 46240352954 Ubuntu and macOS Native Test.

<a id="c-score概要でclipをまたぐnote-id重複を拒否"></a>
## C++ Score recall refuses to repeat the Note ID.

The Note ID in the Score is joined and the clip refuses the same ID with SDK.INVALID_STRUCTURE. Another clip ID added the candidate OSTFP return test with the same note. Differences are tested. I passed the CI 46240211757 Ubuntu and macOS Native Exam. The previous CI 46239773895 passed all four jobs in the native and npm wheel distribution of Ubuntu macOS.

<a id="cでspecial-tracksと追加のcore宣言を照合"></a>
## Combining C++ with Special Tracks and Additional Core Declaration

Compared to the Rust Summary, it added Provenance Records, Presentation Role, Frase Library, Generation Process, and Clip Choice Group with candidates. Clip Choice added the re-use ID of the candidate input to the C++ CI refusal case, and only the ID in the same structure was opposed to different read success cases. This entry is for the identification test of the summary and is not a complete scheme matching example. The two cases passed through the Ubuntu and macOS native jobs of CI 46240003804.

<a id="製品非依存の配布監査をubuntumacosで確認"></a>
## Check out the product non-dependent distribution audits with Ubuntu and macOS

0c7b444's CI 46239525070 isolated npm wheel distribution jobs, native candidate jobs passed on both OSs. The SDK response table has been updated to the current audit. Another CI 46239773895, including the C++ return test of unknown metadata, is running at the time of confirmation. The full validity of the official version remains uncertain.

<a id="c概要で未知データと宣言idを区別する回帰試験"></a>
## C++ resume differentiates unknown data and declaration ID.

If the same ID is placed in a known alternative name declaration, it will be rejected and if placed in unknown metadata, the candidate's OSTFP summary will be tested by CI. The SDK is subject to limited reading activities and does not determine the scheme compatibility or storage of unknown fields. In CI 46239773895, the Ubuntu-macOS Native Job passed a rejection of conflict with known declarations and an overview of candidates, including unknown fields.

<a id="cのspecial-tracks-id衝突検査を相互運用ciで確認"></a>
## Confirm C++ Special Tracks ID collision testing with interoperable CI

The candidate Core's Special Tracks profile and ID of each declaration shall be matched with the target range song names, lyrics, track, note, etc. In both Ubuntu and macOS jobs in CI 46239525070, we confirmed the rejection of reading of TypeScript generating candidates and re-calculating Manifest by repeating the profile ID to the alternative name. The whole core declaration’s cover inspection is ongoing work. The IC’s npm wheel distribution jobs are running at this record point.

<a id="共通編集操作の名称とabiの位置付けを明確化"></a>
## Clarify the name of the common editing operations and the location of the ABI.

The OSTF Tools draft and the SDK guide were combined in operating names, and the individual IID of scale adding and note division was listed as a pathway to compatibility with the previous draft. The common proposal transfer was the entrance to new operations, and the existing identificators and public signatures were ⁇ ined. Differential testing was carried out.

<a id="sdkと適合検証を製品非依存に統一"></a>
## SDK and conformity verification are unified with non-product dependence.

Following the Studio dedicated adapter receipt procedure, which was deleted by previous changes, the distribution verifier’s product separation assessment and old product dedicated reports read gap were deleted. If you want to re-evaluate an old report, use the verifier at the time of its production. Test and sample host extensions used an example name space to maintain SDK public signature, OSTF schemes, and any host extensions in existing files. The development plan and release conditions are the standard contracts and interoperability by independent hosts. I tested the differences between two modified JavaScript texts and Git. We will continue to check the results of the current distribution audit.

<a id="c-score概要にspecial-tracksの読取と参照解決を追加"></a>
## Add reading and reference solutions for Special Tracks to the C++ Score Summary

Get the vocal declaration of the lyrics in order and match the vocal document and voice response, the vocal track and the vocal declaration of the coral. To the common entry of TypeScript generating candidates, Ubuntu macOS CI 46239154777 passed uncompressed/Deflate read and unsolved coral reference refusal. Score’s entire ID collision and song event meaning testing are outside the scope of this C++ review verification.

<a id="cで主旋律トラックと主要歌詞文書を解決"></a>
## C++ to solve the main melodic track and the main lyrics document

Add primaryMelodyTrackId and primaryLyricDocumentId to the candidate's score summary and match the declared ID. If you have updated the Manifest Hash, you will return SDK.UNRESOLVED_RESOURCE if there is no reference. Corrected the hashlib import deficiency of the test and recovered the CI file that was temporarily empty during editing from the immediate content. The original test of the Ubuntu macOS was passed on CI 46238810857. Special Tracks’ C++ summary is the next target.

<a id="macosでもネイティブsdkの候補ostfp読取を検証"></a>
## MacOS also checked the OSTFP readings of native SDK candidates

Run the same native candidate job on both Ubuntu and macOS and succeeded in CI 46238151086. MacOS built C++ Reader in CMake using OpenSSL 3 and tested the overview of the stored Deflate candidate OSTFP and the Manifest hash refusal. In Rust, it performed the interoperation of the ordinary exam and TypeScript generating candidates. I added a macOS test record to the corresponding table of both languages.

<a id="c-readerがzipとして正常なscoreのハッシュ不一致を拒否"></a>
## The C++ Reader rejects a normal score hash failure as ZIP.

I added a vacuum to the candidate score to keep JSON content and create entries updating Deflate and ZIP CRC. Manifest’s Score SHA-256 didn’t update, and it tested that Linux’s C++ Reader did not return SDK.INVALID_MANIFEST to exit the summary. The GitHub Actions 46237998121 Native test passed.

<a id="linuxでcパッケージreader全体をビルド実行"></a>
## Build and run the entire C++ Reader package on Linux.

In Ubuntu’s CI 46237822887, the JSONCons 1.5.0 fixed commits, systemzlib and OpenSSL 3 used to build examples of CMake Reader and them. The candidate of TypeScript generated OSTFP and the deflate recompressed version that retained its members' byte, and the versions, song names, PPQ, track lists and clip numbers matched with the original score. Editing and full-sensitive testing are outside the scope of this proof.

<a id="cの素材識別をopenssl-3でlinuxに接続"></a>
## Connect the C++ asset ID to Linux with OpenSSL 3.

In any C++ package Reader configuration, select Windows's CNG and other OpenSSL Crypto environments. Ubuntu's CI 46237621338 with a vacant, binary 16 MiB over SHA-256 and TypeScript generating candidate OSTFP's score members consistent, confirmed the wrong length and rejection of hash. The entire Linux build of the CMake package Reader, including jsoncons and zlib, is not implemented.

<a id="linuxでc17とtypescript候補ostfpのzip読取を照合"></a>
## C++17 and TypeScript candidate OSTFP ZIP readings in Linux

The Ubuntu CI 46237391416 conducted the C++17 byteSequence and stored ZIP test, and passed the original byte retention test on the typeScript-generated OSTFP candidate, local and central directory, CRC abnormality, and input limit. The scope verified in Linux is a portable ZIP layer, and the Manifest verification using Windows CNG and external JSON dependence is outside of this job. I recorded the test in the response table.

<a id="linuxでrustプレビューとtypescriptの候補ostfpを照合"></a>
## Combined with the Rust Preview and TypeScript candidate OSTFP in Linux

In Rust 1.85.1, 18 regular tests and 1 individual interoperational test read the OSTFP candidate for TypeScript generation were successful. Candidates have ⁇ ined ZIP, scores overview, prepared session Visit routes, package evidence. GitHub Actions' Rust Jobs 141265607202 was recorded in the corresponding table. The previous committee 9ce59b3 isolated distribution audits were also passed on Ubuntu and macOS, confirming the rejection of Score extract for review and unlisted passes.

<a id="レビュー抽出後の修正と候補移行を通しで確認"></a>
## Reviews are confirmed through amendments and candidate transfer.

We extracted the transfer reservation score, revealed and modified the intended voice on the test, and created a new OSTFP that updated the SHA-256 with the score binding. In both SDKs, the re-planning became valid, the transition to the draft and candidates, the re-examination of the song reference, and the complete restoration of the modified ZIP. The original unintegrated ZIP work was also retained. The test in Windows passed both SDKs.

<a id="移行診断からレビュー用scoreを取得する手順を整備"></a>
## The process of getting a score for review from the transitional diagnosis.

The developer guide added the plan-migration diagnosis location, original extract and post-edit re-examination procedures. The diagnosis when specified the unlisted path was modified to a common statement in Score and confirmed that both CLIs of Windows were unable to create output. This case was added to the isolation distribution audit.

<a id="移行保留時にレビュー用score原本を抽出"></a>
## Take the original score for review at the time of transfer reservation

From 5.4.0 OSTFP, which reserved the transition with the song reference, it was possible to obtain full score by existing review extract contracts and CLI. In both SDK objective tests, the original consistency and extraction top limit were confirmed. Both Converter CLI ⁇  the same Score input ID and confirmed the rejection of the existing output in TypeScript CLI. The isolated distribution audit added both CLI's extract and above-written refusal.

<a id="歌唱参照の移行診断に実フィールドのjson-pointerを追加"></a>
## Add JSON Pointer in the real field to the transitional diagnosis of song reference

In the unresolved Voice reference for Lyrics Alignment and VocalPerformance, both SDK pre-transition diagnosis indicates the target field. In Windows, the TypeScript Build and both SDK subject test passed and confirmed that both Converter CLI returned /tracks/0/clips/0/vocalPerformances/0/voiceId. This expectation was added to the isolated distribution audit.

<a id="隔離converterで歌唱参照の移行拒否を検証"></a>
## Isolate Converter to verify the refusal of the transition of the song reference

5.4.0 OSTFP's unsolved Voice used both Converter's plan-migration and migratory draft to return the same asset identification, score pass diagnostic code and added the case to the distribution audit that keeps the input without creating output. The CLI verification for Windows and the IC 46236144103 for Ubuntu and macOS using a isolated SDK passed.

<a id="未解決の歌唱参照を54移行前に診断"></a>
## Unresolved song reference 5.4 diagnosed before transition

Determine 5.4.0 Core and OSTFP without Special Tracks before transition with the same reference test as Validator. Unresolved references are ⁇  as vocal-references-unverified, and OSTFP keeps score pass and diagnosis. TypeScript build and target testing, all 49 Python tests have passed. We confirmed that the package conversion is reserved in both SDKs.

<a id="隔離validatorの歌唱参照回帰を両osで確認"></a>
## Isolate Validator's Song Reference Return on both OSs

Added standalone and OSTFP cases for 5.4.0 and candidate 6.0.0 with an unresolved Voice and no Special Tracks. The isolated npm and wheel validators agreed on exit code, diagnostic stage and diagnostic code. The complete Ubuntu and macOS distribution audits passed in GitHub Actions run 46235513567. The SDK coverage table records the observations.
