<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-007.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-007.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-007.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-007.md)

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

[All entries](PROGRESS.md) · 601–700

<a id="2026-11-29--候補production付きostfpの限定ベロシティ保存を検証"></a>
## 2026-11-29 — CandidateProduction with OSTFP limited velocity storage checked

In both SDKs, the 5.4 ZIP with Production was transferred to the candidate and re-downloaded after a single clip's velocity editing. Production confirmed that the modifications in this article were only SHA-256 of Score, and that Manifest's Production Hash, asset and plugin status byte, tool and sound source order, bipass and untemporary policy. There are 13 TypeScript and 11 Python passes. Distribution and Studio products are not verified. The next project is a path to determine the multiple clips of the candidate OSTFP.

<a id="2026-11-29--候補ostfpの限定ベロシティ確定"></a>
## 2026-11-29 — Limited speed of the OSTFP.

Added candidate designations to both SDK's single Clip Save API. The candidate Reader pre- and post-tests the entire ZIP ID. 5.4 Originary candidate ZIP confirmed the rejection of the editing byte, asset and history, and the old package ID. 13 build and target tests of TypeScript and 11 Python tests have passed. Candidate's co-packing with Production, multiple clips, studio real products are not verified. Next, check the dependent hash and tool status in the candidate Production configuration.

<a id="2026-11-29--候補coreのベロシティ編集"></a>
## 2026-11-29 — Core's velocity editing

TypeScript and Python have activated the Chord Section range solution for Core 6.0.0 candidates and the limited velocity storage for single Scores. It ⁇ ined the traditional dependency check and confirmed the refusal to save after byte, re-read, old value and dependency extension. 13 TypeScript objective tests and 11 Python objective tests have passed. The confirmation of the candidate to the OSTFP and the travel on the Studio real products are outside of this verification. The following is to match the preservation contract of the candidate OSTFP and the existing re-binding pathway.

<a id="2026-11-29--限定編集から外れる保存結果の拒否を配布試験に組み込み"></a>
## 2026-11-29 — The limited editing refusal to save the results is included in the distribution test.

Using the package that can be accepted by the candidate Reader, adds to the distribution process that the additional change in the package title and the correctly updated mixer change of the reference hash will be refused by the Studio receipt checker. They were tested in combination with four normal groups and passed the SDK’s schema-based distribution one-stop verification. The result is `artifacts/sdk-distribution-gFDJaD/verification.json` The `studioCandidateFixture.sdkUnexpectedChangesRejected` I recorded it. The original product is not verified. The following project complies with the standard operational response and the actual distribution evidence.

<a id="2026-11-29--studio限定編集のcompanionを再束縛した期待値と照合"></a>
## 2026-11-29 — Studio Limited Editing Company Re-Binding Expectations and Compliance

The receipt checker made the original Production DSP score hash and existing Production reference hash only real members matched expectations, and began to compare with the preserved text.`sdk-distribution-w8D1KM` Three counter files passed. Changed the production mixer value, created a valid candidate ZIP that updated DSP's Production reference and Manifest's full impact hash, and confirmed that the receipt checker would refuse to change the content of Production. Distribution rebuilding and Studio actual products are not verified. The next project combines product receipt records and the latest standards and distribution evidence.

<a id="2026-11-29--studio受入で限定編集以外のmanifest変更を検出"></a>
## 2026-11-29 — Discover Manifest changes other than limited editing in Studio receipt

The Manifest comparison of the receipt checker was extended to all fields, except SHA-256 in the Score and Co-Packed Documents. The candidate Reader will continue to match the real members and SHA-256 .`sdk-distribution-w8D1KM` Only the song name, song name and subtitle and subtitle OSTFP counter file passed. In a separate way, the SDK readable ZIP confirmed that three receipt checks who changed the package title, metadata and external asset declaration individually will refuse. Distribution rebuilding and Studio actual products are not verified. The following work is stored under the same conditions and corresponds to the editing scope and receipt results of the Company.

<a id="2026-11-29--副題のみの受入ケースを含む配布一括試験が通過"></a>
## 2026-11-29 — Examination is passed only by sub-subject receipt case.

We reconstructed both SDKs and isolated them, and conducted the CLI, OSTF Tools, Save Render, Design and Candidate Scheme tests. The single OSTF and OSTFP score identifiers that changed only the subtitles coincided, and the fixed 5.4 original recovery passed. First state, only song name, song name and subtitle and subtitle only four groups are scheduled to be published in the scheme.`artifacts/sdk-distribution-w8D1KM/verification.json` and re-distribution of the results. The original product is not verified. The next project is in line with the official standards remaining for the storage check on the product receipt case.

<a id="2026-11-29--副題だけを変更するstudio受入ケースを追加"></a>
## 2026-11-29 — Add a Studio receipt case to change only subtitles.

The receipt checker was able to check only the subtitles changes and added the fourth counter case to the initial state of the distribution exam, song name editing, song name and subtitles editing. The existing NPM `sdk-distribution-R0ct2a` In single OSTF and OSTFP edited, the score's full byte identifiers consistent, retained the name of the curve, fixed 5.4 ZIP recovery confirmed. We also confirmed the public scheduled scheme testing for only subtitles to counter files and we will refuse if the song name is not changed in the case of the song name only. Re-execution of the single distribution test and Studio real product test have not been carried out. The next project is the reconstruction of the distribution record including the fourth case and the acceptance conditions.

<a id="2026-11-29--studio受入チェッカーに指定ビルドの識別子を追加"></a>
## 2026-11-29 — Add the designated building ID to the Studio receipt checker.

`--product-build` Add and save the file if you are passing through the file name, SHA-256 byte length. `declaredProductBuild` I tried to record it.`sdk-distribution-R0ct2a` In the single package counter file, the npm archive was delivered as a sub-identification file and confirmed the consistency to the length requested by a separate command SHA-256 . It also confirmed the compatibility of existing commands and the rejection of duplicate flag. The actual functioning of the Studio product is not verified. The following process will match whether the files and execution records obtained in the product building can be verified under the same receipt conditions.

<a id="2026-11-29--共通保存処理を組み込んだ配布版の一括検証が通過"></a>
## 2026-11-29 — Combined storage processing, the distribution version has passed a complete verification.

We rebuilt the npm and wheel, including the typecrypt version that shared the storage processing. In the isolated installed version of the Converter and host storage examples, the asset was retained, the old input ID was rejected, and the non-script to the existing output was confirmed. Projects and candidate schemes, Audio Model, OSTF Tools, and Studio Admission Control Examinations have also passed a single-screening verification and distributed record. `artifacts/sdk-distribution-R0ct2a/verification.json`and The record items of the Studio product test were added to the co-ordinate guide. The verification on the real Studio product that responded to the candidate has not been carried out. The following project complies with the form to save the product receipt results and the candidate matching record.

<a id="2026-11-29--ローカル素材を保持するホスト編集保存例を追加"></a>
## 2026-11-29 — Add host editing and storing examples to keep local asset

`examples/sdk/edit_candidate_subtitle_with_local_asset.mjs` It added SHA-256 input, subtitles editing, re-solving the target core asset, and save and re-download to different files. Use the same new output processing as TypeScript Converter to create output from a temporary file that has completed the writing. In both the existing isolation npm and the work tree, the asset identifiers have been retained, the old archive identifiers have been rejected, and the non-script to the existing output has been verified. The existing CLI test, including the isolation wheel, has passed. Distribution rebuilding after the Helper move and Studio real products are not verified. The next project is the re-execution of new distribution results and the connection to the product receipt.

<a id="2026-11-29--ローカル素材に束縛したcoreリソースの対照試験"></a>
## 2026-11-29 — Local asset linked core resource counter test

They created two OSTFP candidates with the same score, adding only one Manifest asset declaration, binding and hashed note asset.`sdk-distribution-5ZVhFF` In both isolated npm wheel CLI, the linked inventory unlinked list becomes empty, confirming that subtitles editing and 5.4 projections are successful. After the projection, asset declaration, binding and solved full work agreed with entry. The non-binding side also reaffirmed the refusal and updated the operational response table. The real product and distribution reconstruction were not carried out. The next project will match this counter case with the host's reading and storage procedure.

<a id="2026-11-29--未束縛coreリソースに対する操作別対応を検証"></a>
## 2026-11-29 — Verify the operational response to unbinded core resources.

`sdk-distribution-5ZVhFF` In the isolated npm wheel, the candidate OSTFP’s inventory, subtitles editing and 5.4 projections, including unbinded note asset, were verified. After the limited subtitles editing, the same unbinded ID was displayed in the host's inventory. 5.4 Projects `SDK.UNRESOLVED_RESOURCE` They did not return and did not create output. The original was kept in full work. We added a separate table of operations to the Studio Cooperation Guide, including the external asset and the necessary asset response. The real product and distribution of the studio is not rebuilt. The next project is the counter case that clarifies the binding of local asset and the conformity of the product receipt conditions.

<a id="2026-11-29--ホスト例で未束縛リソースを外部素材と区別"></a>
## 2026-11-29 — Distinguish unlimited resources from external assets in the host example

The candidate OSTFP’s inventory example added a list of documents pass, type ID, and pass for unbinded resources, as well as the required non-transparency documents. fixed. `sdk-distribution-5ZVhFF` In both Validator, it was confirmed that the unbinded note asset declared to Score appeared in the host display and was distinguished from the external asset list. Asset-free routes, unresolved external assets of warning treatment, and the refusal to download for mandatory external assets were also confirmed in the distribution CLI test. Distribution reconstruction and Studio real product testing have not been carried out. The following project combines the operating different response conditions using the same inventory with coordinated documents.

<a id="2026-11-29--外部素材を選択時のostfpに照合するホスト例を追加"></a>
## 2026-11-29 — Add host examples matching the OSTFP when selecting an external asset

`examples/sdk/check_host_external_asset.mjs` I added it. Following the SHA-256 archive at the time of choice, the host read with a maximum limit the byte of the local asset prepared after approval. Both candidates and fixed 5.4 confirmed the archive asset ID and declaration hash. The candidate's identity will be submitted to 5.4 after the project. `SDK.STALE_ARTIFACT` and refused it. In the first test, the isolation wheel was not able to read from the sandbox, so it was re-tested with readable execution,`sdk-distribution-5ZVhFF` Both SDKs and publicly scheduled schemes passed the candidate suitability exam. The real product and distribution of the studio is not rebuilt. The following project complies with the use of the verified asset and the product receipt conditions.

<a id="2026-11-29--外部素材照合を候補固定54の隔離配布版で検証"></a>
## 2026-11-29 — External asset is validated with a fixed 5.4 isolated distribution version.

The candidate with the same declaration OSTFP and the fixed 5.4 OSTFP projected from there, host input byte match tested in both SDKs. There was no hash, hash disconnected, exceeding the upper limit, checked different asset IDs and confirmed that the returned byte would be retained even if the original input buffer was changed. Verified the identificator for each archive, 5.4 output SHA-256 coincided with both SDKs. Examination is completed and the record is distributed. `artifacts/sdk-distribution-5ZVhFF/verification.json`and The original product is not verified. The next project is the condition of the host transferring the acts obtained to operation and the limitation of the stored bond.

<a id="2026-11-29--ホストが供給した外部素材のバイトを両sdkで照合"></a>
## 2026-11-29 — Both external assets provided by the host are combined with SDK.

TypeScript and Python added an API that match the external asset ID of the tested OSTFP and the byte provided by hosts. If there is a declaration of SHA-256 requires consensus, and if not, returns the result without the identification of the job and the declaration hash. There is no change in the acquisition or preservation. In the TypeScript Building and both SDK candidate matching test, it confirmed consistency, incoherence, exceeding top limit, local asset ID rejection and unresolved lists. The upper limit, which was mistakenly used in the Python test, was corrected and re-tested to the keyword designation. Distribution reconstruction and Studio real product testing have not been carried out. The next project will match the same API with the isolated distribution version and fixed 5.4.

<a id="2026-11-29--警告指定の外部素材を候補から54へ投影"></a>
## 2026-11-29 — Advertising designated external asset from the candidate to 5.4.

As fixed Manifest 1.4 can express the external asset of warning, both SDKs have been updated to keep the warning declaration assigned through the download test, limited to the projections from candidates. The lack of mandatory assets and other projections blocking conditions continue to apply. The first building of TypeScript detected the repeat of the variable names, and a single distribution verification passed after the correction. In both distribution Converter declaration and unresolved ID retained, 5.4 output with subtitles, the refusal of the required asset was confirmed. The distribution record. `artifacts/sdk-distribution-Dp5Dnr/verification.json`and The original product is not verified. The next project will meet the co-operative boundaries of hosts that are responsible for the approval and resolution of external assets.

<a id="2026-11-29--未解決の外部素材を含む候補の操作別対応を照合"></a>
## 2026-11-29 — The candidate’s operational response, including unresolved external assets, is

`sdk-distribution-pzs1th` In both distribution Converter, the warning assigned external asset was unresolved but the candidate subtitles editing was successful and confirmed to keep the original declaration and unresolved ID. 5.4 Projects `unresolved-external-asset` and refuse it. The points that were supposed to be successful in the first test were modified in light of the clear projection conditions of implementation. The lack of asset is both operations. `SDK.UNRESOLVED_RESOURCE` They refuse and do not save. Distribution reconstruction and Studio real product testing have not been carried out. The next project will verify the projection policy and compatibility of candidates with external assets.

<a id="2026-11-29--外部ホストで未解決の外部素材を区別"></a>
## 2026-11-29 — Distinguish unresolved external assets with external hosts

`sdk-distribution-pzs1th` The isolation of both npm and wheel Validator confirmed the absence of the candidate OSTFP external asset. The warning indication shows an unresolved ID, and the existing local bonds and transit sources have not changed. It is necessary to designate. `SDK.UNRESOLVED_RESOURCE` After returning, the inventory did not come out. Added both cases to the CLI test and updated the Studio Cooperative Guide. Distribution reconstruction and Studio real product testing have not been carried out. The following project will match the host's operational response and the candidate and fixed version of each verification record.

<a id="2026-11-29--外部ホスト向け候補インベントリ例を両validatorで検証"></a>
## 2026-11-29 — Verify the candidate inventory for external hosts with both Validator

In the external host example, the archive ID was added to the Score’s Pass-Version SHA-256 as well.`sdk-distribution-pzs1th` The isolation of both npm and wheel Validator showed the candidate OSTFP asset bonds and transit sources and confirmed that if the old version was specified, the diagnosis will be returned. The start command that does not return JSON has also been tested independently. Distribution reconstruction and Studio real product testing have not been carried out. The following project will match the host display if the candidate’s external asset is unresolved and the operating different response range.

<a id="2026-11-29--sectionchord参照を含むostfpのnote分割を配布版で検証"></a>
## 2026-11-29 — Verify OSTFP’s Notes Division in Distributed Version, Including Section-Chord Reference

Fixed 5.4 compatible OSTFPs, including core extension that refer to the unchanged Note Section Chord at the same time, were divided and re-readed in rebuilt isolated npm wheel. The full bit of Score, including the extension, the updated Manifest’s Score Production Hash, and the asset solved by Production. They also passed the distribution single-scale exam, including the candidate schema and the studio admission counter-exam. The distribution record. `artifacts/sdk-distribution-pzs1th/verification.json`and The original product is not verified. The next project will match the response table for external hosts and the residual conditions of the actual product.

<a id="2026-11-29--変更対象外のsectionchordを参照する拡張の保持"></a>
## 2026-11-29 — Keep the extension to refer to Section Chord outside of the change subject.

In the limited note editing of both SDKs, the dependence audit unintentionally solved Section and Chord were treated as non-changed. In the Velocity Shaper’s shared example, he retained both different extensions and target objects and refused to depend on not existing Section or modified Note Clip Track. 13 builds of TypeScript and OSTF Tools tests and 11 Python tests have passed. Distribution reconstruction and Studio real product testing have not been carried out. The following work is confirmed in the distribution version and in accordance with the same dependence conditions within the package.

<a id="2026-11-29--track依存のcore拡張を維持する限定編集を検証"></a>
## 2026-11-29 — Track-dependent limited editing to maintain core extension

The fixed 5.4 core route extension has been tested with the reference type and the candidate’s subtitles editing with current valid extension that depends only on the existing Track. TypeScript and Python both matched the score in OSTFP and ⁇ ined the full byte of Track content and extensions. The ZIP SHA-256 produced by both SDKs was also consistent. In combination with the edit refusal of the extension that depends on the whole document, it was re-confirmed by isolated npm wheel and a scheme-based distribution single test passed. The distribution record. `artifacts/sdk-distribution-q76YK5/verification.json`and The verification on the Studio product is not performed. The following project complies with this limited editing and the response range of editing that changes the reference subject itself.

<a id="2026-11-29--現在有効な文書依存core拡張を持つ候補の編集を保留"></a>
## 2026-11-29 — Currently valid document depending on the core extension of the candidate to edit.

The candidate's single OSTF and OSTFP song name and subtitles editing was updated in both SDKs. If there is a core extension that depends on the entire current document, refuse to change the value and retain the original byte with the same value re-indications. Fixed 5.4 core extension shape was ⁇ ined. In the TypeScript Building and both SDK candidate matching test, we refused to change subtitles in both formats, including the scheme-friendly document dependency extension, and confirmed that the candidate ZIP's song name re-ign will return the original. The dependency. `none` The extension and asset retention test also passed. The next project is the refusal in the isolated distribution version and the treatment of object dependency. Distribution reconstruction and Studio real product testing have not been carried out.

<a id="2026-11-29--未知core拡張と未束縛素材の同時保持を照合"></a>
## 2026-11-29 — Unknown core extension and unbinded asset simultaneous maintenance.

Depending on the same exam entry of the candidate OSTFP. `none` The unknown core extension and declared unbinded binary asset combined. In the TypeScript and Python candidate matching test, even after song name editing and fixed 5.4 projections, the extension and asset byts, including the index label and the Unicode scape, were retained, and both SDK’s projection ZIP identifiers matched. The refusal of ZIP members was confirmed again. This test used source SDK, distribution reconstruction and Studio real product testing were not carried out. The next project combines the dependency range of unknown expansion and the treatment of limited editing times.

<a id="2026-11-29--同一メタデータの再指定を再構築した配布cliで検証"></a>
## 2026-11-29 — Re-construction of the same metadata re-indications with distributed CLI verification

Isolated npm wheel's Converter re-indicated the song name and subtitles saved to the candidate OSTFP. The full byte consistency with the former ZIP, the same I/O ID, the empty re-binding list, the non-up to the existing output, and the removal refusal if there is no subtitles. Proposal and candidate scheme and receipt counter-exam included distributed one-stop exam passed,`artifacts/sdk-distribution-aNw5T4/verification.json` The results and matching logs were re-connected. The original product is not verified. The next project will meet the remaining formal rules and the differences between the candidate implementation.

<a id="2026-11-29--候補ostfpの曲名副題に同じ値を指定した場合の保持"></a>
## 2026-11-29 — Keep the same value to the song name and subtitles of the candidate OSTFP.

The individual candidate returns the original when the same value is specified, while the candidate OSTFP returns the error to re-publish the proof of the draft. With the TypeScript and Python candidate OSTFP API, the test successfully made it possible to return the original ZIP and the empty re-binding. Removing the non-existent subtitles is the same as one. `SDK.UNSUPPORTED_FORMAT` became . TypeScript Build and both SDK candidate scheme matching tests passed, and the full bit was confirmed in the re-indication of song names and subtitles. The reconstruction of the isolated distribution version and Studio real product testing have not been carried out. The next project is re-indicated in the new distribution CLI, output identifier, non-signed matching.

<a id="2026-11-29--保存済みrender付き候補の副題編集拒否を検証"></a>
## 2026-11-29 — Saveed Render with Subtitles of the candidate Edit Rejection Verification

No inserted evidence and re-published Audio Model Render candidates,`sdk-distribution-LltG2w` The isolation of npm and wheel both converters tested subtitles editing. Both of them are requesting a separate review of the Render. `SDK.UNSUPPORTED_FORMAT` Returned, not produced output and ⁇ ined the candidate's full job and the verification results of the existing Render. The audio model subject source test passed one. In this project, the rebuilding of distribution and Studio product testing were not carried out. The next project will match the range of candidate response and the differences between the standards and implementation remaining in the official version.

<a id="2026-11-29--候補ostfpの副題編集に依存文書の拒否試験を追加"></a>
## 2026-11-29 — Added the Dependency Document Refusal Exam to the Subtitles Editing of the Candidate OSTFP

`sdk-distribution-LltG2w` The isolated npm wheel tested the candidate with the embedded Generation proof and the prepared Distributed Session candidate. Both converters change the subtitle. `SDK.UNSUPPORTED_FORMAT` I refused, not created output files and confirmed to maintain the full byte of the input. I have listed the conditions for the API reference. The rejection of subtitles editing of the candidate with only the Audio Model Render is independently tested in the following project. The test of the product is not performed.

<a id="2026-11-29--副題編集後の54投影を両配布cliで照合"></a>
## 2026-11-29 — 5.4 Projects after subtitle editing in both distribution CLI

`sdk-distribution-LltG2w` The isolation of the npm wheel used to add, replace and remove the subtitles of fixed Portable DSP case 04 in each stage, both single OSTF and OSTFP were projected to fixed 5.4. In a combination of SDK editing stages on the 6th Street, it was confirmed that the post-projection score is fully matching by byte on both routes and that the specified subtitles or removal of them will be reflected. Updated the response table. The reconstruction of the distribution and the testing of Studio real products were not carried out in this project. The next project will match the remaining response range of candidate operations and the distribution appropriate case.

<a id="2026-11-29--スキーマ付き配布一括試験の再実行が通過"></a>
## 2026-11-29 — The scam and the distribution of the exam will be re-examined.

The 600-second final test is completed. Audio Model and both Converter candidate Render transfer and play verification, isolated npm wheel CLI and editing exam, design and candidate scheme matching exam, public layout 15 schemes, and Studio receipt counter-file 15 passed. `artifacts/sdk-distribution-LltG2w/verification.json` The results and candidates matched the log. The studio committee. `d37a1d1` The preview is accepted until Manifest 1.2.0 so the candidate 2.0.0 travel by product is not verified. The next project is the final public scheduled version and the corresponding range of matching, and the acceptance test in the corresponding product building.

<a id="2026-11-29--audio-model試験を単独で再検証"></a>
## 2026-11-29 — Repeat the Audio Model Examination.

The audio model source test referring to the isolated npm wheel was conducted again on its own and one passed in Node 24.19.0. The total time was 222 seconds, and the previous subprocess maximum exceeded 180 seconds. Distributing Tools. `OSTF_DISTRIBUTION_TIMEOUT_MS` Added and showed the commands and output obtained at time-out. We rebounded a single distribution test with schema in a maximum of 600 seconds. Confirmation of the distribution record and confirmation of the Studio actual product are traced separately.

The 2026-11-29 distribution single-scale test passed the TypeScript Build and CLI editing test for both installed versions, and the subprocess of the Audio Model source test was timed out in 180 seconds. The admission case in public placement is completed by the following independent examinations. The single-exam is performed after re-examing the Audio Model exam individually.

<a id="2026-11-29--studio受入対照ファイルを公開予定スキーマで照合"></a>
## 2026-11-29 — Studio receipt control files are scheduled to be published in the scheme.

The scheme-based distribution test added a process to test the initial state of the Portable DSP receipt case, after song name editing and after subtitles editing three groups in public scheduled scheme. The existing `sdk-distribution-YUimYG` Using the isolation of npm and public layout, a total of 15 Manifest Score Production DSPs within single Core and OSTFP passed. As the first subject list included any additional documents, after the candidate Reader examination, the subject to the public scheme was limited to active documents. Storage and re-read by Studio products are not verified. The next project will re-execute the distribution process after the amendment and verify the production of the verification records and the re-consumption of the results.

<a id="2026-11-28--公開予定スキーマの文書間参照を照合"></a>
## 2026-11-28 — The publication of the schema documents.

Manifest, Production, Expression, Portable DSP, Prepared Distributed Session, Package Evidence’s specified references and Production’s Score version designations were incorporated into the public layout verifier. The compilation of the 15 schemes of existing distribution and the re-consumption of the distribution results passed. After updating the catalogue, the case replaced the Subject of Expression’s Score and Package Evidence with another valid definition, and the case rejected the Product’s Score to the draft version. SDK rebuilding, public URL distribution, and Studio real product verification have not been carried out. The next project will use the produced candidate package and publicly scheduled scheme to match the proof of conformity in the range of response.

<a id="2026-11-28--公開予定スキーマのcompanion版結合を台帳に照合"></a>
## 2026-11-28 — Publication of the Companion version of the schema.

Public layout verifier, active 6 roles Manifest description and this text scheme family version, and any additional document `required: false` I made it to be transferred into the contract book. The compilation of the 15 schemes of existing distribution and the revision of the results passed. The old version of Production, the old family of the Distributed Session, the draft version of Package Evidence, the old version of Manifest’s permission, and five cases of removal of the mandatory limitation of the additional documents refused to update the catalogue. SDK's rebuilding and Studio's actual product verification have not been carried out. The next project is the linking rules and candidate matching cases that fix the reference version between the public scheduled schemes.

<a id="2026-11-28--公開予定スキーマの名前空間と版結合を台帳に照合"></a>
## 2026-11-28 — The name space and version link to the public scheme.

The public layout verifier made it possible to match the name space of the catalogue and the version of the Core, Manifest, Score descriptions to the transition contract book. The existing `sdk-distribution-YUimYG` In public layout, 15 schemes were offline compiled and distributed outcomes, including npm wheel, were reassembled. We confirmed that the name space was changed and refused to change the Score version in Core or Manifest to update the catalogue length SHA-256 case. This time, SDK console and public layout reproduction and studio real products verification have not been carried out. The next project will verify the matching of the publication of the Companion version and the role-family version of the Manifest.

<a id="2026-11-28--studio受入チェッカーで副題編集済み対照ファイルを検証"></a>
## 2026-11-28 — Studio receipt checkers edit subtitles and verify counter files.

Acceptance to the checker. `--subtitle` I added it. The distributed version of npm Converter edited the song name and subtitles with a single OSTF and OSTFP, confirming the consistency of the full byte identificator of both Scores, the retention of asset history, and the full byte recovery of fixed 5.4 ZIP. If you specified the expectations for the subtitles to a file that has not changed the subtitles, we refused. The isolated npm and wheel CLI, the draft and candidate scheme, the public scheduled layout verification passed, and the result and log identifier were also re-connected. The distribution record. `artifacts/sdk-distribution-YUimYG/verification.json`and The storage and re-read of the Studio product is not performed. The next project will review the version link of the candidate standard text and the publication scheduled scheme, and the same receipt case will be carried out at the time the corresponding Studio product building is ready.

<a id="2026-11-28--単体候補ostfの副題編集を両converterに追加"></a>
## 2026-11-28 — Add one-candidate OSTF subtitle editing to both Converter

`set-candidate-core-subtitle` and `remove-candidate-core-subtitle` I/O identifier is returned in JSON. TypeScript 5.9.3 build and isolated npm and wheel version CLI test passed. After adding, replacing and deleting Unicode subtitles, the single output and the candidate OSTFP score were fully matched by byte, the JSON ID was matched by real byte, and the existing output was not changed. CLI has updated the use examples and candidate standards consistency conditions. The distribution record. `artifacts/sdk-distribution-rMUp3N/verification.json`and The next task is to pass the counter file edited by subtitles to the Studio receipt checker with a scheme-based distribution verification. Distribution verification with schema and storage and re-read of Studio real products are not carried out this time.

<a id="2026-11-28--単体候補ostfの副題編集を両sdkに追加"></a>
## 2026-11-28 — Add a subtitle editing of the single candidate OSTF to both SDKs

The full bit ID of the entrance was combined to allow the subtitles of the single candidate OSTF to be added, replaced and deleted. The candidate for a fixed DSP case confirmed that the single score and the candidate OSTFP score after each change were fully byte-equivalent in both TypeScript and Python. TypeScript build and candidate scheme matching exam passed. The next project is a single subtitle Converter response and distribution verification. The original product is not verified.

<a id="2026-11-28--候補ostfpの副題編集を配布converterで検証"></a>
## 2026-11-28 — Candidate OSTFP subtitles editing distributed by Converter verified

Add, replace and delete subtitles to both Converter. In the isolated npm version and wheel version, we compared the three-stage output of Unicode subtitles with SDK, confirming the complete byte of ZIP, input and output identifier, re-binding binding, and non-signature of existing output. The distribution record. `artifacts/sdk-distribution-lNqn8y/verification.json`and In this project, the schema-based distribution test and Studio real products were not carried out. The next project will combine the subtitles editing of the single candidate OSTF and the storytelling of the host.

<a id="2026-11-28--候補ostfpのscore副題編集を両sdkで公開"></a>
## 2026-11-28 — Posts Tagged ‘Score Subtitles’ for OSTFP in both SDKs

The existing limited metadata editing has also been published in the subtitles of the candidate version, and added, replaced and clear removal has been implemented. Fixed Portable DSP candidates set Unicode subtitles to replace and delete, and confirm the preservation of the original ZIPs that have been recovered. The SHA-256 of the ZIP candidate in each stage matched both SDKs and passed the TypeScript Building and the candidate matching test. The next process will verify operations from both Converter and isolated distribution versions. The original product is not verified.

<a id="2026-11-28--候補インベントリの外部ホスト用サンプルを追加"></a>
## 2026-11-28 — Add sample for the candidate inventory external hosts

We created a sample from CLI to obtain the candidate OSTFP version and transition source. Using QhDtjN's isolated npm wheel and a fixed Portable DSP candidate, the identificator, binding number and history output were matched. Fixed 5.4 entries were not returned to the list and ⁇  not candidates. The next project is the real file returned by the product host and the range of response of the standard candidate. The entire delivery procedure with the scheme and the Studio actual products are not verified.

<a id="2026-11-28--候補ホストインベントリをvalidator-cliから取得"></a>
## 2026-11-28 — Get the candidate host inventory from Validator CLI

`--candidate-inventory` Added it to both CLIs, making it possible to obtain documents, assets, binding and history from successful answers. The list of candidates in the isolated npm wheel matched the SDK and confirmed that if you erroneously specified 5.4, the list will not be returned. The regular candidates responded as usual. The distribution record. `artifacts/sdk-distribution-QhDtjN/verification.json`and The next project is the use of external hosts and the standard subject range and studio real products.

<a id="2026-11-28--ホスト用インベントリに候補ostfpの履歴を公開"></a>
## 2026-11-28 — The host inventory will publish the history of the OSTFP candidate.

Added history ID and entries identification information to TypeScript and Python host inventory. Even the candidate who has false version of the ZIP package can obtain a declaration of the history that has been checked by the outside, and refuses the failure of the version of the entity in the restoration. The candidate test, including both SDK history inventory consistency and public layout scheme, confirmed TypeScript build. The next project is the verification of external coordination using host inventory. This new API’s isolated distribution and Studio real products are not verified.

<a id="2026-11-28--候補ostfpの適合証拠とstudio受入を対応付け"></a>
## 2026-11-28 — Support the candidate's OSTFP compliance proof and Studio receipt.

The candidate 2.0.0 summarized the necessary evidence for the structure, document integrity, asset, history, public planning and Studio real products into compulsory documents. Connected from the distribution policy to the latest At6Sw9 record and re-connected the distribution results, matching logs, receipt data, and public layouts. The SDK’s conformity test has not been performed again in this project. The following project is the remaining standard reference confirmation and implementation record on the corresponding product. The original product is not verified.

<a id="2026-11-28--studio受入チェッカーのsdkによる対照試験を配布工程へ組み込み"></a>
## 2026-11-28 — Integrate the SDK of the Studio Reception Checker's counter test into the distribution process.

In the isolated npm Converter, the candidate edited the single OSTF and OSTFP song names, so that both were passed to the receiving checker. Compare the edited Score IDs in the single and package, matching the original 5.4 ZIP recovery results with the expected value. The result of the SDK test. `studioCandidateFixture.sdkControlChecks` to record it. The isolated npm and wheel distribution verification and re-connection of results passed, and the counter test was successful. The distribution record. `artifacts/sdk-distribution-At6Sw9/verification.json`and The next project is to match the candidate OSTF and OSTFP that the product has saved under the same conditions and to determine the remaining items in this article of the candidate standard. The real travel of the Studio product is not verified.

<a id="2026-11-28--studioの候補受入データに54復元期待値を記録"></a>
## 2026-11-28 — Studio's candidate receipt data recorded 5.4 recovery expectations

Recovered the original 5.4 ZIP at the time of receipt data generation, making it possible to compare input and full byte. The expectations to be generated record history ID and identificator, and in re-consideration of the results match the history description and fixed 5.4 original book. Recovered receipt data in fjyrL5's isolated npm version and successfully matched. Despite the updating of the expected value hash of the distribution record, the change in the expected value of restoration was refused. The entire process of distribution and the Studio actual products were not implemented. The next project is to determine the adoption of the product I/O and the scope of candidacy.

<a id="2026-11-28--studio受入の移行元を固定54の原典台帳と照合"></a>
## 2026-11-28 — Studio receipt transition source fixed 5.4 with the original bookbook.

The previous ZIP, which was ⁇ ined in the editing of the candidate OSTFP, has been updated to match the fixed SHA-256 byte long in Portable DSP case 04. I accepted the expected sample in fjyrL5's isolated npm version and refused to enter both the candidate and after re-save another valid 5.4 ZIP stored and updated identification information. Studio Tree is 7e1dbd8 and the actual product candidacy has not been verified. The following project is to meet the same receipt conditions as the files produced by the corresponding product, and to establish the candidate rules in this article.

<a id="2026-11-28--候補適合試験ログを配布記録へ追加"></a>
## 2026-11-28 — Add the appropriate test log to the distribution record.

Distribution verification with schema, the candidate schema and SDK exam output. `candidate-conformance.log` It was kept and included in the distribution record. The isolation npm wheel’s schema-based distribution verification and re-connection of the results have passed. I refused the case that changed the log to the same length. The distribution record. `artifacts/sdk-distribution-fjyrL5/verification.json`and The results of the Studio product are outside of this log. The following project is to verify the scope of compliance with the standard and product receipt.

<a id="2026-11-28--候補ostfpの履歴idとパスの衝突を照合"></a>
## 2026-11-28 — Candidate OSTFP's history ID and pass conflict.

Another history pass active score reservation member has been verified by NMApJR’s isolated npm wheel, and the history ID repeat between different passes. In the form permitted by the candidate and public layout scheme, both Reader refused four cases. The following project will be confirmed before the publication of the candidate, and the correspondence of history, documents and assets and the receipt of products will be arranged. The original product is not verified.

<a id="2026-11-28--候補zipの履歴メンバー識別子の不一致を検証"></a>
## 2026-11-28 — Verify the failure of ZIP member identities

While the Manifest shapes match, SHA-256 of history members, the job leader and the transitioner ID each created three different candidates. NMApJR's isolated npm wheel rejected all cases before it went on to clear recovery. The candidate suitability exam, including the candidate scheme and public layout, passed. The original product is not verified. The next project will re-confirm whether the editing and storage of candidates with a transition history can be verified in the Studio, and independently fill the applicant’s suitability range.

<a id="2026-11-28--候補履歴zipの外側読取と内側復元の検査を照合"></a>
## 2026-11-28 — External reading of ZIP and internal recovery tests.

History members announced 1.4.0 and the entity created 2.0.0 candidate OSTFP. NMApJR's isolated npm wheel retained the history byte in the external candidate reading and returned SDK.INVALID_MANIFEST at the time of clear recovery. 5.4 The current status of the project has ⁇  the subject history ID and the history member has not exhibited it. The candidate matching examination was re-examined. The next project will arrange the I/O of the actual product to the historical candidate and the remaining standard reference conditions. The original product is not verified.

<a id="2026-11-28--公開配置の対応表を作成し配布検証を再実行"></a>
## 2026-11-28 — Create a public layout response table and re-execute the distribution verification.

Showed a series of standard boxes or fixed 5.4 that match the 15 schemes of public layout. We created a isolated npm wheel from the current source and verified the travel sample, the differences in heritage six schemes, the public layout reference, both SDK's draft and candidate matching exam. The reserve of the results has also passed. The distribution record. `artifacts/sdk-distribution-NMApJR/verification.json`and The following project is the establishment of the version association and reference rules that remain in this article and the receipt of products in the Studio-supported building. Public URL distribution and Studio real products are not verified.

<a id="2026-11-28--公開配置の参照先定義をオフラインで照合"></a>
## 2026-11-28 — The definition of public layout is defined offline.

In the public layout directory verification, we made it possible to check up to the JSON Pointer reference scheme. VYLXzy's public layout 15 schemes compiled and distributed results re-considered. Even updating the directory, the defective definition in the same file and the defective definition in the fixed 5.4 dependent file were refused. All the distribution procedures and Studio actual products have not been verified again. The next project will set up the standard documents and public schemes, and re-execute the distribution procedure.

<a id="2026-11-28--公開配置の継承スキーマとライセンスを原典照合"></a>
## 2026-11-28 — Public layout inheritance schema and license original.

The verification of public layout was also linked to the fixed 5.4 original book. VYLXzy compiled the 15 candidate schemes and confirmed the re-consumption of the distribution results. He refused two cases against the inheritance scheme and license, which changed the content and layout directory while keeping the job manager. The SDK all distribution processes are not implemented again. The next project will verify the compliance of the dependent fixed schemes and candidate standards and follow the product receipt conditions for Studio.

<a id="2026-11-28--productionと関連3スキーマの継承差分を台帳化"></a>
## 2026-11-28 — Production and related 3 schemes' inheritance.

Production, Audio Model, Expression and Portable DSP listed the structural limitations of version identification, reference, and testing from fixed 5.4 in JSON Pointer. The proposal and the six objects of the candidates were matched, and the candidate exam passed both source SDK and public layout scheme. Additional 4 schemes of unannunciated additional property limit changes were rejected. The next project will verify the identity and dependency of the accompanying scheme with hereditary version. All the distribution procedures and Studio actual products are not verified.

<a id="2026-11-28--候補coreとmanifestの54継承差分を検証"></a>
## 2026-11-28 — The 5.4 inheritance difference between Core and Manifest.

The JSON Pointer comparison processing used in the draft was also applied to candidate schemes. The fixed 5.4 original ID and bookmark matched and confirmed that there was no undeclared difference in candidate Core and Manifest. The test data that changed the PPQ top limit of the candidate Core was rejected by reporting the indicator concerned. Both sources SDK and public layout scheme candidate exam passed. The entire distribution verification after this change and the Studio actual products are not verified. The next project will match the successive differences of Production, Expression and DSP in the same way.

<a id="2026-11-28--studio受入試験で移行元zipの復元を照合"></a>
## 2026-11-28 — The study admission test to recover the ZIP.

The candidate for the OSTFP checker to test Score's song name editing, added the conservation of the transitional reference and the original 5.4 ZIP full byte recovery. VYLXzy's isolated npm version accepted SDK output and rejected the candidate except the Manifest's transitional reference, leaving history files. Studio Tree is 7e1dbd8, and the product travel that responds to the candidate OSTFP has not been verified. The next project is to arrange the entrance collection after product response and the applicant's suitability conditions for the inheritance scheme.

<a id="2026-11-28--互換経路の索引と往復サンプルを追加"></a>
## 2026-11-28 — Add the index of compatible routes and travel samples.

5.4 The transition of the draft and candidates, the 5.4 projections of the edited state, the restoration of the former ZIP, has been summarized into a compatible document. Fixed Portable DSP Example 04 samples were run in the development tree and the isolated npm version of VYLXzy and verified the same ID. 5.4 In the projection, the song name after change was confirmed, and in history recovery the full byte of the former ZIP. We also connected to the distribution check for samples to be performed. The entire distribution procedure after this change has not been implemented again. The next project combines the actual I/O in Studio with the existing receipt checker or reflects the range of response in the candidate version of the material.

<a id="2026-11-28--配布converterで候補ostfpから54の元zipを復元"></a>
## 2026-11-28 — Distribution Converter to Restore 5.4 ZIP from the candidate OSTFP

to both converters. `restore-candidate-source` I added it. The candidates who have escaped any supplement to history, the history ID, the former ZIP identificator, output byte, and non-script of existing output were confirmed in isolated npm wheel. The draft and candidate scheme with distribution checking and re-evaluation of the results were also passed. The distribution record. `artifacts/sdk-distribution-VYLXzy/verification.json`and The next project will aggregate the response conditions for transition, projection and history restoration in the standard user index. The original product is not verified.

<a id="2026-11-28--候補ostfpから固定54の移行元を復元"></a>
## 2026-11-28 — Restore a fixed 5.4 transition from the candidate OSTFP

The candidate dedicated recovery API was published to both SDKs. Open the candidate's transitional history at an independent upper limit and match the fixed version 5.4 with the identificator to return the full job. Portable DSP example 04 can restore the original 5.4 from edited candidates and refuse both SDKs if the ZIP upper limit of history is 1 byte. TypeScript also confirmed the rejection of the transition not declared. The candidate schema exam by TypeScript Build and Source SDK passed. The next project will publish the direct recovery from the candidate in Converter and verify it by both CLIs of isolated npm and wheel. The original product is not verified.

<a id="2026-11-28--converterで任意補足の退避と履歴復元を照合"></a>
## 2026-11-28 — Converter to eliminate any supplement and recover history.

The two converters. `plan-migration` and `migrate-draft` to `--archive-optional-supplement PATH` I added it. Isolation in npm wheel, reporting the departure designated, refusal of the required documents,`restore-source` By 5.4 ZIP's complete recovery, the candidate OSTFP transition confirmed the full byte of the former ZIP. The scheme with the distribution checking and revision of the results were also passed. The distribution record. `artifacts/sdk-distribution-4McXK0/verification.json`and The next project is to arrange the conditions to deal with candidate OSTFP's history recovery through public SDK. The original product is not verified.

<a id="2026-11-28--明示選択した任意補足文書を履歴へ退避"></a>
## 2026-11-28 — Clearly selected additional documents to the history.

The 5.4 transition of both SDKs added the pass indication of the arbitrary supplementary document. Remove unknown any documents from the active configuration and confirm that the original ZIP is kept in history with a full bit. The obligatory documents were refused. TypeScript build and design scheme matching test passed. The log. `artifacts/optional-supplement-archive.log`and This change has been verified by Source SDK. The next project combines Converter’s options, history recovery and succession to the candidate OSTFP in a separate distribution version. The original product is not verified.

<a id="2026-11-28--未知補足文書を配布converterで抽出"></a>
## 2026-11-28 — Extract unknown supplementary documents distributed by Converter

`extract-migration-review` In the test, fixed 5.4 unknown arbitrary supplements and unknown mandatory supplements were added. The original ZIP and the extract document identifiers, diagnostic codes, content, and output non-signature during re-execution were confirmed by both isolated npm and wheel CLI. The scheme with the distribution checking and revision of the results were also passed. The distribution record. `artifacts/sdk-distribution-aeveE7/verification.json`and The following project is to set out the clear conditions when storing any document of the old version in history and the conditions to maintain a mandatory dependence relationship. The original product is not verified.

<a id="2026-11-28--54の不透明な補足文書を移行レビューで抽出"></a>
## 2026-11-28 — 5.4 Untransparent supplementary documents extracted in the transition review

The transitional review of both SDK extract was added unknown and incompatible supplementary documents and mandatory non-transparent documents, which were only extracted once in multiple diagnoses of the same path. In the draft Schema all-compliance examination, we verified five cases of known arbitrary, known mandatory, unknown arbitrary, unknown mandatory and this text incompatible. In the case of retaining the transfer, the original ZIP and the document are kept in full bit. The log. `artifacts/supplement-review-final.log`and The next work is to re-check the CLI distribution of the extract and reversibility arrangement if the old version of the document is left only in history. The original product is not verified.

<a id="2026-11-28--候補の任意補足文書の互換性を照合"></a>
## 2026-11-28 — Compatibility of the candidate's arbitrary supplementary documents.

Fixed Portable DSP Example 04 supplementary documents have been kept with the description and full bit in candidate editing and 5.4 projections. 402OA3 isolated npm wheel rejected the documents that claim the unknown family, mandatory designation, and this article was executed. The candidate scheme and the public layout scheme also refused unknown families and mandatory appointment, and the terms of this page confirmed that Reader will check. The next project will comply with fixed 5.4 entries, including unknown documents, with transitional review extract and history restoration and upgrading to the candidate version. The original product is not verified.

<a id="2026-11-28--共有素材修正版を配布検証し未束縛素材の保持を照合"></a>
## 2026-11-28 — Share asset modified version to verify the distribution and to keep unbinded asset.

The new npm wheel was introduced isolated and shared asset 5.4 projections, draft and candidate schemes, public layouts, and studio receipt data verified. The declared unbinded binary asset was kept in full byte even after the song name editing and 5.4 projections, and ZIP, which had stored the same byte line without declaration, both SDK refused. The re-resultation of the results is also passed. The distribution record. `artifacts/sdk-distribution-402OA3/verification.json`and The following project will match the compatibility limits of known supplementary documents and unknown documents with the candidate's standard text and exam. The original product is not verified.

<a id="2026-11-28--候補ostfpの共有素材を54投影で保持"></a>
## 2026-11-28 — Keep OSTFP’s shared asset in 5.4 projections

As the 5.4 projections of the candidate OSTFP applied resource restrictions for single core, it was modified to use the local binding of the candidate package in both SDKs. In the input that refer to the same asset by Core and Express, both bonds and assets were ⁇ ined after the song name editing and 5.4 projections, with both SDK output SHA-256 matching. Single projections are rejected as usual because they do not use local bonds. The next project is the isolated distribution verification of the new SDK and the maintenance conditions of unknown members. The original product is not verified.

<a id="2026-11-28--候補素材束縛の参照元を照合"></a>
## 2026-11-28 — Candidate asset linked to reference source.

The candidate Expression vocabulary asset was resolved from the declared reference source. LOpmog's isolated npm wheel refused to obtain other documents and different passes of large letters and small letters. The ZIP candidate also rejected the other documents, disconnect in size letters, non-deklare resource, binding duplicate and non-deklare asset five cases in both SDKs. In the draft regulations, the reference rules are listed. The following project combines the case in which multiple documents share the same asset and the retention range of unknown members in the candidate exam. The original product is not verified.

<a id="2026-11-28--候補manifestと実scoreの照合を追加検証"></a>
## 2026-11-28 — Additional verification of the matching of the candidate Manifest and RealScore

The candidate announces the Manifest, fixed 5.4, the draft, created six cases of storing scores in different formats and keeping the hash of the descriptions up to date. The Manifest units matched and the real score was not matched by the candidate and public layout scheme. LOpmog's isolation npm wheel rejected all cases. The following project will arrange the reference and dependence relations other than the score within ZIP in the standard text and match the subject of the appropriate exam. The original product is not verified.

<a id="2026-11-28--候補アクティブ文書6役割の版とハッシュを照合"></a>
## 2026-11-28 — Candidate Active Document 6 Role Edition and Hash

Production, Expression, DSP, prepared Distributed Session, and Generation Reproducibility proof document consists were exchanged in the draft version and checked if the hash of the description was ⁇ ined and updated. In LOpmog's isolated npm wheel, both rejected 12 cases and the diagnostic code agreed. The candidate scheme and the public layout scheme also rejected an inappropriate documentary version. The entire distribution process and Studio real products are not running again in this project. The following project is the test if the actual Score version and the Manifest’s Score descriptors differ, and the standard of this article’s reference rules.

<a id="2026-11-28--候補manifestとscoreの版結合を照合"></a>
## 2026-11-28 — Candidate to Manifest and Score Edition.

Fixed 5.4, the design, candidate Manifest and Score edition compared nine sets with LOpmog's isolated npm wheel, candidate scheme, and public layout scheme. The candidate 2.0.0 and Core 6.0.0 groups were only accepted on the candidate’s read route. The standard draft has been added to the active document 6 roles edition. The next project will match the conditions that the candidate Manifest's description and the actual Pailroad's version Hash match in the remaining role. The original product is not verified.

<a id="2026-11-28--公開配置の実スキーマで候補版の組み合わせを検証"></a>
## 2026-11-28 — Check the combination of candidate versions in the real scheme of public layout

The candidate conformity test matched the public layout scheme ID and structure to the candidate band, so that the same acceptance and rejection case would be performed in real files. The candidate exam passed using LOpmog's isolation npm wheel. Changing the version of Core, the file's directory hash and length also updated layout was refused as incompatible. The entire distribution procedure after this change has not been implemented again. The following project will aggregate the version of the candidate form and the heritage conditions in the standard text and comply with the travel conditions of the product.

<a id="2026-11-28--配布検証の入力草案を現行ソースと照合"></a>
## 2026-11-28 — Proposal for the entry certificate with current source.

At the time of designation of the scheme of distribution verification, the input copy was made in line with the draft re-generated from the current source. Report the list of added, missing and disadvantaged files and end before entering the SDK building. In the old band, they identified and rejected two files, Express and Portable DSP. The current band has passed the matching test of both distributed SDKs, schema tests, and the re-consumption of preserved results. The distribution record. `artifacts/sdk-distribution-LOpmog/verification.json`and The next project is to confirm the integration of the standard text and bookbook to establish the public ID of 6.0 candidates and the version link.

<a id="2026-11-28--曲名編集後の互換投影を配布cliで照合"></a>
## 2026-11-28 — Compatible projections after editing are distributed in CLI.

Created a candidate from Fixed Portable DSP Example 04 and applied the same song name editing to the same score within single OSTF and OSTFP. In the isolated npm wheel, it was confirmed that a single 5.4 projection returns the same score in full byte as the 5.4 projection of the package. The SDK response table has added the application conditions for both routes. In the current source, we produced a draft of 18 candidates and 15 schemes, and we passed the matching test of the distributed SDK and the re-consumption of the results. The old-generated draft described the reproduction procedures from the same check-out as the Expression DSP test failed. The distribution record. `artifacts/sdk-distribution-quNkvA/verification.json`and The next project is to verify the identity of the test subject and the current production scheme at the start of the distribution verification. The travel on the Studio product is not verified.

<a id="2026-11-28--配布converterから候補単体ostfの曲名を編集"></a>
## 2026-11-28 — Edit the song name of the candidate single OSTF from the Distribution Converter

to both converters. `set-candidate-core-title` I added it. In the isolated npm wheel, the input and output identifier, the same edited candidate OSTFP's score has confirmed full byte consistency, the non-script of existing output. In the draft standard we have specified identification and change objects. The distribution record. `artifacts/sdk-distribution-Dd3uV2/verification.json`and The next project is the re-examination of the candidate's transition, compatibility exam and standard and SDK response table. The real travel of the Studio product is not verified.

<a id="2026-11-28--候補の単体ostfを両sdkでタイトル編集"></a>
## 2026-11-28 — Edit the title in both SDKs of the candidate's single OSTF.

TypeScript and Python have been added to a candidate core title editing. In Portable DSP receipt data, the output of the Unicode title matched byts in both SDKs and confirmed the rejection of the full byte of the original title and different input identifiers. TypeScript build and existing single Score receipt checks have also passed. The new API in the Studio real products and distribution packages is not verified. The next process is to connect to the Converter and Distribution Verification.

<a id="2026-11-28--studio受入チェッカーで候補の単体ostfを検証"></a>
## 2026-11-28 — Studio receipt checker verifies the candidate's single OSTF

The current studio committee continues. `7e1dbd8`and The Preview Manifest receipt range is up to 1.2.0 and the candidate's actual product travel is not verified. The existing title editing checker is also matched with a single OSTF, accepted the edited single Score and OSTFP created by TypeScript SDK, and confirmed that it will reject different single Score from the expected title. The package side also confirmed the retention of two assets and one history. The next project is to take real I/O in a building that can connect the Studio's candidate Reader connection and to establish the standard and SDK compatibility range that can be independently advanced.

<a id="2026-11-28--候補出典のrender再検証を配布cliから実行"></a>
## 2026-11-28 — Render re-verification of the candidate source from distributing CLI

to both converters. `verify-candidate-render-projection` I added it. Both isolated installed npm wheel, the 5.4 projections with embedded evidence matched the candidate source and Render and confirmed that the different candidates were rejected in SDK.STALE_ARTIFACT. The distribution record. `artifacts/sdk-distribution-8KPC7T/verification.json`and In this implementation, the schema has not been tested and the studio real product has not been returned. The next project will re-confirm the presuppositions for product return in the current version of Studio and prioritize the lack of coordination.

<a id="2026-11-28--54保存renderの候補出典を再検証"></a>
## 2026-11-28 — 5.4 Repeat the reserve Render candidate source

Both SDK's Render projections have been added to the nomination of the candidate OSTFP. Compare the source ZIP and re-project and compare all members of 5.4. In the shared test, the re-revision of the embedded with evidence conversion was confirmed in both SDKs and the consistency of single verification and single verification was confirmed in both SDKs. The isolation NPM wheel distribution verification has also passed. The distribution record. `artifacts/sdk-distribution-ri95Zj/verification.json`and The new candidate source option was confirmed in the source's shared exam. The next project is to add the 5.4 output candidate source verification to the Converter CLI.

<a id="2026-11-28--候補ostfpの保存renderを54へ投影"></a>
## 2026-11-28 — Projects the OSTFP Save Render to 5.4

In both SDKs, the candidate ZIP, which can be fully reproduced from the draft history, retained the sound and re-binded to a 5.4 score. From TypeScript’s shared transition test, Python also called out and confirmed the rejection of the sub-edited candidate, SHA-256 consistency with embedded proof output, full retention of sound. TypeScript build has also passed. The distribution packaging and travel of Studio real products in this project are not verified. The next project is the verification API that complies with the candidate source from 5.4 output.

<a id="2026-11-28--準備済みセッションの投影を両配布cliから実行"></a>
## 2026-11-28 — Execute the projection of the prepared session from both distribution CLI

`project-candidate --prepared-session FILE.json` I added it. The same list of participants and document top limits were specified on the isolated installed npm and wheel, and the 5.4 ZIP, 0.7 snapshots identifier, and the former Visit anchor were confirmed to match. The distribution record. `artifacts/sdk-distribution-bWNDdA/verification.json`and The following project will establish the history and evidence agreement if the preservation Render of the candidate version is projected to 5.4.

<a id="2026-11-28--候補の準備済みセッションを54へ投影"></a>
## 2026-11-28 — Projects the candidate’s prepared session to 5.4.

The candidate OSTFP added 0.7 projections to reveal participants in both SDKs. The candidate's participants, status, plan, and score references matched and both SDK returned the same 5.4 ZIP ID. Different designations from the fixed list of participants were refused in the TypeScript test. The editing and operation of the session is not supported. The next project will allow the distribution CLI to determine the upper boundaries with the participants.

<a id="2026-11-28--候補証拠の保持と抽出を配布cliで検証"></a>
## 2026-11-28 — Hold and extract of candidate evidence distributed by CLI verified

In both Converter, with the upper limit 5.4 projections returned the identification information of missing evidence and added a pathway to extract the evidence specified from the candidate ZIP in full byte. The isolated npm wheel confirmed the rejection of a maximum limit less than one byte of the total, reporting at the same maximum limit as the total, extract data and the full bit retention of the candidate original. The distribution record. `artifacts/sdk-distribution-LHYww2/verification.json`and The next project will respond to the 5.4 compatible projections of the prepared session.

<a id="2026-11-28--候補ostfpの54投影で埋込証拠を保持"></a>
## 2026-11-28 — Keep the inserted evidence with the 5.4 projections of the candidate OSTFP

The evidence retention limit was published to both SDK candidates OSTFP projector API. The full job of Generation and Reproducibility is returned separately from the candidate original, with the exception of the proof members from the 5.4 output. The candidate 15 schemes performed the conformity test again, both SDKs matched output SHA-256 and the total number of bytes accepted the appointment and confirmed that one byte will refuse a deficiency. The next project will publish a projection pathway that keeps evidence from the distribution CLI.

<a id="2026-11-28--候補ostfpの54投影を配布cliで検証"></a>
## 2026-11-28 — 5.4 projections of the candidate OSTFP are distributed by CLI verified

`ostf-convert project-candidate` I opened it. From the edited candidate OSTFP, both CLIs of the isolated installed npm wheel returned the same 5.4 output, version, identification information, and missing history ID. We also confirmed the existing output. The distribution record. `artifacts/sdk-distribution-yLs2if/verification.json`and The next project will establish a pathway to be combined with 5.4 projections without destroying the candidate’s insert evidence.

<a id="2026-11-28--候補ostfpの現行状態を54へ投影"></a>
## 2026-11-28 — Projects the current status of the OSTFP to 5.4

Both SDKs added 5.4 projections of the candidate OSTFP. Fixed case 04 derived candidates edited and then projected, edited title, full bit of asset, history missing ID, both SDK output SHA-256 consistency confirmed. TypeScript confirmed that the projections with candidate’s embedded evidence will be rejected. Distribution CLI is not supported. The next project connects the candidate OSTFP projections to the CLI.

<a id="2026-11-28--候補coreから固定54への投影"></a>
## 2026-11-28 — Projects from Core to Fixed 5.4

Both SDKs and Converter have added a 5.4 projection of single candidate Core. The isolated distribution CLI projected a candidate derived from fixed case 04 and matched the original 5.4 score with a full bit. Examples of unable to reproduce the version of the Unicode scape were rejected by both CLI and did not create output. The distribution record. `artifacts/sdk-distribution-7gdiv3/verification.json`and The next project will set up a 5.4 projection-capability diagnosis for the candidate OSTFP as a whole.

<a id="2026-11-28--studio受入用データに単体の候補ostfを追加"></a>
## 2026-11-28 — Add a single candidate OSTF to the Studio receipt data

Admission candidate OSTFP with the same byte of a single OSTF output and added to the subject of the expectations and distribution verification records. Both Validator modes of the saved npm version returned the same length and SHA-256 . The test copy using past distribution records passed the post-up update and was refused to change the single OSTF at the same length. This time, the distribution one-form rebuilding and the studio product operation have not been carried out. The following project will verify both files with the product that meets the candidate format.

<a id="2026-11-28--単体ostfの候補変換を両配布cliに追加"></a>
## 2026-11-28 — Add single OSTF candidate conversion to both distribution CLI

`ostf-convert migrate-candidate-core` I opened it. In the isolation npm wheel test, the full bit and identification information of the candidate OSTF from the same draft Score matched. We also confirmed that the non-uppositions of existing output and that we refused to enter the already candidate version and did not create new output. The distribution record. `artifacts/sdk-distribution-EpK1EU/verification.json`and The next project adds the input and expectations of a single OSTF to the Studio receipt data.

<a id="2026-11-28--配布validatorで単体の候補coreを検査"></a>
## 2026-11-28 — Distribution Validator Tests Single Core Candidates

`--candidate-core` Added to both CLIs. In isolated installed npm and wheel, the single core version and length SHA-256 obtained from the fixed case 04 candidate OSTFP will be the same report, the draft Core confirmed that it will be SDK.UNSUPPORTED_FORMAT. The distribution record. `artifacts/sdk-distribution-PUs9wX/verification.json`and This time we conducted the CLI, OSTF Tools and Render distribution test. The next project will publish the single Core candidate version conversion in CLI.

<a id="2026-11-28--公開用スキーマ配置を配布工程で再検証"></a>
## 2026-11-28 — Repeat the public scam layout in the distribution process.

List of public layouts, length SHA-256 , ID and layout passes, and reference points matching tests have been added. It was produced at the same time in the isolated distribution test and compiled 15 schemes in AJV. is preserved. `artifacts/sdk-distribution-jfvKXa` In npm, wheel, draft, candidate and public layout and Studio receipt entries were re-connected. The changed candidate Core was rejected. Distribution to public URLs and receipt of products are not performed.

<a id="2026-11-28--公開予定のスキーマ配置をローカル生成"></a>
## 2026-11-28 — Create a local scheme for public planning.

`--candidate-public-layout` In public intended ID entry scheme, a full byte inheritance file, identifying information directory was generated. The length of the generated 16 files and the SHA-256 matched, registered in AJV with 15 schemes listed ID and compiled offline. The existing draft and book review was also passed. The URL is not implemented. The next project will incorporate the test to re-check the stored public use layout into the distribution project.

<a id="2026-11-28--候補スキーマの公開予定idをオフラインで検証"></a>
## 2026-11-28 — Check the public scheduled ID of the candidate schema offline.

The candidates registered 15 schemes in AJV with both local names and publicly scheduled IDs, matching the reference solution and existing acceptance and refusal cases. Repeat the public ID was also tested and ⁇ ined a fixed 5.4 existing ID. Both SDKs have re-examinated the candidate transfer and editing exam. The URL is not implemented. The next project is to generate and verify the local file layout for public use.

<a id="2026-11-28--候補ostfpのタイトル編集を配布cliで検証"></a>
## 2026-11-28 — Candidate OSTFP title editing distributed by CLI verified

to both converters. `set-candidate-score-title` I added it. The same candidate input was edited in the isolated installed npm and wheel, and the report and output ZIP were fully consistent, re-readed, and confirmed the refusal of existing output. The npm output was also handed over to the Studio receipt comparison tool, confirming that two assets and one history were retained. The distribution check record. `artifacts/sdk-distribution-riPrEf/verification.json`and The product is not implemented. The next project is the connection with the candidate read and storage pathway of the product side.

<a id="2026-11-28--両sdkで候補ostfpのscoreタイトルを編集"></a>
## 2026-11-28 — Edit the candidate OSTFP score title in both SDKs

Candidate Reader connected to the existing Score metadata editing and re-binding processing. He edited the candidates generated from fixed case 04 in both SDKs and confirmed the full bit retention of the output ZIP SHA-256 consistency and asset history. Editing with embedded evidence was refused in the TypeScript test. The next project connects candidate editing to the CLI that can call on the product side.

<a id="2026-11-28--studio再保存の比較ツール"></a>
## 2026-11-28 — Studio Reserve Comparison Tools

Added a receipt case that only changes the score title in Portable DSP example 04. Test the bonds in the candidate Reader and compare the other score values, the contents of the partner, two assets and one full-bit history. Successfully with the counter output created in SDK and refused that the designated title was different. Operations on the Studio product are not performed. The next project will transfer the product output that is in accordance with the candidate form to this comparative tool.

<a id="2026-11-28--studio受入用入力を配布検証記録に関連付け"></a>
## 2026-11-28 — Studio receipt input to distribute verification records.

CLI of isolated distribution SDK, stored Render history recovery, the draft and candidate conformity test verified in the same execution. The NPM will generate the OSTFP and expectations.`artifacts/sdk-distribution-d1vsXN/verification.json` I recorded the identification information. After the storage, a single test passed and refused to change the same length of the candidate OSTFP. Implementation in the Studio product is not implemented. The next project will test the receipt input in the product pathway that deals with the candidate form.

<a id="2026-11-28--配布converterで候補renderの再発行と履歴照合"></a>
## 2026-11-28 — Distribution Converter re-publishing and history of the candidate Render

In the isolated installed npm and wheel Converter, the same draft OSTFP, which includes stored Render and embedded evidence, was entered. Both sides generated the same candidate ZIP and verified complete reproduction from the specified history. The modified Manifest was rejected by STALE_ARTIFACT. The distribution check record. `artifacts/sdk-distribution-DVNzhI/verification.json`and The next project will reflect the combination of the official version of the CLI and the candidate scheme in the product receipt documents.
