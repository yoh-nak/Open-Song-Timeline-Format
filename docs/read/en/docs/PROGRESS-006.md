<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-006.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-006.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-006.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-006.md)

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

[All entries](PROGRESS.md) · 501–600

<a id="2026-11-28--候補renderの履歴検証cli"></a>
## 2026-11-28 — Certificate of CLI Render History.

to both converters. `verify-candidate-render` I added it. Save Render and both proof entries were re-published from CLI to candidate version and confirmed that the replay results from the candidate ZIP and history in both CLI were consistent. Edited Manifest was rejected by both CLI in STALE_ARTIFACT. This time the CLI exam. The next work will also be carried out by CLI to distribute the conversion and history verification of the candidate with a save Render.

<a id="2026-11-28--候補ostfpへの変換を両配布cliに追加"></a>
## 2026-11-28 — Add conversions to OSTFP to both distribution CLI

`ostf-convert migrate-candidate` I added it. Isolated installed npm and wheel fixed case 04 derived draft converted, reporting, output bits, and non-script of existing output. Save Render options have been published to CLI, but this distribution test does not include input with Save Render. The local record. `artifacts/sdk-distribution-Oj3eSi/verification.json`and The next project will make it possible to control the history of the candidate Render from CLI.

<a id="2026-11-28--隔離配布版の候補validatorを検証"></a>
## 2026-11-28 — Verify the candidate Validator for the isolated distribution version

In installed npm, it generated a candidate OSTFP from fixed case 04 and confirmed that the version and length of SHA-256 from distributed npm and wheel CLI returned with the same report. Refusal of passing fixed 5.4 to the candidate mode and acceptance in the normal mode was also confirmed. The local record. `artifacts/sdk-distribution-W5jJ4K/verification.json`and This time, the CLI and OSTF Tools have been tested for distribution, and the Schema test has not been re-execution. The next project will make it possible to operate the conversion of the candidate package from the distribution CLI.

<a id="2026-11-28--両validator-cliから候補ostfpを検査"></a>
## 2026-11-28 — Verify both Validator CLI candidate OSTFP

`--candidate` Add and return the edition and archive Score ID from the candidate Reader results in JSON format. The two CLI reports agreed with the candidates for the reception case 04. Fixed 5.4 cases were rejected on the candidate route and confirmed to be accepted on the existing CLI route. The next project will add the candidate test installed to the CLI distribution test.

<a id="2026-11-28--studio受入用の候補ostfpを生成"></a>
## 2026-11-28 — Create STOPP for Studio Admission

Isolated installed npm from Portable DSP Example 04 candidate written and generated `expected.json` The length of SHA-256 was confirmed to match the actual file. Studio `7e1dbd8` The Preview receipt gap is 1.0.0 to 1.2.0. Candidate 2.0.0 product receipt has not been made. The next project is the implementation and reception of the product pathway that deals with the candidate form.

<a id="2026-11-28--配布検証に候補スキーマの識別情報を固定"></a>
## 2026-11-28 — Identification of the candidate scheme for distribution verification.

The isolated distribution test was performed again and it was confirmed that the length of the candidate band 16 file and SHA-256 matched before the test. The local. `artifacts/sdk-distribution-4tQCc9/verification.json` From npm, wheel, draft 19 files, candidate 16 files re-connected. The case that changed the candidate Core of the test copy to the same length was rejected by SHA-256 incoherence. The following project combines the official distribution structure and proof of product receipt.

<a id="2026-11-28--配布版sdkで候補ostfpの適合試験"></a>
## 2026-11-28 — Distributed version SDK with candidate OSTFP matching exam

`check_sdk_distribution.mjs` The candidate test is integrated and new npm and wheel are installed offline in the isolated environment. The candidate carried out 15 schemes, fixed case 03-05, candidate asset binding, insert evidence, prepared session, and passed the proposal suitability and existing CLI and OSTF Tools exam. The local record. `artifacts/sdk-distribution-Lw4uSX/verification.json`and The following project will also fix the identification information of the candidate scheme and the distribution verification record.

<a id="2026-11-28--埋込証拠の改変拒否と保存renderとの併用"></a>
## 2026-11-28 — Refusal to modify the insert evidence and combination with Render

Both SDKs rejected the candidate ZIP that changed the subject of the Generation evidence and updated the SHA-256 description. In the transition of the draft project combined with two evidence and preservation Render, the former ZIP was retained in one history and the candidate ZIP SHA-256 in both SDKs agreed. The re-learning of the history has also passed. The following project will also apply to the candidate's matching exam distributing SDK.

<a id="2026-11-28--generationreproducibilityの埋込証拠を候補へ再発行"></a>
## 2026-11-28 — Generation Reproducibility Certificate Re-Publish to the Candidate

The candidate series OSTF-Package-Evidence 0.1.0 was added to the book, candidate scheme and both SDKs. In the draft with both evidence, the former ZIP's full-bit retention, the two evidence indicates the shade of the same candidate Manifest, Reproducibility is unknown, and both SDK's candidate ZIP's SHA-256 consistency was confirmed. We tested 15 schemes. The next project is to verify the case combined with modified candidate evidence and preserved Render.

<a id="2026-11-28--準備済みdistributed-sessionを候補ostfpへ移行"></a>
## 2026-11-28 — Prepared Distributed Session to Candidate OSTFP

The candidate series was hosted as OSTF-Prepared-Distributed-Session 0.1.0 and implemented the transition and recharge of ready-made snapshots with both SDKs. The language difference resulting from the redirecting of JSON’s numerical tokens has been changed to the editing range of the version tokens. The candidate 14 schemes, reference to the candidate score, confirmed the same candidate ZIP SHA-256 . The next project is to respond to the embedded evidence of Generation and Reproducibility.

<a id="2026-11-28--保存renderの候補zipを草案履歴から検証"></a>
## 2026-11-28 — Save Render candidate ZIP from the draft history checked

The design history selected in both SDKs was opened at the independent ZIP upper limit and re-edited to add an API that matchs the entire ZIP identifiers of the candidate. The two SDK's reproduction consistency, typescrypt exceeds the history limit and the refusal to modify the Manifest. The next project will comply with the contract of uncertain candidate version of active documents.

<a id="2026-11-28--保存renderを候補ostfpへ明示的に再発行"></a>
## 2026-11-28 — Save Render to candidate OSTFP explicitly re-publish

Added a redistribution of the Save Render to both SDKs. The original design keeps ZIP, audio byte, existing history and connects new Render and candidate score. In the same draft entry, both SDK candidates ZIP SHA-256 matched, combining the full bit of history and sound in the TypeScript test. The next project is to verify the re-publishment from the candidate Reader history.

<a id="2026-11-28--候補ostfpの移行対象と拒否ケースを検証"></a>
## 2026-11-28 — Candidate of the OSTFP transition subject and rejection case checked

Fixed case 03.04.05 was converted from both SDKs to candidate versions through the draft and the candidate ZIP’s SHA-256 consistency and asset history were confirmed. The ZIP proposal with active Generation evidence was rejected in both SDKs. The refusal to enter, including Save Render, was confirmed by the existing Audio Model test in TypeScript. The next project will create the preservation Render's candidate transfer rules and verification.

<a id="2026-11-28--両sdkで草案ostfpを候補版に変換"></a>
## 2026-11-28 — In both SDKs, the OSTFP project is converted into a candidate version.

Fixed case 04 was transferred to the draft and confirmed that both SDK candidate conversions returned the same ZIP ID. Re-read the candidate ZIP and retain the full bit of the original, asset and existing history and matched the updated Manifest and Score structure. The next project will expand the rejection of unresponsible roles and preservation Render and the verification subject of candidate conversion.

<a id="2026-11-28--両sdkで候補ostfpの読み込み"></a>
## 2026-11-28 — Read the OSTFP candidate in both SDKs.

The candidate added public Reader to both SDKs that deals with Manifest 2.0.0 and Core 6.0.0. Re-use the existing ZIP, resource binding and history testing and reject active roles that are not determined by the candidate. Rebuild TypeScript, read the same asset candidate ZIP in both SDKs and verified the asset and original retention. The submission to the candidate is the next project.

<a id="2026-11-28--両sdkの単体core候補変換"></a>
## 2026-11-28 — Conversion of both SDK single core candidates

Public API and candidate Core Test API that convert the design version Core to candidate 6.0.0 were added. Use the existing 5.4 projection and re-transition full byte connection to keep it outside of the input version tokens. TypeScript build and candidate scheme matching examples, Python's public API confirmed the original retention, output byte, and candidate re-download. The next project is the OSTFP's partner, asset and history holding candidate conversion.

<a id="2026-11-28--候補ostfpのexpression素材束縛を検査"></a>
## 2026-11-28 — Expression asset binding test for OSTFP candidates

The candidate added the Expression asset to ZIP, followed the document pass ID and asset ID, matching the real job length and SHA-256 . The same length asset changed, the existing resource ID, and the bond to other documents refused. The 13 candidate schemes were produced and tested again. This is an example within the test tool, and the candidate transition of both SDKs has not been implemented. The next project will implement a common transition procedure on the SDK side to re-bind input.

<a id="2026-11-28--候補ostfpのzip実バイトと参照を照合"></a>
## 2026-11-28 — Candidate OSTFP ZIP real job and reference.

Played the 13 schemes of candidates and added a trip by ZIP parts of TypeScript to the matching test. Score and three documents SHA-256 were verified in real byte, the correct ZIP document hash was an old example and the document hash was updated and the Score Production reference rejected the old example. The public SDK and asset transfer of the candidate is not verified. The next project combines the bond and transition path of asset packages.

<a id="2026-11-28--候補コンパニオンの文書本体を検査"></a>
## 2026-11-28 — Examination of the candidate's documentation.

The candidate document for Production, Expression and DSP was added to the conformity test. Calculating SHA-256 from the JSON byte of the candidate Score and Production, accepting the documents and the Manifest set examples, confirmed that the three documents respectively refused to payload the fixed edition and draft edition and designate the Score. The hashing in ZIP and the candidate version by both SDKs have not been verified. The next project will store these examples in the actual OSTFP and add the test at the time of modification.

<a id="2026-11-28--候補coreとmanifestの受理拒否例"></a>
## 2026-11-28 — Rejection and acceptance of Core and Manifest.

The candidate created 13 new schemes and compiled them with a replayable test tool. Candidate Cor and Manifest accepted, the designation of the edition of the old edition and draft, the repeat of the roles, and the rejection of the unidentified role of the candidate. This time, the schema’s structural testing did not perform SDK and ZIP meaning verification. The next project will test the matching of the score and document hash after changes with ZIP with asset-company.

<a id="2026-11-28--m5再束縛対象の候補スキーマを生成"></a>
## 2026-11-28 — M5 re-binding target candidate scheme generated

Create the tool. `--candidate-rebind` I added it. The candidate compiled the 13 schemes offline in Ajv and confirmed the Manifest’s Core designation, three roles and an arbitrary add-on version. The usual draft 18 schemes were also re-generated and passed the book review. SDK operations are not running again this time. The next project will test the positive suitcase of the candidate package and the pin update during the transition.

<a id="2026-11-28--再束縛するコンパニオンの版候補"></a>
## 2026-11-28 — Re-connecting candidates for the company.

Production 0.8.0, Expression 1.1.0, and DSP 1.1.0 were recorded as M5 candidates, matching 5.4 version, draft series, and the order of binding to update. 18 schemes were re-generated and 6 roles included book review passed. This time the SDK has not been re-executed. The next project reflects the established structural differences in the production of the candidate scheme.

<a id="2026-11-28--coreとmanifestの正式版候補の版結合"></a>
## 2026-11-28 — Core and Manifest's Official Edition Candidate

D6-101 and the transition registry registered Core 6.0.0, OSTFP Manifest 2.0.0, and Manifest's Score indicated 6.0.0. In the book review, we tested the conformity with the standard goals, a series of drafts, and the Manifest's Score designation. I/O changes and re-execution of the SDK are outside this range. The next project combines the variation of each candidate and the compatibility differences and reflects the implementation of the candidate transformation.

<a id="2026-11-28--m5で正式版候補に引き継ぐ移行試験"></a>
## 2026-11-28 — The M5 transition test to the official candidate.

In the development plan, the transition from fixed 5.4, the original restoration after editing and current state projections, the disconnection of the version and role, the transition from the draft to the official version candidate, were combined. We have confirmed the case for the existing distribution SDK exam. This time, the standard documents have been updated and differential tests have been carried out, and SDK has not been implemented again. The next project will be adapted to the changes set and each written version.

<a id="2026-11-28--配布sdkの適合試験を草案ワイヤ版と照合"></a>
## 2026-11-28 — Distribution SDK matching exam with draft wire version.

On-line rebuild and installed the npm and wheel, and conducted both distribution CLI, editing, and design compatibility tests. The verification report. `testedDraftWireVersions` He joined the draft list. The test copy refused to change only the Manifest’s Score version to 5.4.0, and the old format reports were still verified. The next project is to match the employment situation of M5 and the transition case required for the official version of the candidate. Real product receipt verification remains separate.

<a id="2026-11-28--配布目録にワイヤ版の組み合わせを記録"></a>
## 2026-11-28 — Record the combination of wire versions in the distribution directory.

The draft directory included a combination of Core, OSTFP, and Manifest’s Score versions, and any additions. The formal edition of the candidate complies with the scheme and both SDK conditions listed in the distribution document. In the new temporary directory, we generated 18 schemes and verified 6 roles, 19 files and 65 references audits and directory output. The re-execution of the SDK is not included in this verification. The next project will be linked to the wire version of the distribution SDK’s corresponding test results.

<a id="2026-11-28--公式リポジトリ名に対応する公開スキーマid候補"></a>
## 2026-11-28 — Public schema ID candidate to meet the official repository name

The public schema’s edition of the name space candidate was recorded in the transfer register. The draft directory will issue the candidate ID and test the collision with the fixed 5.4 ID that is inherited. At Ajv, the candidate was registered without a network connection and compiled 18 schemes in line with the traditional correct and negative judgments.

We conducted the audit of the bill and the approval of the AJV and both SDK. The URL is not verified. The next project will match the combination of the wire version that will be the candidate for the adoption and the compatibility of the formal distribution band.

<a id="2026-11-28--正式リリース条件を成果物ごとに照合"></a>
## 2026-11-28 — Official release conditions for each result.

The public policy table has been updated from the initial start date. Fixed 5.4 documents, 6.0 draft, both SDKs, compatible transitions, Studio and third-party hosts, and all items of distribution, the confirmed scope and the conditions to remain in the official version. The stored npm, wheel, directory and schema 19 files were verified by identification sub-test. This time the SDK has not been re-executed.

The next project will specificate the conditions required for public identification and M5 adoption terms. The receipt by the product building is independently traced.

<a id="2026-11-28--保存済み配布検査の成果物を再照合"></a>
## 2026-11-28 — Repeat the results of the distributed test.

`tools/verify_sdk_distribution_artifacts.mjs` I added it. The isolated distribution directory combines the npm, wheel, design scheme catalogue and all the files recorded in the catalogue with SHA-256 longitude. The previous project. `sdk-distribution-DrIJIV` In 19 files checked and modified the core scheme to the same length with another test copy, Hash refused in disconnection.

This time we tested the identity of the results. The following project will respond to the version of the verified distribution and specification draft to the list of conditions required for the official version.

<a id="2026-11-28--配布検査で同じスキーマの目録を保存"></a>
## 2026-11-28 — Save the same scheme directory in the distribution test.

`check_sdk_distribution.mjs` Copy the scheme into the inspection directory, and perform the SDK inspection of the catalogue of its copies. Generated directory SHA-256 and length is the same as the npm and wheel identifier. `verification.json` to record it. The identifiers of the 19 files recorded in the original directory copy catalogue matched and solved 65 references between the files.

Distributed CLI, OSTF Tools, AJV and both SDK compatibility tests were successful. The identificator of the catalogue and verification JSON also confirmed consistency. Go out of Git control. `artifacts/sdk-distribution-DrIJIV/`and The next project will use this verification record to match the scope of verification and remaining conditions for each result required for release.

<a id="2026-11-28--配布版converterで移行操作を検証"></a>
## 2026-11-28 — Check the transfer operations with the distributed version Converter.

The npm and wheel were rebuilt off-line and installed in the isolation, and transition review document extract and Generation history transition conducted both in the distribution SDK. Full consistency of the original document, non-up of the existing output, fixed example 12 confirmed the original ZIP recovery. The existing distribution CLI, the OSTF Tools test, and the AJV and both SDK’s design compliance test were also passed.

`artifacts/sdk-distribution-6qxHAS/` Identification of the distribution and test results. `verification.json`Independent inspection of the same test scheme. `schema-audit.json` He saved it. The next project will incorporate the simultaneous output of the schema directory into the distribution test and will meet the remaining conditions of the official version for each result.

<a id="2026-11-28--generation履歴移行を両converter-cliへ接続"></a>
## 2026-11-28 — Connect the Generation History Transition to both Converter CLI

`plan-migration` and `migrate-draft` to `--archive-generation PATH` I added it. In fixed case 12, the reservations without explicit designation, the planning and transition of the designated time, and the repeated refusal of the same designation were confirmed. Except for the active Generation documents after transition, both CLI `restore-source` The former ZIP was completely consistent.

The Ajv and both SDK's draft conformity test and CLI test were conducted. The next process is to rebuild the local distribution and re-execute the added CLI operations from the distribution.

<a id="2026-11-28--converter-cliから移行レビュー文書を抽出"></a>
## 2026-11-28 — Extract the Converter CLI transition review document

TypeScript to Python Converter. `extract-migration-review` I added it. Only the original documents of the specified membership pass are written in a new file and the diagnosis and the identity of the former ZIP documents are returned in JSON. In the common trials, both CLI reports, output bits, refusal of out-of-the-country passes, and non-signature of existing output were confirmed.

Ajv and both SDK's design compliance and CLI testing were carried out. The next project is to re-execute the local distribution test including new extract and to connect CLI to the Generation's history transfer option.

<a id="2026-11-28--移行前の確認対象を元バイトのまま抽出"></a>
## 2026-11-28 — Check the object before the transfer.

Added an extract API of the former partner that requires a limited re-binding review to both SDKs. In addition to the original ZIP's full bit and ID, the target pass, diagnosis, document full bit and ID returns. In the unknown extension case of Production, Expression and DSP, it was tested to be fully consistent with the target document and refuse the extraction top limit with the indication that is below one byte.

TypeScript Build, AJV and both SDK have conducted a design compliance test. The next project will make the extract of review materials available from the CLI for development.

<a id="2026-11-28--空の拡張欄を含むexpressiondspの往復移行"></a>
## 2026-11-28 — Expression and DSP with empty extensions.

Expression and Portable DSP document routes, DSP graphs `extensions` If the empty object was, both SDK and the draft scheme would be accepted. Fixed cases 03 and 05 derivative examples were transmitted to the draft and returned to 5.4 to match the work of the subject document. Unknown expansions that are not empty will continue to be preserved during pre-examination.

We have conducted a design compliance check for both TypeScript Build and AJV SDK. Next, in case of unknown extension exists, the response range of routes that can be stored and extracted without re-binding is matched.

<a id="2026-11-28--固定版コンパニオンの未知拡張と移行診断を検証"></a>
## 2026-11-28 — Verify the unknown expansion and transitional diagnosis of a fixed version of the partner

From fixed example 03.05, we created packages adding unknown extensions to Production 0.7.0, Express 1.0.0 and Portable DSP 1.0.0 each. The fixed edition scheme and Reader accepted the document, and the transition pre-examination of the draft showed the target pass. The two SDKs retained the full bit of documents, including the original ZIP and extension, and confirmed that they would also refuse real transitions.

The Ajv and both SDK’s draft conformity check was carried out. The next project will consider the conditions that may allow retention or re-binding if it is possible to solve the dependency of the specified extension.

<a id="2026-11-28--草案コンパニオンの継承元と移行方式を版台帳へ記録"></a>
## 2026-11-28 — Proposal of the Company's Heritage and Transition Method to the Publishing Book

All six active roles are set up in a fixed 5.4 series, version and scheme, and the transition method of the draft is listed. Production, Expression, and DSP were limited rebounded, Distributed prepared snapshots for new creations, Generation and Reproducibility recorded history and new evidence creations. The official edition number is not confirmed.

They generated a draft band and reviewed fixed version series and schemes, 6 roles, 19 files and 65 files. This change is covered by the logs and verification tools, and SDK operations are not running again. The following project will match the retention and reading of valid 5.4 documents that are denied by limited re-binding.

<a id="2026-11-28--全6役割でコンパニオン本体の版を検証"></a>
## 2026-11-28 — Check all 6 roles in the company's original version.

From the valid workcase of each role, only the version of the document console was changed and the document hash was updated while keeping the version of the Manifest. I checked to refuse with Ajv and both SDKs. In the Reader of incorporated evidence of productivity and reproductivity, the differences between series and versions of the console are structural diagnosis and distinguishes the subject of the corresponding evidence from the diagnosis of the case that is old.

TypeScript Build, AJV and both SDK design compatibility test, all 58 TypeScript and all 47 Python were conducted. The next project will match the scope of documents and SDKs that correspond to the formal version link.

<a id="2026-11-28--固定版草案未発行版の版結合を検証"></a>
## 2026-11-28 — Verify the fixed version, draft and unpublished version.

From the same minimum score, we created seven ZIPs using the correct combination of fixed and draft versions, a mixture of Manifest and Score descriptions, a mixture of descriptions and members entities, and unpublished versions. Both SDK’s fixed edition Reader and Projects Reader accepted only the corresponding case, retained the original ZIP and rejected the remainder as a disconformity of the version.

The Ajv and both SDK’s proposal conformity test was conducted. This test is intended to distinguish the version and the compatibility of the official version or public identification is not confirmed. Next, the formal candidates will individually arrange the conditions for each partner to inherit the meaning of a fixed version.

<a id="2026-11-28--スキーマ識別子の切替をオフラインで検証"></a>
## 2026-11-28 — Check the shift of the schema ID offline.

6.0 Proposal scheme copies have been assigned a absolute ID for verification. Reference to a separate file from the draft to verified ID or fixed 5.4 existing ID was solved and the hereditary scheme was registered without any changes. I compiled 18 files with Ajv and verified that the existing original and non-existent structural tests matched the original band.

The Ajv and both SDK have conducted a project compliance test. ID switching is subject to AJV’s structural testing and wire version changes have not been verified. The following is to match the version connections and name spaces for each series that will be published with the compatibility conditions with fixed 5.4.

<a id="2026-11-28--草案スキーマの参照先を配布目録で検査"></a>
## 2026-11-28 — Check out the scheme in the distribution list.

Generators and directory audits used the same reference solution process. From the generated band, you will enter the reference source, reference line and reference first files in the list and match the same file with the JSON Pointer of different files. There were 65 references to other files, and the case replaced the Manifest history reference with no pointers was rejected in the review.

The production and audit of the band has succeeded. This project does not add SDK execution verification. The following reference candidate to the public identificator will be transferred using this directory.

<a id="2026-11-28--草案の役割とスキーマファイル名を台帳で照合"></a>
## 2026-11-28 — The role of the draft and the skema file name in the book.

All six roles were recorded in the transfer registry and referred to from the build review and conformity test. In the draft directory, rolls, series, version, and file names are entered. Distributed Session snapshots and events are separate files, and Generation and Reproducibility refer to a common evidence scheme.

The generated 18 schemes and license 19 files were fully compatible with the previous band, and the bookbook check and AJV and both SDK design compliance check were successful. The public schema ID is not determined. The following project will confirm the identification and references to be updated from the draft list when promoting to an official candidate.

<a id="2026-11-28--草案manifestの重複役割を読込時に診断"></a>
## 2026-11-28 — Diagnosis of the Repeated Role of the Manifest Projects

TypeScript and Python designs, the OSTFP Reader will review the multiplication of the Manifest active role before interpreting the content of the partner. The two members with different IDs and passes for all the six roles were announced and confirmed that both SDK returned the same diagnosis including the role name. Fixed 5.4 readings rules are as usual.

TypeScript Build and AJV SDK’s design compatibility testing was successful. The next project will match the integrity of the company name and file name, which remains the candidate for the public version.

<a id="2026-11-28--草案manifestの全6役割を版系列件数で照合"></a>
## 2026-11-28 — All 6 roles of the Manifest are listed in edition, series and numbers.

The experimental registry compiled all six role descriptions, accepted the correct combination structure in AJV and confirmed that they refused different versions, series and duplicate roles. I read the complete ZIP, including different versions, in both SDKs and also confirmed to return the Manifest diagnosis with all the roles.

Proposal schema and SDK conformity check was carried out. This test is aimed at the combination of descriptions and versions, and the test version ID continues to be used. The next project will verify the same role duplication with the same reality in both SDKs.

<a id="2026-11-28--配布sdkでostf-tools編集試験を実行"></a>
## 2026-11-28 — Examination of OSTF Tools with SDK.

The local distribution test has been added to the project to conduct a common OSTF Tools test on the npm and wheel installed on the isolation. The subsequent clip addiction conflict caused by a single editing rejection, core extension maintenance, production rebinding distributed from SDK tested. 13 TypeScript and 11 Python were successful. The distribution procedure was added to the SDK Guide.

The next project is the host reception of OSTF Tools’ products and the uncertain items towards the formalization of the draft scheme.

<a id="2026-11-28--一括ベロシティ編集の拡張依存衝突を検証"></a>
## 2026-11-28 — External velocity editing expansion dependency conflict verification

Of the two clips, we added 5.4 exams that depend on valid extensions only to edit the post-clip notes. The first clip editing alone succeeded, and the single processing rejected the expansion point with both SDK’s Core and OSTFP API. OSTFP re-coded the input byte and confirmed that the score and local asset are fully consistent.

13 TypeScript tools and 11 Python tools test were successful. The target is the SDK candidate creation and the product host file replacement is not verified. The following is the distribution SDK to match the same editing diagnosis and reflect the release review.

<a id="2026-11-28--comp出力の編集でcore拡張の依存を検証"></a>
## 2026-11-28 — Comp output editing verifies dependence on core extension.

Core 5.4 clearly selected Comp output velocity change pathway, the output Note-based extensions require review and the Note Link indicates that the ex-Take Note only dependent extensions will be kept in byte units. The standard draft and SDK response range have been updated.

13 tools tested for TypeScript and 11 tools tested for Python were successful. This expansion comp exam is aimed at single core. The following is an editing in which the output goes to multiple clips, and make sure that the result does not return when there is a collision of dependence on some.

<a id="2026-11-28--拡張保持とproduction再束縛を同時に検証"></a>
## 2026-11-28 — Extension maintenance and production re-binding at the same time verification

In the Manifest 1.4.0 OSTFP, which includes Core 5.4.0 extension, the Production Session 0.7.0 routing, mixer automation, and asset binding combined. After the note division re-read, we tested the complete consistency of Score and Production’s hash, single editing with the same Score, Production byte outside of Score hash, and binding asset.

13 tools tested for TypeScript and 11 tools tested for Python were successful. The examination is subject to limited division and preservation, and reproduction is not carried out. The following is to compare editing to the employed Comp and other ID change operations’ dependence confirmation.

<a id="2026-11-28--拡張付きostfpのnote分割と再読込を検証"></a>
## 2026-11-28 — Check out the extended OSTFP Note Division and Re-read.

In fixed Core 5.4.0 and Manifest 1.4.0 instances, OSTFP with extension dependency on the divided Note was rejected with target pointing. OSTFP, which is dependent on an extension to a separate Note, is read after storage, the single editing and score byte match, and the same asset is fully matched. The draft standards and the scope of verification have been updated.

13 tools tested for TypeScript and 11 tools tested for Python were successful. The test package does not include the Production document. The next project is a combination of extension and simultaneously re-binding Production, and the combination of other ID change routes.

<a id="2026-11-28--core拡張の依存確認をnote分割へ適用"></a>
## 2026-11-28 — Apply Core Extension Dependency Confirmation to Note Division

Both SDKs use the same dependency confirmation directly to change and divide the velocity of the Note. Even if you leave the original Note ID on the first piece with a fixed 5.4 division, the valid extension that depends on the original Note requires review. The extension that depends on the other Note retained the original byte, including empty and number-telling. We have updated the standard draft and API reference.

13 TypeScript builds and tools tests and 11 Python tools tests were successful. Cases that directly verify the division of extended OSTFPs and apply to other ID changes beyond the division remain.

<a id="2026-11-28--局所参照を持つcore拡張とベロシティ編集を照合"></a>
## 2026-11-28 — Connect Core Extension and velocity Editing with Local Reference

With both SDK's direct Clip editing, local references of the current extension are solved by type ID. Changed Notes and related Clip Track references require review and unrelated Notes extensions that can be resolved unintentionally retained the original byte. We also confirmed the refusal of unresolved reference. Other reference types that cannot determine the scope of impact were subject to review.

TypeScript builds and one target, 11 Python tools tested successfully. Updated the standard draft and API reference. The following is to make sure that the same reference protection can be applied in an editing that changes IDs and membership, such as Notes Division.

<a id="2026-11-28--文書全体に依存するcore拡張の編集前確認"></a>
## 2026-11-28 — Confirmed prior to editing the core extension that depends on the entire document

With both SDK's direct Clip velocity Writer, the current valid document dependency extension refuses to change the value of the Score and returns the target JSON Pointer. In the input of fixed 5.4 and 6.0 draft, we tested the refusal and confirmed existing cases of ⁇ ining uncertified extensions without dependency. The standard draft and SDK reference have been updated.

TypeScript builds and all 58 and Python all 47 have been run. The next `scope: objects` Use local references to distinguish influential editing from independent editing.

<a id="2026-11-28--限定編集を挟んだ未知core拡張の保持を検証"></a>
## 2026-11-28 — Check to keep unknown core extension with limited editing

The state. `unverified`The dependency range. `none` In common examples of unknown extensions, 5.4 Core moved to Trial Core and edited the velocity of the Note option and returned to 5.4. Completely matched with the expected score, and the scope, index lists, and emptiness in the extension were ⁇ ined. The standard draft describes this scope of verification.

One TypeScript target and 11 Python tools test were successful. For the unknown extension that declares current dependence, the conditions that can maintain the state before after editing are verified separately.

<a id="2026-11-28--固定54からの継承と60草案の境界を照合"></a>
## 2026-11-28 — Fixed 5.4 inheritance and 6.0 draft limit.

In the 19 series of Compatibility Register, we recorded the differences in the series referring to hereditary schemes, trial differences, history and evidence trials, and fixed versions. In the audit, we examine the missing series and references to the draft text. The scam bandage document describes the meaning of the difference.

`check_conformance_inventory.mjs` We checked 19 series, 89 standard members, and 19 file bundles. There is no SDK operation test in this project. The following is the individual adoption judgment, which meets the readers and the conditions of editing that can maintain existing extension and results.

<a id="2026-11-28--草案スキーマ配布物の版とバイト識別を監査"></a>
## 2026-11-28 — Proposal Schema Distribution Version and Job Identification Audit

The audit tool made it possible to extract the file ID of the generated directory. Copy fixed schemes and licenses in line with the original job and check that the draft does not declare public ID. The 18 schemes and licenses successfully and the license change test entries were refused. The use of the standard proposal. The next project will clarify the boundaries of the chapters to be inherited and replaced before the official identifier is determined.

<a id="2026-11-28--ローカル配布npmでgeneration履歴サンプルを検証"></a>
## 2026-11-28 — Verify the Generation history sample in local distribution npm

`check_sdk_distribution.mjs` Run the existing sample from the newly packaged and installed npm entries and check 1 changes and Expression report pass. Save output to JSON of the distribution test. Compared with the implementation results of the development tree and agreed, including the demands and candidate identifier.

The local npm and Python wheel built off-line and the installed CLI and design scheme conformity test was successful. In normal running, the setuptools metadata in the existing Python environment was unable to access, so the packaging test was re-tested with permitted running. The next project is the residual condition of the formal schema and the range of receipt of Studio real products.

<a id="2026-11-28--generation履歴から候補を作る実行例を追加"></a>
## 2026-11-28 — Add examples to create candidates from Generation History.

`examples/sdk/generation_from_history.mjs` In fixed 5.4 case 12 fully restore from history and create a new Context and requests, check the manual 1 note change as a candidate. The objects to be verified in advance, the identity matching, and the explicit history of the old Express report can be referred from the API reference.

Run in the node and confirmed to issue a change note, history-save Express document pass, request and candidate ID. Examples will be addressed to the creation and verification of the candidate. The next work is to verify that the same case can be executed from the distributed SDK and the remaining compatibility conditions of 6.0.

<a id="2026-11-28--generation履歴から新しい要求を発行する経路を検証"></a>
## 2026-11-28 — Check the path to issue new requests from Generation History

Fixed examples 12 have been saved in history and then restored, and new demands have been created for the results that have moved the existing candidate output Context. In both SDKs, the full consistency of the former ZIP, the candidate’s history and the subject identification of new demands were tested. The draft standards and the API reference procedures were listed.

All 58 TypeScript and all 47 Python were successful. No new production processing or re-editing of results is carried out. The appointment and appointment of the existing examination candidates was also successful. Next, make this journey possible as an independent SDK use example.

<a id="2026-11-28--固定54のgenerationを保持して草案へ移行"></a>
## 2026-11-28 — Keep the fixed 5.4 Generation and move to the draft.

TypeScript and Python’s transition API have added an option to clear the Manifest’s Generation Document Pass and save it into history. Share existing reproductive storage routes and maintain shared assets with active documents. We have listed a fixed example of the standard draft and API reference.

With the TypeScript build and AJV and both SDK's design compliance check, fixed case 10 and 12 were moved to complete the original ZIP, and the existing pathway of example 09 was also confirmed. The re-release of active evidence and receipt of Studio products are not verified. The following is to verify the re-publishment and objective conformity of the Generation requests for the storage package.

<a id="2026-11-28--固定54の再現性生成例で移行境界を検証"></a>
## 2026-11-28 — Fixed 5.4 Repeatability and Production Examples to Verify the Transition Frontier

Fixed cases 09/10/12 were added to both SDK’s transition pre-test. In the normal transition, we ⁇  the pass of the target document and confirmed that the original ZIP was fully retained. Example 09 was transferred with a clear history storage and confirmed that the active document had no old Reproducibility left, and that the original ZIP could be fully restored. The standard draft and the SDK response table described use examples.

`tools/check_native_draft_schemas.mjs` It was performed by both SDKs. The active re-release of Generation evidence and receipt of Studio products have not been verified. The following is the Conversion Conditions of Generation Proof to be matched with the Proposal Proof Form and existing Generation Candidate API.

<a id="2026-11-28--studio向けostfp受入用データを生成"></a>
## 2026-11-28 — Create STOPP receipt data for the Studio

The stored version of the Studio’s download function, the conditions for external asset, and the upper size limits were listed in the co-ordinate guide in conjunction with SDK. From fixed example 05 to original, 6.0 draft and 5.4 projections, 3 files and expected values are added. Production’s resource ID pulls the bond of the alternative asset and matchs the length of the ZIP asset with SHA-256

Execute the generating example and re-loading three files from Python to verify that the TypeScript list and stored alternative Regions match. The reception and reproduction of the studio is not performed. The following is the recording of the product’s download results in the Studio’s target building, and the standard side adds non-verified compatibility/transition item correspondence data.

<a id="2026-11-28--ホスト向け一覧に外部素材の宣言を追加"></a>
## 2026-11-28 — Add an external asset declaration to the host list

Fixed Manifest 1.4.0 external asset declaration was made available with both TypeScript and Python SDK list API. The URI is treated as information for reading. Unresolved external IDs and unlinked resources in the document are returned individually. Updated the reading limits of the draft and the procedure for the Studio.

TypeScript builds, all 58 and Python all 47 have succeeded. Fixed 5.4 derived test confirmed an external declaration of warning and an unbinded list of DSP resources. The download and reproduction of the Studio product is not verified. The next project will create the Studio side's download limit and the SDK-acceptable stored version corresponding table, and link it to the product side receipt test using a fixed example.

<a id="2026-11-28--studio向けのostfp版素材束縛一覧"></a>
## 2026-11-28 — OSTFP for Studio Asset

TypeScript and Python have been added to the tested OSTFP, the original ZIP ID, the stored version of the Manifest Score and accompanying documents, and the API that obtains asset binding. Binding keys are a set of document passes, resource types, and resource IDs, which can identify each item of unbinding, external unsolved and mandatory untransparency. Use the existing expressions of Manifest. Examples of use were listed in the studio coordination documents.

with TypeScript Building. `check_native_draft_schemas.mjs` It succeeded. Projects ZIP to Manifest 1.4.0 tested with both SDKs, output lists matched and the new sound of Production and the old sound of DSP were solved in the correct asset each. The following project is a list of examples, including non-binded and external references, and the verification of the Manifest 1.4.0 acceptance conditions on the Studio side. The download and reproduction of the Studio product is not verified.

<a id="2026-11-28--フォールバック置換の54投影とstudio読込条件を照合"></a>
## 2026-11-28 — Followback replacement 5.4 projections and Studio download conditions.

Both SDKs replaced the test OSTFP to 5.4 and confirmed Manifest 1.4.0, Production 0.7.0, and Portable DSP 1.0.0. Even after re-read, the original source was mutated, the new retention sound was responsible for the target area, and the old sound was able to obtain the same byte as evidence. Python also re-downloaded the ZIP projected by TypeScript.

check_native_draft_schemas.mjs succeeded in both AJV and SDKs, and matched the compatibility book. The referred Studio src/ui/OstfpPreview.cpp is accepted until Manifest 1.2.0. This 1.4.0 real product downloads are not verified, and the Studio's receipt pathway needs to be addressed. The next project will arrange the version and reference conditions of compatibility for Studio, and the non-verified compatibility range of the SDK side will also be eliminated parallelly.


<a id="2026-11-28--インストール済み配布sdkでフォールバック確定を検証"></a>
## 2026-11-28 — Installed Distributed SDK to verify the backback confirmation.

The distribution test was created to allow the test scheme and AJV to be specified. Install the npm wheel to the isolation point, load the TypeScript console and SQLite adapter from the npm, and Python revealed the installation point in the isolation mode. Followback confirmed parallel re-transmission, competition with different IDs, the refusal of different candidates with the same IDs, the complete consistency of the saved ZIPs confirmed in both distribution SDKs.

With Node 24.19.0, TypeScript 5.9.3, Python 3.13.9, setuptools 77.0.3 local distribution and CLI, Windows test VST3 and test scheme tests were successful. The identification and test results of the distribution were recorded in artifacts/sdk-distribution-2lQONY/verification.json outside Git control. The next project combines 5.4 compatible projections and play options in the existing Studio file download path. The re-establishment of the studio was not performed.


<a id="2026-11-28--portable-dspフォールバック置換を原子的に確定"></a>
## 2026-11-28 — Portable DSP Foldback Replacement Is Atomically Confirmed

Both SDKs have been connected to the existing Draft Adoption storage. Fixed Portable DSP §13 verifies the derivative candidate and saves the candidate ZIP and confirmed record together after the original identificator and storage prior modification. The same ID and parallel requests of the same candidate only save one and return the same record to the other. If you refuse to use the same ID in a different candidate, and if you send the old original with a different ID, you will return the competition.

TypeScript builds and all 58, Python 47 and both SDK check_native_draft_schemas.mjs were successful. SQLite confirmed the full consistency of the ZIP candidate and 1 receipt record. The next project is to reconstruct the distribution of the backback replacement and the pathway to read and read back the play options stored by the host in Studio. The sound function of the machine is not verified.


<a id="2026-11-28--portable-dspフォールバック置換の差分検証api"></a>
## 2026-11-28 — Portable DSP Foldback Replacement Difference Verification API

Both SDKs implemented the original ID and created candidate’s matching API. The single alternative ID corresponds to the Production area, the same voice-shaped new local asset is bound with, and the candidate will only replace the related hash. Score and other members are kept in byte units and refuse to change the reference to existing assets or documents. The API returns the verified candidate, and the permanentization is responsible for the calling party.

TypeScript Build, check_native_draft_schemas.mjs both SDK tests and compatibility logs were successful. The candidate derived from the Standard Example 05 and distinguished the correct replacement, the old original, and the unrelated Production note changes. The next project is the confirmation and re-send test to re-connect the modification on the storage side. The sound activity on the machine is not verified.


<a id="2026-11-28--portable-dspフォールバックの素材差し替えを検証"></a>
## 2026-11-28 — Check the asset replacement of Portable DSP.

Based on fixed Portable DSP §13 and example05, the new holding sound was bound to the Production Area and the DSP Alternative Declaration. In both SDKs of the trial, the original source mut, the new asset chosen playback plan, the proof binding to the old asset, and the complete restoration of the transitor ZIP. The old Production Hash and the area asset disagreement was rejected. The new sound is test byte change and the sound rendering is not performed.

check_native_draft_schemas.mjs succeeded in AJV and TypeScript and Python, as well as the compatibility logs. There is no scheme change. The next project is a clear follow-back replacement transaction, setting out the conditions that refuse the old original or irrelevant changes. This time the range is the re-loading of the candidate package and dedicated confirmation API is not implemented.


<a id="2026-11-28--レンダー置換でexpressionとdspの共有証拠を保持"></a>
## 2026-11-28 — Keep the shared proof of Express and DSP in render replacement

The draft-interop-cases.json's Audio Model delta render replaced the expression and portable DSP proof asset that shared the old output. In the use pathways of TypeScript and Python, the play plan referred to the original input and the new output, and both Companion confirmed that it continued to refer to the original of the old output. The candidate who would change the proof binding to a new output was rejected by both SDKs and ⁇ ined the saved project. There is no sound rendering.

check_native_draft_schemas.mjs succeeded in both AJV and SDKs, and the 19 family booklets were joined. There is no scheme change. The next project will make sure that, in addition to the replacement of the Audio Model, the Portable DSP selected follicle render itself is replaced and referred.


<a id="2026-11-28--候補採用と旧expression報告の履歴化で共有素材を保持"></a>
## 2026-11-28 — Keep shared assets in the recruitment and historization of the former Express report.

For the fixed case 03 shared asset derivative case, a generating candidate was created to change the first Note pitch after the trial transfer. The author created the old Expression report and re-readed the project saved from both SDK's SQLite recruitment routes. The current Expression referred to the SHA-256 of the adopted Score and was able to obtain the original bit of the shared asset from Core and Expression. The transitional ZIP, including the old reports, has been completely restored from history.

check_native_draft_schemas.mjs succeeded in both AJV and SDKs, and the 19 family compatibility book was also matched. There is no scheme change. The next task is to keep the share asset and choice when replacing the DSP render. Distribution material reconstruction and the return of Studio real products have not been carried out.


<a id="2026-11-28--expression参照更新時の共有素材を検証"></a>
## 2026-11-28 — Expression reference check the shared asset during update

Based on fixed 5.4.0 case 03, Core and the effective Express added cases that binding the same Manifest asset each. In the 6.0 trial transition and projection to 5.4, Express indicated the current Score SHA-256 and confirmed that it ⁇ ins the bits of the shared asset and the binding of both documents. From the history, the transitional OSTFP has been fully restored. There are no changes in schemes or storage formats.

check_native_draft_schemas.mjs succeeded in both AJV, TypeScript and Python SDKs, and passed through the matching booklet. The next project will verify the route to historize the old Expression reports in the candidate recruitment, or the route to replace the valid DSP render. Distribution material reconstruction and the return of Studio real products have not been carried out.


<a id="2026-11-28--共有素材を保持したscore編集移行復元"></a>
## 2026-11-28 — Share asset with Score editing, transferring and restore

Fixed Package and Migration §3 shared asset rules were verified in the example that Core and Production refer to the same local asset from a different document memo declaration. Updated the score and production hash chain with Scale add-on and ⁇ ined all byts other than asset, double bonding, and production hash reference. The rejection of the use of other kinds of resources was refused. The transition to the test version and the projection to 5.4 solved both bonds, and history recovery matched in edited transitor ZIP and byte units.

13 TypeScript-related tests and 47 Python-related tests were successful. Recorded the subject and test files in the correspondence book. The following process is to verify whether active Express or DSP re-publishing operations can maintain the asset ownership range. The rebuilding of the distribution and the real-time rebuilding of the Studio Scale Editor has not been carried out.


<a id="2026-11-28--固定基準資料と60試作の版結合を照合"></a>
## 2026-11-28 — Fixed standard data and test version 6.0.

To the verification of the conformity book, 5.4.0 implementation original 89 longs and SHA-256 and the subject 19 family listed standard linear indications were added. When you specify the generating scheme, you will check the transition contract book for the Core version, the Score version fixed from OSTFP, and six types of active Companion and any add-on documents. The official identity has not changed.

He successfully played 18 schemes and tested the link and running the existing check_native_draft_schemas.mjs in TypeScript and Python. The derivative cases, except draft safix from the expression scheme generated, were rejected. The next project is the compatibility test to edit one-sided fixed Manifest shared asset as referred to from multiple documents. The official version of the Compliance Declaration and the public adapter of the Studio-made Scale Editor are left work.


<a id="2026-11-28--配布sdk再構築とstudio-scale-editor製品受け入れ検査"></a>
## 2026-11-28 — Distributed SDK rebuilding and Studio Scale Editor product acceptance testing

The npm wheel, including the Scale Requirements Encoder, built off-line with a fixed dependence, independent Windows Test VST3 Scale Journey, Studio-made Velocity Shaper’s proposal confirmed, both SDK’s inter-loading and distribution CLI re-checked.

Tools/check_installed_sdk_clis.mjs added the OSTF_STUDIO_SCALE_MODULE. Get the proposals with public IID from the specified VST3 and match the single Core and OSTFP Score, and ZIP after the end of the same proposal. If I entered the VST3 exam, I finished. Studio's piano-dynamics-windows co-packed Scale Editor (SHA-256 7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6) returned kResultFalse during the public IID review in the test, so product conformity was not confirmed. The next project is re-check in the product building including public adapters and re-check in the Studio console.


<a id="2026-11-28--公開scale要求のsdkエンコードとstudio接続箇所"></a>
## 2026-11-28 — Open Scale Requirements SDK Encoding and Studio Connectivity Points

Added an encoder for public scale requests to TypeScript and Python. It only sends PPQ, half-open intervals, codes and scales, and the original or modifications are kept to the host. Reject requests over 65,536 bytes in UTF-8. Studio’s ScaleEditor.cpp’s VST3 checkpoint and the existing ProjectWriter pathways were verified and the public adapter’s connection and acceptance conditions were recorded in the official repository.

There were 13 TypeScript build-related tests and 47 Python-related tests successful. The SDK generated demands were passed to Windows test VST3 and the Scale proposal was actually obtained. The distribution test has been updated to call a new API, but the distribution rebuilding in this change has not been carried out. The next project is the public adapter and real binary journey from the Studio side.


<a id="2026-11-28--pythonのscale参照ホストと配布sdk間の照合"></a>
## 2026-11-28 — Python’s Scale Reference Host and Distributed SDK

Added DraftOstfpScaleHost to Python SDK. Combined with the original and modified, create a preservation candidate for OSTFP and protect the state transfer by lock. Refuse the choice of other hosts and competed assurance, responding to the candidate’s destruction and Undo to the former archive. There is no change in the scheme for Core/OSTFP.

Python’s 47 tools/check_sdk_distribution.mjs were successful. With the same VST3 proposal by the independent Windows host, it was confirmed that the score byte after the confirmation of the distributed version of Python and TypeScript coincided and that the original ZIP was restored in Undo. The Studio’s ScaleEditor.cpp has implemented a Studio dedicated IID and the public IScaleProposal connection cannot be verified. The next project is the studio-made adapter and real product travel verification.


<a id="2026-11-28--vst3-scale提案のostfp確定とundo"></a>
## 2026-11-28 — VST3 Scale Proposal for OSTFP Confirmation and Under

Added the TypeScript DraftOstfpScaleHost. Read the selection context from OSTFP 1.4 and create a candidate archive with an existing Score storage. Confirm the modification and restore the entire original archive in Undo. Refuse the choice of other hosts, make sure to compete, consumed transactions, and the choice that has become older after Undo. There is no change in file format.

Tools/check_sdk_distribution.mjs is successful. Independent Windows Host's VST3 response was transferred to the distributed version of TypeScript SDK, confirming that the single Core and re-download OSTFP's Score byte matched, and that the ZIP original after Undo is fully matched. Python’s reference host added, Studio-made Scale Editor adapter and the journey to the real product is left work.


<a id="2026-11-28--scale-editor用vst3提案iidの草案と実バイナリ試験"></a>
## 2026-11-28 — VST3 Proposal for Scale Editor IID Design and Real Binary Test

In the common discovery’s edit-scale, I added the trial IScaleProposal and C++ readScaleProposal. The host’s PPQ, half-open interval, Chord Scale and two-stage buffer contracts were defined in the draft as well as the treatment of additional proposals. There are no changes to the existing Velocity ABI and Core schemes. SDK API references and implementation procedures have been updated.

Windows test binary is rebuilt. The host passed the requests including the G code placed to VST3, scored and saved the proposals received in the distributed version of TypeScript SDK, and read the code from Core 5.4.0 and the new Scale. Tools/check_sdk_distribution.mjs' offline construction and both distribution CLI testing were successful. The next work is to verify the Studio Scale Editor adapter and the OSTFP save and Underdo of the Native Scale proposal.


<a id="2026-11-28--studio製velocity-shaperの非ゼロ編集をostfpで検証"></a>
## 2026-11-28 — Verify the non-zero editing of Studio-made Velocity Shaper with OSTFP

The same previous Studio made Windows VST3 (SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73) used. The product-indicated JUCE status, which specified Selection offset +10 for testing, was obtained from the clear bond of OSTFP 1.4 and applied in an independent host. The 60 to 70 proposals returned by public IID were saved in the distributed version of TypeScript SDK and re-readed and retained the out-of-the-art notes and original notes, state asset.

Tools/check_sdk_distribution.mjs' offline npm wheel construction, product binary additional testing, existing anonymous VST3 both SDK travel and distribution CLI testing succeeded. The product’s editing confirmation was verified through the TypeScript pathway. Re-download in the Studio console and public IID support for Underdo, Scale Editor is the next project.


<a id="2026-11-28--studio製velocity-shaperの公開iidと変更なし提案を検証"></a>
## 2026-11-28 — Studio-made Velocity Shaper's Public ID and No Changed Proposals Verified

Studio’s piano-dynamics-windows distributed Velocity Shaper (SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73) was discovered in the independent Windows host. The public proposal IID returned the empty sequence at the default, and both traditional SDKs were rejected. I added to the draft a contract not to issue Undo or Storage, so that the air series could be read without changes.

We reconstructed the C++ test host and confirmed the real VST3 response to both SDKs. There were 13 TypeScript build-related tests and 47 Python-related tests. The verified Scale Editor returned kResultFalse in the IID list. In non-zero settings, Velocity editing is confirmed, Scale Editor is found, and travel with Studio is not verified. The next project is to apply and verify the actual Velocity settings.


<a id="2026-11-28--ostfpから試験vst3のコンポーネント状態を復元"></a>
## 2026-11-28 — Restore the test VST3 component status from OSTFP

Windows test hosts reopened OSTFP 1.4 Production Session 0.7.0 to obtain a saved class ID and clearly bound state asset. Initialized the same class and passed the status to IComponent::setState with IBStream dedicated to reading. In the test tool, the proposals for the same choice changed from 70 to 66, and the inappropriate state was rejected. The standard draft and the C++ procedure are updated and the package format has not changed.

The test modules and hosts were reconstructed in C++17 and the outline npm wheel construction, mutual re-read and distribution CLI testing by tools/check_sdk_distribution.mjs was successful. The next project is in line with the Studio-made adapter and the official version of the remaining conditions. The controller status, the actual product status recovery and reproduction are not verified.


<a id="2026-11-28--保存済みvst3クラスidで試験ホストを再接続"></a>
## 2026-11-28 — Save the VST3 Class ID to re-connect the test host

Windows test hosts extract class IDs from the VST3 factory in GUID field order. In the Core 5.4.0/OSTFP 1.4 distribution test, the obtained values were saved in the PluginId of Production Session 0.7.0 and only the class that matched after reopen. Recovered the capabilities and suggestions of the test tools, confirmed the distinction between the usual classes, the refusal of unknown IDs, and the big-letter small letters of the 16th edition. The existing any plugin ID listings and standard schemes have been ⁇ ined.

Windows test modules and hosts were reconstructed with a fixed compiler, and the outline npm wheel building, mutual re-read and distribution CLI testing of tools/check_sdk_distribution.mjs was successful. I tried again with approved execution because the compiler was not able to run from the normal environment. The next project is the application status test to the actual component. The original product is not verified.


<a id="2026-11-28--windows-vst3の提案を配布sdkで保存相互再読込"></a>
## 2026-11-28 — Windows VST3 Proposals Distributed in SDK Save and Re-Read

Windows's independent host found the test VST3 binary IID and tested the returned Velocity proposal on the installed npm wheel. After storing Core 5.4.0/OSTFP 1.4, it was confirmed that the opponent SDK could read the same Score. The OSTFP packed the utility and instrument of Production Session 0.7.0, local state asset, and the order, policy and original byte were also re-readed.

Tools/check_sdk_distribution.mjs’ offline building, installation and distribution CLI testing was successful. The old loaders did not accept the test argument, so they used the existing probe implemented the proposal. Fixed Python dependency was typically not read in the sandbox, so verified in permitted running. Stored status and slot IDs are test data. The next project will verify the stored plug-in ID and real class compatibility and state application. The original product is not verified.


<a id="2026-11-28--同一trackのvst3音源とツールをscore編集後も保持"></a>
## 2026-11-28 — Keep the same track VST3 sound source and tool after scored editing.

Production Session 0.7.0 used the existing Device.role and Channel.deviceIds to add the native VST3 instrument to the limited Score storage. The re-readed API returns onUnavailable and the unidentified is null/None. Updated standards draft, API, response tables and use examples. There is no scheme change.

There were 13 TypeScript build-related tests and 47 Python-related tests successful. The tool for Scale and Velocity, then the background sound source, was placed in one Track, and after Scale confirmed, the order and local status asset and follow-back designations were read back. The next project is the restoration and additional dependence of the host during execution. Real product recovery and state restoration are not verified.


<a id="2026-11-28--有効なネイティブvst3-utilityを含むscore保存"></a>
## 2026-11-28 — Score storage with valid native VST3 utility

According to the Device definition in Production Session 0.7.0, the stored VST3 utility is valid and non-bipass, allowing limited Score editing that is dependent only on the routes unintentionally bound and local asset. Keep onUnavailable existing 3 values and stored flag, order, and state asset. Portable DSP, device automation, and uncertified render dependence are left to the existing verification subject. The scheme has not changed.

TypeScript builds and all 58 and Python’s 47 have succeeded. Non-Bipass Scale Slots and Bipassed Velocity Slots Mixed, Local Status Byte, and specified Followback Policy have been verified after saving. The next project is the combination of the composition that includes the native sound source on the same Track. The actual operation in the plugin is not verified.


<a id="2026-11-28--ホスト向けに保存済みデバイス列の読取apiを追加"></a>
## 2026-11-28 — Add API to read the stored device column for hosts

Production Session 0.7.0 uses channel.deviceIds to return both SDKs to the channel’s device column and stored flag, descriptions, and local status solutions results. The order does not depend on the order of the device declaration. Updated standards draft, API, response tables and use examples.

There were 13 TypeScript build-related tests and 47 Python-related tests successful. Declaration order and the opposite slot order, binding state job, unbinding diagnosis confirmed by re-read. Score storage with real host status application and valid device column has not been verified. The next project will verify the dependence on the effective tool line.


<a id="2026-11-28--バイパス済みvst3ツールの状態素材を保持"></a>
## 2026-11-28 — Keep the status asset of the VST3 tool bypassed

Production Session 0.7.0 uses stateAssetId and OSTFP 1.4 productionAsset bonds. If the existing testing can solve the local pluginState bonds, both SDKs will keep the status byte even after Score editing. If not solved, report production-plugin-state-unresolved and refuse to save. The standard draft and SDK documents were updated and the standard scheme was ⁇ ined.

There were 13 TypeScript build-related tests and 47 Python-related tests successful. The non-text state byte was read back with the same binding after scale editing and confirmed the diagnosis if the binding was removed. The next project is to verify the dependence of the effective tool line and the restoration conditions in the real host. The status application to the plugin is not verified.


<a id="2026-11-28--score編集後にバイパス済みvst3ツール構成を保持"></a>
## 2026-11-28 — Keep the VST3 Tool Configuration Bypassed After Score Editing

Use the Production Session 0.7.0 Device, Plugin, and Channel.deviceIds to keep VST3 utility without a status asset bypassed with limited Score editing. The TypeScript test host connected the capabilities from the IID to the same journey. I checked the order and settings of 2 slots in both SDKs, and the score after update. The scheme has not changed.

There were 13 TypeScript build-related tests and 47 Python-related tests successful. The next project is the maintenance conditions of the state asset and the return verification of the actual product. Real plugins running and state asset storage of the configuration has not been verified.


<a id="2026-11-28--scale-editorのostfp往復試験"></a>
## 2026-11-28 — Scale Editor’s OSTFP Travel Test

In a non-Studio-dependent SDK test, hosts read the Core 5.4.0 code created from OSTFP 1.4 and proposed Scale using the root. Stage with a modified link and read back the code and the original of the new Scale, asset after saving. It was also confirmed that re-save with the old archive ID would be refused. The OSTF Tools project has recorded the scope of the test.

13 related TypeScript tests and 47 Python tests were successful. The next project connects the discovery and storage of the tool composition to this journey. Interoperability of the Studio product is not verified.


<a id="2026-11-28--scale-editorの和声文脈を読むapi"></a>
## 2026-11-28 — Read the Scale Editor’s Harmony Context

Based on the core 5.4.0 Harmony.chords and Harmony.scales and OSTF Tools draft, both SDKs extract the harmony that crosses the edited half-open interval. Keep the original song’s time and order, harmony items, PPQ, and original. OSTFP is available from existing score readings. The standard draft and response tables, API references have been updated.

13 tests related to TypeScript build and 47 Python trials were successful. Except for the code that corresponds to the boundary, the acquisition of the code that follows from before the start of the range, the original retention, the re-ID refusal, and the re-loading after writing a new Scale in single Core was confirmed. The next project connects independent hosts from reading to editing confirmation and re-read. The original product is not verified.


<a id="2026-11-28--scale-editorの確定候補で既存scale-idを検査"></a>
## 2026-11-28 — Check the existing Scale ID with the scale editor’s confirmed candidate.

Additional storage routes for single Core and OSTFP for Studio and the confirmed candidate API used by hosts. Reject existing Scale ID failure, emptiness and duplication as a structural error in both SDKs. In Python, the existing intervals are also integrated into SDK diagnosis. The scheme for the harmony.scales in Core 5.4.0 has not been changed.

There were 13 TypeScript build-related tests and 47 Python-related tests successful. The next project combines the harmony context to the Scale Editor with the existing reading API. Travel verification on the Studio product is not performed.


<a id="2026-11-28--note-splitterで拡張directionを保持"></a>
## 2026-11-28 — Keep the extension direction in Note Splitter.

See the fixed schemes of Core 5.4.0 in vendorPointDirection,vendorRangeDirection,vendorDirectionParameters and COMPLETE_MANUAL.md §98, §110–111. In both SDKs, check the time and name space parameters and keep their own data even after division. The significance of the unique reference within Score and the action during playback are outside the subject of verification.

13 types of TypeScript builds and tool-negotiation, and 47 Python builds have succeeded. I checked the content of the point and area Direction on OSTFP journey. The verification and reconstruction of the real product of Studio is not carried out. The release conditions have begun. STATUS.json has not confirmed the original format and formal scheme, and the formal compatibility of SDK has not been confirmed. The next project will match the storage API for Studio and the verification range required in the journey of real products.


<a id="2026-11-28--note-splitterでchordを指すharmony-scaleを保持"></a>
## 2026-11-28 — Keep the Harmony Scale in Note Splitter.

Test the harmony.chords in Core 5.4.0 and solve Scale's Chord objects in a single way. Book the ID of Chord and Scale with the new Note Piece ID. With the editing and re-read of OSTFP, the oncod base, extended pitch, repeated voice sound, and undefined velocity were ⁇ ined. Scale refuses to indicate a Chord that does not exist. Standard draft, API references, SDK correspondence tables and uses have been updated.

TypeScript was successful with npm run build and npm test (58), and Python -m unittest discover -s sdk/python/tests (47). The rebuilding of the distribution and the return of Studio real products were not carried out. The next project is in line with the extension Direction contract and preservation conditions.


<a id="2026-11-28--分割したnoteにharmony-scale対象を引き継ぐ"></a>
## 2026-11-28 — We’re going to take over the Harmony Scale objects.

If Core 5.4.0’s Scale directly indicates the divided Note, keep the target token of the former ID and add a new piece ID to the pronunciation order immediately after that. Scale area and other objects are ⁇ ined. The objective adds within the job limit and the candidates on the way are not published externally. Standard draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. Both SDKs confirmed that the n2.split is added to the scale indicating n2 and that the entire byte of the previous Score will be ⁇ ined if not divided. The rebuilding of the distribution and the return of Studio real products were not carried out.

As a subsequent project, Chord was confirmed to appear on both the harmonious and scale objects with time. Score, including Chord, verifies the conditions that you can maintain the bond using a stable Chord ID. Extension Directions will also remain.

<a id="2026-11-28--note-splitterで時刻付きharmony-scale参照を保持"></a>
## 2026-11-28 — Keep the Harmony Scale reference with time in Note Splitter.

The core 5.4.0 improvisation works with HarmonyScales. Both SDKs test Scale’s audio layer, area and ID to solve existing bonds to Section Track, Clip Notes. In the intersection between Direction and each Scale, reference is rejected if it repeats each other. The direct bond to the divided Note refuses to maintain unresolved editing meaning, and other Scale declarations and references do not change. Specifications, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. The OSTFP's Score Division and Re-Read kept the time-based scale and clip bonds and confirmed that they refused to replicate one Tick and direct bonds to the Division Objective Note. Distribution material reconstruction and Studio real product shipping were not carried out.

As a subsequent project, we verified that notes can also be specified for Scale objects. The rules to transfer the subject bond to the Note ID after division are set in line with the treatment of the former ID and the new ID. Harmony and Extension Directions, including Chord, are not supported this time.

<a id="2026-11-28--note-splitterでsong音階と有効なkey参照を保持"></a>
## 2026-11-28 — Note Splitter keeps the sound floor and key reference.

Keep SongScale and Effective KeyScale in Core 5.4.0 improvisation. The first examines the specified Song sound level, and the latter matchs the key changes within the half-open interval that are valid at the beginning. Both SDKs do not change the meaning of the existing Note Key and Sound Declaration, and do not guess the unknown sound. Specifications, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. The OSTFP’s division and re-coding supported the direction using key changes within the Song floor and the area. Clearly, the Song rejected the lack of sound and the unknown mode within the zone, and ended by Tick confirmed that any disharmonization was not included in the zone judgment. Distribution material reconstruction and Studio real product shipping were not carried out.

In the following project, we will verify the object bond to the scale range, repeat, and note clips with the time reference by HarmonyScales. Treatment of the Harmony Scale, directly bound to the divided Note, requires a separate judgment. The extension direction is not supported.

<a id="2026-11-28--note-splitterでexplicitscaleのimprovisationを保持"></a>
## 2026-11-28 — Keep explicitScale improvisation in Note Splitter.

Keep the explicitScale of improvisation in Core 5.4.0 editing object Track. Test the non-replication of the main sound, strict/preferred, semi-open Tick range, non-replication of the same type of Direction, including zero. The pitch of the previous note does not change. Specification draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. After the split and re-read of OSTFP 1.4, the direction and pitch were consistent, refusing to repeat the gap and the gap. The rebuilding and distribution of real products in Studio has not been carried out.

I have confirmed the fixed 5.4.0 document as the next project. Effective KeyScale uses valid Key and Key changes, while SongScale requires a clear Song sound layer. HarmonyScales uses the referred Scale time, and there is no priority in the sequence of the reference. The response to these reference types of storage and extension Directions is not completed.

<a id="2026-11-28--note-splitterでpitchrange-directionを保持"></a>
## 2026-11-28 — Keep the pitchRange Direction in Note Splitter.

Keep the pitchRange in the editing target Track of Core 5.4.0. In both SDKs, check the semi-open Tick zone, the non-replication of the same type zone, the 0-127 upper limit order, and the inclusion to the specified instrument audio area. Speaking and generating audio field specifications are kept in the original text and do not change the original pitch with a specific Note division. Specifications, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. After the re-loading of OSTFP 1.4, the Note pitch, which was divided with Direction, was ⁇ ined and refused to turn the upper bottom. The rebuilding of the distribution and the return to the Studio real products have not been carried out.

In the following project, we will divide the pitch vocabulary of improvisation into explicitScale that is directly within the Direction and the way we refer to the key song Harmony. Improvisation and extension Directions in Track are not supported this time.

<a id="2026-11-28--note-splitterでvisit-partのplayingrole置換を保持"></a>
## 2026-11-28 — Keep the playingRole replacement for Visit Part in Note Splitter

Core 5.4.0 is a single clip direct note division that deals with the edited Track’s playingRole Direction and the limited Visit Part’s replacesDirectionIds. The replacement points belong to the same Track and are limited to the playingRole that crosses the Visit’s source area. The competing role requires a clear replacement. The original Directorate Visit Part is not changed. Specifications, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. It confirmed that OSTFP 1.4 is divided and re-coded to keep the Direction and Visit designations, and refuses to replace competing roles and designate unknown IDs. The rebuilding of the distribution, the return to the Studio real product, this time was not implemented.

As a follow-up, the standard Direction that is placed on the editing Track, confirmed the definitions of improvisation and pitchRange that are not yet permitted. Verify the relationship between the division of the note and the pitch vocabulary and audio domain limitations, and determine the range that other types of Directions can be retained.

<a id="2026-11-28--note-splitterで有限performance-planを保持"></a>
## 2026-11-28 — Keep the Limit Performance Plan in Note Splitter.

It made it possible to maintain a limited Performance Plan with the Direct Note Division of Core 5.4.0. In both SDKs, check the Plan and Visit ID, sequence number, source area and section reference, track of part and how to play. The direction replacement of the part is a different project. The diagnosis of Limited Visit reused the existing order and source range testing. Standard draft, API and use examples have been updated.

TypeScript builds and 58 and Python 47 have passed. After the split save and re-download of OSTFP 1.4, the Plan was consistent, and the results of the voice-free, stored selection and Visit-indicated selection were ⁇ ined in three Visits. The number rejected the plan to repeat. The rebuilding of the distribution and the rebuilding of the Studio real products were not carried out this time.

In the next project, we will explore the direction reference that is replaced by the Visit Part of Core 5.4.0 and determine the own track and range testing to maintain the meaning of the role-defined after division.
