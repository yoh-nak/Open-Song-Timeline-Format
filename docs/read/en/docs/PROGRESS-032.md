<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-032.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-032.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-032.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-032.md)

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

[All entries](PROGRESS.md) · 3101–3200

<a id="wasapiのパケット時刻で欠落と波形差を区別"></a>
## Distinguish unavailable intervals from PCM differences with packet timestamps

In the divergent capture, the recurring marker stayed 48000 frames apart on the QPC clock. In concatenated PCM it appeared 1440 frames early in cycle three and 3840 in cycle four. The simultaneous master comparison over the first three cycles located 1440 unobserved frames and 64 received frames with differing samples. The remaining 142496 frames matched exactly. The continuous control matched all 144000 frames.

<a id="マスター挿入エフェクトの出力も同時に照合"></a>
## Compare the master insert output in the same run

A unity-gain CLAP effect on an independent DAW master provided a third observation alongside the instrument and WASAPI captures. All three waveforms matched exactly in four completed runs, and the earlier offsets did not recur. Controls changing the master and WASAPI waveforms separately were refused with the affected measurement point and first differing frame.

<a id="ループ波形のずれをインストラメントの後段まで絞り込み"></a>
## Localize loop timing differences downstream of the instrument

CLAP callback output and WASAPI process audio were captured simultaneously. In all three completed runs, callback PCM matched the reference waveform. Two of those runs diverged in the process capture in cycle two. The verifier reports the layer where the waveform differs and rejects truncated PCM sidecars. Host mixing and capture remain possible sources of the offset.

<a id="発音が残る区間を実際のdawでループ"></a>
## Measure a native DAW loop that crosses sounding notes

An independent DAW ran three measured cycles at 48 kHz over frames 12001 through 60000. Every C5 began at frame 48000 and received Note Off with the same ID at the return to frame 12001. After its short release, the A4 was not reconstructed and the output was silent until the next C5. Cycles two and three matched exactly in stereo PCM. The checker refused a Note Off addressed to a different cycle and an altered waveform.

The corresponding cycle PCM agreed exactly in two of the three runs. The remaining run recorded the same event timing but produced audio in the expected silent interval at song frame 47041 of the second cycle. The verifier reports the first difference in both song and capture coordinates.

<a id="再生中に発音中のインストラメントを切り替え"></a>
## Switch sounding instrument instances during playback

An independent DAW ran two instances and switched their CLAP gates together at frame 42026 at 48 kHz. Each 126025-frame stereo waveform matched the expected splice exactly in live playback, offline export and export after reopening. The outgoing Note Off at 45000 did not affect the incoming voice using the same local ID. Sending Note Off to the incoming voice at that time failed both event and waveform checks.

<a id="無音の事前処理を任意のサンプル位置で開く"></a>
## Open muted preparation at an exact sample

An independent DAW processed the instrument from the beginning with a CLAP signal switch after it. At 48 kHz, the live, offline and reopened waveforms matched the continuous reference exactly from frames 12001 and 12003. A new process reproduced the saved frame-12001 render. Mixer mute at the same target opened 479 frames late in live playback and 287 frames late offline, and strict verification refused it.

<a id="発音中のシークでノートを復元しない経路を実測"></a>
## Measure a seek path that does not reconstruct a sounding note

An independent DAW jumped backward during playback to song frame 12000 at 48 kHz. The CLAP trace recorded Note Off for the sounding A4 and no restart of that note. The WASAPI process output went silent after a 480-frame release. The samples after the release matched a separate cold-start bounce from the seek position exactly. The following C5 sounded at song frame 48000. The verifier rejected an altered note ID and an altered sample in the silent interval.

<a id="dawprojectの受け取り前に代替wavの欠落を検出"></a>
## Detect a missing fallback WAV before receiving a DAWproject

The receiving example returns separate findings for a stale DAWproject identity and a missing embedded fallback WAV. Both refusals preserved every byte of the input and the prepared files. An independent DAW importing the incomplete project directly reported the omitted audio and created no audio clip.

<a id="ostfpの内蔵素材が欠落したときに宣言位置を特定"></a>
## Locate declarations for missing embedded OSTFP assets

Python and TypeScript preflight distinguishes absent ZIP members from duplicate path declarations. Findings include the Manifest path field and the relevant asset or companion document ID. The existing error code still applies. DAWproject export refused inputs missing the source WAV, fallback WAV or native state and preserved the original OSTFP and previously exported project byte for byte.

<a id="必須プリセットの照合に失敗しても既存のwavを保持"></a>
## Preserve the existing WAV when required preset verification fails

The installed Python and JavaScript SDKs rechecked OSTFP handoff. New controls confirm that a missing required preset or a hash mismatch returns the same diagnostic when a WAV is already present, while preserving every byte of both the original OSTFP and the existing WAV.

<a id="2つの独立dawで同じtool提案を照合"></a>
## Verify the same Tool proposal in two independent DAWs

On Windows x64, two independent DAWs used the same Tool descriptor, request, proposal and Core candidate through companion scripts. Native save, reopen in a new process and Undo were checked in both. The selected note changed from 100 to 90 and the other stayed at 96. A competing edit to 101 caused the stale proposal to be refused. A single native Undo in the second host reversed the competing edit. Next, verify missing-data diagnostics and original preservation in OSTFP handoff with assets, presets and fallback renders.

<a id="独立dawでtoolのベロシティ提案を保存再読込"></a>
## Save and reopen a Tool velocity proposal in an independent DAW

The bridge staged a negotiated velocity proposal in Core and applied it to the corresponding MIDI take using an independent DAW's editing API. Save and reopen retained the selected note's change from 100 to 90 and the other note at 96. Undo returned the first note to 100. A competing edit to 101 led to rejection of the stale proposal. The verifier checks the Tool proposal, staged candidate, DAW observations and saved project identities.

<a id="原本と同じバイトに戻った後も古いプレビューを拒否"></a>
## Reject stale previews after restoring the original bytes

The SQLite reference host saved a competing edit after preview and then restored the original bytes. It rejected the revision-1 proposal at revision 3 without adding Undo. After reopening the store, a fresh preview could apply the same proposal. Undo returned the original bytes at revision 5. The retained SQLite snapshots verify three operations each for standalone Core and OSTFP.

<a id="ostf-toolsで古くなったプレビューの適用を拒否"></a>
## Reject stale previews in OSTF Tools

A new control saves a competing edit after previewing note velocity, note split or scale addition. For standalone Core and OSTFP, the check requires refusal based on the file hash or SQLite revision, preservation of the competing project and unchanged Undo depth. Retained evidence includes the preview candidate and the working input seen during preview.

<a id="ostfp補助文書の宣言と中身の不一致を特定"></a>
## Locate conflicts between OSTFP companion declarations and contents

Python and TypeScript preflight distinguish format and version mismatches in a Manifest descriptor from a bound companion's own format or version and its Score version pin. Findings carry the document ID, member path and JSON Pointer. Unknown optional supplements remain readable as original bytes.

<a id="ostfpの版不一致をフィールド単位で診断"></a>
## Diagnose OSTFP version mismatches at field level

OSTFP preflight in Python and TypeScript distinguishes the package version, the Score version declared in the Manifest and the version in the bound Score member. It reports the member path and JSON Pointer of each mismatch. When reading is blocked, it still returns the identity of the original bytes already captured so the host can retain them. Format mismatches follow the same rule.

<a id="ネイティブ配布工程でシーク後の波形と失敗例を検証"></a>
## Verify post-seek waveforms and failure controls in the native distribution

The Windows, Linux and macOS distribution jobs now replay pre-seek history through the C ABI and retain the restored waveform and two failure controls. The Windows x64 Release and Debug builds produced identical bytes for each case. The restored output matched the reference within 7.46e-9. The shortened gain ramp and the empty envelope failed at the first sample. The Windows distribution command and 19 focused tests passed. Linux and macOS execution is pending.

<a id="処理区間の途中へシークするときのオートメーションを照合"></a>
## Verify automation when seeking inside a processor span

A Windows x64 DAW sought to project frame 4750 within a processor span. The reference used the original gain ramps for the preceding 654 frames and the 11 measured spans after the seek. The 2346 stereo frames matched with maximum absolute error 7.46e-9. A control that shortened the history span and recomputed its ramp exceeded tolerance at the first sample. Eighteen focused tests passed and the previous boundary-seek reports replayed.

<a id="シーク位置までの検出信号から圧縮状態を復元"></a>
## Restore compression state from detector history at a seek

In a Windows x64 DAW the adapter preprocessed 704 detector frames before playing from frame 4800. The remaining 2296 stereo frames matched the uninterrupted capture byte for byte. Starting without the history used the same 11 spans but exceeded tolerance at the first sample, with a maximum error of 0.025585. The verifier gained a post-seek comparison and 18 focused tests passed.

<a id="実再生で圧縮状態が区間をまたいで継続することを検証"></a>
## Verify continuous compression state during live playback

Normal playback and a boundary-reset control used the same Windows x64 DAW, the same module and the same 15 spans. Normal playback matched the reference within 7.46e-9. The reset control first exceeded tolerance at project frame 4800 and failed with a maximum error of 0.08818. That capture matched the reset reference within 1.50e-8. Seventeen focused tests passed.

<a id="sdkから独立したサイドチェイン実装で参照波形を照合"></a>
## Compare the reference waveform with an SDK-independent sidechain implementation

A C++ reference processor that does not link Portable DSP ran during live playback after a second DAW saved and reopened its project. The C++ reference and the SDK compressor each matched the reference waveform for their respective measured partition within 7.46e-9. Both recorded zero observed heap and I/O operations within the measured spans. The verifier can require different modules and rejected a repeated module in that mode. Sixteen focused tests passed.

<a id="2つの独立dawでサイドチェインの実再生を照合"></a>
## Compare sidechain playback in two independent DAWs

The second DAW saved and reopened its project. WASAPI process capture recorded the audio and the observer recorded 15 DSP spans within 480-frame host callbacks. The same module also ran in the existing 1024-frame host case. Both runs matched their partition-specific references within 7.46e-9. Capture bytes differed and the observed memory and I/O counts were zero in both cases. The checker recomputed the results from evidence and refused a duplicated host executable and modified PCM. Sixteen focused tests passed.

<a id="実再生のdsp処理区間ごとにメモリーとioを観測"></a>
## Observe memory and I/O in each live DSP span

On Windows x64 the controls detected one allocation, one free and one file read before playback. The DSP-thread debug CRT hook and process I/O counters recorded zero events across all 9 and 30 adapter spans with host settings of 1024 and 144 frames. Both waveforms matched the reference within 7.46e-9. The verifier rejected shifted observation coordinates and, in strict mode, synthetic nonzero counts. Fifteen tests passed. Other allocators, blocking waits and whole-host real-time safety remain unverified.

<a id="独立dawの実再生で可変dsp処理区間を照合"></a>
## Compare variable DSP spans during live playback in an independent DAW

Recorded host callbacks separately from variable DSP calls inside the adapter. Live playback in an independent Windows x64 DAW with 1024-frame and 144-frame callbacks produced 9 and 30 processor calls in the same compared extent. Against the reference, both 3000-frame 48 kHz stereo captures were within 7.46e-9. A shifted span with unchanged length was refused. Fourteen focused tests passed. The variable lengths are inside the adapter; host callback lengths were fixed for each run.

<a id="可変ブロックの検証を3環境の配布ワークフローに追加"></a>
## Add variable-block evidence to the three-platform distribution workflow

The Linux, macOS and Windows distribution jobs retain and recheck detector PCM, output, controls and the C ABI library. The Windows x64 distribution procedure ran locally, and separate Release and Debug libraries produced byte-identical output. Missing evidence and a mismatched OS label were rejected. Eleven tests passed. Linux and macOS execution awaits CI.

<a id="可変ブロックで検出信号と圧縮状態の継続を照合"></a>
## Verify detector input and compressor state across variable blocks

Variable block lists must cover the declared range exactly. The Windows x64 C ABI processed 3000 stereo frames at 48 kHz in eight blocks, including one-frame blocks. The same detector samples produced byte-identical output in one call. Peak absolute error against the automation reference was 7.46e-9. Reversing the block order while retaining the same total and resetting compressor state at every boundary each failed. Ten tests passed. This observation covers the offline native reference.

<a id="検出フェーダーのオートメーションを再生方式別に照合"></a>
## Check detector fader automation independently for offline and live playback

Saved dB automation in an independent Windows x64 DAW matched linear amplitude interpolation over 1024-frame export and 480-frame playback blocks. An isolated detector capture verified the interpolation, and a continuous compressor-envelope reference checked the output. Across 3000 stereo frames at 48 kHz, pre-fader was exact and peak post-fader error was 7.46e-9. Reopen and Undo matched. Giving playback the offline partition failed only the live comparison. Nine tests passed.

<a id="検出トラックのフェーダーを変えてプリポストの動作を照合"></a>
## Compare pre- and post-fader detector taps after a fader change

An independent Windows x64 DAW changed the detector fader to −6.0206 dB. The pre-fader waveform stayed identical and the post-fader detector attenuation changed compression. Across 3000 stereo frames at 48 kHz, peak post-fader error was 1.49e-8. Reopen and process playback reproduced both waveforms. Undo restored the post-fader route and output exactly. A control with the tap declaration reversed was refused. Eight sidechain tests passed. The measurements use a saved static fader value.

<a id="保存したサイドチェイン経路とdawの実再生を照合"></a>
## Match saved sidechain routing and independent DAW playback

The checker matches a saved host route record with the OSTFP archive, device, state and port and with the imported stereo program and mono detector media. In an independent Windows x64 DAW, all 3000 stereo frames at 48 kHz matched the expected wet, reopened, detector-off and real-time playback. A record that pointed the detector to the program track was refused. Seven tests passed. The check covers the prepared input and saved route. Fader changes need separate testing.

<a id="独立dawの再生記録を固定dspグラフの事前診断に接続"></a>
## Connect independent DAW playback evidence to fixed DSP graph preflight

A reference command compares dry, processed, reopened and process playback for the fixed gain/filter/delay graph. In an independent Windows x64 DAW the 96000 stereo frames at 48 kHz were identical. The replay verifies identities for the host, DSP module, saved project and recordings. Replacing the module failed verification. Seven tests passed and the source OSTFP retained its original bytes. Observations cover process-output PCM.

<a id="dspを実行する前に参照コールバックの観測条件を確認"></a>
## Check reference callback observations before DSP execution

After matching the selected DSP graph to the native implementation, an optional requirement assesses timing, heap activity and process I/O separately. On Windows x64 it covered 150 windows each for gain/filter/delay and the sidechain path. A separate gain-path run showed one I/O counter increase and failed the reference requirement. Missing or wrong-path receipts kept the requirement pending, and the actual host's real-time qualification remained open. Eleven tests passed and the input OSTFP remained byte-identical.

<a id="独立dawの実再生でワーカーから待機音源へ引き継ぎ"></a>
## Hand off to a worker-prepared instrument during live playback in an independent DAW

A worker prepared 3120 source frames during live playback in an independent Windows x64 DAW. With measured 144- and 1024-frame blocks, the router chose retained PCM at 6144, kept it when readiness arrived, and switched at 9168. The retained pass was exact and peak error in the two instrument passes was 5.96e-8. The instrument callback maxima were 13.1 and 60.1 microseconds, within their block periods. Delaying preparation past the next boundary silenced only the third pass, which failed comparison. The verifier now supports requiring exact agreement on individual passes. All 42 MPE tests passed. Measurements cover the instrument callback and pre-mute output.

<a id="clap参照ホストで古い準備結果と更新後の代替pcmを照合"></a>
## Verify stale preparation against an updated PCM fallback in the CLAP reference host

A real worker prepared the standby instrument and published the generation and next event position once. Publication during a cycle kept the existing route. At the next boundary after a range change, the host discarded the stale preparation and selected the PCM for the updated range. When preparation completed for that range, instrument output matched the reference sample for sample. Three Windows x64 CLAP tests and eight SDK 1.0.0 OSTFP replays passed. Worker publication and device deadlines in an independent DAW remain unverified.

<a id="独立dawの実再生で準備状態に応じた代替pcm選択を検証"></a>
## Verify readiness-based retained PCM selection during live DAW playback

An independent Windows x64 DAW ran at 48 kHz with 1024-frame callbacks. With readiness absent at frame 6144, the router selected verified retained PCM. The test readiness signal arrived at 8000, and the route stayed latched until the instrument took over at 9168. The retained pass matched exactly; absolute error on the two instrument passes peaked at 5.96e-8. The Float32 capture verifier was added and all 42 focused MPE tests passed. Actual worker publication and deadlines in this DAW remain unverified.

<a id="独立dawで音源代替pcm音源の切り替え波形を照合"></a>
## Compare the instrument-to-PCM-to-instrument transition in an independent DAW

An independent DAW scheduled two CLAP instances restored from the same state, with authorized retained PCM between them. All 9072 frames matched before and after save and reopen. The new repetition check rejected a replacement of the first frame of the middle window as a mismatch in the second pass. All 41 focused MPE tests passed.

<a id="待機音源が間に合わないループで検証済みpcmを使う"></a>
## Use verified PCM when a loop's standby instrument is late

The reference host withheld the worker at the wrap and emitted a 3024-frame cycle of fallback PCM without waiting. It selected silence when both the prepared result and PCM were stale. A newly prepared instrument then matched the continuous signal at the next wrap. Three CLAP tests and five verified OSTFP replays passed on Windows x64.

<a id="待機clap音源の準備をワーカーで実行"></a>
## Prepare the standby CLAP instrument on a worker thread

A separate thread reset the standby instrument and processed the prefix before the loop. The pending swap returned without waiting, and three passes matched the continuous PCM after preparation completed. Across eight Windows x64 runs, the slower of the two preparations per run took 0.1937 to 0.2574 ms. The offline driver waits for completion before the boundary block.

<a id="事前に状態を復元したclap音源へループ境界で切り替え"></a>
## Switch to a prepared CLAP instrument at the loop boundary

The reference host activated two CLAP instances and prepared the next one through frame 3119. It switched twice inside a 509-frame output block, and all three passes across the held-note loop matched the continuous PCM. The control without preparation could not reproduce the sound at the restart. Three focused CLAP tests passed on Windows x64.

<a id="別のdawでフリーズ区間の保持とレンダー精度を個別に照合"></a>
## Check frozen media preservation and render fidelity separately in another DAW

A second independent DAW saved the PCM24 WAV by relative reference and preserved all bytes after relocating the project. Initial, reopened and relocated PCM16 outputs were identical, with activity confined to frames 12000 through 15023. The new comparison measured a peak error of 121.53125 LSB against the source and refused it at a limit of one LSB. All 41 focused MPE tests passed.

<a id="javascript-sdkでもフリーズ音声の指定区間を照合して取り出す"></a>
## Recover a verified frozen-audio window with the JavaScript SDK

The installed JavaScript and Python SDKs recovered byte-identical WAVs and matching receipts for the measured PCM24 window and a separate PCM16 fixture. The JavaScript path refused a mismatched trusted hash, changed instrument state, an invalid range and an existing output. The original freeze and unfreeze verification also passed again.

<a id="発音中のノートをまたぐループ区間をostfpから取り出す"></a>
## Recover a loop window crossing held notes from OSTFP

The receiver extracted PCM from frame 3120 up to frame 6144 of a verified freeze. It matched a render that reconstructed the instrument through the frame before the start. An independent DAW placed three adjacent copies without the instrument, and all 9072 frames matched before and after saving and reopening. The receiver refused a mismatching freeze hash and an existing destination. All 40 focused MPE tests passed.

<a id="mpeループ前に境界の発音と余韻を診断"></a>
## Check held notes and release tails before MPE loop playback

The verified OSTFP schedule now identifies notes requiring reconstruction at a loop boundary before playback. The 16384-frame phrase previously tested in live playback was accepted with the reference instrument's 480-frame tail. A held-note boundary, a boundary cutting one frame of release state, and an unknown tail were refused with distinct diagnostics. All 38 focused MPE tests passed.

<a id="独立dawの実再生でmpeイベントを周回ごとに照合"></a>
## Compare MPE packets cycle by cycle during live DAW playback

An independent DAW played a 48 kHz loop and captured three cycles from one CLAP activation. In the 16384-frame loop, which contained all notes and release tails, all ten events per cycle matched in order and position. The scheduler dropped one injected old-generation Note Off per cycle before delivery. The unfiltered control reached eleven events per cycle and was refused. Thirty-seven MPE and seventeen related note trace tests passed.

<a id="clapとvst3で再生イベントの受け入れ判定を共通化"></a>
## Share transport event admission between CLAP and VST3

Both hosts now use the C++ reference check for receiving route and transport generation. A different route, an old or future generation, and a full block are rejected without changing the outgoing block. Both paths recorded the same diagnostic and matched continuous PCM after restart. Five CLAP and VST3 tests passed on Windows x64.

<a id="vst3の再開時に古いノート操作を隔離"></a>
## Isolate stale note events at a VST3 restart

The Windows x64 VST3 reference host moved back to frame 4000 while two notes of the same pitch were held and separately dropped the old Note Off and Volume events. Stereo PCM through frame 7299 matched continuous rendering. When old events kept the same note ID and were sent to the instrument, it accepted both and the waveform changed. The direct reference and loaded VST3 module tests passed.

<a id="mpeのループ再開で移動前のnote-offを破棄"></a>
## Drop old Note Off events when restarting an MPE loop

The CLAP reference host processed the interval from frame 4096 up to frame 6500 three times while the instrument remained active. Discarding the old-generation Note Off before it reached the instrument preserved the continuous PCM in all three passes. The current-generation Note Off with the same MIDI bytes arrived at frame 6144. In the control that forwarded the old event without checking its generation, the held note released early and changed the waveform.

<a id="独立dawで無音の事前処理と再開波形を検証"></a>
## Verify muted reconstruction and resumed audio in an independent DAW

An independent DAW used a single CLAP instrument restored from the required preset. Muting only its output before frames 3120, 4096 and 4301 preserved all ten MPE events and produced PCM identical to the continuous render from each target onward. The checker refused both an unmuted output and one with a gate one frame late. All 36 focused MPE tests passed.

<a id="mpeのシーク先で状態を再構成し連続レンダーと照合"></a>
## Rebuild MPE state at the seek target and compare with continuous rendering

The CLAP reference host sought to frames 3120 during sustained notes, 4096 at channel reuse, and 4301 during release. After resetting the instrument, it replayed the earlier events and audio processing and discarded that output. Stereo PCM from the target to the end matched the continuous render sample for sample. A control that resent only the held notes and current pressure at the target differed.

<a id="ブロック分割を変えてmpeイベントの位置と波形を照合"></a>
## Compare MPE event positions and waveforms across block partitions

Offline runs in an independent DAW covered observed 256-frame and 480-frame callbacks. The three packets at project frame 4096 kept their order as their callback offset changed from 0 to 256. Both save and reopen captures at each size matched all ten packet positions and their order, the required preset and the decoded PCM. The new option refuses repeated block offsets as evidence of a changed partition. All 35 focused MPE tests passed.

<a id="ostfpから出力した順序で単一mpe音源を駆動"></a>
## Drive one MPE instrument in the order exported from OSTFP

A single CLAP instrument in an independent DAW received the frame positions and packet order exported from the reopened OSTFP. A silent audio item supported a 48 kHz offline render without importing MIDI. All ten events arrived, including Note Off, initial pressure and Note On in order at frame 4096. The required preset matched after save and reopen, and both decoded PCM captures were identical. The new mode refused a schedule with swapped packets. All 34 focused MPE tests passed.

<a id="単一mpeインスタンスで必須プリセットとノート別表現を照合"></a>
## Verify the required preset and per-note expression in one MPE instance

An independent DAW saved and reopened one MPE instrument instance after verifying its required external preset. All ten events matched in both captures, including overlapping notes of the same pitch on separate member channels and the same-frame release and initialization order. PCM before and after reopen was identical, with maximum error below 6.46e-8 against the independent waveform. The test used a fixture-specific event stage to preserve same-frame ordering.

<a id="復元したclap音源でノート別プレッシャーを再現"></a>
## Reproduce per-note pressure after restoring the CLAP instrument

The two overlapping notes of the same pitch went to separate instances restored from the same required preset. The independent DAW trace showed pressure arriving only for the first note at frame 3600. After the reference instrument update, PCM matched the reference that attenuated only the first note with maximum absolute error below 3.73e-9. PCM was identical after save and reopen. The control with both notes on one instance differed.

<a id="独立dawで必須プリセットを復元し保存再読込"></a>
## Recall the required preset in an independent DAW and verify native reopen

An independent DAW loaded the required preset. Its saved instrument state and the state saved after reopening in another process matched the original preset bytes. All 24,000 stereo Float32 frames at 48 kHz matched across reopen. A different gain produced a different control waveform, and the host rejected a preset for a different plug-in ID. Performance input used same-channel MIDI 1.0 notes.

<a id="必須プリセットのバイト列から参照音源を復元"></a>
## Recall the reference instrument from the required preset bytes

The mandatory preset was checked against both the declared hash and the saved instrument state before being sent to a CLAP reference host in a separate process. The 2,080 PCM frames with per-note expression matched the original. Missing bytes, a digest mismatch and a declared preset with different saved state were rejected before instrument loading.

<a id="必須プリセットを照合したdawprojectを独立dawで直接開く"></a>
## Directly open a DAWproject exported after required-preset verification

Moved the directly imported clip from frames 12,000–42,000 to the beginning and confirmed restoration through Undo and reopen in a separate process. Both channels of the 48 kHz stereo Float32 export matched the −3 dB reference with maximum error below 1.12e-8. Substituting a report from another OSTFP with the same WAV was rejected for differences in archive, receipt and preset.

<a id="必須プリセットを照合してdawprojectに引き継ぐ"></a>
## Verify a required preset and hand off the retained clip as DAWproject

Verified the external preset and handoff report, then exported the fallback WAV as a DAWproject clip at frames 12,000–42,000 at 48 kHz. An independent DAW saved the WAV on a sample track. PCM after reopening and moving the folder matched its initial export. The maximum difference from the source WAV was 355 PCM16 units. In a zero-start control, PCM also differed after reopening.

<a id="必須プリセット付きostfpの代替wavを別の実装で照合"></a>
## Verify an OSTFP fallback WAV with a required preset in a second implementation

Added a path that verifies a required external preset supplied by the host when opening an OSTFP, then exports the retained WAV. Missing or mismatching preset bytes are refused before creating a WAV. Python exported the audio and JavaScript reopened the same OSTFP and checked the archive, WAV, PCM and preset identities.

<a id="midi-ciの配布記録をos間で照合"></a>
## Compare MIDI-CI distribution captures across operating systems

The distribution job now rechecks the OSTFP and negotiation in each capture and compares the Score and event order. Two independent Windows runs checked the comparison path, with a synthetic OS label on the second run. Seven negative cases covering OS, commit, SDK version, file identity and duplicate evidence were refused. Actual results from all three operating systems await GitHub Actions.

<a id="保存したmidi-ciの試験結果を再照合"></a>
## Verify retained MIDI-CI test reports

The distribution job retains the OSTFP and MPE plan so the records can be checked without starting the reference responder. Windows x64 replay verified eleven session cases and four recovery cases. All seven alterations were rejected: wrong Score identity, missing case, event order, held notes, notification, retired MUID and traffic after a refusal.

<a id="midi-ciの接続と回復を配布検証に追加"></a>
## Check MIDI-CI connection and recovery in SDK distribution

The distribution job now uses the MPE plan from the installed SDK to check connection, playback stop and reconnection with a reference responder. Windows x64 local checks passed 31 Python tests, 11 session cases, four recovery cases and the WinMM parser CTest. GitHub Actions and dedicated MIDI hardware have yet to be tested.

<a id="配布用ソースzipから受入試験を再現"></a>
## Replay acceptance checks from the edition source ZIP

Added an Ubuntu distribution step that replays acceptance checks from the extracted source ZIP with installed Python and npm SDKs. It checks capability discovery, offline DSP, reference-host editing, Save, Undo and reopen, and verifies the evidence file hashes. All 2,963 file checksums matched in the source ZIP built from the current commit. The updated GitHub Actions step has yet to run.

<a id="midi-ciの応答からmpe経路を確定"></a>
## Confirm the MPE route from MIDI-CI replies

A separate reference responder exchanged MIDI-CI SysEx and confirmed profile availability, pressure support and channel allocation before generating OSTFP performance events. The resulting MIDI matched the live test fixture byte for byte. Ten refusal cases, including no response and mismatched allocation, generated no performance events. The example used known MUIDs. Physical Discovery remains to be verified.

The local cross-process check covered Discovery through performance delivery. It confirmed the destination and output path before sending. During playback, a profile withdrawal, resize or MUID invalidation stopped the remaining events. The check recorded which notes had already started. Reports for another channel still allowed all ten packets through.

The local reference link replaced the invalidated side's MUID, renegotiated the route and replayed from the beginning. It declined to restart without reset confirmation or when the peer returned its retired MUID. An independent CLAP reference instrument check reset the same two active notes, verifying silence, rejection of old Note Off messages and identical replay PCM.

Added a Windows WinMM adapter for MIDI-CI Discovery and MPE profile negotiation using explicitly named ports. Port enumeration, identity matching, SysEx bounds and timeouts were checked without opening hardware ports.

<a id="mpe音源のclap処理を計測"></a>
## Measure CLAP processing for the MPE instrument

The Windows x64 reference host measured 980 MPE CLAP process calls. Shared Debug CRT allocations, frees and process I/O were all zero during the calls. Calibration detected five allocations, five frees and one synchronous read. PCM matched across 257- and 509-frame partitions. Wrong-channel rejection and silence after reset also passed.

The reactivated instrument played via WASAPI in an independent DAW. With the ordering stage, all ten messages arrived as planned and the capture's peak error against the reference was below 6.4e-9. With the stage unavailable, the check found same-frame reordering and a waveform mismatch.

The independent DAW's CLAP instrument was timed at actual block sizes of 144 and 1024 frames. Maximum elapsed times were 0.285 ms and 0.154 ms, respectively, and all 1619 observed calls stayed within their block periods. Both configurations matched all ten events and their positions, and the captured PCM was identical.

<a id="mpe音源なしでostfpの保存レンダーを再生"></a>
## Play an OSTFP retained render without the MPE instrument

The captured MPE playback was aligned to a linear audition Score and bound along with instrument state by the Track Freeze draft. Python and JavaScript SDK 1.0.0 produced identical frozen ZIPs, and the handoff refused altered Score or instrument state. An FX-free DAW track saved and reopened the recovered WAV, and all 10,240 stereo samples at 48 kHz matched frame for frame.

MIDI was regenerated from the unfrozen Score and passed to the DAW with the preserved gain-0.5 state. The newly loaded CLAP instrument received all ten messages before and after reopen and produced the same PCM as the frozen WAV. The candidate unfreeze ZIPs from the Python and JavaScript SDKs matched.

<a id="mpeの同一フレーム内の順序を保つdaw経路を検証"></a>
## Verify an independent DAW path that preserves same-frame MPE order

An independent DAW MIDI stage delivered Note Off, pressure initialization and Note On to the CLAP instrument in the planned order at frame 4096. The MIDI file was unchanged. All ten messages matched before and after reopen, and decoded PCM was identical. Peak error against the reference waveform was below 7e-8. The acceptance checker now verifies both traces and WAVs together.

An OSTFP with the same Score bound instrument state carrying gain 0.5. A local bridge passed the SDK-verified bytes into the native DAW project. On reopen, the setting and all events matched, and PCM matched the reference at gain 0.5. The checker rejected a default-gain comparison, a different instrument ID and an altered state member.

<a id="独立dawでmpeチャンネル再利用時の順序を検証"></a>
## Verify MPE channel reuse order in an independent DAW

A second Windows x64 DAW delivered all ten MPE messages on the expected channels and frames both before and after reopening. At frame 4096 it moved zero pressure ahead of Note Off. PCM matched across the two renders and first diverged from the reference at that frame. The acceptance scripts now export the MIDI fixture for DAW import and compare event order and waveform.

The control delayed initialization and Note On of the next note by one frame. In the same DAW all ten messages matched the control plan before and after reopening, and the waveform peak error was below 7e-8.

<a id="mpeの保存済みプランをclap参照音源で再生"></a>
## Replayed the saved MPE plan through the CLAP reference instrument

The CLAP reference instrument processed notes delivered on distinct member channels 2 and 3. Overlapping same-pitch notes, pressure scoped to one note and the release during channel reuse matched the OSTFP plan and three reference voices. Windows x64 produced identical PCM with 257- and 509-frame partitions, rejected a collapsed-channel block and reset an active note to silence.

<a id="mpeの保存チャンネルとclapの受信チャンネルを照合"></a>
## Checked saved MPE channels against the CLAP input

The same MPE MIDI fixture was imported, saved and reopened in an independent DAW. Its saved project retained MIDI channels 2 and 3, while the internal CLAP path sent the notes and pressure on channel 1. The new comparison detects channel, order and timing changes against the original OSTFP. In the FluidSynth control the channel outside the pressure target was unchanged.

<a id="vst3参照音源の処理コールバックを計測"></a>
## Measured the VST3 reference instrument process callback

The Windows x64 reference host measured 1,586 VST3 calls with overlapping notes and note-specific expression. It observed no shared Debug CRT allocations, frees or process I/O. Controls detected five allocations, five frees and one synchronous read. PCM was also verified at 44.1 and 48 kHz. Measurement on an independent DAW's audio thread remains pending.

<a id="保存ノートとvst3イベントを受入前に照合"></a>
## Checked VST3 events against saved notes before acceptance

The VST3 event capture can now be bound to saved notes and WAVs, with diagnostics for onset, release, channel and the target of pressure or Volume. In four Windows x64 captures, the first Note On arrived at frame 1 instead of saved frame 0. The separate-instance waveforms passed, and the event check detected the one-frame difference.

<a id="vst3のリアルタイム再生を書き出しと照合"></a>
## Compared VST3 live playback against export

Four 48 kHz cases ran in an independent Windows x64 DAW. VST3 events matched the export on the project timeline, and waveform-aligned WASAPI PCM matched exactly. Early release and Poly Pressure to the second note also occurred in live playback. The event comparison checks time, address, value and processing outcome, and retains VST3 process modes and trace hashes.

<a id="vst3の受信記録で早期消音とプレッシャーの対象を確認"></a>
## Observed early release and the pressure target at VST3 input

The independent DAW delivered the first Note Off at frame 2400 and Poly Pressure for the second note at 3600. The reference instrument now applies linear gain to the note named by the explicit ID. In the repeat test the PCM changed from frame 3600 and the later Note Off arrived. A host route that delivers the expression to the first note remains to be verified.

<a id="vst3参照音源を読み込んで保存と再読込を検証"></a>
## Verified VST3 reference instrument loading, save and reopen

A Windows build adds a VST3 instrument module. The reference host sends same-pitch notes and note-specific Volume through a VST3 event list and checks PCM. In an independent DAW all six configurations matched PCM after save and reopen. The two single-instance cases exposed early release. The separate-instance control matched the sum of the VST3 solo waveforms within tolerance.

<a id="vst3のノートidと音量表現をportable-dspへ接続"></a>
## Connecting VST3 note IDs and Volume expression to Portable DSP

A reference example now passes VST3 events to the existing Portable DSP instrument. It distinguishes same-pitch notes by ID and compares targeted Volume and independent release with two separately generated voices. Windows x64 passed at 44.1 and 48 kHz with 257- and 509-frame blocks. The tests also confirmed rejection of missing and duplicate IDs and unsupported expression, and retention of PCM and voice state after failure.

<a id="clap参照音源のコールバック内メモリーとioを検証"></a>
## Measured heap and I/O in the CLAP reference instrument callback

The Windows x64 Debug build ran a 48 kHz overlap fixture with note-specific volume and cancellation. Controls detected five module CRT allocations, five frees and one synchronous read. Across 599 processing callbacks, the measured CRT allocations, frees and process I/O were all zero. PCM matched across repeated renders. Measurements inside an independent DAW callback remain pending.

<a id="リアルタイムのclapノートを再生位置で照合"></a>
## Compared real-time CLAP notes against the playhead

The CLAP seconds timeline was used to compare events with saved notes independently of the first Note On. Four Windows x64 playback cases at 48 kHz repeated the early release and expression-target results of offline export. The separate-instance control passed. Waveform-aligned WASAPI process capture matched the offline PCM exactly in all four cases.

<a id="保存ノートとclap受信記録を受入試験で照合"></a>
## Comparing saved notes with CLAP reception in acceptance tests

The saved-note and WAV comparison now accepts a CLAP capture. It returns machine-readable diagnostics for each instrument's timing, note IDs, channels and expression targets during a note's lifetime. Windows x64 captures detected early release and changed channels on a single instance. The separate-instance control passed. This change adds no public SDK API or file format.

<a id="clap音源に届くノートidと消音位置を照合"></a>
## Checked CLAP note IDs and release positions

In an independent Windows x64 DAW, overlapping A4 notes sent to one instance produced the first Note Off at frame 2400, together with the second Note On. All four events used channel 0 even with separate saved MIDI channels. Each separate instance received a 4800-frame gate. All three reopened PCM exports matched the non-tracing build exactly. In a separate test, Poly Pressure saved on channel 0 reached the second CLAP note ID. Next, verify an independent host path that preserves both the overlap and per-note expression.

<a id="保存したdawのノートと再読込後の出音を照合"></a>
## Check saved DAW notes against playback after reopening

An independent DAW saved and reopened three configurations: one channel, separate channels and separate instances. The saved project and reopened observations agreed on the notes' timing and channels. The tested MIDI 1.0 poly pressure retained its channel and pitch. The saved observations did not expose distinct note IDs, and the early release recurred on one instance.

<a id="音源の保存と再読込をノートidとpcmで照合"></a>
## Check instrument save and recall against note IDs and PCM

The installed SDK acceptance matrix now restores CLAP instrument state from OSTFP in a fresh process. It retains the original and recalled PCM, note plan and external preset for JavaScript verification against the score. If MIDI 1.0 on a shared channel cannot identify one of the notes, the capture reports the event and affected notes.

<a id="代替音声のディレイテンポ変更と素材オフセットを照合"></a>
## Check retained audio with delay, tempo changes and media offsets

Three cases now run in the installed SDK acceptance matrix. The media offset case checks timeline, input asset, retained asset and compensated graph frame ranges separately. Its PCM, verified by the Windows media reader, was also matched against a previous Transit save and reopen observation and WASAPI capture.

<a id="配布sdkで代替音声と再生区間の拒否を照合"></a>
## Check retained audio and coverage refusal with installed SDK packages

The adoption suite adds a retained-audio replay and a refusal for a playback range one tick longer. The installed Python wheel and npm package check the original OSTFP, report, saved WAV and reproduced PCM. A range mismatch returns a reason and the verification confirms that no output WAV was created.

<a id="ostfp付随文書の受入記録を保存ファイルから再照合"></a>
## Recheck OSTFP companion acceptance from saved artifacts

Saved acceptance results can now be rechecked without starting a Tool or host. Replay works after moving the evidence and checks requests, original OSTFP archives, attachments, save, reopen, and Undo results. The distribution workflow rechecks the three platform captures in a separate job and records JSON results.

<a id="ostfpの付随文書と同時編集を受入試験で再現"></a>
## Reproduce companion and concurrent OSTFP edits in acceptance checks

The acceptance check builds test OSTFP archives from the published examples. The JavaScript and Python reference hosts verify save, reopen, Undo, preservation of the attachment, and rejection after a concurrent save. The Python framed example checks companion documents and the selection before starting the Tool. If a different revision is saved while the connection opens, the host stops before requesting a proposal.

<a id="音階編集とノート分割の提案前にostfpを照合"></a>
## Check OSTFP before requesting scale edits and note splits

The shared SDK API checks companion documents for velocity, scale and note split edits. When a package contains active Expression, the reference hosts return the member path and reason. For note splits they also check source restrictions known in advance, such as the presence of lyrics.

<a id="ostfpの付随文書をostf-toolsの編集前に照合"></a>
## Check OSTFP companion documents before an OSTF Tools edit

The SDK checks dependencies before editing note velocity. The JavaScript and Python reference hosts used the same request with an OSTFP containing a simple Production route and a bound attachment. They verified save and reopen, exact attachment bytes, and full restoration of the original OSTFP with Undo. A package with active Expression returns the member path and reason before requesting a proposal. Thirteen preflight tests passed. Both reference hosts now run the same check and stop before contacting the Tool, keeping the project and Undo state intact.

<a id="ostf-toolsの編集前に選択範囲と能力を照合"></a>
## Check selection and capabilities before OSTF Tools editing

The example checks the project SHA-256 at selection time, the target, revision 1 and host features for standalone Core and score-only OSTFP. It refuses changed source, unresolved notes and withdrawn live capabilities before requesting a proposal. It shares the reference host input builder and SDK request encoder, making it possible to verify the request hash while preserving the project bytes.

<a id="ホストの事前照会で共有モードのレート変換を判定"></a>
## Check shared-mode conversion during host preflight

The observation reports graph version, C ABI version, client and mix rates, and measured block sizes independently. When rate preservation is required, the measured conversion from 44.1 to 48 kHz is refused, while 48 kHz in a 48 kHz mix satisfies this requirement. Missing evidence requires a check. Host callback verification, offline rendering and exact source preservation are assessed independently.

<a id="既知pcmでwindows共有モードのレート変換を照合"></a>
## Check Windows shared-mode rate conversion against known PCM

A WASAPI control independent of the DAW used 48 kHz or 44.1 kHz for the client and capture, with a default endpoint mix at 48 kHz. At 48 kHz, all 96,000 frames matched exactly. At 44.1 kHz, shared-mode conversion was active and the PCM matched before submission, but the captured output differed. Two runs had the same first difference, and capture and diagnostic hashes were recorded. The DAW's chosen playback format requires separate measurement.

<a id="441-khzの実再生で書き出しとの差を測定"></a>
## Measure 44.1 kHz playback against the export

The saved 44.1 kHz session played to MiniFuse 4 with WASAPI also set to capture at 44.1 kHz. The capture had zero discontinuities and timestamp errors. After integer-frame alignment the maximum absolute error was about 0.00116, and the checker reported the playback mismatch. Offline equality across saving, Undo and reopening was verified separately.

<a id="独立dawの実再生を書き出しと照合"></a>
## Compare independent DAW playback with its export

We opened the upgraded DAWproject directly, reopened the native save and selected MiniFuse 4 as the output. The WASAPI process capture matched all 43,000 frames of the 48 kHz stereo export. A one-frame alignment error was rejected, and the capture had zero discontinuities or timestamp errors. The measurement scope was digital process playback.

<a id="旧dawprojectのトラック参照を移し直接読み込みを検証"></a>
## Move the legacy DAWproject track reference and verify direct import

The receiving DAW omitted the clip because the legacy archive stored its track reference on Clips. The upgrade example moves the reference onto the parent Lanes while preserving audio and metadata. The DAW opened the upgraded archive directly, and clip ranges and export were verified after moving, Undo and reopening. Direct import opened a 48 kHz session even when the preceding session used 44.1 kHz.

<a id="独立dawで代替音声を変換しundoと再読込を検証"></a>
## Verify converted retained audio, Undo and reopen in an independent DAW

An independent DAW imported the verified 48 kHz asset into a 44.1 kHz session. It kept the 0.25 second start and rounded up the end to retain 27,563 frames. The exports before saving, after undoing a move and after reopening matched exactly, with silence on both sides. The example compares both channels with the saved converted asset. The original OSTFP, DAWproject and WAV stayed byte-identical.

<a id="代替音声を441-khzの受信側で再生"></a>
## Play retained audio at 44.1 kHz in the receiver

The receiver opened the 48 kHz asset and resampled it to 44.1 kHz in Chrome Web Audio. The clip still began at 0.25 seconds and the fractional end frame was dropped. All 27,562 samples matched between the resampled and scheduled clip, with silence on both sides. The original PCM16 comparison also passed at 48 kHz. A substituted asset was refused before playback.

<a id="代替音声の長さを再読込したスコアと照合"></a>
## Compare retained audio length with the reopened Score

The retained WAV path now compares Source Ticks with audio frames even when the host skips DSP replay. If the tempo changes while the document and asset hashes remain valid, the host refuses export when the stored WAV length no longer agrees. The diagnostic names the alternative and coverage field and reports the Score and asset frame ranges. JavaScript independently recomputes the positions from the Score.

<a id="ノート単位の表現と音源の設定をostfpで引き継ぐ"></a>
## Transfer note expression and instrument state with OSTFP

The reference host played overlapping notes and applied pressure to one voice, then saved the gain 0.5 state in an OSTFP. A separate process restored the native CLAP instrument and rebuilt events from the score. The 2080 frames at 48 kHz and state bytes matched the original. It refused another instrument ID and an unsupported state version. It detected an altered asset before opening the instrument. Python and JavaScript verified the package, and the original MIDI instrument path passed.

<a id="同音高ノートの強弱をwavで検証"></a>
## Verify same-pitch note expression with WAV exports

Added a WAV comparison that attenuates only the first note at frame 3600. It detects expression lost after saving, applied to both notes, or applied to the wrong note. The Windows C ABI generated identical reference WAVs with 257- and 509-frame blocks. The independent CLAP Validator reported 34 successes and 10 skips. Targeted expression and save/reopen in a DAW still need verification.

<a id="独立dawで同音高ノートの消音とプリセット復元を検証"></a>
## Overlapping A4 notes on one CLAP instance in the Windows x64 DAW both ended at the first note's release. This also happened on separate MIDI channels. Native reload and process-scoped WASAPI playback reproduced the waveform. With separate instances, the output matched the sum of the solo waveforms with maximum absolute error 7.46 × 10⁻⁹. A native preset at gain 0.5 was recalled after changing it to 0.75, and the saved state bytes and reopened waveform matched. A reusable WAV checker is available for other hosts.

Verify overlapping note release and preset recall in an independent DAW

<a id="独立dawでvst3サイドチェインとプリセットを復元"></a>
## Restore a VST3 sidechain and preset in an independent DAW

The VST3 reference plug-in now accepts the stereo program input and output with a mono detector requested by the independent DAW. The existing mono path was checked again. All 512 frames at 48 kHz matched the reference after native reopen and after undoing the route removal. A preset saved at gain 0.5 was recalled after changing the gain to 0.75. Both a fresh export and WASAPI process playback matched the expected waveform exactly.

<a id="vst3とclapで共有する検出音と比較用wavを追加"></a>
## Add shared detector and comparison WAVs for VST3 and CLAP

The same OSTFP can now produce 48 kHz WAVs for the mono detector and each format’s program input and expected output. All 512-frame files were checked against the reference host PCM. An independent DAW’s single-module scanner discovered the VST3. Converting the Windows COM-order TUID produced the canonical class ID used in the specification. The wrong class was rejected, and both SDKs checked auxiliary versus main input and mono versus stereo mismatches. The DAW was still scanning installed plug-ins, so native VST3 save and reopen remain unverified.
