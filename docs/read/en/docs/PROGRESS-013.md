<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-013.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-013.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-013.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-013.md)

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

[All entries](PROGRESS.md) · 1201–1300

<a id="プロジェクト内の基準音と外部テイクを照合"></a>
## Check a take against an audio reference inside the project

The SDK 0.10.0 candidate at 99f62ce7 passed all five CI jobs across two attempts. Three installed builds reproduced the saturation sweep within tolerance. The npm archive, wheel, source ZIP, verification report and checksums are staged in artifacts/sdk0100-preflight/assets. The source archive matches the clean checkout receipt. The candidate awaits version-specific publication approval.

For development SDK 0.11.0 the project contains the 16-bit reference. The host supplies the 24-bit take. The installed Windows packages both measured one quantization step across two frames and identified subject as the only external resource. Each passed six checks for missing or changed evidence, limits, and an attempted replacement of the bound reference. The four guides reuse the measured stereo figure because the recordings are identical to the standalone example. Next, verify CI installations and replay the saved audit with its package and external evidence.

At f255e85f the five CI jobs passed. The Windows, Ubuntu and macOS artifacts all record clean matching checkouts, the same result for the standalone sample and the wave-pcm-comparison declaration in both installed SDKs.

`develop` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46438199951) · `f255e85fb657ee14473ae59cfebbcf50f036a7d3` · [0.10.0 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756) · [PCM](../../../guides/en/audio.md#pcm-depth) · [OSTFP](../../../../examples/sdk/pcm-depth/reference-project.ostfp)

<a id="16ビットと24ビットのテイクの最小差を測定"></a>
## Measure a one-step difference between 16- and 24-bit takes

Both bindings computed a peak difference of 1/8,388,608 at the second right-channel sample of the example. The installed Windows npm and wheel examples both printed “unmet 2 1”. Shared tests cover two metrics, signed extremes, mono padding, a frame window, mixed depths and mismatched decoder declarations. The illustrated guide shows the actual sample values.

The next check is to compare the installed outputs on Linux and macOS and confirm the new decoder and capability appear in both packaged SDKs. The macOS distribution job for the earlier saturation candidate was cancelled before a runner executed its steps; that job alone was requested again.

`develop` · `31cc1a6fbdb6e44dc307cbf114674b1eb22d887f` · [PCM](../../../guides/en/audio.md#pcm-depth) · [JSON](../../../../examples/sdk/pcm-depth/report.json)

<a id="24ビット録音と参照用pcmを比較する"></a>
## Compare 24-bit recordings with signed PCM references

The 0.10.0 source correctly reported an unsupported format for seven cases under both metrics in both bindings. Five numerical expectations were independently checked with exact rational arithmetic. The next implementation extends the existing comparison operation; the candidate renderer has already been pushed with its original scope.

`develop` · `99f62ce7979d5e2dae3bdc07cd1462c9fcbe5983` · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756)

<a id="sdk-0100候補版の配布物を検証する"></a>
## Verify the SDK 0.10.0 candidate packages

The package metadata now identifies the candidate. Install the npm archive and wheel, check the runtime versions and DSP offers, repeat the stereo measurement and reopen the source ZIP with its examples, fixtures, manuals and API index. The published baseline is SDK 0.6.0.

`develop` · `4bfceefc92678d64d3ff5d63944cbddd0231dbc0` · [SDK 0.10.0](releases/SDK-0.10.0.md) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

<a id="sdkの案内から公開済みのインストーラーを開く"></a>
## Find the published installer from the SDK overview

The SDK overview linked to an unpublished tag and displayed an older version. GitHub Releases confirmed SDK 0.6.0 and its npm and Python archives. The overview now links to that release. The development scope points to its own verification record, and the guide labels identify this branch’s capabilities.

Across the three CI systems, both renderers met the tolerance on the same 4,098 samples. The JavaScript and Python output bytes matched on Ubuntu; on Windows and macOS the hashes differed. All five CI jobs passed. The next step is to verify the fixed candidate packages against their source commit.

`develop` · `b66fa4661eafdbf8634eb304d8b9e7cda7ba3f89` · [SDK](../sdk/README.md) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

<a id="インストールしたsdkでソフトサチュレーションの精度を測定"></a>
## Measure the soft saturation curve in installed SDKs

The Windows run rendered 2,049 stereo frames. Against a 100-digit decimal reference, the maximum absolute errors were 1.39 × 10⁻¹⁶ in JavaScript and 7.04 × 10⁻¹⁷ in Python. Both met the 2⁻⁴⁸ limit even though their PCM hashes differed.

The distribution check now records the input and output hashes, runtime versions and the channel and frame with the largest error. Compare the reports from all three CI operating systems before freezing this SDK candidate.

`develop` · `762fb2dcb04b6c434873627989e8f4861346d65c` · [PCM](../../../guides/en/audio.md#soft-saturation) · [Python](../../../../tools/measure_serial_tanh.py)

<a id="インストールした両sdkでtanhサチュレーションを検証"></a>
## Verify static tanh saturation in the installed SDKs

Both development packages passed 11 independently calculated PCM cases on each of two DSP editions on Windows. The npm and wheel examples printed the same six-decimal stereo result. The earlier 0.9.0 artifacts returned the expected unsupported-format diagnostic for the same graph. The specification and the public release are unchanged.

Next, measure the maximum absolute error of the transfer curve across a wider signal range and record the runtime with the result. The preceding C++ milestone passed all five CI jobs, including the native Linux and macOS recording checks.

`develop` · `671934f0f2e8406e6236d7d289f3a1038bf2fc56` · [PCM](../../../guides/en/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json) · [C++ CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46424876437)

<a id="cとrustで同じ単体スコアの録音を照合"></a>
## C++ and Rust identify the same standalone recording

The Windows C++17 host passed the 54 tests used by Rust. Daybreak’s original 360,044-byte WAV matched the score, and the equal-length alternate take produced SDK.STALE_ARTIFACT. Both calls preserve the original files. The preceding Rust commit also passed both native CI jobs on Linux and macOS.

Next, check the native C++ run on Linux and macOS. In parallel, prepare reference PCM for the static tanh saturator and measure it against the published Portable DSP error bound.

`develop` · `be83812e4b6ae87d46ca696eaff6461e3172de78` · [C++](../sdk/cpp/README.md) · [Rust CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46423114115)

<a id="rustで選択した録音を単体スコアと照合"></a>
## Rust checks an explicitly selected recording

On Windows the Rust preview passed the same 50 standalone resource cases used by JavaScript and Python, plus four Daybreak checks. Both score editions recognized the original WAV and rejected the equal-length alternate. The host selects the file. The API reports measured identities even when the score has no saved digest.

Next, run the same native fixtures on Linux and macOS and check the C++ preview against the same Daybreak pair.

`develop` · `4f5e69c30b68c30bfa177d0d25d6dc4ef33b5ced` · [Rust](../sdk/rust/README.md) · [check_native_core_resource.py](../../../../tools/check_native_core_resource.py)

<a id="sdk-090候補の配布物を照合"></a>
## SDK 0.9.0 candidate artifacts verified

The five candidate jobs passed. The three platform receipts identify the same clean source commit and retain the measured outputs of both installed examples. The npm archive, wheel, source ZIP, verification record and checksums are ready. A separate Windows installation reproduced both audio outputs and the existing MIDI, migration and exchange results. The public SDK remains 0.6.0. The independent Rust catalog test also passed on Linux and macOS.

`6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46418855954) · [SDK 0.9.0](releases/SDK-0.9.0.md) · [Rust CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46420105408)

<a id="rustプレビューで単体スコアの曲名を確認"></a>
## Standalone score metadata in the Rust preview

On Windows the Rust catalog example read Daybreak in Core 5.4 and 6.0 with the WAV missing, replaced by an alternate take of the same length, or present and intact. All six runs returned the expected title and track list and preserved the score and available media. This confirms offline cataloging. The next native operation to investigate is identifying a host-supplied recording by resource ID and digest.

`develop @ 6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [Rust](../sdk/rust/README.md) · [Daybreak](../../../OVERVIEW.md#standalone-media)

<a id="3-osでハードクリップの出力が一致"></a>
## Hard-clip render passed on three operating systems

All five CI jobs passed on the implementation commit. Both bindings in the public SDK 0.6.0 also opened the shared project and reported its hard-clip graph as unsupported. The candidate distribution check now saves the output of both installed examples alongside the package identities. Next verify the artifacts against the candidate source commit.

`develop @ 9c0ab617708649d0a30986203e4dbab36b959bbe` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46417660895) · [SDK 0.9.0](releases/SDK-0.9.0.md)

<a id="開発版sdkでハードクリップをレンダリング"></a>
## Static hard clipping in the development SDK

JavaScript and Python rendered the same expected PCM bytes in both DSP editions. Each passed eight signal cases and seventeen parameter or signal-chain cases, including mono, stereo and a delay after the clip. Numerical failures retain only complete frames. The new offer covers fixed hard clipping. Automation and tanh remain outside its scope.

The Windows npm and wheel installations passed the distribution checks. Running the guide examples against those installations produced 0.625 and −0.625 for the left and right channels. All 5,136 localized API entries matched the public index. The next check uses clean CI checkouts on three operating systems.

`develop @ 8347f0cd70f1478de1bde24ae6784146b9e76d74` · [PCM](../../../guides/en/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="ハードクリップの適合試験を準備"></a>
## Hard-clip conformance baseline

Both installed SDK 0.8.0 bindings opened the stereo example and reported the graph as unsupported in both DSP editions across eight signal cases. The fixture specifies expected output bytes and the first numerical failure for the next implementation.

`develop @ 9bc50fceb9270b69358905cbb06075536b5b61d3` · [PCM](../../../guides/en/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

<a id="sdk-080候補の配布物を検証"></a>
## SDK 0.8.0 candidate packages verified

All five CI jobs passed for the same commit. The three operating systems recorded clean checkouts. The npm archive, wheel, source ZIP, verification report and checksums are staged locally. A separate offline install passed the MIDI, resource and migration cases, the peer transfer and strict TypeScript compilation. The public SDK is still 0.6.0. Publication of the two later SDK versions awaits version-specific authorization.

`develop @ 06c2a8948be4b9f8d0c188ff0a3828fb86330a98` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46411938875) · [SDK 0.8.0](releases/SDK-0.8.0.md)

<a id="上限ぴったりのスコアを移行する"></a>
## Migrate a score exactly at the byte limit

The development packages now accept the 6,288-byte Daybreak input with a score limit of 6,288. Both reject a limit of 6,287 and retain the same 360,044-byte recording. The original input and final output have their own checks, and the internal draft has a bounded workspace. Next, compare packages, source and CI evidence from the same release-candidate commit.

`develop @ 22beca8dbe208a980565ce3c2172ff028e2852a7` · [SDK 0.8.0](releases/SDK-0.8.0.md)

<a id="プロジェクト更新後に転送を再開する"></a>
## Resume a transfer after the project changes

Both receivers rejected a retained range from an earlier project revision of the same size and restored the updated project from new replies. The test passed with every pairing of the public 0.6.0 and development 0.8.0 packages. A separate boundary check found that a 6,288-byte standalone Core migration required an extra eight bytes in the score limit for the internal draft. The next step is to correct that boundary and test both sides of it.

`develop @ 6091bb440a0dadf1d38859a700b507d24d131e92` · [Daybreak](../../../guides/en/workshop.md#exchange)

<a id="javascriptとpythonでプロジェクトを受け渡す"></a>
## Transfer a project between JavaScript and Python

The installed public and development SDKs restored the same 7,116-byte project in both directions in all four version pairings. Each receiver accepted reverse order and an exact retry. Missing, miscorrelated and altered replies returned errors. The local pipe exercises wire interoperability. The cloud service and live transport have separate responsibilities.

`develop @ 98803f005cfb51cb41d04fa4ef2ae578f546f8e2` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46407575316) · [Daybreak](../../../guides/en/workshop.md#exchange)

<a id="録音フォルダを保ってスコアを移行"></a>
## Upgrade the score and keep the same take

Both installed SDKs migrated Daybreak from Core 5.4 to 6.0. The score bytes matched the distributed example and the 360,044-byte WAV remained identical. Each language passed 22 migration cases and 50 existing resource checks. The two example scores passed their respective official schemas. A strict TypeScript consumer compiled. Next, check a two-part project transfer between JavaScript and Python in both directions.

`develop @ 14ccc0407b49cdb81e97d3dcc960d9e511363b1e` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404963276) · [API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

<a id="録音を参照する単体coreの移行条件"></a>
## Standalone migration with external media

Both installed SDKs reported one unresolved resource in the existing 5.4 score-only migration, for both a pinned WAV and a resource without a pin. The separate resource check succeeded and kept the original score bytes. The resource-free baseline took the existing migration route. The next scope is explicit caller-supplied media for migration, with missing or changed files diagnosed before conversion.

`develop @ 3c6445e9da03143c8cea9a1ae4888589807fc9fe` · [Core](../../../OVERVIEW.md#edition-and-file-versions) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404326145)

<a id="単体coreの素材をidで照合する"></a>
## Look up a standalone Core resource by ID

The development SDK can compare supplied bytes against one declared Core resource. Each binding passed 50 cases from two editions, including duplicate IDs, a missing pin, a different take and byte limits. Both published schemas agreed on the shape of all 25 resource lists. The installed examples reproduced the Daybreak pin and a strict TypeScript consumer compiled. The previous title-edit commit passed all five CI jobs.

`develop @ 833dfd8eb3c7d11f80e50ffee27609716b738cb8` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46402454722) · [API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id)

<a id="曲名を変えたスコアから同じ録音を開く"></a>
## Reopen the recording after saving a title edit

JavaScript and Python produced identical score files. Only the title token changed. The original and WAV kept their bytes, and the declared relative URI led to the same WAV after reopening. A second save to an existing name failed without changing that file. CI for the preceding example found stale generated API links. The affected entries were regenerated.

`develop @ 8fd9e43f373dbcec48792d5c36afe6cc2d39b7e6` · [Daybreak](../../../OVERVIEW.md#standalone-media)

<a id="単体coreと一緒に届いた録音を照合"></a>
## Verify a recording delivered alongside a standalone Core file

Both installed SDKs distinguished the original WAV from an alternate take of equal length. Each also reported an absent digest, a missing file and an unknown resource ID. The illustrated example uses the existing byte identity API. The next check covers the saved URI and digest during a score-only edit.

`develop @ 625956fcf29cc61c065a9acd1732c09e2151b6ff` · [Daybreak](../../../OVERVIEW.md#standalone-media)

<a id="インストール済みcliとスキーマの検証"></a>
## Installed CLI and schema checks

The MIDI window passed all five CI jobs on Windows, Ubuntu and macOS. The Windows CLI checks also passed when rerun against the same installed packages. Running the Python binding cases in one interpreter preserved all 208 pass labels in order. The next case checks the WAV supplied with a standalone Core file.

`develop @ e4658330ed65b43920336a0ce9428a32366ae484` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46398574228)

<a id="開発版sdkでmidiコントローラーレーンを表示"></a>
## MIDI controller lanes in the development SDK

TypeScript/JavaScript and Python passed the same 50 cases for six message types, half-open source windows, signed clip offsets, raw bend values and diagnostics. All 30 existing phoneme tests still passed in each binding. The figure and runnable examples show the saved CC, pressure and bend values on D4. The API indexes list 390 TypeScript, 276 JavaScript, 486 Python, 89 C++ and 37 Rust entries.

Fresh offline packages reproduced the illustrated MIDI passage and a strict TypeScript consumer compiled. The aggregated local run reached its three-minute limit in the existing CLI suite after all 50 installed cases passed in each language. The CLI suite is being checked separately.

`develop @ 9379a295d8c807719596e9e7e1d2d2ec633b5f4b` · [MIDI](../../../guides/en/score.md#midi-messages) · [API](../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

<a id="クリップに記録されたmidiメッセージを読む"></a>
## Read authored MIDI messages in one clip

All five CI jobs passed after the macOS retry. Five release files were verified and the annotated tag exists locally. Automatic approval review blocked the main and tag push pending explicit authorization for SDK 0.7.0.

Verified 28 schema cases for stored MIDI messages and seven expected source windows against the held-note example.

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698) · [JSON](../../../../sdk/fixtures/core-midi-event-window.json)

<a id="sdk-070-の配布検証"></a>
## SDK 0.7.0 distribution verification

The first macOS run reached the 15-minute timeout in the inherited schema suite. The Windows and Ubuntu packages and both native preview jobs passed. Only the failed distribution job was restarted.

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698)

<a id="2026-11-30sdk-070-音素区間の実装と資料"></a>
## 2026-11-30 SDK 0.7.0 phoneme window

Both bindings passed 30 shared cases. The sample passed the published Core 6.0.0 schema. The four illustrated guides and source-derived index cover 388 TypeScript, 275 JavaScript, 484 Python, 89 C++ and 37 Rust entries. The next step is to verify installed packages in CI and compare public downloads.

`develop @ 424ae04079db5be92cd8473c80e972fffd5b4cc4` · [.github/workflows/sdk-distribution.yml](../../../../.github/workflows/sdk-distribution.yml) · [API](../sdk/API_REFERENCE.md#read-the-consonant-before-a-note)

<a id="2026-11-30sdk-060-正式公開"></a>
## 2026-11-30 SDK 0.6.0 published

The installed JavaScript and Python packages passed all 16 shared lyric cases on Windows, macOS and Ubuntu. Both native preview jobs passed. A separate offline Windows installation reproduced the illustrated chorus and compiled a strict TypeScript consumer. All five public downloads matched the verified artifacts byte for byte and by SHA-256.

Release source commit `0258b7f5c0b54965588183e8330a7696a8a4578c`

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278) · [SHA-256](../../../releases/receipts/SDK-0.6.0.json)

Next, consider handing authored phoneme events to vocal editors with their units, clocks and references.

<a id="2026-11-30sdk-060-歌唱ガイドと公開api"></a>
## 2026-11-30 SDK 0.6.0 vocal guide and public API

Generated the index from public symbols and checked 386 TypeScript, 274 JavaScript, 482 Python, 89 C++ and 37 Rust entries. The four singing guides illustrate the sample chorus, selection and lyric assignments. The example passed the published Core 6.0.0 schema. Next verify and publish the packages.

<a id="2026-11-30sdk-060-歌詞区間の実装"></a>
## 2026-11-30 SDK 0.6.0 lyric window implementation

Added lyric-window reads in both bindings. Sixteen shared cases checked notes, groups, boundary handling, diagnostics and input preservation. Next come API indexing, the singing guide and installed-package checks.

<a id="2026-11-30litecoreの保存範囲とアプリでのsdkの呼び分け"></a>
## 2026-11-30 · What Lite and Core store and where apps call an SDK

Added a Lite and a Core score for the same held D4. The guide compares song structure, key and local scale, CC, pressure, bend, vocals and audio files. It identifies the owners of production and collaboration data. The SDK diagram separates the browser UI, application HTTP API, Node.js or Python backend and local C++ or Rust previews.

Moved the support and feedback buttons immediately below the language selector on all four repository landing pages. The Lite and Core JSON diagram now appears on the overview page.

Both samples passed their published schemas. TypeScript and Python returned the same D4 in the chorus (ticks 3840–7680). Checked the button order in all four languages, text bounds in 25 diagrams and local documentation links.

<a id="2026-11-30単体スコアと素材フォルダの保存例"></a>
## 2026-11-30 · Standalone scores with a media folder

Revised the overview and ZIP diagrams. A standalone Core example links to its WAV by relative path. Sample scores passed the published schemas for 5.3, 5.4 and 6.0, and the WAV matched the digest in the 6.0 score. Introductory figures focus on use cases. The compatibility section covers older references and SDK migration limits.

<a id="2026-11-30日本語ガイドでのファイル名と用途の表記"></a>
## 2026-11-30　Japanese names for files and musical content

Japanese download buttons identify the format and extension. The guides introduce OSTF Lite through chord progressions, melody and song sections. The JSON identifiers and examples retain their published values.

<a id="2026-11-30規格全体の版とファイルに記録する番号の案内"></a>
## 2026-11-30　Edition labels and the versions inside music files

The introductory figures now use musical tasks as labels. Examples distinguish changes adopted in 6.0 from inherited 5.4 rules. The four overview pages include a lookup table for Lite, Core and OSTFP identifiers and the migration steps. The identifiers were checked against the distributed JSON and Manifests.

<a id="2026-11-30作りたいアプリから選ぶsdk入門"></a>
## 2026-11-30　Choosing an SDK for a music application

Replaced the language-selection diagram with four application examples. On Windows the C++ project reader and the Rust score example both returned the demo title and track name. The installation guide and API reference link to the commands and expected output.

<a id="2026-11-30jsonプロジェクト構成と実行時の全体図"></a>
## 2026-11-30　JSON, project layout and runtime diagrams

Buttons on the four landing pages now open the main documents and examples. The overview illustrates Lite and Core JSON, the actual members of two OSTFP projects, Tools auditioning and commits, DSP rendering and example operations in the SDK 0.5.0 language bindings. The score in the 6.0 demo package is byte-identical to its standalone file.

Checked the JSON paths, ZIP members, SHA-256 digests and device-to-DSP-graph reference against the examples. Browser rendering confirmed that text fits within the diagrams and buttons, including all 16 new diagrams and 64 new buttons.

<a id="2026-11-30github-資料の多言語化"></a>
## 2026-11-30 · GitHub documentation in four languages

The language selected on the README now carries through to the overview and its diagram, the guides, the specification reading edition and individual API entries. Each API language link opens the same identifier. Declarations and examples are shared across all four editions. [Directory](../README.md) · [Overview](../../../OVERVIEW.md) · [API reference](../../../../sdk/reference/README.md)

Added checks for shared examples, code blocks, public names, links and figures. Machine-assisted editions link back to their originals. This update covers repository documentation. The published specification and SDK assets retain their release bytes. Future API changes must update the corresponding entries in each language.

Across 472 reader pages in four languages, the checks covered 5,044 API entries (1,261 per language), 58,185 local links and 87 translated figures. A browser rendered all 91 figures, including the four ecosystem maps, with no text extending outside the canvas.

<a id="2026-11-30sdk-050-正式公開"></a>
## 2026-11-30 SDK 0.5.0 Officially announced

Tagged `sdk-v0.5.0` The issuing committee. `706fd8395183b200f1551cae15e13e27e636ff02`and Windows, Ubuntu, macOS distribution tests and the native preview of Ubuntu and macOS have been successful in five jobs. In the installed package of each distribution environment, 43 cases were played in order, 24 score position cases and 13 Lite cases passed in both languages. Even before the new introduction of Windows, the traditional repeat spacecraft was 5 sounds, the second accompanying score was 4 sounds, the publication examples were verified in JavaScript and Python, and the public type of TypeScript was compiled in strict settings. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46349240209) · [Recovery Score and Programs.](../../../../examples/sdk/visit-note-window)

All five files of GitHub Releases were obtained from the public URL and matched the prior file with the full byte length and SHA-256 file. Tags' Japanese and English manual, playgrounds, sample spots, total diagrams, API aggregate index and Python index also matched the public URL issued committees. The next time, the song software will order the requirements for delivering the saved lyrics and notes within the specified score area. [Public recording.](../../../releases/receipts/SDK-0.5.0.json) · [The design.](../../../guides/en/score.md#visit-parts)

<a id="2026-11-30sdk-050-発行候補"></a>
## 2026-11-30 SDK 0.5.0 Release Candidate

In Core 6.0.0’s limited play plan, each Visit Part adds examples of switching fixed play and no sound on track. Maintain the signature of play-range search and check the same 43 cases in both TypeScript/JavaScript and Python, the traditional score location search 24 cases. If an external play is needed and there is no unidentified track remaining, the diagnosis will include Visit outside the range. [Changed API.](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [common case.](../../../../sdk/fixtures/core-visit-note-window.json)

From the SDK output, the accompaniment was rested during repetition and the melody's separate take sounded. 4 Language Operating Examples, Introduction Guide and Distribution Names. Following the API declaration and index, we verified 42 pages, 1,261 items, 7,902 internal links, 10 music charts and 545 references on the manual sample 135 pages. The standard field definition is sufficient to the existing Part Rule of 6.0.0. The following is the isolation distribution examination of the candidate committee. [Examples of design and operation.](../../../guides/en/score.md#visit-parts) · [Release note](releases/SDK-0.5.0.md)

<a id="2026-11-30sdk-040-正式公開"></a>
## 2026-11-30 SDK 0.4.0 Officially Released

issued committee. `e5d1349362e521b0b485b79b09baf6e4d7215999`The tag is `sdk-v0.4.0`and Windows, Ubuntu, macOS distribution tests and native verification of Ubuntu and macOS were successful. The first distribution test for macOS was timed out in 15 minutes and the same committee's corresponding job was run again. In both languages installed SDKs, 27 new play-range search cases passed, 24 existing score location search cases passed, and 13 Lite search cases passed. The API Reference 42 page has 1,261 items, 7,899 internal links and 9 images that show musical behavior. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46344595467) · [Examples and scores.](../../../../examples/sdk/visit-note-window)

Get 5 files from the public URL and verified distribution matched all byts, length, SHA-256 . The full chart, the description page on the tag, the API index and the Python index were also obtained without certification and matched with the content of the publishing committee. In Windows’s new introduction, the published JavaScript and Python examples were able to produce the same five sounds and compile the public type of TypeScript with strict settings. The next time the case is mixed with a fixed play and no-sound track within the same Visit to be added to both languages. [Public file recording.](../../../releases/receipts/SDK-0.4.0.json)

<a id="2026-11-30ostf全体図と仕様分野別api索引"></a>
## 2026-11-30 OSTF Total Chart and Specifications Indicator API

One diagram now connects Lite chord charts, playable Core Scores, OSTFP projects with assets, and proposals exchanged by hosts and tools. Each API entry identifies its document or contract and cross-area operations appear in both indexes. This reader’s guide refers to the published definitions for conformance. We classified all 1,261 entries across five languages and verified 7,899 internal links in 42 API pages, 11 overview destinations, and 540 link destinations from 134 manual and example pages. We rendered and checked the overview locally for web display. It is included in the SDK 0.4.0 source distribution. [The whole chart.](../../../OVERVIEW.md) · [The API Reference](../../../../sdk/reference/README.md)

<a id="2026-11-30sdk-040-発行候補"></a>
## 2026-11-30 SDK 0.4.0 Release Candidate

The former committee `3d424fd`and For a single Core 6.0.0 fixed limited plan, TypeScript / JavaScript `readCoreVisitNoteWindow` and Python. `read_core_visit_note_window`in both languages. `CoreVisitNote` Add to it. Keep the existing Source Tick API. In total, 27 cases were repeated, Visit separate Comp, explicit noise, Section consecutive, gap gate cutting, upper limit and diagnosis were verified in both languages, and the existing Core 24 cases passed in both languages.[Score](../../../../examples/sdk/visit-note-window/repeat.ostf) · [Contract and Parameters.](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

The diagrams draw two melodies from the same score position from the SDK performance result. Updated Score Manual and Execution Applications for Target Indices, Language Indications API, Introduction Materials, Japanese English and four other languages. The standard and definitions of all fields are ⁇ ined at 6.0.0 because they are sufficient to the existing note cut comp rules. C++ and Rust declarations are the range of existing preview. Release Candidate Committee's isolated distribution exam and public download.

<a id="2026-11-30sdk-030のapiを音楽制作の目的から選ぶ"></a>
## Select 2026-11-30 SDK 0.3.0 API for music production purposes

I added the API to the index of 5 languages "What I want → First Calling". In the beginning of each public item, the results that are used and obtained shall be recorded, and the arguments, return values and type members shall be published in a searchable text. In the C++ code range, it follows the area used to display the code spectator from the score opening function.[The purpose of the API reference.](../../../../sdk/reference/README.md)

Notes, velocity, tempo and seconds, code intervals, expression curves, straight line DSP input and output, and the range chart of Core/Lite were also published in the operations. Notes divide 20 tick stops on the same pitch, and DSP confirms that the front sample +1 of the left channel is −2 after 2 frame with Python SDK output. The tempo chart is an example of calculations using the C++ clock verification example. All eight pictures were drawn and checked locally.[Input and calculation of the map.](../../../../tools/api_reference_music.py)

The reproduction comparison with the public declaration, 42 pages in five languages, 1,256 items of use and results, graphs and mutual references linked. No changes to the SDK console, reconstruction of the distribution, and updates of the publicated tags have been made. The following API adds also to write the purpose and results, and a chart that describes the play and storage position when you visit the same bar again in Limited Visit, along with the corresponding implementation examples.

<a id="2026-11-30sdk-030-正式公開と図解リファレンスの検証"></a>
## 2026-11-30 SDK 0.3.0 Official Publication and Imaging Reference Verification

Release source commit `34e9873cfacbd09ce21e701a5977a63fda7b70a5`and tag `sdk-v0.3.0`and TypeScript 381 Declaration, JavaScript 272 Runtime Export, Python 477 Public Name, C++ Preview 89 Declaration (including Overload), and Rust Preview 37 Public Items. 42 pages link 5,994 and reference SVG 1,142 points were tested. Recycling comparison with the Declaration is carried out in 3 environmental distribution CI. A different image and sections were also assigned to the function including the same writing as the C++ type. [Language Reference.](../../../../sdk/reference/README.md)

Windows, Ubuntu, macOS and native verification of Ubuntu and macOS have successfully reached five jobs. Windows also introduced new npm and wheel for release and published TypeScript, JavaScript and Python introduction examples, Core’s 24 case and Lite’s 13 cases are confirmed in both implementations. The re-generation result of the area chart is the same as commits. C++17 and Rust 1.85.1 were also compiled and executed. All five files of GitHub Releases were recovered from the public URL and matched the length before distribution, SHA-256 and full byte. [Verification records.](../../../releases/receipts/SDK-0.3.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46335619232)

Next, map playback order to Source Tick for a Score that repeats a finite Visit over the same interval and has a different Comp for each Visit. The specification is 6.0.0. Advanced audio and external engine integration remain in the SDK coverage plan.

<a id="2026-11-30sdk-030-発行候補と全公開apiの図解"></a>
## 2026-11-30 SDK 0.3.0 Release Candidate and Full Public API Design

Single Core area search is implemented in both languages and the limit, scope, use, percussion, false value, etc. is confirmed in 24 cases. We responded to the API index in five languages, declaration, use examples, and I/O charts. The candidate committee will carry out the distribution verification, and will follow public things after the issue. [The reference.](../../../../sdk/reference/README.md) · [Use of example.](../../../../examples/sdk/core-note-window)

<a id="2026-11-30sdk-020-正式公開と規格楽曲ライブラリ"></a>
## 2026-11-30 SDK 0.2.0 Official Publication and Standard Music Library

Release source commit `0b35ca83e6264ce060f213eda53320a97cf42434`and tag `sdk-v0.2.0`and Windows, Ubuntu and macOS have verified both language distribution packages and schemes, and all five CI jobs, including the native preview of Ubuntu and macOS, have succeeded. The Lite area search verifies 13 common input cases and capability lists in each language. New implementation of the npm wheel for Windows releases and the pitch column for reading spacecraft `[60, 67, 64]` I have confirmed that the work of the rebuilding map is consistent. The standard text inherits 6.0.0.

Source ZIP records standard guidelines, drawings, 5.4 original 13 points, 6.0 score and project, and Daybreak listening audio sources. 5.4 out of 13 points coincided with the old official recording Git blob. Recovered all 5 files from the public URL and verified byte consistency, length and SHA-256 with verified files. Next, you will create a multi-track of Core and active Take for the interregional search contracts and common entries. [Public version.](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.2.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46331487998) · [Public file recording.](../../../releases/receipts/SDK-0.2.0.json)

<a id="2026-11-30正式規格デモ曲をリポジトリの入口に配置"></a>
## 2026-11-30 Official standard and demonstration songs placed at the entrance of the repository

From the top of 4 languages 6.0.0 text, official standard ZIP, music list, listening audio source. Like 5.4 `docs/SPECIFICATION.md` It was published in the edition and in heritage documents. The old official repository. `examples/` And fixed distribution ZIP and 13 files. `examples/5.4/` It was recorded as original. A path into the chorus converts to 6.0.0 on SDK’s transitional route and the Manifest 2.0.0 project incorporates the same Score with single Score. `examples/6.0/` I recorded it. “Daybreak” can compare the difference between the original and part editing in two WAVs. There are no changes to the standard and SDK functionality. [The standard guide.](SPECIFICATION.md) · [The demonstration song.](../examples/README.md)

Confirm the full consistency of the old version 13 SHA-256 and byte length, single and internal score of 6.0 songs in Windows. I read the 6.0 2 songs 4 files in both TypeScript and Python Validator and checked the local references from pages 89 to 439 . Then check the distribution of the committee including this layout.

<a id="2026-11-30公開済み規格の出典リンクを配布検査で扱う"></a>
## 2026-11-30 Treatment of the source links of the publiced standards by distribution testing

The SDK 0.2.0 distribution candidate failed its three-environment check when the official release URL in the 6.0.0 specification was treated as a file inside the ZIP. The check now recognizes the official URL for that edition and continues checking local dependencies and catalog and schema hashes. The failed artifacts will not be published. The specification, SDK, manual link destinations and figures are unchanged.

<a id="2026-11-30区間検索の能力宣言"></a>
## 2026-11-30 Declaration of Interregional Search Capacity

Search for the implementation profile. `lite-note-window` I made it possible to see. In both languages, the requirements for Lite require limit confirmation. `unknown`Requests to Core. `unsupported`and This distinction was included in the distribution exam. The charts that respond to the operations above do not change so that the same search results are displayed. To distribute 0.2.0 use commits including a declaration of capacity.

<a id="2026-11-30sdk-020-配布候補"></a>
## 2026-11-30 SDK 0.2.0 Distribution Candidate

Distribution of version 0.1.0 and the latest Guide Modification `fd938ea` At the beginning, the single Lite melody area search was implemented in both languages. Wear the existing sequence, unit and event top limits of all the songs and check the input in the empty range. The original specification is fixed 5.4. `docs/OSTF_LITE.md` § 5–7, 6.0.0 of this text D6-102. There are no changes in the rules and schemes.

In Windows, the TypeScript build, in both languages, verified 13 cases (limits, simultaneous sound, input retention, refusal, etc.) each. Updated the name of the package of the piano roll and play code, four-language operating examples, both SDK references, introduction charts from real data. All API index generated and checked the reference to the local manual sample page 87. The candidate committee will then verify the distribution of three environments and publish the successful distribution in GitHub Releases and re-accept it. [Use of example.](../../../guides/en/score.md#note-window) · [Release note](releases/SDK-0.2.0.md)

<a id="2026-11-30sdkのインストールとコード譜の実習"></a>
## 2026-11-30 SDK installation and code spacecraft practice

Updated the 4 languages installation guide. The selection of the distribution package and version confirmation displayed in the graph, and the 4 bar code scripts and reading scripts moved to any practice that deals with music data. You can also see this practice from the AI development guide. [Installer Guide](../../../guides/en/start.md) · [Exercise of code spacecraft.](../../../guides/en/score.md#first-chart)

In Windows's new Node.js project and Python virtual environment, it is introduced without putting scores or sample scripts and both downloading SDK. `0.1.0` I confirmed to show. I checked the internal links and anchors on the guide page and rendered the five updated SVGs.

<a id="2026-11-30配布版sdkの導入とai開発の図解実習"></a>
## 2026-11-30 Distributed SDK Introduction and AI Development Imaging Practice

In four languages, it adds a practice to guide from the file selection of GitHub Releases to the display of Lite code spets and a practice to create the same score reaching tools in Codex and Claude Code. SDK’s implementation success examples include the output of execution, AI development has published the procedure map, request text, reference differences and joint conditions. The old AI guide’s “distribution ready” was released and changed to the line of guidance to 0.1.0. The other 15 items of the purpose will go from the input, processing and verification method to the existing use chart and implementation chart. [Installation and purpose index.](../../../guides/en/start.md) · [The development.](../../../guides/en/build.md) · [Source of reading.](../../../../examples/sdk/first-chart)

The verification matched the official Release’s npm wheel SHA-256 and hand record. In the new folder, Node.js 24.19.0/npm 11.17.0 and Python 3.12.14 are introduced offline each in the virtual environment, with both SDK versions of 0.1.0. The four lines of the original spectator, the difference that made the last G of the copy in DM, failure in false input, and the retention of input byte were confirmed by the read spectator and reference difference in both languages. The end of the output is the final line. `[11520,15360) G`and No changes to the library distribution.

1278 local links for 4 languages 28 pages (338 spare links) and the connection to the use map and implementation map for 15 languages each. The existing link check of the distribution manual has also passed. Codex starts with local CLI help and official document, and the Claude Code starts with official document. It is not measured the quality of both product dialog sessions or production codes. If you are going to publish the operating screen of the real machine, record the client version, target language and verified work examples together.

<a id="2026-11-30図譜面音で追える6小節の制作実習"></a>
## 2026-11-30 6 bar production practice with scores and sound tracking

Add listening exercises to the 4 languages README and the purpose-specific manual. With the 6/8 song "Daybreak", it follows code sharing by Lite, transition to Core 6.0.0, editing specific bars, and storage to OSTFP. JavaScript code spacecraft display and Python generation and downloading in SDK 0.1.0 distributed version. In another fixed example, it is confirmed that the repeated event of the Distributed Session 0.7 is accepted as one and that the original 7116 byts and SHA-256 are matched with the two-part reverse sequence of the Daybreak. [Exercise](../../../guides/en/workshop.md) · [Input and processing code.](../../../../examples/sdk/workshop)

Repair of transition, separation and defects by artificial sound and recording examples of changing the pitch, duplicate sound, resonance, child sound, and breath each setting through sound to the song sound software. The new WAV 10 points, the original score and post-editing OSTFP, and the graph 3 points drawn from real data are reproduced in byte units. The 2 take of the accompanying matchs the PCM outside the specified range, and the difference in the song is only the 4 bar base note. The 40 ms deficiency coincided with the original sound in the 40 frame cycle required from around, and the song 2 take coincided with the initial 1020 frame.

In both languages’ distributed version Validator, check the original scores, editing scores and lyrics with Scores and post editing packages. The Lite 1.0/Core 6.0 scheme, 962 local references for 4 languages and 20 pages (230 savings) and the distribution manual have also passed an existing link test. When adding examples using real play or song products, they will respond to the licensed asset, engine version, original sound and processing results. The quality of the AI composition and real instruments, the synchronization accuracy of natural singing and real network is not measured by this material.

<a id="2026-11-30制作例と単機能の組み込み手順を図で対応付けた"></a>
## 2026-11-30 Production examples and one-function integration procedures were addressed by graph

From README, three people make the same 4 bars and progress to the implementation of each chapter. 15 Production examples have been added to input, processing, output or distribution diagrams. He packed SVGs for each Japanese, English, Spanish and simple Chinese word, and showed the five control items of the song sound to be heard individually.[Part introduction of SDK and song delivery.](../../../guides/en/score.md) · [Examples of Automatic Improvisation](../../../guides/en/sessions.md#adlib) · [Listening to time extension.](../../../guides/en/audio.md#warp)

Distributed version SDK 0.1.0 with Lite Conversion Capacity Declaration, 4 bar harmony, vocal 3 sound pronunciation, pitch, starting time (2500/3125/3750 ms), session authorizer, DSP output. In the bar of G, five sounds were set within the boundary, and when they changed to F, they returned an empty candidate as an object outside. Both Validator and Lite Core Audio Model shells were successfully tested. In 16 pages of 4 languages, we checked 666 local references and 90 spare links and drawn 60 implementation charts.

Reproducing a 48 kHz and 440 Hz synthesized single-sound WAV to match the entire byte. Frame numbers are 24000 and 36000, the right-to-direct zero crossings are 220 times and 330 times. Each 12,000 frame in the beginning and end coincided. The chart was created from 5 ms RMS for both files.[Examples of WAV](../../../../examples/sdk/anchored_sustain.py)

This audition result is an example of single-song with a known cycle, and the quality of performance and singing is not measured. The next time you add real engine examples, the target asset, the engine version, the change zone and the comparative sound source will be recorded.

<a id="2026-11-304言語の目的別マニュアルと単機能の実装例"></a>
## 2026-11-30 Examples of the implementation of a single-function manual for four languages

In GitHub’s README and three manuals, you can choose English, Japanese, Spanish, and Simple Chinese. If you change the language from each chapter, you move to the same topic. With 15 graphs, we delivered Lite spectra, chord progression, song, collaboration, distribution session, cloud DAW, AI generated, and explained the single-function audio tool.[Speech and Songs.](../../../guides/en/score.md) · [Collaboration and AI](../../../guides/en/sessions.md) · [Audio Editing](../../../guides/en/audio.md)

In the distributed version of SDK 0.1.0, it developed Lite's 4 and Sound in both languages, matching lyrics and notes, session authorizers, and Gine Daley's output with publication examples. I tested scores and sessions in Validator of both languages. The new Lite and Core samples, and the Audio Model’s five JSON pieces were combined with each scheme. In the link test, 74 documents from 283 references were verified and charts and navigation were drawn and verified by SVG.[4 bars.](../../../../examples/sdk/four-bars.ostfl) · [Three Mother Sound Scores](../../../../examples/sdk/three-vowels.ostf)

After integrating the actual engine, I/O for this design example, the retention outside the target area and the hearing results are recorded along with the engine version. This time the scope of verification is document and SDK samples, the nature of the song sound, the accuracy of the system separation, and the network-through synchronization is not measured.

<a id="2026-11-30ostf-600-と汎用sdk-010を正式発行"></a>
## 2026-11-30 OSTF 6.0.0 and Multiple SDK 0.1.0 officially released

Independent tags for SDK. `ostf-v6.0.0`、`sdk-v0.1.0` Both are checked and checked. `d64393976ac76e5874f2ac4789f5e077de8994b3` I linked to it. The previous verified npm, wheel, and source ZIP were distributed. The standard ZIP packed, re-implemented and tested the catalogue of the same audit records and all 52 files.

Get all 5 files from the public URL of GitHub Releases without certification and match all byte, length, SHA-256 . Identification of each file. `STATUS.json` The `publication.githubRelease` and preserved. No changes or rebuilding of the SDK code have been made. The following developments include C++ and Rust’s preview extension, added DSP, advanced audio editing, and external engine coordination. Registration for npm and PyPI is a different project. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

<a id="2026-11-30ostf-60とsdk-010の発行準備完了"></a>
## 2026-11-30 OSTF 6.0 and SDK 0.1.0 release is ready

Released Committee. `d64393976ac76e5874f2ac4789f5e077de8994b3` In Windows Server 2022, Ubuntu 24.04 and macOS 15, it introduced npm and wheel isolation, and it succeeded in SDK’s capacity declaration, CLI, matching testing, and distribution files. The C++ and Rust preview was tested on Ubuntu and macOS. [3 Environmental Distribution Exam and 2 Environmental Native Exam](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

Two ZIPs made from the same committee matched by byte units. The 291 file CRC and 290 hashes in the directory were combined with Windows and restored fixed 5.4 89 files. Manual and sample checked from 61 to 226 references. Local npm, wheel, source ZIP name and length SHA-256[Verification records.](../../../../STATUS.json)The `releasePreparation` is there.

The official release awaits the instructions of the owner. Additional DSP processing, operating extension of C++ and Rust, and the interaction of OSTF Tools between real products will be traced as future development.

<a id="発行準備対象のsdk-010と公開api索引"></a>
## Release Prepared SDK 0.1.0 and Public API Index

The SDK’s distributed version is 0.1.0 and the introduction examples and the history of modifications that match the version are provided.[Public API Index](../sdk/PUBLIC_API_INDEX.md)It connects 376 public declarations of TypeScript, one SQLite add-on and 473 public names of Python to each definition. Distribution tests match index with source. Even if you miss the external Production pin in the production document, the effective context of the Production pin is matched with the internal real document.

of RC5.[3 Environmental distribution and native testing.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313275334)It succeeded. In Windows 0.1.0, 76 TypeScript tests, 66 Python tests, 18 schemes and both CLI tests, 61 materials and 226 references linked to a successful link. The newly reviewed public name and declaration origin also agreed. Validator changes.[The RC5 Distribution Test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313873041)It also succeeded. The accurate distribution file of 0.1.0 and the test in a clean environment will be recorded in the following work.

<a id="validatorで入れ子の生成スナップショットと再現性グラフを検査"></a>
## Validator inspects the generating snapshots and reproductive graphs of the insert.

Added the OSTFP read and generated context test that specified the version in both languages. Open the inner OSTFP at an independent upper limit and compare with the parents' music state. Both Validator automatically identify the new formats and check the claim, observation, resource and processing references of replicability 1.1.0.[Fire and Return.](../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

The compatibility test for both SDKs, including TypeScript build and 18 schemes, in Windows was successful. The normal ZIP end value is 0. Examples that stored another score inside and updated the digest of all members and observations that indicate no claims returned the same document JSON Pointer with both CLI and end value 1. I have re-entryed the ZIP job. The following is the document to be issued and the isolated installation of the specified SDK distribution.

<a id="分散生成再現性の全構造を持つ60文書"></a>
## 6.0 documents with all structures of distribution, production and reproductivity.

In D6-103 we adopted three versions of the accompanying documents. The original 5.4 scheme is limited to the permitted points, and light prepared session and evidence documents are also accepted. In both SDK’s general downloads, the edition linking, authorized and active ID, and resource linking tests were added.[Independent creation.](../../../../examples/sdk/full_companions.py)

It successfully built TypeScript with 76 tests in Windows, 66 tests in Python, compilation of all 18 schemes, 59 materials and 158 references, matching tests with public layouts by both SDKs, 19 series and 89 original codes, and re-read of the old directory version 6. The new ZIP has confirmed snapshots resources, session events, scores retaining, authorizers and target IDs and PINs that are incompatible. SDK is RC5. Next, the candidate Validator will check the pathway to deal with the combination of new roles and the distribution verification on the isolated installation.

<a id="未知の補足文書と必須指定の保持"></a>
## Unknown documentation and mandatory prescription.

The distributed directory version 6's Manifest and SDK RC4's general readings made it possible to handle third-party supplementary and metadata documents. In Windows, both SDKs removed the binary of any and mandatory documents and kept the ZIP original and mandatory designations. Unconformity with the known Lite text, the booked series was rejected to put in another role, and the song name editing outside the range of response. 15 schemes compiled, version 5 re-readed existing distribution, 59 documents and 157 references were successful.[Additional Documents Rules](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

of RC3.[Separation Distribution](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46310922639)It succeeded. Next, we’ll find a way to link the entire structure of the 5.4 generation, reproductivity and distribution session to the new 6.0 project.

<a id="自作のscoreからostfpを作成する"></a>
## Create OSTFP from your own score.

The SDK RC3 `packageScore` / `package_score` I added it. Create a Manifest with the ID and title specified by the host, save the original byte of the score and return the results that ZIP has read again. Fixed 5.4 and 6.0 respond.[The empty score.](../../../../examples/sdk/empty-score.ostf)and[Procedure for both languages.](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)I added it.

Windows TypeScript Build 76 test, Python 66 test, and 15 schemes are successful. ZIP’s SHA-256 is independently produced by both languages. `7dd0fd71d0b0886488029a96f16b497da52f9ce799e799065e6f2f1e0971ea3f`It is fixed 02. `2943310fbecb362774c5056f636c049cfb4a4ce9a98f3389f116d8d4a73acbd7` and agree. The project ID. `p1`The title is “Teaching”. The following is to verify the insulation introduction of RC3 and the inheritance of the document to 6.0 that can be actively used in 5.4.

<a id="継承時計拡張読込規則の採用"></a>
## Clock, extension and recording rules.

6.0 Added the scope and specific examples of D6-102, 104-107, 110 and 111 to this article. 19 series of original codes, time determination by the decimal number of the original text, unknown extension handling, capacity for each operation, keeping full byte, and Unicode 15.0.0 passing can be read independently from both SDKs. It also added a test to meet the recruitment judgments before the issue with the machine-readable book.[6.0 of this article.](../spec/6.0/SPECIFICATION.md#継承と適合性の判断)

We compiled 15 schemes in Windows and tested the distribution layout, including six roles and transitions from the old version in both SDKs, 59 documents and 156 references. The SDK RC2[3 Environmental isolation introduction and both native tests](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46309115867)All five jobs have succeeded. The following is to arrange the steps to start writing a new project and the conditions to use documents during the 5.4 activity in 6.0.

<a id="音声モデルの相互検査を配布環境で再現する"></a>
## Repeat the mutual testing of sound models in a distribution environment.

TypeScript has made it possible to transfer all the cases generated into one isolated Python process. In both SDKs, you can compare the readings results, the full bit of the asset, the diagnostic code and document, JSON Pointer, and the number of processing items. Windows passed the subject test, including candidate and initial draft, and two STFT diagnostics, Render reservations and input reservations by both CLI. The following is to check the results of the distribution environment for RC2 and the judgment book for 6.0.

<a id="固定版と60を共通の入口から開く"></a>
## Open the fixed version and 6.0 from a common entrance.

TypeScript `0.1.0-rc.2` and Python. `0.1.0rc2` to `openProject` / `open_project` I added it. Identify single scores and OSTFP by byte and apply the download processing and upper limits that correspond to the entry declaration. The original can be obtained with full job. These are Core 5.4.0, 6.0.0 and Manifest 1.4.0 and 2.0.0. The initial draft will be opened at a special entrance.[Use of both languages.](../sdk/DEVELOPER_GUIDE.ja.md)

It built TypeScript in Windows and passed 75 source tests and 65 in Python. There were also 89 files from the original series. of RC1.[Source Distribution Version](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46307709069)In the source of Ubuntu ZIP playback, the introduction of Windows and Ubuntu isolation, both native tests were successful. In macOS, the audio model's Python subprocesses were timed out in 30 seconds. Next, summarize the start of the same test vector, matching the insulation introduction of RC2 and the adoption range of the standard text.

<a id="正確なコミットから規格sdk資料をまとめるソース配布"></a>
## Distribution of sources from accurate committees to standard SDK documents.

`python tools/package_source.py --edition` Read the bits saved in Git and record the standard version and both SDK versions and commits. Indices and check-sams are generated within the distribution ZIP. You can receive standards, SDKs, tools, all samples, tests, licenses, and progress records together.[Use after receipt.](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)

Commit in Windows. `4408634` The ZIP of the 285 files generated twice was completely consistent. Size 8,016,664 bytes, SHA-256 `52022a9bacd434a3d2e1d99fdb93fb4777fc4b152fcecfdaea52ae3a4b8f1063`and In the course of development, we matched the check-sum and 5.4 original 89 files and verified 156 local references from 59 manual and illustrated samples. This recovery test has been added to Ubuntu Distribution CI. SDK Distribution of Candidates.[3 Environmental isolation.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)and[Reference version of CI.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306927106)is success. Next, match the standard judgment book and the range of recruitment, and check the use procedure for single Score and OSTFP in both SDKs.

<a id="60のオフライン項目リファレンス"></a>
## 6.0 Offline item reference

The distributed catalogue version 5 added HTML index and series separate pages generated from the 15 schemes that were packed. You can read the JSON Pointer, limitations, sub schemes, conditions and references of each item. The original version 5.4 can also be viewed from the ZIP. The day in English read.[Procedure of creation.](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)You can create the same document.

Windows analyzed HTML independently, combining 16 pages, 4,222 definitions and items, and 5,394 links. 15 Schemes compilation, last catalog version 4 download, and TypeScript and Python candidate version matching tests were successful. Failure of pages, byte changes, and hash re-calculated changes were detected in each test. The isolated RC1 CLI test, introduced in Windows, was completed in both languages. Next, the results of the actual distribution environment and the use cases and response range for implementers.

<a id="windowsの配布cliが報告するファイルの照合"></a>
## Windows Distribution CLI Reported File Conclusion

Distribution of candidates.[CI 46305443007](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46305443007)The Ubuntu and MacOS distribution tests and C++ and Rust tests were successful. Windows introduced npm and wheel, which matched the output content of Lite, SHA-256 and length and media type. Python and Node are a temporary directory name. `~` and `%7E` As a result, the URI line comparison failed.

In the introduction audits, URI returns to the local path and compares the output point with emptiness, tildas,`#`、`%` Added the return case. In Windows, the same file name was restored from the three-way tabs. Comparison of content identifiers, as usual, targets all items. The re-examination of the clean local work tree was interrupted by the read permission of the dissemination material. Next, complete the Windows Distribution test after the correction and set up a 6.0 item reference that can be read offline.

<a id="汎用sdkの初回配布候補-010-rc1"></a>
## First Distribution of Multiple SDK Candidate 0.1.0-rc.1

TypeScript is `0.1.0-rc.1`The distribution of Python metadata. `0.1.0rc1` I went forward. The module name, CLI name and public API remained. The description of npm and wheel described the procedures for local installation, obtaining capacity declaration, and single score verification. NPM has recorded the acquisition and integrity hash of the fixed compiler in the lock file.[TypeScript](../sdk/typescript/README.md)and[Python](../sdk/python/README.md)

Windows Build, all 74 TypeScript tests, all 64 Python tests, and 19 series of logs were successful. In both SDKs, we verified the same SDK version and five offers. The local isolated distribution test succeeded to the new npm and wheel installation and version match, and reached the 180-second maximum in the CLI single test. The standard of this distribution.[46303808089](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303808089)and succeeded. Next, match this SDK candidate from a clean committee in Windows, Ubuntu, and macOS, recording the range of responsibilities and the identificator of each result.

<a id="配布目録から読める規格本文"></a>
## The standard list can be read from the distribution list.

The edition 4 of the catalogue. `specificationEntryPoint` The documentary version 6.0, priority of inheritance, original series 19, transition, preservation and implementation limits. The original scheme and standard chapter can be recovered from the 5.4 original ZIP. Testing and conversion documents and any OSTF Tools drafts were also included in the offline layout. Open the same entrance from English and Japanese readme.[Prepared version of the standard.](../spec/6.0/SPECIFICATION.md)

I compiled 15 schemes in Windows and confirmed that all the Markdown links from this article were solved within the layout, 19 series of original passes were in a fixed booklet, refused to replace the entrance, and the transition and recovery on both SDKs. The existing version 3 has been reviewed. Identification of the distribution process.[CI 46303176593](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303176593)and succeeded. The next project will compile the use procedures that are packed with the first SDK candidate version, executed objects and distributed packages, and verify by isolated installation.

<a id="d6-101で60の文書版とスキーマ識別子を採用"></a>
## D6-101 adopts a document version of 6.0 and schema identifier

Core `6.0.0` and Manifest. `2.0.0` The combination, accompanying six role versions, and 10 new schemes URIs have been determined by the standard side. The candidate version is read and written before use, the data associated with the recruitment should not be rewrite. Fixed 5.4 and the initial draft shall apply each of the traditional versions.[judgment of standards.](../spec/6.0/DECISIONS.md#5-d6-101--60-のネイティブ識別子)and[Machine readable version.](../../../../registry/native-migration-draft-1.json)

Comparing the post-requisite distribution catalogues in Windows, all records of 15 schemes and one license were matched. In both positions, we compiled 15 schemes offline. Hered 19 series of book examinations, 18 schemes of the draft and 65 external references, both SDK's candidate edition combination examinations were successful. The exam includes the rejection of the list of OSTFPs using six roles at the same time, the projection to 5.4, the restoration of the original ZIP, and the modified version of the adopted accompanying document. Go first.[DSP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301752100)and[Five of the SDK offers.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46302412589)The distribution was also successful. Next, make sure that the standard and the difference in 5.4's 19 series and 6.0's can be reached from the entrance of the distribution that can be read offline.

<a id="利用先から照会できるsdkの操作と制限"></a>
## The SDK operations and limitations can be viewed from the beginning.

In both SDK’s Implementation Profile, one-Lite conversion, Expression’s Source Tick rail, note velocity proposals, Portable DSP straight line rendering, and fixed OSTFP comparative observation creation can be viewed as a separate offer. The hosts can read the limitations of each claim, in addition to the series, version and operation. In the source version of Windows, both statements matched a fixed scheme and five offers and all claim dependency statements matched.[List of operations.](../sdk/API_REFERENCE.md#describe-this-implementation)

TypeScript Build with all 74 tests, Python all 64 tests and hereditary 19 series of booklet tests succeeded. Declaration of consistency after the isolation installation was also added to the distribution audit. At this point, no new distribution audit results have been obtained. The next project will combine the version of the Core Manifest and the accompanying document with the standard text, booklet, schema generation and identify the identification that can be determined before issue.

<a id="portable-dspのゲインと整数遅延から音声を出力"></a>
## Portable DSP genes and full number delays out of sound

Three frame of 48 kHz stereo applied twice the reverse line and two frame delays. The five frame in the tel included fixed and transferred candidate versions matched the expectation byte. The output correction is 1 and the subnormal is zero. If the entries are unlimited and in the overflow, the failed frame channel was ⁇  and only the previously completed frame was returned. The fixed case 04 complex graph was rejected as outside the response range.[The entry graph.](../../../../examples/sdk/serial-delay.dsp.json)and[The two SDK calls.](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

TypeScript Build all 74 tests in Windows, Python all 64 tests, fixed materials and contracts, and sample DSP fixed scheme testing were successful. There is a limited implementation pathway to all of the fixed versions of 17 contracts. The conformity of the whole module, the production mix, the instrument and other DSP nodes are verified separately. Next, make sure the measurement operations and limitations can be read from the SDK’s Implementation Profile. The distribution of the observation creation project CI succeeded.[Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301049029)

<a id="保存結果の比較から新規observationを作成"></a>
## Create a new Observation from the comparison of saved results.

In the fixed example 09, it was measured in TypeScript and Python that 25 byte asset was ⁇ ined as declared, that it was not matching 36 byte reference, and that both JSON values were equal. The new Observation recorded the runtime, observer, environment, compared asset ID and false values. The comparison, which lowered the maximum of 61 bytes to 60, was rejected by both SDKs. Three of them were originally recorded. `not-run` The output of both samples, which kept and added one performance result, passed into a fixed scheme.[TypeScript and Node](../../../../examples/sdk/observe_equality.mjs)and[Examples of Python](../../../../examples/sdk/observe_equality.py)

Windows builds all 73 tests and Python all 63 tests. In the fixed 5.4 SDK Contract, part implementation was 16 operations. The following is the Primitive compatible with the Portable DSP, entering a clear clock and sample line to calculate the actual sound output. Conditional comparisons and re-execution of the production process remain. The previous expression interpretation of the CI was also successful.[Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46300401463)

<a id="expressionのノート提案と競合を実行レポートに記録"></a>
## Expression Note Proposals and Competition Running Report Records

In both fixed cases 03 and 6.0 candidates, the host’s permitted first note’s speed proposal was 60 and the saved value was 80. The same value is different from the two runs. `priority-tie` I ⁇  both IDs and did not return the numbers. In 14 common derivative cases, we confirmed the priority of the required rail, weight-based average, pair number round, clamp, own Clip and pronunciation position, etc.[Entrance to the exam.](../../../../sdk/fixtures/expression-velocity.json)

Windows builds TypeScript with all 72 tests, all 62 Python tests, fixed materials and contracts. 15 of the 17 contracts are partly implemented. Next is to actually measure the byte consistency of Reproducibility’s saved results and create observation records. Portable DSP's real rendering, Express play clock and other destinations remain. The previous line calculation distribution CI succeeded.[Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46299582278)

<a id="固定版と候補版のmusical-expressionレーンを計算"></a>
## Calculation of the Musical Expression trains for fixed and candidate versions

In the transitioned version of Fixed Example 03 we calculated seven cases of Source Tick in both SDKs. In linear rains 15, 360 at 0.5 and 46,080 at 0.825 and in the end 61,440 no value. The stage line kept 0.5 right before the end. Unknown vocabulary, reservation vocabulary and contradictory low limits, time replications of later points and exceeding the value range were also detected. The speed of the score remains 80. In Windows, TypeScript Build all 71 tests, Python all 61 tests, fixed data 19 series and 89 files were successfully indexed.[Common entrance.](../../../../sdk/fixtures/expression-source-lanes.json)

The following is to ask for a suggestion to the note by using fixed case 03 note, pronunciation location, multiple rail priority, and numerical maping. The previous proposal creation project distribution CI was successful with Ubuntu and macOS. In the past execution of the Source Tick upper limit project, macOS’s distribution job failed and successive audio clock, contract book and proposal creation processed the distribution test.[The proposal was made.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46298442609)and[Execution of the past.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

<a id="閉じた音楽スナップショットから編集提案を作成"></a>
## Create an editing proposal from a closed music snapshot

In both SDKs, from fixed case 08, we created a 747 byte proposal to change only the song name and revision. The original SHA-256 proposed. `349cdf46b53eeea51122260a04f05f19b9ab2174678b696e894b5b906a346ce1` In accordance, the recipient could rebuild the proposal from the two catalogues and assets held and verify the scope of changes in the document. Changes in protected song names, unannunciated changes, and a message greater than one byte of the top limit were rejected. In the other example of adding and deleting text asset in lyrics, the asset declaration and the document side references were combined with both SDKs.[Use and sending examples.](../sdk/DEVELOPER_GUIDE.ja.md#編集前後のスナップショットから提案を作る)

All 70 TypeScript build tests and all 60 Python tests were successful. The asset’s differential recipe is the residual work. Of 17 contracts, 14 operations have been partially implemented, and 3 operations of Express interpretation, Portable DSP rendering, and observation document creation have not been implemented. The following is to use the vocabulary, line interpretation rule of fixed example 03 to deal with the values actually calculated and the evidence of competition. The advanced audio clock distribution CI was successful.[Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46297334499)

<a id="17のsdk契約と公開apiの対応を照合"></a>
## 17 SDK Contracts and Public API Response

Public API and implementation tests on asset range read, catalogue, flagship, preparation, check-in, verification, destruction, and receipt of production jobs. The book contains 13 operations. The creation of editing proposals, the interpretation of Expressions, the rendering of Portable DSPs, and the creation of Reproducibility Observation Documents 4 operations remain implemented. If the SDK’s target range and progress records differ, the test that matchs the fixed version 17 operations will fail.[Other implementation and limitation.](../sdk/API_REFERENCE.md#sdk-contract-coverage)

All 69 TypeScript tests, all 59 Python tests, 19 series of fixed materials, 89 files and contractual bookbooks were successful. The following is to create the proposed original of Efficient Exchange from two closed music snapshots, matching the editing permission range and protection range of documents. The original is in a fixed distribution. `docs/SDK_CONTRACT.md` §3。[Fixed version of the process.](../baseline/README.md)

<a id="音声素材の時計で秒数上限を照合"></a>
## The audio asset clock has a second limit.

Fixed case 04 to the candidate version, and Production. `source-audio` With a 48,000 Hz PCM WAVE binding, the end of 14,400 frame was confirmed to match the decimal value of 0.3 seconds. In the one frame at the end, both SDK distinguished two decimal upper limits between 1/48,000 seconds. External ends, empty areas, upper zero and the Manifest side’s asset ID were also checked in common cases.[Examples for developers.](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)and[Eight common cases.](../../../../sdk/fixtures/source-frame-limits.json)

TypeScript Build, 46 byte contracts and Generation Exchange 9 tests, Python 42 byte contracts and Generation Exchange 5 tests were successful. The fixed document 19 series and 89 file reference test were also successful. The range of candidate API is the total number of PCM asset clock bound to the package. The previous distribution of the IC is running at the time of this record. The following is to resolve the differences between the implementation status of machine-readable and existing implementation evidence on SDK Contract 17 operations.[The previous distribution.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

<a id="元の譜面と演奏順で異なる長さを比較"></a>
## Comparing the original score and different lengths in play order.

On the candidate Core 6.0.0's Source Tick and a single limited Visit's Performance Tick, the rules for comparing the original JSON's BMM with the second limit in total number ratio were adopted by D6-104. Using the same input in both SDKs, the reverse Visit confirmed that the start 480 Tick was 0.48 seconds on score and 0.24 seconds on play order. The pace change is 0.72 seconds and the maximum limit is 0.72 seconds. `0.719999999999999999` We identified the excess.[The entry example.](../../../../examples/sdk/decimal-clocks.candidate.ostf)and[Specific judgment.](../spec/6.0/DECISIONS.md#8-d6-104--id時間変換)

In Windows, TypeScript Build and 45 Tests, Python 41 Tests, Initial Designs and Candidate Script SDK Integrated Verification were successful. The limit between 128 and 129 areas, the score end, the unannunciated length, and fixed 5.4 errors were tested. 19 series and 89 file fixed data references were also included. The following process is to match the real sample rate of the sound asset and the Source Frame range within the asset to the same second limit. The previous project music snapshot projections succeeded in distribution CI.[Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46295585170)

<a id="親プロジェクトから音楽スナップショットを作成"></a>
## Make a music snapshot from the parent project.

The SDK has a fixed 5.4 projection. Maintain Score, Production, Expression, DSP and its bonds, except for the production, reproductivity, exchange history and history-specific assets. The result returns the original ZIP and the missing pass. If the music document and history refer to the same DSP factor, it was confirmed that the full byte of the factor and the musical side would remain bound. Parents' projections, including unknown assistant documents and extension that is not meaningful, are reserved.[The sample.](../../../../examples/sdk/musical_snapshot.mjs)and[Four combined values.](../../../../sdk/fixtures/musical-snapshot-projection.json)

The TypeScript Build 44 test and Python 40 test were successful. The SHA-256 for the output ZIP of fixed examples 03.09/10/12 was consistent in both languages. Examples of Execution 10 left eight members from the parents of 11 members and created a directory for editing starts. The previously prepared snapshot directory CI also succeeded. The following is the time comparison for M5, the matching examples of the sixth limit and limited Visit at 6.0 candidate score, and the fixed version of the Offer comparison results.[The previous project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46294597637)

<a id="準備済み音楽スナップショットをトランザクションの起点にする"></a>
## Make ready music snapshots to the starting point of the transaction.

Both SDKs were able to create 3,589 byte music catalogue from the internal ZIP of fixed 10 and initiate transaction hosts with the same SHA-256 . With the creation of the context and the creation of the directory, we shared the inspection of music documents and assets. The recipient page also contains a record of production, reproductivity and exchange history. `musical-snapshot` Reject the declaration.[Use of both languages.](../sdk/DEVELOPER_GUIDE.ja.md#音楽スナップショットを編集の起点にする)

Windows TypeScript Build 43 test and Python 39 test were successful. Tested parents, including production history, re-hashed erroneous directories, and non-hereby assets. The following is to classify the parents' history records and resources, and create a separate snapshot that keeps the asset that also uses music documents. The previous transfer catalogue project was successful in CI. of the past. `186692c` The macOS exam was re-executed and the candidate scheme was timed out. The same distribution test successfully followed.[All of the project transfer lists.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46293137454)and[Recovered record of the past.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827/job/141437162467)

<a id="固定54の全プロジェクトから転送目録を作成"></a>
## Create a transfer directory from all fixed 5.4 projects

Both SDKs identified all members from six OSTFP examples of the fixed version and created a BoundInventory for Efficient Exchange 1.0.0. In example 04, in addition to the original ZIP, the catalogue console was 3540 bytes and the transfer record was 8,380 bytes. The SHA-256 in the list of both languages was consistent. The original preservation of any unknown documents, the unknown mandatory documents, external assets and the rejection of excess size were also checked.[API and use.](../sdk/DEVELOPER_GUIDE.ja.md#ostfp全体を転送する目録を作る)

Windows has successfully tested TypeScript Build 42 test, Python’s 38 test, 19 series and 89 files. Added to the test subject of distribution packages. The previous asset range response CI succeeded. The following project is to check the status of Score, Production, Expression, DSP and asset for music snapshots that do not contain history and create a transfer catalogue.[Asset Response Range](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291995063)

<a id="許可された素材からefficient-exchangeの範囲要求に応答"></a>
## Reply to the range request for Efficient Exchange from the authorized asset

The two SDK. `readBlobRange`／`read_blob_range` I implemented it. The host assesses access rights to the client and the SDK confirms and responds the full asset ID, half-open interval, and CHANK SHA-256 . The size of the response, including JSON and Base64, is calculated in advance, and when the maximum exceeds the asset is rejected before receipt.[Use of example.](../sdk/DEVELOPER_GUIDE.ja.md#許可した素材の一部を返す)

The TypeScript Build 41 test and Python 37 test were successful. In fixed case 08, ex-004 and ex-010 responded to the original values in both languages. We also confirmed a vacant asset, unauthorized requests, changes outside the selection zone, and one byte difference in response size. Next is to create a fixed 1.0 inventory, from the complete project description. The production of the input project was successful. In the previous work of macOS distribution jobs, the candidate test reached 15 minutes time-out, so the failed job was run again.[Production of the input project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291309849)and[Reacting Objects.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827)

<a id="候補パッケージの生成入力を照合"></a>
## Create the candidate package.

Both SDKs have selected the Manifest 2.0.0’s active production context, and have been able to identify solved dependent resources, context originals, and external ZIP identifiers. In both languages, different byte ZIPs, including the same context, were tested in a new way, and the reboot using the old ZIP IDs was refused. If the claim ID of reproductivity was specified, if there was an unresolved external asset, the entry of the first draft was also refused.[The standard](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#アクティブな要求と結果の設計案)and[Use of example.](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

Windows candidate integration test, TypeScript build and 40 test and 36 Python tests were successful. Python's first draft resulted in the production of the addiction check, which was flying the editing return was detected by existing tests and the call position was restored and re-execution. The previous report/alternative sound source project was also successful. The SDK Contract. `readBlobRange` The required access permits, full job identification, range and chank testing are treated in both languages.[The previous project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46290484426)

<a id="解釈レポートと代替音源の申告を継承"></a>
## The interpretation of the report and the declaration of alternative sound sources.

Expression's interpretation report and evidence asset ID, the relationship and basis of the alternative sound source of Portable DSP returned to the same structure as fixed 5.4 in the candidate scheme. Opening the stored alternative sound source of 5.4 in both SDKs, you can get the relationship and the basis declared by the author. In the case of the relationship of example 05 and the input as a base creator declaration, both SDK returned the same declaration and the same choice zone as the original.[The standard](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)and[Examples of SDK.](../sdk/DEVELOPER_GUIDE.ja.md#保存された代替音源の申告を表示する)

The TypeScript Build 40 test in Windows, the 36 Python test, the candidate scheme and the SDK integration test were successful. Unknown reports, duplicated evidence ID, and undefined sound equality values were rejected by Schema. The structure of the implementation report uses test input and no sound measurement is done. The 1st draft reproduction 19 files matched the previous version with the byte. The following is to deal with the active context and input identification of the candidate OSTFP used in the production requirement.

<a id="expressionとportable-dspの未知の拡張を原本で受け渡す"></a>
## Expression and Portable DSP are unknown.

The candidate scheme restored the 5.4 document routes and the name space extension of the DSP chart. by TypeScript. `readOstfpDocumentBytes` and Python. `read_ostfp_document_bytes` Combined with the precise pass and SHA-256 declared in the Manifest, returning the original of the document and package. The application version is fixed 5.4, the first draft and 6.0 three groups of candidates.[Differences in schemes.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)and[Examples of both SDKs.](../sdk/DEVELOPER_GUIDE.ja.md#未知の拡張を含む同梱文書を取り出す)

The TypeScript Build 40 test in Windows, the 36 Python test, the scheme test by the candidate’s local/public candidate ID and the SDK integration test were successful. Three packages created from fixed example 03.04.05 matched the original retention of the extension and the refusal to edit uncertain. The wrong hash, the declaration conflict by the big letters of the pass and the combination of different versions were also rejected by both SDKs. The previous distribution record V2 passed the CI. The test time limit remaining in the Expression report and the DSP alternative sound source declaration will be reviewed together with the proof processing.[The previous project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46288907781)

<a id="インストール済みsdkの機能宣言を配布記録に収録"></a>
## Installed SDK’s functional declaration in the distribution record.

Distribution verification records v2 save the Implementation Profile obtained from npm and wheel individually and match the byte-length, SHA-256, implemented ID and SDK versions offline. 816 bytes of TypeScript and 804 bytes of Python, both archives, candidate schemes and catalogs are combined. I refused the change of one byte and the example of updating the hash and changing the language. The old record v1 could be verified as a history and was rejected in the mode requiring the current record. Windows records were obtained with work trees including changes.

The previous offer selection also passed the distribution and native testing of Ubuntu and macOS. The following is the structure of the extension inherited in Expression and Portable DSP and the API of both languages that extract uninterpreted documents as original.[The previous project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286976383)

<a id="ホストが要求する操作を一つのofferで照合"></a>
## The host requires one offer.

The two SDK. `selectOffer`and`select_offer` I implemented it. The host can simultaneously specify the contractual version of the module, documentary version, operating, function ID and upper limit. The dependency recorded in the declaration also confirms and returns the first offer that meets the conditions and the diagnosis of the candidate that has been examined before. Unknown private functions will not be resolved. In a fixed case, the first request to meet is not selected in combination with local reduced offer and only viewed offer.[The four offer samples.](../../../../examples/sdk/implementation-offers.json)and[The host side code.](../sdk/DEVELOPER_GUIDE.ja.md#複数のofferから選ぶ)

TypeScript Build with 40 tests in Windows, 36 Python tests and candidate scheme integration tests were successful. The sample passed the fixed Implementation Profile 1.0.0 scheme. The previous project’s functionality declaration API was successful in two jobs each on Ubuntu and macOS. The following is to make sure that the version of the candidate standard and the document and operations addressed by SDK are drawn from the distribution.[The previous project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286053902)

<a id="sdkに対応する変換方向を問い合わせる"></a>
## Ask for the conversion direction to respond to SDK.

The open API of both SDKs returns the bitsheet of Implementation Profile 1.0.0 that identifies the implementation called. The first offer deals with single Lite 1.0.0 and Core 5.4.0 dual-direction conversions. You can read the direction of conversion of claim, the subject version, limitation, and the basis of self declaration. Requests for direct submission of the candidate score 6.0.0 will be excluded from this offer.[API](../sdk/API_REFERENCE.md#describe-this-implementation)and[Use of example.](../sdk/DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

Windows builds the TypeScript 39 test and Python 35 test. In the candidate scheme integration test, both SDK output was verified in a fixed scheme and combined different implementation IDs with common claim-offers and dependence relationships. In the same test, a fixed case development and rigorous reduction were also carried out. The previous design catalog v3 was successful in the CI of Ubuntu and macOS. Next, the individual function ID required by the host is matched with the claim within the selected offer.[The previous project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46285527974)

<a id="候補配布物だけで固定版の規範を照合"></a>
## Only the candidate distribution complies with the standard of the fixed version.

The candidate catalog v3 includes the official ZIP of 5.4.0, the joint lock, and the standard plan. Two independently created catalogues in Windows matched by byte units and checked seven types and 60 documents offline with the 10 schemes of the ZIP staged. If ZIP was modified and the defective definition was specified, the rejection, the download of the old catalogue v2, the candidate scheme and both SDK tests were confirmed.[Composition of the candidate distribution.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

The fixed version exchange format of the previous project was successful in four jobs on Ubuntu and macOS. The following is the functional declaration that the third party host will be asked to SDK and the implementation and verification scope indicated in the declaration. The combination of the formal standard active documents and the scope of public SDK response are continuing to be prepared.[The previous project.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284867214)

<a id="独立交換形式の版とスキーマを60候補に結合"></a>
## Connect the version and scheme of the independent exchange format to 6.0 candidates

Plugin Context, Generation Exchange, Implementation Profile, Lite, and Efficient Exchange have defined the IDs and versions that apply the 5.4 fixed schemes and recorded them in a machine-readable bookbook. We linked seven types of documents, including the Conversion Report and the Transfer Inventory, to each root or definition. Examples 08 and 13 extracted individual messages from the catalogue, and two inventories tested the hash and length of the original byte.[Standards and Response Table.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

We registered 10 schemes that were originally matched on Windows offline and structurally verified 60 documents and messages. Each version. `6.0.0` The contrast replaced and the contrast that changed only the target score in Plugin Context to 6.0.0 was rejected. The candidate scheme's TypeScript and Python exam, 19 series and 89 members' booklet tests were also successful. The previous code recurrence was successfully modified with the distribution CI of Ubuntu and macOS.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284094661)

Next, we will be able to refer to the original and scheme of this machine-readable book and fixed version from the candidate distribution to stage. The combination of the official version of active documents and the operating range of public SDKs is a continuous challenge.

<a id="コードのない小節を含むliteを厳密に往復"></a>
## Strictly traveling Lite with bars without code.

The advance. `["C","G",null,null]` 4 bar, but the old SDK is wrong. `["C","G"]` He was repeatedly elected as a candidate and refused to convert because of disagreement during the re-implementation. Both SDKs were modified to make sure that all codes appear on the same location ratio/label when the bars are only a candidate cycle. You can return the effective input according to fixed specifications.[Examples and rules of use.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#厳密なlite書き出しの拒否)

For each SDK in Windows, all 9,840 bars that can be made from code-free C and G were combined with independent shortest cycle calculations, and the logical value of the re-implemented Score was also confirmed. The TypeScript Building.`bytes.test.mjs` 38 of Python. `test_bytes.py` 34 cases passed. In the distribution test we added 5 entries.

The previous project `b467acb` In Ubuntu 24.04 and macOS 15, the isolated npm wheel Converter confirmed three types of formal cases of losses, clarified rapper conversion, and the preservation of existing output. Four jobs, including native candidates, have succeeded.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46283592041)

In the following project, it complies with the standard identifying and reference solutions of independent formats combined with 6.0, including if a single fixed version scheme defines multiple document formats, such as the Lite console and conversion report.

<a id="プロジェクトidを保持するostfplite変換を両converterに追加"></a>
## Keeping the project ID OSTFP→Lite Conversion Add to both Converter

TypeScript and Python SDKs return the conversion report even if they cannot specify the Rapper dedicated ID.`ostf-convert collapse-package-lite` Keep the project ID in default. As a result of giving the official example 03 in Windows, the two CLI reports were all points consistent. In the fixed version of example 06 the play instructions, Expression documents, and project identification loss were confirmed. The minimum rapper was able to generate a regular Lite with the identification of the ID, and the preserved byte was ⁇ ined in the re-execution specified by the existing output. The report of success and refusal was combined with the common definition of a fixed version and the Lite scheme.[Execution of example.](../examples/sdk/lite-expansion.md)

Windows has passed the appropriate test of both the TypeScript build and SDK. Pre-Packed Documents. `f5a1828` The distribution was also successful.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282894634)

Next, make sure that the active Lite, including the bar that has no code placed, is able to move up and rigorous reverse conversions.

<a id="lite書き出しで失われる同梱文書をmanifestの順に特定"></a>
## Identify the same package documents lost in a LITE writing in the order of Manifest

Both SDKs have a fixed OSTFP’s strict Lite conversion. `manifest.json` The `/documents` In addition, returns the passports of documents that cannot be converted. Fixed 5.4.0 in the official example 03 `expression.json`The official example 04 `production.json`、`dsp.json`、`example.json` I confirmed it. Each item referred to the whole document, and the report SHA-256 and the job manager agreed with the input ZIP. In 63 and 64 additional documents, it was possible to distinguish whether the diagnosis exceeded the maximum of 64 cases.[Use of example.](../examples/sdk/lite-expansion.md)

Create TypeScript in Windows.`bytes.test.mjs` 38 and Python. `test_bytes.py` 34 were successful. One previous record and MIDI losses have succeeded in four jobs of distributed native candidates for Ubuntu 24.04 and macOS 15.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282177317)

Next, addressing the case when the call source retains the identification information of the former project and matching the three types of loss of play instructions, expression documents, and project identification as shown in the official example 06 with the same input.

<a id="記譜とmidi制御イベントをlite損失として個別に報告"></a>
## Reports and MIDI control events individually as Lite loss.

Even if you can keep the same note, it is not possible to record the part-spectacles of the spectator or the CC64 of the steen pedals. The two SDK. `/notation` to `notation-data`、`/tracks/0/clips/0/midiEvents` to `midi-expression` modified to return. Windows has passed a single and package rigorous conversion test for both languages. The input case became a candidate core after the public transition API, and the test using 15 schemes of local layout and public scheduled layout was also completed.[Joint Examination entrance.](../../../../sdk/fixtures/lite-collapse-cases.json)

Soon before `ade0410` Added in isolated npm wheel's Lite test succeeded in the distribution jobs of Ubuntu 24.04 and macOS 15. Two native candidates were successful.`STATUS.json` The GitHub storage status matched the reality of remote develop and revealed the absence of official release.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46281624693)

Next, when it includes Production and Expression in OSTFP, the range that can identify the document and meaning of the subject from the entire refusal report of the package is in line with the fixed version of the Lite Conversion Rules. The remaining work of the official release is to determine the standard text and version, determine the scope of public SDK response, and verify the target distribution.

<a id="ostfp全体のlite書き出しで失われる位置を照合"></a>
## The entire OSTFP Lite Writing Is Lost.

There is only a manifest title. `manifest.json` The `/title` to `unsupported-field` The two SDKs have been modified to report. in the same report. `arrangement/melody.ostf` A number of track, or lyrics document phrases lost by positioning. The rejection report SHA-256 and the job manager agreed with the entire input ZIP. I successfully tested TypeScript Build and Strict Conversion 2 in Windows, and Python Compatible 2 in Windows.

Distribution audits perform these 4 tests from npm and wheel. Python tests also match the location of the modules actually loaded. The previous section. `d4ec448` It was successful in four jobs on Ubuntu and macOS.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46280953809)

The following confirmation includes the isolated distribution audits from the committees including this change and the loss classification in the case of rigorous Lite scripts and MIDI expressions. Confirmation of the version of the official standard and the release-to-operation of SDK will continue.

<a id="liteで保持できないトラック歌詞サブタイトルを特定"></a>
## Not to keep track, lyrics and subtitles.

The two SDK's strict Lite conversion, with two track `/tracks` to `multiple-tracks`The Japanese language lyrics and translations. `/lyrics/documents` and `/lyrics/phrases` to `lyrics-structure` modified to return. Before any of them. `unknown-required-semantics` It was. Maintain the existing structural rejection, input identification information, and conditions not creating output.[The two languages have a common exam.](../../../../sdk/fixtures/lite-collapse-cases.json)

I added subtitles to the candidate Core’s editing API and then projected to 5.4 and tried a rigorous Lite conversion. The rejection report of both languages complies with all items and a fixed version of the scheme. `$defs/ConversionReport` I passed through. The object is fixed core after the projection. `/song/subtitle`and Strict Conversion Testing in Windows with TypeScript Build, Python `test_bytes.py` 34 candidate schema tests were successful. One before. `dc02dd2` The distribution of Ubuntu and macOS and the number of native candidates four jobs succeeded.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46279527128)

Next, verify the same Lite loss classification to OSTFP’s Score members, and make sure that the loss of the Manifest side that occurs at the same time and the position of each document will remain independent.

<a id="19系列の候補対応表とliteからの往復"></a>
## 19 series of candidate response tables and travel from Lite

For the 19 series inherited from fixed 5.4.0, we summarized the documentary version used by candidates, the scope of exchange in fixed version, and the treatment of storage and transfer to compatible documents.`tools/check_conformance_inventory.mjs` In all 19 series versions, series excesses, fixed distribution 89 members were joined.[compatible documents.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

Japanese lyrics and fixed Lite examples with score times `examples/01-song.ostfl.json` It was deployed and transmitted in both SDKs, with candidate Core 2,459 bytes matching in both languages. The reverse-projected fixed core and the restarted core after a rigorous Lite conversion are also byte consistent. We conducted a candidate test of 15 schemes on Windows and succeeded in both local and public scheduled layouts. Transitional amendments `f6f51a0` The isolation distribution and native candidates succeeded as well as the Ubuntu macOS.[Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46278913014)

Next, if there are items that cannot be expressed in Lite on the scores edited by the candidate, the rigorous reversal diagnosis position and original retention will be matched in both languages. The official release judgment remains the differences in the rules of each series, the public identificator and the SDK’s response operations.
