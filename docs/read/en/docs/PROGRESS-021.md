<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-021.md)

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

[All entries](PROGRESS.md) · 2001–2100

<a id="プロジェクトのクリップidを使って4小節を生成する"></a>
## Generate four bars using the project’s clip IDs

At develop `8714ded1`. The composition example accepts clip IDs other than the template’s. The default ID is used when it covers the requested bar; otherwise the example selects the sole valid empty clip covering the whole bar. Windows distribution tests selected another clip after an intro with the default ID and wrote the first note at clip Tick 120 for a clip starting 120 ticks earlier. Two candidates in the fourth bar produced no output and preserved input. JavaScript and Python matched exactly. Four-language instructions and API example links were updated. Formal release remained on hold. [Clips and generation range](../../../MUSIC_GENERATION_ENGINE.md#compose-after-an-intro)

<a id="イントロを残して2小節目から4小節を生成する"></a>
## Generate four bars starting at bar two without losing the intro

At develop `900e0e10`. JavaScript and Python composition examples gained `--start-tick`. A Core with a 3/4 intro and 480 PPQ generated C–F–G–C from Source Tick 1440 while retaining the intro G and lead notes. macOS-built SDKs installed on Windows matched exactly, rejecting overlap with existing chords and starts inside a bar. Both Validators reported zero diagnostics on input and output. Standalone Portable DSP audition matched 308,571-frame stereo WAVs at 257- and 4096-frame blocks. Examples, four-language procedures and distributed SDK tests were updated. Next was Actions distribution testing. Formal release remained on hold. [Generate and audition after an intro](../../../MUSIC_GENERATION_ENGINE.md#compose-after-an-intro)

<a id="portable-dspのソースzipからwav検証を再現する"></a>
## Reproduce WAV verification from the Portable DSP source ZIP

At develop `4b6a0cd1`. The Portable DSP source ZIP and hashes for 135 members were verified. Windows built the C ABI from the extracted sources; 14 native tests and eight installed WAV low-pass tests passed. Actions passed standalone DSP, Windows and macOS WAV, Linux CLAP and validator and Windows and macOS SDK distribution. Ubuntu distribution stopped at documentation checks. Five WAL save, retry and Undo/Redo records were translated; 280 headings and links in the first 70 archive 015 entries were checked. Gaps fell from 255 to 204. Next was contention with two different OSTFPs using the same unused operation ID. Formal release remained on hold. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47625316294)

<a id="portable-dspのwav処理でフォーマットの矛盾を拒否する"></a>
## Reject inconsistent WAV format fields in Portable DSP

At develop `42cddc8f`. GitHub Actions passed standalone Portable DSP, Windows and macOS WAV, and Linux CLAP and validator. The Python C ABI example now rejects inconsistent storage width, valid bits, frame width and byte rate before processing. Valid extensible PCM16 worked, and CLI and MCP reconfirmed that 24-in-32 matches packed three-byte PCM24. Eight Windows WAV suites passed 38 cases. Four-language manuals checked 321 existing code samples and 231 anchors. Next were CI for this change and the four archive 015 WAL Redo-save records. Formal release remained on hold. [WAV processing procedure](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

<a id="portable-dspのwav処理で不完全なフレームを拒否する"></a>
## Reject incomplete frames in Portable DSP WAV processing

At develop `693fc5f6`. The Python C ABI example checks frame alignment before processing. Prior stereo PCM16 output silently truncated trailing bytes; the fix rejects an extra byte, one extra channel sample and missing declared partial bytes without writing output. Eight Windows WAV suites passed 36 cases. CLI and MCP matched for valid PCM24, 24-in-32 and odd-length RIFF padding. The existing figures still fit and all four manuals gained text. Next was WAV CI. Formal release remained on hold. [WAV processing procedure](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

<a id="macosで作成したsdk配布物をwindowsで再検証する"></a>
## Reverify macOS-built SDK distribution on Windows

At develop `36060edf`. Windows and macOS distribution passed after the API index fix. Ubuntu passed isolated install and schema verification, uploaded artifacts, then stopped at translation and history checks. macOS npm and wheel commits and hashes were verified before offline Windows install. Exact SQLite replay, cross-language handoff, contention, lost-response recovery and out-of-order events passed, with two checkpoint hashes matching macOS records. Standalone Portable DSP, WAV and CLAP CI passed. Four archive entries were added and 260 headings and links in the first 65 checked in four languages. Gaps fell from 291 to 255. Next were WAL Redo saves and four corresponding records. Formal release remained on hold. [macOS SDK packages](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

<a id="配布sdkで実vst3の同期と保存復旧を再検証する"></a>
## Reverify native VST3 sync and save recovery with distributed SDKs

At develop `77d5cf05`. The npm package and Python wheel from Ubuntu artifact `15975421026` were installed in isolated Windows environments. Native VST3 tests passed on standalone Core and audio OSTFP. Checks covered reconnect, rejecting stale notices and proposals, WAL contention and reply recovery, exact ZIP restoration through Undo and Redo and asset preservation on reload across both SDKs. Five archive 015 records were translated and 244 heading and link occurrences in its first 61 checked in four languages. 291 segments remained. Next were distribution jobs and rejection of a stale view with identical notes. Independent DAWs, AAX host support and formal release remained pending. [CI artifact used](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="共通操作照会のpython-api実例リンクを再生成する"></a>
## Regenerate the Python API example link for shared operation discovery

At develop `8b7c26e4`. The Python Tools API index that stopped Windows, macOS and Ubuntu distribution jobs was regenerated. The `negotiate_draft_tool` example now points to the external-host checker that validates operation declarations. A check without `--write` confirmed the single example-link change. Next were distribution jobs on all three OSes. Formal release remained on hold. [Ubuntu failure location](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834820)

<a id="形式をまたぐ即時編集プロファイルを草案化する"></a>
## Draft a cross-format immediate-edit profile

At develop `1ccf3631`. The macOS Actions job `145999834785` passed operation discovery in the JavaScript reference host, native AUv3 and MCP save tests. The catalog draft gained an optional profile over existing typed proposals, specifying host declarations, native readback, retry and Undo and evidence required for claiming support. Four-language views and procedure links were checked. Next was checking real readback or PCM and impact on a second device in an independent DAW. Independent AAX host support and formal release remained pending. [Immediate-edit profile draft](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile)

<a id="外部ホストが宣言するプラグイン編集操作を照会する"></a>
## Query plug-in editing operations declared by an external host

At develop `d7485836`. The macOS GitHub Actions job `145998982667` passed the JavaScript reference host, native AUv3 and MCP save tests. Before querying devices the shared SDK now checks the host’s revision 1 numeric edit declaration. It rejects unsupported revisions, missing operations, different targets and unavailable feature requirements. Local JavaScript and native VST3 and CLAP checks passed and four-language instructions were checked. Next was `tools-au-reference` for this change. Independent DAWs and AAX host connections were unverified. Formal release remained on hold. [macOS reference test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

<a id="プラグイン編集時に両インスタンスのカタログを照合する"></a>
## Check both plug-in catalogs during edits

At develop `b5a57793`. Shared gain-edit tests now check catalog structure and visibility, and both instances’ project revisions and values around Apply, retry and Undo. Native Windows VST3, CLAP and JavaScript reference tests passed. The JavaScript host also passed with a hidden value, and rejected a reply leaking that value or returning a stale revision for the other instance. Four-language procedures were checked. Actions stopped before AUv3, so Python SDK import order was fixed and earlier checks were repeated without `PYTHONPATH`. Next was macOS `tools-au-reference`. Independent DAWs, AAX host integration and formal release remained pending. [Shared check procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="配布sdkで保存応答の途絶と異なる書き込みの競合を検証する"></a>
## Verify lost save replies and competing writes with distributed SDKs

At develop `2185ad7f`. Fixed Distributed Session 0.7 SQLite tests now reopen with the other SDK after losing a reply. JSON differing only in whitespace recovered the same event response. Reusing the event ID with different track assignment was rejected, preserving revision and bytes. Two valid candidates at one revision left only the winning bytes. Four runs passed on Windows with Ubuntu npm and wheel. Separate native VST3 and CLAP tests recovered PCM after initial OSTFP publishing interruption and the original ZIP and both PCM outputs after Undo interruption. Four-language guides and coverage were updated. Next were distribution CI and archive 015 edit-after-retry-rejection records. Independent DAW conformance and formal release remained pending. [Recover a save reply](../../../guides/en/sessions.md#session-save-recovery)

<a id="54互換出力でfirの再生を比較できるサンプルを追加する"></a>
## Add an example comparing FIR playback across 5.4 compatibility export

At develop `aa29cb9b`. JavaScript and Python WAV-coefficient FIR examples gained `--candidate` and a four-language comparison of the 5.4 original, 6.0 candidate and 5.4-compatible export. Ubuntu packages on Windows produced four equal Float64 samples including tails per graph across all three formats for two graphs. Existing PCM24 and rejection without the candidate option were checked. A different parameterized feedback graph returned the same `SDK.UNSUPPORTED_FORMAT` diagnostic in both SDKs. Next was archive 015 title editing after retry rejection. Independent DAW playback and formal release remained pending. [FIR and 5.4 compatibility verification](../../../guides/en/audio.md#wav-fir-projection)

<a id="配布sdkで54互換ostfpの素材と再生結果を照合する"></a>
## Compare media and playback in a 5.4-compatible OSTFP using distributed SDKs

At develop `8bbbc85c`. Ubuntu-built npm and wheel installed on Windows exported an edited candidate to Manifest 1.4.0 and Core 5.4.0. The ZIPs matched byte for byte and cross-validation gave zero diagnostics. Title, subtitle, WAV and coefficients were preserved, with omitted migration history reported and retained in the candidate original. A separate `serial-wav-fir.ostfp` was migrated from 5.4 to candidate and projected back. Two serial FIR graphs yielded identical Float64 PCM including tails across all three formats in both SDKs. Three archive 015 entries were translated and first-56 headings and 224 destinations checked. Missing segments fell from 360 to 339. Next was saving a new edit after retry rejection. Independent DAWs and formal release remained pending. [5.4 compatibility export](../sdk/README.md#ostfp保持原本の出力)

<a id="配布sdk間で音声付きostfpの編集と原本復元を照合する"></a>
## Compare audio OSTFP edits and original recovery across distributed SDKs

At develop `fb77435d`. Ubuntu-built npm and Python wheel installed independently on Windows edited Japanese title and subtitle in opposite orders. The final ZIPs were identical and both Validators reopened them with zero diagnostics. WAV and FIR coefficient hashes were preserved. Both Converters recovered the original 5.4 OSTFP byte for byte from history and refused existing output overwrite while preserving the saved ZIP. Four conflict and retry records were added to archive 015. The first 53 headings and 212 destinations were checked in four languages. Missing segments fell from 384 to 360. Next was discard-and-reload recovery. Independent DAWs and formal release remained pending. [Packages and test projects used](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="ubuntuのsdk配布物をwindowsで再検証する"></a>
## Reverify Ubuntu SDK distribution artifacts on Windows

At develop `ef884950`. From 155 extracted Ubuntu CI items, the npm package, Python wheel, profiles, execution records, candidate schemas and examples were checked against commit `15572d8b`. A different commit and a one-byte mutation of a test-copy wheel were rejected. The original artifacts installed offline into isolated Windows environments. Both SDKs validated a published Core and CI candidate OSTFP with zero diagnostics. Four archive 015 sync records were translated; the first 49 headings and 196 destinations were checked across four languages. Missing segments fell from 414 to 384. Next was resuming edits at the new revision after contention. Independent DAWs and formal release remained pending. [Ubuntu packages and evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="ubuntuのsdk証跡保存とvst3再接続後の操作を確認する"></a>
## Verify Ubuntu SDK evidence and operations after VST3 reconnect

At develop `15572d8b`. Ubuntu Actions passed isolated install, candidate schema verification, SDK evidence comparison and artifact upload in sequence. Missing translations stopped complete source packaging as intended. Local Windows VST3 verified reconnect, permission-scoped reads, conditional save, byte-exact Undo and Redo, and stale save revision rejection for Core and audio OSTFP. Seven entries were added to archive 015. Checks covered 180 links and headings for the first 45 entries across four languages. Missing segments fell from 483 to 414. Next was rejecting velocity edits under pitch-only permission. Independent DAWs and formal release remained pending. [Ubuntu SDK evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [VST3 sync specification](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="sdkの配布証跡を文書検査より先に保存する"></a>
## Save SDK distribution evidence before documentation checks

At develop `554ba75e`. Distribution CI now checks and saves SDK evidence first. Previously Windows and macOS distribution passed, and Ubuntu passed isolated installation and candidate schemas, but 9,478 missing translations stopped evidence upload. Both documentation checks run, and either failure blocks complete source packaging. Four shell outcomes were checked. Two complete source ZIPs from the same commit matched SHA-256, and extraction verified 2,578 file hashes, 2,675 link targets in 995 documents, 13 inherited examples and two 6.0 song formats. Three archive 015 entries were translated and 152 links in the first 38 checked in four languages. Next were Ubuntu evidence and native VST3 proposal records after Redo. Formal release remained on hold. [Previous Ubuntu distribution check](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656/job/145985810416)

<a id="静的リンクしたclapとvst3の保存再起動undoを照合する"></a>
## Check save, restart and Undo for statically linked CLAP and VST3

At develop `66f7544d`. One Windows host operated the MinGW CLAP gain and native VST3 examples. Both SQLite save and direct OSTFP save with SQLite receipts preserved PCM after restart, rejected old proposals and restored state with Undo. Independent verification of both evidence sets included hashes of four input binaries. GitHub Actions passed Linux CLAP, Windows CLAP and save evidence, standalone Portable DSP, VST3 Project Sync, AU references and cross-platform evidence checks. Five Track Freeze records were added to archive 015 and 140 links in its first 35 were checked in four languages. Missing segments fell from 573 to 519. Independent DAWs and formal release remained on hold. Next were distribution CI and freeze declaration records. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656) · [Save and revalidation procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="windowsのclapサンプルをコンパイラーのdllなしで読み込む"></a>
## Load Windows CLAP examples without compiler DLLs

At develop `cd2e24c1`. MinGW-built CLAP modules now link compiler runtimes statically. Before the change, the eight-voice sine instrument gave Windows error 126 when compiler DLLs were unavailable. A build using installed standalone Portable DSP and CLAP 1.2.7 headers passed four reference-host cases and seven clap-validator 0.4.1 cases. With only Windows system directories in `PATH`, all seven passed. No module referenced compiler DLLs, and `clap_entry` was the sole export. Procedures and coverage were updated in four languages. Real DAWs and formal release were pending. Next were archive 015 MIDI freeze and two send modes and new CI results. [Build and distribute CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="portable-dspの独立ソース配布を検証しフリーズ履歴を整える"></a>
## Verify standalone Portable DSP source distribution and review freeze history

At develop `c6a6d4c9`. The standalone source ZIP and 135 listed SHA-256 entries were verified. Windows built from the ZIP and passed 14 library tests, 14 installed-library C++ tests and one C test. With no OSTF SDK on the search path, MCP 1.30.0 processed WAV, inspected C ABI output and compared WAVs with CLI. Sixty-four Track Freeze candidate tests passed per SDK. Eleven archive 015 records were translated. The first 30 and 120 links were checked in four languages. Missing segments fell from 684 to 573. Next were MIDI freeze and two send modes. Independent DAW capture and formal release remained pending. [Standalone Portable DSP build](../sdk/portable-dsp/README.md#build-and-run)

<a id="履歴015の単体coreテンポ保存とフリーズ解除を4言語で照合する"></a>
## Check archive 015 standalone Core tempo saves and bulk thaw

At develop `6c91da64`. Eleven records cover MusicXML tempo import into standalone Core, bulk thaw and rerender capture. The first 19 rendered in four languages with 76 headings and links checked. Missing segments fell from 789 to 684. Python and JavaScript matched Core save contention, reload, Undo and Redo and SQLite receipts. Track Freeze verified 16 save stages, three conflicts, 360,000 PCM frames and four mixer states; 29 synthetic captures passed. Independent DAW capture, full archive generation and formal release remained on hold. Next was `726a4103` on conditional rerender save and Undo. [Track Freeze reference procedure](../examples/sdk/track-freeze/README.md)

<a id="履歴015のテンポ保存と録音確認を4言語で照合する"></a>
## Check archive 015 tempo saves and recording review in four languages

At develop `c9465029`. The first eight archive 015 records rendered in four languages. Source commits, reported results and link destinations were checked with no fallback. Missing segments fell from 858 to 789. Thirteen recording region reviews and seven OSTFP candidate tests passed. Python and JavaScript matched recording positions and source frames, OSTFP conditional save, Undo and Redo and SQLite receipts. Full archive generation, independent DAW measurements and formal release remained pending. Next was `58ecd776` on MusicXML tempo import into standalone Core. [MusicXML playback guide](../examples/sdk/musicxml-playback/README.md)

<a id="開発計画を4言語で揃えportable-dspの単体テストを確認する"></a>
## Align the development plan and verify standalone Portable DSP tests

At develop `cbde0258`. The four development plans resolved 165 missing segments on Portable DSP dependencies and preview scope, Tools sync, AI connections, DAW extensions, Track Freeze, MusicXML and multi-plug-in control. Structural checks left 24 archive 015–019 and index findings. A Windows Release build with Portable DSP C ABI passed all 14 CTest cases after adding Clang runtime DLL locations to the test environment. Independent DAW measurements and formal release remained pending. Next was reviewing 858 segments from `tools/render_reader_editions.py collect tools/reader_catalog --history-pages 15 --pending artifacts/ostf-reader-history-015-pending.json` in sequence. [Development plan](DEVELOPMENT_PLAN.ja.md)

<a id="ostf-toolsのマルチフォーマット設計を4言語に揃える"></a>
## Align the OSTF Tools multiformat design in four languages

At develop `e388c426`. External application control, timed rendering, Portable DSP integration and compatible migration were added to Japanese, English, Spanish and Simplified Chinese editions. The design has no missing segments. Structural checks across 568 pages fell from 32 to 28 findings. In the MCP 1.30.0 Portable DSP C ABI example, result retrieval after canceling the reply matched 768,000 PCM bytes for fixed gain and 512-frame ramps. Independent DAW conformance and AAX research remained open. Formal release remained on hold. Next was comparing code blocks in `docs/DEVELOPMENT_PLAN.ja.md` and its editions and rerunning `tools/check_reader_editions.py`. [Multiformat design](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="マルチフォーマット設計を翻訳し承認中に終了した接続を閉じる"></a>
## Translate the multiformat design and close replies when a connection ends during approval

At develop `0b275a9b`. Four editions aligned shared contracts, host and adapter responsibilities and VST3, CLAP, AU and AAX scope. No fallback remained in scope and Mermaid was preserved. Design gaps fell from 609 to 366. Windows reference pipe reproduced a reply error for a client exiting during approval and was fixed to close replies after exit. Native VST3 and CLAP clients in Python and Node.js, receipt lookup and Undo, approval contention and the independent JavaScript test host passed. Next were external operations, timed processing and Portable DSP. Independent DAWs and AAX were unverified. Formal release remained on hold. [Multiformat design](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="ai接続とdaw拡張の草案で言語切り替えを揃える"></a>
## Align language switching for AI Connection and DAW Extension drafts

At develop `8e532712`. English, Spanish and Simplified Chinese language selectors in both drafts were switched to the standard links. Structural checks across 564 pages resolved six findings, from 38 to 32. Remaining items involved development-plan code, history and the OSTF Tools multiformat design reader editions. The design had 609 missing segments. Next were shared structure, capabilities and the adapter matrix. Independent DAW measurements and formal release remained pending. [Multiformat design](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="検査変換とtrack-freezeの仕様資料を4言語に揃える"></a>
## Align inspection, conversion and Track Freeze specifications in four languages

At develop `db0d18b4`. Four editions now cover MusicXML opening tempo and playback timing inspection and conversion, and draft Track Freeze candidate, save and capture scope. No missing translations remained in eight pages across two chapters. Checks covered code blocks and 204 local links. Both SDKs matched MusicXML conditional saves and SQLite receipts. Track Freeze passed 16 host save stages and three conflicts. Next was repository-wide reader links and headings. Independent DAW measurements and formal release remained pending. [Inspection and conversion](../spec/6.0/INSPECTION_AND_CONVERSION.md) · [Track Freeze draft](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="musicxml再生ガイドの4言語版を公開する"></a>
## Publish the four-language MusicXML playback guide

At develop `9f025721`. DAW capture, 12 kHz and 48 kHz output, save history and approval, capture adapters and JSON diagnostics were translated. Four complete pages removed 363 missing segments. Checks covered 45 figure and command blocks, tables and 60 local links. Synthetic audio and SQLite-saved OSTFP were exported at both rates. Separate verification with save history and approvals passed, along with six diagnostics per rate. Next were distribution CI and repository-wide translation counts. Independent DAW audio output was unverified. Formal release remained on hold. [MusicXML playback guide](../examples/sdk/musicxml-playback/README.md)

<a id="musicxmlの複数録音と競合時の保存手順を4言語に揃える"></a>
## Align MusicXML multi-recording review and save contention procedures

At develop `ef34f516`. Four editions cover comparing multiple recording timings, approval, candidate creation, conditional save and Undo and Redo after WAV replacement or region movement. No fallback remained in scope and 36 figure and command blocks matched. Missing segments fell from 462 to 363. Python and JavaScript saved OSTFP timing, operation records and SQLite receipts matched in three examples: standard multiple recordings, WAV replacement by another editor and relocation to tick 720. Next were DAW capture and diagnostics. Full reader generation, independent DAW measurements and formal release remained on hold. [Import multiple recordings](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="musicxmlのostfp取り込みと録音1件の確認手順を4言語に揃える"></a>
## Align MusicXML import to OSTFP and single-recording review

At develop `4d7476cb`. Four editions cover OSTFP candidate creation and conditional save, recorded region timing review, approval, and post-save Undo and Redo. No fallback remained in scope, and 26 figure and command blocks matched. Guide gaps fell from 645 to 462. Twenty-seven candidate, timing and approved-candidate checks passed. With and without tempo changes in the recording, Python and JavaScript matched receipts, WAV, timing and Undo and Redo. Next were multiple recordings and their saves. Full reader generation, independent DAW measurements and formal release remained on hold. [Recording timing review](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

<a id="musicxmlの記譜再生テンポと単体coreの保存手順を翻訳する"></a>
## Translate MusicXML notation and playback tempo and standalone Core saves

At develop `d473f956`. Four languages cover displayed versus playback tempo, initial-tempo extraction, storage in Core, importing into an existing score, save contention and Undo and Redo. Ten figure and command blocks matched and each edition links to the matching score guide. Missing segments fell from 906 to 645. Locally four initial-tempo, ten candidate planning and seven authoring checks passed. Python and JavaScript matched standalone Core save contention, reload, Undo and Redo and SQLite receipts. Next were OSTFP import and recording timing. Full reader generation and independent DAW measurements were incomplete. Formal release remained on hold. [MusicXML playback source guide](../examples/sdk/musicxml-playback/README.md)

<a id="sdk-apiリファレンスの4言語版を再生成する"></a>
## Regenerate the SDK API reference in four languages

At develop `ebeb3813`. The remaining 240 segments on plug-in state, typed parameter lookups and proposals, and automation point editing were translated. All four editions were regenerated. Checks covered 684 local links and ten figure and example blocks. TypeScript passed 19 catalog tests. Python passed three catalog and three proposal validation tests. Native VST3 and CLAP test modules checked saved automation playback and seeking, point insertion and removal, Project Sync and exact ZIP restoration on Undo. Next were distribution CI and the MusicXML playback guide. Independent DAWs and formal release remained on hold. [SDK API reference](../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

<a id="外部ostfセッションとtrack-freezeのapiを4言語に揃える"></a>
## Align external OSTF session and Track Freeze APIs in four languages

At develop `f03bc123`. Four editions updated external-session reload and subscription changes and Track Freeze declaration checks, embedded audio, conditional candidates, replacement and thaw. Links and heading targets were checked, and duplicate freeze anchors cleaned up. API reference gaps fell from 420 to 240. Both SDK examples checked subscription scope, reload and SQLite contention; 93 shared freeze tests, 16 save stages and three conflicts passed. Next was completing the remaining reference sections and regenerating all pages. Formal release remained on hold. [Track Freeze API reference](../sdk/API_REFERENCE.md#inspect-draft-track-freeze-declarations)

<a id="音楽生成apiの入力適用手順を4言語に揃える"></a>
## Align music generation API inputs and application procedures

At develop `caf849f9`. Five sections on offline chord progression, melody, bass, drums and three-part generation and application were updated in four languages. All target segments were registered, and Mermaid and file links were checked. API reference gaps fell from 618 to 420. Built JavaScript and Python source SDKs matched seeded C–Dm–F–C, chord progression with routing, 6/8 part and phrase output, and OSTFP melody with routing and a 3/4 phrase. Next were external OSTF sessions and Track Freeze API sections. Formal release remained on hold. [Music generation API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

<a id="track-freezeのmidi信号とdaw採取手順を4言語で公開する"></a>
## Publish Track Freeze MIDI signal and DAW capture procedures in four languages

At develop `93c04098`. MIDI pre/post-fader sends, DAW capture, device edits and evidence for replacement and bulk thaw were translated and four reader pages generated. Missing segments fell from 333 to zero. Checks covered 28 figure and example blocks, tables, language switching and local links. MIDI at 360,000 frames, four mixer stages and 29 synthetic DAW capture checks passed. Independent DAW measurements and formal release remained on hold. Next were distribution CI and missing entries and links in the four-language SDK API reference. [Track Freeze guide](../examples/sdk/track-freeze/README.md)

<a id="フリーズ音声の差し替え解除undoの手順を4言語に揃える"></a>
## Align freeze audio replacement, thaw and Undo procedures

At develop `65607744`. Four-language changes cover replacement audio, single and bulk thaw, device edits while frozen, conditional save and Undo and Redo. Through frozen editing there was no translation fallback and 16 figure and example blocks matched. Missing segments fell from 423 to 333. Local `check-host.py` matched 16 save stages and three conflicts in JavaScript and Python, and Undo and Redo restored ZIPs around bulk thaw. Next were MIDI sends and DAW capture, `check-signal.py` and capture regressions. Independent DAW capture and four reader pages were incomplete. Formal release remained on hold. [Replacement and Undo example](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="track-freezeの検査と保存候補を4言語に揃える"></a>
## Align Track Freeze validation and save candidates in four languages

At develop `58ac3c11`. The four editions generate sections for freeze declarations, WAV checks inside ZIP, conditional save candidates and Portable DSP dependencies. No missing translations remained in scope and six figure and example blocks matched the source. Guide-wide gaps fell from 552 to 423. Shared JavaScript and Python tests passed: 18 declarations, 11 WAV checks, 30 freezes, 10 replacements, 15 thaws and nine bulk thaws. Next were replacement, thaw and host save and Undo, followed by `check-host.py`. Full generation and independent DAW capture were incomplete. Formal release remained on hold. [Track Freeze source and examples](../examples/sdk/track-freeze/README.md)

<a id="再読込のci通過を記録しsdkとcの入口を4言語で揃える"></a>
## Record reload CI and align the SDK and C++ entry guides

At develop `11f3742a`. Windows cross-process reload (145957937376) and Linux offline verification (145958325014) passed. The SDK and C++ guides now cover standalone Portable DSP, source ZIP creation and VST3 build and audio verification in four languages. The two pages’ 39 missing segments were filled, editions regenerated and differences and eight links checked. SDK binaries were unchanged. Next was checking Track Freeze guide gaps by section. Independent DAWs and AAX were unverified. Formal release remained on hold. [GitHub Actions evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/artifacts/15970358611)

<a id="project-syncを別プロセスで再読込する"></a>
## Reload Project Sync in a separate process

At develop `1e91e8d3`. The reference host exits the editing process and starts another Node.js process, restoring the saved score from SQLite and renewing note and pitch subscriptions. Native local VST3 passed nine stages and the saved and reloaded OSTFPs matched byte for byte. With no SQLite record, reload failed even if the OSTFP was present. Offline checks and four regressions passed. The ten missing English strings that stopped Ubuntu CI were added; the four target editions and 195 figures passed verification. Repository-wide, 12,583 translations remained missing. Next were Windows and Linux CI and a page-level SDK translation inventory. Independent DAWs and AAX were unverified; formal release remained on hold. [Reference-host procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="project-syncの記録と検証スクリプトをgithub-actionsで照合した"></a>
## Verify Project Sync records and verifier script in GitHub Actions

At develop `a15abce6`. The native Windows VST3 job (145956293548) and Linux verification (145956679803) passed. The shared trace and two OSTFPs matched, as did the source Git commit and verifier SHA-256. Next was moving reference-host reload to a separate Node.js process and restoring from SQLite after exiting the first. Independent DAWs and AAX were unverified. Formal release remained on hold. [GitHub Actions evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609692203/artifacts/15970940969)

<a id="project-syncの記録を取得元のコミットと照合する"></a>
## Verify Project Sync records against the source commit

At develop `1acfec95`. GitHub Actions passed the native Windows VST3 test and nine-stage offline verification on Linux. Recording and verification gained `--source-commit` to check the Git commit and verifier SHA-256. Local native VST3 reverified nine stages and two OSTFPs. Four regressions checked earlier reports and rejection of a different commit or script. Four-language procedures were updated. Next was CI with these checks. Independent DAWs were unverified. Formal release remained on hold. [Windows and Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609445820)

<a id="windows-ciで実vst3のproject-sync記録を取りlinuxで照合する"></a>
## Collect native VST3 Project Sync records in Windows CI and verify on Linux

At develop `447f53c7`. CMake gained an option to build the Editing Profile test VST3 and loader. Windows CI runs nine Project Sync stages and keeps the report and three outputs, and Linux CI downloads and verifies them. Locally Windows built the profile, loader and existing gain-test VST3 with MSVC and passed all nine stages and offline verification with the new profile. Four-language instructions were updated. Prior three-OS CI passed. The updated Windows job, Linux verification and independent DAW measurements were unverified. Formal release remained on hold. [CI and test instructions](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="実vst3の提案と参照ホストのproject-sync記録を照合する"></a>
## Compare native VST3 proposals with reference-host Project Sync evidence

At develop `ba477a1e`. The TypeScript and SQLite SDK reference host was connected to the external-DAW checker. Native Windows VST3 supplied a velocity edit proposal. Two SDK clients ran nine stages of subscription, notification, permission changes, Undo and Redo and reload. Saved and reloaded OSTFPs were exported from SQLite and verified offline with the trace. Four checker regressions and prior three-OS CI passed, and the four-language procedures were updated. New reference-host CI and independent DAW checks had not run. Next was CI coverage including native Editing Profile VST3. Formal release remained on hold. [Reference-host procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="独立dawのproject-sync記録をオフラインで検証する"></a>
## Verify independent DAW Project Sync evidence offline

At develop `f708c3a7`. The checker retains a validated notice trace and two OSTFPs via `--artifacts` and verifies them with `--verify-evidence` without launching a DAW. Four Windows adapter regression tests passed. It rejected a file SHA-256 mismatch, altered WAV even with an updated SHA-256, and changed notice records in the report. CI and four-language procedures were updated. Prior three-OS CI passed. New CI and measurements from independent DAWs were unverified. Next was comparing new CI and an independent DAW run. Formal release remained on hold. [Offline verification procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="project-syncの保存試験とノート編集を4言語で揃える"></a>
## Align Project Sync save tests and note edits in four languages

At develop `50e9bd39`. The four editions cover save and Undo commands and preserving note-edit permission and pitch-only views. Each contains the same 36 figures as the source, with heading targets and local links checked. The remaining 63 Project Sync segments were resolved. Windows native standalone Core and OSTFP tests in both SDKs rechecked notes and pitch after reload, byte-exact Undo and velocity edits after Redo. Prior three-OS CI passed. Next was evaluating independent-host verification tools and evidence requirements. Independent DAWs were unverified. Formal release remained on hold. [Note editing and pitch-only views](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607798778)

<a id="walで購読範囲を絞った後の編集と保存を4言語で揃える"></a>
## Align editing after narrowing a WAL subscription

At develop `269bc804`. The four editions cover switching to pitch-only, rejecting the old subscription and continuing edits under a new subscription after reload. Existing diagrams moved to their relevant sections and diagrams and links were checked. Missing segments fell from 108 to 63. Native Windows VST3 and both SDKs rechecked rejection of old and read-only proposals, contention after reload, receipt rollback and saving after explicit reload. Prior three-OS CI passed. Next were note editing, pitch-only view handoff and remaining translations. Independent DAWs remained unverified. Formal release remained on hold. [Subscription replacement](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607466689)

<a id="walの保存結果とundoredoの同期を4言語で揃える"></a>
## Align WAL save results and Undo and Redo synchronization in four languages

At develop `52ba3fb6`. The four editions explain old and new WAL readers, failure to write a committed receipt, and Undo and Redo saves restoring identical content. Four source diagrams and existing links were checked. Missing segments fell from 135 to 108. Windows native VST3 and both SDKs rechecked reads across two saves, receipt rollback and one retry, Undo and Redo saves with separate IDs, delayed notices and both Tools’ views. Prior three-OS CI passed. Next were WAL subscription replacement, rejecting proposals after revocation and contention after reload. Independent DAWs were unverified. Formal release remained on hold. [WAL sequence diagrams](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607152623)

<a id="条件付き保存と確定記録の照合を4言語で揃える"></a>
## Align conditional saves and committed receipt verification

At develop `623cea01`. Four editions cover reload after another host saves first, reading a prior operation’s committed receipt and when SQLite exposes saved content and receipt together. Three source sequence diagrams were added and existing figures and links checked. Missing segments fell from 171 to 135. Windows native VST3 and both SDKs rechecked interruption before and after save, identical content under different IDs, simultaneous saves using the same ID, and commit and rollback during reads. Prior three-OS CI passed. Next were WAL reads and writes and receipt rollback. Independent DAWs remained unverified; formal release remained on hold. [Committed receipt diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606833117)

<a id="ビュー生成に失敗した編集undoredoの再試行を4言語で揃える"></a>
## Align retry after view generation fails during edit, Undo or Redo

At develop `24623458`. The four editions now cover revision, Undo and Redo history, saved OSTFP and opening in a separate process when view generation fails. A diagram shows retry and publication to both Tools; existing figures and links were checked. Missing segments fell from 207 to 171. Native Windows VST3 and both SDKs rechecked preserved state on failure, one view update on retry, Redo history changes when velocity edits commit, and reading notes and WAV from another process. Prior three-OS CI passed. Next were separate-process conditional saves and receipts. Independent DAWs remained unverified; formal release remained on hold. [Retry diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606500756)

<a id="redo後の保存競合とtoolの同期を4言語で説明する"></a>
## Explain post-Redo save contention and Tool sync in four languages

At develop `d50958f3`. The four editions cover working revision, subscriptions, explicit reload and Undo after another process commits a save following Redo. A sequence diagram was added and existing figures and links checked. Missing segments fell from 246 to 207. Native Windows VST3 and both SDKs rechecked contention, retaining subscriptions during reload, delayed notices, permission changes and rejection of stale views after Undo. Prior Windows, macOS and Linux CI passed. Next were view generation failures and Undo/Redo retries. Independent DAWs remained unverified; formal release remained on hold. [Post-Redo save conflict](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605998665)

<a id="外部ホストの公開パラメーターidで保存試験を実行する"></a>
## Run save tests with an external host’s public parameter ID

At develop `37b8df78`. The save, restart and Undo test added `--gain-id`. A JavaScript host without semantic tags used custom instance and gain IDs; native VST3 and CLAP direct save also used explicit public IDs. Both records passed offline verification. ID swaps, empty IDs and unrelated instances were rejected. Prior first-save recovery passed CI on macOS, Windows and Linux. Four-language procedures were updated. Next were new CI and independent DAW connection checks. Formal release remained on hold. [Specify the ID](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

<a id="初回書き出しが中断したostfpを復旧する"></a>
## Recover an interrupted initial OSTFP export

At develop `2261a2e7`. When first export stops after SQLite commits, recovery checks the initial receipt against the retained temporary file. Four Windows interruption cases, native VST3 and CLAP initial-save and Undo interruption, seven direct-save stages and revalidation passed. Altered temporary files, interruption before commit and later deletion of a saved file were rejected. Four prior AUv3, Windows and Linux evidence checks passed. New macOS initial-save and independent DAW measurements were unverified. Next was initial-save CI. Formal release remained on hold. [Recovery procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

<a id="auv3をostfp直接保存とundo中断の共通試験に接続する"></a>
## Include AUv3 in direct OSTFP save and interrupted Undo tests

At develop `f38ef698`. Reference adapters for AUv3, VST3 and CLAP share direct save and reload arguments. macOS CI gained native direct save and interrupted Undo, and Linux verification gained both Windows and macOS direct-save records. Local Windows checked two storage unit tests, native VST3 and CLAP Undo interruption, AUv3 command invocation and four-language procedures. Prior Windows, macOS and Linux evidence CI passed. New native AUv3 and direct-save revalidation were pending CI; independent DAWs were unverified. Formal release remained on hold. [AUv3 test procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605083741)

<a id="実vst3clapでundoの保存中断と再起動を照合する"></a>
## Check interrupted Undo storage and restart with native VST3 and CLAP

At develop `2de26a7e`. Windows CI gained a test that interrupts OSTFP export immediately after Undo commits. Locally, the initial request and retry required reload. Recovered OSTFP matched the pre-edit bytes and both tracks’ PCM returned. Old proposals, receipts and Undo history could no longer be used after restart. The previous Windows run failed to load the SDK after storage tests, so import order was fixed and two storage and native tests reran without Python environment settings. Four-language procedures were updated. Prior macOS AUv3 passed. New CI and independent DAWs were unverified. Formal release remained on hold. [Test procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prior Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604792830/job/145940858599)

<a id="中断したostfpの書き出しを保存記録から復旧する"></a>
## Recover an interrupted OSTFP export using the save receipt

At develop `df063825`. The single-writer direct-save example gained explicit recovery comparing the pre-save OSTFP with the committed receipt. Two interruption tests, seven native Windows VST3 and CLAP direct-save stages and evidence revalidation passed. When export stopped after SQLite commit, ordinary reopen rejected the mismatch; explicit recovery verified the target’s 25% output and the other track’s PCM. Prior Windows, macOS and evidence CI passed. New CI, independent DAWs, initial save and multiwriter recovery were unverified. Next was Windows CI. Formal release remained on hold. [Recovery procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prior CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604464361)

<a id="実vst3clapで直接保存したostfpを開き直す"></a>
## Reopen an OSTFP saved directly with native VST3 and CLAP

At develop `2b37e934`. The reference adapter gained direct OSTFP save. A neighboring SQLite database records the revision and receipts. Reopen verifies OSTFP content before restoring native plug-ins. Windows passed seven direct-save stages, evidence revalidation and the existing SQLite path. Reopen rejected a one-byte change or missing SQLite record. Four-language procedures and Windows CI were updated. Prior macOS AUv3 and cross-OS evidence passed. New CI and independent DAWs remained unverified. Next was direct-save Windows CI. Formal release remained on hold. [Reproduction procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Prior macOS test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604101985/job/145938682067)

<a id="ostfpの保存と再起動を実ファイルの証跡で照合する"></a>
## Check OSTFP save and restart against file evidence

At develop `28134af2`. Strict save tests now verify file identity and compare directly saved OSTFP with the reported final archive. Windows ran the seven native VST3 and CLAP SQLite stages through restart and Undo, evidence revalidation and default JavaScript tests. Direct-save verification used a constructed record. Five negative cases included missing and empty files, memory-only reporting, leftovers after failure and a direct-save hash mismatch. Four-language procedures were updated. Next were macOS AUv3 evidence and an external direct-save host. Independent DAWs remained unverified. Formal release remained on hold. [Verification procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="マルチプラグイン操作の現状と共通ホスト契約を整理する"></a>
## Document current multi-format support and the shared host contract

At develop `8506af22`. The review covered VST3, CLAP and AUv3 references, local JSON pipe and MCP support, and AAX publication conditions. The design notes define responsibilities of contract, host, format adapter and client, and describe AI proposals, approval and recovery. This was a study without SDK or normative changes. Independent DAW measurements and AAX independent-host conditions were unverified. Next was comparing save, restart and Undo evidence from an independent host with `check_parameter_checkpoint.py --host-adapter`. Formal release remained on hold. [Research and design notes](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="ネイティブ通知の振り分けと再接続後の提案を4言語で揃える"></a>
## Align native notice routing and proposals after reconnect

At develop `f79adfc2`. Four editions cover routing by connection token and conditions for applying proposals after reconnect. Both SDKs tested native VST3 on Windows. A Tool that reconnects while waiting rejects notices and proposals from the old link and fetches the new revision once. Saved ZIP members and Undo matched across SDKs. Four diagrams and 20 local links were checked per language. Missing translations fell from 282 to 246. [Route native notices](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment) · [Apply a proposal after reconnect](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="手元の編集を破棄して保存済みostfpを開く手順を揃える"></a>
## Align the procedure for discarding local edits and reopening saved OSTFP

At develop `324aafec`. The four Project Sync editions document explicit discard and reload. Successful reload publishes to existing subscriptions, clears earlier Undo and Redo, and carries forward the save token from the read. A stale confirmation or view generation failure preserves the session. The Windows VST3 and separate Node.js process examples were included in checks of three sequence diagrams, three API and command literals and 21 local links per language. Missing translations fell from 312 to 282. [Discard and reload specification](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="保存管理プロセスの停止からの復旧を4言語で揃える"></a>
## Align recovery from save-coordinator shutdown in four languages

At develop `166c5252`. The four editions document looking up the original operation’s receipt separately from the current OSTFP after a coordinator stops, and retrying a retained ZIP with original operation ID and storage revision. Two sequence diagrams and 21 local links were checked per language. Windows reference tests in both SDKs matched eight shutdown cases, five retained-ZIP cases and both retry orders for identical ZIPs with distinct IDs. Missing Project Sync segments fell from 333 to 312. [Recover after the coordinator stops](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops) · [Retry with the retained ZIP](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="project-syncの再読込と保存応答の回復を4言語で揃える"></a>
## Align Project Sync reload and lost-save-response recovery in four languages

At develop `921d6da3`. The four editions explain carrying forward the storage revision on OSTFP reload and recovering from a lost save reply. They distinguish a committed save with a lost reply from another operation ID saving identical ZIP bytes. Three sequence diagrams, 22 local links and existing heading targets were checked per language. Missing Project Sync segments fell from 360 to 333. Prior AUv3 and save-evidence revalidation passed. [Reload specification](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward) · [Recover the save response](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="project-syncの購読切り替えと外部dawの検証手順を揃える"></a>
## Align Project Sync subscription changes and external DAW verification

At develop `e9e6276a`. The four reader editions document replacing subscriptions, connecting a new VST3 reader, discarding queued old notices and comparing save and reload traces from an external DAW. Existing heading anchors were retained. Checks covered two sequence and verification diagrams and 24 local links per language. Missing Project Sync segments fell from 384 to 360. Prior AUv3 and save-evidence verification passed. [Verify subscription replacement](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change) · [Verify an external DAW](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#check-an-external-daws-project-sync-trace)

<a id="parameter-catalog全体を4言語で再生成できるようにする"></a>
## Make the full Parameter Catalog regenerable in four languages

At develop `395d4408`. The four editions now cover typed proposals, routing to multiple devices, block automation and post-save sync views. All 177 missing segments were resolved and the four editions regenerated. Checks covered 15 headings, 169 API and JSON literals and 31 local links per language, plus 21 incoming heading references. Prior AUv3 and save-evidence revalidation passed; Ubuntu distribution stopped at the repository-wide translation check. [Parameter Catalog](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="パラメーターの識別と値の変換を4言語で揃える"></a>
## Align parameter identity and value conversion in four languages

At develop `edcdece3`. The Parameter Catalog introduction now matches the spec on project and catalog revisions, four permissions for reading, writing, automation and modulation, numeric, Boolean and choice values, linear mapping and the 65,536-byte input limit. Checks covered 38 API and JSON literals, ten table rows, language switching and reference links. Missing segments fell from 264 to 177. Prior AUv3 and save-evidence verification passed. [Identity and capabilities](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#identity-and-capabilities)

<a id="保存点の置き換えとvst3提案の7項目を4言語で揃える"></a>
## Align persisted replacement and the seven VST3 proposal fields

At develop `462e862b`. The Parameter Catalog reader editions now match the spec for replacing a saved point. A table lists seven fields including a positive decimal revision string, lowercase SHA-256 and normalized values before and after replacement. The guide identifies six fields sent to the VST3 Tool, seven returned fields, and host commit and Undo conditions. Four-language checks covered 13 inline literals and four reproduction links. Missing segments fell from 336 to 264. Prior AUv3 and save-evidence verification passed. [Replacement specification](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

<a id="保存済みオートメーションの挿入と削除を4言語で参照できるようにする"></a>
## Document persisted automation insertion and removal in four languages

At develop `375f75e6`. Separate Parameter Catalog reader sections on inserting and removing saved points now match the spec on vacant ticks and held values, conditional save, contention and post-Undo sync views. Checks covered 25 API and JSON literals and four reproduction links in each language. Missing catalog segments fell from 438 to 336. The preceding AUv3 and save-evidence revalidation passed. [Insert specification](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-insertion) · [Remove specification](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-removal)

<a id="時間指定レンダーとpcm取得の契約を4言語で読めるようにする"></a>
## Document timed rendering and PCM retrieval in four languages

At develop `2a96d7ac`. Four-language Parameter Catalog editions gained sections on linear ramps, looking up timed offers and PCM exceeding the inline limit. Existing sections were preserved, and 62 inline API and JSON literals, three heading targets and links to the reference test were checked in each language. Full catalog translation had 438 missing segments. Prior AUv3 and Windows/macOS evidence revalidation passed. [Linear ramp specification](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

<a id="ostf-toolsの保存と再起動の手順を4言語で更新する"></a>
## Update OSTF Tools save and restart procedures in four languages

At develop `b08cfe9f`. Guides in English, Japanese, Spanish and Simplified Chinese now describe evidence for contention during approval, retrieving operation results, matching saved devices and two startups from the same saved version. All four retain test commands, with zero missing translations in the guide check. Native macOS AUv3 CI and Linux verification of Windows and macOS evidence passed. [Test procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925459254) · [Reverify save evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925797418)

<a id="同じ保存版の再起動結果をオフラインで検証する"></a>
## Verify same-version restart evidence offline

At develop `56641aa9`. Revision 4 evidence records proposals, rejection, receipt lookup, PCM, saved revision and OSTFP identity from opening the same package twice. Revalidation checked Windows evidence and rejected four mutations to outcome, receipt, PCM and OSTFP hash. An AUv3 CI issue with multiple parameters was fixed by selecting gain using its published semantic ID. [Reproduction procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="同じ保存版を開き直しても前の提案を拒否する"></a>
## Reject earlier proposals even when reopening the same saved version

At develop `bf016ddf`. Windows VST3 and CLAP reproduced an earlier proposal being applied after reopening the same OSTFP. The reference host now issues a fresh identity on each startup. The old proposal returns `wrong-target` in the new host. Operation results, the saved version, OSTFP SHA-256 and audio remain unchanged. Native evidence moved to revision 3, with verification retained for earlier records. [Reproduction procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="承認中に別のクライアントが保存したostfpを保つ"></a>
## Preserve OSTFP saved by another client during approval

At develop `93e5b2c0`. While an MCP VST3 change awaited approval, another client on the same host changed CLAP gain from 50% to 12.5%. The approved VST3 proposal became `stale`, and only the client that committed the CLAP change could retrieve its result. Reopening the saved OSTFP in a new CLAP instance confirmed 12.5% output. CLAP Undo restored the pre-edit OSTFP byte for byte. Windows checked SQLite rollback journal and WAL. [Reproduction procedure](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

<a id="mcp経由で承認中の値の競合を確認する"></a>
## Verify a concurrent value change during MCP approval

At develop `ebb3e1e3`. A separate MCP process reproduced a gain change during approval in VST3 and CLAP. The old proposal returned `isError: true` and `stale`, preserving the changed value. Checks covered the existing committed revision, the other instance, retrieving the operation result and impact on Undo. The AUv3 example’s link to the relocated Python API reference was updated. [MCP test procedure](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

<a id="承認中に変わったプラグインの値を保持する"></a>
## Preserve plug-in values changed during approval

At develop `dd199efd`. A test changes host-side gain to 12.5% while OSTF Tools approval is pending. The proposal for 25% became `stale` when rechecked after approval, preserving the 12.5% value and the other instance. Native Windows VST3 and CLAP confirmed that the rejected proposal left no committed revision, operation result or Undo entry. The same test and PCM comparison were added for AUv3 to run on macOS CI. [Reproduction procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="古い提案と要求idの再利用を共通試験で照合する"></a>
## Check stale proposals and request ID reuse in the shared test

At develop `ce9e6980`. Two cases joined the common gain-edit test. Resending an applied proposal with a new request ID returns `stale` without saving a result. Using the same request ID for a different validated proposal returns `request-id-conflict`, and the original result remains retrievable. Windows VST3, CLAP and the JavaScript reference host verified committed revisions, playback samples and Undo. macOS AUv3 calls the same test and was to be checked in updated CI. [Reproduction procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="開発記録19012000を参照できるようにする"></a>
## Restore navigation to development entries 1901–2000

From `21d5e8e3` on develop, the four history indexes link to entries 1901–2000. The Japanese page keeps the original notes and the English page shows the verification record captured at the time. The Spanish and Simplified Chinese pages provide summaries with links to the detailed evidence in the same commit. Next, reconcile the remaining history pages and existing links. [History index](PROGRESS.md)

<a id="最近の開発記録を4言語で復元する"></a>
## Restore recent development records

From `784500a1` on develop, the reader can regenerate a selected archive without renumbering earlier pages. Entries 2001–2023 cover Portable DSP, Phrase auditioning and Tools persistence, and are linked from all four indexes. Earlier index rows remain intact. The next step is to verify remaining history archives the same way. [History index](PROGRESS.md)

<a id="portable-dspの4言語マニュアルを揃える"></a>
## Align the four Portable DSP manuals

From `d87902be` on develop, all four manuals cover band-pass, notch, bell EQ, 24-bit WAV, MCP format discovery and OSTFP replay. The check matched 321 code blocks, 231 source anchors and 351 local links, including language navigation. The maintained manuals now require source code and anchor parity. The preceding Windows and macOS distribution and Portable DSP CI passed. Ubuntu stopped at the repository-wide translation check: 14,365 of 49,503 collected segments were missing. Next, reconcile the generated development history with the existing readers. [Portable DSP manual](../sdk/portable-dsp/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

<a id="sdkの4言語apiリファレンスを再生成する"></a>
## Regenerate the SDK API readers

From `02e56c56` on develop, reviewed text covers saved device automation, generation Providers, meter and candidate checks. The 164 generated pages had no missing translations and passed checks on API names, examples, language switches and 63,331 local links. The four operation guides add six freeze summaries and link to the complete original contracts and examples. Portable DSP and Windows and macOS distribution passed; Ubuntu stopped at the global translation check. The full operation guide and history still need work. Next, reconcile the Portable DSP manual. [API reference by language](../../../../sdk/reference/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

<a id="music-generation-engineの4言語資料を文書索引につなぐ"></a>
## Link the four Music Generation Engine editions

From `2f07cc3a` on develop, the four existing editions became one document in reader generation. Removing duplicate source entries reduced missing catalog segments from 18,802 to 15,946. The check covered four indexes, language buttons, ten shared anchors, local links and generated API links to each language. Missing translations, stale examples and ungenerated history remain. Restore the other readers from the catalog collection. [Design proposal](../../../MUSIC_GENERATION_ENGINE.md)

<a id="wavツールの対応形式をmcpから取得する"></a>
## Discover WAV formats through MCP

From `2e2545ae` on develop, `tools/list` exposes input and output formats for filters and the standalone WAV tools. Both Windows server tests passed. They identified 24-in-32 PCM as input-only and inspection as having no output format. Ubuntu Portable DSP passed the preceding 24-in-32 check. With API links fixed, Windows and macOS distribution passed. Ubuntu packaging passed, then localization stopped with 18,715 missing segments. Next, compare the gap with the previous catalog. [Format discovery](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

<a id="32ビット枠に格納された24ビットwavを処理する"></a>
## Filter 24-bit WAV in a 32-bit container

From `b9d4fe74` on develop, five WAV filters accept 24 valid bits in 32-bit WAVE_FORMAT_EXTENSIBLE PCM. They write packed PCM24 and report `sourceContainerBits: 32`. On Windows Python 3.12, equivalent packed and 24-in-32 inputs produced identical CLI and MCP output. Full-width PCM32, nonzero padding and truncated input were rejected without output. Prior and current DLL tests passed. Next, check GitHub Actions and align the format descriptors with existing WAV tools. [Usage guide](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

<a id="python-apiリファレンスのサンプル参照を更新する"></a>
## Refresh Python API example links

From `3e684023` on develop, regeneration moved the example line links for `inspect_native_ostfp_candidate` and `render_portable_dsp_serial`. Windows reproduced the distribution failure before the change and passed the read-only `tools/check_public_api_index.mjs` check afterward. Next, check hosted distribution and PCM24. [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="ハイパスとローパスで24ビットwavを処理する"></a>
## Process PCM24 with high-pass and low-pass

From `d7f8a48f` on develop, high-pass and low-pass use packed PCM24. In a 481-frame stereo Windows test, low-pass preserved signed DC below one PCM16 step and high-pass removed it. Outputs matched byte for byte across 256-frame CLI and 127-frame MCP blocks on both DLLs. Portable DSP CI passed. Distribution detected stale generated Python audio API text; investigate with `tools/check_public_api_index.mjs`. [Usage guide](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="3種類のフィルターで24ビットwavを処理する"></a>
## Process PCM24 through three WAV filters

From `2d9cb5e6` on develop, bell EQ, notch and band-pass added packed PCM24 to CLI and local MCP. The mono Windows signal below one PCM16 step was retained by band-pass, with identical results across 257- and 1024-frame blocks. Checks also covered odd RIFF padding, byte-identical 0 dB bell bypass, notch attenuation and no output from truncated data. PCM16 tests passed on both DLLs and Ubuntu passed the band-pass OSTFP replay. Next, reuse the I/O for cutoff filters. [PCM24 usage](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

<a id="バンドパスをostfpに保存して再生する"></a>
## Replay a band-pass in OSTFP

From `45ca264b` on develop, the existing Biquad comparison gained `--band-pass`. On Windows, Python and JavaScript matched all 4,800 stereo Float64 frames at 48 kHz, and Float32 rounding matched the C ABI. At Q 5, gain was 0.000 dB at 1200 Hz and −28.092 dB at 6000 Hz. Both Validators reported zero diagnostics and all three existing Python comparisons passed. Next, check Ubuntu and evaluate reuse of PCM24 I/O. Independent DAW replay remained unverified. [Comparison procedure](../sdk/portable-dsp/README.md#band-pass-biquad-project)

<a id="バンドパスをwavとローカルmcpから使う"></a>
## Expose the band-pass to WAV and MCP

From `c40c753e` on develop, the PCM16 WAV CLI and MCP `portable_dsp_wav_band_pass` isolate a selected band. Windows stereo at 48 kHz measured 0.000 dB at 1200 Hz and −28.099 dB at 6000 Hz. CLI at 1024 frames and MCP at 257 produced identical WAVs. Invalid values, no overwrite and absence on the old DLL were checked. Native CI passed on Ubuntu, Windows and macOS. Next, add OSTFP replay in `examples/sdk/compare-high-pass-biquad.py`. [WAV and MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

<a id="portable-dspで周波数帯を取り出す"></a>
## Design a band-pass in Portable DSP

From `7ccea7f8` on develop, C++, the C ABI preview and Python gained a band-pass designer. Windows Release passed 14 native tests and nine Python tests with each DLL. At 48 kHz and Q 5, the 1200 Hz center was 0 dB within tolerance and 6000 Hz retained less than 5% amplitude. Float32 output matched at 257 and 1024 frames. Invalid C settings preserved existing coefficients. Earlier notch OSTFP and MCP checks passed on Ubuntu and WAV jobs completed on Windows and macOS. Next, verify hosted band-pass and connect WAV processing. [Band-pass example](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

<a id="ノッチフィルターをostfプロジェクトに保存して再生する"></a>
## Replay a notch in OSTFP

From `2ac10d54` on develop, `--notch` extends the Biquad comparison. Windows Python and JavaScript matched 4800 stereo Float64 frames at 48 kHz, and Float32 rounding matched the C ABI. With Q 1, the final 50 ms measured −92.133 dB at 60 Hz and −1.597 dB at 120 Hz. Both Validators reported zero diagnostics and the high-pass and bell EQ examples passed. Next, check `portable-dsp-standalone` on Ubuntu. Independent DAW replay remains unverified. [OSTFP comparison](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

<a id="ノッチフィルターをwavとローカルmcpから使う"></a>
## Apply a notch to WAV and over MCP

From `053fd2e4` on develop, a PCM16 CLI and `portable_dsp_wav_notch` use the same processor. On Windows stereo at 48 kHz, 60 Hz fell by more than 75 dB RMS in the final 100 ms, while 120 Hz changed by −0.076 dB. CLI at 1024 frames and MCP at 257 produced identical WAV bytes. Invalid settings, no overwrite and absence on the older DLL were checked. The older DLL suite and preceding native CI passed on Ubuntu, Windows and macOS. Hosted results and independent DAWs remained open. Next, start the saved-notch comparison in `examples/sdk/compare-high-pass-biquad.py` and its JavaScript companion. [WAV and MCP example](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

<a id="portable-dspでノッチフィルターの係数を作る"></a>
## Design notch filter coefficients

From `a6281992` on develop, C++, the C ABI preview and Python can design a notch from frequency and Q. Windows Release passed 14 native and eight Python tests and identified the missing function on an older DLL. At 48 kHz, the last 100 ms measured −153.6281 dB at 60 Hz and −0.0765 dB at 120 Hz on a separate channel. Processing at 257 and 1024 frames matched byte for byte. The earlier bell EQ OSTFP replay hash was unchanged, and Ubuntu passed the previous two-SDK replay and Validators. Next, check hosted results and expose WAV and MCP. [Notch example](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

<a id="ピーキングeqをostfプロジェクトに保存して再生する"></a>
## Replay bell EQ in OSTFP

From `757ed729` on develop, the Biquad comparison uses `--peaking-eq` to place standalone coefficients in a 48 kHz OSTFP. Two Windows runs produced identical archives and audio artifacts. Python and JavaScript matched all 4800 stereo Float64 frames, and Float32 rounding matched the standalone C ABI. Gain measured +6.000 dB at 1200 Hz and +0.241 dB at 6000 Hz. Both Validators reported zero diagnostics and the previous high-pass example passed. Ubuntu passed the earlier WAV and MCP example. Next, verify the new OSTFP replay on Ubuntu. [Reproduction procedure](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

<a id="ピーキングeqをwavとローカルmcpから使う"></a>
## Apply bell EQ to WAV and over MCP

From `5161b52b` on develop, PCM16 CLI and local MCP expose bell EQ. The Windows stereo test at 48 kHz measured +6.000 dB at 1200 Hz and +0.241 dB at 6000 Hz. The 257-frame MCP and 1024-frame CLI matched byte for byte. At 0 dB, output matched the input. Invalid center or Q wrote no file and existing files were protected. The older DLL advertised high-pass without the new EQ. Next, check Linux MCP and replay the coefficients in an OSTF Biquad. [WAV and MCP input](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

<a id="portable-dspでピーキングeqの係数を作る"></a>
## Design bell EQ coefficients

From `ea60f838` on develop, `design_peaking_eq` accepts center, Q and gain in standalone C++, the shared C ABI preview and Python. Windows Release passed 14 native and seven Python tests. At 48 kHz, +6 dB at 1200 Hz gave about 1.995 times the input amplitude, and Float32 matched across 257 and 1024 frames. Checks included invalid settings and rounding near unstable poles. The preceding Ubuntu short-note audition passed. Next, verify Linux and macOS and connect WAV I/O and MCP. [EQ example](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

<a id="短いノートを元の長さの中で試聴する"></a>
## Audition short notes within their saved length

From `13dff15f` on develop, audition adjusts the shared attack and release to fit the shortest selected note. Twelve Windows tests passed. A 200-frame bass note in bar 2 of 6/8 used 100 frames each for attack and release. The direct and MCP WAVs matched for all 90000 frames and were silent after the note. Existing WAV hashes matched. Next, check the short note in `portable-dsp-standalone`. [Audition procedure](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

<a id="生成したフレーズのパートを選んで試聴する"></a>
## Audition selected parts of a generated Phrase

From `39614b13` on develop, direct and MCP auditions gained `--part`. Eleven Windows tests passed, and an absent part wrote no output. In bar 2 of 6/8 with a tempo change, the bass-only audition with note velocity matched across both paths for 90000 stereo frames. Default full-mix and velocity-aware hashes stayed the same. The existing bar and track diagram covers solo playback. Ubuntu passed the earlier velocity audition. Next, compare the selected-part case in `portable-dsp-standalone`. [Audition procedure](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

<a id="試聴でノートのベロシティーを反映する"></a>
## Use saved note velocity in auditions

From `b270a5d8` on develop, direct and MCP auditions gained `--note-velocity`. Ten Windows tests passed. Rendering bar 2 of 6/8 with a tempo change and all velocities at 64 produced identical 90000 stereo PCM16 frames at 48 kHz, using 257-frame MCP and 4096-frame direct blocks. Default gain matched the existing WAV hash. The existing diagram still applies because the option only changes note gain. Linux CI had replayed both Windows and macOS device evidence. Next, compare the audition in `portable-dsp-standalone`. [Audition procedure](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars) · [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

<a id="再起動後に保存済みデバイスとの対応を照合する"></a>
## Verify saved device bindings after restart

From `b3569871` on develop, the native host lists each instance's saved channel and device IDs. On Windows the VST3 and CLAP run passed Save, restart, Undo and replay with `--require-device-bindings`. Replays that shared, swapped or omitted a saved binding while retaining product IDs were refused. The previous Linux CI had checked the origin commit and checker identity of both Windows and macOS artifacts. Next, verify same-product AUv3 instances on macOS and replay on Linux. [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [Verification procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="公開した検証記録を作成コミットと照合する"></a>
## Verify published evidence against its source commit

From `7884dc3a` on develop, `--source-commit` records the generating SHA on both CI hosts. Linux checks this SHA and the actual checker file identity. Windows VST3 and CLAP verified and recorded a test SHA and rejected a different SHA or checker digest. Existing evidence still replayed in default mode. The preceding Linux job replayed artifacts from both Windows and macOS. Next, review the new SHA-pinned CI and use the same method with another host. [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
