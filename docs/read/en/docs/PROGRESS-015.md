<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-015.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-015.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-015.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-015.md)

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

[All entries](PROGRESS.md) · 1401–1500

<a id="録音リージョンのテンポ変更を確認した記録を検証"></a>
## Verify the acceptance record for a recording-region tempo change

From develop at 345386d1, the reference operation displays the SHA-256 of the entire review, including positions in seconds and silent intervals. It creates an acceptance record only when the current result matches the review supplied by the caller. Ten tests passed, including whitespace-only MusicXML edits, a changed Manifest with the same Core, and different WAV identifiers. The original files are preserved. Candidate generation is a subsequent operation. Next, convert the accepted single region into an OSTFP candidate with updated references. Formal release held. [Create and verify the acceptance record](../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

<a id="録音を含むostfpのテンポ変更を事前に比較"></a>
## Preview tempo changes in an OSTFP with a recording

From develop at eaeef902, a read-only reference tool compares the position in seconds, read endpoint and silence before and after a tempo change for one native recording region. Six tests passed, covering later tempo events, exact fractions at 120.1 BPM, and rejection of Comp or WAV mismatches. The CLI also preserved the original OSTFP. Next, define identifiers and freshness checks for explicit acceptance. Applying the change to saved data and formal release were pending. [Review a recording region before applying tempo](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

<a id="ネイティブ録音のフレーム位置を元coreの十進bpmで計算"></a>
## Compute native recording frame positions from decimal BPM in Core

From develop at ecce90be, Python and JavaScript now compute Visit playback positions and Audio Comp slices from the original JSON BPM. At 120.1 BPM the ideal end frame was 12002000/1201. At 9,608 Hz another example matched frames [4400, 5600) exactly. Cross-language reference comparisons, the TypeScript build, 84 JavaScript tests and 72 Python tests passed. Next, define the conditions for applying a change after reviewing shifts in recording placement. Real DAW checks and formal release were pending. [Reproduce the frame check](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="録音リージョンの秒位置と素材フレームを別々に照合"></a>
## Compare recording-region time and source frames separately

From develop at 5f079ead, reference checks compared native recordings that use the same WAV frames at 120 and 108.125 BPM. Playback moved from 1/2 to 96/173 seconds, and the slower case ran out of selected frames first. Python and JavaScript agreed on the Visit checks. Existing OSTFP import flagged Production with a recording region for review. At 120.1 BPM, Python's fractional frame position differed slightly from the result calculated with the exact decimal in the JSON. Next, inspect how both SDKs read tempo. Audio rendering and formal release were pending. [Recording regions and tempo](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="ostfpのテンポ保存と復元をjavascriptとpythonで照合"></a>
## Compare OSTFP tempo save and restoration in JavaScript and Python

From develop at 2fa66c63, the JavaScript reference host also consumed the OSTFP candidate made in Python. Each host used a separate SQLite database to exercise conflict, Save, Undo and Redo. Revisions, SHA-256 for ZIP, Core, Production and WAV, and output routing matched. Python confirmed the four JavaScript receipts and the absence of a receipt on conflict. Next, check how time positions shift when source frames are retained in Production with a native recording region. Real DAW testing was pending and formal release was held. [Reproduce the checks in both hosts](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="ostfpのテンポ取り込みを条件付き保存とundoに接続"></a>
## Connect OSTFP tempo import to conditional Save and Undo

From develop at cd2e5733, a Python reference host reproduced a competing save in which another connection changed the Manifest title while the bundled Core stayed the same. It rejected the candidate based on the old ZIP. After reload, it saved the tempo and notation marks while retaining the new title. Undo and Redo restored each ZIP byte for byte. Reopening also verified the WAV, asset bindings, routing and reference hashes. Next, run the same checks in the JavaScript reference host. Real DAW testing and formal release were pending. [Diagram of Save and restoration](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="musicxmlの冒頭テンポをostfp候補に反映"></a>
## Stage the initial MusicXML tempo in an OSTFP candidate

From develop at 09921092, a reference example previews identifiers for the OSTFP, its bundled Core and the MusicXML, plus the members it would change. It stages a candidate after checking these identifiers. It updates references in the static-routing Production and Manifest, and preserves the WAV and asset bindings. It reports unsupported automation, Core revision data and Manifest metadata. Seven tests, 6.0 schema validation and the JavaScript reopen and WAV resolution passed. Save to an existing OSTFP and Undo were pending. Formal release held. [Diagram of OSTFP candidate staging](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

<a id="単体coreのテンポ保存をjavascriptとpythonで照合"></a>
## Compare standalone Core tempo saves in JavaScript and Python

From develop at 4a3e6f24, the JavaScript reference host saved the candidate generated in Python. Each used its own SQLite database for conflict, reload, Save, Undo and Redo. Revisions and Core SHA-256 matched. Python verified the four JavaScript receipts and the absence of a receipt for a rejected save. Next, inspect the impact on the OSTFP Manifest and companion documents. Real DAW and OSTFP saves were unverified. Formal release held. [Reproduce the checks in both hosts](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxmlのテンポ取り込みを条件付き保存とundoに接続"></a>
## Connect MusicXML tempo import to conditional Save and Undo

From develop at 58ecd776, the Python reference host used two SQLite connections to test a song title change just before Save. The host rejected the stale candidate without writing a receipt. After reloading and rebuilding the candidate, it saved the opening tempo and notation marks together while preserving the winning title and later tempo events. Undo and Redo restored both scores byte for byte. Reconnecting confirmed the final result. The next step was to compare Save and Undo in the JavaScript host. OSTFP support and formal release were pending. [Diagram and steps for a save conflict](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxml冒頭テンポのcore候補を生成"></a>
## Stage the initial MusicXML tempo in a Core candidate

From develop at 15af8b9c, candidate generation checks both SHA-256 values from the preview and adds the missing opening tempo and notation marks to Core. Seven tests verified preservation of unrelated JSON and decimals, exact original bytes for a no-op, and rejection if inputs changed or conflicted. The CLI candidate passed 6.0 schema validation and reopening in both SDKs. Writing to the original, Undo and OSTFP were pending. Next was conditional Save in the reference host. Formal release held. [Stage and reopen the candidate](../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

<a id="musicxml冒頭テンポの適用プレビューを追加"></a>
## Preview applying the initial MusicXML tempo

From develop at fa86f58d, a Python reference example reads MusicXML and existing Core to decide whether to add or reuse an opening tempo and a mark in the specified Notation measure, or report a conflict. It records source SHA-256 and the basis for each decision. Ten tests passed, including decimal differences, equivalent numeric spellings, ID collisions and existing marks bound to events. Next, verify the original bytes and stage a Core candidate preserving unrelated JSON. File writes, a public SDK API and formal release were pending. [Import preview](../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

<a id="musicxmlの冒頭テンポの保存先をcoreサンプルで確認"></a>
## Show where the initial MusicXML tempo lives in Core

From develop at f50aae5d, a sample placed the playback tempo of 108.125 BPM at Core tick 0 and a dotted-quarter = 90 mark at the start of a Notation measure. Exact fractions matched the MusicXML reading. The sample passed schema validation for 6.0 and note reading in Python and JavaScript. Conflict detection and writes to existing projects were pending. Next was to verify a candidate against the existing tempo and measure ID. Formal release held. [Core layout and checks](../examples/sdk/musicxml-playback/README.md#tempo-placement)

<a id="musicxmlの冒頭テンポを読み取る参照ツールを追加"></a>
## Add a reference reader for the initial MusicXML tempo

From develop at 7b133ad3, a reference tool reads opening directions from MusicXML 4.0 and returns the source position, printed marking, quarter-note equivalent, explicit playback tempo and selected source in JSON. Four tests covering 23 diagnostic cases, comparison with three fixtures and four Core Visits passed. Next was to check how the information maps to existing Core and Notation before writing. Public SDK API, Core writes, playback and formal release were pending. [Reference reader and diagnostics](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

<a id="musicxmlの表示テンポと明示再生テンポを別々に照合"></a>
## Check printed and explicit playback tempos separately in MusicXML

From develop at dacbf78c, tests compared 135 BPM, 108 BPM and no explicit playback tempo. They retained the dotted-quarter = 90 marking and measured the first 2/4 bar as 10/9 seconds with explicit 108 BPM, and 8/9 seconds when using 135 BPM from the marking. All three cases passed the official 4.0 XSD and the checker. Next was to define supported inputs and diagnostics for bounded tempo import. Converter and audio output were unverified. Formal release held. [Expected timing and verification code](../examples/sdk/musicxml-playback/README.md)

<a id="musicxmlの記譜と再生を照合するサンプルを追加"></a>
## Add a sample to check MusicXML notation and playback

From develop at 9a44e76f, a MusicXML sample contains a flute-only crescendo, a dotted-quarter = 90 marking, explicit playback at 135 BPM and first and second endings. It passed the official 4.0 XSD and the checker. The Python SDK opened a Core sample prepared from the expected values and confirmed note start and end positions in the order 1→2→1→3. Next was an example where the explicit tempo differs from the quarter-note equivalent of the marking. Converter verification, playback in a real app and formal release were pending. [Diagrams and reproduction steps](../examples/sdk/musicxml-playback/README.md)

<a id="全トラックの一括解除を実daw向けの採取検証に追加"></a>
## Add all-track unfreeze to the real-DAW capture checker

From develop at db56f2e8, `--all-track-unfreeze` checks 13 OSTFP stages with MIDI and audio, 59 WAVs and the revision record. The checker verifies both freezes and fader levels after a competing save, both signals and retained WAVs after unfreeze, and ZIPs after Undo and Redo. Twenty-nine synthetic tests passed, detecting a partial unfreeze, altered restored ZIP, revision advance on rejection and incorrect MIDI signal. Captures from a real DAW still required a compatible adapter. Formal release held. [Capture all-track unfreeze](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="一括解除の保存とundoを参照ホストで検証"></a>
## Verify all-track unfreeze, Save and Undo in the reference hosts

From develop at 877a8616, a reference example unfreezes MIDI and audio together in one revision. Following a conflicting Save, the stored ZIP retains both freeze records and the fader value saved by the other editor. After reloading, the host rejects requests based on the old ZIP and saves the all-track unfreeze once against the current ZIP. A public-format reader resolved both WAVs, and Undo and Redo restored the before and after ZIPs exactly. Both reference hosts agreed across 16 saved stages. Real DAW playback was unverified. Formal release held. [Diagram of all-track unfreeze, Save and Undo](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

<a id="全トラックのフリーズを一括解除するsdk-apiを追加"></a>
## Add SDK APIs to unfreeze all tracks together

From develop at a271b9fe, `stageDraftTrackUnfreezeAll` and `stage_draft_track_unfreeze_all` check that every frozen track can resume its original inputs and stage an OSTFP candidate without the freeze records. WAVs and mixer settings are retained. Missing inputs prevent staging. Nine cases passed in both SDKs, including MIDI and audio together, per-track comparison, stale input ZIPs and updated DSP references. Next was conditional Save and Undo in the reference host. Real DAW checks and formal release were pending. [All-track unfreeze diagrams and examples](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

<a id="再レンダーを実daw向けの採取検証に追加"></a>
## Add replacement renders to the real-DAW capture checker

From develop at 69c1f849, `--rerender` verifies 12 OSTFP stages, 48 WAVs and the revision records. It checks the winning fader value, rejection of stale input, bindings and selection IDs for both WAVs, and ZIPs after Undo and Redo. The existing capture format remains supported. Twenty-four synthetic tests passed for MIDI and audio and caught wrong input hashes, master output, selection IDs and restored ZIPs. Captures from a real DAW still required a compatible adapter. Formal release held. [Capture a replacement render](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

<a id="再レンダーの条件付き保存とundoを参照ホストで検証"></a>
## Verify conditional Save and Undo for replacement renders

From develop at 726a4103, a second connection saved the fader after a replacement candidate was staged. The conflicting save wrote no receipt, and after reload the host still refused a proposal based on the old ZIP. A replacement based on the current ZIP saved in one revision. Reopening confirmed the new WAV and the winning fader value. The old WAV remained accessible, and Undo and Redo restored each ZIP exactly. Node.js and Python agreed across 12 saved stages. Real DAW testing remained open. The next step was to add these observations to the independent DAW capture procedure. Formal release held. [Save and reopen diagram](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="再レンダーでフリーズ音声を差し替えるapiを追加"></a>
## Add SDK APIs to replace frozen audio by rerendering

From develop at cf2dfaa3, `stageDraftTrackRerender` for TypeScript/JavaScript and `stage_draft_track_rerender` for Python stage a new WAV and its Manifest reference against the frozen ZIP. They update only the target freeze record in place in its array, retaining the old WAV, other freezes and mixer edits. Both SDKs passed ten replacement cases and 74 existing freeze cases. Next was to compare conditional Save, reload and Undo in the reference host. Real DAW testing still needed a compatible adapter. Formal release held. [Diagram and API example](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

<a id="dawアダプターの起動と出力の照合を接続"></a>
## Run a DAW adapter and verify its output together

From develop at f5d6ee52, `--host-adapter` passes the capture request JSON and output location to a DAW adapter, then verifies the output in the same run. After successful verification it records SHA-256 for the adapter, request and each output. Previously captured directories remain supported. A simulated adapter exercised basic and extended capture, abnormal exit, timeout, missing output and a nonempty destination. Real DAW testing was pending. The next step was to connect an adapter to an actual DAW. Formal release held. [Adapter command and JSON fields](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

<a id="実daw向けの採取検証にフリーズ中の編集を追加"></a>
## Check edits during freeze in the DAW capture procedure

From develop at 2838ec3b, `--device-edit` verifies 11 OSTFP stages, 44 WAVs and revision history. It checks that rejected edits preserve saved state, that unfreeze and edit save together, and that Undo and Redo restore the ZIP and signal. The original six-stage check remains available. Twelve synthetic tests passed, including MIDI and audio, and detection of incorrect revisions, signals and restored ZIPs. Real DAW and plug-in behavior were unverified. Next was to capture actual data through a compatible adapter. Formal release held. [Extended capture and verification procedure](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

<a id="フリーズ中の編集と解除を伴う編集の保存を照合"></a>
## Compare edits while frozen and saves that include unfreeze

From develop at 9dc1f9f5, Node.js and Python reference hosts compared fader edits with edits to original device controls while frozen. A fader edit kept the freeze WAV. Editing only the original device control was rejected. Unfreeze and edit could be committed together in one revision with conditional Save. A failed edit preserved the saved ZIP and notification state. One Undo or Redo restored its respective ZIP exactly. Nine stages and two rejections matched in both languages. Real DAW behavior was unverified. Next was to add these operations to the independent capture procedure. Formal release held. [Edit and Save diagram](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

<a id="途中で有効になるデバイスのフリーズ依存関係を検査"></a>
## Check freeze dependencies for devices that activate later

From develop at b14149a0, freeze staging applies enable and bypass automation steps at the same tick, then checks DSP assets and native state required in active intervals. Freeze excludes its end tick, and unfreeze checks the entire live timeline. Both SDKs passed 74 cases, including nine additions. The reference host, signal path and seven synthetic capture checks also passed. DSP execution and a real DAW remained unverified. Next was to compare saves for edits to original device controls and faders during freeze. Formal release held. [Dependencies for save candidates](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="portable-dspの依存素材を検査してフリーズ解除を保存"></a>
## Verify Portable DSP resources when staging freeze and unfreeze

From develop at 5b45bed4, save staging verifies active Portable DSP graphs, their channel assignments and resource references such as coefficients. It updates the Production SHA-256 reference and Manifest hashes together while preserving graph definitions and coefficient files. Both SDKs passed 65 cases. The reference host, signal path and seven simulated captures also passed. DSP execution and a real DAW round trip were unverified. Next was to check resources activated later by enable or bypass automation. Formal release held. [Diagram of resources and Save](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="元のpcm-wavと素材の宣言値を照合"></a>
## Compare original PCM WAV data with declared asset metadata

From develop at 8ffbcba8, staging freeze or unfreeze rejects supported integer PCM WAV sources when actual frame count, channel count or sample rate differs from Production. With three additions, both SDKs passed 58 cases. The reference host, signal path and seven simulated captures also passed. Next was to check saved resources for devices that select Portable DSP while inspecting the playback path. Real DAW tests required a compatible adapter. Formal release held. [Source asset checks](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="フリーズと解除の保存前に元の音声範囲を検査"></a>
## Check original audio boundaries before staging freeze or unfreeze

From develop at 1e9416ad, TypeScript/JavaScript and Python reject regions beyond the declared asset frames and combined fades longer than their region. Existing package checks also reject dangling Core track references. Sixteen freeze cases, ten unfreeze cases, 29 metadata and freeze WAV cases, the reference host and seven simulated captures passed. Source decoding and real DAW testing remained unverified. Next was to compare integer PCM WAVE sources and declared asset values with `examples/sdk/track-freeze/check-stage.py`. Formal release held. [Staging diagram and limits](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="オーディオトラックのフリーズで元のwavと配置を照合"></a>
## Check source WAV and placement when freezing an audio track

From develop at fcc5fb8c, the DAW capture checker handles a single audio region. It resolves the source WAV through the Manifest, builds 22,500 expected frames accounting separately for the asset frame offset and start tick, and compares them with captured signal and freeze WAV. Simulated evidence placed audio from source frame 1500 at timeline frame 3750 and confirmed silence on both sides. The check detects an incorrect source offset or region changes during unfreeze. MIDI and audio captures from a real DAW still needed a compatible adapter. Formal release held. [Setup and reproduction](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="実dawのmidiフリーズ計測を照合する手順を追加"></a>
## Verify MIDI freeze captures from a real DAW

From develop at 4f6583f1, a tool compares six OSTFP stages and 24 WAVs supplied by an external host. It checks the original score and assets, freeze WAV, pre- and post-fader sends, and master signal. After rejecting stale unfreeze and after current-revision unfreeze followed by Undo, the ZIP must exactly match the saved fader edit. Four synthetic captures verified success and detection of altered ZIPs, swapped send taps and double playback. Real DAW and plug-in checks still needed a compatible capture adapter. Formal release held. [Capture and verification steps](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="midiフリーズと2種類のセンドの信号を検証"></a>
## Verify MIDI freeze and two send signals

From develop at 06b16bc6, TypeScript/JavaScript and Python playback inspection report the saved pre- and post-fader sends. The Python reference host compared the freeze WAV with 360,000 PCM frames produced by the fixture instrument and insert. Freeze bypassed both processors. Halving the fader kept the pre-send level at 1920 and lowered the post-send level from 1920 to 960. Unfreeze restored both processors while retaining the fader value. JavaScript checked the send settings at each stage. The existing 50 freeze cases, six SQLite host stages and 55 Python byte-processing tests were rerun. Real DAW signal and plug-in processing were unverified. The next step was to capture audio, Save and Undo from a real host through a compatible adapter. Formal release held. [Signal path and reproduction](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

<a id="参照ホストでフリーズの条件付き保存undoと音声選択を検証"></a>
## Verify conditional freeze Save, Undo and audio selection in reference hosts

From develop at 55f769fb, `examples/sdk/track-freeze/check-host.py` and a Node.js reference host were added. A separate SQLite connection verified saved data and operation records, and both SDKs agreed across six save checkpoints. A competing unfreeze save preserved the existing ZIP. After reopening, unfreeze kept the gain saved first. Undo restored the preceding ZIP byte for byte. The single-region audio example read the render's PCM samples before the fader only during freeze. The existing 50 cases also passed. Real DAW audio and plug-in processing and MIDI playback were unverified. The next step was to verify the instrument, insert and send path. Formal release held. [Reference host example](../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

<a id="フリーズ解除候補でミキサー設定と元の素材を保持"></a>
## Retain mixer settings and original assets in unfreeze candidates

From develop at 1a3b2a8b, TypeScript/JavaScript and Python stage a draft OSTFP that unfreezes the selected channel. The candidates matched byte for byte and retained later gain, pan and send edits, other channels' freezes, existing WAVs and Manifest references. A channel that was already live returned the input ZIP as-is. Missing source audio or a ZIP change after inspection caused rejection. A public OSTFP reader opened the result after removing the last freeze record. Eight unfreeze and 42 existing freeze cases passed. Next was conditional Save and Undo in the reference host, plus before-and-after audio checks. Formal release held. [Unfreeze candidate example](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

<a id="フリーズ音声を含む草案ostfpの保存候補を作成"></a>
## Stage a draft OSTFP with frozen audio

From develop at 38e55655, TypeScript/JavaScript and Python package host-supplied PCM WAVE and freeze records into a save candidate ZIP. The operation checks SHA-256 of the ZIP used for rendering and preserves the score, existing WAVs and mixer settings. MIDI and audio candidates matched byte for byte in both SDKs. Thirteen staging cases, 11 audio inspection cases and 18 declaration checks passed. Conditional Save and playback are host operations. Next was to use `examples/sdk/track-freeze/check-stage.py` to verify a candidate that unfreezes the selected channel while retaining the render and other records. Formal release held. [Diagram and staging example](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="草案ostfpのフリーズ音声とフレーム数を照合"></a>
## Verify frozen audio and frame counts in a draft OSTFP

From develop at 8c571e2b, TypeScript/JavaScript and Python gained draft OSTFP freeze inspection APIs. They resolve the embedded WAV through explicit Manifest bindings and verify PCM channel count, sample rate and frame count. Required frames are rounded up exactly from the saved decimal BPM and later tempo changes. Eighteen declaration cases and 11 audio cases passed in both SDKs. Existing public readers continued to reject the draft. TypeScript build, range-duration tests in both SDKs and API index checks passed. Playback and applying freeze or unfreeze were pending. Next was to use `examples/sdk/track-freeze/check-bound.py` in a save that bundles the WAV, Manifest bindings and freeze record. Formal release held. [Diagram and inspection example](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

<a id="保存済みトラックフリーズの宣言を両sdkで検査"></a>
## Inspect saved Track Freeze declarations in both SDKs

From develop at 4b6910a3, TypeScript/JavaScript gained `inspectDraftTrackFreezes` and Python gained `inspect_draft_track_freezes`. The APIs read channel and asset IDs and end ticks from saved Production records. They report stale scores, missing or duplicate declarations and channel-count mismatches while preserving the original Production JSON. The TypeScript build and 18 shared cases passed. The example also checked the score SHA-256 of an existing OSTFP. Manifest asset resolution, PCM and frame count checks, and writing freeze or unfreeze were pending. Next was connecting the existing Manifest resolver with PCM and tempo inspection. Formal release held. [Run the inspection example](../examples/sdk/track-freeze/README.md)

<a id="音声付きostfpの同一性比較を小さな区間に分割"></a>
## Compare OSTFP archives with audio in bounded chunks

From develop at 59c7aa0b, TypeScript external sessions compare OSTFP bytes during edit or reload in chunks of at most 64 KiB. Separately loaded copies of identical data did not emit a reload notification. A one-byte change at the end could be committed, and Undo restored the original bytes. The TypeScript build, focused regression tests, and Windows VST3 reference tests with both audio-bearing OSTFP and standalone Core passed. Public APIs and format rules stayed the same. Formal release was held and third-party DAW sync awaited a compatible adapter. [Run the reload example](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="第三者dawの同期記録を照合するチェッカーを追加"></a>
## Add a checker for third-party DAW sync records

From develop at 21fde66a, `examples/sdk/tools-editing/check_project_sync.py` checks nine stages from opening two Tools through grant changes, discarding stale notifications and replies, Save, Undo/Redo and reload. It also checks the OSTFP at Save and reload. Four tests passed, including a simulated adapter in a separate process. The checker rejected out-of-scope information, reads using retired subscriptions, extra notifications during Save, changed audio and invalid Production Session references. Third-party DAW verification awaited a compatible adapter. The planned command was `check_project_sync.py --vst3 … --host-adapter … --host-build … --evidence …`. Formal release held. [External DAW verification](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="redo後のvst3提案を両sdkで検証"></a>
## Verify a native VST3 proposal after Redo in both SDKs

From develop at 0ce7661a, the Windows VST3 reference plug-in proposed changing velocity from 75 to 65 after Redo. Node and Python rejected it before editing under the pitch-only read grant, then applied and saved the same proposal once under the note-edit grant. Both Tools fetched revision 5 exactly once, and the pitch-only Tool received only the unchanged pitch. The two OSTFP outputs matched and retained the original WAV and earlier receipts. Windows reference checks passed for an audio-bearing OSTFP and standalone Core, along with the API index check.

The existing Editing Profile comparison also passed all 40 JSON cases and 30 Windows VST3 cases on both reference hosts. The reference sync checks were complete at this point. One interoperability suite still required a third-party DAW with actual notification, Save and Undo/Redo paths. A compatible adapter was unavailable. The procedure calls `examples/sdk/tools-editing/check.py --vst3 … --host-adapter … --host-build … --evidence …` and records notifications and reads for both subscriptions in the DAW. Formal release held. [Verify in an external DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="再接続後のredo保存と古い保存改訂の拒否を検証"></a>
## Verify saved Redo after reconnect and reject an old save revision

From develop at 73958a21, Node and Python saved Redo after undoing a title edit made following reconnection. The OSTFP with the edited title was restored byte for byte, and both VST3 Tools fetched revision 4 exactly once. Saving did not cause another read. The separate title-edit and Redo receipts could be checked individually. A write based on an older save revision was rejected even when its content matched. Windows passed the audio-bearing OSTFP and standalone Core reference tests. Third-party DAWs remained unverified and formal release was held. The next step was to connect a new native velocity proposal and grant checks to the post-Redo path in `examples/sdk/tools-editing/project-sync-saved.mjs`. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の曲名編集をundoし保存内容を照合"></a>
## Undo a title edit after reconnect and verify the saved content

From develop at 20e16d95, Node and Python undid and saved a title edit after reconnection. The OSTFP from the earlier velocity save, including the WAV, was restored byte for byte. Receipts for the velocity edit, title edit and Undo were checked separately. The note and pitch-only VST3 Tools each fetched revision 3 once without fetching again on Save. Windows passed the audio-bearing OSTFP and standalone Core reference tests. Third-party DAWs remained unverified and formal release was held. The next step was to save Redo with `examples/sdk/tools-editing/project-sync-saved.mjs`, verify following revision 4, and reject writes from an older revision. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の初回編集を両vst3インスタンスに反映"></a>
## Reflect the first edit after reconnect in both VST3 instances

From develop at f0a862d4, a separate process reopened the OSTFP, used a fresh grant to edit the title, and saved it. The note and pitch-only VST3 Tools each fetched revision 2 once. Duplicate notifications triggered no further reads. The note view retained velocity 75 and the pitch-only view received the same pitch. Node and Python saved identical results and preserved the WAV and velocity-edit receipt. Windows passed the audio-bearing OSTFP and standalone Core checks. Third-party DAWs remained unverified and formal release was held. The next step was to use `examples/sdk/tools-editing/project-sync-saved.mjs` to Undo the title edit, restore the OSTFP from the velocity save and verify a distinct receipt. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3再接続時に音程側が先に表示できることを確認"></a>
## Let the pitch Tool read first after a VST3 reconnect

From develop at e57d7bd3, the reconnected note view was made unavailable at revision 1 twice. The pitch Tool read once first and the note Tool waited. Once its response was prepared, the note Tool read the saved velocity once without another notice. Windows reference tests passed for an audio-bearing OSTFP and standalone Core. Third-party DAWs were unverified and formal release was held. The next step was to edit the reloaded project with `examples/sdk/tools-editing/project-sync-saved.mjs` and confirm that each VST3 subscription reaches revision 2. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後のノートと音程をwindows-vst3で照合"></a>
## Compare note and pitch views after reload in Windows VST3

From develop at 2222fbfd, the note and pitch-only VST3 instances reconnected using the views that Node and Python obtained after Save and reload. Both fetched revision 1 once and rejected a revision 10 notice from the old connection before and after the read. The note view included velocity 75. The restricted view received only the same pitch. Windows passed the audio-bearing OSTFP and standalone Core checks. Third-party DAWs were unverified and formal release was held. Next, delay the initial note reply with `sdk/cpp/tests/tools_project_sync_vst3.cpp` and observe the effect on pitch-only reads. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存したベロシティを別プロセスで再読込"></a>
## Reopen saved velocity in a separate process

From develop at b769c7b6, separate Node and Python processes reopened each other's saved OSTFP. The title, pitch-only and note subscriptions started at revision 1 and rejected notices and read IDs from the previous process. The note view returned velocity 75. The restricted view returned the same pitch alone. The OSTFP and WAV identities and receipts for Redo and the velocity edit also matched. Windows passed the audio-bearing OSTFP and standalone Core reference tests. The Windows VST3 reconnect immediately after reopening and third-party DAWs remained unverified. Next was to replay the new VST3 subscriptions with `sdk/cpp/tests/tools_project_sync_vst3.cpp`. Formal release held. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="音程のみの権限からのベロシティ編集を拒否"></a>
## Reject velocity edits under a pitch-only grant

From develop at 243fcd60, the same velocity change was submitted first from a pitch-only subscription. Node and Python rejected it before calling edit logic, retaining revision 9 and the saved OSTFP. No receipt or Windows VST3 read was added. Resubmitting the identical proposal ID and contents under a note-edit grant applied and saved once. Windows passed the audio-bearing OSTFP and standalone Core reference checks. Third-party DAWs remained unverified and formal release was held. Next, use `examples/sdk/tools-editing/project-sync-saved.mjs` to reopen the final OSTFP in a separate process and check the scoped views and receipts. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のベロシティ編集と音程のみの購読を照合"></a>
## Compare a velocity edit with a pitch-only view after conflict recovery

From develop at 2e8fac95, the audio-bearing OSTFP replay added a separate note-edit grant after saving Redo in Node and Python. It changed the selected note's velocity from 90 to 75. The pitch-only Windows VST3 Tool reread once and received only the unchanged pitch. Both SDKs saved identical OSTFP bytes and preserved the WAV and document references. The save receipt matched the preceding Redo storage revision. Windows passed the audio-bearing OSTFP and standalone Core checks. Third-party DAWs remained unverified and formal release was held. Next, check rejection from a pitch-only source and acceptance with write permission using `examples/sdk/tools-editing/project-sync-reopen.mjs` and `project_sync_reload.py`. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のredoを保存し保存記録を個別に照合"></a>
## Save Redo after conflict recovery and check each receipt

From develop at e490dbb0, Redo restored the recovered title edit and saved project revision 9. Node and Python produced byte-identical OSTFPs, including the WAV. The intervening save from another process and the title edit, Undo and Redo receipts were checked separately. A write using an older edit revision was rejected even with bytes matching the current OSTFP. Both Windows VST3 Tools fetched once on Redo and did not fetch again on Save. The audio-bearing OSTFP and standalone Core passed. Third-party DAWs remained unverified and formal release was held. Next, change velocity under a separate note grant and verify that it stays outside the pitch-only view and that the saved OSTFP retains the edit and audio. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧した後のundoを保存"></a>
## Save Undo after recovering from a retry conflict

From develop at dce97f98, both Node and Python hosts undid the recovered title edit and saved revision 8. The OSTFP saved earlier by another process, including its WAV, was restored byte for byte. The original save and Undo save could be checked independently by storage revision and operation ID even with the same OSTFP identity. A write based on an older matching storage revision was rejected. Both Windows VST3 Tools fetched once during Undo and never during Save. Tests for an audio-bearing OSTFP and standalone Core passed. Third-party DAWs remained unverified and formal release was held. Next, save Redo and compare the restored title edition and receipt. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧し新しい保存改訂で編集を継続"></a>
## Reload after a competing retry and resume editing at the new save revision

From develop at e703e783, after a retry was rejected the host explicitly discarded its working edit and reloaded the OSTFP saved by the other process as project revision 6. Node and Python advanced a new title edit to revision 7 and saved it against the recovered storage revision. The competing and new save receipts were checked separately, and the rejected operation had no receipt. Both Windows VST3 Tools fetched once at reload and once at edit, with no extra read on Save. The audio-bearing OSTFP and standalone Core tests passed. Third-party DAWs remained unverified and formal release was held. Next, Undo the recovered edit, restore the other process's exact OSTFP and verify a separate receipt for that restoration. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存失敗と再試行の間に別プロセスの保存が入る場合を検証"></a>
## Verify a competing save between failure and retry

From develop at ef9d00bf, the test intentionally failed a receipt write and then saved a different OSTFP from a separate process before retrying. Both Node and Python refused the stale retry with the same operation ID and retained the working title and pitch views, plus the competing saved OSTFP and its receipt. The rejected operation left no receipt. Replaying the trace through Windows VST3 confirmed no extra capture after refusal. The audio-bearing OSTFP and standalone Core tests passed. Third-party DAWs remained unverified and formal release was held. Next, explicitly reload the winning save and continue editing from its storage revision. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後の保存記録の書き込み失敗と再試行を検証"></a>
## Verify receipt write failure and retry after conflict recovery

From develop at ff243d08, the first save after reload deliberately failed to write its receipt. Node and Python retained the revision 5 working title and pitch views, revision 4 saved state, and the winning OSTFP and receipt. Removing the fault let the same operation ID save once against the revision recovered at reload. Windows VST3 made no extra reads during the failure or successful retry. The C++ probe was rebuilt and both audio-bearing OSTFP and standalone Core passed. Third-party DAWs remained unverified and formal release was held. Next, test refusal of a stale retry if another process saves between failure and retry. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合から復旧したあとに新しい編集を保存"></a>
## Save a fresh edit after recovering from a conflict

From develop at 27acdc07, after reloading the OSTFP that won a competing save, the reference host edited via its existing title subscription and saved revision 5. Node and Python saved identical OSTFPs against the storage revision recovered on reload, retaining the exact WAV and pitch-only view. The winning and recovered saves had separate receipts, and the rejected save had none. Windows VST3 Tools read once after the edit and did not read again during Save. The audio-bearing OSTFP and standalone Core tests passed. Third-party DAWs remained unverified and formal release was held. Next, fail the first receipt write after reload and verify a retry of the same operation without losing the edit. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後の保存競合と明示的な復旧を検証"></a>
## Verify a save conflict and explicit recovery after reopening

From develop at 30047d62, a separate process saved a different OSTFP while the reopened host was editing a new title. Node and Python rejected a save with the stale storage revision and a normal reload. They retained the in-progress title, pitch-only subscription and the competing saved OSTFP and receipt. Explicit discard and reload displayed the winning title and cleared the earlier Undo history. Windows VST3 fetched once for the local edit and once for the explicit reload. The conflict did not trigger another read. The C++ probe was rebuilt and tests passed for the audio-bearing OSTFP and standalone Core. Third-party DAWs remained unverified and formal release was held. Next, check that a new title edit can use the recovered storage revision as its next save condition. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストで旧購読からの編集を拒否し新しい購読で保存"></a>
## Reject an edit from the retired subscription and save under the new grant

From develop at 3069b05f, Node and Python reopened the other SDK's saved OSTFP and submitted the same title edit at new project revision 1 from retired and fresh subscriptions. The retired edit was refused before the edit handler ran, leaving the saved project and receipt untouched. The fresh title subscription committed at revision 2 and saved against the storage revision it had loaded. In Windows, the VST3 title and pitch Tools each fetched once after the edit, with no additional reads on rejection or Save. The rebuilt C++ probe passed tests for the audio-bearing OSTFP and standalone Core. Third-party DAWs remained unverified and formal release was held. Next, check preservation of working edits and reads and explicit reload when another process saves after reopening. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスで開き直したときの曲名音程の購読を検証"></a>
## Verify title and pitch subscriptions when reopening in separate processes

From develop at a6933068, separate Node and Python processes reopened the OSTFP in the other SDK's WAL database and checked its exact bytes, WAV and two latest receipts. Title and pitch-only subscriptions started with fresh IDs at project revision 1. Revision 6 notices and read IDs addressed to the previous connection were rejected. Windows VST3 also ignored the old notices whether sent before or after the read, and each Tool read once from its new source. The rebuilt C++ probe passed the audio-bearing OSTFP and standalone Core checks. Third-party DAWs remained unverified and formal release was held. Next, use `project-sync-reopen.mjs` and `project_sync_reload.py` to reject edits through retired subscriptions and check that the reopened host can save a new edit under fresh permission. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再送拒否のあとに新しい曲名編集を保存"></a>
## Save a fresh title edit after a refused retry

From develop 29926050, the Node and Python reference hosts saved project revision 6 after the same title grant submitted a different proposal ID and title. Both save receipts were recoverable and the new OSTFP matched the expected bytes. In Windows VST3, the title and pitch Tools each read revision 6 once. Save alone caused no extra reads. The rebuilt C++ probe passed with a standalone Core and an audio-bearing OSTFP. Independent DAWs and formal release remain pending. Next, use the WAL test in `examples/sdk/tools-editing/project-sync-saved.mjs` to open the saved OSTFP from another process, renew both subscriptions and check that notices to the old connection are ignored. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みの曲名編集を再送しても再適用されないことを検証"></a>
## Verify that a retry cannot reapply a saved title edit

From develop 223965eb, after saving revision 5, the test retried the same proposal ID and title under a valid title grant while specifying the latest revision. Node and Python returned `SDK.IDEMPOTENCY_CONFLICT` before invoking the edit and preserved the view, working revision, saved OSTFP and fifth save receipt. Windows VST3 made no additional reads after rejection. The rebuilt C++ probe passed the audio-bearing OSTFP and standalone Core tests. Independent DAWs and formal release remain pending. Next, use `project-sync-reopen.mjs` and `project_sync_reload.py` to save a fresh title edit with a new proposal ID and verify that both Tools read the next revision once. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読と読み取り専用購読からの編集拒否を検証"></a>
## Reject edits from retired and read-only subscriptions

From develop 47a83863, the test sent one proposal ID and title edit through a retired note subscription and a new pitch-only read subscription. Node and Python refused both before invoking the edit and preserved the view, project revision, OSTFP bytes and existing receipts. The existing title grant committed the same proposal once. Windows VST3 replay showed no additional reads in either rejected stage. The rebuilt C++ probe passed with audio-bearing OSTFP and standalone Core. Independent DAWs and formal release remain pending. Next, use `project-sync-reopen.mjs` and `project_sync_reload.py` to retry the committed proposal ID with the valid revision 5 edit grant. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="取得範囲の切り替え後も別のtoolで編集保存できることを検証"></a>
## Keep edit and Save available to another Tool after changing read scope

From develop 2e3b6b4f, the Node and Python reference hosts narrowed the note view to pitch before the existing title subscription edited and saved revision 5. Both SDKs produced matching notices and views. A separate connection verified the saved OSTFP and the fifth receipt. In Windows VST3 each Tool read revision 5 once. Save caused no extra read and the old source received no further requests. The rebuilt C++ probe passed both standalone Core and audio-bearing OSTFP. Independent DAWs and formal release remain pending. Next, use `project-sync-reopen.mjs` and `project_sync_reload.py` to send the same edit from the retired note subscription and the pitch-only read subscription and compare the preserved revision, view and receipts. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="読み取りの保留中にノートの取得範囲を音程だけに切り替え"></a>
## Switch to pitch-only scope while a note read is pending

From develop c6452f9d, the Node and Python reference hosts replaced the note subscription at revision 4 with a pitch-only scope and recorded the new view. Reads on the retired subscription were refused and old notices left the new one intact. In Windows VST3, after changing the source during a pending note read, the old source received no further read even after catching up and the pitch-only source was read once. The title Tool retained its revision 4 view and read count. The rebuilt C++ probe passed with audio-bearing OSTFP and standalone Core. Independent DAWs and formal release remain pending. Next, use `examples/sdk/tools-editing/project-sync-reopen.mjs` and `project_sync_reload.py` to save another title edit and replay both views at revision 5 in VST3. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ノート内容が同じでも古い改訂の応答をvst3で拒否"></a>
## Reject a stale VST3 reply with matching note bytes

From develop 52ad3582, the WAL replay returned revision 3 with the same bytes as revision 4 while the note Tool was waiting for revision 4. The Tool discarded the reply, preserved its output and kept waiting. When the correct revision arrived it captured once without another notice or title read. The rebuilt C++ probe passed standalone Core and audio-bearing OSTFP replay on Windows VST3 using both Node and Python records. Independent DAWs and formal release remain pending. Next, use `sdk/cpp/tests/tools_project_sync_vst3.cpp` with `--wal-sync` to narrow the note source during a pending read and isolate the old source and notices. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でノートの取得元だけがredoに遅れる場合を検証"></a>
## Verify a VST3 note source lagging behind Redo

From develop 148c2968, the WAL replay in `sdk/cpp/tests/tools_project_sync_vst3.cpp` held only the note source at revision 3. The title Tool read Redo revision 4 first. The note Tool made two attempts without returning a view and kept waiting for revision 4. Once the note source caught up, it captured once without another notice. The rebuilt C++ probe passed Windows VST3 audio-bearing OSTFP and standalone Core replay from Node and Python records. Independent DAWs and formal release remain pending. Next, verify that the Tool continues to request revision 4 when a stale response contains identical note bytes. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でundoより先にredoが届く場合を検証"></a>
## Verify Redo arriving before Undo in VST3

From develop 93ca7156, the WAL replay in `sdk/cpp/tests/tools_project_sync_vst3.cpp` reordered notices. The title and note Tools kept showing edited revision 2 while the Undo notice was held. When Redo arrived first they captured revision 4 once. The late Undo and duplicate Redo left the views and read counts unchanged. The rebuilt C++ probe passed Windows VST3 audio-bearing OSTFP replay and a standalone Core smoke test from both SDK records. Independent DAWs and formal release remain pending. Next, hold the note source at revision 3 while the title advances to 4, then verify one capture when notes catch up. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="wal経路のundoredo通知をwindows-vst3で再生"></a>
## Replay WAL Undo and Redo notices in Windows VST3

From develop f3e77f33, the Node and Python reference hosts recorded title and note notices and views in seven WAL stages, and each trace was replayed with two Windows VST3 instances. The SDK traces matched. Each Tool captured once at connection, edit, Undo and Redo, and Save alone caused no capture. The title followed all three edits and the selected notes stayed the same. The rebuilt C++ probe passed audio-bearing OSTFP and standalone Core replay. Independent DAWs and formal release remain pending. Next, use `sdk/cpp/tests/tools_project_sync_vst3.cpp` with `--wal-sync` to hold Undo until after Redo and verify that delayed Undo and duplicate Redo do not change reads or views. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードでredoまで保存し4件の保存記録を照合"></a>
## Save through Redo and verify four WAL receipts

From develop 9d841e9e, the Node and Python hosts saved Redo under a fourth operation ID. Its OSTFP matched the second save byte for byte. Title and note subscriptions advanced to revision 4, all four receipts could be verified, and a write using the second storage revision was rejected without a receipt. Windows standalone Core and audio-bearing OSTFP tests passed. The SDK WAL subscriptions passed; dedicated VST3 replay, independent DAWs and formal release were pending. Next, use `examples/sdk/tools-editing/project-sync-saved.mjs` and `project_sync_reload.py` to record Undo and Redo notices and views, then verify in Windows VST3 that each operation reads once and Save alone does not read. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="過去と同じostfpを保存したundoの記録を照合"></a>
## Verify the Undo receipt for an identical OSTFP

From develop aec7676f, `examples/sdk/tools-editing/project-sync-saved.mjs` added saving after Undo. Separate Node and Python processes saved a title edit, restored title and note views with Undo and saved an OSTFP byte-identical to the first under a third operation ID. The initial and Undo receipts had distinct storage revisions and operation IDs. A stale write was rejected without a receipt. Windows VST3 passed standalone Core and audio-bearing OSTFP. Independent DAWs and formal release were pending. Next, save Redo with `project-sync-reopen.mjs` and `project_sync_reload.py` and verify the restored edit and four receipts. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで連続した2回の保存記録を照合"></a>
## Verify two successive save receipts in WAL mode

From develop ab9fa558, `examples/sdk/tools-editing/project-sync-saved.mjs` used `verifyWalSaveSnapshot` to check two title saves by each of the Node and Python processes during an open read. That reader kept the original OSTFP without either new receipt. A fresh reader saw the latest OSTFP and both receipts. Lookups with the archive identities swapped were refused. Windows VST3 tests passed with audio-bearing OSTFP and standalone Core. Independent DAWs and formal release were pending. Next, save Undo and check that two receipts for the same archive can be distinguished by revision and operation ID. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存記録の書き込み失敗と再試行を検証"></a>
## Check a failed receipt write and retry in WAL mode

From develop 5272bd9e, a WAL test trigger made the Node and Python receipt writes fail deliberately. Both existing and fresh readers retained the original revision and OSTFP bytes, without a new receipt. Removing the trigger and retrying advanced the revision once and committed the archive with its receipt. Windows VST3 passed standalone Core and audio-bearing OSTFP. Independent DAWs and formal release were pending. Next, use `examples/sdk/tools-editing/project-sync-saved.mjs` and `verifyWalSaveSnapshot` to keep a read open through two saves and verify both receipts and the latest archive from a new connection. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存中の読み取りを検証"></a>
## Check readers during a WAL save

From develop e17beee4, `examples/sdk/tools-editing/project-sync-saved.mjs` added a SQLite WAL test. After the Node or Python process saved, the open reader still saw the original OSTFP and no new receipt. A fresh connection saw the saved archive and its receipt. The original reader saw both after ending its transaction. Windows VST3 tests passed with audio-bearing OSTFP and standalone Core. Independent DAWs and formal release were pending. Next, use `verifyWalSaveSnapshot` to fail the receipt write, check that a fresh reader sees only the original archive and confirm that retry commits once after fault removal. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="未使用の保存操作idに異なるostfpが届く場合を検証"></a>
## Race different OSTFPs under an unused operation ID

From develop e3dc42ad, Node and Python prepared different valid OSTFP archives and began saving concurrently under the same operation ID and storage revision. One committed and the other returned `SDK.IDEMPOTENCY_CONFLICT`. The storage revision advanced once and the receipt matched only the committed bytes. Windows VST3 tests passed with standalone Core and audio-bearing OSTFP. Independent DAWs and formal release were pending. Next, add a dedicated WAL database to `examples/sdk/tools-editing/project-sync-saved.mjs` and compare what readers can see when a save commits during a read. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じ保存操作が2つのプロセスから届く場合を検証"></a>
## Replay the same save from two processes

From develop 3a668487, the reference staged both Node and Python writers before submitting the same operation ID, storage revision and OSTFP. Both returned the same saved revision and it advanced once. Supplying a different valid OSTFP under that ID returned `SDK.IDEMPOTENCY_CONFLICT` in both SDKs and retained the ZIP and receipt. Windows VST3 passed with audio-bearing OSTFP and standalone Core. WAL, independent DAWs and formal release were pending. Next, use `examples/sdk/tools-editing/project-sync-saved.mjs` and `verifyConcurrentSaveReplay` to race different OSTFPs under an unused operation ID. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存の確定待ちとロールバックを別接続から検証"></a>
## Check readers while a save waits and rolls back

From develop 91053863, `examples/sdk/tools-editing/project-sync-saved.mjs` added a separate save process while a SQLite reader stayed open. While either writer waited to commit, the reader saw the original OSTFP and no new receipt. After commit it saw the new OSTFP and a receipt for the same revision. After a lock timeout and rollback, it still saw the original package and storage revision. The Windows VST3 audio-bearing OSTFP and standalone Core tests passed. WAL, independent DAWs and formal release were pending. Next, check that two processes submitting the same operation ID and bytes advance the storage revision once and recover the same receipt. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じostfpを別の保存操作が確定した場合を検証"></a>
## Distinguish another operation saving identical OSTFP bytes

From develop 176dd212, the audio-bearing OSTFP test compared a save interrupted before writing with a different process that saved the same bytes. Only the latter had a receipt. Retrying the interrupted operation against the old storage revision produced a conflict and retained the winning revision and ZIP. The combined JavaScript and Python Windows VST3 tests passed with standalone Core and audio-bearing OSTFP. Independent DAWs and formal release were pending. Next, use `examples/sdk/tools-editing/project-sync-saved.mjs` and `project_sync_reload.py` to check the read view before commit, after commit and after rollback. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="書き込み前と確定後の中断を保存記録で区別"></a>
## Use receipts to distinguish interruption before and after commit

From develop 30768536, a test stopped the child process before its SQLite write. Neither SDK found a receipt with the operation ID and planned archive identity. The storage revision, OSTFP bytes and subscription notices stayed intact. An explicit retry committed once, and the receipt proved success after the reply was lost. Windows VST3 passed the standalone Core and the Python-backed audio-bearing OSTFP tests. Independent DAWs and formal release were pending. Next, distinguish this interrupted operation from a different operation that saves identical bytes. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存応答を失ったときの復旧を検証"></a>
## Recover a missing save reply from another process

From develop c924928f, the test withheld the response to a conditional Save from an independent host that had reopened a velocity edit. Read-only preparation captured the intended OSTFP identity. The JavaScript and Python writers exited after committing the package and receipt without responding. The original host recovered the receipt using the saved identity without resending. It adopted the saved checkpoint and later saved a new title, retaining velocity 90 and the exact WAV. Windows VST3 and Python passed with audio-bearing OSTFP. Independent DAWs and formal release were pending. Next, test exit before writing when no receipt exists. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存記録を後続の保存から独立して確認"></a>
## Verify another process’s receipt after a later save

From develop 34d49807, the reopened host recorded the operation ID and receipt in SQLite when conditionally saving a title. Even after the original host saved another title, the independent process verified its earlier result with the old storage revision and OSTFP identity. Combining the old ID with the latest OSTFP was refused and the latest file remained intact. JavaScript and Python agreed, and Windows VST3 passed with standalone Core and audio-bearing OSTFP. Independent DAWs and formal release were pending. Next, recover a lost save response from its receipt without resending. [Specification diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合と復旧をwindows-vst3で再生"></a>
## Replay save conflicts and recovery in Windows VST3

From develop b8c06c91, both SDK traces added nine stages for conflict and recovery across processes. The Windows VST3 Tools made no extra reads on the external save, refused stale save, refused reload or successful save. Each Tool read once on local Undo, explicit reload and the next title edit. All 44 stages matched. The rebuilt probe and audio-bearing OSTFP test with Python passed. Independent DAWs and formal release were pending. Next, record saves from the other process and verify its result after a later save. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合後元のホストで新しい保存版を採用"></a>
## Adopt the winning checkpoint in the original host

From develop c4543fa7, the original host explicitly discarded its unsaved Undo at revision 24 and adopted the other process's checkpoint as revision 25. Both SDKs refused ordinary reload and discard confirmation with an old revision. Title and note subscriptions stayed live, and old Undo/Redo history was cleared. Using the adopted SQLite revision, the original host saved the next title as revision 26. An independent process confirmed the title, velocity 90 and unchanged WAV; all members matched in both SDKs. Windows VST3 standalone Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, replay the conflict and recovery in VST3 and count reads. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストから条件付きで曲名を保存"></a>
## Conditionally save a title from a reopened host

From develop 5ac571d5, a separate process reopened a saved velocity edit and conditionally saved title revision 2 using the original SQLite storage revision. The original host retained its local Undo at revision 24. Its stale overwrite was refused. An independent reader verified the new title, velocity 90 and WAV identity. The audio-bearing OSTFP test using JavaScript and Python passed. Independent DAWs and formal release were pending. Next, let the original host explicitly discard work after the conflict and resume edits and saves from the winning checkpoint. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストの最初の編集をwindows-vst3で取得"></a>
## Read the reopened host's first edit in Windows VST3

From develop 23eac50c, the reopened JavaScript and Python hosts edited the title locally and published revision 2. The Windows VST3 title and selected-note Tools each read revision 2 once from the new connection and rejected the old revision 21 notice. The new title appeared while note velocity 90 and the WAV remained intact. The SQLite OSTFP bytes did not change. The rebuilt probe and standalone Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, save conditionally from the reopened host and check the conflict with the original host. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="独立ホストへの再接続をwindows-vst3で照合"></a>
## Check a reconnect to independent hosts in Windows VST3

From develop 61c8e320, Windows VST3 replayed title and note views from independent JavaScript and Python hosts that reopened an OSTFP. It ignored a retired revision 21 notice both before and after the new read. Each Tool read revision 1 once, and the note had its saved velocity 90. The retired source saw no extra reads. The rebuilt probe and audio-bearing OSTFP test with Python passed. Independent DAWs and formal release were pending. Next, capture the first edit from the reopened host in VST3. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みのベロシティ編集を別のsdkで開き直す"></a>
## Reopen a saved velocity edit in the other SDK

From develop 80e8425f, an independent Python process opened an OSTFP saved by JavaScript, and vice versa. Both directions matched the title, selected-note velocity 90, ZIP and WAV identities and SQLite storage revision. Each new host issued a project revision 1 subscription, refused read requests from the saving host and ignored revision 21 notices. Reopen caused no writes. Windows VST3 passed standalone Core and audio-bearing OSTFP tests with Python. Independent DAWs and formal release were pending. Next, pass the independent host's views to Windows VST3 and confirm that retired notices cause no reads. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ベロシティ編集済みのostfpを独立ホストで開き直す"></a>
## Reopen the velocity checkpoint in an independent host

From develop 49b116c2, a separate Node.js host opened the same SQLite store while the original host session stayed open. The new host subscribed to title and selected notes from revision 1 and refused old revision 21 notices and reads. It matched velocity 90, the OSTFP and WAV identities and the storage revision. It inherited no Undo/Redo history and did not write to storage. Windows VST3 passed the audio-bearing OSTFP test. Independent DAWs and formal release were pending. Next, save and reopen with different SDKs. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="履歴の切り替えを選択ノートのvst3ビューで照合"></a>
## Check history changes in the VST3 selected-note view

From develop d1c5387e, the test recorded nine stages of title and selected-note views, then replayed both SDK traces in Windows VST3. A failed edit, a refused old Redo and Save caused no extra reads. Both Tools captured once per committed revision. The selected note changed from velocity 100 to 90 at revision 21 and returned to 100 on Undo at revision 22. All 35 host stages, the rebuilt probe and Windows VST3 Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, reopen the saved velocity edit from another process and verify the audio bytes and fresh subscriptions. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後の新しい編集でredo履歴が切り替わる条件を検証"></a>
## Check when a fresh edit replaces Redo after Undo

From develop 5f65c3db, at revision 18 after Undo removed a scale, the test attempted a fresh VST3 velocity edit. When view preparation failed, both SDKs could still redo the scale. After returning to the same OSTFP and requesting a fresh proposal, the committed velocity changed from 100 to 90 and the previous scale Redo was unavailable. The saved archives matched across both SDKs including the WAV, and Undo of the new edit restored the original ZIP. The Windows VST3 test with Python passed. Independent DAWs and formal release were pending. Next, replay the selected-note and title views in Windows VST3 and confirm failures and rejections cause no extra reads. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoredoの失敗と再試行をwindows-vst3で再生"></a>
## Replay failed and retried Undo and Redo in Windows VST3

From develop a3fcdc70, both SDK notification and view traces reached 26 stages. Windows VST3 made no extra reads for failed Undo, failed Redo or Save. Each Tool read its scope once at committed retries 16 and 17 and at Undo revision 18. Revisions, notice presence and JSON values matched. The rebuilt probe and standalone Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, try a new edit after Undo and check that Redo is kept or dropped according to whether the edit commits. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoとredoの表示生成が失敗しても再試行できることを確認"></a>
## Retry Undo and Redo after a failed view projection

From develop 872b0912, the audio-bearing OSTFP fixture failed section view preparation during Undo and Redo. Both SDKs refused the commit, preserving title, harmony and section views, the working OSTFP, saved ZIP and storage revision. Failure sent no notice. With projection restored, retry committed Undo revision 16 and Redo revision 17 and restored their exact saved bytes. A further Undo succeeded. Windows VST3 with Python passed. Independent DAWs and formal release were pending. Next, compare VST3 read counts during the failures and retries. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="編集候補を確定するまで既存の表示と保存済みの状態を保つ"></a>
## Keep committed views while an edit is pending

From develop 95ee7cbd, a second operation reached the host while a retried VST3 proposal was staged. JavaScript used an asynchronous handler; Python reentered its synchronous handler. Both returned revision 14 to existing subscriptions and refused another edit, Save, subscription change or Undo. The saved ZIP and notices were preserved until the original edit committed and saved once as revision 15. Windows VST3 tests passed with standalone Core and audio-bearing OSTFP using Python. Independent DAWs and formal release were pending. Next, retry Undo and Redo after a view projection failure. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="表示生成失敗からの再試行をwindows-vst3で再生"></a>
## Replay a view failure and retry in Windows VST3

From develop 9fc36565, both SDK traces added projection failure, retry with Save, and Undo with Save. The two Windows VST3 instances made no extra reads on failure or Save, and each read once on retry revision 15 and Undo revision 16. Title, harmony and section traces matched. The rebuilt Windows probe and audio-bearing OSTFP test with Python passed. Independent DAWs and formal release were pending. Next, hold a prepared candidate before publication and check that the host returns only committed views. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読ビューの生成に失敗した編集を安全に再試行"></a>
## Retry an edit safely after subscription view generation fails

From develop bd105766, the first Apply of a fresh VST3 proposal at revision 14 could not produce a section view. Both SDKs refused the commit and retained all three views, the working OSTFP, the saved OSTFP and the absence of notices. Retrying with the same ID and revision after fixing projection committed once as revision 15 and saved successfully. Further retries were refused. Saving Undo restored the external ZIP exactly. Windows VST3 passed standalone Core and audio-bearing OSTFP with Python. Independent DAWs and formal release were pending. Next, verify VST3 read counts around failure, retry and Undo. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案は失効したまま"></a>
## Undo to identical bytes does not revive an old proposal

From develop ae7dd9d7, an unapplied VST3 proposal from revision 12 was approved after Undo restored the same ZIP at revision 14. Both SDKs refused the stale proposal before invoking the edit, while retaining the subscription, storage and notices. Requesting fresh proposal bytes at revision 14 returned identical content and saved at revision 15. All archive members including WAV matched; saving Undo restored the external OSTFP exactly. Windows VST3 with Python passed. Independent DAWs and formal release were pending. Next, retry a fresh proposal after its view projection fails. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="両sdkの同期クライアントでundo後の応答を検証"></a>
## Check Undo replies in both SDK synchronization clients

From develop 8ac2c393, JavaScript and Python ProjectSyncClient subscribed separately to title, harmony and sections, replacing pending revision 13 with Undo revision 14. Both refused old content, a stale response containing the restored bytes and a revision 14 reply from another subscription. While waiting they returned no view ready for display. The correct revision 14 reply completed the read. Windows VST3 standalone Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, check that identical restored content does not revive an old pending proposal. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後に届く旧改訂の読み取り応答を拒否"></a>
## Reject stale read replies after Undo

From develop 9da4bc18, Windows VST3 Tools waiting for Undo revision 14 received the actual revision 13 view and then the restored content labeled revision 13. Both replies were rejected. Each title, harmony or section Tool kept requesting revision 14 and updated only when the correct reply arrived. The rebuilt probe and audio-bearing OSTFP tests with JavaScript and Python passed. Independent DAWs and formal release were pending. Next, test the same case directly with both ProjectSyncClient implementations. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoの通知が編集より先に届いたときの取得を確認"></a>
## Read the restored view when Undo arrives first

From develop 6f0fb532, the test held edit notice 13 and sent Undo revision 14 first. Even though the restored view matched revision 12, each VST3 Tool read 14 once. Notice 13 caused no extra reads before or after the read. Both SDK traces exercised the continuing title and harmony subscriptions and the switch from harmony to sections. The rebuilt Windows probe and standalone Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, reject stale view replies as well as notices. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読切り替え失敗後の編集とundoをvst3で再生"></a>
## Replay edit and Undo after a failed subscription switch

From develop 083354d9, JavaScript and Python expanded the notice traces to 15 stages. Windows VST3 made no extra reads on refusal of an undefined scope or on Save. Each Tool read once after edit revision 13 and Undo revision 14 notices on the original subscription. The test covered title, harmony and the switched section path. The rebuilt Windows probe and Python-backed audio OSTFP test passed. Independent DAWs and formal release were pending. Next, deliver the edit and Undo notices in reverse order and confirm one read of the fresh revision. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読の切り替え失敗時に既存の編集権限を維持"></a>
## Retain edit rights when a subscription switch fails

From develop 89b78eba, the hosts tested a switch to an undefined view at revision 12 after Undo restored an external OSTFP. Both refused it and continued reading through the original subscription. The pending VST3 proposal used the original editor once and saved revision 13. Retry was refused and saving Undo exactly restored the external ZIP. Both saved archives matched by member. Windows VST3 standalone Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, count VST3 reads from the edit and Undo notices. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読のvst3編集提案を適用前に拒否する"></a>
## Reject a VST3 proposal from a retired subscription

From develop b245fd6b, after recovering an audio-bearing OSTFP, the test obtained a scale proposal from a writable harmony subscription and switched it to a read-only section subscription at the same revision 10. Both former and replacement subscriptions were refused before edit, Save or notification. A fresh proposal with identical content obtained through another writable subscription could be saved. Windows VST3 tests with JavaScript and Python passed. Independent DAWs and formal release were pending. Next, verify that a refused switch preserves the original edit rights and pending proposal. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="sdkが発行したセクション購読をvst3で再生"></a>
## Replay an SDK-issued section subscription in VST3

From develop f54b89b6, the JavaScript and Python hosts switched harmony to sections at revision 11. They refused reads and notice queries on the old subscription, and clients refused its pending reply and notice. In separate Windows VST3 replays of both new section views, each read once at revisions 11 and 12 after Undo. The title subscription stayed active. Windows VST3 standalone Core and audio-bearing OSTFP tests with Python passed. Independent DAWs and formal release were pending. Next, check that a pending edit from the retired subscription is refused. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="和声の取得待ちで購読を解除する"></a>
## Detach harmony while its read is pending

From develop 33a4606b, the Windows VST3 test detached the harmony source while waiting for revision 11. The detached source refused reads even after catching up. Old notices were ignored during detachment and after reconnecting to title at the same revision 11; the existing title Tool's read count stayed the same. On Undo, both active title subscriptions got the fresh revision. The rebuilt probe and audio-bearing OSTFP tests with JavaScript and Python passed. Independent DAWs and formal release were pending. Next, repeat the reconnect with a section view issued by the SDK host. [Specification diagram and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)
