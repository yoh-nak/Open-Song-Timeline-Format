<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-024.md)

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

[All entries](PROGRESS.md) · 2301–2400

<a id="sdkからサイドチェーンの接続ゲインを保存する"></a>
## Save a sidechain connection gain through the SDK

TypeScript and Python gained an API for changing an OSTFP sidechain connection gain. The Windows check compared every member from both SDKs. Native CLAP reopened the edit and matched an independent calculation over 4,500 frames. The next check runs the same edit in the three GitHub reference jobs. The formal release remains on hold.

<a id="保存したサイドチェーンの接続ゲインを編集する"></a>
## Edit the saved sidechain connection gain

The Windows reference host saved a detector connection gain reduction of about 6.02 dB. Reopening halved the detector amplitude and the CLAP output matched an independent calculation. Score, WAV and plug-in state bytes were preserved. Stale revisions and edits targeting a different device were refused. Formal release remains on hold.

<a id="clapサイドチェーンの再生結果をos間で照合する"></a>
## Compare CLAP sidechain replay across operating systems

The GitHub Linux evidence and local Windows evidence were compared. All 4,500 stereo frames matched byte for byte before editing, after saving and after the adapter reopened. Saved content and routing matched as well. A CI job now gathers and compares results from all three operating systems. Formal release remains on hold.

<a id="clapの保存と再読込を3つのosで共通検証する"></a>
## Share CLAP Save and Reopen checks across three operating systems

The same checker for the reference replay and adapter Save and Reopen is wired into Linux, macOS and Windows CI. The shared check passed locally on Windows and exported the saved OSTFP, 4,500 PCM frames, routing observation and receipt. GitHub will run the new checks on the other operating systems. Formal release remains on hold.

<a id="clapの保存と再読込をホストアダプターで自動実行する"></a>
## Run CLAP Save and Reopen through a host adapter

On Windows the JavaScript reference adapter ran separately for Save and Reopen. The checker compared the saved OSTFP, 4,500 PCM frames and routing observation, and refused an adapter that changed the input copy. GitHub conformance now exports the run results. Formal release remains on hold.

<a id="ホストによるostfpの保存と再読込を照合する"></a>
## Verify a host's OSTFP save and reopened capture

The Windows reference test reopened a saved OSTFP with reordered ZIP members and verified that the submitted archive and 4,500 PCM frames matched the expected CLAP edit. It refused audio from before the edit and a save containing an unrelated mixer gain change. Formal release remains on hold.

<a id="clapの変更前と保存後を別プロセスで照合する"></a>
## Compare CLAP before and after save in separate processes

The Windows reference host edited threshold and ratio through OSTF Tools and saved the state in OSTFP. A fresh process reopened the file. Both captures matched the expected audio for all 4,500 frames, and the sidechain connection and audio assets were preserved. The checker rejected the original audio or receipt presented as the saved result. Formal release remains on hold.

<a id="clapの実ポートと素材参照を接続記録で照合する"></a>
## Compare the live CLAP port and audio inputs in a routing observation

On Windows, the JavaScript reference host opened CLAP and recorded the detector port it used, the source, state, both WAV slices and the resulting PCM. The checker compared the observation with OSTFP and rejected a different port, target, audio slice or capture identity even with unchanged PCM. Formal release remains on hold.

<a id="ホストのclap出力と入力ostfpを照合記録に残す"></a>
## Record CLAP host output and input OSTFP in a capture receipt

The Windows run captured output from the JavaScript reference host and generated a comparison receipt with the host name, build, input OSTFP and PCM identities. Rechecking rejected a different input archive and an edited receipt claiming routing restoration. The receipt records the PCM match and leaves internal DAW routing unverified. Formal release remains on hold.

<a id="第三者ホスト向けにclap再生の検証セットを出力する"></a>
## Export a CLAP replay fixture for external hosts

The Windows reference host exported the input OSTFP, reference PCM and receipt. Without starting a plug-in, the checker resolved the saved route and assets and compared 4,500 frames with an independent calculation. It rejected modified PCM even after its digest was refreshed. The GitHub check now exports the reference bundle. Formal release remains on hold.

<a id="clap不在時の3つの方針を照合する"></a>
## Verify three unavailable CLAP policies

The Windows reference host verified dry input, silence and suspended preview under their saved policies. Same-name candidates with a different ID or with the same ID in another format were left unselected. The Score title edit retained state and routing in each case. Loading the original CLAP effect reproduced the same processed audio. Seven state regression tests passed. Formal release remains on hold.

<a id="clapが利用できない環境でostfpを編集する"></a>
## Edit an OSTFP while CLAP is unavailable

The Windows reference host reported the missing plug-in and previewed the dry program under the saved bypass policy. Editing the Score title and saving OSTFP retained plug-in state, routing and audio assets. A fresh CLAP process reproduced the original processed audio sample for sample. Seven state regression tests passed. Formal release remains on hold.

<a id="javascriptとpythonで同じclap入力を復元する"></a>
## Restore the same CLAP inputs with JavaScript and Python

On Windows, both SDKs independently resolved the program and detector WAV slices from the same OSTFP. The connection and input slices agreed, and 4,500 frames of stereo output from separate CLAP processes matched byte for byte. Seven state regression tests passed. Formal release remains on hold.

<a id="clapの主入力と検出入力を別々の素材から復元する"></a>
## Restore CLAP program and detector inputs from separate assets

The Windows reference host restored 4,500 frames from the stereo and mono WAV assets in OSTFP, each with a different saved offset. With different waveforms on the left and right, whole-block and split-block processing matched sample for sample. Both channels returned to the saved program input after release. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="clapサイドチェーンのリリースを複数ブロックで照合する"></a>
## Verify the CLAP sidechain release across processing blocks

The Windows reference host read 4,500 detector frames from a saved WAV region. Splitting at the first silent detector frame and processing the rest in 127-frame blocks matched the single-block result sample for sample. Both channels matched an independent calculation during attenuation and recovery, and returned to the original level. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="clapサイドチェーンのフェーダーとミュートを照合する"></a>
## Verify CLAP sidechain fader and mute settings

The Windows reference host reopened six OSTFP files and compared pre-fader, post-fader and route gain using both output channels. Following mute silenced the detector. The signal remained when mute following was off, and a disabled route also sent silence. Seven state regression tests passed. Formal release remains on hold.

<a id="保存したclapサイドチェーンの入力を復元する"></a>
## Restore the saved CLAP sidechain input

The Windows reference host resolved one mono WAV frame from the OSTFP connection and resource binding and sent it to the live CLAP port. It rejected a port ID mismatch and supplied silence to the unconnected instance. It checked output after save and Undo. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="clapサイドチェーンの設定をostfpで再現する"></a>
## Restore CLAP sidechain settings from OSTFP

The Windows reference host identified two CLAP instances on one mixer channel by device ID and saved the edited instance to OSTFP. Fresh processes reproduced each instance's settings and audio output. The score, WAV and peer state were preserved byte for byte, and Undo restored the original ZIP. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="ostf-toolsからclapサイドチェーンを操作する"></a>
## Control the CLAP sidechain through OSTF Tools

The Windows reference host read threshold and ratio from the loaded CLAP compressor and exposed them in the OSTF Tools catalog. Preview preserved settings and audio. Applying and undoing the selected parameter changed reduction between 9 dB and 13.5 dB with an active detector. A silent detector passed the main input through. All 15 CLAP tests passed. Formal release remains on hold.

<a id="clapサイドチェーンの処理中に設定を読み込む"></a>
## Recall CLAP sidechain settings during processing

The Windows reference host loaded the same saved settings while processing audio. Automation produced 3 dB of reduction in the active block, and the recalled settings produced 6 dB in the next block. The host received a rescan and read the recalled values. All 15 CLAP tests passed. Formal release remains on hold.

<a id="clapサイドチェーンを別インスタンスで再現する"></a>
## Replay CLAP sidechain settings in a fresh instance

The Windows reference host loaded saved threshold and ratio settings into a fresh CLAP instance. With the same main input and key, both instances matched direct C++ processing sample for sample across whole and split blocks. All 15 CLAP tests passed. Formal release remains on hold.

<a id="clapサイドチェーンのしきい値と比率を調整する"></a>
## Adjust threshold and ratio in the CLAP sidechain

The CLAP host can access threshold and ratio. Changes take effect at the requested sample frame and preserve the detector envelope. The reference host verified state save and recall, multiple changes at one position and unchanged settings after a failed block. The formal release remains on hold.

<a id="clapホストでサイドチェーンを試す"></a>
## Try a sidechain in the CLAP reference host

Added a Portable DSP CLAP example with a stereo main input and a mono detector input. The reference host checked detector-driven gain, block splitting, in-place processing and rejection of invalid connections against the direct C++ processor. The formal release remains on hold.

<a id="2本のwavでサイドチェーンを実行する"></a>
## Run a sidechain with two WAV files

The standalone WAV compressor can use separate program and detector files. Windows verified mixed PCM16 and PCM24 inputs, identical output at different block sizes, and rejection of mismatched sample rates, frame counts and a truncated detector WAV. The formal release remains on hold.

<a id="pythonからサイドチェーンを使う"></a>
## Use an external sidechain from Python

Added interleaved and planar external sidechain processing to the standalone Portable DSP Python compressor. Windows verified layout switching against uninterrupted processing, state preservation for invalid routing and continued ordinary compression on an older DLL. The formal release remains on hold.

<a id="c-abiからサイドチェーンを使う"></a>
## Use an external sidechain through the C ABI

Added interleaved and planar external sidechain processing to Portable DSP C ABI 1 with capability IDs. On Windows, the independent C example matched uninterrupted processing across layouts and preserved state after invalid or overlapping inputs. The formal release remains on hold.

<a id="チャンネル別バッファーでサイドチェーンを使う"></a>
## Use channel-separated buffers for sidechain processing

The Portable DSP C++ compressor now accepts channel-separated program and detector buffers. On Windows a mid-stream change from interleaved to separate channels matched a single interleaved run. Overlapping detector and output buffers and invalid samples were refused with audio and state intact. The formal release remains on hold.

<a id="独立cコンプレッサーでサイドチェーンを使う"></a>
## Use a sidechain in the standalone C++ compressor

Added support for ducking program audio using a separate mono or stereo detector in the Portable DSP C++ compressor. Windows verified identical results across split blocks while changing the detector from mono to stereo. Invalid input preserved both audio and state. The formal release remains on hold.

<a id="ostfpの処理前後を同じ時間軸で比較する"></a>
## Compare saved OSTFP audio before and after processing

Added an example that measures the WAV bound in OSTFP and the rendered WAV on matching 384-frame windows. On Windows, independent calculations agreed with both files' peaks and RMS over all 176 windows. The SVG uses common time and amplitude scales. The JSON records measurements and file SHA-256 hashes. The formal release remains on hold.

<a id="ostfpの再現音をwavで試聴する"></a>
## Listen to the saved OSTFP render as WAV

The example now writes a PCM24 `output.wav` after reopening and rendering the OSTFP. On Windows, every sample matched JavaScript's render and an independent WAV inspector agreed over 176 windows of 384 frames. The checker caught an altered WAV even with its recorded hash updated. The formal release remains on hold.

<a id="同梱wavから両sdkが独立にpcmを読み込む"></a>
## Decode the packaged WAV independently in each SDK

JavaScript now also resolves the OSTFP Core resource and decodes the packaged PCM24 WAV to Float64 input. On Windows both SDKs produced byte-identical inputs and outputs. The comparison refused modified input evidence, a PCM16 substitution and a missing Core resource binding. The formal release remains on hold.

<a id="試聴wavとエフェクトをostfpから再現する"></a>
## Reproduce the audition WAV and effects from OSTFP

Added an example that saves the audition WAV, an 880 Hz high-pass and linear gain of 0.5 in one OSTFP. On Windows the Python and JavaScript Float64 outputs matched byte for byte over 67,584 stereo frames, and the largest difference from standalone WAV processing was one PCM24 code. Both package checks reported no diagnostics. The same comparison was added to GitHub Actions on Linux. The formal release remains on hold.

<a id="試聴wavのハイパスとゲインを実測で照合する"></a>
## Verify high-pass and gain on the audition WAV

The CLAP audition WAV was processed with an 880 Hz high-pass and 0.5 linear gain, then measured on one aligned axis before and after. On Windows, the final A4 output RMS was 22.28% of the input, versus 22.35% calculated. The formal release remains on hold.

<a id="ノート図とwavの実測ピークを同じ軸で確認する"></a>
## Compare the note timeline and measured WAV peaks on one axis

The audition measures the maximum absolute PCM24 sample in every 384-frame window and plots it on the note timeline. An independent WAV inspector agreed with all 176 windows on Windows, including the silence after the chord and after the final choke. The formal release remains on hold.

<a id="試聴版のノートイベントをフレーム軸で図示する"></a>
## Draw the audition note events on a frame timeline

The comparison now draws an SVG of note starts, pitch and gain changes, releases and chokes from the WAV note program. The manual includes the audition figure, and GitHub checks regenerate and compare it. The formal release remains on hold.

<a id="clapとc-abiの演奏を試聴できる長さに伸ばす"></a>
## Extend the CLAP and C ABI performance for listening

The 1.408-second audition extends the note timings. The 67,584 stereo frames rendered by CLAP and the C ABI on Windows produced identical WAV files in PCM16 and PCM24. The formal release remains on hold.

<a id="clapとc-abiで同じ演奏をwavにする"></a>
## Render the same performance to WAV with CLAP and the C ABI

CLAP and the C ABI rendered the same 640-frame performance with different block sizes. The events included gain and pitch changes while notes were sounding and a choke. On Windows every sample in both channels matched in PCM16 and PCM24. The formal release remains on hold.

<a id="clapのブロック分割と終了通知の再送を照合する"></a>
## Compare CLAP block layouts and note-end retries

The same 640 frames are partitioned in three ways to compare both audio channels and five end notifications. An additional run temporarily rejects one of two simultaneous notifications and verifies that only that notification is delivered in the next block. The test code rejected by GCC and MSVC in the preceding GitHub run was also corrected. The formal release remains on hold.

<a id="ノートオンと同時のclap演奏表現を検証する"></a>
## Check CLAP expression on the note-on frame

Pitch and volume on the same frame determine the initial pitch and attack regardless of event order. The reference host compared one 64-frame block with 16- and 48-frame blocks and confirmed two end notifications on the same frame. The formal release remains on hold.

<a id="clapノートidで同じキーの重なりを区別する"></a>
## Distinguish notes on the same key by CLAP note ID

The eight-voice reference instrument uses native CLAP note events. The reference host checked separate tuning and volume on two notes sharing a key, and verified that release and choke notifications return the original note ID. The formal release remains on hold.

<a id="clap参照音源で一音の音程を変更する"></a>
## Retune one note in the CLAP reference instrument

The monophonic and eight-voice CLAP reference instruments now accept a semitone offset for a held note. The Windows tests verified interaction with channel pitch bend, isolation of the same key on another channel, reset at note-on and rollback when a block contains an invalid value. The formal release remains on hold.

<a id="和音の一音に演奏表現を適用する"></a>
## Apply expression to one note in a chord

The WAV example changes the gain and retunes the held E4 to F4. On Windows, the independent C++ and C ABI renders used different block boundaries and agreed within one PCM code across all 49,152 stereo frames in PCM16 and PCM24. The formal release remains on hold.

<a id="独立cとc-abiの和音wavを比較する"></a>
## Compare the independent C++ and C ABI chord WAVs

On Windows, both renderers wrote the same three-note chord. All 49,152 stereo frames in PCM16 and PCM24 agreed within one PCM code. The three OS checks using the source ZIP include this comparison. Hosted results are pending. The formal release remains on hold.

<a id="独立cの和音をpcm24でも書き出す"></a>
## Export packed PCM24 from the standalone C++ chord example

The chord example now offers packed 24-bit PCM. The same performance is read back from PCM16 and PCM24 and checked for frame count, note positions and a small sample that rounds to zero in PCM16. Formal release is on hold.

<a id="配布zipから和音とwavツールの試験を実行する"></a>
## The Linux, macOS and Windows source ZIP jobs confirm that the chord WAV and WAV tool tests are both registered in the standalone example built against the installed library. Formal release is on hold.

Run the chord and WAV tool tests from the source ZIP

<a id="独立cの和音サンプルから再生用wavを書き出す"></a>
## Export a playable WAV from the standalone C++ chord example

The chord example writes a 48 kHz stereo PCM16 WAV and shares header writing and exclusive output creation with the existing WAV tool. The test reads the output back to verify note positions, silence after releases and preservation of an existing file. Formal release is on hold.

<a id="独立cの和音サンプルでボイスプールの分割処理を照合する"></a>
## Compare voice pool block partitions in the standalone C++ chord example

The chord example feeds its events to the voice pool in one block and in blocks of 8 and 17 frames. Events on a boundary go into the next block. The result is compared sample by sample with a mix of individual voices. Formal release is on hold.

<a id="clap参照ホストをwindows標準の検索パスで起動する"></a>
## Run the CLAP reference host with only the Windows system search path

The MinGW CLAP reference host now links its compiler runtime statically. Run the reference host and the independent validator with only Windows system directories in the search path. Formal release is on hold.

<a id="先読みリミッターのブロック分割を照合する"></a>
## Compare lookahead limiter block partitions

The CLAP reference host divides stereo input at 48 kHz and 44.1 kHz into regular and uneven blocks, then compares the output sample by sample. It also checks processing with the same input and output buffer. Formal release is on hold.

<a id="試聴結果と計測svgに拍子変更を示す"></a>
## Show meter changes in audition results and measurement SVGs

The score clock reports the Source Tick and exact audio-frame position of each meter change in the excerpt. The measurement SVG labels the new time signature and shares a marker with a tempo change at the same position. Formal release is on hold.

<a id="拍子が変わるスコアを小節番号で試聴する"></a>
## Audition numbered bars in a score with meter changes

When meter changes fall on bar boundaries, the audition resolves ordinal or displayed bar numbers. The 6/8 to 4/4 test compares these intervals with explicit Source Tick selection. Formal release is on hold.

<a id="拍子が変わるスコアをsource-tickで区間試聴する"></a>
## Audition an excerpt by Source Tick in a score with meter changes

Direct and MCP auditions accept start and end Source Ticks. They require notes to fit inside the interval and use the tempo map to calculate audio frames. Formal release is on hold.

<a id="試聴wavのヘッダーと最終フレームを検査する"></a>
## Check the audition WAV header and final frame

After rendering a phrase audition, the client opens the WAV and checks its header format and frame count. It reads the final PCM frame to detect a truncated file even when the header gives the correct frame count. Formal release is on hold.

<a id="試聴wavの応答を要求した形式と照合する"></a>
## Check the audition WAV receipt against the requested format

The phrase audition client checks the WAV name, frame count, sample rate, channel count and PCM bit depth in the reply. A mismatch is an error and stops a comparison before the next render. The tests also accept the legacy PCM16 receipt that omits bit depth. Formal release is on hold.

<a id="指定したクリップを含むostfpを再読込して試聴する"></a>
## Reopen and audition an OSTFP with a reserved Clip

The new test generates the second bar of a 6/8 arrangement into a Clip spanning two bars, saves the OSTFP and reopens it. It checks that the audition events and PCM24 WAV match the regular Clip layout and that routing and the attachment survive the save. Formal release is on hold.

<a id="後続小節で指定したクリップを自動選択から外す"></a>
## Reserve Clips assigned to later bars

In the four-bar composer, automatic selection skips Clips explicitly assigned to later bars. It chooses another empty Clip under the usual rules, or reports the affected bar and Track when all candidates are reserved. Formal release is on hold.

<a id="生成先クリップの重複を作曲前に検出する"></a>
## Detect duplicate target Clips before composing

When a part in the four-bar composition example specifies the same Clip ID twice, the example reports the part and the affected bars before composing. The new test checks that both standalone Core and OSTFP reject the duplicate for a Clip spanning two bars and preserve the input bytes. Formal release is on hold.

<a id="作曲前に各小節の候補クリップを確認する"></a>
## List eligible clips for each bar before composing

Added `--list-clips` in both SDKs' offline composition examples. It lists eligible Clip IDs on the selected Tracks and the Source Tick range per bar. On Windows, both standalone Core and OSTFP returned the same list, excluded disabled Clips and preserved the input bytes. Formal release is on hold.

<a id="4小節の作曲で生成先クリップidを指定する"></a>
## Select target Clip IDs for four-bar composition

Both offline composition examples accept per-bar targets from a `--clip-map` JSON file and validate the selected Clips. Unspecified bars use the regular selection rules. Core and OSTFP tests checked the chosen targets and verified that an out-of-bar selection creates no output. The formal release remains on hold.

<a id="作曲例が条件を満たす空クリップを選ぶようにする"></a>
## Select an eligible empty Clip in the composition example

Both composer examples now require the preferred Clip to be enabled, empty and cover the complete bar. They use a unique eligible fallback on the same Track and reject ambiguous clips or a bar with existing Notes. The formal release remains on hold.

<a id="ルーティング付きostfpの生成からpcm24試聴までを照合する"></a>
## Verify routing OSTFP composition through PCM24 audition

A prepared routing OSTFP in 6/8 is composed for four bars and reopened to check its Score, attachment and Production routing. The bar-2 audition events and PCM24 WAV match the standalone Core. The formal release remains on hold.

<a id="作曲結果を新しいファイルへ保存して試聴する"></a>
## Save generated compositions to a new path and audition them

Both offline composers accept `--output`, reject overwriting existing files and leave no output when the final bar fails. The generated OSTFP and standalone Core were auditioned with the same settings and compared as PCM24 WAV. The API reference example links were regenerated. The formal release remains on hold.

<a id="既存ostfpの4小節をルーティング付きで生成する"></a>
## Arrange four bars in an existing OSTFP with routing

Both offline composer examples can open an existing OSTFP and apply Harmony and four bars of Phrase. Windows checks compare the archive bytes between SDKs, the standalone Core Score, and preservation of Production routing and attached assets. A last-bar failure produces no intermediate output. The formal release remains on hold.

<a id="フレーズ比較の2つの試聴を同じmcp接続で書き出す"></a>
## Render both phrase auditions over one MCP session

The phrase comparison discovers the voice pool once and sends both audition programs and separate WAV names through one session. Measurement starts after both renders. The formal release remains on hold.

<a id="フレーズ試聴のピークとrmsを範囲全体で比較する"></a>
## Compare full-range peak and RMS for phrase auditions

The MCP Phrase example now accepts `--compare-summary-only`. It renders two temporary WAVs and uses the local WAV summary to compute peak and RMS differences. Windowed measurements provide peak positions and SVGs. The formal release remains on hold.

<a id="プラナーwav比較からmcpの範囲サマリーを利用する"></a>
## Use the MCP range summary in planar WAV comparison

The planar client discovers the WAV range-summary tool in summary-only mode. Older inspectors use a single window and return the same result shape. Both paths compare independently measured peaks with the renderer receipt. The formal release remains on hold.

<a id="ローカルjsonとmcpにwav比較サマリーを公開する"></a>
## Expose the WAV range summary over local JSON and MCP

The range peak and RMS comparison is available through `compare_summary` and `portable_dsp_wav_compare_summary`. Both use the CLI measurement implementation, and MCP clients can discover the input and output schemas. The formal release remains on hold.

<a id="ローカルwav比較で範囲全体の値だけを取得する"></a>
## Report range totals from the local WAV comparison CLI

The standalone WAV comparison CLI’s `--summary-only` option returns peak, RMS and differences by channel without building window data. It supports either a selected frame range or the whole file. The formal release remains on hold.

<a id="分割比較中のwav変更を検出する"></a>
## Detect changed WAV inputs during a batched comparison

The local CLI checks both source files after the full-range inspection and after each batch. A detected change ends the comparison with `input_changed`. Tests cover same-length rewrites and removal during inspection. The formal release remains on hold.

<a id="ローカルcliで長いwavの比較を分割して測定する"></a>
## Batch long WAV comparisons in the local CLI

The standalone WAV comparison CLI splits ranges that exceed the window limit and returns one result with absolute frame positions and the shorter final window. It measures the range RMS over the full selection. The formal release remains on hold.

<a id="ローカルcliから2つのwavを比較する"></a>
## Compare two WAV files from the local CLI

The standalone WAV tool accepts the original and processed file names with `compare` and returns aligned peaks and RMS as JSON. Its `describe-comparison` command reports supported inputs and options. The formal release remains on hold.

<a id="wav比較中の元ファイル変更を検出する"></a>
## Detect source-file changes during a WAV comparison

The planar WAV comparison client checks source identity, size and timestamps around rendering and inspection. It discards comparison measurements when it observes a change. A test rewrites an equal-length source during preflight, rendering and inspection, and verifies the client stops at each boundary. The formal release remains on hold.

<a id="wavの先読み上限をpcmの浮動小数点変換なしで調べる"></a>
## Check the WAV lookahead limit using raw PCM

Lookahead preflight validates PCM bytes directly and skips conversion to floating-point samples. It shares frame-length and 24-in-32 padding checks with the renderer. Tests covered truncated input and nonzero padding in the second block. The formal release remains on hold.

<a id="wav比較で書き出し前に先読み上限を照会する"></a>
## Check the lookahead budget before a WAV comparison

A WAV comparison with explicit lookahead or history settings checks the limit over MCP before requesting output. It reports the maximum if the selected lookahead exceeds the budget. With an older library that lacks the query, renderer preparation checks the budget. The formal release remains on hold.

<a id="ローカルmcpでwavの先読み上限を調べる"></a>
## Check the WAV lookahead limit over local MCP

The Portable DSP local MCP server reports the lookahead limit for a WAV in its audio directory and a selected history budget. Windows stdio tests matched the CLI result, rejected a destination, out-of-directory path and missing input, and verified that no files were created. The formal release remains on hold.

<a id="wavを書き出す前に先読み上限を調べる"></a>
## Check the WAV lookahead limit before rendering

The Portable DSP CLI and Python example validate a source WAV in blocks and report how many lookahead frames fit in the selected history budget before creating an output file. Windows checks covered rendering at the limit, rejection one frame above it, zero for a small budget, null with an older library, and rejection of truncated WAV and nonzero 24-in-32 PCM padding. Next is verifying access to the preflight through local MCP. The formal release remains on hold.

<a id="指定した先読みで書き出したwavを比較する"></a>
## Compare WAV renders using a selected lookahead

The independent comparison client forwards optional lookahead and history budget settings to the planar WAV tool. It verifies the reported latency and measures the resulting WAV through the separate inspector. The CLI refuses these settings for other processing modes. The formal release remains on hold.

<a id="wav処理で先読みフレーム数と履歴用メモリを指定する"></a>
## Configure compensated lookahead in the standalone planar WAV chain

The standalone planar WAV renderer accepts lookahead and history memory settings over CLI, Python and MCP. The original defaults and receipt are preserved. Longer lookahead preserves the input duration, including short files, while over-budget requests produce no output. The formal release remains on hold.

<a id="独立pythonから先読みフレーム数の上限を取得する"></a>
## Expose the native limiter budget query to standalone Python

The Python limiter example can query the native lookahead limit before constructing a limiter. It distinguishes an unavailable optional ABI symbol from a zero-frame result and rejects integers that cannot fit a native size. Windows checked the exact preparation boundary, both older library paths and the existing stereo render. The formal release remains on hold.

<a id="c-abiから先読みフレーム数の上限を取得する"></a>
## Expose the limiter budget query through the C ABI

C hosts can query usable lookahead without allocating a limiter. The new ABI 1 capability identifies the optional symbol. The C example tests an exact-budget creation, the next frame count being rejected, no available lookahead, and a null output pointer. The formal release remains on hold.

<a id="履歴用メモリ上限から先読み可能なフレーム数を取得する"></a>
## Query the usable limiter lookahead for the host’s memory budget

The C++ limiter exposes the largest lookahead frame count for a stream and byte budget without allocating. Preparation uses the same calculation. The mono and stereo tests exercised every budget from 0 through 256 bytes, verified the last accepted setting and the first rejected setting, and checked the zero result for unsupported stream configurations. The formal release remains on hold.

<a id="独立cホストでパラメーターの範囲を表示する"></a>
## Display native parameter ranges from the standalone C++ host

The installed C++ example prints parameter IDs, units and inclusive or exclusive bounds from the public descriptors. The 44.1 kHz and 96 kHz tests confirmed the corresponding cutoff boundaries and rejected zero and invalid sample-rate text. The formal release remains on hold.

<a id="cでローパスとリミッターの設定範囲を公開する"></a>
## Expose typed C++ ranges for low-pass and limiter preparation

Low-pass and sample-peak limiting now publish typed C++ preparation descriptors for cutoff, ceiling, release and lookahead. Runtime preparation uses the bounds in those descriptors. The installed-library example checks the 48 kHz cutoff boundary, limiter endpoints and invalid parameters, and the lookahead memory budget. The formal release remains on hold.

<a id="インストール済みcライブラリで左右別の処理をつなぐ"></a>
## Run a planar filter and limiter chain against the installed C++ library

The standalone C++ example chains one-pole low-pass and lookahead limiting through host-owned stereo buffers. The installed-library CTest compared five block sizes with the interleaved reference, including one-frame and empty input. The seven-frame render compensated two frames of latency and reached a linear peak of 1.0. The formal release remains on hold.

<a id="wav全体のピークとrmsをmcpで要約する"></a>
## Report whole-file peak and RMS from the planar MCP client

The planar comparison client can request one full-range measurement and return only its channel peaks, RMS and deltas. The peak remains cross-checked against the processor receipt. A focused Windows stdio test compared the RMS values with an independent calculation from 8,193 frames of written PCM16, as well as an empty WAV. The formal release remains on hold.

<a id="区間数の上限を超えるwavを分割して比較する"></a>
## Compare long WAVs across multiple MCP inspection requests

The WAV comparison client now reads the inspector’s advertised window limit and stitches adjacent responses into one frame-aligned report. Windows tested a stereo PCM16 fixture with 8,193 frames and 4,097 windows, crossing a 4,096-window limit. Both channel peaks matched the processor’s receipt, including the right peak in the final one-frame window. The formal release remains on hold.

<a id="処理済みwavのピークを別のローカルmcpで照合する"></a>
## Verify planar WAV peaks with a second local MCP server

The example MCP client now passes the planar chain's WAV to a separate inspection server. It compares peak and RMS by window and cross-checks the maximum peak for each channel against the processing receipt. Windows tests verified two windows in a three-frame stereo PCM24 file, including a right-channel peak in the final frame. Empty mono PCM16 produced no windows and a zero peak. The formal release remains on hold.

<a id="wav処理チェーンをローカルmcpから使う"></a>
## Expose the planar WAV chain through local MCP

The optional local MCP adapter lists the planar WAV chain when the installed C library exports the low-pass and lookahead limiter functions it needs. Windows stdio checks validated the schema and matched a stereo PCM24 file and its channel peaks to the standalone CLI. The older library kept its existing tools and returned unknown_tool for the chain. The formal release remains on hold.

<a id="wav処理のサンプルピーク上限を指定する"></a>
## Choose a sample ceiling for the planar WAV chain

The standalone WAV chain accepts a sample ceiling through the command line and Python. It passes the same value to the limiter and uses the shared PCM ceiling calculation when writing. Six Windows chain tests and nine limiter-only WAV tests passed. A −12 dBFS CLI run matched the peaks in the PCM16 file, and the PCM24 case with −9.25 dBFS matched the interleaved reference. Invalid ceilings created no output. The formal release remains on hold.

<a id="wavに書き出したチャンネル別ピークを報告する"></a>
## Report the peaks actually written by the planar WAV chain

The planar WAV example now reports `outputPeakLinear` per channel from the integer samples written after latency compensation. Windows tests matched the report to independently decoded PCM16 and PCM24, including a peak that only appears in the drained frames, and verified empty, one-frame and 24-in-32 inputs. Six WAV suites passed 41 tests. On the previous commit, the hosted macOS WAV job passed. The formal release remains on hold.

<a id="左右別に処理するローパスと先読みリミッターをwavに適用する"></a>
## Process WAV with the planar filter and limiter chain

The standalone Python example reads mono or stereo WAV in blocks and compensates two frames of lookahead. Local Windows checks matched stereo PCM16 and PCM24 output bytes against the interleaved reference with three block sizes and covered empty, single-frame and truncated inputs. Hosted checks on the prior milestone passed for the standalone job and both Windows and macOS WAV jobs. The new packaged WAV checks run on Linux, Windows and macOS. The formal release is on hold.

<a id="単体pythonで左右別のローパスと先読みリミッターをつなぐ"></a>
## Chain a low-pass and lookahead limiter on separate channels in standalone Python

A standalone Python example shares left and right buffers between a low-pass and a lookahead limiter, appends pending output and removes startup latency. A seven-frame input produced the same Float32 audio as the interleaved reference across five block sizes.

<a id="pythonのローパスバイクアッドfirを左右別に使う"></a>
## Use the Python low-pass, biquad and FIR with separate channels

The three standalone Python filters now process separate channels. Distinct left and right impulses verified that history survives layout changes. All three filters also processed interleaved audio with a library predating the planar C API.

<a id="cのローパスバイクアッドfirをチャンネル別に処理する"></a>
## Process the C low-pass, biquad and FIR in separate channels

The three Portable DSP C filters now accept separate channel input and output. The external C example uses a distinct impulse on each channel and verifies that every filter retains its history across layout changes.

<a id="pythonから先読みリミッターの末尾を左右別に取り出す"></a>
## Drain the Python lookahead limiter into separate stereo channels

The standalone Python limiter examples process separate channels and the lookahead variant can drain into separate planes. Tests mix interleaved and planar drains on the same handle and check that unwritten output is preserved. Interleaved processing and draining also passed with an older library.

<a id="先読みリミッターの末尾をチャンネル別バッファで受け取る"></a>
## Drain the lookahead limiter into separate channel buffers

The C and C++ Portable DSP APIs can drain the lookahead limiter into separate channels. The external C example switches layouts during lookahead and retrieves the two pending frames, one interleaved and one planar.

<a id="pythonのコンプレッサーを左右別のバッファで使う"></a>
## Use the Python compressor with separate stereo buffers

The standalone Python `Compressor` example adds `supports_planar` and `process_planar`. Separate-channel and interleaved processing share an envelope and report invalid buffers and non-finite values with different exceptions. Interleaved processing was also checked with a library predating separate-channel support.

<a id="portable-dspのcコンプレッサーを左右別のバッファで使う"></a>
## Use the Portable DSP C compressor with separate stereo buffers

The C ABI adds per-channel compressor input and output. The external C example verifies linked attenuation from a left-channel peak and confirms the release continues in interleaved processing after rejecting overlapping buffers or non-finite values.

<a id="pythonのディレイをチャンネル別バッファで処理する"></a>
## Process the Python delay with separate channel buffers

The standalone Python `FixedDelay` example adds `supports_planar` and `process_planar`. It borrows the channel buffers and shares delay history with interleaved processing on the same handle. Loading an older ABI 1 library also verified interleaved processing.

<a id="portable-dspのcディレイをチャンネル別バッファで処理する"></a>
## Process the Portable DSP C delay with separate channel buffers

The C ABI adds per-channel delay input and output. The external C example uses distinct left and right signals and checks that two-frame delay history continues when switching away from and back to interleaved output. It also checks overlapping outputs and a mismatched channel count.
