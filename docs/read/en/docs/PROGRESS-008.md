<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-008.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-008.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-008.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-008.md)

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

[All entries](PROGRESS.md) · 701–800

<a id="2026-11-29--rust-sdkのexpressiongenerationreproducibility素材参照"></a>
## 2026-11-29 — View Rust SDK’s Expression, Generation and Reproducibility asset

The 6.0 candidate expressions 1.1.0 and the fixed 5.4 expressions 1.0.0, Generation 1.1.0, Reproducibility 1.0.0 asset declarations. Reproducibility tests the missing ID, duplicate edge, and cycle. The 6.0 candidate’s Generation Reproducibility will follow the existing evidence policy. It is based on a fixed 5.4 response scheme. `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` Role and Binding Rules. Windows Rust 1.85.1 has passed nine units and one common fiction test (7 cases). 5.4 Expression's real package test, dependent asset itself, the whole document's meaning verification remains.


<a id="2026-11-29--rust-sdkの参照元文書の素材宣言検証"></a>
## 2026-11-29 — Rust SDK Reference Asset Statement Verification of the original document

We have added the resource declaration in this article for Score, Production Session, and Portable DSP, and an input that combines Manifest’s asset information. Windows Rust 1.85.1 obtained asset from two types of candidate attachments and rejected SHA-256 disconformity, no declaration, and duplicate ID in the shared score test. Nine of the exam and six of the exams were passed. The following is the declaration of Expression, Generation and Reproducibility and dependency verification.

<a id="2026-11-29--rust-sdkの埋め込み素材バインディング"></a>
## 2026-11-29 — Rust SDK asset binding

Added an input to extract embedded asset from the document pass, type and resource ID in the Manifest. You can check the document and asset declarations and duplicates of the subject, and refer to the asset after all members’ bits. With Windows Rust 1.85.1, we obtained assets from the candidate OSTFP’s Production Session and Portable DSP, and verified the treatment of different and unexisting IDs. Nine units and five shared examinations passed. The following is reference to the declaration of the original document.

<a id="2026-11-29--rust-sdkのmanifest-jsonデコーダー"></a>
## 2026-11-29 — Rust SDK Manifest JSON Decoder

I added a JSON decoder built-in Rust to read the local member statement. Test the UTF-8, JSON grammar, depth maximum, and duplicate keys after escape solution and obtain the declared length as a safe non-negative number. Windows Rust 1.85.1 has passed nine units and all candidate OSTFP membership. The candidate license uses the built-in JSON and SHA-256 . Here is linking and asset.

<a id="2026-11-29--rust-sdkの内蔵sha-256"></a>
## 2026-11-29 — Rust SDK SHA-256

Added SHA-256 byte line based on FIPS 180-4 and replaced external hash processing with the candidate OSTFP's Manifest lighting test. Windows’s Rust 1.85.1 matched the known values of free-input, short-input and multi-block padding, passing seven single and candidate Manifest tests. The following is the Manifest JSON decoder and asset reference solution to refuse the duplicate key.

<a id="2026-11-29--rust-sdkのmanifest素材識別検証"></a>
## 2026-11-29 — Rust SDK’s Manifest Asset Identification Verification

From the Manifest declaration analyzed by hosts, the corresponding version, local members' excess and duplication, length, verified SHA-256 and added API that returned the original bits of Score. In Windows's Rust 1.85.1, the candidate OSTFP's real Manifest was used to verify the failure of all members in the test Node Adapter, asset hash uncompatibility, length deficiency, and asset declaration deficiency. Strict JSON decoder and SHA-256 implementation co-packed, reference solution remains.

<a id="2026-11-29--rust-sdkの単一ディスクzip64"></a>
## 2026-11-29 — Rust SDK single disk ZIP64

ZIP64 ends, locators, central and local 64-bit additional fields, signature and signature-free discriptors are added. Windows Rust 1.85.1 has passed six single and four shared fiction. ZIP64 asset acquired, locator disconnection, and compressed size top 32-bit disconnection rejection confirmed. The following is the Manifest and Asset SHA-256 combination.

<a id="2026-11-29--rust-sdkのdeflateコールバックと固定54原本"></a>
## 2026-11-29 — Rust SDK’s Deflate callback and fixed 5.4 original

The ZIP32 compressed members were added to the host API to deploy in the upper-confirmed output slide. With Windows's Rust 1.85.1 and Test Node zlib, I read the candidate asset with a fixed 5.4 compressed OSTFP original 6 and signed discriptors and verified the original and member CRC. Decoder failure and CRC disagreement were rejected. Six single, three shared fiction passes. The Rust co-packed Deflate implementation, ZIP64, and Manifest text verification remains.

<a id="2026-11-29--rust-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — Rust SDK ZIP32 Data Discrypt

The signed and non-signed discriptors of the non-compressed members shall be determined by the length of the following physical local header or central directory. Windows’s Rust 1.85.1 has passed six single and two shared fiction tests. Signature without signature formats with the same CRC value as signing, CRC size matching, and size disconformity refusal. Next is the upper limit of the Deflate members.

<a id="2026-11-29--rust-sdkの非圧縮zip32検査"></a>
## 2026-11-29 — Uncompressed ZIP32 testing of Rust SDK

It retained the original and matched the central directory in a physical order, so that members within the deployment limit could be referred after CRC verification. Windows’s Rust 1.85.1 passed five regular tests and one candidate OSTFP file test. In the real file test, the CRC disconnected, end-cutting, number and size top limits were refused. The following is Deflate Data Discript and Manifest Declaration Verification.

<a id="2026-11-29--rust-sdkのostfp先頭ヘッダー検査"></a>
## 2026-11-29 — Rust SDK’s OSTFP front head test

Rust's original preservation added an API to identify the local header of Manifest following the first non-compressed mimetype. The official Rust 1.85.1 compiler and the standard library have been hacked and deployed into the work folder and conducted the 4 tests of Rust on Windows MSVC. The original job, cutting, non-response flag and upper limit diagnosis were confirmed. Next is the ZIP Central Directorate and Member CRC testing.

<a id="2026-11-29--juce接続試験のcmake再現"></a>
## 2026-11-29 — JUCE Connection Examination CMake Repeat

Add any JUCE targets to the external CMake host. Windows MSVC 2022 and Ninja linked JUCE 9.0.5 and SDK in the same building and confirmed 5.4 distribution cases, 6.0 candidates, Studio old versions, and version failure carcass recovery. The integration of the Studio console to the download screen remains unchecked.

<a id="2026-11-29--juce-fileinputstreamとc-sdkの接続試験"></a>
## 2026-11-29 — JUCE FileInputStream and C++ SDK Connection Test

Join JUCE input to the SDK's absolute offset download and add a reference example to return to the original carcell position at both normal end and error time. The same JUCE 9.0.5 and MSVC 2022 C++20 tested 5.4 distribution cases, 6.0 candidates, Studio's old version demonstrations, and four versions of non-conformity. It was implemented in MSVC because JUCE refused MinGW. The integration in the UI of the Studio console remains.

<a id="2026-11-29--studioの入力ストリームとsdkの接続"></a>
## 2026-11-29 — Connecting the Studio input stream and SDK.

The Studio. `MainComponent::loadSong` and `songReader_` Confirmed and added an absolute offset upgrade API to the SDK. Windows External CMake Host confirmed that 5.4 candidate and Studio's old version was downloaded, short download refused, and no callback over the upper limit. The work brunch on the Studio side has an uncommitted editing of the target UI files and the console is not changed in this project. The following is to connect the reference dedicated display according to the work of the Studio side.

<a id="2026-11-29--c-sdkのホスト向け参照専用読込入口"></a>
## 2026-11-29 — C++ SDK hosts reference dedicated download entrance

The combination of ZIP, Unicode and JSON, a clear download limit, and the distribution of versions. `inspectOstfpReadOnly` I gathered it. The independent case and external CMake hosts switched to the same API, a overview of 5.4 and 6.0 candidates in Windows, the distribution of the Studio's old version to the existing reader, and confirmed the rejection of the scoring version. Next, call this entrance in the Studio app and check the display of the existing UI and the distribution of the version.

<a id="2026-11-29--外部cmakeホストからのc-sdkリンク"></a>
## 2026-11-29 — C++ SDK link from external CMake host

and SDK. `add_subdirectory` Go in, the host. `ostf::package` Added a separate test project linking only. In Windows C++17, we checked the 5.4 distribution and 6.0 candidates' song names and classified the Studio's old demo as an existing reader pathway. The integration in the UI of the Studio console remains.

<a id="2026-11-29--c-sdkのcmakeビルド入口"></a>
## 2026-11-29 — C++ SDK CMake building entrance

`ostf::zip` For any Windows. `ostf::package` Added as a CMake target. The existing CMake, Ninja, LLVM-MinGW, Zlib and JSONCons have configured and built the minimum hosts, and the 5.4 and 6.0 candidates, Studio’s old version demonstrations have been confirmed. Next, integrate from Studio's CMake and verify the download in real app.

<a id="2026-11-29--cのostfp参照専用ホスト例"></a>
## 2026-11-29 — C++ OSTFP reference dedicated hosts

The public API of SDK only read the original with a maximum limit and added examples that return the reference dedicated summary or instructions for existing host downloads in JSON according to the version. Windows C++17 confirmed 5.4 official distribution cases, 6.0 candidates, the output of the studio old version demo and the rejection of the version disconnection. Next, link this limit to the selection and display of the file in the Studio console and verify it with the real application.

<a id="2026-11-29--cとtypescriptのサンプルフレーム分数の照合"></a>
## 2026-11-29 — C++ and TypeScript sample frame score.

TypeScript SDK multi-long performance generated four types of PPQ, four types of sample rates and seven types of interval expectations. Windows C++17 has a total of 112 points. Small BMMs include multi-zone scores, pace limits, and empty zones. Input and Studio real playback beyond the 64-bit performance range of C++ are out of this consistency confirmation.

<a id="2026-11-29--c-sdkのサンプルフレーム分数"></a>
## 2026-11-29 — C++ SDK sample frame score

We reuse the common processing between tempo zones and added sample frame conversion API that treats the double accuracy of BMM as a score. Windows C++17 confirmed the diagnosis of full-number frame, 44.1 kHz 1 tick end number, small-number BPM, 64-bit operating maximum, and passed the existing OSTFP return test. TypeScript multi-long range and the integration in Studio playback remains.

<a id="2026-11-29--c-sdkのテンポ区間による経過秒"></a>
## 2026-11-29 — The C++ SDK’s pace is a second.

The Score tick range was accumulated by each BPM change point and added an API that returns the second for display. If Windows C++17 does not have a multi-zone, change limit, empty zone, or starting position with any active pace, the change position repeat has been verified. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio demo returns test also passed. Strict calculation of sample location and integration in the Studio console remain.

<a id="2026-11-29--c-sdkのセクションと調の参照専用概要"></a>
## 2026-11-29 — C++ SDK Section and Conversion Reference Special Summary

Section range and`song.key` The initial and `timeline.keyChanges` The change was added to the C++ summary. Windows C++17 confirmed the length of sections, the baby's scripture, the preservation of its own mode name, the change to unconformity, and the refusal to change the tick 0. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio demo returns test also passed. Next is time conversion to count the tempo range and verify the actual Studio display.

<a id="2026-11-29--c-sdkのテンポと拍子の参照専用概要"></a>
## 2026-11-29 — C++ SDK’s time and time signature.

The reference dedicated score review has added the rate change, time signature change, any add-on score group, the length of the song and the declaration value for the bar starting point. Windows C++17 confirmed a rejection of small number of BPMs and multiple changes, 7/8 add-on groups, bar starting points, and the total disconnection of the push group. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio demo returns test also passed. The following is the display of sections and key signature, time conversion and integration verification in the Studio console.

<a id="2026-11-29--c-sdkの音符表示とsound-slot参照"></a>
## 2026-11-29 — View C++ SDK notes and see Sound Slot

The reference dedicated score review has added the note’s relative, absolute tick, length, pitch or sound slot, arbitrary velocity, and validity. Windows C++17 confirmed the negative relative tick becomes effective in absolute position, ⁇ ined velocity dismissal, and not declared Sound Slot rejection. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio returns exam also passed. The following is time line display, including tempo and time signature, and verification in the Studio console.

<a id="2026-11-29--c-sdkのクリップ表示用概要"></a>
## 2026-11-29 — C++ SDK clip display.

The score summary added clip ID, any name, starttick, length, enabled, and number of notes. Windows C++17 has joined two clips of the 5.4 official distributed Musical Expression examples and confirmed a zero-long refusal. The 6.0 candidates and the Studio's old version demonstration exams were also passed. The following is reference dedicated view use and note this article/reference verification.

<a id="2026-11-29--c-sdkの参照専用score概要"></a>
## 2026-11-29 — C++ SDK Reference Special Score Summary

5.4 and 6.0 candidates have added an API to obtain song names, PPQ, track ID, name and clip numbers. In Windows C++17, we tested six fixed 5.4 distribution cases and 6.0 candidates, and track also confirmed a vacant formal sample. The subject fields of the summary will be checked, but the clip will continue to verify the meaning of this text and the entire song. The following is to verify the use in the reference special view of the Studio side.

<a id="2026-11-29--c-sdkの単体score版識別と参照専用読込の拒否試験"></a>
## 2026-11-29 — C++ SDK's Single Score Version Identification and Reference Special Loading Refusal Test

We added a common version identification API with single OSTF and embedded Score. The candidate Manifest and Score's SHA-256 matched, and this article only generated an OSTFP that declares 5.4. Windows C++17 identified both statements individually and confirmed that the reference-specific API refused disconformity. 5.4 distribution cases and 6.0 candidates, the existing study demonstration exam also passed. The following is the verification of the Score structure required for reference dedicated display.

<a id="2026-11-29--studio向け参照専用scoreの受け渡し"></a>
## 2026-11-29 — To give a special score for the studio.

The C++ SDK added a reference-specific API to determine the combination of 5.4 and 6.0 candidates and to test all announcement members’ Score header to return the original Score byte. Windows C++17 has verified 5.4 distributionOSTFPs 6 and 6.0 candidates, old Studio demo version identification, mixed version classification. The following is the reference dedicated display in the Studio console and the whole Score meaning verification that is the prerequisite.

<a id="2026-11-29--studio読込経路に向けたc版識別"></a>
## 2026-11-29 — Identify C++ version to the Studio Reading Path

The Studio. `src/ui/OstfpPreview.cpp` Confirmed the Manifest version limitations and added API to the control thread to read the C++ SDK version declaration. Windows C++17 identified two studio demo real files of OSTFP 1.1.0/Core 5.1.0, OSTFP 1.2.0/Core 5.2.0 and candidate OSTFP 2.0.0/Score 6.0.0. The existing SDK exam has also passed. The following is the integration of the read-pre-division and reference dedicated display on the studio side.

<a id="2026-11-29--c-unicode-150公式正規化ケース"></a>
## 2026-11-29 — C++ Unicode 15.0 Official Standardization Case

Unicode Consortium has fixed the SHA-256 for 15.0.0 NormalizationTest.txt. 95,370 entries from the five columns of 19,074 lines passed through the OSTFP Pass in Windows C++17, confirmed acceptance and rejection by consistency with the official NFC column, and fixed folder key at the time of acceptance. 302,718 of the traditional differences were also implemented again. The following is to check the real OSTFP reading path of Studio.

<a id="2026-11-29--c-unicode-15パス照合の差分試験"></a>
## 2026-11-29 — C++ Unicode 15 Pass Difference Test

From fixed Unicode 15 full recording code points, regular decomposition, multiple linked letters and line, it generated the expectations by NFC and fixed case folder in Python 3.13.9. Windows C++17 has 302,718 keys and non-NFC rejection results. Unicode Consortium's official multi-photo matching test and studio integration have not been carried out. The following is to verify the integration and suitability of the hosted download API.

<a id="2026-11-29--c-sdkのunicode-15パス照合実装"></a>
## 2026-11-29 — C++ SDK Unicode 15 Pass Compliance

Reuse the existing SDK’s fixed string range and the entire case folder, and generate the same string range’s formal disintegration and synthetic data to add any C++ adapter. In Windows C++17, we verified the Japanese name, all case-forward collision, Hangul synthesis, accented letters and Kawi's link order. 5.4 Distribution cases and candidates OSTFP were also re-examined. Unicode is compatible with all relevant data and Studio integration remains.

<a id="2026-11-29--c-sdkのutf-8パスとunicode照合境界"></a>
## 2026-11-29 — C++ SDK’s UTP-8 Pass and Unicode Connectivity Limits

In C++’s OSTFP readings, we tested UDF-8 flag, symbolization, and relative passes, and added an API that assigns the NFC, font range and case folder of Unicode 15. Local and central names are compared with the previous job. With the existing implementation of Windows C++17 test callback and TypeScript, the Japanese asset name was kept and the refusal of collision by all case folds was confirmed. Unicode 15 is implemented for C++ and integrated verification remains in real hosts.

<a id="2026-11-29--c-sdkのreproducibility依存グラフ"></a>
## 2026-11-29 — C++ SDK Reproducibility Dependency Graph

When obtaining Reproducibility asset, the dependency chart in the document is checked without returns. Windows C++17 and TypeScript verified the same four, accepted the dependence chain, and refused to repeat and cycle the same dependence. 5.4 Official distribution exam and candidate OSTFP existing exam also passed. The following is filling the ZIP’s non-ASCII pass rules and meaning verification response range.

<a id="2026-11-29--zip64ディスクリプターのsdk間照合"></a>
## 2026-11-29 — ZIP64 displays with SDK

Signature-free ZIP64 displays and the top 32-bit compression size only generated different false cases. Windows C++17 and TypeScript’s ZIP downloads have verified the same three items, which matched normal asset acquisition and false refusal. Additional fields other than ZIP64 are outside the range of compatibility with both current SDKs. The following is the Pass Rules and Reproducibility Dependency Graph.

<a id="2026-11-29--c-sdkのzip64終端とメンバーサイズ"></a>
## 2026-11-29 — C++ SDK ZIP64 ends and members size

Added a single disk ZIP64 download API with up-limit. Combined 64-bit information of the terminals, locators, central directory and local header. Windows C++17 solved the ZIP64 asset reference and confirmed the refusal of the wrong locator location. ZIP64 discriptor dedicated testing, unknown additional fields, non-ASCII passes remain.

<a id="2026-11-29--c-sdkのzip32中央ディレクトリ順とdeflateディスクリプター"></a>
## 2026-11-29 — C++ SDK ZIP32 Central Directory Order and Deflate Discrypt

The central directory was processed in the offset order of the local header and made it compatible with the physical record without depending on the central directory's listing order. In Windows C++17, we reverse all the directory items and obtained the right asset byts from OSTFP with a signed discript on the final Deflate asset. Traditional non-compressed discriptors, 5.4 original, and candidate OSTFP were tested again. The following is the ZIP64 end information and members size processing.

<a id="2026-11-29--c-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — C++ SDK ZIP32 Data Discrypt

The non-previous members have signed and no ZIP32 data discriptors, determined by the length of the following local header or central directory, adding processing matching both CRC and size. Windows C++17 has verified non-compressed signature and non-compressed size disconformity, and also tested traditional candidates and fixed distribution cases. If the individual fiction, ZIP64, or directory order that combines Deflate and discriptors differ from physical order, the following check range is available.

<a id="2026-11-29--c-sdkでdeflate付きostfp原本を読込"></a>
## 2026-11-29 — Download the original OSTFP with C++ SDK

Added the API and any zlib adapter to pass the ZIP32 membership spread to the host. With Windows C++17 and Studio co-packed zlib 1.3.2, it read six fixed 5.4 distribution cases without re-save, and joined all declaration members and 15 asset bondings to confirm the original byte. Air stream, cuts, follow-up data, and distribution length disconnections were also verified. ZIP64, data discryptor, and dependency graphs are the following range.

<a id="2026-11-29--c-sdkで54正式配布例の素材照合"></a>
## 2026-11-29 — C++ SDK 5.4 formally distributed asset.

Fixed distribution ZIP and six deployed OSTFP SHA-256 were locked. With TypeScript SDK, each OSTFP was deployed to be re-save in noncompressed ZIP32 and the bits of all members were fully consistent. Windows C++17 has successfully compiled six Manifest declarations, all local members and 15 asset binding. OSTFP originals at the time of distribution include either compressed members. The default response required for the original C++ readings and resource-dependent graph verification remains.

<a id="2026-11-29--c-sdkの付属文書リソース種別の照合"></a>
## 2026-11-29 — C++ SDK document accessory resource

Fixed 5.4 and candidate version combinations were tested in C++ reference solution and responded to candidate Music Expression and fixed 5.4 Generative Music and Reproducibility. We have verified three attached document fiction generated with Windows C++17, a lack of URI in Score and a different type of refusal, an existing candidate Production Session and a solution to Portable DSP. The following is to verify the actual fixed 5.4 distribution examples and dependency charts.

<a id="2026-11-29--c-sdkのscore素材バインディング試験"></a>
## 2026-11-29 — C++ SDK Score Asset Binding Test

With the existing ZIP32 writer of TypeScript, four test OSTFPs were produced limited to the Score Resource Declaration. Windows C++17 confirmed that the asset can be obtained from the correct declaration, that the Score itself has failed to fail to asset SHA-256 even if the hash is correct, that the asset will fail to declare the declaration, and that the duplicate ID will be refused. The existing Production Session and Portable DSP exam also passed. The following is to match the resource type and required fields of other attached documents with standards.

<a id="2026-11-29--c-sdkの文書内リソース宣言の照合"></a>
## 2026-11-29 — C++ SDK document resource declaration.

For Score, Production Session, and Portable DSP, I read the Manifest reference document and added an API that combines the declared resource ID and asset metadata. With Windows LLVM-MinGW's C++17 solved the references from the candidate OSTFP's Production Session and Portable DSP and confirmed the consistency with the byts obtained directly with the asset ID. The score route's real file test, document declaration incompatibility test, other attached documents and complete meaning verification are subject to the following:

<a id="2026-11-29--c-sdkのmanifest素材バインディング"></a>
## 2026-11-29 — C++ SDK’s Manifest Asset Binding

The C++ candidate OSTFP readings have added an API to obtain embedded assets from the Document Pass, Resource Type and Resource ID. Confirm the document and asset declaration on the Manifest and refuse repeated binding from the same reference source. Windows LLVM-MinGW’s C++17 confirmed that the candidate OSTFP’s all bonds returned the same byte as the asset ID received directly, and refused unreclamated asset and duplicate bonds. The following is the resource declaration and linking of the document.

<a id="2026-11-29--c-sdkの埋め込み素材id解決"></a>
## 2026-11-29 — C++ SDK Asset ID

In any jonsoncons adapter, you read the Manifest’s embedded asset ID and added an API to obtain asset from the ID after all local members’ byte checking. Windows LLVM-MinGW’s C++17 warning error handling verified the candidate OSTFP and confirmed the decline of all assets SHA-256, non-existing ID, and repeated ID. The following is the asset binding that is based on the document. External asset and Studio product integration are not verified.

<a id="2026-11-29--c-sdkの候補manifest-jsonデコーダー"></a>
## 2026-11-29 — C++ SDK candidate Manifest JSON decoder

Added any decoder to the Studio side using existing jonsons 1.5.0 (Boost Software License 1.0). C++ alone read the candidate OSTFP Manifest text and run a real member review, including a score asset history, in Windows. Repeated keys, including escape, replications, comments, later JSON, disabled UTF-8 and depths over rejection confirmed. All schemes are validated and reference solutions, integration with Studio products is not implemented.

<a id="2026-11-29--c-sdkのmanifestメンバー宣言の一括照合"></a>
## 2026-11-29 — C++ SDK’s Manifest Member Declaration

Added an API to send the original Manifest to the host JSON decoder. For the returned declaration, fixed 5.4 or candidate version combination, members' excess, length, SHA-256 confirms and returns the score byte. Using the declarations obtained from the candidate Manifest in Windows, we checked the normal system, the wrong version, the hash uncompatibility, the lack of asset length, the unannunciated asset, the duplicate pass, and the upper download limit. JSON decoder integration and reference solutions in C++ remain.

<a id="2026-11-29--c-sdkのostfpメンバー識別照合"></a>
## 2026-11-29 — C++ SDK OSTFP Members Identification

Tested uncompressed ZIP32 obtained the full byte of the specified path with a maximum limit, making it possible to match length and SHA-256 . Build the Windows version and confirmed compliance with the Manifest Declaration on the candidate OSTFP’s Score and Asset, missing passes, length and hash unconformities, and exceeding the top limit. The test has obtained the Manifest Declaration in Python, and C++’s Manifest analysis and reference solutions are not yet implemented.

<a id="2026-11-29--c-sdkの非圧縮zip32メンバー検査"></a>
## 2026-11-29 — C++ SDK non-compressed ZIP32 membership testing

A C++ API is added that fits the central directory and local header, CRC, members range, number of items and the upper size limit. I read the candidate OSTFP in Windows's LLVM-MinGW and confirmed the original preservation, modification of the CRC and local declaration of disconformity, cutting, and overcoming the maximum limit. It supports the continuous non-compressed ZIP32 of the ASCII pass. Manifest this article, asset of SHA-256, reference solution is the following range.

<a id="2026-11-29--c-sdkのostfp先頭検査"></a>
## 2026-11-29 — C++ SDK’s OSTFP first test

Fixed 5.4 and candidate OSTFP shared mimetype and Manifest's top local header recognizing C++ API added. TypeScript and Python use the same front-end test limit and diagnosis. The studio’s LLVM-MinGW tested the candidate ZIP, byte upper limit, mimetype name difference, descriptor flag, and cutting. The central directory and the Manifest asset’s real work are subsequent implementation objects.

<a id="2026-11-29--c-sdkのwindows原本識別"></a>
## 2026-11-29 — C++ SDK Windows Original Identification

We implemented the original C++ identification API using Windows CNG. Returns byte length and small letters SHA-256 The studio’s LLVM-MinGW made a warning error-made building, combining empty input, binary after the former buffer change, and divided input over 16 MiB. The expectations for binary and divided input were calculated in Node. Other OS identification and format readings are not implemented.

<a id="2026-11-29--c-sdkの上限付き原本保持"></a>
## 2026-11-29 — C++ SDK with the upper limit.

I added a separate copy of the original and upper-limit range copy to C++. TypeScript and Python applied the same secure total number range, exceeding size, and out of range diagnostics order. The studio’s LLVM-MinGW built C++17, warning error management, and verified the separation from input changes, range copies, end empty range, and failure diagnosis. SHA-256 in C++, OSTF/OSTFP readings and Studio implementations are not integrated.

<a id="2026-11-29--rust-sdkの原本保持プリミティブ"></a>
## 2026-11-29 — The original Rust SDK is primitive.

Rust’s development credit introduced copies, read-to-read dedicated access, up-limited range copy and shared diagnosis implemented. Apply TypeScript and Python's secure total number boundaries and check order, adding tests to verify the original independence and range boundaries. Cargo and Rustc are unavailable because the compilation and execution of Rust is not carried out. Checked the file selection for the analysis and source distribution of Cargo.toml. The distribution tool added the Rust’s building output exclusion, and the existing Japanese README was also registered as the distribution subject. Then check in the Rust run environment and add SHA-256 and format downloads.

<a id="2026-11-29--cの公開iid診断と現行最小ホスト"></a>
## 2026-11-29 — Public C++ IID diagnosis and current minimum host

The C++ discovery test was added to the scan failure, the successful treatment null, the size gain failure, copy failure, and the phase, output maintenance and reference release. Studio's existing LLVM-MinGW and JUCE 9.0.5 co-packed VST3 header rebuilt and run single test, minimum host, and test modules. The editing proposals of the test modules and the difference between the usual VST3 pass. The existing product was discovered by Velocity Shaper, and the Scale Editor Effects re-confirmed that it returned the IID resolution with a trial 1. The Rust compiler is not found in the work environment's PATH and default layout, and the Rust run is not carried out.

<a id="2026-11-29--証拠付き候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — Proof of the OSTFP Check Point.

Both SDKs were added to an API that summarizes history additions and Generation Reproducibility re-publishing into one tested output. He re-edited both evidence in a candidate file with 6 roles and completely restored the original ZIP from the stored history. TypeScript also confirmed the refusal of the required ID deficiency, and both source SDK candidate matching exam ended code 0. Added an additional command with evidence re-publishing to both Converter. Both sources identified the new Generation Reproducibility ID in CLI and recovered the original ZIP from each other's output to confirm the SHA-256 consistency. Add add-on and recovery return test for distribution, and isolated npm wheel (sdk-distribution-d8ZuWL) distribution test end code 0. In another confirmation that the two evidence were re-published, the mutual recovered ZIP SHA-256 matched the input. Distribution items, candidate match logs, public scheduled layouts and Git records were re-covered.

<a id="2026-11-29--候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — Checkpoint of the OSTFP candidate.

Both SDKs have added API that adds the input ZIP itself with the specified history ID and pass. TypeScript confirmed the rejection of the existing members' byts after two additional history recovery and history ID repeat. Python also confirms the original byte consistency of add-on and recovery, and the candidate correspondence test is end code 0. Added the add-on commands to both converters and reset the same input ZIP from each other's output with the source CLI and joined SHA-256 each other. The return test deals with both insulation and recovery by CLI. The isolated npm wheel distribution verification (sdk-distribution-ZtuP3D) is the end code 0. Recovered mutual output and matched the SHA-256 of input ZIP. With the insert evidence, both CLI refused without power. The directory and the results are reassembled, and the additions with the re-publishing of evidence are the following work.

<a id="2026-11-29--候補ostfpの履歴スナップショットの復元"></a>
## 2026-11-29 — Recovery of OSTFP's history snapshots

TypeScript and Python SDK have added a public API to recover candidate ZIP with history ID. The candidate matching exam ends with code 0. The ZIP hash stored in both SDKs and the external original retention, the independent interior size upper limit was confirmed. TypeScript also refused to declare the candidate ZIP as an old version. Added a history recovery command to both converters. Both sources stored in CLI confirmed the candidate ZIP and output's full byte consistency, missing ID and rejection of existing output. The sdk-distribution-56Bo2w isolated npm wheel test is completed. The ZIP recovery of both converters was the same SHA-256 as the stored ZIP. The distribution items, candidate match logs and public scheduled schemes were re-considered and confirmed with the clear head c360385 at the start and end. Next we will consider the API that safely adds the candidate snapshots.

<a id="2026-11-29--60候補識別子の開発基準を採用"></a>
## 2026-11-29 — 6.0 Adopt the development standards of the candidate identificator

In D6-101, Core 6.0.0, Manifest 2.0.0, and public layout with editions were adopted as the development standard for candidates. Fixed 5.4 and the first draft and candidate response table were placed at the beginning of the transition contract. The candidate’s distribution check record and schema were re-covered. Official release and public distribution were not implemented. The following is to determine the operating boundaries of history restoration and projections supported by the candidate.

<a id="2026-11-29--配布目録のgit作業ツリー記録"></a>
## 2026-11-29 — Distribution List of Git Work Tree Records

Git HEAD at the start and end of the distribution execution and work tree status record in the checklist. Git also deals with non-information source distribution and traditional directories. Screenshots test and re-evaluation of the previous results. Comit 6cb0bd7 is isolated distribution verification end code 0. The sdk-distribution-HAt6z5 directory recorded the same HEAD and Clean:true as the beginning and end. Npm wheel, scheme catalogue, candidate match log, and studio reception synthetic input were also re-touched.

<a id="2026-11-29--converterで候補のタイトル変更と証拠再発行"></a>
## 2026-11-29 — Converter changes the title of the candidate and re-publish the evidence.

In both languages, the Converter added a subcommand to change the title of the candidate Manifest and re-publish evidence. The same input was saved in both sources with CLI and the candidate Validator received both output without diagnosis. Confirm that the existing output is end-code 1 with both CLIs and SHA-256 does not change. The CLI return test was also added. In the rebuilt isolated npm wheel (sdk-distribution-WaBZBz), the output specified the new ID of both evidence was re-coded in the candidate Validator and matched with the output identifier of the report. If ID is missing, make sure both CLI returns end code 1 and no output file can be created. The total distribution of the exam is end code 0. npm wheel, draft, candidate and public scheduled schemes, candidate matching logs, and synthetic input for Studio receipt re-connected to the catalogue. The following will comply with the rest conditions of product compliance and the standard range of the candidate version.

<a id="2026-11-29--公開予定スキーマの配布ファイルを台帳化"></a>
## 2026-11-29 — Publish the scheduled scam file.

The transition book listed 10 candidate schemes and 5 schemes licenses derived from a fixed 5.4 and made it possible to review the excess of public scheduled lists. Add a return exam to refuse the missing and extra items in the catalogue. New generations and compilation of 15 schemes, reinsertion of existing distributors, and candidate matching tests have passed the TypeScript pathway. The generator also connects the same bookline and, if there is an excess in the directory, refuses it before creating the output directory. Create and compile the new layout and re-execute the existing return test and end code 0. The URI remains a candidate.

<a id="2026-11-29--公開配置のmanifest履歴参照を照合"></a>
## 2026-11-29 — The Manifest History of Public Provision.

The audit of public scheduled layouts added a reference to the Manifest’s history-migration and common SHA-256 ID definitions. The 15 existing schemes are offline and compiled successfully. He replaced history with the actual migration definition and refused derivative input that updated the length of the directory and the hash. 4 Reference All errors were added to the candidate suitability exam. Replaced to the actual distinction, rejected four cases of catalogue length and SHA-256 updated, the TypeScript route candidate matching test ended code 0. Recruitment and publication of official identification is not implemented.

<a id="2026-11-29--velocity-shaper製品の候補ostfp相互読込"></a>
## 2026-11-29 — Velocity Shaper Candidate for OSTFP Products

The real product proposals obtained by the minimum Windows host applied to the same candidate OSTFP on both SDKs of distributed npm and wheel. Re-download the stored results to each other and confirm the full byte consistency of Score and the maintenance of the VST3 stored state. Both SDKs rejected the old archive ID. The interoperability of third-party DAW and Studio consoles, and Scale Editor's product verification remains.

<a id="2026-11-29--velocity-shaper製品提案の候補ostfp保存"></a>
## 2026-11-29 — The Velocity Shaper product proposal candidate OSTFP saved

The actual proposal from the existing Studio Velocity Shaper found in public IID was confirmed by the isolation npm candidate OSTFP Writer. Changes in the note selected by re-read, not-to-subject notes, stored VST3 status bytes and refused re-edit using the old archive ID. It is the minimum host verification, and the execution verification of third-party DAW and Studio console remains.

<a id="2026-11-29--証拠再発行のsdk保存例"></a>
## 2026-11-29 — SDK recording evidence re-release.

In the distribution npm wheel (sdk-distribution-Y57Hdd), the same candidate OSTFP executed both codes listed in the guide. The output was re-readed with the candidate Validator, not diagnosed in both, and the score confirmed SHA-256 consistency. The sample was presented through the SDK procedure. The following is the product receipt with the Scale Editor building with public IID.

<a id="2026-11-29--証拠再発行の配布検証とstudio製品試験"></a>
## 2026-11-29 — Proof re-release distribution verification and Studio product testing

sdk-distribution-Y57Hdd is isolated npm wheel with candidate Manifest title editing and evidence re-publishing included distribution verification end code 0. The results, schemes, and candidate match logs identified again. The Preview Source of the Studio Head e9f97ca continues to accept until Manifest 1.2.0. Tested the existing Windows product modules at a minimum host individually, Velocity Shaper (SHA-256 04c80d02328bb84c44950a9e40ee3554a4b88beab8b31a49c91ccebd6818ac98) was discovered in public IID and confirmed the editing proposal and the OSTFP re-read. The Scale Editor’s Effects Build (6d3d37cf443736737b150d7c8665e347ba493f10881d389a812a4b08cdf380e8) and the Synth Build (7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6) returned the queryInterface 1 and did not reach the editing test of the product. The existing binary building committee is not confirmed. Studios’ ScaleEditor.cpp was verified and the VST3 was identified to deal with two IIDs in the Studio, and public IIDs were transferred to JUCE. The co-operative guide added the product receipt conditions. The next will be tested again in the product building that offers public contracts.

<a id="2026-11-29--候補manifestのタイトル変更と証拠再発行"></a>
## 2026-11-29 — Changes in the title of the candidate Manifest and re-publishing evidence

Both SDKs have been added to a public API that will re-writ the title of the candidate Manifest and re-publish evidence with the revealed new IDs. Save and re-read in a six-roll package and read Python output with TypeScript. The evidence JSON matched the meaning and the other documents and assets matched the original bit. SHA-256 for the entire ZIP between SDKs is different. TypeScript type test and both source SDK candidate matching test passed. SDK API reference added arguments, output and refusal conditions. After the update, it started the distribution verification by the isolated npm wheel and confirmed the building passes in TypeScript 5.9.3.

<a id="2026-11-29--6役割が共存する候補ostfpの適合"></a>
## 2026-11-29 — 6 Role Coexisting Candidate of the OSTFP Compatibility

All 6 documents, score and binding asset included ZIP. Score Production reference and two evidence objects were solved, and isolated npm wheel input ZIP kept in full byte. Changing only the Manifest title, both SDKs rejected the old evidence, and TypeScript also rejected the editing of the Score title without the re-publishment of the evidence. The corresponding exam, including the local and public scheduled layout of the candidate scheme, is end code 0. The following extends the re-editing and storage verification during the update.

<a id="2026-11-29--候補ostfpの同梱本文と役割の照合"></a>
## 2026-11-29 — The role of the OSTFP candidate.

The text of the Distributed Session, Generation and Reproducibility was replaced with the old edition and draft edition, keeping the candidate Manifest's declaration and confirming its refusal. The role of Reproducibility has also added examples of placing a reasonable Generation text in the candidate scheme. Tested both the original hash and re-calculated hash, the isolated npm wheel diagnostic code matched. The candidate schema exam and differentiation test passed. The following is to verify the dependency and storage limits of the real package that has six roles in common.

<a id="2026-11-29--候補manifestの6役割の版照合"></a>
## 2026-11-29 — 6 Responses to the Manifest.

A series of six roles and editions from the transition book was published in the adaptation draft. In the local layout and public scheduled layout of the candidate scheme, six roles coexisted, three additional roles old editions, draft editions, draft series and repeated refusal were confirmed. Sdk-distribution-gIKAJ3 is isolated npm and wheel specified candidate matching exam is end code 0. Next, we will examine the combination of the old edition and draft version on this text of the additional three roles that are not only the Manifest Declaration but also accompanied.

<a id="2026-11-29--候補単体scoreのinterchange検査"></a>
## 2026-11-29 — Interchange test for individual scores.

Connect TypeScript and Python's candidate single Reader to an existing Interchange test. Reference to the attached resource specified in Fixed 5.4 Interchange 1.0, SHA-256 and parentSource integrity match when loading. No processing to download external assets from single files is added. TypeScript type testing and differentiation testing passed. In both SDKs, three cases matched the candidate scheme were implemented. The reasonable Source was accepted, the missing Resource was SDK.UNRESOLVED_RESOURCE, and the disconnected Digest returned SDK.STALE_ARTIFACT. In the Compatibility Proposal, the declaration that the single Reader complies and the limitations of the real job that the OSTFP complies were clarified. The distribution verification of the isolated npm wheel, including the current implementation, was completed with end code 0. sdk-distribution-gIKAJ3 has re-considered the identity of candidate matching logs, npm, wheel, draft, candidate and publicly scheduled schemes, and Studio test fiction. We added the confirmation point of Interchange to Validator’s diagnosis example. The following is the standard text and uncertain version.

<a id="2026-11-29--候補参照診断の配布試験を追加"></a>
## 2026-11-29 — Add a reference diagnosis distribution test.

To the isolated npm and wheel, the Musical Model’s Clock and Notation’s Span Anker can solve the missing and missing examples with a single Score and OSTFP test case. Combined with the end code and diagnosis JSON with explicit indication and automatic judgment. Test scripts' texture testing, the current draft scheme generation and directory testing, TypeScript 5.9.3 builds passed. It has been confirmed that both npm and wheel isolation Validator have verified the objective case consistency (`artifacts/sdk-distribution-9rMPVv`and After this confirmation, the full verification ends in the default 180 seconds during the subsequent Python CLI test and the verification directory is not generated. The limit is 600 seconds and the full verification is performed again, and the results are reacted after completion.

<a id="2026-11-29--候補musical-modelnotationの参照検査"></a>
## 2026-11-29 — The Musical Model and Notation Test.

Confirmed the reference rules from fixed 5.4 and linked the existing draft reference test to the candidate single score Music Model and Notation, and the candidate OSTFP Notation. The candidate that match the scheme, the time map indicated clock and the event bar anchor of the Span in both SDKs, the non-existing reference was rejected, the established example retained the original byte. Then check the same test with the distribution Validator installed isolation.

<a id="2026-11-29--候補special-tracksの配布validator適合"></a>
## 2026-11-29 — Special Tracks Distribution Validator Compatible

In the isolated npm and wheel Validator, empty Special Tracks and non-existent Vocal referring Chores were tested in single Score and OSTFP. The JSON accepted and rejected in the explicit indication and automatic judgment, and the missing reference returned SDK.UNRESOLVED_RESOURCE. The public scheme with the distribution verification passed,`artifacts/sdk-distribution-DhpVnc/verification.json` We re-connected the distribution and schema catalogue. The following reference is to the dependence of the Musical Model/Notation form of candidacy.

<a id="2026-11-29--継承profileの照合と候補special-tracks参照検査"></a>
## 2026-11-29 — Heritage Profile Compliance and Candidate Special Tracks Reference Test

Fixed 5.4 series 19 and the range of candidate scheme Reader are arranged in the SDK response table. With the single score of the candidates and OSTFP, the existing verification process was applied to the Special Tracks reference testing. Horus, referring to the Vocal on the scheme that is reasonably or not existing, refused both SDKs with SDK.UNRESOLVED_RESOURCE. The following will confirm the same reference refusal in the distributed version of the candidate Validator. The original product is not verified.

<a id="2026-11-29--validator診断の実測例と利用手順"></a>
## 2026-11-29 — Validator diagnosis and validation methods.

The isolation npm and wheel were confirmed that the design Core and PPQ delivered the 0 candidate Core, both of which returned the same JSON as the end code 1. The experimental JSON, the flow of judgment, end code, and step-by-step treatment used for example. The following is to match the response range of the candidate Reader Scheme Validator for each Profile that is inherited from fixed 5.4.

<a id="2026-11-29--単体coreのvalidator版自動判定"></a>
## 2026-11-29 — Automatic Validator Edition of Single Core

to both CLI. `--auto-core` I added it. Core 5.4.0 and 6.0.0 candidates returned the same report when specified in normal input, the unlawful candidate PPQ refused the candidate's diagnosis, and the draft version refused the diagnosis of the identification process. The same case was verified in the source and isolation npm wheel. The following is to prepare the diagnostic sample of CLI for the user-friendly procedure.

<a id="2026-11-29--validator-cliのostfp版自動判定"></a>
## 2026-11-29 — Automatic Validator CLI OSTFP version

NPM and Python Validator. `--auto` I added it. Select fixed 1.4 and candidate 2.0 from Manifest. The error after identification returns the chosen Reader diagnosis. Both sources combined the candidate’s success report and identification in CLI. In isolated npm and wheel, the fixed and candidate success report, the unreported Manifest rejection, the candidate and the old version of the declaration and this text mixed four groups of diagnoses were confirmed.`artifacts/sdk-distribution-kSsmAb/verification.json` The NPM Wheel ID is re-connected. This time, we miss the schema. The following follows the Validator operating procedures and the diagnostic list of candidate releases.

<a id="2026-11-29--候補productionの版不一致と診断を照合"></a>
## 2026-11-29 — Candidate Production version disconnected and diagnosed.

The fixed edition and draft edition of the Production Declaration, the draft edition of the text, and the draft Core reference of the Production have been added four. On the right membership hatch, isolated npm and wheel candidate Reader all returned SDK.INVALID_MANIFEST and confirmed the structure of the local and public scheduled scheme. The candidate's version and diagnosis were added to the corresponding document. The following is to check the combination of CLI version and diagnosis that will be automatically detected in the same way.

<a id="2026-11-29--候補編集の操作別適合範囲を照合"></a>
## 2026-11-29 — Adjust the appropriate range of candidate edit.

The candidate Cor and OSTFP editing were operationally combined, and the target version, range and basis were aggregated into the SDK response table. Isolated npm, wheel, publicly scheduled 15 schemes, candidate match logs identifiers re-connected. Anonymous VST3 verification, limited Visit additional verification and Studio real product residues recorded. The following is to arrange the publication of the candidate Core, Manifest and Production version and diagnosis statements.

<a id="2026-11-29--候補note-splitterの有限performance-plan保持"></a>
## 2026-11-29 — Keep a limited performance plan for Note Splitter

Transfer the sound project with a fixed 5.4 Performance Plan to the candidate OSTFP and compared the pre-division plan, Track Direction, three Visit Comp choices, and the existing Render asset bytes. No-sound clear designations, saved choices, Visit unique choices were retained and candidate score replacing non-existing Direction was refused. In both the source and isolated environments, 13 TypeScript and 11 Python pass. The following is to match the correspondence range of the candidate Score editing and the list of releases.

<a id="2026-11-29--候補note-splitterの配布版相互再読込"></a>
## 2026-11-29 — Recommended version of the Notes Splitter.

The same candidate OSTFP was divided into isolated installed npm and wheel, and confirmed the consistency of Score byte and VST3 status with both directions of re-read. Added examples of use for both languages of the candidate Notes Splitter. A single distribution check, including the public scheduled scheme, was also passed.`artifacts/sdk-distribution-THIOzk/verification.json` The distribution, catalogue and candidate logs are re-identifiered. The performance of the Studio product is not verified. The following is to comply with the Compatibility of the Limited Performance Plan and the Division Reference in the candidate form.

<a id="2026-11-29--候補形式のnote-splitter保存"></a>
## 2026-11-29 — Save the Note Splitter format.

In both SDKs, the candidate Core and the candidate OSTFP have activated the direct Notes Division. Single and package score byte consistency, sound and local plug-in state preservation, confirmed the rejection of the old ZIP ID. The candidate single Score's Harmony Scale retains the original Note reference and adds the ID of the new partition. 13 TypeScript builds and 11 Python builds passed. The following is to re-check the division of candidate formats with the isolated SDK installed.

<a id="2026-11-29--レビュー済み拡張の配布sdk検証"></a>
## 2026-11-29 — Reviewed Extension Distribution SDK Verification

New npm and wheel built off-line and isolated installed, reviewed extension registration, candidate score byte retention, former ZIP and candidate ZIP both rejection of the revised competition included the subject test. There are 13 TypeScript and 11 Python passes. We have added examples of SDK using two ZIPs. The public planning scheme, including a single distribution verification, is also completed.`artifacts/sdk-distribution-UO5h73/verification.json` The npm wheel, candidate log and schema directory were re-covered. The original product is not verified. The following is to verify the note splitter of the candidate's score and its reference retention.

<a id="2026-11-29--所有ホストのレビュー済み拡張を候補へ引き継ぐ"></a>
## 2026-11-29 — All hosts reviewed expansion to the candidate.

Fixed 1.4 and the candidate OSTFP both identifiers matched, verified the original name space and version and then added API to both SDKs to register the reviewed data to the candidate. Candidate score held byte and confirmed the rejection of the former ZIP and candidate ZIP identities each. The next is to be re-checked by the isolated distribution. The original product is not verified.

<a id="2026-11-29--固定54ホスト拡張の移行レビューと原本抽出"></a>
## 2026-11-29 — Fixed 5.4 Host Extension Transition Review and Original Extract

5.4 OSTFP with Studio-type host extension confirmed with both SDKs the rejection of standard transition, the review extract with the target Production Pass, the original byte of the ZIP and document, and the rejection of exceeding the extraction maximum. There are 13 TypeScript and 11 Python. The host has added the procedure to verify dependence. The following will allow the transfer judgment of the owned host with a clear identification of the original document/transition subject to be passed to SDK.

<a id="2026-11-29--ホスト拡張編集の配布検証とsdk使用例"></a>
## 2026-11-29 — Host Extension Editing Distribution Verification and SDK Use Examples

The new npm wheel isolation install confirmed the refusal to register, replace, remove and update with dependent documents of the candidate Production host extension. The publicly scheduled scheme, including a single distribution verification passed,`artifacts/sdk-distribution-e9Ok6D/verification.json` Repeated the list, list and candidate logs. Added example of use for hosts of TypeScript and Python. An example is a code piece that describes the same API as the SDK subject test. The original product is not verified. The following is to arrange the conditions for the transition, including host extension from fixed 5.4, to update the reference without losing the extension.

<a id="2026-11-29--候補productionのホスト拡張を登録削除"></a>
## 2026-11-29 — Register and delete the host extension of the candidate Production

Added and deleted the candidate Production registration to both SDKs. Without host extension, the first registration to Production, repeat refusal, re-download after deletion and score byte retention were verified. The publicly scheduled scheme compliance test also added cases where the update was refused when there were Expression DSP referring to Production. The following is to verify the registration, update, deletion and dependency refusal with isolated distribution.

<a id="2026-11-29--候補productionの既存ホスト拡張を限定更新"></a>
## 2026-11-29 — Restricted updating of the existing host extension of the candidateProduction

Both SDKs were added to APIs that replaced only the data of existing extensions specified in the name space and version. Maintain the score reference and update the Manufacturing Hash in Manifest. Configuration with dependent hash, embedded evidence and saved Audio Model render requires review. The candidate, including asset, confirmed the refusal of the old ZIP ID to match the updates results and the former Score status file. Distribution and Studio products are not verified. The following is to verify the refusal with dependency documents and the new registration or deletion agreement of extension.

<a id="2026-11-29--候補productionのホスト拡張を適合試験に組み込み"></a>
## 2026-11-29 — Incorporate the host expansion of the candidate Production into the appropriate exam

The candidate version returned to a fixed 5.4 scheme structure and recorded in the hereditary book, together with the draft and candidate differential audits. The candidate's matching exam, the name space format test, the Production referring to Expression and DSP's hashing, both SDK's original readings and reverse projection refusal were added. The new npm wheel isolation distribution verification has passed.`artifacts/sdk-distribution-s0IMOn/verification.json` The npm wheel, the candidate match log and publicly scheduled 15 schemes identified again. The original product is not verified. Next we will consider the contract to update the host extension of the candidate package without changing the score reference.

<a id="2026-11-29--候補productionのホスト拡張を読み取り可能に"></a>
## 2026-11-29 — Read the host extension of the candidate Production.

The candidate scheme and both SDK Reader accepted the same production host extension structure as fixed 5.4 and made it possible to get in name space and version. The score change time, in addition to the existing limited storage, reviewed the reference updates and reverse projections of the production. The candidate's original job and the Production members consistent, undetected if the version is different, limited storage refusal confirmed in both SDKs. They created a draft and candidate scheme and confirmed the rejection and acceptance of the same extension draft and candidates in AJV. The following will be the public scheduled scheme and the isolated distribution combined verification.

<a id="2026-11-29--候補productionのホスト拡張制約を再現"></a>
## 2026-11-29 — Re-establish the host extension limit for the candidate Production

The candidate OSTFP included an untransparent Production extension of the Studio type, and the Manifest document hash also added the case updated to both SDKs. The candidate Reader rejected the non-free host extension and confirmed that a fixed 5.4 API could get the original and original pages. TypeScript builds and 13 of them passed, and 11 of them passed by Python. The following is to modify the candidate scheme and Reader simultaneously and define the scope permitted by reading, saving and transfer.

<a id="2026-11-29--候補ostfpのベロシティ編集事前検査"></a>
## 2026-11-29 — The speed of the candidate OSTFP Pre-Editing Test

TypeScript and Python Pre-Test API have added a candidate Reader designation. Production chain candidates returned the same ZIP ID, and the candidates with package metadata confirmed that they requested a review in advance and refused to save it. 13 TypeScript builds and 11 Python builds passed. Distribution and products are not verified. The following is the reading path of the candidate OSTFP’s Production Host Extension.

<a id="2026-11-29--studio-scale-editor向け候補形式の受入条件"></a>
## 2026-11-29 — Request for Studio Scale Editor

The product module’s arbitrary admission test was extended to the candidate OSTFP. Compare the single Core and OSTFP score bytes with the same public VST3 proposal, confirming the rejection of competition confirmation and the complete recovery of Undo. Connected to the isolated npm and anonymous VST3 in the product specified box in the counter case passed both the receipt routes of the old and candidate versions. The product adapter is not confirmed. The following will be the admission exam with a studio-made module and third party host with public IID.

<a id="2026-11-29--匿名vst3提案の候補ostfp受入試験"></a>
## 2026-11-29 — Anonymous VST3 Proposal Candidate OSTFP Admission Exam

Distributed CLI exam, the same Scale proposal obtained from anonymous VST3 was confirmed by both SDK candidate OSTFP reference hosts and added a pathway to verify score byte consistency, competitive refusal, and original consistency after Undo.`artifacts/sdk-distribution-P8Oao1` The isolation of npm and wheel run and confirmed the old OSTFP and candidate OSTFP. CLI, OSTF Tools, and Render transition tests also passed and re-connected the identification information of npm and wheel. During this distribution, we missed the schema test. The Studio’s Section-tools-Windows in Independent Prolive Compatible with Scale Editor (SHA-256 `7d540c80319749317988faf6591df253cfdfe99e0e673e40afbc1d841eb19680`I also confirmed that the public IID’s photo returned Tresult 1. To confirm the editing of the product, it requires a building with a public interface.

<a id="2026-11-29--候補scaleの参照ホストと一括配布検証"></a>
## 2026-11-29 — Candidate Scale Reference Host and Single Distribution Verification

The extended distribution check has been completed.`artifacts/sdk-distribution-JGbywS/verification.json` In isolated SDK CLI, OSTF Tools, draft and candidate schemes have been verified and the results and catalogues identifiers have been re-connected. After that, both SDK’s Scale reference hosts added the candidate OSTFP’s selection, stage and confirmation. The refusal to confirm competition and the restoration of ZIP original by Undo were confirmed in 13 TypeScript and 11 Python source tests. Reference host added after re-distribution verification and Studio products are not verified. The following is to add an OSTFP reference host exam to the distribution verification using anonymous VST3.

<a id="2026-11-29--隔離インストール済みsdkで候補tools編集を検証"></a>
## 2026-11-29 — Isolated installed SDK with candidate Tools Edit Verify

Building new npm and wheel off-line,`artifacts/sdk-distribution-5d7AeK` I installed the isolation. Select the installed SDK to run the OSTF Tools test directly and pass 13 TypeScript and 11 Python. Includes single-scale package travel and single-clip, single-clip, comp output of the candidate Velocity. The single-distribution test exceeded 180 seconds in the CLI project, so the setting is extended and separately re-executed. Studio ScaleEditor.cpp’s screening routes use a dedicated interface and the verification of products, including public adapters, continues.

<a id="2026-11-29--候補coreostfpのscale-editor読み取りと保存"></a>
## 2026-11-29 — Read and save the Scale Editor of Core and OSTFP

I read the host creation code of the candidate Score in both SDKs and saved the same scale proposal to the single Score and the candidate OSTFP. Recalled Score byte consistency, local status preservation, old ZIP ID refusal confirmed. 13 TypeScript builds and target tests, 11 Python tests have passed. Distribution and Studio Scale Editor are not verified. The following is to review the editing path of the candidate in the distributed SDK.

<a id="2026-11-29--候補ostfpのcomp出力ベロシティ保存"></a>
## 2026-11-29 — Candidate OSTFP Comp output velocity Save

Both SDK's Comp output storage API made it possible to deal with the candidate OSTFP. With 5.4 derived ZIP candidates, including Production, saved the velocity of the selected Comp Output Note and confirmed the re-loading value and the rejection of the Note outside the range. 13 TypeScript builds and target tests, 11 Python tests have passed. Distribution and products are not verified. The next project is the reading and storage pathway for the candidate Core and OSTFP’s Scale Editor.

<a id="2026-11-29--候補ostfpの複数clipベロシティ編集を一括保存"></a>
## 2026-11-29 — Save multiple Clip velocity editions for the candidate OSTFP

Both SDKs have a single-save API that allows you to select the candidate Reader. Save two different clips in one candidate ZIP and verify the score editing results, asset history byte retaining, old ZIP identifiers and second old editing pre-values. 13 TypeScript builds and target tests, 11 Python tests have passed. Distribution and Studio products are not verified. The next project will verify the ownership and conservation range in the candidate preservation of the Comp output.
